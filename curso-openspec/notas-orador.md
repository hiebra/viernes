# Notas del orador

> Generado por `montar.js` a partir de `presentacion.html`. No se edita a mano: se cambia la nota en el HTML y se vuelve a montar.

## 1. Portada

**⏱ 10:00 – 10:02 · 2 min**

Bienvenida. Yo enseño en directo y vosotros preguntáis por el chat de Zoom. Hay una pausa de 11:30 a 12:00.

SDD, «spec driven development», es en español desarrollo guiado por especificaciones. Una especificación es un texto que dice qué debe hacer el código generado por el agente. Hoy vemos cómo trabajar así con la IA, con una herramienta que se llama OpenSpec.

## 2. Una pregunta para empezar

**⏱ 10:02 – 10:08 · 6 min**

Lanza la pregunta y pide que contesten con un número en el chat de Zoom. Deja un minuto y di por encima cuántos hay de cada.

No hay respuesta mala. La 1 funciona para cosas pequeñas. La 2 es un buen primer paso. La 3 es de lo que va el curso.

Las tres respuestas son las tres paradas de lo que viene ahora: primero la 1, después la 2 y por qué no basta, y el resto de la mañana es la 3.

## 3. El problema

**⏱ 10:08 · de paso**

Veinte minutos para el problema. Sin entender el problema, la herramienta parece papeleo.

## 4. Programar a ojo

**⏱ 10:08 – 10:13 · 5 min**

No es una crítica: todos lo hacemos y para cosas pequeñas funciona. El problema es usarlo donde no toca.

Fijaos en lo que falta en esta forma de trabajar: en ningún sitio queda escrito qué se quería. Solo queda el código.

Ese «algo» es la IA: el que mañana lea este código puede no ser una persona.

## 5. Pensar antes de actuar

**⏱ 10:13 – 10:18 · 5 min**

El modo plan va en la buena dirección: primero pensar, después hacer. Lo que le falta es un sitio donde dejar lo pensado.

Dato comprobado en la documentación de OpenCode 2.4.3, que lo llama agente `plan`: «explora y planifica sin editar los archivos normales del proyecto».

La carpeta de los planes, comprobada en el programa de OpenCode 2.4.3: `.opencode/plan` dentro de la carpeta personal del usuario. El modo Plan solo escribe ahí, y solo si se lo pide el usuario. Fijaos: está fuera del repositorio, así que sigue viéndolo solo quien lo creó.

Adelanto: lo de hoy es el modo plan, pero con el plan escrito en el repositorio y revisado por una persona.

## 6. Para los que nunca han hecho planes

**⏱ 10:18 – 10:22 · 4 min**

No es una crítica a nadie. Es como trabaja la mayoría, y le funciona.

Lo importante es el último punto: cuando heredamos código de una persona, con tiempo, oficio y gente a quien preguntar, muchas veces reconstruimos **por qué** está así; no siempre.

A veces la respuesta será «fue un descuido». También vale: es una respuesta verdadera, y alguien la sabía.

## 7. Con la IA, heredar código parece más fácil

**⏱ 10:22 – 10:26 · 4 min**

Lo cuentan quienes lo han vivido. En un estudio con 27 entrevistas en tres empresas (Robillard, ESEC/FSE 2021), un programador que heredó código de alguien que se había ido dice que «por desgracia, es estresante», y que trabajó tres o cuatro días, más de ocho horas al día, solo para entender dónde estaba el problema. Y un jefe de proyecto: «tuvimos que reconstruir lo que se sabía, y perdimos mucho más tiempo que si hubiéramos tenido al experto desde el principio».

Y en parte es verdad. Esto hay que concederlo: con código escrito por personas, la IA explica bien **qué hace** y te ayuda a avanzar.

Dejad un momento la pregunta en el aire. La siguiente diapositiva le da la vuelta.

## 8. Código de alguien y código de «algo»

**⏱ 10:26 – 10:31 · 5 min**

Esta es la idea más importante de la mañana. Despacio, fila a fila.

Primera fila. No importa tanto quién teclea como si detrás hay una persona que quería algo. Con la IA también la hay, pero lo que quería solo está en el plan: lo que le pidió.

