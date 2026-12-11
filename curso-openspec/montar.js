// Monta los entregables de la presentación a partir de presentacion.html (misma carpeta):
//   presentacion.pptx  una imagen por diapositiva, con las notas del orador
//   presentacion.pdf   una diapositiva por página
//   notas-orador.md    las notas del orador, diapositiva a diapositiva
// Necesita Playwright (ya instalado en el entorno de Claude) y pptxgenjs. Si pptxgenjs no está:
//   npm install pptxgenjs          (en una carpeta temporal, no aquí)
//   NODE_PATH=<esa carpeta>/node_modules:$NODE_PATH node montar.js
// Avisa si alguna diapositiva se desborda.
const { chromium } = require('playwright');
const pptxgen = require('pptxgenjs');
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');

const dir = __dirname, html = 'file://' + path.join(dir, 'presentacion.html');
const TITULO = 'OpenSpec: Atando corto a la IA';

(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'presentacion-'));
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
      const md = e => { const c = e.cloneNode(true);
        c.querySelectorAll('b,strong').forEach(x => x.replaceWith('**' + x.textContent + '**'));
        c.querySelectorAll('i,em').forEach(x => x.replaceWith('*' + x.textContent + '*'));
        c.querySelectorAll('code').forEach(x => x.replaceWith('`' + x.textContent + '`'));
        return c.textContent.replace(/\s+/g, ' ').trim(); };
      return { img, titulo: s.dataset.titulo || '', fuera,
        notas: ps.map(e => e.innerText.trim()).filter(Boolean),
        md: ps.map(md).filter(Boolean) };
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
  const pptx = path.join(dir, 'presentacion.pptx');
  await pres.writeFile({ fileName: pptx });
  try { execFileSync('zip', ['-dq', pptx, '*/']); } catch (e) { /* sin entradas de carpeta: nada que quitar */ }

  // 3. PDF: una diapositiva por página
  const pag = dias.map(d => `<img src="data:image/png;base64,${fs.readFileSync(d.img).toString('base64')}" alt="">`).join('');
  const q = await b.newPage({ viewport: { width: 1536, height: 864 } });
  await q.setContent(`<html lang="es"><head><meta charset="utf-8"><title>${TITULO}</title><style>
    *{margin:0;padding:0} img{display:block;width:1536px;height:864px;page-break-after:always}
  </style></head><body>${pag}</body></html>`);
  await q.pdf({ path: path.join(dir, 'presentacion.pdf'), width: '1536px', height: '864px', printBackground: true });

  // 4. Notas del orador en Markdown
  const md = ['# Notas del orador', '',
    '> Generado por `montar.js` a partir de `presentacion.html`. No se edita a mano: se cambia la nota en el HTML y se vuelve a montar.', ''];
  dias.forEach((d, i) => {
    md.push('## ' + (i + 1) + '. ' + (d.titulo || '(sin título)'), '');
    if (d.md.length) d.md.forEach(x => md.push(x, '')); else md.push('Sin notas.', '');
  });
  fs.writeFileSync(path.join(dir, 'notas-orador.md'), md.join('\n').replace(/\n+$/, '\n'));

  await b.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Montado:', n, 'diapositivas');
})();
