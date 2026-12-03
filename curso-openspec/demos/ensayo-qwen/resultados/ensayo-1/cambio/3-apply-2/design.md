# Diseño

## Contexto

`TarifaImpuesto` (módulo `ADTR`, paquete `es.aeat.dit.adu.adtr`) es una clase sin
estado con tres constantes privadas (`LIMITE_TRAMO_1 = 10000`,
`LIMITE_TRAMO_2 = 30000`, `TIPO_TRAMO_1 = 0.10`, `TIPO_TRAMO_2 = 0.20`,
`TIPO_TRAMO_3 = 0.30`, todas `BigDecimal`) y un único método público,
`calcularCuota(BigDecimal)`, que aplica los tres tramos progresivos y redondea
la cuota a dos decimales con `HALF_UP`. Los tests son JUnit 5
(`TarifaImpuestoTest`). Ver `proposal.md` para la motivación.

## Objetivos / No objetivos

**Objetivos:**

- Añadir un método público `tipoMarginal(BigDecimal base)` que devuelva el tipo
  del tramo en el que cae la base (BigDecimal), reutilizando las constantes
  existentes.
- Aplicar la misma validación que `calcularCuota`: base nula o negativa →
  `IllegalArgumentException` con mensaje.

**No objetivos:**

- No modificar `calcularCuota` (firma, cuerpo, cuota ni redondeo).
- No introducir nuevas constantes, clases, dependencias ni cambios de API
  existente.

## Decisiones

1. **Comparaciones con `compareTo` y comparaciones inclusivas (`<=`).**
   El tramo se decide con `base.compareTo(LIMITE_TRAMO_1) <= 0` → 0,10;
   `base.compareTo(LIMITE_TRAMO_2) <= 0` → 0,20; en caso contrario 0,30.
   `compareTo` (y no `equals`) porque la escala del `BigDecimal` recibido puede
   diferir (p. ej. `10000.00` vs `10000`), y el `<=` implementa la regla de que
   cada límite pertenece al tramo inferior. Alternativa considerada: cadenas de
   condiciones con `equals`; se descarta por ser frágil con escalas.

2. **Devolver las constantes existentes, no copias.**
   El método devuelve directamente `TIPO_TRAMO_1/2/3`. `BigDecimal` es
   inmutable, así que devolver la instancia compartida es seguro, y los tipos
   quedan con una única fuente de verdad: si un tramo cambia de tipo, la cuota
   y el tipo marginal cambian a la vez. Alternativa: devolver una copia
   (`new BigDecimal` o `stripTrailingZeros`); se descarta por innecesaria.

3. **Validación duplicada en lugar de extraer un helper privado.**
   La exigencia es que `calcularCuota` no cambie, así que la validación
   (`null` o `signum() < 0` → `IllegalArgumentException` con el mismo mensaje)
   se repite en `tipoMarginal`. Alternativa: extraer un `validarBase` privado y
   llamarlo desde ambos; se descarta porque modificaría el cuerpo de
   `calcularCuota`, aunque el comportamiento fuera idéntico.

4. **Nombre `tipoMarginal`.**
   Coherente con la nomenclatura del cambio y con el estilo en español de
   `calcularCuota`. Alternativas (`tipoDelTramo`, `tipoMarginalDe`): descartadas,
   menos precisas o menos idiomáticas en este contexto.

## Riesgos / Compensaciones

- [Confundir tipo marginal con tipo efectivo (cuota/base)] → La Javadoc del
  método y los escenarios de límites de la spec dejan claro que se devuelve el
  tipo del tramo en el que cae la base, no una media.
- [Duplicar la validación puede derivar en dos mensajes distintos] → Se copia el
  mensaje exacto de `calcularCuota`; un test lo cubre indirectamente.

## Plan de migración

No aplica: cambio aditivo sobre una clase interna del módulo. Sin datos,
persistencia ni API externa. Reversión: deshacer el commit que añade el método
y sus tests.
