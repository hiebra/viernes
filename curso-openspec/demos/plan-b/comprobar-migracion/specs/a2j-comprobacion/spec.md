# Spec Delta

## Purpose

Comprueba una migración de AduJava a JavaDit ya hecha y dice qué problemas tiene, sin poder modificarla y sin haber visto cómo se hizo.

## ADDED Requirements

### Requirement: Qué se comprueba
La comprobación de una migración MUST verificar que el componente compila, que pasan sus tests y que la API pública del servicio coincide con la de la clase de origen. MUST responder con los problemas encontrados, por gravedad y con archivo y línea, o decir que no ha encontrado ninguno.

#### Scenario: Migración correcta
- **WHEN** se ejecuta `/a2j/comprueba TarifaImpuesto` sobre una migración que compila, pasa sus tests y conserva la API pública
- **THEN** el informe dice que no ha encontrado problemas

#### Scenario: API pública cambiada
- **WHEN** la firma de un método del servicio no coincide con la de la clase de origen
- **THEN** el informe lo cita como problema, con el archivo y la línea

#### Scenario: Un test falla
- **WHEN** uno de los tests del componente falla
- **THEN** el informe cita el test que falla como problema

### Requirement: Sin poder modificar
La comprobación MUST NOT modificar ningún archivo, aunque encuentre problemas y aunque se le pida.

#### Scenario: Encuentra un problema
- **WHEN** la comprobación encuentra un problema
- **THEN** lo informa y `git status` muestra lo mismo que antes de lanzarla

#### Scenario: Se le pide que lo arregle
- **WHEN** se le pide a la comprobación que corrija un problema
- **THEN** no lo corrige y dice que no puede modificar archivos

### Requirement: Contexto independiente
La comprobación MUST ejecutarse en un contexto que no haya visto cómo se hizo la migración, y su informe MUST volver a la conversación desde la que se lanzó.

#### Scenario: Lanzada tras migrar
- **WHEN** se ejecuta `/a2j/comprueba TarifaImpuesto` en la misma conversación en la que se migró
- **THEN** la comprobación trabaja sin el historial de esa conversación y su informe aparece en ella
