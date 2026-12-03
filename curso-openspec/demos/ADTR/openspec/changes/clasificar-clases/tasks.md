# Tasks

## 1. Plugin

- [ ] 1.1 Crear el plugin de Maven con el goal `adujava:migrar` y el parámetro `-Drepo`, y verificar que `mvn adujava:migrar -Drepo=ADTR` se ejecuta y termina sin error

## 2. Clasificación

- [ ] 2.1 Calcular MIGRADA, REQUIERE CRITERIO y MIGRABLE a partir del árbol de `javac`, y verificar con un test por escenario del requisito «Estado de cada clase pública»
- [ ] 2.2 Calcular BLOQUEADA a partir de las dependencias de AduJava, antes que cualquier otro estado, y verificar con un test por escenario del requisito «Las dependencias se miran primero»

## 3. Salida

- [ ] 3.1 Dar los totales por estado y las listas con `-Dlista`, y verificar con un test que el orden es de más a menos líneas
- [ ] 3.2 Fallar cuando el índice no responde, y verificar con un test que no se da ninguna clasificación

## 4. Integración

- [ ] 4.1 Ejecutar el goal dos veces sobre `ADTR` y verificar que da 1 clase MIGRABLE, que las dos salidas son idénticas y que `git status` no muestra cambios
