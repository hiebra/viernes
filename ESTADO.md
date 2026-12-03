# Estado

## Cómo retomar en una sesión nueva (relevo del 2026-12-03, noche, antes de compactar)

1. **El curso es el viernes 4-12-2026, de 10:00 a 13:30** (pausa de 11:30 a 12:00), por Zoom, para unas 250 personas, las mismas del curso de OpenCode del jueves. Entregable: un **PPTX**. Queda la noche.
2. **Lee `CLAUDE.md` y `mapa.md`.** Reglas: **no adelantarse** (proponer, esperar el visto bueno, hacer) y **vocabulario llano** (júnior y gente sin exposición a la IA). Todo se guarda, se commitea y se sube a la rama `claude/loving-mendel-guzujc` de `hiebra/viernes`, **no a `main`**. **Solo escribe una sesión en la rama.** Este apartado manda sobre lo de abajo, que es cronológico.
3. **Tesis (cerrada):** lo acordado con la IA en un chat se pierde y la conversación se degrada cuanto más la necesitas («chat hell»); la salida es escribirlo antes en el repositorio (SDD) y tratar el chat como borrador. Herramienta: OpenSpec 1.17.0, con skills cargadas a mano. **En OpenCode (VDI) se cargan con `@openspec-...`; en Claude Code, con `/`.**
4. **HECHO y subido** (detalle en `curso-openspec/demos/LEEME.md`):
   - **La cadena** de cinco cambios de la solución a2j, validada con OpenSpec 1.17.0: `clasificar-clases`, `ficha-de-clase`, `migrar-clase`, `comprobar-migracion` (en `plan-b/`, se hace en directo) y `vaciar-clase-origen` (`MODIFIED` sobre el 3). Solo se especifica; no se aplica.
   - **El «hola mundo»** `tipo-marginal` en seis etapas (`demos/hola-mundo/etapas/`), hecho a mano de punta a punta (9 tests, archivado correcto).
   - **El `config.yaml` del usuario** (parada tras cada tarea con `operations.apply.guidance`; una sesión nueva por tarea), sin cambios, en `demos/ADTR/openspec/`.
   - **El guion de una página**, `curso-openspec/guion.md`: **tiene el visto bueno del usuario (2026-12-03, noche)**, tal como está: dos bloques, con la demo del «hola mundo» partida por la pausa. De los cuatro puntos de «Por decidir», el usuario no ha contestado expresamente al 2 (enseñar el contraejemplo de `platform`), al 3 (contar que el curso se hizo así) ni al 4 (los 10 minutos de adopción): **preguntárselo al enseñarle las diapositivas correspondientes, sin darlos por aprobados**.
5. **El ensayo con Qwen** (`demos/ensayo-qwen/`). Gasto autorizado por el usuario, **avisando cada dos dólares**; llevamos unos 0,06 USD (`coste.md`).
   - Se lanza así, con OpenCode 2.4.3 (`npm install @opencode/cli@2.4.3`) y OpenSpec 1.17.0 instalados en el scratchpad: `OPENCODE=<ruta>/opencode OPENSPEC=<ruta>/openspec python3 ensayar.py <nombre> --adtr <hiebra/jueves>/curso-opencode/demos/proyectos/ADTR --trabajo <carpeta temporal>`. La clave la inyecta el proxy.
   - Antes de lanzar otro, comprobar que no quedan procesos (`ps -ef | grep -E "ensayar|opencode"`).
   - **Qué hay que sacar del ensayo:** cuánto tarda cada paso (para ajustar las horas del guion), si el `apply` se detiene tras cada tarea, y si los artefactos salen en español. **Sospecha:** el encargo dice «escribe los artefactos en español» y Qwen lo entendió como «escríbelos ya» en vez de parar tras crear el cambio; si se confirma, cambiar la frase en `ensayar.py` y en el `LEEME.md` por «Los artefactos, en español».
   - **`ensayo-1` terminó entero (0,35 USD acumulados en total).** Tiempos: `new-change` con los cuatro artefactos, 229 s; tres sesiones de `apply`, 85, 92 y 91 s. En total, unos 8 minutos y medio de modelo. Final: `mvn test -B` con 12 tests y ningún fallo; `openspec archive` correcto (3 requisitos añadidos); `validate --strict` falla solo por los avisos de `SHALL`/`MUST`. Queda por hacer `ensayo-2` con el encargo corregido.
   - **Resultado de `ensayo-1`, en detalle:**
     - **La parada por tarea funciona con Qwen:** cada sesión de `apply` hizo una sola tarea y se detuvo con el mensaje de pausa (85 s y 92 s; una sesión nueva por tarea).
     - **`new-change` no se detuvo:** con el encargo actual escribió los cuatro artefactos de golpe (229 s). Confirmada la sospecha: la frase «escribe los artefactos en español» lo empuja a escribirlos ya. **Hay que cambiar el encargo** en `ensayar.py` y en `demos/LEEME.md`.
     - **Los artefactos salen en español, pero con «deberá» en lugar de `SHALL`/`MUST`:** `validate` normal pasa y `validate --strict` falla con avisos. Como el `config.yaml` del usuario no lleva `context`, la instrucción tiene que ir en el encargo: «en español, con SHALL y MUST en inglés».
     - **Qwen especificó también `calcularCuota`** (tres requisitos, incluido el comportamiento que ya existía). Eso contradice la frase del apéndice («la spec tiene un requisito y la clase hace más cosas»): el encargo debe pedir que se especifique **solo lo nuevo**, o en la demo se parte de la etapa `4-tasks` del plan B.
     - Qwen sacó tres tareas, no dos. Encargo propuesto para probar en `ensayo-2`: «@openspec-new-change tipo-marginal. Quiero que TarifaImpuesto informe del tipo marginal de una base: (…). No debe cambiar calcularCuota. Especifica solo lo nuevo. Los artefactos, en español, con SHALL y MUST en inglés.»
   - **Incidente del primer intento (`prueba-0`):** `openspec` no estaba en el `PATH` y el modelo salió del proyecto a buscarlo y lanzó scripts de `hiebra/platform`. Cortado; `platform` sin cambios. El script corta ahora si una herramienta toca `/home/user/`. Un commit anterior de esta rama conserva fragmentos de scripts de `platform` en el registro de ese intento; el usuario sabe que no se ha reescrito el historial y no ha dicho si quiere limpiarlo.
   - **Sesión del 2026-12-03, noche (tercera):** `ensayo-2` lanzado con el encargo corregido (ya cambiado en `ensayar.py`; el `LEEME.md` de las demos se cambia cuando el ensayo confirme que funciona). Herramientas instaladas en el scratchpad de la sesión (`herr/node_modules/.bin/`). Los tres repositorios de consulta están clonados en `/home/user/`.
   - **Intento no válido de `ensayo-2` (guardado en `resultados/prueba-2-perfil-core/`):** en una máquina nueva OpenSpec arranca con el perfil `core`, sin `openspec-new-change`; el modelo cargó `openspec-propose` sin avisar. **Antes de ensayar: `openspec config set profile custom`, `openspec config set delivery skills` y `openspec config set workflows '["new","continue","apply","archive","propose","explore"]'`.** `ensayar.py` corta ahora si faltan las skills. Lección para el VDI: comprobar que existe `ADTR/.opencode/skills/openspec-new-change`.
   - **`ensayo-2` terminó entero y bien (1,03 USD acumulados en total).** Con el encargo corregido (ya en `ensayar.py`, en `demos/LEEME.md` y en la diapositiva de la demo 1): `new-change` crea el cambio y se detiene sin escribir nada (24 s); cada `continue-change` escribe un solo archivo (81, 68, 41 y 46 s); cinco sesiones de `apply`, una tarea cada una (78, 60, 95, 76 y 86 s); `validate --strict` sin avisos; `mvn test -B` con 14 tests y ningún fallo; `archive` correcto (2 requisitos). **Tiempo de modelo:** demo 1, unos 4 minutos y medio; demo 2, unos 6 minutos y medio con cinco tareas. Caben en los 25 y 20 minutos del guion. **Pendiente de decidir con el usuario:** (a) Qwen sacó cinco tareas (dos son solo de comprobar): o se aceptan cinco conversaciones, o en la demo 1 se le pide que las junte, o se añade al encargo «como mucho tres tareas»; (b) la spec salió con dos requisitos, así que la frase del apéndice («la spec tiene un requisito…») conviene decirla sin número; (c) tradujo los títulos de la propuesta y `archive` da un aviso que no bloquea: se puede añadir al encargo «los títulos de las secciones, en inglés».
