# Spec Delta

## Purpose

Define cómo se aplica la tarifa del impuesto a una base, con tramos progresivos, y en particular qué tipo marginal corresponde a cada base: el tipo del tramo en el que cae.

## ADDED Requirements

### Requirement: Tipo marginal de una base
La clase `TarifaImpuesto` SHALL informar el tipo marginal de una base: el tipo del tramo en el que cae la base. Los tramos son: hasta 10.000 (incluido) el tipo SHALL ser 0,10; desde 10.000 (excluido) hasta 30.000 (incluido) el tipo SHALL ser 0,20; por encima de 30.000 el tipo SHALL ser 0,30. Cada límite pertenece al tramo inferior.

#### Scenario: Base en el primer tramo
- **WHEN** la base es menor que 10.000 (por ejemplo, 5.000)
- **THEN** el tipo marginal es 0,10

#### Scenario: Base exactamente en el límite de 10.000
- **WHEN** la base es exactamente 10.000
- **THEN** el tipo marginal es 0,10

#### Scenario: Base en el segundo tramo
- **WHEN** la base es mayor que 10.000 y menor o igual que 30.000 (por ejemplo, 20.000)
- **THEN** el tipo marginal es 0,20

#### Scenario: Base exactamente en el límite de 30.000
- **WHEN** la base es exactamente 30.000
- **THEN** el tipo marginal es 0,20

#### Scenario: Base en el tercer tramo
- **WHEN** la base es mayor que 30.000 (por ejemplo, 50.000)
- **THEN** el tipo marginal es 0,30

#### Scenario: Base cero
- **WHEN** la base es 0
- **THEN** el tipo marginal es 0,10

### Requirement: Validación de la base en el tipo marginal
El informe del tipo marginal SHALL validar la base de forma consistente con el cálculo de la cuota: una base nula o negativa MUST lanzar `IllegalArgumentException`.

#### Scenario: Base nula
- **WHEN** la base es nula
- **THEN** se lanza `IllegalArgumentException` y no se informa ningún tipo

#### Scenario: Base negativa
- **WHEN** la base es negativa (por ejemplo, -1)
- **THEN** se lanza `IllegalArgumentException` y no se informa ningún tipo
