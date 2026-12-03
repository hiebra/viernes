# Tasks

## 1. Operación de tipo marginal

- [x] 1.1 Implementar `BigDecimal tipoMarginal(BigDecimal base)` en `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java`: validar la base (nula o negativa → `IllegalArgumentException` con el mismo mensaje de `calcularCuota`) y devolver la constante `TIPO_TRAMO_1..3` del tramo en que cae la base usando `compareTo > 0` contra `LIMITE_TRAMO_1`/`LIMITE_TRAMO_2`, sin tocar `calcularCuota`. Verificación: `mvn compile -f ADTR/pom.xml -q -B` pasa y el diff solo añade el método.
- [x] 1.2 Documentar en el javadoc de la clase `TarifaImpuesto` la operación de tipo marginal (tramos y que cada límite pertenece al tramo inferior). Verificación: `mvn compile -f ADTR/pom.xml -q -B` pasa y el javadoc describe los tres tramos del spec.
- [ ] 1.3 Añadir tests unitarios en `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java` para cada escenario del spec: primer tramo (5.000 → 0,10), segundo tramo (20.000 → 0,20), tercer tramo (50.000 → 0,30), primer límite (10.000 → 0,10), segundo límite (30.000 → 0,20), base cero (0 → 0,10), base justo por encima de un límite (10.001 → 0,20) y base nula o negativa → `IllegalArgumentException`. Verificación: `mvn test -f ADTR/pom.xml -q -B` queda todo verde.

## 2. Verificación global

- [ ] 2.1 Ejecutar la suite completa del módulo y confirmar que no hay regresión en `calcularCuota`: `mvn verify -f ADTR/pom.xml -q -B` termina en verde con los tests antiguos y los nuevos.
- [ ] 2.2 Confirmar la restricción de no modificar `calcularCuota`: `git diff` de `TarifaImpuesto.java` solo muestra la adición del método nuevo y del javadoc, sin cambios en `calcularCuota`.

## Workflow follow-up

- Archivar el cambio con `openspec archive tipo-marginal` cuando la implementación esté completa y la suite en verde.
- Verificar el resultado archivado: `openspec list --specs` muestra `tarifa-impuesto` con sus dos requisitos.
