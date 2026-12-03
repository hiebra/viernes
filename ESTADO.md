# Estado

## En curso

### Presentación para un curso de tres horas sobre OpenSpec (pedido el 2026-12-03)

**Fase actual: planteamiento.** No se ha hecho ninguna diapositiva. El usuario pidió expresamente no adelantarse.

#### Lo que ha dicho el usuario

- **Tema:** OpenSpec, **versión 1.17.0**.
- **Objetivo:** informar, convencer y enseñar.
- **Público:** unas 250 personas, programadores y jefes de proyecto. **El mismo público y el mismo montaje que el curso de OpenCode de `hiebra/jueves`** («mismo público, mismo todo»).
- **Horario:** de 10:00 a 13:30, con una pausa de 11:30 a 12:00 (dos bloques de 90 minutos).
- **Formato:** PPTX como entregable. Se empieza de cero, aprendiendo de `hiebra/jueves`. Sin plantilla ni marca que respetar.
- **Sin prácticas de los asistentes:** será teórico, **pero tienen que ver algo** (demos del ponente).
- **Ejemplo para las demos:** el usuario tiene uno en mente; pendiente de que lo cuente.
- **El curso va más allá de OpenSpec** (dicho el 2026-12-03): pendiente de que el usuario concrete el enfoque (¿desarrollo guiado por especificaciones en general, con OpenSpec como herramienta?).

#### Heredado del curso de OpenCode (`hiebra/jueves`, ver su `ESTADO.md`)

- Zoom, dos pantallas (notas del orador en una; presentación y VDI corporativo en la otra). Preguntas por el chat de Zoom, con huecos para ellas.
- Demos sencillas, con todo preparado para copiar y pegar (guion y chuleta corta por demo). Prácticas para después en un ZIP.
- Entorno corporativo **sin internet**, Windows, PowerShell 7.6 dentro de OpenCode, Nexus interno, OpenCode 2.4.3. Proyectos en `C:/AEAT/fwdit/projects`, repositorios git con rama `prod` y remotos bare en `C:/AEAT/fwdit/remotes/`; en las demos se trabajó en una rama `curso`.
- Público de Java de backend (AduJava, JavaDit) y algo de React (ejemplos de React genéricos y sencillos).
- Terminología: «el shell» en masculino, rutas siempre con `/`, Maven con las opciones detrás (`mvn test -q -B`).
- Flujo de producción: borrador HTML con notas del orador → PDF y PPTX (imágenes con notas que incluyen hora de inicio y fin), con las herramientas de `curso-opencode/herramientas/` de `jueves`.

#### Datos de OpenSpec comprobados

- Paquete npm `@fission-ai/openspec`. La 1.17.0 se publicó el 9-11-2026. **Después salieron la 2.0.0 (11-11-2026) y otras hasta la 2.3.0 (2-12-2026).**
- La 1.17.0 **declara obsoletos los archivos de comando**: desaparecen en la 2.0 y quedan las skills (`openspec config set delivery skills && openspec update`). Hay que decidir cómo tratarlo en el curso.
- OpenCode está soportado: skills en `.opencode/skills/openspec-*/SKILL.md` y comandos en `.opencode/commands/opsx-<id>.md` (`docs/supported-tools.md`).
- Desde la 1.16.0, el paquete npm necesita Node.js 22.12.0 o superior; el binario independiente (instalación por defecto desde la 1.15.0) no usa Node.

#### Siguiente

1. Que el usuario cuente el ejemplo que tiene en mente.
2. Proponer una estructura (bloques, horas, demos) y esperar su visto bueno.

#### Preguntas abiertas

- ¿Los asistentes ya hicieron el curso de OpenCode (se puede dar por sabido commands, skills y agents)?
- ¿Cómo tratar la obsolescencia de los comandos en la 1.17.0 y la existencia de la 2.x?
- ¿Cómo se instala OpenSpec en el entorno corporativo sin internet (binario, npm a través de Nexus)?
- Fecha del curso.