6. **EN CURSO, con el visto bueno del usuario (2026-12-03, noche): el borrador HTML**, `curso-openspec/presentacion.html`. Montaje aprobado: un solo archivo con el molde del jueves y del apéndice; sigue el guion fila a fila (unas 40 diapositivas); un color por tramo; cada demo con una diapositiva de pasos y otra de «qué mirar»; los tres puntos sin contestar del guion van como diapositivas marcadas «por decidir»; la frase del apéndice, en las notas de la demo 2. Después: repaso diapositiva a diapositiva → PDF y PPTX con las herramientas de `hiebra/jueves` → chuletas por demo en `demos/dia/` → ensayo del usuario en el VDI.
   - **HECHO (2026-12-03, noche): primer borrador completo, `curso-openspec/presentacion.html`, 47 diapositivas, ninguna desbordada** (comprobado con `todas.js` del jueves; el «3» que da en todas es el pie). **Pendiente: que el usuario lo repase diapositiva a diapositiva.** Decisiones tomadas al escribirlo, por confirmar: título «Que lo acordado con la IA no se pierda»; un color por tramo (problema, salida, herramienta, demos, «las dos cosas que hay que aprender», «usarlo aquí»); «contexto» se explica como «la mesa de trabajo de la IA»; el *chat hell* se dice «el infierno del chat», solo en las notas; `sync` solo en las notas. Marcadas «Por decidir»: la 15 (este curso se ha hecho así), la 36 (contraejemplo de `platform`) y la 40 y la 41 (cuándo se archiva). La diapositiva 2 («Ayer y hoy») lleva el «diff» con el jueves.
   - **Respuestas del usuario (2026-12-03, noche): «sí a las tres».** (1) El encargo no limita las tareas: si salen más de tres, en la demo 1 se le pide en directo que las junte (nota en la diapositiva 23; la frase irá en la chuleta). (2) La frase del apéndice se dice sin número: «Fijaos: la spec solo habla de lo nuevo y la clase hace más cosas. Eso es el código antiguo; el detalle está en el apéndice.» (cambiada en `demos/LEEME.md` y en las notas de la diapositiva 27). (3) El encargo termina ahora «Los artefactos, en español, con los títulos de las secciones y SHALL y MUST en inglés.» (cambiado en `ensayar.py`, `demos/LEEME.md` y las diapositivas de las demos 1 y 3). Se está comprobando con un ensayo corto, `ensayo-3` (script en el scratchpad), que prueba además la frase para juntar tareas.
     - **Observación del usuario al hilo del título (2026-12-03, noche): «Las ventajas de OpenSpec no se limitan a salir del chat hell, ¿no?»** Respuesta de Claude: no. La documentación se presenta como «una capa ligera de acuerdo entre tú y tu IA» y resume la idea en «agree first, then build confidently» (`docs/overview.md`); sus cuatro ventajas declaradas: detectar el malentendido antes de que cueste, el plan y el código en el mismo repositorio (el porqué, seis meses después), cambios revisables, y que sirve para código que ya existe. El `README.md` añade: orden (una carpeta por cambio), sin fases rígidas y sin atarse a una herramienta. El borrador toca casi todas, pero repartidas y sin nombrarlas como ventajas; el *chat hell* es el gancho, no todo el beneficio. **Propuesta de Claude, pendiente de respuesta:** título centrado en «acordar antes de programar» y una diapositiva nueva «Lo que ganamos» en el tramo de la salida, con el *chat hell* como primera de cinco ventajas.
     - **Título, segunda vuelta (2026-12-03, noche):** «Primero acordar, después programar» tampoco le vale: «tiene que haber diez formas mejores de expresar la idea». Claude le da diez, todas con el subtítulo «Desarrollo guiado por specs con OpenSpec 1.17.0»; sus preferidas: «Medir dos veces, cortar una», «Que conste por escrito» y «Lo que no está escrito, la IA se lo inventa». Pendiente de que elija.
     - **Título, tercera vuelta (2026-12-03, noche):** el usuario apunta a **la idea de «poner orden»**. Claude la ve como el mejor paraguas (cubre todas las ventajas, no solo el chat) y propone «Poner orden en el trabajo con la IA» (preferida), «Un sitio para cada cosa», «Con orden y concierto» y «Programar con la IA, pero con orden»; y, si le gusta, usar el orden como hilo: dónde (un sitio para cada cosa), cuándo (acordar antes de programar, un paso cada vez) y cuánto (cambios pequeños). Pendiente de que elija.
     - **Título, propuesta del usuario (2026-12-03, noche): «Atando corto a la IA con OpenSpec».** Opinión de Claude: es la mejor hasta ahora (llana, con gracia, y «corto» vale dos veces: rienda corta y pasos y cambios cortos). Dos matices que le ha dicho: en infinitivo suena más natural («Atar corto a la IA»), y la rienda corta es la forma de usarlo del departamento (parada tras cada tarea, skills cargadas a mano), no la filosofía de OpenSpec, que se define como flexible («fluid not rigid», «enablers, not gates»); conviene decirlo así. Pendiente de que confirme la forma exacta. Si se elige, cambia en la portada, la pestaña y el pie, y la idea debe asomar en las diapositivas 21, 26 y 29 y en el cierre.
     - **TÍTULO DECIDIDO (usuario, 2026-12-03, noche): «Atando corto a la IA con OpenSpec», con gerundio.** Condiciones: **no repetir la idea en el resto de la presentación** («demasiado intenso») y **necesita un gran subtítulo**. Claude le da opciones de subtítulo; pendiente de que elija. Sin aplicar todavía. Al aplicarlo: portada y pestaña del navegador; el pie de las diapositivas no debe llevar el título (propuesta: solo «OpenSpec 1.17.0»).
     - **SUBTÍTULO DECIDIDO (usuario, 2026-12-03, noche): «Cómo poner orden con SDD: Desarrollo guiado por especificaciones».** Portada completa: título «Atando corto a la IA con OpenSpec» y ese subtítulo. Sin aplicar hasta que lo diga. Al aplicarlo: portada, pestaña del navegador, notas de la portada (explicar SDD: siglas en inglés de *spec-driven development*) y pie solo con «OpenSpec 1.17.0». Para cuando se llegue a la diapositiva 12: debe presentar «SDD» y «especificaciones» con las mismas palabras que la portada (ahora dice «desarrollo guiado por specs»).
     - **Corrección del usuario a las notas de la portada (2026-12-03, noche):** la especificación no dice qué debe hacer «el programa», sino **«el código generado por el agente»**. Notas propuestas: «Una especificación es un texto que dice qué debe hacer el código generado por el agente.» Claude pregunta si la corrección vale también para las demás definiciones de spec (diapositivas 12 y 18, `guion.md`) y si «el agente» sustituye a «la IA» en general o solo aquí. Sin aplicar.
     - **Usuario (2026-12-03, noche): «No está mal usar specs».** Claude lo entiende así: la palabra «specs» vale en el curso; la portada dice «especificaciones» una vez, por el subtítulo, y el resto puede seguir con «spec» y «specs» (la diapositiva 12 no tiene que cambiar «desarrollo guiado por specs»). **Confirmado por el usuario: «pero no en la portada».** Regla: en la portada (diapositiva y notas), «especificación» y «especificaciones»; en el resto, «spec» y «specs». Pendiente de que conteste a las dos preguntas abiertas (cambiar «el programa» en los otros cuatro sitios; «el agente» o «la IA»).
     - **Portada, nueva vuelta (usuario, 2026-12-03, noche):** «Atar igual cabe en una línea» y subtítulo nuevo: **«Cómo poner orden en tu repositorio con SDD (Spec Driven Development)»**. Medido: «Atar corto a la IA con OpenSpec» cabe en una línea al tamaño normal (1078 de 1120 px); «Atando…» no (1182 px; habría que bajar la letra o partirlo en dos líneas). Vista previa enseñada con «Atar…» en una línea. Pendiente de que confirme infinitivo o gerundio y dé el visto bueno para aplicarla.
   - **`ensayo-3` (corto, hasta `tasks.md`; 1,28 USD acumulados):** con «los títulos de las secciones … en inglés», la propuesta sale con `## Why` y `## What Changes` (se quita el aviso de `archive`) y `validate --strict` pasa, **pero `tasks.md` salió entero en inglés** (en `ensayo-2`, con el encargo anterior, salió en español). Es una sola muestra. **Pendiente de que el usuario decida:** volver al encargo de `ensayo-2` (recomendación de Claude: todo en español y un aviso que no bloquea) o mantener el nuevo. Mientras no conteste, el encargo nuevo sigue en `ensayar.py`, `demos/LEEME.md` y las diapositivas 22 y 37. **La frase para juntar tareas funciona** (probada sobre esa sesión: de 3 a 2 tareas en 27 s, solo toca `tasks.md`, `validate --strict` pasa): «Son demasiadas tareas. Júntalas en dos en tasks.md: el método y los tests. No cambies nada más.» Va a la chuleta de la demo 1.
   - **REPASO DIAPOSITIVA A DIAPOSITIVA: la 1 está cerrada y aplicada; vamos por la 2.** **Portada definitiva (visto bueno del usuario, 2026-12-03, noche):** título «Atar corto a la IA con OpenSpec» (infinitivo, en una línea), subtítulo «Cómo poner orden en tu repositorio con SDD (Spec Driven Development)», versión en la línea pequeña de arriba y pie solo con «OpenSpec 1.17.0». La idea de «atar corto» **no se repite** en el resto. En la portada y sus notas se dice «especificación»; en el resto, «spec» y «specs». Las notas de aquí abajo sobre el título son el camino hasta esa decisión. Se enseña cada diapositiva con sus notas, se apuntan aquí los cambios que pida el usuario y se aplican cuando él lo diga.
   - **Notas del repaso (sin aplicar hasta que el usuario lo diga):**
     - **Diapositiva 1:** el título «Que lo acordado con la IA no se pierda» **NO le vale** al usuario. Claude le propone alternativas; pendiente de que elija. El título está también en el `<title>` del HTML y en el pie de todas las diapositivas («OpenSpec 1.17.0 · Escribir antes de programar»).
   - **El «diff» con el jueves (idea del usuario, 2026-12-03, noche):** la presentación del jueves parece incompleta y esta la completa; el jueves se repite la semana que viene ante otras 400 personas. Pidió valorarlo como apéndice, quizá como un cambio. **Propuesta de Claude, pendiente de su respuesta:** esta noche solo la diapositiva de las 10:00 con ese enfoque (jueves: cómo dejo de repetirle lo mismo a la IA; viernes: dónde queda lo acordado); después del curso, un apéndice de tres o cuatro diapositivas para la presentación del jueves (el plan se queda en el chat, la demo de la migración que quedó a medias, «y después qué»), y hacerlo como un cambio de OpenSpec la semana que viene. No hacer nada de esto sin su visto bueno.
