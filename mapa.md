# Mapa del repositorio

Guía para orientarse sin recorrer todo el repositorio. **Mantenla al día:** cada vez que se cree, mueva o borre un archivo o carpeta, actualiza este mapa en el mismo commit.

## Archivos raíz

| Archivo | Qué contiene | Cuándo leerlo |
|---|---|---|
| `CLAUDE.md` | Instrucciones duraderas. | Siempre (se carga solo). |
| `mapa.md` | Este mapa. | Al empezar. |
| `ESTADO.md` | Trabajo en curso, decisiones y contexto del curso. | Al empezar. |
| `README.md` | Solo el título. | No hace falta. |

## `curso-openspec/`

Curso de tres horas sobre OpenSpec 1.17.0.

| Ruta | Qué contiene | Cuándo leerlo |
|---|---|---|
| `fuentes/` | Documentación oficial de OpenSpec 1.17.0, copiada de la etiqueta `v1.17.0` de `Fission-AI/OpenSpec`: `README.md`, `CHANGELOG.md` (historial completo), `docs/` (conceptos, flujos, comandos, CLI, herramientas soportadas, personalización, etc.) y `schemas/spec-driven/` (esquema y plantillas de proposal, specs, design y tasks). | Para comprobar cualquier dato técnico antes de afirmarlo. |
| `demos/LEEME.md` | Qué hay en las demos, cómo se prepara el VDI, los pasos del «hola mundo» en directo y qué está comprobado y qué no. | Antes de tocar o ensayar las demos. |
| `demos/ADTR/openspec/` | Lo que se copia al proyecto `ADTR` del VDI: `config.yaml` (el del usuario: `apply` tarea a tarea) y `changes/` con la cadena de la solución a2j (`clasificar-clases`, `ficha-de-clase`, `migrar-clase`, `vaciar-clase-origen`). | Para ver o cambiar un eslabón. |
| `demos/plan-b/comprobar-migracion/` | El eslabón 4 ya escrito; en el curso se hace en directo. | Si hay que cambiarlo o usarlo de reserva. |
| `demos/hola-mundo/etapas/` | El cambio `tipo-marginal` en seis estados sucesivos (de `1-proposal` a `6-tarea-2`), cada uno con todo lo anterior; incluye el código y los tests de `TarifaImpuesto`. | Para el flujo completo en directo y su plan B. |
