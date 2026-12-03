# Spec Delta

## Purpose

Dice, sin el criterio de un modelo, qué clases públicas de un repositorio AduJava se pueden migrar ahora a JavaDit, cuáles no y por qué.

## ADDED Requirements

### Requirement: Estado de cada clase pública
La herramienta MUST dar a cada clase pública de un repositorio AduJava exactamente uno de cuatro estados: MIGRADA, BLOQUEADA, REQUIERE CRITERIO o MIGRABLE. El estado MUST calcularse solo con el código, mirando únicamente los métodos públicos de la clase y sin intervención de un modelo.

#### Scenario: Clase migrable
- **WHEN** una clase pública no usa ninguna clase AduJava sin migrar, no llama a ningún servicio JavaDit y tiene algún método público con lógica
- **THEN** su estado es MIGRABLE

#### Scenario: Clase ya migrada
- **WHEN** todos los métodos públicos de una clase se limitan a derivar en un servicio JavaDit
- **THEN** su estado es MIGRADA

#### Scenario: Clase que requiere criterio
- **WHEN** una clase pública llama a algún servicio JavaDit y no todos sus métodos públicos son derivaciones
- **THEN** su estado es REQUIERE CRITERIO

### Requirement: Las dependencias se miran primero
La herramienta MUST dar por BLOQUEADA a toda clase pública que use alguna clase AduJava que no esté MIGRADA, sin analizar nada más de ella, y MUST decir qué clases la bloquean. No hay migración parcial: una clase se migra entera o no se migra.

#### Scenario: Clase bloqueada
- **WHEN** una clase pública usa una clase AduJava que no está MIGRADA
- **THEN** su estado es BLOQUEADA y la salida nombra la clase que la bloquea

#### Scenario: Bloqueada aunque llame a servicios
- **WHEN** una clase pública usa una clase AduJava que no está MIGRADA y además llama a servicios JavaDit
- **THEN** su estado es BLOQUEADA, no REQUIERE CRITERIO

#### Scenario: Basta un método
- **WHEN** solo uno de los métodos públicos de una clase usa una clase AduJava que no está MIGRADA
- **THEN** la clase entera está BLOQUEADA

### Requirement: Totales y listas por estado
La herramienta MUST dar, para el repositorio que se le indique, cuántas clases hay en cada estado y, si se pide, la lista de las clases de un estado, con su nombre completo y ordenadas de más a menos líneas.

#### Scenario: Totales de ADTR
- **WHEN** se clasifica `ADTR`, cuya única clase pública es `TarifaImpuesto`, que no usa otras clases AduJava ni llama a servicios JavaDit
- **THEN** la salida da 1 clase MIGRABLE y 0 en los demás estados

#### Scenario: Lista de migrables
- **WHEN** se pide la lista de las clases migrables
- **THEN** salen solo las clases MIGRABLE, con su nombre completo y de más a menos líneas

### Requirement: Resultado repetible y sin efectos
La herramienta MUST dar la misma salida para el mismo código, MUST NOT modificar ningún archivo y MUST fallar, sin clasificar nada, cuando no pueda leer el código que necesita.

#### Scenario: Dos ejecuciones seguidas
- **WHEN** se ejecuta dos veces sobre el mismo commit
- **THEN** las dos salidas son idénticas y `git status` no muestra ningún cambio

#### Scenario: Índice no disponible
- **WHEN** el índice del código no responde
- **THEN** la herramienta termina con error y no da ninguna clasificación
