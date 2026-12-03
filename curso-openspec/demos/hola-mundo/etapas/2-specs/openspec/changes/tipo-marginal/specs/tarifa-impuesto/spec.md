# Spec Delta

## Purpose

Recoge las reglas de la tarifa del impuesto de tres tramos progresivos de `ADTR`: qué tipo se aplica a una base según el tramo en el que cae.

## ADDED Requirements

### Requirement: Tipo marginal de una base
`TarifaImpuesto` MUST informar del tipo marginal de una base: el tipo del tramo en el que cae. Los tipos son 0,10 hasta 10.000, 0,20 hasta 30.000 y 0,30 por encima, y cada límite pertenece al tramo inferior. Una base nula o negativa MUST rechazarse igual que al calcular la cuota.

#### Scenario: Base en el primer tramo
- **WHEN** se pide el tipo marginal de una base de 5.000
- **THEN** el resultado es 0,10

#### Scenario: Base en el límite de un tramo
- **WHEN** se pide el tipo marginal de una base de 10.000
- **THEN** el resultado es 0,10

#### Scenario: Base en el tercer tramo
- **WHEN** se pide el tipo marginal de una base de 30.000,01
- **THEN** el resultado es 0,30

#### Scenario: Base negativa
- **WHEN** se pide el tipo marginal de una base de -1
- **THEN** se rechaza con el mismo error que al calcular la cuota de una base negativa
