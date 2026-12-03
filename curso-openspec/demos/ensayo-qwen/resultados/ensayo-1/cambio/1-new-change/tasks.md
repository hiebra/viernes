# Tareas

## 1. Tipo marginal en TarifaImpuesto

- [ ] 1.1 Añadir el método público `tipoMarginal(BigDecimal base)` en `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java` según design.md (validación de base nula o negativa con el mismo mensaje que `calcularCuota`, decisión del tramo con `compareTo` y `<=` para que cada límite pertenezca al tramo inferior, retorno de las constantes `TIPO_TRAMO_1/2/3` existentes) y verificar que compila con `mvn compile -f ADTR/pom.xml -q -B`
- [ ] 1.2 Añadir tests de `tipoMarginal` en `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java` cubriendo los escenarios de la spec (5.000 → 0,10; 10.000 → 0,10; 20.000 → 0,20; 30.000 → 0,20; 50.000 → 0,30; base nula y base -1 → `IllegalArgumentException`) y verificar que pasan con `mvn verify -f ADTR/pom.xml -q -B`

## 2. Verificación de la cuota

- [ ] 2.1 Comprobar que `calcularCuota` no ha cambiado (el diff de `TarifaImpuesto.java` solo añade `tipoMarginal` y su Javadoc) y verificar que los tests existentes de cuota (`soloPrimerTramo`, `dosTramos`, `tresTramos`, `redondeoADosDecimales`, `baseNegativa`) siguen pasando junto con los nuevos, ejecutando `mvn verify -f ADTR/pom.xml -q -B`
