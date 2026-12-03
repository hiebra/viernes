// Monta el apéndice a partir de apendice.html (misma carpeta):
//   apendice.pptx  una imagen por diapositiva, con las notas del orador
//   apendice.pdf   para repartir: cada página lleva la diapositiva y, debajo, su explicación
// Necesita Playwright (ya instalado en el entorno de Claude) y pptxgenjs. Si pptxgenjs no está:
//   npm install pptxgenjs          (en una carpeta temporal, no aquí)
//   NODE_PATH=<esa carpeta>/node_modules:$NODE_PATH node montar.js
// Avisa si alguna diapositiva o alguna página del PDF se desborda.
const { chromium } = require('playwright');
const pptxgen = require('pptxgenjs');
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');

const dir = __dirname, html = 'file://' + path.join(dir, 'apendice.html');
const TITULO = 'Apéndice: el código que ya teníamos';
const ALTO_PDF = 1180; // 720 de la diapositiva más la explicación

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'apendice-'));
  const b = await chromium.launch();

  // 1. Capturas a doble resolución, notas y títulos
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  await p.goto(html + '#1'); await p.waitForTimeout(400);
  const n = await p.evaluate(() => document.querySelectorAll('#escenario > section').length);
  const dias = [];
  for (let i = 1; i <= n; i++) {
    await p.goto(html + '#' + i); await p.reload(); await p.waitForTimeout(350);
    await p.evaluate(() => { const a = document.getElementById('ayuda'); if (a) a.style.display = 'none'; });
    const img = path.join(tmp, 'd' + String(i).padStart(2, '0') + '.png');
    await p.screenshot({ path: img });
    dias.push(await p.evaluate((img) => {
      const s = document.querySelector('section.activa'), r = s.getBoundingClientRect();
      const k = r.width / 1280; let fuera = 0;
      s.querySelectorAll('*').forEach(e => {
        if (e.closest('aside') || e.closest('svg') || e.closest('.pie')) return;
        const q = e.getBoundingClientRect();
        if (q.bottom > r.bottom - 40 * k || q.right > r.right - 40 * k) fuera++;
      });
      const ps = [...s.querySelectorAll('aside.notas p')];
      return { img, titulo: s.dataset.titulo || '', fuera,
        notas: ps.map(e => e.innerText.trim()).filter(Boolean),
        lectura: ps.filter(e => !e.classList.contains('tiempo')).map(e => e.innerHTML.trim()) };
    }, img));
  }
  dias.forEach((d, i) => { if (d.fuera) console.log('DESBORDA la diapositiva', i + 1, '(' + d.fuera + ' elementos)'); });

  // 2. PPTX: imagen a toda pantalla y notas
  const pres = new pptxgen(); pres.layout = 'LAYOUT_16x9'; pres.title = TITULO;
  dias.forEach(d => {
    const s = pres.addSlide();
    s.addImage({ path: d.img, x: 0, y: 0, w: 10, h: 5.625, altText: d.titulo });
    if (d.notas.length) s.addNotes(d.notas.join('\n\n'));
  });
  const pptx = path.join(dir, 'apendice.pptx');
  await pres.writeFile({ fileName: pptx });
  try { execFileSync('zip', ['-dq', pptx, '*/']); } catch (e) { /* sin entradas de carpeta: nada que quitar */ }

  // 3. PDF para repartir: diapositiva arriba y explicación debajo
  const pag = dias.map((d, i) => `<div class="pag"><img src="data:image/png;base64,${fs.readFileSync(d.img).toString('base64')}" alt="">
    <div class="txt"><h4>${i + 1} de ${n} · ${d.titulo}</h4>${d.lectura.map(x => '<p>' + x + '</p>').join('')}</div></div>`).join('');
  const q = await b.newPage({ viewport: { width: 1280, height: ALTO_PDF } });
  await q.setContent(`<html lang="es"><head><meta charset="utf-8"><title>${TITULO}</title><style>
    *{box-sizing:border-box;margin:0;padding:0} body{font-family:"Inter","Segoe UI",system-ui,sans-serif;color:#1d1d1f;background:#fff}
    .pag{width:1280px;height:${ALTO_PDF}px;page-break-after:always;overflow:hidden}
    .pag img{display:block;width:1280px;height:720px}
    .txt{padding:26px 80px 0;border-top:3px solid #c2410c}
    .txt h4{font-size:15px;letter-spacing:.1em;text-transform:uppercase;color:#c2410c;margin-bottom:12px}
    .txt p{font-size:19px;line-height:1.5;margin-bottom:11px}
  </style></head><body>${pag}</body></html>`);
  const largas = await q.evaluate(() => [...document.querySelectorAll('.pag')].map((e, i) => e.scrollHeight > e.clientHeight ? i + 1 : 0).filter(Boolean));
  if (largas.length) console.log('DESBORDA la explicación en las páginas', largas.join(', '));
  await q.pdf({ path: path.join(dir, 'apendice.pdf'), width: '1280px', height: ALTO_PDF + 'px', printBackground: true });

  await b.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Montado:', n, 'diapositivas');
})();
