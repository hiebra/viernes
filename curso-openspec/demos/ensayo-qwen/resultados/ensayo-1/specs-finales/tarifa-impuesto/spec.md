# tarifa-impuesto Specification

## Purpose
Define el comportamiento de la tarifa de impuesto progresiva del módulo ADTR: el cálculo de la cuota por tramos con redondeo a dos decimales, y el informe del tipo marginal de una base.

## Requirements

### Requirement: Cálculo progresivo de la cuota
La tarifa deberá calcular la cuota de un impuesto aplicando tres tramos progresivos a la base: 10 % sobre la parte de la base hasta 10.000, 20 % sobre la parte comprendida entre 10.000 y 30.000, y 30 % sobre la parte superior a 30.000. La cuota resultante deberá redondearse a dos decimales con redondeo HALF_UP.

#### Scenario: Base íntegra en el primer tramo
- **WHEN** se solicita la cuota de una base de 5.000
- **THEN** la cuota es 500,00

#### Scenario: Base en el primer y el segundo tramo
- **WHEN** se solicita la cuota de una base de 20.000
- **THEN** la cuota es 3.000,00 (10.000 al 10 % más 10.000 al 20 %)

#### Scenario: Base en los tres tramos
- **WHEN** se solicita la cuota de una base de 50.000
- **THEN** la cuota es 11.000,00 (10.000 al 10 %, 20.000 al 20 % y 20.000 al 30 %)

#### Scenario: Redondeo a dos decimales
- **WHEN** se solicita la cuota de una base de 1.234,565 (123,4565 al 10 %)
- **THEN** la cuota es 123,46

### Requirement: Informe del tipo marginal
La tarifa deberá informar el tipo marginal de una base: el tipo del tramo en el que cae. El tipo marginal será 0,10 para bases menores o iguales a 10.000, 0,20 para bases mayores que 10.000 y menores o iguales a 30.000, y 0,30 para bases mayores que 30.000. Cada límite pertenece al tramo inferior: una base de exactamente 10.000 tiene tipo marginal 0,10 y una base de exactamente 30.000 tiene tipo marginal 0,20.

#### Scenario: Tipo marginal en el primer tramo
- **WHEN** se solicita el tipo marginal de una base de 5.000
- **THEN** el tipo marginal es 0,10

#### Scenario: El límite de 10.000 pertenece al primer tramo
- **WHEN** se solicita el tipo marginal de una base de 10.000
- **THEN** el tipo marginal es 0,10

#### Scenario: Tipo marginal en el segundo tramo
- **WHEN** se solicita el tipo marginal de una base de 20.000
- **THEN** el tipo marginal es 0,20

#### Scenario: El límite de 30.000 pertenece al segundo tramo
- **WHEN** se solicita el tipo marginal de una base de 30.000
- **THEN** el tipo marginal es 0,20

#### Scenario: Tipo marginal en el tercer tramo
- **WHEN** se solicita el tipo marginal de una base de 50.000
- **THEN** el tipo marginal es 0,30

### Requirement: Validación de la base
La tarifa deberá rechazar con un error cualquier base nula o negativa, tanto al calcular la cuota como al informar el tipo marginal.

#### Scenario: Base nula en el cálculo de la cuota
- **WHEN** se solicita la cuota de una base nula
- **THEN** la operación se rechaza con un IllegalArgumentException

#### Scenario: Base negativa en el cálculo de la cuota
- **WHEN** se solicita la cuota de una base de -1
- **THEN** la operación se rechaza con un IllegalArgumentException

#### Scenario: Base nula en el tipo marginal
- **WHEN** se solicita el tipo marginal de una base nula
- **THEN** la operación se rechaza con un IllegalArgumentException

#### Scenario: Base negativa en el tipo marginal
- **WHEN** se solicita el tipo marginal de una base de -1
- **THEN** la operación se rechaza con un IllegalArgumentException
