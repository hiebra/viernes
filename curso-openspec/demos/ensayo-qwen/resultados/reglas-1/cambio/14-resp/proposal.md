# Proposal

## Why

Hoy `TarifaImpuesto` calcula la cuota a partir de una base con tres tramos
progresivos, pero no informa qué tipo se aplica a esa base. Quien usa la tarifa
no puede conocer el tipo marginal (el del tramo en el que cae la base) sin
recalcularlo por su cuenta.

## What Changes

- Nuevo método `tipoMarginal(BigDecimal base)` en `TarifaImpuesto` que devuelve
  el tipo del tramo en el que cae la base, como `BigDecimal` (0.10, 0.20 o 0.30).
- Cada límite de tramo pertenece al tramo inferior: base de 10.000 → 10 % y
  base de 30.000 → 20 %. Una base de 0 → 10 %.
- Base nula o negativa: `IllegalArgumentException`, igual que en
  `calcularCuota`.
- `calcularCuota` no cambia; no hay cambio rompedor.

## Capabilities

### New Capabilities

- `tarifa-progresiva`: La tarifa de impuesto por tramos progresivos: el cálculo
  de la cuota a partir de una base y el tipo del tramo en el que cae esa base.

### Modified Capabilities

## Impact

- `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java`: nuevo método
  `tipoMarginal`.
- `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java`: tests
  nuevos para el método.
- No hay llamadores de producción a `calcularCuota` en el repositorio, por lo
  que no se ve afectado otro código.
