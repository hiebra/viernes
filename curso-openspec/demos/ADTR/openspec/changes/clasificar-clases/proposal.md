# Proposal

## Why

Antes de migrar una clase AduJava a JavaDit hay que saber si se puede migrar ahora: una clase que usa otras clases AduJava sin migrar todavía no se puede mover. Es un dato exacto que sale del código, así que no se le pregunta al modelo: lo calcula una herramienta.

## What Changes

- Una herramienta determinista, sin modelo, que da a cada clase pública de un repositorio AduJava uno de cuatro estados: MIGRADA, MIGRABLE, REQUIERE CRITERIO o BLOQUEADA.
- Da los totales por estado y, si se pide, la lista de las clases de un estado.
- Solo lee: no modifica nada.

Fuera de este cambio: la ficha de una clase (cambio `ficha-de-clase`) y qué se hace con las clases que requieren criterio.

## Capabilities

### New Capabilities

- `a2j-clasificacion`: qué clases de un repositorio AduJava se pueden migrar ahora, calculado solo con el código.

### Modified Capabilities

Ninguna.

## Impact

- Un goal de Maven nuevo, `mvn adujava:migrar`, en un plugin propio.
- No toca el código de `ADTR` ni el de los componentes JavaDit.
- Necesita un índice del código (OpenGrok) para resolver las dependencias entre repositorios.