Segunda fila. Una persona pone cada línea por algo, aunque se equivoque. La IA pone una parte porque se la pidieron y otra por su cuenta: lo que el plan no dice lo rellena con lo que suele ponerse en proyectos parecidos. Esas líneas tienen el mismo aspecto que las demás.

Tercera fila. En el código de una persona el porqué se busca y muchas veces se encuentra, y la IA ayuda. En el código de la IA, sin el plan no hay con qué comparar.

Y esta es la respuesta a «¿para qué documentar?». Si le preguntas a una IA por qué está una línea, te da un porqué creíble, lo haya o no. En nuestras pruebas, qwen3.8-27b dio un motivo para una línea que nadie había pedido en 30 de 30 respuestas, y en 28 no avisó de que lo suponía.

Después trabaja con ese porqué supuesto. qwen3.8-27b extendió una regla inventada a código nuevo en 10 de 10 ejecuciones. Y sin el plan a mano, los dos modelos probados deshicieron en 40 de 40 una decisión cuyo porqué solo estaba en el plan; cuando se les dijo cómo llegar al plan, la respetaron en 40 de 40.

El plan guardado no avisa solo: hay que mirarlo a propósito. Sin que nadie se lo pidiera, ninguno de los dos modelos señaló nunca lo que se salía del plan.

No digáis que el código de la IA es peor ni más difícil de mantener: no está medido. Lo que cambia es dónde queda la intención humana.

## 9. Lo que de verdad ha cambiado

**⏱ 10:31 – 10:36 · 5 min**

Enlazad con la diapositiva del plan: lo poco que sí se decidió vive en una conversación, y las conversaciones se pierden.

Frase para cerrar: no os pido que documentéis lo que nunca documentasteis; os digo que lo que os permitía no documentar ya no está.

## 10. El peligro de la agéntica

**⏱ 10:36 – 10:42 · 6 min**

Antes de los agentes, la IA ayudaba a trozos: el autocompletado (te sugiere el resto de la línea), los fragmentos que te daba el chat y aplicabas tú, la edición en el sitio (señalas un trozo y le pides que lo cambie). Cada trozo pasaba por tus ojos al aceptarlo. Con un agente, el cambio llega entero, en varios archivos a la vez.

Que cada uno piense en su último cambio hecho con la IA: ¿cuántas líneas leyó de verdad?

No es pereza: si la IA escribe más deprisa de lo que leemos, es lo normal.

Los números son de ejemplo. Las 300 líneas son las de un cambio grande: según LinearB (2026, más de 8 millones de cambios), uno de cada cuatro cambios hechos por agentes pasa de 293 líneas. Nadie ha medido cuántas lee de verdad quien revisa; lo más parecido: en un estudio de 2026 sobre unos 33.600 cambios de agentes, el 61 % no tuvo ninguna revisión humana registrada.

Guardar lo que pediste no es un detalle: es lo único con lo que comparar el código. La siguiente diapositiva dice por qué no basta con exigir que se revise.

## 11. Exigir la revisión no basta

**⏱ 10:42 – 10:47 · 5 min**

El dato no es de desarrolladores sueltos: son responsables técnicos hablando de sus propios equipos. Encuesta de Hanover Research para New Relic, que vende herramientas de observabilidad.

La revisión es una norma, y las normas se incumplen. Cuando se incumple aquí, el error no se queda en quien no revisó: llega a producción y responde toda la cadena.

## 12. La salida

**⏱ 10:47 · de paso**

Quince minutos para la idea, antes de enseñar la herramienta.

## 13. ¿Un plan persistente de OpenCode?

**⏱ 10:47 – 10:53 · 6 min**

Volvemos al modo Plan de la diapositiva 5. Guardar el plan en un archivo es un paso, pero no basta.

Comprobado en el programa de OpenCode 2.4.3: los planes van a `.opencode/plan` dentro de la carpeta personal, y el modo Plan solo los escribe si el usuario lo pide expresamente. No se les pide ninguna forma concreta. El archivo no se borra al acabar, pero nadie lo pone al día cuando el código vuelve a cambiar.

Lo dice la propia documentación de OpenSpec 1.17.0: «When the requirements live only in a chat thread, the AI fills gaps with guesses, and you find out after the code exists» (`docs/faq.md`), y «the exploration you just did becomes the foundation of the proposal, not throwaway chat» (`docs/explore.md`).

## 14. Lo que OpenSpec trae de serie

