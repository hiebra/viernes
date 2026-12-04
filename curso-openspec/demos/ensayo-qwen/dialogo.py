#!/usr/bin/env python3
"""Prueba las reglas de planificación (propuestas/config-con-reglas.yaml) con OpenCode y Qwen.

Las reglas hacen que el modelo entreviste al usuario antes de escribir cada artefacto, así que
la prueba es un diálogo: cada turno es una llamada a `opencode run` (con `-s` para seguir la misma
sesión) y quien prueba hace de usuario y contesta a lo que pregunte el modelo.

  python3 dialogo.py preparar <nombre> --adtr <ADTR de partida> --trabajo <carpeta temporal>
  python3 dialogo.py turno <nombre> <etiqueta> "<mensaje>" --trabajo <carpeta> [--sesion <id>]

Reutiliza `paso()` de ensayar.py (eventos en bruto, coste y estado en resultados/<nombre>/) y
escribe además el texto completo de cada respuesta en resultados/<nombre>/dialogo.md.
Variables: OPENCODE y OPENSPEC (rutas) y XDG_CONFIG_HOME con el perfil de las seis skills.
"""
import argparse, json, shutil, sys
from pathlib import Path

import ensayar as E

CONFIG = E.DEMOS.parent / "propuestas" / "config-con-reglas.yaml"
SEIS = ("new-change", "continue-change", "apply-change", "update-change", "sync-specs", "archive-change")


def preparar(origen, proyecto):
    shutil.copytree(origen, proyecto)
    E.sh(["git", "init", "-q", "-b", "prod"], proyecto)
    E.sh([E.OPENSPEC, "init", "--tools", "opencode", "."], proyecto)
    hay = sorted(p.name for p in (proyecto / ".opencode" / "skills").iterdir())
    if hay != sorted(f"openspec-{s}" for s in SEIS):
        sys.exit(f"Las skills no son las seis del curso: {hay}")
    shutil.copy(CONFIG, proyecto / "openspec" / "config.yaml")
    (proyecto / "opencode.jsonc").write_text(json.dumps(E.PROVEEDOR, indent=2), encoding="utf-8")
    E.sh(["git", "add", "-A"], proyecto)
    E.sh(["git", "-c", "user.name=ensayo", "-c", "user.email=ensayo@example.invalid",
          "commit", "-q", "-m", "ADTR con OpenSpec y reglas"], proyecto)
    E.sh(["git", "switch", "-q", "-c", "curso"], proyecto)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("accion", choices=["preparar", "turno"])
    ap.add_argument("nombre")
    ap.add_argument("etiqueta", nargs="?")
    ap.add_argument("mensaje", nargs="?")
    ap.add_argument("--adtr")
    ap.add_argument("--trabajo", required=True)
    ap.add_argument("--sesion")
    a = ap.parse_args()
    salida = E.BASE / "resultados" / a.nombre
    (salida / "bruto").mkdir(parents=True, exist_ok=True)
    proyecto = Path(a.trabajo) / a.nombre / "ADTR"
    if a.accion == "preparar":
        preparar(Path(a.adtr), proyecto)
        print("preparado:", proyecto)
        return
    r = E.paso(a.etiqueta, a.mensaje, proyecto, salida, a.sesion)
    texto = ""
    for l in (salida / "bruto" / f"{a.etiqueta}.jsonl").read_text(encoding="utf-8").splitlines():
        e = json.loads(l)
        if e.get("type") == "text":
            texto += e.get("part", {}).get("text", "")
    with open(salida / "dialogo.md", "a", encoding="utf-8") as f:
        f.write(f"\n## {a.etiqueta} (sesión {r['sesion']})\n\n**Usuario:** {a.mensaje}\n\n"
                f"**Modelo** ({r['segundos']} s, {r['coste_usd']:.4f} USD, corte: {r['corte']}):\n\n{texto}\n")
    print("sesion:", r["sesion"])
    print("skills:", r["skills"], "| herramientas:", r["herramientas"])
    print("artefactos:", r["estado"]["artefactos"])
    print("----\n" + texto)


if __name__ == "__main__":
    main()