7. **Repositorios de consulta** (solo lectura; hay que volver a añadirlos a la sesión): `hiebra/jueves` (rama `claude/fervent-hamilton-73do8w`), `hiebra/platform`, `hiebra/knowledge-base`.
8. **El apéndice va aparte** (decisión del usuario, 2026-12-03, noche): la sesión 1 hizo `curso-openspec/apendice/` («El código que ya teníamos»: qué hacer con el código anterior a las specs; HTML, PPTX y PDF). **No se mete en la presentación principal ni cambia el guion.** Lo único que entra: una frase al archivar el «hola mundo» (demo 2), que ya está en el paso 6 de `demos/LEEME.md` y debe ir también en las notas del orador y en la chuleta de esa demo: **«Fijaos: la spec tiene un requisito y la clase hace más cosas. Eso es el código antiguo; el detalle está en el apéndice.»**
9. **Aparcado, no actuar:** todo lo de la wiki (los dos bloques marcados más abajo).
10. **Pendiente del usuario en el VDI:** activar el flujo ampliado (`openspec config profile`), comprobar que `openspec --version` responde en el shell que usa OpenCode, y probar los comandos de PowerShell del `LEEME.md`, que aquí no se han podido ejecutar.
11. **Sin revisar por el usuario:** la cadena y el «hola mundo». Decisiones tomadas al escribirlos, en el apartado «Cadena y "hola mundo" escritos». Los artefactos de la cadena están pendientes de un repaso de vocabulario.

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
- **El curso va más allá de OpenSpec** (dicho el 2026-12-03). **Tesis del usuario:** hablar del *vibe coding* (incluye el modo plan/chat de OpenCode) y del **SDD como vía de escape del «chat hell»** (término del usuario); el **repositorio como base de conocimiento** y el SDD como respuesta, con argumentos sólidos. Pidió crítica honesta.
- **Crítica de Claude (2026-12-03), pendiente de respuesta del usuario:**
  1. El modo plan no es *vibe coding* (que es aceptar código sin leerlo); es pensar antes de actuar. El problema no es el modo, es **dónde queda el plan**: en el chat (se pierde) o en archivos (versionados y revisables). Propuesta: «chat hell» = conocimiento y decisiones atrapados en la conversación; el SDD es el modo plan escrito en el repositorio y revisado.
  2. OpenSpec se usa **desde el chat** (`/opsx:*`): no se escapa del chat, se escapa de que el chat sea el único sitio donde vive lo acordado. La documentación lo dice así (`faq.md`: «When the requirements live only in a chat thread, the AI fills gaps with guesses»; `explore.md`: «not throwaway chat»; `faq.md`: limpiar el contexto y retomar con `/opsx:apply`).
  3. Riesgo de **«vibe speccing»**: specs que escribe la IA y nadie lee. El valor está en que la persona revise y decida sobre la spec (enlaza con «la IA entiende, la persona decide» de `jueves`).
  4. Para convencer a jefes de proyecto, decir **cuándo no usarlo** (arreglos de una línea, exploración) y sus costes (sobrecarga, specs que se desfasan del código, riesgo de cascada; OpenSpec dice ser «iterative not waterfall»). Argumentar con mecanismos (límite de contexto, sesiones que empiezan de cero, revisión, trazabilidad), no con cifras sin fuente.
  5. Distinguir capas del conocimiento en el repositorio: `AGENTS.md` y skills (cómo trabajamos, ya vistos en `jueves`), specs (qué hace el sistema), changes archivados (por qué cambió).
  6. Con un modelo pequeño (`qwen3.8-27b`) el SDD puede ayudar más (tareas pequeñas y contexto explícito), pero hay que comprobarlo en una demo, no afirmarlo.
  7. Los comandos `/opsx:*` están obsoletos en la 1.17.0: el curso debería apoyarse en conceptos y skills.
  8. Este mismo curso se está haciendo con ese método (`CLAUDE.md`, `ESTADO.md`, sesiones que se retoman): posible ejemplo real.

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

#### Anotaciones del usuario a la crítica (2026-12-03; se revisan todas juntas cuando avise de que ha terminado)

1. Sobre «el modo plan es justo lo contrario del vibe coding»: él lo ve más como **«un primer paso hacia el camino correcto»**. Hay que argumentar a dónde no llega ese primer paso y por qué no es suficiente en un **entorno crítico con 3 millones de sentencias SQL**.
2. Sobre «conocimiento y decisiones atrapados en la conversación»: **en una conversación que se va degradando más según la vas necesitando más (suena a relación tóxica)**.
3. Sobre «puedes limpiar el contexto, abrir otra sesión y retomar con `/opsx:apply`»: **ese es el punto: no se escapa del chat, pero sí del *hell*, de su toxicidad. El chat cambia de rol y pasa a ser un artefacto efímero** (como una transacción sin consolidar de una base de datos, o la memoria local de un método en la pila de llamadas).
4. Sobre «con un modelo pequeño como `qwen3.8-27b`, el SDD probablemente ayude más»: **que se vea en la demo va a ser mucho pedir, pero parece indiscutible que es más necesario**. Quizá haga falta **alguna fuente o alguna prueba hecha con ese modelo y con uno de Anthropic, para comparar**.
5. Sobre «apoyaría el curso en los conceptos y en las skills, no en los comandos»: **sin duda, y será mejor marcar los tiempos invocándolas explícitamente**. La mejor lucha contra el *chat hell* es usar **`openspec-new-change`, `openspec-continue-change` y un `openspec-apply-change` tuneado para que se pare en cada tarea** (el usuario lo tiene funcionando).
6. Sobre «`AGENTS.md` y las skills dicen cómo trabajamos»: **quizá recomendemos un `AGENTS.md` específico para los repositorios que usen OpenSpec**, que es opcional.
7. Sobre «`AGENTS.md` y las skills dicen cómo trabajamos»: **hay que valorar la posibilidad de usar una skill que favorezca el paso a paso**: `new-change`, `continue-change`, `apply-change` (tarea a tarea).
8. Sobre las dos citas de la documentación («When the requirements live only in a chat thread, the AI fills gaps with guesses», `faq.md`; la exploración como base de la propuesta, «not throwaway chat», `explore.md`): **esto hay que recogerlo en la presentación**.
9. Sobre «el riesgo de *vibe speccing*» (specs que escribe la IA y nadie lee): **esto también hay que recogerlo en la presentación**.
10. Sobre «di también cuándo no conviene; un cambio de una línea o una exploración no necesitan spec»: **él apuntaría a la opción `skip_specs`, si encontramos ventajas realistas de usar siempre OpenSpec (para todos los cambios)**. Lo considera **muy importante**, porque habría que reflejarlo en el `AGENTS.md` y, quizá, usar una skill específica para personalizar OpenSpec para el departamento o para un proyecto concreto. (Por comprobar en las fuentes de la 1.17.0: qué es exactamente `skip_specs` y cómo se configura.)
11. Sobre «*iterative not waterfall*»: **esencial**. Y aquí entroncaría un tema que **HAY QUE ENSEÑAR: la dimensión de cada cambio y cómo obtenerla**. Qué es un cambio y qué son dos. Cómo conocer la diferencia. Cómo evitar cambios con una dimensión incorrecta.
12. Sobre «argumentar con cómo funcionan las cosas» y «el repositorio guarda el conocimiento en capas»: **estaría bien tener un ejemplo del comportamiento del modelo para la misma iteración con un repositorio especificado frente a uno sin especificar**. Si se pudiera demostrar cómo eso permite no caer en la toxicidad del *chat hell*, «sería la pera».

