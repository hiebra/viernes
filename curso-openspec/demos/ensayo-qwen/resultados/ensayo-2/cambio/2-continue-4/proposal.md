# Propuesta

## Por qué

`TarifaImpuesto` calcula la cuota de un impuesto con tres tramos progresivos, pero no permite consultar qué tipo impositivo se aplica al último euro de una base. Quienes usan la tarifa (informes, cálculos parciales, control) necesitan conocer el tipo marginal de una base concreta sin tener que deducirlo del resultado de la cuota.

## Qué cambia

- `TarifaImpuesto` informa el tipo marginal de una base: el tipo del tramo en el que cae la base.
- Tramos de la tarifa (sin cambios):
  - 0,10 para bases desde 0 hasta 10.000
  - 0,20 para bases desde 10.000 hasta 30.000
  - 0,30 para bases por encima de 30.000
- Cada límite (10.000 y 30.000) pertenece al tramo inferior: una base de 10.000 tiene tipo marginal 0,10, y una base de 30.000 tiene tipo marginal 0,20.
- La base debe ser válida igual que en `calcularCuota`: no puede ser nula ni negativa.
- `calcularCuota` no cambia: ni su firma, su comportamiento ni su redondeo.

## Capacidades

### Nuevas

- `tarifa-impuesto`: Comportamiento de la tarifa progresiva del impuesto que modela `TarifaImpuesto`: tramos, límites y tipos aplicables a una base. Este cambio especifica únicamente la operación de tipo marginal; el cálculo de la cuota ya existe y no se re-especifica.

### Modificadas

- Ninguna: no hay specs previas en el proyecto.

## Impacto

- `ADTR/src/main/java/es/aeat/dit/adu/adtr/TarifaImpuesto.java`: se añade una operación pública de tipo marginal que reutiliza los tramos ya definidos en la clase; `calcularCuota` queda intacta.
- `ADTR/src/test/java/es/aeat/dit/adu/adtr/TarifaImpuestoTest.java`: nuevos tests del tipo marginal (cada tramo, los límites y base nula o negativa).
- Sin cambios en dependencias, APIs externas ni en otros componentes.
