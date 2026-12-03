# Tasks

## 1. Implementation

- [ ] 1.1 Add the public method `tipoMarginal(BigDecimal base)` to `TarifaImpuesto` following `design.md` (decisions 1-4: instance method returning `BigDecimal`, reuse of the existing bracket constants with no new literals, bracket rule with `compareTo` and `<=` on the limits, validation identical to `calcularCuota`), and update the class Javadoc to mention the new method. Verify: `mvn -f ADTR/pom.xml compile -q -B` passes and `calcularCuota` is unchanged.
- [ ] 1.2 Add the tests to `TarifaImpuestoTest`, one per scenario in `specs/tarifa-impuesto/spec.md` (first, second and third brackets; exact limits 10.000 and 30.000; zero base; null base; negative base). Verify: `mvn -f ADTR/pom.xml test -q -B` passes with the new tests green.

## 2. Verification

- [ ] 2.1 Run the full module suite, `mvn -f ADTR/pom.xml verify -q -B`, and confirm all tests pass (existing `calcularCuota` tests and the new marginal rate tests), demonstrating that `calcularCuota` behavior is unchanged and every spec scenario is covered.
