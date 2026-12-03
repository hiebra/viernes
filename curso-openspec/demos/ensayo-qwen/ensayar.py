#!/usr/bin/env python3
"""Ensaya el «hola mundo» (cambio tipo-marginal) con OpenCode y Qwen, paso a paso.

Monta una copia de ADTR con OpenSpec iniciado y el config.yaml de las demos, y lanza
con `opencode run` los mismos prompts del LEEME.md de las demos:

  1. @openspec-new-change ...                (sesión A)
  2. @openspec-continue-change tipo-marginal (sesión A, hasta que estén los artefactos)
  3. @openspec-apply-change tipo-marginal    (una sesión nueva cada vez, hasta que no queden tareas)
  4. openspec validate, mvn test -B y openspec archive (sin modelo)

Guarda en resultados/<nombre>/ un resumen por paso (pasos.jsonl), los eventos en bruto,
el estado del cambio tras cada paso y el coste. Regenera coste.md.

Uso: python3 ensayar.py <nombre> --adtr <ruta de ADTR de partida> [--hasta new|continue|apply|fin]
Variables: OPENCODE y OPENSPEC (rutas de los ejecutables). La clave la inyecta el proxy.
"""
import argparse, json, os, shutil, signal, subprocess, sys, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
DEMOS = BASE.parent
MODELO = "on-prem/qwen3.8-27b"
TIEMPO_MAX = 900
CAMBIO = "tipo-marginal"
FUERA = ("/home/user/", "find / ")   # si una herramienta toca esto, se corta el paso
PRECIO_ENTRADA, PRECIO_CACHE, PRECIO_SALIDA = 0.5, 0.1, 3.0   # USD por millón (Model Studio, 2026-12-02)

# Encargo corregido tras ensayo-1: el nombre va delante, se pide solo lo nuevo y el idioma
# se dice sin verbo («escribe los artefactos» empujaba al modelo a escribirlos todos ya).
# Tras ensayo-2: los títulos de las secciones, en inglés (si los traduce, archive avisa).
ENCARGO = ("@openspec-new-change tipo-marginal. Quiero que TarifaImpuesto informe del tipo marginal de una base: "
           "el tipo del tramo en el que cae (0,10 hasta 10.000; 0,20 hasta 30.000; 0,30 por encima; "
           "cada límite pertenece al tramo inferior). No debe cambiar calcularCuota. "
           "Especifica solo lo nuevo. Los artefactos, en español, con los títulos de las secciones "
           "y SHALL y MUST en inglés.")

PROVEEDOR = {
    "$schema": "https://opencode.ai/config.json",
    "default_agent": "build",
    "providers": {"on-prem": {
        "name": "On-prem", "env": ["ONPREM_API_KEY"],
        "package": "@opencode/ai/providers/openai-compatible",
        "settings": {"baseURL": "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"},
        "compatibility": {"reasoningField": "reasoning_content"},
        "models": {"qwen3.8-27b": {
            "name": "Qwen 3.8 27B",
            "capabilities": {"tools": True, "reasoning": {"supported": True}},
            "limit": {"context": 131072, "output": 16384}}}}},
    "model": MODELO,
}

OPENCODE = os.environ.get("OPENCODE", "opencode")
OPENSPEC = os.environ.get("OPENSPEC", "openspec")
ENV = dict(os.environ, ONPREM_API_KEY="sk-ficticia", OPENSPEC_NO_UPDATE_CHECK="1",
           OPENSPEC_TELEMETRY="0", CI="1",
           PATH=str(Path(OPENSPEC).absolute().parent) + os.pathsep + os.environ["PATH"])


def sh(cmd, cwd, **kw):
    return subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, **kw)


def coste(t):
    return (t["input"] * PRECIO_ENTRADA + t["cache_read"] * PRECIO_CACHE
            + (t["output"] + t["reasoning"]) * PRECIO_SALIDA) / 1e6


def preparar(origen, proyecto):
    shutil.copytree(origen, proyecto)
    sh(["git", "init", "-q", "-b", "prod"], proyecto)
    sh([OPENSPEC, "init", "--tools", "opencode", "."], proyecto)
    # Sin el flujo ampliado (openspec config profile) no hay new-change ni continue-change,
    # y el modelo carga openspec-propose sin avisar: mejor parar aquí.
    for s in ("new-change", "continue-change", "apply-change"):
        if not (proyecto / ".opencode" / "skills" / f"openspec-{s}").is_dir():
            sys.exit(f"Falta la skill openspec-{s}: activa el flujo ampliado con «openspec config profile».")
    shutil.copytree(DEMOS / "ADTR" / "openspec", proyecto / "openspec", dirs_exist_ok=True)
    (proyecto / "opencode.jsonc").write_text(json.dumps(PROVEEDOR, indent=2), encoding="utf-8")
    sh(["git", "add", "-A"], proyecto)
    sh(["git", "-c", "user.name=ensayo", "-c", "user.email=ensayo@example.invalid",
        "commit", "-q", "-m", "ADTR con OpenSpec preparado"], proyecto)
    sh(["git", "switch", "-q", "-c", "curso"], proyecto)