#### Temas que el curso debe responder (anotados aparte por el usuario)

- **Funcionalidad anterior a la adopción de OpenSpec** (2026-12-03): hay que dar una respuesta a cómo se usa OpenSpec con lo que ya existía antes de adoptarlo. ¿Qué se puede hacer? ¿Cómo? (Fuente por revisar: `curso-openspec/fuentes/docs/existing-projects.md`.)
- **La dimensión de un cambio** (2026-12-03, anotación 11; el usuario lo marca como algo que HAY QUE ENSEÑAR): qué es un cambio y qué son dos, cómo conocer la diferencia y cómo evitar cambios con una dimensión incorrecta.

#### Evaluación franca de Claude (2026-12-03, a petición del usuario; pendiente de su respuesta)

**Veredicto:** la tesis es buena y hay material; lo que preocupa es la fecha, el alcance (son tres cursos en uno) y que lo más convincente que pide el usuario son pruebas cuyo resultado aún no se conoce.

Comprobado en las fuentes de la 1.17.0 al hacer la evaluación:

- **`skip_specs: true`** va en el `.openspec.yaml` del cambio y es para cambios **sin cambio de comportamiento a nivel de spec** (refactorizaciones, herramientas, documentación). Sin esa marca, `openspec validate` rechaza un cambio sin deltas. El cambio sigue teniendo proposal y tasks: no es un «modo ligero» (`docs/examples.md`, receta 5; `docs/cli.md`). La documentación dice «Match the ceremony to the stakes» (`docs/writing-specs.md`).
- **Skills generadas:** `openspec-propose`, `-explore`, `-new-change`, `-continue-change`, `-apply-change`, `-update-change`, `-ff-change`, `-sync-specs`, `-archive-change`, `-bulk-archive-change`, `-verify-change`, `-onboard` (`docs/supported-tools.md`). **`new` y `continue` no están en el perfil `core`** por defecto (que trae propose, explore, apply, update, sync y archive): hay que activar el flujo ampliado con `openspec config profile` y `openspec update`.
- **Skills editadas a mano:** con entrega `skills` o `both`, `openspec update` solo mira la versión registrada en el archivo; un archivo editado cuya versión coincide se deja, pero `--force` (o una versión nueva) lo reescribe. La documentación: «generated files are OpenSpec's to own — keep your own instructions elsewhere» (`docs/cli.md`). Afecta al `openspec-apply-change` tuneado del usuario.
- **Funcionalidad previa:** la respuesta oficial es no documentar lo que ya existe; se escriben specs solo de lo que se va a cambiar y crecen cambio a cambio; los documentos existentes son material para explorar, no specs que convertir; desaconseja rellenar hacia atrás (`docs/existing-projects.md`). `openspec/config.yaml` → `context:` para dar contexto del proyecto.
- **Tamaño del cambio:** «Right-size the change» en `docs/writing-specs.md` (una intención que cabe en una frase; señales de cambio demasiado grande) y el criterio de actualizar o empezar un cambio nuevo en `docs/workflows.md` y `docs/editing-changes.md`.

Riesgos señalados al usuario:

1. **Fecha sin confirmar** (el repositorio se llama `viernes` y hoy es jueves): si es mañana a las 10:00, no cabe todo lo anotado.
2. **Tres cursos en uno** (por qué: vibe coding, chat hell, SDD · la herramienta · la adopción en el departamento) y dos públicos. Hay que elegir qué va a fondo.
3. **Las pruebas (anotaciones 4 y 12)** pueden no dar el resultado esperado; «indiscutible» es en realidad «plausible». Deben hacerse antes y enseñarse en diapositiva, no en directo. Qwen por DashScope está disponible; el acceso a un modelo de Anthropic desde el entorno de Claude está sin comprobar.
4. **Un ciclo completo paso a paso no cabe en directo**: hacen falta estados preparados por etapa.
5. **«Siempre OpenSpec» y la skill tuneada** son decisiones de política del departamento; no recomendarlas sin haberlas probado en un proyecto real.
6. **Funcionalidad previa:** la respuesta honesta es incómoda con 3 millones de sentencias SQL (las specs cubrirán una parte mínima durante años).
7. **Versión:** se enseña la 1.17.0 con la 2.3.0 publicada el 2-12-2026.

Orden propuesto: fecha → ejemplo del usuario → guion de una página para su visto bueno → pruebas → diapositivas (repaso una a una) → demos y ensayo → PPTX.

#### Anotación del usuario a la evaluación: el legado y `nvk/llm-wiki` (2026-12-03)

- Sobre «OpenSpec no documenta el legado; solo hace que lo no documentado deje de crecer»: **hay que decirlo** en el curso.
- **Idea A del usuario:** que `nvk/llm-wiki` ingiera el código anterior a OpenSpec y que el `AGENTS.md` sepa qué está dónde.
- **Idea B del usuario:** que `nvk/llm-wiki` se actualice tras cada `archive-change` con `openspec/specs` y el archivo de cambios, y que el código fuente solo lo compile para lo anterior a OpenSpec.

Comprobado por Claude en `nvk/llm-wiki` (clon de solo lectura, v1.0.0, último commit del 25-10-2026):

- Es un conjunto de skills y comandos (instrucciones para el agente), **sin dependencias**: la compilación la hace el propio modelo con sus herramientas. Flujo: fuentes inmutables en `raw/` → artículos compilados en `wiki/` con referencias cruzadas y nivel de confianza → consulta, `lint`, auditoría. La verificación es solo humana («Human-only verification»).
- **Está pensado para bases de conocimiento de investigación** (web, artículos, PDF, tuits). Su ingesta de Git es para **repositorios de documentos** (specs, propuestas, docs; ejemplo `bitcoin/bips`), excluye binarios, y de una URL de repositorio extrae nombre, descripción y README. **No está diseñado para ingerir código fuente.**
- **OpenCode:** se instala como archivo de instrucciones por URL (se descarga en cada sesión: en el corporativo sin internet haría falta una copia local). El README lo llama «portable best-effort preset», sin prueba de calidad ligada a un modelo; el proyecto es «Claude-first». Por defecto la wiki vive fuera del proyecto (`~/wiki`); con `--local` vive en `.wiki/` dentro del proyecto.

Opinión de Claude (pendiente de respuesta): la separación en dos capas es coherente (specs: normativas y revisadas; wiki: descriptiva y compilada por la IA), pero (1) es una segunda herramienta nueva, sin probar con Qwen ni con código, en un curso que ya abarca demasiado; (2) una wiki del legado que nadie revisa es «vibe speccing» con otro nombre: debe presentarse como mapa, no como verdad; (3) la idea B duplica `openspec/specs`, que ya es el conocimiento consolidado (mejor enlazar que recompilar); (4) la frontera «código anterior a OpenSpec» no es estable, porque los cambios tocan archivos que ya existían; (5) para 3 millones de sentencias SQL, un inventario determinista hecho con un script encaja mejor con «los hechos, con código» del curso de OpenCode. Propuesta: contarlo como escalera (explorar antes de cada cambio → mapa en `AGENTS.md` y `context:` de `openspec/config.yaml` → inventario con script → wiki compilada como línea experimental).
- **Decisión del usuario (2026-12-03): `nvk/llm-wiki` se cita, si se cita, de forma residual.** «Aún no estamos preparados para eso.» Como mucho, para cubrir el hueco de la era anterior al SDD (el código previo a OpenSpec). No es una recomendación del curso ni entra en las demos.

