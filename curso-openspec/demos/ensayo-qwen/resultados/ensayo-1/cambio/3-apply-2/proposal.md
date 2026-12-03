# Propuesta

## Por qué

`TarifaImpuesto` calcula la cuota progresiva, pero no informa del tipo marginal:
los consumidores de la tarifa no pueden saber, para una base dada, cuál es el
tipo del tramo en el que cae. Es útil exponerlo explícitamente para consultas
y verificación, sin alterar la cuota que hoy se calcula.

## Qué cambia

- Se añade un nuevo método público `tipoMarginal(BigDecimal base)` a
  `TarifaImpuesto` que devuelve el tipo del tramo en el que cae la base:
  - `0.10` si la base es ≤ 10.000
  - `0.20` si 10.000 < base ≤ 30.000
  - `0.30` si la base es > 30.000
  - Cada límite pertenece al tramo inferior: 10.000 → `0.10` y 30.000 → `0.20`.
- El método aplica la misma validación que `calcularCuota`: base nula o
  negativa → `IllegalArgumentException`.
- **No cambia `calcularCuota`**: su firma, su cuota progresiva y su
  redondeo a dos decimales (HALF_UP) se mantienen intactos.

## Capacidades

### Nuevas capacidades

- `tarifa-impuesto`: define el comportamiento de la tarifa del impuesto con
  tres tramos progresivos: el cálculo de la cuota (ya existente, ahora
  especificado) y el nuevo informe del tipo marginal de una base.

### Capacidades modificadas

(ninguna: el proyecto aún no tiene especificaciones)

## Impacto

- `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java`: nuevo método
  `tipoMarginal`; sin cambios en `calcularCuota`.
- `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java`: nuevos
  tests para el tipo marginal (tramos, límites y validación).
- Sin cambios en dependencias, API o sistemas externos.