**⏱ 10:53 – 10:59 · 6 min**

Comprobado en la documentación de OpenSpec 1.17.0: `docs/team-workflow.md` («commit `openspec/` like any source»; «the PR contains the spec delta AND the code») y `docs/concepts.md` (requisitos y escenarios; al archivar, los cambios se suman a las specs, «the source of truth»).

El porqué: la plantilla de la propuesta (`schemas/spec-driven/templates/proposal.md`) empieza por las secciones «Why» («What problem does this solve? Why now?») y «What Changes» («Describe what will change»). Es lo que se pidió y el porqué del cambio entero; el de cada línea sale de juntarlo con «va unido al código».

Si alguien objeta que «se escribe siempre» también es una norma que se puede saltar: con OpenSpec, escribir el plan no es un paso añadido, es el camino por defecto para pedirle el cambio a la IA. Nada lo impone, pero saltárselo cuesta más que seguirlo.

## 15. Y además

**⏱ 10:59 – 11:04 · 5 min**

El último punto: en inglés lo llaman *chat hell*, el infierno del chat. Una conversación tan larga que la IA pierde el hilo, mezcla lo de antes con lo de ahora y nadie sabe ya qué se acordó. Con OpenSpec no hace falta llegar ahí: el orden de los artefactos (proposal, después specs y design, después tasks) y las casillas de las tareas dicen dónde estás, así que cada paso puede empezar en una sesión nueva. Es lo que haremos en el bloque 2.

La viñeta de los requisitos. Spec: el texto que dice qué debe hacer el código, con ejemplos que se pueden comprobar. Lo vemos con calma en el bloque de la herramienta.

Comprobado en `docs/concepts.md` (requisitos y escenarios; cambios como carpetas: «Parallel work», «Clean history… not just what changed, but why»), `docs/cli.md` (`openspec validate`) y `docs/team-workflow.md` (orden de revisión: primero la propuesta, después la spec).

## 16. ¿Por qué OpenSpec y no otro?

**⏱ 11:04 – 11:10 · 6 min**

Ceremonia: los pasos y papeles que hay que cumplir antes de ponerse a trabajar. Artefactos de planificación: los archivos que forman el plan (propuesta, specs, diseño y tareas).

Comprobado en la documentación de OpenSpec 1.17.0. Orden de creación: `docs/concepts.md` (proposal «requires: []»; specs y design «requires: [proposal]»; tasks «requires: [specs, design]»). Sin fases: `docs/opsx.md` («Actions, not phases — create, implement, update, archive — do any of them anytime»; «Dependencies are enablers — they show what's possible, not what's required next»; «Update specs/design/tasks during implementation»). Ajuste de los demás archivos: la skill `openspec-update-change` (comando `/opsx:update`) «keeps them coherent in any direction (a design edit may ripple back to the proposal). It never edits code. Every edit is confirmed with you first».

Spec Kit, Kiro y BMAD se nombran solo como ejemplo; de Spec Kit, la propia documentación de OpenSpec lo describe así: «Thorough but heavyweight. Rigid phase gates, lots of Markdown, Python setup» (README, fuente interesada).

Estrellas a 16-11-2026. Descargas de npm del 3-11 al 2-12-2026 (incluyen las automáticas). Fuentes en `propuestas/competidores.md`.

La última frase enlaza con el primer requisito de la 14: «se escribe siempre».

## 17. La configuración

**⏱ 11:10 · de paso**

Todo lo que sigue está comprobado ejecutando OpenSpec 1.17.0: las pantallas son copia de lo que sale en el terminal.

## 18. Dos niveles: tu usuario y el repositorio

**⏱ 11:10 – 11:12 · 2 min**

Comprobado en OpenSpec 1.17.0. La configuración de usuario está en `%APPDATA%\openspec\config.json` (en Windows). Tras el paso 1 queda así: `"profile": "custom", "delivery": "skills", "workflows": ["new", "continue", "apply", "update", "sync", "archive"]`.

Los comandos van a desaparecer: lo dice el registro de cambios de la 1.17.0 («Command files are deprecated and go away in OpenSpec 2.0; your skills stay and do the same work»). Por eso enseñamos ya solo skills.

`docs/cli.md`: «To apply those selections to project files, run `openspec update`». Por defecto, OpenSpec instala seis acciones (propose, explore, apply, update, sync, archive) como skills y como órdenes a la vez.

