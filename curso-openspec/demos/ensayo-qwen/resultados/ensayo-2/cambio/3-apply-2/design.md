# Diseño

## Contexto

`TarifaImpuesto` (módulo `ADTR`, paquete `es.aeat.dit.adu.adtr`) modela la tarifa con tres tramos mediante constantes de la propia clase: `LIMITE_TRAMO_1` (10.000), `LIMITE_TRAMO_2` (30.000) y `TIPO_TRAMO_1` (0,10), `TIPO_TRAMO_2` (0,20), `TIPO_TRAMO_3` (0,30). `calcularCuota` asigna tramos con `base.compareTo(LIMITE_TRAMO_x) > 0`, de modo que cada límite ya pertenece al tramo inferior. La cuota se redondea a dos decimales con `HALF_UP`.

Restricción: `calcularCuota` no puede cambiar (firma, cuerpo, comportamiento). Ver proposal.md para la motivación.

## Objetivos / No objetivos

**Objetivos:**

- Añadir una operación pública en `TarifaImpuesto` que devuelva el tipo marginal de una base: el tipo del tramo en el que cae.
- Reutilizar las constantes de límites y tipos ya existentes como única fuente de verdad.
- Mantener la misma regla de tramos y la misma validación de base que la cuota.

**No objetivos:**

- No tocar `calcularCuota` en ningún caso, aunque sea para factorizar validación o tramos.
- No modelar la tarifa como estructura de datos (lista de tramos, registro, configuración externa).
- No exponer nada nuevo fuera de la clase (API, serialización, otros componentes).

## Decisiones

1. **Nueva operación `BigDecimal tipoMarginal(BigDecimal base)` en `TarifaImpuesto`.**
   Tres comparaciones y un retorno de la constante de tipo correspondiente. Alternativas descartadas: extraer un modelo de tramos (obligaría a tocar `calcularCuota` o a mantener dos definiciones de la tarifa) y crear una clase auxiliar `TipoMarginal` (indirecta innecesaria para tres tramos fijos en la misma clase).

2. **Reutilizar `LIMITE_TRAMO_1`, `LIMITE_TRAMO_2` y `TIPO_TRAMO_1..3` como están.**
   El método devuelve directamente la `BigDecimal` de la constante (0,10 / 0,20 / 0,30, escala 2), sin redondear: el tipo es exacto. Así, un cambio futuro de tramo se hace en un solo sitio para límites y tipos.

3. **Regla de tramos idéntica a la de `calcularCuota`: `compareTo > 0`.**
   `base > 30.000` → 0,30; `base > 10.000` → 0,20; en otro caso → 0,10. Con `compareTo` (no `equals` ni `>=`) los límites caen en el tramo inferior, tal como especifica el spec, y el tipo marginal coincide con el aplicado al último euro de la cuota. Alternativa descartada: `>=`, que movería cada límite al tramo superior y contradeciría la especificación.

4. **Validación propia y textualmente idéntica a la de `calcularCuota`.**
   Base nula o negativa → `IllegalArgumentException("La base no puede ser nula ni negativa: " + base)`. Se duplican las tres líneas en el método nuevo en lugar de factorizar un `validarBase` compartido: factorizar obligaría a modificar el cuerpo de `calcularCuota`, lo que está prohibido.

## Riesgos / Compensaciones

- [Lógica de tramos duplicada entre `calcularCuota` y `tipoMarginal`] → Mitigación: tests unitarios de los mismos escenarios en ambas operaciones (tramos, límites, base cero y base justo por encima de un límite); cualquier cambio de tramo futuro exige revisar los dos métodos, que estarán junto en la misma clase.
- [Validación duplicada entre ambas operaciones] → Mitigación: misma excepción y mismo mensaje; es la única forma de cumplir "no cambiar `calcularCuota`". Si la clase crece, se extrae un validador en un cambio dedicado.
- [Deriva del mensaje de excepción si se edita el de `calcularCuota`] → Mitigación: los tests nuevos cubren el tipo de excepción (no el texto), de modo que una edición puntual no rompe la suite.