#### Fecha y recorte (2026-12-03, tarde)

- **El curso es mañana, viernes 4-12-2026, a las 10:00** (dicho por el usuario el jueves 3 hacia las 19:50, hora peninsular). Quedan unas 14 horas, con la noche en medio.
- **Recorte propuesto por Claude, pendiente del visto bueno del usuario:**
  - **Fuera:** la comparación de Qwen con un modelo de Anthropic y la prueba con repeticiones de repositorio especificado frente a sin especificar (no da tiempo a hacerlas con rigor); la skill propia del departamento para personalizar OpenSpec; ejemplos de React; el ZIP de prácticas (se puede mandar después).
  - **Solo en diapositiva, sin demo:** `skip_specs` y la ceremonia proporcional, la escalera del legado (con `llm-wiki` de pasada), el `AGENTS.md` recomendado, la versión (1.17.0 frente a 2.x; skills y no comandos).
  - **A fondo:** el porqué (vibe coding, modo plan como primer paso, chat hell, el chat efímero), los conceptos de OpenSpec, el ciclo paso a paso con las skills, la dimensión del cambio y el riesgo de vibe speccing.
  - **Demos:** un solo ejemplo (el del usuario), con estados preparados por etapa. La prueba contra el chat hell que sí se puede enseñar en directo: **cerrar la sesión a mitad de un cambio y retomarlo en una sesión nueva sin perder nada**.
- **Falta:** el ejemplo del usuario y saber qué tiene ya funcionando en el VDI (OpenSpec 1.17.0, perfil ampliado, `openspec-apply-change` tuneado).

#### El ejemplo de las demos (dicho por el usuario el 2026-12-03, ~19:50)

- **Podría ser el mismo que el del curso del jueves** (migración de AduJava a JavaDit), que allí «se quedó completamente a medias».
- **Se conformaría con crear una especificación completa de la solución, pero superiterativa, con cambios bien dimensionados.**
- **Falta el proceso determinista inicial** que informa de qué clases se pueden migrar y cuáles no. No tenía claro en qué repositorio está: `hiebra/platform` o `hiebra/cc`.

Localizado por Claude (2026-12-03, clon de solo lectura de `hiebra/platform`, rama `main`, commit `5382cb7`):

- **Es el goal `mvn adujava:migrar`** del `adujava-maven-plugin`, en `hiebra/platform`, carpeta `sandbox/infra/adujava-maven-plugin/` (`MigrarMojo.java`, 174 líneas; `QueMigrar.java`, 791 líneas). **`hiebra/cc` no existe entre los repositorios accesibles**; el `README.md` del sandbox llama `cc` a su propio repositorio, así que parece el nombre antiguo de `platform`.
- **Qué hace** (según el `README.md` del sandbox y el código): para un repo AduJava, clasifica cada clase pública sin criterio del modelo. Primero mira sus dependencias de AduJava con los símbolos de OpenGrok: si usa alguna clase no MIGRADA, está **BLOQUEADA** (dice por qué clases y en qué métodos). Si no, por la forma del código (árbol de javac): **MIGRADA** si todos sus métodos públicos derivan, **REQUIERE CRITERIO** si llama a servicios y además hace algo, y **MIGRABLE** en otro caso, con su tamaño. Da totales, listas (`-Dlista=migrables|criterio|bloqueadas`) y la **ficha** de una clase (`-Dclase=<nombre completo>`): estado, tipo, API pública, métodos con lógica, dependencias, tests. **Necesita OpenGrok arrancado**: sin él, para.
- **La solución a2j completa** está en `sandbox/.opencode/`: comandos `a2j-analiza` (radiografía a partir de la ficha), `a2j-juzga` (para las que requieren criterio; la persona marca `// MIGRADA` o `// MIGRABLE`), `a2j-plan`, `a2j-aplica`, `a2j-revisa`; agentes `a2j-analista`, `a2j-migrador`, `a2j-revisor`; skills `a2j-servicio`, `a2j-vaciado`, `a2j-pruebas`; plugins `api-compat`, `pom-validator`; MCP `mcp-JavaDit` y `mcp-CodigoFuente`. Protocolo descrito en `sandbox/README.md` (sección de la solución a2j). Es bastante más que lo enseñado el jueves (`/a2j/migra`, `/a2j/comprueba`, skill `servicio-javadit`, `a2j/migrador`, `a2j/revisor`).
- **`hiebra/platform` ya trabaja con OpenSpec y con llm-wiki**: skills `openspec-*` en `.claude/skills/`, siete cambios en `openspec/changes/` (ninguno archivado; `openspec/specs/` vacío), `.wiki/` local y un `openspec/config.yaml` que define las dos memorias (OpenSpec es la fuente normativa; la wiki, la vista compilada; lo anterior a OpenSpec vive solo en la wiki) y una regla de `skip_specs` en el proposal. Su `CLAUDE.md` obliga a leer las specs antes de tocar código. Es experiencia real del usuario con lo que propone, en un repositorio pequeño.
- `hiebra/platform` sigue siendo de solo lectura: lo que se prepare para el curso va en `hiebra/viernes`.

#### Anotación del usuario: la cadena de cambios y su restricción (2026-12-03)

- Sobre «cadena de cambios, cada uno con una intención que cabe en una frase»: **tiene que formar parte de la prosa del curso: el concepto de cadena y la restricción**. Pregunta si no hay ahí algo de «*loosely coupled, highly cohesive*».
- **Respuesta de Claude (pendiente de su visto bueno):** sí, y sirve para este público.
  - **Alta cohesión:** todo lo que hay en un cambio sirve a una sola intención, que cabe en una frase sin «y además» (`docs/writing-specs.md`, «Right-size the change»: «A good change has one intent you can say in a sentence»; señales de cambio demasiado grande: el alcance parece una lista de funcionalidades sin relación, revisarlo llevaría una tarde, dos personas no podrían trabajar en él sin chocar, la mitad de las tareas podrían entregarse solas).
  - **Bajo acoplamiento:** cada eslabón se puede terminar y archivar solo (`docs/workflows.md`: empezar un cambio nuevo cuando «Original change can be marked "done" standalone»); dos cambios pueden tocar la misma spec sin conflicto si modifican requisitos distintos (`docs/concepts.md`).
  - **Matiz:** una cadena tiene orden, así que no es acoplamiento cero. Es acoplamiento **solo a través del contrato**: el eslabón siguiente depende de lo que el anterior dejó archivado en `openspec/specs/`, nunca de su conversación ni de su trabajo a medias (como depender de una interfaz y no de la implementación). Enlaza con la metáfora del usuario: cada eslabón es una transacción, archivar es consolidarla y la cadena es una sucesión de transacciones consolidadas.
  - **Dos pruebas para enseñar:** cohesión (¿cabe en una frase sin «y además»?) y acoplamiento (¿se puede archivar sin el siguiente? Si no, son un solo cambio mal partido).
  - **El fallo contrario:** trocear de más. Eslabones que solo tienen sentido juntos son un cambio («Match the ceremony to the stakes», `docs/writing-specs.md`).
  - **Límite de la analogía:** en el código, cohesión y acoplamiento hablan de lo que vive junto; en los cambios, de lo que cambia junto. Es el mismo principio aplicado en el tiempo.

#### Cuándo se archiva y cuándo se sincroniza (política del usuario, 2026-12-03)

- Corrección del usuario a la prueba de acoplamiento («¿se puede archivar sin el siguiente?»): **¿archivar o utilizar?** Hay que hablar en el curso de **cuándo son necesarios `sync` y `archive`**.
- **Política del departamento (dicha por el usuario):**
  - **Se archiva solo cuando el cambio sube (o ya ha subido) a producción**, y el archivado se lleva con push a los entornos previos (desarrollo y preproducción).
  - **Se sincroniza (`sync`) solo cuando hay que archivar un cambio que depende de otro que no se ha archivado.**
- **Consecuencia para la prosa:** la prueba de acoplamiento pasa a ser «¿se puede **terminar y utilizar** sin el siguiente?» (la documentación dice «done», no «archived»: `docs/workflows.md`). Archivar es otro momento: consolidar en `openspec/specs/` lo que ya está en producción. Con esta política, `openspec/specs/` describe lo que hace producción y la fecha de la carpeta archivada es la de la subida.
- **Encaja con la documentación** (`docs/team-workflow.md`, «When to archive»): recomienda archivar después de fusionar, para que `specs/` avance solo con trabajo que de verdad se ha entregado; la política del usuario es la versión estricta (entregado = en producción).