## 19. Qué quieres configurar

**⏱ 11:12 – 11:14 · 2 min**

La configuración es de tu usuario, así que da igual la carpeta desde la que se lance. El repositorio solo importa en el paso 5 (`openspec init` o `openspec update`). En la pantalla se lanza desde el repositorio, pero no es necesario.

Arriba, lo que hay ahora: por defecto, *both* (skills y órdenes) y las seis acciones básicas. Flechas para moverse, Intro para elegir.

## 20. Cómo se instala: solo skills

**⏱ 11:14 – 11:16 · 2 min**

«Delivery» es cómo le llega OpenSpec a la IA: como skills, como órdenes o de las dos formas.

## 21. Qué acciones: las seis nuestras

**⏱ 11:16 – 11:18 · 2 min**

Qué hace cada pulsación: Espacio desmarca Propose; flecha abajo; Espacio desmarca Explore; flecha abajo; Espacio marca New; flecha abajo; Espacio marca Continue. Apply, Update, Sync y Archive ya venían marcadas: no se tocan. Intro confirma la lista entera, así que solo se pulsa al final. Ojo con las teclas a (marca todas) e i (invierte la selección).

Quedan seis: new, continue, apply, update, sync y archive. Comprobado en el código de la 1.17.0: si se marca archive, OpenSpec añade sync por su cuenta, porque archivar la necesita.

## 22. Guardar y no aplicar todavía

**⏱ 11:18 – 11:20 · 2 min**

Comprobado en el código de la 1.17.0: la pregunta final solo sale si en la carpeta desde la que se lanza hay una carpeta `openspec/`. Fuera de un repositorio con OpenSpec, el comando acaba sin preguntar.

Ojo: la pregunta sale como «(Y/n)». La letra mayúscula es la respuesta por defecto, así que Intro sin más responde que sí.

El resumen dice lo que cambia: de *both* a *skills*, de perfil *core* a *custom*, y qué acciones entran y salen.

Si se responde que sí, OpenSpec hace el paso 5 por su cuenta, pero solo en este repositorio. Lo hacemos a mano para que se vea, y porque es lo que habrá que repetir en cada repositorio.

## 23. Iniciarlo en un repositorio nuevo

**⏱ 11:20 – 11:22 · 2 min**

Comprobado ejecutando la 1.17.0 sobre una copia limpia del ADTR, con el perfil del curso ya guardado: `init` lee el perfil, así que crea directamente las seis skills (y ningún comando). No hace falta `openspec update` después.

`--tools opencode` le dice para qué herramienta preparar las skills. Sin esa opción, pregunta con una lista.

Ojo con el «Getting started»: OpenSpec lo escribe igual para todas las herramientas. En OpenCode las skills se lanzan con `@`: `@openspec-new-change informar-tipo-marginal`.

Crea también `openspec\config.yaml` con `schema: spec-driven` y ejemplos comentados: es el archivo cuyo contenido sustituimos en el paso 7.

## 24. Aplicarlo en un repositorio con OpenSpec

**⏱ 11:22 – 11:23 · 1 min**

La nota «missing 2 core workflows» es solo un aviso: hemos quitado propose y explore a propósito.

Esta orden hay que lanzarla en cada repositorio, y también después de actualizar OpenSpec.

## 25. Comprobar la instalación

**⏱ 11:23 – 11:25 · 2 min**

`/b` muestra solo los nombres, uno por línea. Si aparece `openspec-propose` u `openspec-explore`, es que `init` o `update` se lanzaron antes de cambiar el perfil: vuelve a lanzar `openspec update`.

