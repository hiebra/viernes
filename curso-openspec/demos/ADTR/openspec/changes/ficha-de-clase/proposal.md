# Proposal

## Why

Para migrar una clase, la persona y el modelo necesitan partir de los mismos datos exactos: su API pública, qué métodos tienen lógica, de qué depende y qué tests la cubren. Si esos datos los saca el modelo leyendo el código, cada vez salen distintos y alguna vez salen mal.

## What Changes

- La herramienta de clasificación da, además, la ficha de una clase migrable: un texto con sus datos exactos, listo para copiarlo y pegarlo detrás de un comando.

Usa el estado que calcula el cambio `clasificar-clases`. No lo modifica.

## Capabilities

### New Capabilities

- `a2j-ficha`: los datos exactos de una clase migrable, calculados con el código, que sirven de punto de partida de su migración.

### Modified Capabilities

Ninguna.

## Impact

- Un parámetro nuevo, `-Dclase`, en el goal `mvn adujava:migrar`.
- No toca el código de `ADTR` ni el de los componentes JavaDit.