Comprobado por Claude con OpenSpec 1.17.0 (proyecto de usar y tirar; cambio A añade un requisito a una capacidad nueva, cambio B lo modifica con `## MODIFIED Requirements`):

- Con A sin archivar ni sincronizar: `openspec validate b --strict` da el cambio por válido, con un aviso («Archive would refuse this delta: … target spec does not exist; only ADDED requirements are allowed for new specs. MODIFIED and RENAMED operations require an existing spec.»), y **`openspec archive b -y` se niega y no cambia nada** («Aborted. No files were changed.»).
- **Archivando en orden (A y después B) funciona sin `sync`**: la spec principal queda con el requisito modificado.
- **`sync` no existe como comando de terminal**: solo como skill (`openspec-sync-specs`), y es «agent-driven»: el modelo lee los deltas y edita directamente `openspec/specs/` («intelligent merging»). `openspec archive`, en cambio, es un comando determinista.
- Al archivar una capacidad nueva, la spec principal nace con `## Purpose` en «TBD … Update Purpose after archive».

Conclusiones propuestas (pendientes del visto bueno del usuario):

- La regla del `sync` del usuario es el mínimo correcto: hace falta solo cuando no se puede respetar el orden (hay que archivar B y A todavía no puede archivarse). Además, en un entorno crítico es el modelo quien escribe las specs normativas al sincronizar: otra razón para usarlo lo justo y revisar su diff.
- **Medida concreta del acoplamiento entre eslabones:** si el siguiente solo añade (`ADDED`), son independientes y se archivan en cualquier orden; si modifica o renombra algo de un cambio sin archivar, dependen: orden o `sync`.
- Mientras un cambio espera a producción, `openspec/specs/` va por detrás del desarrollo: el agente tiene que leer también los deltas de los cambios activos, y eso debe decirlo el `AGENTS.md` (el `CLAUDE.md` de `hiebra/platform` ya lo hace).
- **Duda por confirmar:** qué caso tiene en mente el usuario para el `sync` (¿B sube a producción antes que A?), porque si los dos están en producción basta con archivar en orden.

#### Decisiones y anotaciones del usuario antes del cambio de sesión (2026-12-03, ~20:00)

- **Decidido:** se especifica **la solución del jueves más el paso determinista**, y **Claude prepara la cadena de cambios**.
- **Añadir a la política de archivado:** el archivado puede ser **incluso posterior** al pase a producción (por ejemplo, en los *hotfixes*: primero sube el arreglo y después se archiva).
- **El usuario quiere cambiar de sesión ahora.** Es, además, la prueba en vivo de la tesis: se cierra la conversación y no se pierde nada porque todo está en el repositorio.

#### Reflexión del usuario: ¿cómo habría sido esta sesión con OpenSpec ya instalado? (2026-12-03)

Pregunta del usuario: ¿esto habría sido un `explore`, y la cosecha que Claude hace a mano (este `ESTADO.md`), un `proposal.md`? ¿Un plan completo? ¿Los varios planes de la cadena de cambios? Porque, si es así, **el flujo `new-change` → `continue-change` solo valdría para cambios quirúrgicos y habría que documentar un flujo para cambios de mayor calado**.

Comprobado en las fuentes de la 1.17.0 (`docs/explore.md`, `docs/customization.md`):

- `explore` es «a **conversation**, not a generator»: «It writes nothing unless you ask, or say yes when it offers», y «Explore doesn't archive into anything»: al empezar un cambio, la IA «carries the context from your conversation into the artifacts». Si se le pide, captura: crea el cambio y escribe solo los artefactos que se le nombren.
- El esquema por defecto (`spec-driven`) **no tiene ningún artefacto por encima del cambio** (ni hoja de ruta ni épica). Existe un esquema de la comunidad, `epic-driven` (de terceros, no incluido en OpenSpec, sin probar): visión, historias y hoja de ruta, y cada historia pasa por el flujo normal.

Respuesta de Claude (pendiente del visto bueno del usuario):

- **Sí, habría sido un `explore`**: un problema sin plan, requisitos difusos, alcance por medir.
- **La cosecha no es un `proposal.md`**; mezcla cuatro cosas con casas distintas: (1) contexto y reglas duraderas del proyecto (público, entorno, política de archivado) → `openspec/config.yaml` (`context:`, `rules:`) y `AGENTS.md`; (2) **la cadena de cambios** → sin casa en el esquema por defecto; (3) el porqué y el alcance de cada eslabón → el `proposal.md` de cada cambio, cuando le toque; (4) lo descartado y por qué → el `design.md` de algún cambio, o se pierde.
- **Tampoco es un plan completo:** todos los artefactos de todo sería el cambio sobredimensionado del que avisa la documentación. Ni conviene escribir de entrada todos los planes de la cadena: los últimos eslabones cambiarán con lo que enseñen los primeros (iterativo, no en cascada). De entrada: el `proposal.md` del primer eslabón y la lista de la cadena, una frase por eslabón.
- **Sobre su conclusión, de acuerdo a medias:** `new-change` → `continue-change` no vale solo para cambios quirúrgicos; es la unidad de ejecución de cualquier eslabón. Lo que falta es **el nivel de encima**: cómo una intención grande se convierte en cadena y dónde vive la cosecha mientras dura la exploración. Ese flujo sí hay que documentarlo, como una capa por encima y no como sustituto: `explore` largo → cosecha persistente y continua → cadena (eslabones con su frase y su orden) → por cada eslabón, `new-change` → `continue-change` → `apply-change` → archivado.
- **El punto débil es la exploración:** vive en el chat hasta que se captura, así que en un trabajo de calado el *chat hell* está justo antes del primer `proposal.md`. Esta sesión es el ejemplo: unas dos horas de exploración que se han salvado por cosechar a mano en el repositorio tras cada intercambio, no por `explore`. Recomendación para el departamento: en una exploración larga, capturar pronto y a menudo.
- **Dónde puede vivir la cadena:** (a) un archivo propio en el repositorio, fuera de los artefactos de OpenSpec (lo que hace este `ESTADO.md`); (b) crear ya todos los eslabones con `new-change` y solo su `proposal.md` (los ve `openspec list`, pero envejecen); (c) el esquema `epic-driven` de la comunidad, como mucho de pasada.


#### Cadena ajustada y «hola mundo» (propuesta de Claude, 2026-12-03, noche; pendiente del visto bueno del usuario)

Comprobado en `hiebra/jueves` (`curso-opencode/demos/`): **la solución del jueves no deja la clase AduJava derivando en el servicio.** `/a2j/migra` solo crea el servicio en `TRIB-CALC` (interfaz, getter en la factoría, implementación y tests); `ADTR` no se toca. Es justo lo que falta para que el paso determinista dé la clase por MIGRADA (todos sus métodos públicos derivan), y es el candidato natural a eslabón `MODIFIED`.

Cadena propuesta (en el `openspec/` de `ADTR`, donde viven las piezas de `.opencode/`), una frase por eslabón:

1. `clasificar-clases`: clasificar sin IA cada clase pública de un repositorio AduJava como MIGRADA, MIGRABLE, REQUIERE CRITERIO o BLOQUEADA. `ADDED`.
2. `ficha-de-clase`: dar la ficha de una clase (estado, API pública, métodos con lógica, dependencias, tests). `ADDED`.
3. `migrar-clase`: crear el servicio JavaDit equivalente a una clase migrable (lo del jueves: `/a2j/migra`, `servicio-javadit`, `a2j/migrador`). `ADDED`.
4. `comprobar-migracion`: comprobar una migración sin poder modificarla (`/a2j/comprueba`, `a2j/revisor`). `ADDED`. **Propuesto como el eslabón que el usuario hace en directo.**
5. `derivar-clase-origen`: la migración termina dejando la clase AduJava derivando en el servicio. **`MODIFIED`** sobre el requisito del 3, sin archivar: sirve para enseñar el aviso de `validate`, la negativa de `archive` y la regla del orden y del `sync`.

«Hola mundo» propuesto (flujo completo: `new-change` → `continue-change` → `apply-change` → `archive`): cambio `tipo-marginal` sobre `ADTR`, capacidad `tarifa-impuesto`. Un requisito (`TarifaImpuesto` informa del tipo marginal de una base), dos o tres escenarios (5.000 → 10 %; 10.000 → 10 %; 30.000,01 → 30 %), un método nuevo `tipoMarginal(BigDecimal)` y sus tests. No toca `calcularCuota`. Al archivar, la spec nace con solo ese requisito: sirve de entrada al tema del legado.

