# Tasks

## 1. Ficha

- [ ] 1.1 Añadir el parámetro `-Dclase` al goal y verificar con un test que la salida es solo la ficha y que su primera línea es la ruta del archivo
- [ ] 1.2 Rellenar la ficha con el estado, los campos de instancia, la API pública, los métodos con lógica, las dependencias y los tests, y verificar con un test por escenario del requisito «Contenido de la ficha»
- [ ] 1.3 Fallar cuando la clase no es migrable o no existe, y verificar con un test por cada caso

## 2. Integración

- [ ] 2.1 Ejecutar `mvn adujava:migrar -Dclase=es.aeat.dit.adu.adtr.TarifaImpuesto` y verificar que la ficha coincide con el escenario «Contenido de la ficha de TarifaImpuesto»
