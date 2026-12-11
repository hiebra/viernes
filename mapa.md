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
| `apendice/` | Apéndice «El código que ya teníamos» (qué hacer con el código anterior a trabajar con specs). Va aparte de la presentación principal y no depende del guion: `apendice.html` (seis diapositivas con notas, con el formato del curso del jueves), `apendice.pptx` (para proyectar si da tiempo), `apendice.pdf` (para repartir: cada página lleva la diapositiva y debajo su explicación) y `montar.js` (regenera el PPTX y el PDF a partir del HTML). | Si se toca el apéndice o se va a repartir. |
| `demos/LEEME.md` | Qué hay en las demos, cómo se prepara el VDI, los pasos del «hola mundo» en directo y qué está comprobado y qué no. | Antes de tocar o ensayar las demos. |
| `demos/ADTR/openspec/` | Lo que se copia al proyecto `ADTR` del VDI: `config.yaml` (el del usuario: `apply` tarea a tarea) y `changes/` con la cadena de la solución a2j (`clasificar-clases`, `ficha-de-clase`, `migrar-clase`, `vaciar-clase-origen`). | Para ver o cambiar un eslabón. |
| `demos/plan-b/comprobar-migracion/` | El eslabón 4 ya escrito; en el curso se hace en directo. | Si hay que cambiarlo o usarlo de reserva. |
| `demos/hola-mundo/etapas/` | El cambio `tipo-marginal` en seis estados sucesivos (de `1-proposal` a `6-tarea-2`), cada uno con todo lo anterior; incluye el código y los tests de `TarifaImpuesto`. | Para el flujo completo en directo y su plan B. |
| `presentacion.html` | **Borrador** de la presentación principal: 41 diapositivas (1-11 el problema, 12-16 la salida, 17-27 la configuración (con `init` y `update`) y las reglas del proyecto, 28-35 el ciclo de vida de un cambio: tamaño, nombre, proposal, specs/design/tasks, apply, archive y sync; 36-39 otros workflows: los seis no activados, quitar el tarea a tarea y «cada proyecto decide»; 40-41 cierre y preguntas; sin diapositiva de pausa), con notas del orador (tecla N) y las horas de inicio y fin en cada nota. Sigue `guion.md` fila a fila. Las diapositivas con la marca «Por decidir» esperan respuesta del usuario. Se edita a mano, directamente. | Para revisar o cambiar diapositivas. |
| `guion.md` | Guion de una página: la idea, el hilo, el nivel del vocabulario, el reparto por horas de los dos bloques y lo que queda por decidir. | Antes de hacer o tocar diapositivas. |
| `demos/ensayo-qwen/` | Ensayo del «hola mundo» con OpenCode 2.4.3 y `qwen3.8-27b` por DashScope: `ensayar.py`, `dialogo.py` (prueba de las reglas turno a turno; en `resultados/reglas-1/dialogo.md` el diálogo completo), `coste.md` (coste acumulado) y `resultados/` (resumen por paso, eventos en bruto y lo que escribió el modelo). | Para saber cuánto tarda cada paso y qué hace el modelo; para repetir el ensayo. |
| `presentacion.pdf` / `presentacion.pptx` | El borrador entero (41 diapositivas), generados el 11-12-2026 desde `presentacion.html` con `montar.js`: el PDF lleva una diapositiva por página; el PPTX, una imagen por diapositiva y sus notas. | Para proyectar o repartir. |
| `notas-orador.md` | Las notas del orador de las 41 diapositivas, una sección por diapositiva. Lo genera `montar.js`; no se edita a mano. | Para leer o repasar las notas sin abrir la presentación. |
| `montar.js` | Regenera `presentacion.pdf`, `presentacion.pptx` y `notas-orador.md` a partir de `presentacion.html` (necesita pptxgenjs; las instrucciones están en la cabecera). Equivale a las herramientas `capturar.js` y `pptx-imagenes.js` de `hiebra/jueves`. | Después de cambiar una diapositiva o una nota. |
| `entregables/openspec.yaml` | El contenido que los alumnos copian en el `openspec/config.yaml` de su proyecto: `apply` tarea a tarea y reglas de los cuatro artefactos (preguntar lo importante, decir lo decidido, invitar a leer, avisar de sesión nueva; sin pasos de archivar en las tasks). Probado con Qwen. En la red de la casa: `H:\9054 - DIT\90540 - General\JAVADIT\Desarrollo_Java\Cursos\Curso especializado de desarrollo agéntico\OpenSpec\config.yaml` (diapositiva 26). |
| `backup.pdf` / `backup.html` | Las diapositivas 17-43 que había detrás de la comparativa (la decisión, la herramienta, el oficio, usarlo aquí, cierre), sacadas el 4-12-2026. El HTML sirve para volver a pegarlas. |
| `propuestas/` | Diapositivas propuestas y aún sin aplicar al borrador. `problema-tras-la-6.html`: las que sustituirían a las actuales 7, 8 y 9 (se pegan en `presentacion.html` en su lugar). `aparcada-lo-que-se-lleva-quien-se-va.html`: la lista de lo que no está en el código, sacada del tramo; quizá para después. `hasta-la-decision.pdf`: diapositivas 1-18 (vista previa antes de aplicar). `competidores.md`: investigación de OpenSpec frente a Spec Kit, Kiro y BMAD (uso y banco de pruebas, con fuentes). `configuracion.html` / `configuracion.pdf`: la tercera parte, «La configuración» (9 diapositivas: `openspec config profile` con solo skills y las seis acciones new, continue, apply, update, sync y archive; `openspec update` en el repositorio; comprobación con `dir /b`), **aplicada como 17-25**. Pantallas copiadas de ejecutar la 1.17.0 de verdad. `aparcadas-salida-antigua.html`: «Escribir antes de programar», «El chat pasa a ser un borrador» y «Lo dice la documentación», quitadas el 4-12-2026 por repetir la salida nueva. `aparcadas-agenda-y-practicas.html`: la agenda y las siete diapositivas de demos, quitadas el 4-12-2026 («no va a haber, en principio»). `salida-primeras.html`: las cinco primeras de «La salida», **ya aplicadas** (14-18) (por qué no un plan de OpenCode, lo que OpenSpec trae de serie, y además, la decisión), sin aplicar. `problema-hasta-la-salida.pdf`: el borrador de la 1 a la 13 (hasta el separador «La salida»), para repasar. `aparcada-ejercicio-que-lineas.html`: el ejercicio de la función de 14 líneas, quitado por el usuario. | Para ver o aplicar una propuesta. |