Dudas planteadas al usuario: si el «uno pequeño hasta aplicarlo» es el propio «hola mundo» (la cadena solo se especifica); si hace falta añadir `hiebra/platform` para afinar el eslabón 1 (por ahora se usa el resumen de este archivo); dónde está el `openspec-apply-change` tuneado.

#### Respuestas del usuario a la propuesta y comprobaciones (2026-12-03, noche)

- **Respuestas:** (1) de acuerdo: el «uno pequeño hasta aplicarlo» es el «hola mundo» y **la cadena solo se especifica**; (2) añadir `hiebra/platform` «por si se nos escapa algo»; (3) el `openspec-apply-change` tuneado: «en `hiebra/knowledge-base` debe haber algo»; después precisó que **la parada en cada tarea se configura en `openspec/config.yaml`** y ofreció pasarla por el chat (pendiente de que la pegue). **«De momento olvida lo de la wiki».**
- **Repositorios añadidos a la sesión en solo lectura:** `hiebra/jueves` (rama `claude/fervent-hamilton-73do8w`), `hiebra/platform` (`main`, `5382cb7`) y `hiebra/knowledge-base` (todas las ramas).
- **`hiebra/knowledge-base`:** su `openspec-apply-change` es el de serie en todas las ramas (en `main`, adaptado a `npm run -s openspec --`). La rama `alibaba/qwen3.8-27b/medium/oc2_4/op1_17/nl1_0` es el esqueleto para OpenCode 2.4, Qwen y OpenSpec 1.17 (skills en `.opencode/skills/`, las doce, incluidas `new-change` y `continue-change`; reglas en `.opencode/rules/integracion/`, casi todas de la wiki; `openspec/config.yaml` solo con `schema: spec-driven`). No hay ahí ninguna parada por tarea.
- **Comprobado en las fuentes (`docs/customization.md`, `docs/cli.md`):** `openspec/config.yaml` admite `operations.apply.guidance` y `operations.archive.guidance` (lo que devuelve `openspec instructions apply --json` como `operationGuidance`). Es «optional additive advice»: el agente sigue las entradas «applicable and compatible with the built-in workflow», y la skill de serie dice «Keep going through tasks until done or blocked». `context:` es, en cambio, «required prompt-level input». Por ver con la configuración del usuario qué clave usa para la parada.
- **`hiebra/platform`, lo que afina la cadena:**
  - El término es **vaciar**: «La clase AduJava no desaparece: se vacía. Conserva su API pública y deriva en el servicio». El eslabón 5 pasa a llamarse `vaciar-clase-origen`. Al vaciar, el proyecto AduJava pasa a depender del módulo `_API` del componente (toca su `pom.xml`).
  - El goal lista las clases públicas **no MIGRADAS** con tres estados (MIGRABLE, REQUIERE CRITERIO, BLOQUEADA) y cita aparte las MIGRADAS; mira primero las dependencias (bloqueada sin analizar más); solo cuentan los métodos públicos; no hay migración parcial; la ficha es solo de las migrables y empieza por la ruta del fichero.
  - Fuera de la cadena del curso (no estaba en lo del jueves): juzgar las que requieren criterio y sus marcadores, la radiografía, el plan, los MCP y la lista de ocho puntos del revisor.
  - **En `platform` toda la solución a2j es un solo cambio**, `add-sandbox`: cinco capacidades y un delta `migracion-a2j` de 352 líneas con unos 25 requisitos. Es un contraejemplo real de dimensión para el curso, si el usuario quiere usarlo.

#### ¿Puede la wiki cubrir el hueco de la era anterior al SDD? (pregunta del usuario, 2026-12-03; opinión de Claude, pendiente de su respuesta)

> **APARCADO (decisión del usuario, 2026-12-03, noche).** Este bloque lo escribió la sesión anterior fuera de protocolo. **No se actúa sobre él**: ni para el curso, ni para las demos, ni para el `config.yaml`. Se conserva solo como registro.

- **Ingerir en bloque el código anterior: no.** Daría una paráfrasis del código hecha por el modelo, sin revisar, que envejece y aporta poco frente a OpenGrok, el goal determinista y un `explore` a demanda; con riesgo de falsa confianza. Además, `nvk/llm-wiki` no está diseñado para código.
- **Para lo que no está en el código, sí:** el hueco real de esa era no es qué hace el código (eso lo dice el código), sino **por qué** (intenciones, reglas de negocio, historia, decisiones). Eso solo sale de documentos y de personas, que es para lo que está hecha una wiki así.
- **Lo más prometedor: que la wiki recoja lo que cada `explore` descubre del legado**, cambio a cambio, igual que crecen las specs. `explore` no escribe nada y lo que averigua de una zona antigua se pierde con el chat: guardarlo evita volver a explorar lo mismo en cada sesión.
- **Condiciones:** la wiki orienta y el código decide (como ya dice el `openspec/config.yaml` de `hiebra/platform`), con revisión humana. **Sin demostrar:** que funcione con Qwen y a la escala del departamento.
- Para el curso no cambia la decisión: mención residual. Frase posible: «lo que la exploración descubre del legado hay que guardarlo en algún sitio; una wiki es un candidato».

#### La wiki como complemento de OpenSpec, según `hiebra/knowledge-base` (precisión del usuario y rectificación de Claude, 2026-12-03, noche)

> **APARCADO (decisión del usuario, 2026-12-03, noche).** Este bloque lo escribió la sesión anterior fuera de protocolo. **No se actúa sobre él**: ni para el curso, ni para las demos, ni para el `config.yaml`. Se conserva solo como registro.

El usuario precisa que no pensaba en la wiki para ingerir el legado, sino como **complemento de OpenSpec tal como se define (aún sin determinar del todo) en `hiebra/knowledge-base`**. Leído ese repositorio (solo consulta; `main` en `2e159b8` y la rama `alibaba/qwen3.8-27b/medium/oc2_4/op1_17/nl1_0` en `8942692`):

- **Reparto de papeles:** OpenSpec da las intenciones y es la norma; la wiki da la evidencia y es una vista compilada. Si se contradicen, manda la spec y el agente lo dice sin corregir ninguna de las dos.
- **Tres capacidades, una por fase del cambio** (`openspec/specs/wiki-integration-planning`, `-applying`, `-archiving`; 16 requisitos, 17 escenarios):
  - *Planificar:* el proposal lleva `## Evidence` con los artículos que apoyan el porqué (ruta y confianza) o dice que ninguno aplica; cada decisión del design cita un artículo o se marca «sin evidencia en la wiki»; **las lagunas se declaran y no se rellenan de memoria**; se lee la wiki antes que el código.
  - *Aplicar:* leer el fichero real antes de tocarlo y parar si el código contradice a la wiki; la wiki no se toca; al terminar se propone una vez recoger lecciones, y una regla aprobada va a `.opencode/rules/ll/`, nunca a `AGENTS.md`.
  - *Archivar:* la wiki se refresca **por estado** (manifiesto nuevo, comparación con el anterior, recompilar solo lo afectado); el artículo recompilado enlaza en su «por qué» el `design.md` archivado; el refresco recoge también lo que cambió **sin pasar por OpenSpec**; los cambios en curso no entran; la wiki solo se escribe con los comandos `/wiki-*`.
- **De qué se alimenta:** en `main`, `wiki-sources.json` solo admite `openspec/specs/**`, `openspec/changes/archive/**`, `README.md` y `stack.json`. Es decir, hoy la wiki se compila de lo que OpenSpec deja al archivar, no del código.
- **Rectificación:** Claude dijo «sin demostrar que funcione con Qwen». No es cierto para el comportamiento del agente: la rama del stack OpenCode 2.4 (certificado con 2.4.1) + `alibaba/qwen3.8-27b` `medium` + OpenSpec 1.17.0 + `nvk/llm-wiki` 1.0.0 declara **17 escenarios por tres, 51 de 51 aprobados** el 2026-12-01 (15 por programa y 36 por un juez, `anthropic/claude-opus-5-5` `medium`), con 14 reglas en español en `.opencode/rules/integracion/`. La evidencia está en la rama `evidence`. Sigue sin demostrar: la calidad de la wiki a la escala del departamento (la de `knowledge-base` tiene 5 artículos de 18 rutas, ninguno revisado por una persona) y su uso sobre código anterior a OpenSpec.
- **Opinión revisada de Claude:** así planteada sí convence, y más que como ingesta del legado, porque tapa tres huecos de OpenSpec ya anotados aquí: lo que `explore` averigua no se guarda en ningún sitio; el porqué queda enterrado en `archive/`; y no hay nada que obligue al modelo a decir «esto no lo sé». Reservas: (1) el certificado solo vale mientras lo que lee el agente siga idéntico byte a byte, así que **un `openspec-apply-change` tuneado o un `AGENTS.md` propio lo invalidan**; (2) los artículos los escribe un modelo y nadie los ha revisado; (3) con la política de archivar al subir a producción, la wiki va por detrás del código entre el apply y el archive (coherente con «solo lo estable», pero hay que saberlo); (4) `main` no está certificada y `certify-stacks` sigue en curso.
- **Para el curso:** no cambia la decisión (mención residual, sin demo). Cambia la frase: «OpenSpec dice qué debe ser; una wiki compilada dice qué hay y por qué; manda la spec». Pendiente de que el usuario diga si quiere mencionar que hay una prueba de laboratorio con este mismo modelo.

