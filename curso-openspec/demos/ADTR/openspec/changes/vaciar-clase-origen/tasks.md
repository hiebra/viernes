# Tasks

## 1. Skill y agente

- [ ] 1.1 Añadir a la skill `servicio-javadit` el paso de vaciado, después de `scripts/comprueba.ps1`, y verificar que el paso aparece al cargarla
- [ ] 1.2 Ampliar los límites del agente `a2j/migrador` a la clase de origen y al `pom.xml` de su proyecto, y verificar que OpenCode arranca sin errores

## 2. Integración

- [ ] 2.1 Ejecutar `/a2j/migra TarifaImpuesto TRIB-CALC` y verificar que `mvn test` en `ADTR` termina con 5 tests y ningún fallo sin haber modificado `TarifaImpuestoTest`
- [ ] 2.2 Verificar que `calcularCuota` es una sola sentencia que llama al servicio y que `mvn adujava:migrar -Drepo=ADTR` da `TarifaImpuesto` por MIGRADA
