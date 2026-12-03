# Spec Delta

## MODIFIED Requirements

### Requirement: Clase de origen tras la migración
La migración MUST vaciar la clase AduJava de origen: la clase conserva su API pública y cada método público se limita a derivar en el servicio, que se obtiene por la factoría del componente. El proyecto AduJava MUST depender solo del módulo `_API` del componente. Los tests de la clase de origen MUST seguir pasando sin cambiarlos.

#### Scenario: Cambios en ADTR al terminar
- **WHEN** termina la migración de `TarifaImpuesto`
- **THEN** `git status` en `ADTR` muestra cambios solo en `TarifaImpuesto.java` y en el `pom.xml` de su módulo

#### Scenario: Clientes de la clase AduJava
- **WHEN** termina la migración de `TarifaImpuesto` a `TRIB-CALC`
- **THEN** las firmas públicas de `TarifaImpuesto` no han cambiado y `TarifaImpuestoTest` pasa sin haberlo modificado

#### Scenario: Clase vaciada
- **WHEN** termina la migración de `TarifaImpuesto` a `TRIB-CALC`
- **THEN** `calcularCuota` es una sola sentencia que llama al servicio obtenido de `TRIB_CALC_Factory`, y la clase ya no tiene lógica ni constantes propias

#### Scenario: La clasificación la da por migrada
- **WHEN** se clasifica `ADTR` después de migrar `TarifaImpuesto` y subir el cambio
- **THEN** `TarifaImpuesto` está MIGRADA