def estado(proyecto):
    """Estado del cambio sin preguntar al modelo."""
    d = proyecto / "openspec" / "changes" / CAMBIO
    artefactos = sorted(str(p.relative_to(d)) for p in d.rglob("*.md")) if d.exists() else []
    tareas = {"total": 0, "hechas": 0}
    t = d / "tasks.md"
    if t.exists():
        for linea in t.read_text(encoding="utf-8").splitlines():
            l = linea.strip().lower()
            if l.startswith("- ["):
                tareas["total"] += 1
                tareas["hechas"] += l.startswith("- [x]")
    return {"artefactos": artefactos, "tareas": tareas,
            "git": sh(["git", "status", "--short"], proyecto).stdout.splitlines()}


def paso(nombre, prompt, proyecto, salida, sesion=None):
    cmd = [OPENCODE, "run", "--standalone", "--format", "json", "--auto", "--archived", "-m", MODELO]
    cmd += (["-s", sesion] if sesion else []) + [prompt]
    inicio = time.time()
    p = subprocess.Popen(cmd, cwd=proyecto, env=ENV, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, text=True, start_new_session=True)
    tokens = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0}
    herramientas, skills, texto, pasos, corte = [], [], "", 0, "fin"
    bruto = open(salida / "bruto" / f"{nombre}.jsonl", "w", encoding="utf-8")
    try:
        for linea in p.stdout:
            if time.time() - inicio > TIEMPO_MAX:
                corte = "tiempo"; break
            try:
                e = json.loads(linea)
            except json.JSONDecodeError:
                continue
            sesion = sesion or e.get("sessionID")
            parte = e.get("part", {})
            st = parte.get("state", {})
            if isinstance(st.get("output"), str) and len(st["output"]) > 2000:
                st["output"] = st["output"][:2000] + "…[recortado]"
            bruto.write(json.dumps(e, ensure_ascii=False) + "\n")
            if e.get("type") == "tool_use":
                h = parte.get("tool"); herramientas.append(h)
                entrada = json.dumps(st.get("input", {}), ensure_ascii=False)
                if any(fuera in entrada for fuera in FUERA):
                    corte = "fuera-del-proyecto"; break
                if h == "skill":
                    ent = st.get("input", {}); skills.append(ent.get("id") or ent.get("name"))
            elif e.get("type") == "text":
                texto += parte.get("text", "")
            elif e.get("type") == "step_finish":
                pasos += 1
                t = parte.get("tokens", {})
                for k in ("input", "output", "reasoning"):
                    tokens[k] += t.get(k, 0)
                tokens["cache_read"] += t.get("cache", {}).get("read", 0)
    finally:
        bruto.close()
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        p.wait()
    res = {"paso": nombre, "prompt": prompt, "sesion": sesion, "segundos": round(time.time() - inicio, 1),
           "pasos_modelo": pasos, "corte": corte, "skills": skills, "herramientas": herramientas,
           "tokens": tokens, "coste_usd": round(coste(tokens), 5), "estado": estado(proyecto),
           "texto_final": texto[-1500:]}
    with open(salida / "pasos.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(res, ensure_ascii=False) + "\n")
    copia = salida / "cambio" / nombre
    origen = proyecto / "openspec" / "changes" / CAMBIO
    if origen.exists():
        shutil.copytree(origen, copia, dirs_exist_ok=True)
    escribir_coste()
    e = res["estado"]
    print(f"{nombre}: {res['segundos']} s, {pasos} pasos, skills={skills}, artefactos={len(e['artefactos'])}, "
          f"tareas={e['tareas']['hechas']}/{e['tareas']['total']}, coste={res['coste_usd']:.4f} USD", flush=True)
    return res


def escribir_coste():
    tot = {"input": 0, "output": 0, "reasoning": 0, "cache_read": 0}
    filas = []
    for f in sorted((BASE / "resultados").glob("*/bruto/*.jsonl")):
        filas.append({"tokens": True})
        for l in f.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(l)
            except json.JSONDecodeError:
                continue
            if e.get("type") == "step_finish":
                t = e.get("part", {}).get("tokens", {})
                for k in ("input", "output", "reasoning"):
                    tot[k] += t.get(k, 0)
                tot["cache_read"] += t.get("cache", {}).get("read", 0)
    (BASE / "coste.md").write_text(f"""# Coste del ensayo en Alibaba Cloud (DashScope internacional)

Se regenera tras cada paso de `ensayar.py`, a partir de los eventos en bruto (cuenta también los pasos cortados). Última actualización: {time.strftime('%Y-%m-%d %H:%M:%S')} (UTC).

Modelo: `qwen3.8-27b`. Precios de Model Studio internacional consultados el 2026-12-02 para el curso de OpenCode:
0,5 USD por millón de tokens de entrada, 0,1 si se leen de caché y 3 USD por millón de salida (incluye el razonamiento).
Es una estimación a partir de los tokens que informa OpenCode, no la factura.

| Concepto | Valor |
|---|---|
| Pasos con modelo registrados | {len([r for r in filas if r.get('tokens')])} |
| Tokens de entrada sin caché | {tot['input']:,} |
| Tokens de entrada leídos de caché | {tot['cache_read']:,} |
| Tokens de salida (respuesta) | {tot['output']:,} |
| Tokens de razonamiento | {tot['reasoning']:,} |
| **Coste estimado** | **{coste(tot):.4f} USD** |
| Cota superior (sin ningún acierto de caché) | {(coste(tot) + tot['cache_read'] * (PRECIO_ENTRADA - PRECIO_CACHE) / 1e6):.4f} USD |
""", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nombre")
    ap.add_argument("--adtr", required=True)
    ap.add_argument("--trabajo", required=True, help="carpeta de trabajo (se crea dentro el proyecto)")
    ap.add_argument("--hasta", default="fin", choices=["new", "continue", "apply", "fin"])
    a = ap.parse_args()
    salida = BASE / "resultados" / a.nombre
    (salida / "bruto").mkdir(parents=True, exist_ok=True)
    proyecto = Path(a.trabajo) / a.nombre / "ADTR"
    preparar(Path(a.adtr), proyecto)

    r = paso("1-new-change", ENCARGO, proyecto, salida)
    sesion = r["sesion"]
    if a.hasta == "new":
        return
    for i in range(1, 7):
        e = estado(proyecto)
        if "tasks.md" in e["artefactos"]:
            break
        paso(f"2-continue-{i}", f"@openspec-continue-change {CAMBIO}", proyecto, salida, sesion)
    v = sh([OPENSPEC, "validate", CAMBIO, "--strict"], proyecto)
    (salida / "validate-tras-artefactos.txt").write_text(v.stdout + v.stderr, encoding="utf-8")
    print("validate:", (v.stdout + v.stderr).strip().splitlines()[:3], flush=True)
    if a.hasta == "continue":
        return
    for i in range(1, 9):
        e = estado(proyecto)
        if e["tareas"]["total"] and e["tareas"]["hechas"] == e["tareas"]["total"]:
            break
        paso(f"3-apply-{i}", f"@openspec-apply-change {CAMBIO}", proyecto, salida)   # sesión nueva cada vez
    if a.hasta == "apply":
        return
    fin = {}
    for nombre, cmd in (("validate", [OPENSPEC, "validate", CAMBIO, "--strict"]),
                        ("mvn-test", ["mvn", "test", "-B"]),
                        ("archive", [OPENSPEC, "archive", CAMBIO, "-y"]),
                        ("validate-all", [OPENSPEC, "validate", "--all", "--strict"]),
                        ("git-status", ["git", "status", "--short"])):
        x = sh(cmd, proyecto)
        lineas = [l for l in (x.stdout + x.stderr).splitlines() if "Picked up" not in l]
        if nombre == "mvn-test":
            lineas = [l for l in lineas if any(c in l for c in ("Tests run", "BUILD", "ERROR"))]
        fin[nombre] = {"codigo": x.returncode, "salida": lineas[-25:]}
        print(nombre, x.returncode, flush=True)
    (salida / "final.json").write_text(json.dumps(fin, ensure_ascii=False, indent=2), encoding="utf-8")
    specs = proyecto / "openspec" / "specs"
    if specs.exists():
        shutil.copytree(specs, salida / "specs-finales", dirs_exist_ok=True)
    d = sh(["git", "diff"], proyecto).stdout
    (salida / "codigo.diff").write_text(d, encoding="utf-8")


if __name__ == "__main__":
    main()
