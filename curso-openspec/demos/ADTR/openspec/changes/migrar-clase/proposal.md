# Proposal

## Why

Convertir a mano una clase AduJava en un servicio JavaDit es repetitivo y es fácil saltarse una convención o cambiar un resultado sin querer. Hay que poder encargárselo al modelo con unas reglas que no dependan de cómo se le pida cada vez.

## What Changes

- Un comando, `/a2j/migra <clase> <componente>`, que crea en un componente JavaDit el servicio equivalente a una clase AduJava.
- El servicio hace lo mismo que la clase de origen, y los tests de la clase se llevan al componente para probarlo.
- La clase de origen no se toca.

Fuera de este cambio: comprobar la migración (cambio `comprobar-migracion`) y vaciar la clase de origen (cambio `vaciar-clase-origen`).

## Capabilities

### New Capabilities

- `a2j-migracion`: qué se obtiene al migrar una clase AduJava a un componente JavaDit y qué garantías da esa migración.

### Modified Capabilities

Ninguna.

## Impact

- Piezas nuevas en `.opencode/` de `ADTR`: el comando `a2j/migra`, el agente `a2j/migrador` y la skill `servicio-javadit`.
- Código nuevo en el componente JavaDit de destino (`TRIB-CALC` en el ejemplo).