Comprobado ejecutando la 1.17.0: quedan estas seis carpetas, cada una con su `SKILL.md`. La carpeta `.opencode\commands\` queda vacía.

## 26. Lo que queda en el repositorio

**⏱ 11:25 – 11:26 · 1 min**

Comprobado ejecutando la 1.17.0 con OpenCode: tras `openspec update` quedan exactamente estas seis carpetas, cada una con su `SKILL.md`, y no queda nada en `.opencode\commands\`.

Qué hace cada una, según `docs/commands.md`: new «Start a new change scaffold»; continue «Create the next artifact based on dependencies»; apply «Implement tasks from the change»; update «Revise a change's planning artifacts and keep them coherent»; sync «Merge delta specs into main specs»; archive «Archive a completed change».

## 27. Las reglas del proyecto

**⏱ 11:26 – 11:30 · 4 min**

Al acabar, pausa hasta las 12:00 (no hay diapositiva de pausa).

El original está en `curso-openspec/entregables/openspec.yaml` del repositorio del curso; en la red de la casa, en la ruta de la diapositiva. Lleva dos cosas: `rules` para proposal, specs, design y tasks, y `operations.apply.guidance` para que `apply` haga una tarea por sesión.

El fichero del curso es un ejemplo de uso, un punto de partida. No es de infraestructura: nadie de fuera lo impone ni lo mantiene. Cada proyecto decide sus reglas, las cambia cuando quiere y responde de ellas.

Comprobado en la 1.17.0: las reglas le llegan al modelo justo al escribir cada artefacto, tanto desde `new` como desde `continue`. Probado con OpenCode 2.4.3 y Qwen 3.8 27B el 4-12-2026: en los cuatro artefactos preguntó, dijo lo que decidía y avisó de la sesión nueva.

En la red se llama `config.yaml`, igual que el del proyecto; en el repositorio del curso, `openspec.yaml`. Se copia el fichero entero encima del que ya tiene el proyecto. El `config.yaml` que crea OpenSpec al iniciar el proyecto solo trae `schema: spec-driven` y ejemplos comentados: no se pierde nada al sustituirlo.

## 28. El ciclo de vida de un cambio

**⏱ 12:00 · de paso**

El bloque 2 tiene algo de holgura: unos 8 minutos de preguntas al final. Si las preguntas llegan antes, se recortan de ahí.

Todo el bloque sigue el mismo ejemplo: informar del tipo marginal en `TarifaImpuesto`.

## 29. Un cambio bien dimensionado

**⏱ 12:00 – 12:10 · 10 min**

Esto se decide antes de abrir OpenCode. Es la decisión que más pesa: un cambio que son tres no hay specs que lo arreglen.

El tamaño no se mide en ficheros ni en tareas, sino en intenciones. Un cambio grande con un solo porqué es un cambio; uno pequeño con dos porqués son dos. Las tres viñetas son el criterio del curso: un único porqué, ninguna parte que sirva por separado, y un bloque que se revisa, se archiva y se revierte entero.

La cita es de la documentación de OpenSpec 1.17.0 (`docs/writing-specs.md`, «Right-size the change»), traducida. El original: «If describing the change needs a lot of "and also," that's the signal to split it. Signs a change is too big: the proposal's scope reads like a list of unrelated features; reviewing it would take an afternoon, so nobody will; two people couldn't work on it without colliding; half the tasks could ship on their own». La misma página empieza así: «A good change has one intent you can say in a sentence».

Ojo con «no el volumen»: la documentación sí da una señal de volumen, la de la tarde de revisión. Si un cambio con un solo porqué no se puede revisar en un rato, se busca por dónde partirlo en pasos que sirvan por separado.

Lo contrario también pasa, y lo dice la misma página: para corregir una errata de una línea no hacen falta tres requisitos y un documento de diseño. El papeleo, en proporción a lo que está en juego.

`skip_specs: true` va en el `.openspec.yaml` de la carpeta del cambio. Sin él, `openspec validate` rechaza un cambio sin specs; con él, el estado muestra `[~] specs (skipped…)` y se pasa al design. Las instrucciones del proposal le piden al modelo que lo ponga cuando no cambia el comportamiento, pero puede olvidarlo: por eso «debería» y por eso se comprueba (`docs/cli.md`, receta 5 de `docs/examples.md`).

Si salen varios cambios, cada uno lleva su nombre y se hacen en orden cuando uno se apoya en otro.

## 30. Cómo le vamos a llamar

**⏱ 12:10 – 12:16 · 6 min**

Las reglas de la izquierda son las que comprueba la 1.17.0 al crear el cambio (`openspec new change`). Los mensajes de error salen en inglés, por ejemplo «Change name must be lowercase (use kebab-case)».

Lo de las tildes es lo que más va a fallar en español: `cálculo` o `año` dan error.

Las skills se lanzan con `@`: en OpenCode 2.4.3, una skill se carga a mano mencionándola en el mensaje como `@id-de-la-skill` («To load a skill yourself, mention it in your prompt as @skill-id», documentación de OpenCode). Con `/` se lanzan los comandos, y aquí no hemos instalado ninguno.

El nombre se pone siempre al lanzar la skill. Así no hay pregunta al principio y el nombre lo decide la persona, no el modelo.

Los ejemplos de la documentación empiezan por un verbo: *add-dark-mode*, *rate-limit-login*, *migrate-sessions*.

El nombre se queda para siempre: al archivar, la carpeta pasa a `changes/archive/` con la fecha delante.

## 31. El proposal: te pregunta antes de escribir

**⏱ 12:16 – 12:26 · 10 min**

El diálogo de la derecha es real, abreviado: ensayo del 4-12-2026 con OpenCode 2.4.3 y Qwen 3.8 27B (en el ensayo el cambio se llamaba `tipo-marginal`). Preguntó también cómo exponerlo (un método nuevo o cambiar `calcularCuota`) y el nombre de la capacidad.

De serie, `new` solo crea la carpeta y deja una pregunta ambigua al final. Las reglas del `config.yaml` hacen que el modelo pregunte lo importante, decida el resto diciendo qué ha decidido, te mande a leer el archivo y te avise de cuándo abrir sesión nueva.

Por qué sesión nueva: entre sesiones solo pasa lo que está en archivos. Lo que se haya dicho en el chat y no esté en el proposal se pierde.

Cómo saber que se ha creado: `openspec status --change informar-tipo-marginal` muestra `[x] proposal`. Ojo: también lo marca con el archivo vacío; que exista no quiere decir que esté bien.

## 32. Specs, design y tasks: una sesión cada uno

**⏱ 12:26 – 12:36 · 10 min**

Las preguntas de la tabla son reales, del ensayo con Qwen del 4-12-2026. Una o dos por artefacto: lo que el anterior dejaba sin cerrar. En cada uno dijo además qué había decidido sin preguntar (en las tasks: dos tareas, una por fase; el estilo de los tests; el comando para comprobarlo).

`continue` escribe un solo artefacto y se para. El orden lo marca OpenSpec: después del proposal, specs; después, design; las tasks necesitan los dos.

Las instrucciones de OpenSpec piden que cada tarea diga cómo se comprueba que está hecha (un test, un comando). Si alguna no lo dice, es lo primero que se corrige.

Al aprobar las tasks, el aviso cambia: «La planificación está completa. Abre una sesión nueva y lanza `@openspec-apply-change informar-tipo-marginal`».

## 33. Apply: una tarea por sesión

**⏱ 12:36 – 12:46 · 10 min**

La parada tras cada tarea la pone el `config.yaml` (`operations.apply.guidance`): cada sesión de `apply` hace una tarea y se detiene. Entre sesiones, lo único que pasa son las casillas de `tasks.md`.

Además, `apply` se para de serie si una tarea no está clara, si el diseño no encaja con lo que encuentra o si hace falta más de lo que dice la spec. Entonces pregunta.

El commit lo haces tú, no el modelo: el código de la tarea y su casilla `[x]` en el mismo commit. Así el historial dice qué tarea trajo cada cambio de código.

Ojo: marca la casilla al terminar la tarea, antes de que la revises. Por eso la revisión se hace antes de abrir la sesión siguiente.

`update`, según `docs/commands.md`: «Revise a change's existing planning artifacts and keep them coherent with one another. Planning artifacts only - it never edits code».

## 34. Cuándo se archiva

**⏱ 12:46 – 12:54 · 8 min**

Archivar no es «he terminado de programar». Es «esto ya es lo que hace el sistema». Por eso se archiva justo antes del pase a producción. La excepción es lo que aún no es estable, como un hotfix: puede pasar a producción sin archivar, y se archiva después.

Tras archivar, push a desa y a prep: solo el push, sin hacer el pase.

Si ya se hizo un sync a mano (diapositiva siguiente), las specs ya están al día: a la invitación de sincronizar se le dice que no.

La documentación recomienda archivar después de entregar, para que las specs avancen solo con trabajo entregado (`docs/team-workflow.md`). Archivar justo antes del pase busca lo mismo: que lo archivado sea lo que va a producción.

Comprobado en la skill de la 1.17.0: antes de mover la carpeta, compara las specs del cambio con las de `openspec/specs/` y ofrece «Sync now (recommended)» o «Archive without syncing». Si se elige no sincronizar, la carpeta se archiva pero `openspec/specs/` no cambia. La sincronización la hace el modelo, no un programa: por eso se revisa.

Avisa si quedan tareas sin marcar y pide confirmación. La fecha de la carpeta es la del día en que se archiva.

## 35. Sync: solo para la excepción

**⏱ 12:54 – 13:02 · 8 min**

Comprobado con la 1.17.0: con A sin archivar, `openspec validate B` avisa («MODIFIED and RENAMED operations require an existing spec») y `openspec archive B` se niega sin cambiar nada («Aborted. No files were changed.»). Archivando A y después B funciona sin sync.

Mientras un cambio espera a producción, `openspec/specs/` va por detrás de lo que se está desarrollando: lo acordado y aún sin archivar está en `openspec/changes/`.

Cómo saber si dos cambios dependen: si el segundo solo añade requisitos (`ADDED`), no depende de nadie; si modifica uno (`MODIFIED`), depende del cambio que lo escribió.

## 36. Otros workflows

**⏱ 13:02 · de paso**

Hasta aquí, las seis skills que hemos instalado. Ahora, las otras seis que trae la 1.17.0 y lo que cada proyecto puede cambiar.

## 37. Los seis que no hemos activado

**⏱ 13:02 – 13:10 · 8 min**

Comprobado en `docs/commands.md` de la 1.17.0. explore: «a no-stakes thinking partner: it reads your codebase, compares options, and sharpens a fuzzy idea into a concrete plan before any code gets written». propose: «Create a new change and generate planning artifacts in one step» (es el que trae por defecto el perfil *core*). ff: «Creates all planning artifacts at once». verify: «Does not block archive, but surfaces issues». bulk-archive: «Archive multiple completed changes at once. Handles spec conflicts between changes». onboard: «Creates an actual change with real artifacts. Implements actual work (small, safe changes). Archives the completed change».

Las skills se llaman `openspec-explore`, `openspec-propose`, `openspec-ff-change`, `openspec-verify-change`, `openspec-bulk-archive-change` y `openspec-onboard`.

Los pasos para activarlos son los de la configuración (diapositivas 19 a 22 y 24): en la lista de workflows se marca el que se quiera con Espacio.

## 38. Quitar el tarea a tarea

**⏱ 13:10 – 13:14 · 4 min**

Comprobado en la skill de `apply` de la 1.17.0: de serie, el paso 6 es «Implement tasks (loop until done or blocked)» y la norma, «Keep going through tasks until done or blocked». La parada tras cada tarea la pone solo `operations.apply.guidance`; sin ese bloque, vuelve el comportamiento de serie.

Las preguntas antes de cada artefacto y el aviso de sesión nueva son las `rules`: no dependen de este bloque.

Tiene sentido para cambios pequeños, con pocas tareas y fáciles de revisar de una vez.

## 39. Cada proyecto decide

**⏱ 13:14 – 13:18 · 4 min**

El mensaje: no hay una configuración buena para todos. La nuestra está pensada para empezar con cuidado; un equipo con práctica puede preferir menos preguntas o un `apply` de un tirón.

Lo de los workflows (qué skills se instalan) es de cada persona (`openspec config profile`) y se escribe en el repositorio con `openspec update`; lo del `config.yaml` es del repositorio. Los responsables del proyecto deciden las dos cosas y el resto se alinea con ellas.

Por qué hay que adaptarlo: las `rules` le llegan al modelo con cualquier workflow que escriba artefactos, también con `propose` y `ff`, que los escriben todos seguidos. Ahí las preguntas antes de cada uno y el «abre una sesión nueva y lanza continue» chocan con lo que hace el workflow. Lo mismo con `apply`: la parada tras cada tarea es del `config.yaml`, no de OpenSpec.

El `config.yaml` se lee cada vez: el cambio vale desde la siguiente skill que se lance, sin `openspec update`.

## 40. Para llevarte

**⏱ 13:18 – 13:22 · 4 min**

Vuelve a la pregunta del principio (diapositiva 2) y a las tres respuestas.

Material: la presentación en PDF y el `openspec.yaml`.

## 41. Preguntas

**⏱ 13:22 – 13:30 · 8 min**

Preguntas finales, por el chat de Zoom.
