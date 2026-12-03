# tarifa-impuesto Specification

## Purpose
Define el comportamiento de la tarifa progresiva del impuesto en lo relativo al tipo aplicable a una base, de modo que se pueda consultar el tipo marginal de cualquier base válida.

## Requirements

### Requirement: Tipo marginal de una base
La tarifa SHALL informar el tipo marginal de una base: el tipo del tramo de la tarifa en el que cae la base. Los tramos de la tarifa SHALL ser 0,10 para bases desde 0 hasta 10.000, 0,20 para bases desde 10.000 hasta 30.000 y 0,30 para bases por encima de 30.000. Cada límite de tramo (10.000 y 30.000) SHALL pertenecer al tramo inferior.

#### Scenario: Base en el primer tramo
- **WHEN** se consulta el tipo marginal de una base de 5.000
- **THEN** la tarifa informa el tipo 0,10

#### Scenario: Base en el segundo tramo
- **WHEN** se consulta el tipo marginal de una base de 20.000
- **THEN** la tarifa informa el tipo 0,20

#### Scenario: Base en el tercer tramo
- **WHEN** se consulta el tipo marginal de una base de 50.000
- **THEN** la tarifa informa el tipo 0,30

#### Scenario: Base igual al primer límite
- **WHEN** se consulta el tipo marginal de una base de 10.000
- **THEN** la tarifa informa el tipo 0,10

#### Scenario: Base igual al segundo límite
- **WHEN** se consulta el tipo marginal de una base de 30.000
- **THEN** la tarifa informa el tipo 0,20

#### Scenario: Base cero
- **WHEN** se consulta el tipo marginal de una base de 0
- **THEN** la tarifa informa el tipo 0,10

#### Scenario: Base justo por encima de un límite
- **WHEN** se consulta el tipo marginal de una base de 10.001
- **THEN** la tarifa informa el tipo 0,20

### Requirement: Base inválida para el tipo marginal
La tarifa SHALL rechazar una base nula o negativa al informar el tipo marginal, lanzando una IllegalArgumentException. Esta restricción de validez MUST ser la misma que la aplicada por el cálculo de la cuota.

#### Scenario: Base nula
- **WHEN** se consulta el tipo marginal de una base nula
- **THEN** la tarifa lanza una IllegalArgumentException

#### Scenario: Base negativa
- **WHEN** se consulta el tipo marginal de una base de -1
- **THEN** la tarifa lanza una IllegalArgumentException
