# Proposal

## Why

`TarifaImpuesto` solo calcula la cuota de una base, pero no expone el tipo marginal (el tipo del tramo en el que cae esa base). Quien necesita ese dato tiene que duplicar la lógica de tramos que ya existe en la clase. Este cambio añade a la clase la capacidad de informar el tipo marginal de una base, reutilizando los tramos ya definidos.

## What Changes

- Nuevo método público en `TarifaImpuesto` que informa el tipo marginal de una base, es decir, el tipo del tramo en el que cae la base:
  - Hasta 10.000: 0,10
  - De 10.000 a 30.000: 0,20
  - Por encima de 30.000: 0,30
  - Cada límite pertenece al tramo inferior: base = 10.000 → 0,10; base = 30.000 → 0,20.
- La base se valida de forma consistente con `calcularCuota`: una base nula o negativa MUST lanzar `IllegalArgumentException`.
- `calcularCuota` no se modifica ni cambia su comportamiento.
- Nuevas pruebas del tipo marginal: cada tramo, los límites exactos y la validación.

## Capabilities

### New Capabilities

- `tarifa-impuesto`: comportamiento de la tarifa del impuesto sobre una base. Este cambio especifica solo el comportamiento nuevo (tipo marginal); no reespecifica el cálculo de cuota existente.

### Modified Capabilities

Ninguna. No hay capacidades existentes en `openspec/specs/`.

## Impact

- Código: `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java` (nuevo método público que reutiliza las constantes de tramos existentes; `calcularCuota` se deja intacta) y `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java` (nuevas pruebas).
- Sin cambios de API externa, dependencias ni otros componentes (TRIB-CALC no se ve afectado).
