# Tasks

## 1. Skill

- [ ] 1.1 Crear la skill `servicio-javadit` con sus pasos y `references/convenciones.md`, y verificar que OpenCode la lista al arrancar en `ADTR`
- [ ] 1.2 Añadir `scripts/comprueba.ps1`, que compila el componente y pasa sus tests, y verificar que sobre `TRIB-CALC` sin cambios termina con código 0

## 2. Agente y comando

- [ ] 2.1 Crear el agente `a2j/migrador` con sus límites y verificar que OpenCode arranca sin errores y lo lista
- [ ] 2.2 Crear el comando `/a2j/migra <clase> <componente>`, que fija el agente y pide usar la skill, y verificar que aparece al escribir `/a2j`

## 3. Integración

- [ ] 3.1 Ejecutar `/a2j/migra TarifaImpuesto TRIB-CALC` y verificar que `mvn verify` en `TRIB-CALC` termina con 5 tests y ningún fallo, y que `git status` en `ADTR` no muestra cambios en su código
