# Spec Delta

## Purpose

Da los datos exactos de una clase AduJava migrable, calculados con el código y sin el criterio de un modelo, para que su migración parta de hechos.

## ADDED Requirements

### Requirement: Ficha de una clase migrable
La herramienta MUST mostrar, para una clase MIGRABLE indicada por su nombre completo, su ficha: un texto plano cuya primera línea es la ruta del archivo de la clase. La ficha MUST llevar solo datos calculados con el código.

#### Scenario: Ficha de TarifaImpuesto
- **WHEN** se pide la ficha de `es.aeat.dit.adu.adtr.TarifaImpuesto`
- **THEN** la herramienta muestra solo esa ficha, y su primera línea es la ruta de `TarifaImpuesto.java`

#### Scenario: Clase que no es migrable
- **WHEN** se pide la ficha de una clase BLOQUEADA, MIGRADA o que requiere criterio
- **THEN** la herramienta falla, dice el estado de la clase y que solo hay ficha de las clases migrables

#### Scenario: Clase que no existe
- **WHEN** se pide la ficha de un nombre que no corresponde a ninguna clase pública del repositorio
- **THEN** la herramienta falla y nombra la clase que no ha encontrado

### Requirement: Contenido de la ficha
La ficha MUST llevar: el estado de la clase; si tiene estado propio (campos de instancia) y cuál; la firma de cada método público, con archivo y línea; los métodos con lógica y sus líneas; sus dependencias de AduJava; y los tests que la nombran, con los métodos públicos que ningún test nombra.

#### Scenario: Contenido de la ficha de TarifaImpuesto
- **WHEN** se pide la ficha de `es.aeat.dit.adu.adtr.TarifaImpuesto`
- **THEN** la ficha dice que es MIGRABLE, que no tiene campos de instancia, que su API pública es `public BigDecimal calcularCuota(BigDecimal base)`, que no depende de ninguna clase AduJava y que la nombra `TarifaImpuestoTest`

#### Scenario: Método público sin test
- **WHEN** ningún test nombra uno de los métodos públicos de la clase
- **THEN** la ficha lo lista entre los métodos públicos que ningún test nombra
