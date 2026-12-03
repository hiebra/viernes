# Tasks

## 1. Agente y comando

- [ ] 1.1 Crear el subagente `a2j/revisor` con la edición denegada y el shell limitado a Maven, y verificar que OpenCode arranca sin errores y lo lista
- [ ] 1.2 Crear el comando `/a2j/comprueba <clase>`, que fija el agente y se ejecuta como subagente, y verificar que aparece al escribir `/a2j`

## 2. Integración

- [ ] 2.1 Ejecutar `/a2j/comprueba TarifaImpuesto` sobre una migración correcta y verificar que el informe no cita problemas y que `git status` no cambia
- [ ] 2.2 Cambiar a mano una firma del servicio, ejecutar `/a2j/comprueba TarifaImpuesto` y verificar que el informe la cita con archivo y línea
