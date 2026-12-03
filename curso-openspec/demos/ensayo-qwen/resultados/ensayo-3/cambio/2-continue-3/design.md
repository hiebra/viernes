# Design

## Context

`TarifaImpuesto` (módulo `ADTR`) es una clase de estado inmutable por construcción: constructor público sin argumentos y un único método público, `calcularCuota(BigDecimal)`. Ya define las constantes privadas `static final` `LIMITE_TRAMO_1` (10000), `LIMITE_TRAMO_2` (30000), `TIPO_TRAMO_1` (0.10), `TIPO_TRAMO_2` (0,20) y `TIPO_TRAMO_3` (0,30), todas `BigDecimal`, y su Javadoc documenta los tres tramos. Las pruebas viven en `TarifaImpuestoTest` (JUnit 5). La motivación y el alcance están en `proposal.md`; los requisitos, en `specs/tarifa-impuesto/spec.md`.

## Goals / Non-Goals

**Goals:**

- API pública para informar el tipo marginal de una base, sin duplicar la lógica de tramos: el método nuevo debe apoyarse en las constantes existentes.
- Validación coherente con `calcularCuota` (misma condición, misma excepción).
- Cobertura de pruebas de los escenarios de la spec.

**Non-Goals:**

- No modificar `calcularCuota` ni su comportamiento.
- No reestructurar la tabla de tramos (p. ej., no introducir una estructura de tramos compartida): es refactor que no pide este cambio.
- No añadir dependencias ni cambiar la API de otros componentes.

## Decisions

1. **Firma del método nuevo:** `public BigDecimal tipoMarginal(BigDecimal base)` en `TarifaImpuesto`.
   - Método de instancia, como `calcularCuota` (la clase no tiene estado, pero se mantiene la forma de uso actual).
   - Devuelve `BigDecimal` para conservar el modelo numérico exacto de la clase, no `double` ni porcentaje `int`.
   - Alternativas descartadas: devolver el tipo como `enum` de tramos (rompe la homogeneidad numérica de la API) o método `static` (inconsistente con `calcularCuota`).

2. **Reutilización de constantes:** el método usa `LIMITE_TRAMO_1`, `LIMITE_TRAMO_2`, `TIPO_TRAMO_1`, `TIPO_TRAMO_2` y `TIPO_TRAMO_3`; no se introduce ningún valor literal nuevo. Así, un futuro cambio de tramos se refleja automáticamente tanto en la cuota como en el tipo marginal, y no puede haber divergencia.

3. **Regla de tramos y comparación:** con `BigDecimal.compareTo` (nunca `equals`, que distingue escala):
   - `base.compareTo(LIMITE_TRAMO_1) <= 0` → `TIPO_TRAMO_1`
   - `base.compareTo(LIMITE_TRAMO_2) <= 0` → `TIPO_TRAMO_2`
   - en otro caso → `TIPO_TRAMO_3`

   El `<=` con el límite es lo que implementa "cada límite pertenece al tramo inferior" (10.000 → 0,10; 30.000 → 0,20).

4. **Validación:** misma comprobación que `calcularCuota`, al inicio del método: `base == null || base.signum() < 0` → `IllegalArgumentException` con mensaje del mismo estilo. Alternativa descartada: no validar, por inconsistencia dentro de la misma clase.

5. **Pruebas y documentación:** los nuevos tests se añaden a `TarifaImpuestoTest` existente (no se crea otra clase): un test por escenario de la spec (primer tramo, segundo tramo, tercer tramo, límite 10.000, límite 30.000, base cero, base nula, base negativa). Se actualiza el Javadoc de la clase para mencionar el nuevo método.

## Risks / Trade-offs

- [El método devuelve la constante privada] → `BigDecimal` es inmutable, por lo que ningún llamador puede mutar el valor compartido; no hace falta devolver una copia.
- [Cambio futuro de la tabla de tramos] → mitigado por la decisión 2: cuota y tipo marginal leen las mismas constantes, de modo que cualquier ajuste de tramos afecta a ambas a la vez.
- [Ambigüedad del nombre `tipoMarginal`] → es el término estándar del dominio (tipo aplicable al último euro de la base); si en el futuro se necesita el tipo medio o el tipo efectivo, se nombrarán métodos distintos, no se sobrecarga este.
