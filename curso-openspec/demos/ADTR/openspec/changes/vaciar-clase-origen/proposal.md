# Proposal

## Why

Tras el cambio `migrar-clase`, la lógica está en dos sitios: en el servicio nuevo y en la clase AduJava. Los clientes siguen usando la copia antigua, y `mvn adujava:migrar` sigue viendo la clase como MIGRABLE. La migración no ha terminado hasta que la clase de origen deja de tener lógica.

## What Changes

- **Cambia** lo que la migración hace con la clase de origen: antes no la tocaba; ahora la vacía. La clase conserva su API pública y cada método público solo deriva en el servicio.
- El proyecto AduJava pasa a depender del módulo `_API` del componente.

Modifica un requisito que añade `migrar-clase`. Mientras ese cambio no esté archivado, este no se puede archivar.

## Capabilities

### New Capabilities

Ninguna.

### Modified Capabilities

- `a2j-migracion`: cambia el requisito «Clase de origen tras la migración».

## Impact

- La skill `servicio-javadit` y el agente `a2j/migrador`, que ahora también escriben en el proyecto AduJava.
- El `pom.xml` de `ADTR` (una dependencia nueva) y la clase que se migre.
