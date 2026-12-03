# Design

## Context

Es la pieza que se montó en la tercera demo del curso de OpenCode. Las migraciones las hace el comando `/a2j/migra`; aquí solo se comprueban.

## Goals / Non-Goals

**Goals:**

- Que el «no puede modificar» lo garantice un permiso, no una frase del prompt.

**Non-Goals:**

- Corregir los problemas: los corrige quien migró, en su conversación.
- Lanzarse sola al terminar una migración: la lanza la persona.

## Decisions

1. **Un subagente, `a2j/revisor`, con la edición denegada** y el shell limitado a `mvn compile`, `mvn test` y `mvn verify`. Alternativa descartada: pedirle en el prompt que no modifique nada; un modelo puede saltárselo.
2. **Un comando, `/a2j/comprueba <clase>`, con `subagent: true`.** La comprobación corre en una sesión hija, sin el historial, y solo vuelve su informe.
3. **Que compila y que pasan los tests lo dice Maven.** El modelo lee la salida y compara las firmas.

## Risks / Trade-offs

- [La sesión hija no sabe a qué componente se migró] → El comando recibe la clase, y el revisor localiza el servicio por su nombre.
