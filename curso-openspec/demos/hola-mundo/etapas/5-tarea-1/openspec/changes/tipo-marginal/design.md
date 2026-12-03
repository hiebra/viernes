# Design

## Context

`TarifaImpuesto` ya tiene, como constantes, los límites y los tipos de los tres tramos, y un único método público, `calcularCuota`.

## Goals / Non-Goals

**Goals:**

- Que los límites y los tipos sigan escritos en un solo sitio.

**Non-Goals:**

- Tocar `calcularCuota` o sus tests.

## Decisions

1. **Un método público nuevo, `tipoMarginal(BigDecimal base)`, que devuelve un `BigDecimal`** con dos decimales (`0.10`, `0.20`, `0.30`). Reutiliza las constantes que ya usa `calcularCuota`. Alternativa descartada: devolver un porcentaje entero; el resto de la clase trabaja con tipos en tanto por uno.
2. **La misma validación que `calcularCuota`:** una base nula o negativa lanza `IllegalArgumentException`.

## Risks / Trade-offs

- [La clase gana un método público] → Cuando se migre a JavaDit, el servicio tendrá que llevarlo también.
