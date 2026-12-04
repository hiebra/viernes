# Spec Delta

## Purpose

Define el contrato de comportamiento de la tarifa de impuesto por tramos progresivos: el cálculo de la cuota a partir de una base y el tipo marginal del tramo en el que cae esa base.

## ADDED Requirements

### Requirement: Tramos de la tarifa
La tarifa SHALL estar formada por tres tramos progresivos: de 0 a 10000, tipo 0.10; de 10000 a 30000, tipo 0.20; por encima de 30000, tipo 0.30. Cada límite de tramo pertenece al tramo inferior.

#### Scenario: Base en el primer tramo
- **WHEN** la base es 5000
- **THEN** la base cae en el primer tramo (tipo 0.10)

#### Scenario: Base en el segundo tramo
- **WHEN** la base es 15000
- **THEN** la base cae en el segundo tramo (tipo 0.20)

#### Scenario: Base en el tercer tramo
- **WHEN** la base es 50000
- **THEN** la base cae en el tercer tramo (tipo 0.30)

#### Scenario: Base igual al primer límite
- **WHEN** la base es exactamente 10000
- **THEN** la base cae en el primer tramo (tipo 0.10), porque cada límite pertenece al tramo inferior

#### Scenario: Base igual al segundo límite
- **WHEN** la base es exactamente 30000
- **THEN** la base cae en el segundo tramo (tipo 0.20), porque cada límite pertenece al tramo inferior

### Requirement: Cálculo de la cuota
La cuota SHALL ser la suma, para cada tramo, de la parte de la base que cae en ese tramo multiplicada por el tipo del tramo, redondeada al final a dos decimales con redondeo HALF_UP.

#### Scenario: Base en el primer tramo
- **WHEN** se calcula la cuota de una base de 5000
- **THEN** la cuota es 500.00

#### Scenario: Base que ocupa dos tramos
- **WHEN** se calcula la cuota de una base de 20000
- **THEN** la cuota es 3000.00 (10000 × 0.10 + 10000 × 0.20)

#### Scenario: Base que ocupa los tres tramos
- **WHEN** se calcula la cuota de una base de 50000
- **THEN** la cuota es 11000.00 (10000 × 0.10 + 20000 × 0.20 + 20000 × 0.30)

#### Scenario: Cuota con redondeo a dos decimales
- **WHEN** se calcula la cuota de una base de 1234.565
- **THEN** la cuota es 123.46 (123.4565 redondeado a dos decimales)

#### Scenario: Base cero
- **WHEN** se calcula la cuota de una base de 0
- **THEN** la cuota es 0.00

### Requirement: Validación de la base
Toda operación de la tarifa (cálculo de la cuota y consulta del tipo marginal) SHALL rechazar una base nula o negativa lanzando `IllegalArgumentException`, sin calcular cuota ni tipo.

#### Scenario: Base nula en el cálculo de la cuota
- **WHEN** se calcula la cuota de una base nula
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base negativa en el cálculo de la cuota
- **WHEN** se calcula la cuota de una base de -1
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base nula en el tipo marginal
- **WHEN** se consulta el tipo marginal de una base nula
- **THEN** se lanza `IllegalArgumentException`

#### Scenario: Base negativa en el tipo marginal
- **WHEN** se consulta el tipo marginal de una base de -1
- **THEN** se lanza `IllegalArgumentException`

### Requirement: Tipo marginal
El tipo marginal SHALL ser el tipo del tramo en el que cae la base, devuelto como `BigDecimal` con el valor 0.10, 0.20 o 0.30, según el tramo en el que caiga la base.

#### Scenario: Tipo marginal para base cero
- **WHEN** se consulta el tipo marginal de una base de 0
- **THEN** el tipo marginal es 0.10

#### Scenario: Tipo marginal dentro del primer tramo
- **WHEN** se consulta el tipo marginal de una base de 9999.99
- **THEN** el tipo marginal es 0.10

#### Scenario: Tipo marginal en el primer límite
- **WHEN** se consulta el tipo marginal de una base de 10000
- **THEN** el tipo marginal es 0.10

#### Scenario: Tipo marginal dentro del segundo tramo
- **WHEN** se consulta el tipo marginal de una base de 15000
- **THEN** el tipo marginal es 0.20

#### Scenario: Tipo marginal en el segundo límite
- **WHEN** se consulta el tipo marginal de una base de 30000
- **THEN** el tipo marginal es 0.20

#### Scenario: Tipo marginal justo sobre el segundo límite
- **WHEN** se consulta el tipo marginal de una base de 30000.01
- **THEN** el tipo marginal es 0.30

#### Scenario: Tipo marginal muy por encima del segundo límite
- **WHEN** se consulta el tipo marginal de una base de 50000
- **THEN** el tipo marginal es 0.30
