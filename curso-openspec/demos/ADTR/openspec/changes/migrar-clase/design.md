# Design

## Context

Es la solución que se montó en el curso de OpenCode. Los componentes JavaDit están en carpetas hermanas de `ADTR` y tienen dos módulos: `_API` (interfaces y factoría) y `_SRV` (implementaciones y tests).

## Goals / Non-Goals

**Goals:**

- Que cada pieza se pueda reutilizar por separado: el método, el rol y la orden.

**Non-Goals:**

- Lanzar la comprobación al terminar: la lanza la persona, con otro comando.
- Comprobar que la clase es migrable: lo dice `mvn adujava:migrar` y lo decide la persona.

## Decisions

1. **El método, en una skill (`servicio-javadit`).** Las convenciones de JavaDit se escriben una vez, en `references/convenciones.md`, y las puede cargar cualquier agente. Alternativa descartada: escribirlas en el comando; no se podrían reutilizar.
2. **El rol, en un agente primario (`a2j/migrador`).** Fija lo que no se negocia: no cambiar la API pública ni el comportamiento, no tocar los `pom.xml`.
3. **La orden, en un comando (`/a2j/migra <clase> <componente>`)** que fija el agente y pide usar la skill. La persona decide cuándo se ejecuta.
4. **La skill termina con un script** (`scripts/comprueba.ps1`) que compila el componente y pasa sus tests. Que compila y pasa los tests es un hecho: lo dice Maven, no el modelo.
5. **Los tests llaman al servicio por la factoría**, no con `new`: así prueban también que el servicio está registrado.

## Risks / Trade-offs

- [El modelo puede «arreglar» un test para que pase] → Lo prohíbe la spec y lo detecta la comprobación independiente del cambio `comprobar-migracion`.
- [La lógica queda duplicada, en la clase y en el servicio] → Es el estado esperado tras este cambio; lo resuelve `vaciar-clase-origen`.