#### Visto bueno y configuración de la parada por tarea (usuario, 2026-12-03, noche)

- **«Sí, adelante con los cinco eslabones y el hola mundo».**
- **La parada tarea a tarea no es una skill tuneada: es el `openspec/config.yaml` del usuario**, que usa solo `schema: spec-driven` y `operations.apply.guidance` (cuatro entradas en inglés). Se guarda **tal cual** en `curso-openspec/demos/ADTR/openspec/config.yaml`. Cómo funciona: declara por adelantado la pausa de serie «User interrupts» tras cada tarea, así que es compatible con el flujo de serie; cada sesión de `apply` hace **una** tarea y se detiene; **una sesión nueva por tarea**, lanzando siempre `/openspec-apply-change <cambio>`; el único estado entre sesiones son las casillas de `tasks.md`. A propósito **no lleva `context` ni `rules`**, para que todo lo que no es `apply` reciba las mismas instrucciones que con un `config.yaml` vacío (por eso no se le añade la instrucción de idioma). Requiere las skills al día (`openspec update`).
- **Sobre la wiki:** los dos bloques anteriores están aparcados y la línea de `hiebra/knowledge-base` en `CLAUDE.md` queda solo como «solo de consulta».

#### Cadena y «hola mundo» escritos (2026-12-03, noche; pendientes de la revisión del usuario)

- **Dónde:** `curso-openspec/demos/` (`LEEME.md`, `ADTR/openspec/`, `plan-b/`, `hola-mundo/etapas/`).
- **La cadena** (artefactos en español; cada eslabón con `proposal.md`, delta de spec, `design.md` y `tasks.md`): `clasificar-clases` (`a2j-clasificacion`, 4 requisitos), `ficha-de-clase` (`a2j-ficha`, 2), `migrar-clase` (`a2j-migracion`, 3), `comprobar-migracion` (`a2j-comprobacion`, 3; en `plan-b/`, se hace en directo) y `vaciar-clase-origen` (`MODIFIED` sobre «Clase de origen tras la migración» de `a2j-migracion`).
- **Decisiones tomadas al escribirla, por si el usuario las quiere cambiar:**
  - `/a2j/migra` **no lanza al revisor al terminar** (el jueves sí lo hacía): así el eslabón 3 se puede terminar y usar sin el 4. La comprobación la lanza la persona, como en el protocolo de `platform`.
  - Migrar no comprueba que la clase sea MIGRABLE: lo dice el goal y lo decide la persona (fuera de alcance, anotado en el `design.md` del 3).
  - La ficha dice si la clase tiene campos de instancia, sin la etiqueta ESTÁTICA / CON ESTADO de `platform` (la `TarifaImpuesto` del jueves no es estática).
  - El `design.md` del 1 cita OpenGrok y el árbol de `javac`, como en `platform`; las specs no los nombran (hablan de «el índice del código»).
- **Comprobado con OpenSpec 1.17.0** (copia de `ADTR` en el scratchpad): los cinco pasan `validate --strict`; `archive` del 5 antes que el 3 se niega sin cambiar nada; archivando 3 y después 5 funciona; `openspec show vaciar-clase-origen --diff` enseña el requisito antiguo frente al nuevo; al final quedan cuatro specs válidas.
- **Hallazgo para el curso:** en la 1.17.0, un `MODIFIED` no puede dejar caer un escenario del requisito que modifica (`archive` y `validate` lo rechazan: «omits scenario(s) the current spec still has», `docs/troubleshooting.md`). Para cambiar un escenario hay que conservar su nombre y cambiar su contenido. Mientras la spec de destino no existe, `validate` no puede verlo y solo da el aviso del orden.
- **El «hola mundo»:** cambio `tipo-marginal`, capacidad `tarifa-impuesto`; un requisito, cuatro escenarios, método `tipoMarginal(BigDecimal)` y cuatro tests; dos tareas, es decir, **dos sesiones de `apply`** con el `config.yaml` del usuario. Hecho a mano de punta a punta: `mvn test -B` da 9 tests y ningún fallo, y `openspec archive` crea `openspec/specs/tarifa-impuesto/spec.md` con su `## Purpose`.
- **Datos para la preparación del VDI:** `openspec config set profile custom`, `openspec config set delivery skills` y `openspec config set workflows '<lista JSON>'` funcionan sin asistente (probado en Linux), pero `workflows` exige una lista JSON y las comillas son delicadas en PowerShell: en el `LEEME.md` se recomienda el asistente `openspec config profile`. `openspec init` sobre un proyecto ya iniciado conserva su `config.yaml`. Según las fuentes de OpenCode 2.4.3 de `hiebra/jueves` (`skills.md`), una skill se carga a mano nombrándola como `@id-de-la-skill`; el comentario del `config.yaml` del usuario dice `/openspec-apply-change <change>`: **por confirmar con el usuario cuál usa**.
- **Sin comprobar:** los comandos de PowerShell del `LEEME.md` (aquí no hay PowerShell) y el comportamiento de `qwen3.8-27b` en cada paso. Se puede ensayar aquí con OpenCode 2.4.3 y Qwen por DashScope, como en el curso del jueves, pero tiene coste y **no se ha pedido permiso para gastar en este curso**.
- **Faltan:** las chuletas por demo con sus horas (dependen del guion).

#### Respuestas del usuario tras la entrega de la cadena (2026-12-03, noche)

- **Cómo carga las skills:** en OpenCode (VDI), con `@` (`@openspec-apply-change`); en Claude Code, con `/`. El `LEEME.md` de las demos ya usa `@`.
- **Gasto autorizado para ensayar aquí con OpenCode 2.4.3 y Qwen por DashScope, avisando cada dos dólares.** El coste se lleva en `curso-openspec/demos/ensayo-qwen/coste.md`.
- **Visto bueno para pasar al guion de una página** (hilo argumental y reparto de los dos bloques de 90 minutos), que se le enseña antes de hacer diapositivas.
- **Nivel del vocabulario (usuario, 2026-12-03, noche):** hay que bajarlo para los júnior y para quien no ha tenido exposición a la IA; no se supone conocimiento alto. Está como instrucción duradera en `CLAUDE.md`. Afecta al guion y a todo lo que venga después; los artefactos de la cadena ya escritos están pendientes de un repaso con ese criterio.

#### Guion y ensayo con Qwen (2026-12-03, noche)

- **Guion de una página escrito en `curso-openspec/guion.md`, pendiente del visto bueno del usuario.** Propone partir la demo del «hola mundo» con la pausa: antes, crear el cambio y sus cuatro archivos; después, en conversaciones nuevas, aplicarlo y archivarlo. Cuatro puntos por decidir al final del archivo.
- **Ensayo con Qwen** (`curso-openspec/demos/ensayo-qwen/`, gasto autorizado con aviso cada dos dólares; coste en `coste.md`):
  - **Primer intento, cortado (0,06 USD):** por un error del script, `openspec` no estaba en el `PATH` del shell de OpenCode. El modelo, en vez de parar y decirlo, buscó el ejecutable por todo el disco y acabó lanzando los scripts de `hiebra/platform` (`sandbox/herramientas/`), que empezaron a instalar herramientas en `/root/.cache/sandbox-herramientas`. Se paró a mano; `git status` de `platform` quedó limpio. **Lección para el VDI y para el curso:** comprobar antes que `openspec --version` responde en el shell que usa OpenCode; si no, el modelo improvisa.
  - El script corta ahora un paso si una herramienta toca algo fuera del proyecto.
