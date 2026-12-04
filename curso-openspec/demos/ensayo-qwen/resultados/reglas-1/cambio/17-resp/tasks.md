# Tasks

## 1. Tests de `tipoMarginal` (rojo)

- [ ] 1.1 Añadir en `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java` los tests nuevos de `tipoMarginal` cubriendo los escenarios de la spec `tarifa-progresiva`: tramos (base 5000 → 0.10, 20000 → 0.20, 50000 → 0.30), pertenencia de límites (base 0 → 0.10, 10.000 → 0.10, 30.000 → 0.20, 30.000,01 → 0.30) y base nula o negativa → `IllegalArgumentException`. Usar `assertEquals` con `BigDecimal` exactos (escala dos decimales) y `assertThrows`, con nombres en `camelCase` como los existentes, sin modificar los tests actuales de `calcularCuota`. Verificar que `mvn verify -f ADTR/pom.xml -q -B` falla con error de compilación porque `tipoMarginal` aún no existe.

## 2. Implementación de `tipoMarginal` (verde)

- [ ] 2.1 Implementar `tipoMarginal(BigDecimal base)` en `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java` según las decisiones del diseño: base nula o `signum() < 0` → `IllegalArgumentException`; comparaciones con `compareTo` contra las constantes `LIMITE_TRAMO_1` y `LIMITE_TRAMO_2`, con los límites en el tramo inferior; devolver la constante `TIPO_TRAMO_x` correspondiente, sin construir un `BigDecimal` nuevo. No modificar `calcularCuota`, sus tests ni la Javadoc de clase (el método nuevo no lleva Javadoc, como `calcularCuota`). Verificar que `mvn verify -f ADTR/pom.xml -q -B` pasa: los tests nuevos y los existentes de `calcularCuota` en verde.

## Workflow follow-up

- Archivar el cambio con `/openspec-archive-change tipo-marginal` cuando la implementación esté verificada.
- Verificar el resultado del archivado.
