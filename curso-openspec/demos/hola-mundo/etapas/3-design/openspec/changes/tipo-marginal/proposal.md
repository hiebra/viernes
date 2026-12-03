# Proposal

## Why

Quien usa `TarifaImpuesto` solo puede preguntarle cuánto se paga por una base. No puede preguntarle a qué tipo tributa el último euro de esa base, el tipo marginal, y para saberlo tiene que copiar los límites de los tramos en su propio código.

## What Changes

- `TarifaImpuesto` informa del tipo marginal de una base.
- El cálculo de la cuota no cambia.

## Capabilities

### New Capabilities

- `tarifa-impuesto`: las reglas de la tarifa del impuesto de tres tramos de `ADTR`.

### Modified Capabilities

Ninguna.

## Impact

- `TarifaImpuesto` gana un método público. Los que ya tiene no cambian.
- Tests nuevos en `TarifaImpuestoTest`.
