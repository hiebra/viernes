# Guion del curso de OpenSpec

Viernes 4-12-2026, de 10:00 a 13:30, con pausa de 11:30 a 12:00. **Con el visto bueno del usuario (2026-12-03, noche).** Las horas de las demos se ajustan con el ensayo. Los puntos 2, 3 y 4 de «Por decidir» siguen sin respuesta expresa.

**El curso se vale solo** (decisión del usuario en el repaso, 2026-12-03, noche): no nombra el curso de OpenCode del día anterior y explica en una línea, la primera vez, lo que entonces se daba por sabido (skill, `AGENTS.md`). Título: «Atar corto a la IA con OpenSpec»; subtítulo: «Cómo poner orden en tu repositorio con SDD (Spec Driven Development)».

## La idea, en una frase

Lo que acuerdas con la IA en un chat se pierde; si lo escribes en el repositorio antes de programar, no se pierde, lo puede revisar otra persona y la IA lo puede retomar mañana desde cero.

## El hilo

1. **El problema.** Pedir código a la IA «a ojo» funciona para cosas pequeñas. Pensar antes un plan es un primer paso, pero el plan se queda en la conversación.
2. **Por qué falla.** La IA no recuerda nada de una conversación a otra, y dentro de una conversación larga empieza a olvidar y a confundirse. Cuanto más la necesitas, peor responde. Con tres millones de sentencias SQL en producción, eso no vale.
3. **La salida.** Escribir primero qué se quiere y cómo se comprobará, en archivos del repositorio. La conversación pasa a ser un borrador que se puede tirar.
4. **La herramienta.** OpenSpec pone orden en esos archivos: qué hace hoy el sistema, qué cambio quiero hacer y qué pasos tiene.
5. **Las dos cosas que hay que aprender.** Leer lo que escribe la IA antes de darlo por bueno, y hacer cambios pequeños, uno detrás de otro.

## Nivel

Para programadores júnior y para quien no ha usado IA. Cada palabra nueva se explica la primera vez, con un ejemplo. Las que hay que explicar sí o sí:

- **Contexto:** lo que la IA tiene delante en este momento. Es limitado y se vacía al cerrar la conversación.
- **Spec (especificación):** un texto que dice qué debe hacer el programa, con ejemplos que se pueden comprobar.
- **Cambio:** una carpeta con cuatro archivos: por qué se hace, qué debe cumplir, cómo se hará y la lista de tareas.
- **Aplicar:** que la IA haga las tareas, una a una.
- **Archivar:** dar el cambio por terminado y pasar lo que dice a la descripción del sistema.

## Bloque 1 · 10:00 – 11:30 · Por qué y cómo se empieza

| Hora | Min | Qué | Cómo |
|---|---|---|---|
| 10:00 | 10 | Qué veremos hoy. Una pregunta con tres respuestas: «¿cómo le encargas hoy un trabajo a la IA?» (se lo pido y acepto lo que me da; le pido antes un plan y lo reviso; lo dejo escrito antes de que programe). | Diapositivas |
| 10:10 | 20 | El problema: programar «a ojo», el plan que se queda en el chat y la conversación que se estropea cuanto más la necesitas. Por qué pasa. | Diapositivas |
| 10:30 | 15 | La salida: escribir antes de programar. El repositorio guarda lo acordado; el chat es un borrador. Dos frases de la documentación de OpenSpec que lo dicen. | Diapositivas |
| 10:45 | 15 | OpenSpec en cuatro ideas: spec, cambio, aplicar y archivar. La carpeta `openspec/`. Se maneja con cuatro skills (se explica qué es una skill). | Diapositivas |
| 11:00 | 25 | **Demo 1.** Un cambio de principio a fin, primera mitad: crear el cambio `tipo-marginal` y sus cuatro archivos, leyendo cada uno antes de pedir el siguiente. | VDI |
| 11:25 | 5 | Preguntas. Se cierra OpenCode a propósito antes de la pausa. | Chat de Zoom |

## Bloque 2 · 12:00 – 13:30 · Aplicar, dar con el tamaño y adoptarlo

| Hora | Min | Qué | Cómo |
|---|---|---|---|
| 12:00 | 20 | **Demo 2.** Segunda mitad: conversación nueva, que no sabe nada de la anterior. Aplica una tarea y se detiene; otra conversación nueva aplica la siguiente. Tests, archivar y ver qué ha quedado en el repositorio. Es la prueba: se cerró todo y no se perdió nada. | VDI |
| 12:20 | 10 | Leer lo que escribe la IA. El riesgo de las specs que nadie lee. La IA propone y la persona decide. | Diapositivas |
| 12:30 | 20 | El tamaño de un cambio. Dos preguntas: ¿cabe en una frase sin «y además»? ¿Se puede terminar y usar sin el siguiente? Un caso real (migrar clases de AduJava a JavaDit), partido en cinco cambios encadenados. | Diapositivas |
| 12:50 | 15 | **Demo 3.** Escribir en directo el cuarto cambio de la cadena. Después, el quinto, que modifica algo del tercero: la herramienta avisa y obliga a respetar el orden. | VDI |
| 13:05 | 10 | Cuándo se archiva (cuando el cambio está en producción) y qué pasa mientras tanto. | Diapositivas |
| 13:15 | 10 | Adoptarlo: lo que ya existía no se documenta solo, crece cambio a cambio; cuándo no hace falta tanto papel; los trabajos grandes; la versión que usamos. | Diapositivas |
| 13:25 | 5 | Cierre y preguntas. | Chat de Zoom |

## Lo que se queda fuera

- Comparar modelos y medir con repeticiones si un repositorio especificado da mejores respuestas: no hay tiempo de hacerlo con rigor.
- La wiki: aparcada.
- Ejemplos de React y prácticas para los asistentes.

## Por decidir

1. **La pausa parte la demo en dos.** Lo propongo adrede: es la demostración más clara de la idea del curso. El riesgo es que la primera mitad se alargue y haya que usar el plan B antes de la pausa.
2. **¿Se enseña el contraejemplo real?** En `hiebra/platform` toda la solución es un solo cambio, con unos 25 requisitos en un archivo. Sirve para la parte del tamaño, pero es trabajo tuyo.
3. **¿Se cuenta que este curso se ha hecho así?** Varias conversaciones, todo guardado en el repositorio y ninguna pérdida al cambiar de sesión.
4. **Los 10 minutos de adopción son pocos** para cuatro temas. Alternativa: quitar «cuándo se archiva» de las diapositivas y dejarlo en una frase.
