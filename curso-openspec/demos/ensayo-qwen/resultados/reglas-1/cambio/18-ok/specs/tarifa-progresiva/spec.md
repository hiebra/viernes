# Spec Delta

## Purpose

Define el comportamiento de la tarifa de impuesto por tramos progresivos: cómo se calcula la cuota a partir de una base y cuál es el tipo del tramo en el que cae esa base.

## ADDED Requirements

### Requirement: Tramos progresivos de la cuota
La tarifa SHALL calcular la cuota por tramos progresivos: la parte de la base hasta 10.000 se aplica al 10 %, la parte que excede 10.000 hasta 30.000 al 20 %, y la parte que excede 30.000 al 30 %. La cuota es la suma de las partes aplicables.

#### Scenario: Base en el primer tramo
- **WHEN** se calcula la cuota con una base de 5000
- **THEN** la cuota es 500.00 (10 % de 5000)

#### Scenario: Base en dos tramos
- **WHEN** se calcula la cuota con una base de 20000
- **THEN** la cuota es 3000.00 (10.000 al 10 % más 10.000 al 20 %)

#### Scenario: Base en los tres tramos
- **WHEN** se calcula la cuota con una base de 50000
- **THEN** la cuota es 11000.00 (10.000 al 10 %, 20.000 al 20 % y 20.000 al 30 %)

#### Scenario: Cuota para base cero
- **WHEN** se calcula la cuota con una base de 0
- **THEN** la cuota es 0.00

### Requirement: Redondeo de la cuota
La cuota SHALL devolverse redondeada a dos decimales, con redondeo HALF_UP.

#### Scenario: Redondeo a dos decimales
- **WHEN** se calcula la cuota con una base de 1234.565
- **THEN** la cuota es 123.46 (123.4565 redondeado a dos decimales)

### Requirement: Bases nulas o negativas
La tarifa SHALL lanzar una `IllegalArgumentException` cuando la base es nula o negativa, tanto en el cálculo de la cuota como en la consulta del tipo marginal. No se fija el texto del mensaje.

#### Scenario: Base negativa en la cuota
- **WHEN** se calcula la cuota con una base de -1
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base nula en la cuota
- **WHEN** se calcula la cuota con una base nula
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base nula en el tipo marginal
- **WHEN** se consulta el tipo marginal con una base nula
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base negativa en el tipo marginal
- **WHEN** se consulta el tipo marginal con una base de -1
- **THEN** se lanza `IllegalArgumentException`

### Requirement: Tipo marginal de la tarifa
La tarifa SHALL permitir consultar el tipo marginal de una base: el tipo del tramo en el que cae la base, devuelto con forma exacta de dos decimales: 0.10, 0.20 o 0.30.

#### Scenario: Tipo marginal del primer tramo
- **WHEN** se consulta el tipo marginal con una base de 5000
- **THEN** se devuelve 0.10

#### Scenario: Tipo marginal del segundo tramo
- **WHEN** se consulta el tipo marginal con una base de 20000
- **THEN** se devuelve 0.20

#### Scenario: Tipo marginal del tercer tramo
- **WHEN** se consulta el tipo marginal con una base de 50000
- **THEN** se devuelve 0.30

### Requirement: Pertenencia de los límites de tramo
Cada límite de tramo SHALL pertenecer al tramo inferior: una base igual a 10.000 cae en el primer tramo y una base igual a 30.000 cae en el segundo. La base 0 cae en el primer tramo.

#### Scenario: Tipo marginal para base cero
- **WHEN** se consulta el tipo marginal con una base de 0
- **THEN** se devuelve 0.10

#### Scenario: Base igual al primer límite
- **WHEN** se consulta el tipo marginal con una base de 10.000
- **THEN** se devuelve 0.10

#### Scenario: Base igual al segundo límite
- **WHEN** se consulta el tipo marginal con una base de 30.000
- **THEN** se devuelve 0.20

#### Scenario: Base superior al segundo límite
- **WHEN** se consulta el tipo marginal con una base de 30.000,01
- **THEN** se devuelve 0.30
