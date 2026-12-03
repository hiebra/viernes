# Spec Delta

## Purpose

Define qué se obtiene al migrar una clase AduJava a un componente JavaDit y qué garantías da la migración sobre el comportamiento y sobre el código de origen.

## ADDED Requirements

### Requirement: Servicio equivalente en el componente
Al migrar una clase AduJava a un componente JavaDit, la solución MUST crear en ese componente un servicio con los mismos métodos públicos y las mismas firmas que la clase de origen. El servicio MUST obtenerse por la factoría del componente y su implementación MUST NOT guardar estado en campos de instancia.

#### Scenario: Migrar TarifaImpuesto a TRIB-CALC
- **WHEN** se ejecuta `/a2j/migra TarifaImpuesto TRIB-CALC`
- **THEN** `TRIB-CALC` tiene un servicio `TarifaImpuestoSrv` con el método `calcularCuota(BigDecimal)`, y `TRIB_CALC_Factory.getTarifaImpuestoSrv()` lo devuelve

#### Scenario: Implementación sin estado
- **WHEN** termina la migración de una clase
- **THEN** la implementación del servicio solo tiene constantes: ningún campo de instancia

### Requirement: Mismo comportamiento, probado
El servicio MUST dar los mismos resultados que la clase de origen, incluidos los redondeos y los errores. Todos los tests de la clase de origen MUST llevarse al componente, y la migración MUST NOT darse por terminada hasta que el componente compile y pasen todos. Ningún test MUST cambiarse para que pase.

#### Scenario: Tests de TarifaImpuesto
- **WHEN** termina la migración de `TarifaImpuesto`, que tiene 5 tests
- **THEN** `mvn verify` en `TRIB-CALC` termina con 5 tests ejecutados y ningún fallo

#### Scenario: Un test falla
- **WHEN** uno de los tests llevados al componente falla
- **THEN** la migración no se da por terminada y se corrige el servicio, no el test

### Requirement: Clase de origen tras la migración
La migración MUST NOT modificar la clase AduJava de origen ni su proyecto. Los clientes de la clase siguen usando su lógica original.

#### Scenario: Cambios en ADTR al terminar
- **WHEN** termina la migración de `TarifaImpuesto`
- **THEN** `git status` en `ADTR` no muestra cambios en su código ni en sus `pom.xml`
