# Design

## Context

Ver `proposal.md` para la motivación. El estado actual relevante es que
`TarifaImpuesto` (clase única, sin dependencias) ya define los límites de
tramo (`LIMITE_TRAMO_1`, `LIMITE_TRAMO_2`) y los tipos (`TIPO_TRAMO_1` a
`TIPO_TRAMO_3`) como constantes, valida la base inline (nula o negativa →
`IllegalArgumentException`) y compara la base con `compareTo`. Los tests son
JUnit 5 y comparan `BigDecimal` exactos (con escala incluida).

Restricción acordada: `calcularCuota` no se modifica en este cambio.

## Goals / Non-Goals

**Goals:**

- Añadir el método `tipoMarginal(BigDecimal base)` a `TarifaImpuesto` con
  el comportamiento fijado en la spec `tarifa-progresiva`.
- No modificar `calcularCuota` ni sus tests existentes.

**Non-Goals:**

- Refactorizar `TarifaImpuesto` (extraer métodos compartidos, reorganizar
  constantes, etc.).
- Añadir API pública más allá del propio método.
- Cambiar el cálculo o el redondeo de la cuota.

## Decisions

### Decisión 1: `tipoMarginal` independiente, sin tocar `calcularCuota`

`tipoMarginal` se implementa con sus propias comparaciones contra las
constantes existentes `LIMITE_TRAMO_1` y `LIMITE_TRAMO_2`, con `compareTo`
para que los límites pertenezcan al tramo inferior, igual que en
`calcularCuota`:

- Base menor o igual a `LIMITE_TRAMO_1` → `TIPO_TRAMO_1`.
- Base mayor que `LIMITE_TRAMO_1` y menor o igual a `LIMITE_TRAMO_2` →
  `TIPO_TRAMO_2`.
- Base mayor que `LIMITE_TRAMO_2` → `TIPO_TRAMO_3`.

Alternativa considerada: extraer un método privado que determine el tramo
y compartirlo entre ambos métodos. Rechazada porque obligaría a modificar
el cuerpo de `calcularCuota`, y se ha acordado no tocarla.

### Decisión 2: devolver las constantes `TIPO_TRAMO_x` existentes

`tipoMarginal` devuelve la constante del tramo en el que cae la base, sin
construir un `BigDecimal` nuevo en cada llamada.

Razón: `BigDecimal` es inmutable, por lo que devolver la constante
compartida es seguro, y ya tiene la forma exacta de dos decimales (0.10,
0.20, 0.30) que exige la spec.

Alternativa considerada: construir un `BigDecimal` nuevo por llamada
(copia o `setScale`). Rechazada: sin ventaja en coste ni seguridad.

### Decisión 3: duplicar la validación inline en `tipoMarginal`

`tipoMarginal` hace la misma comprobación que `calcularCuota` antes de
comparar (base nula o `signum() < 0` → `IllegalArgumentException`),
duplicándola inline.

Razón: extraer una validación compartida obligaría a modificar
`calcularCuota` para que la llamara, lo que la decisión 1 descarta.

## Risks / Trade-offs

- Lógica de tramos duplicada: si cambian los límites o los tipos, hay que
  actualizar `calcularCuota` y `tipoMarginal` a la vez. → Mitigación: los
  límites y tipos son las mismas constantes y la spec tiene escenarios de
  los límites que cubren ambos métodos; un cambio que olvide uno de los dos
  rompe los tests.
- Validación duplicada en dos métodos. → Mitigación: es una comprobación de
  una línea y los escenarios de base nula o negativa cubren los dos métodos.

## Migration Plan

Cambio puramente aditivo (un método y sus tests); no hay llamadores de
producción de `TarifaImpuesto` en el repositorio, así que no hay nada que
migrar ni coordinar. Rollback: eliminar el método y sus tests.

## Open Questions

Ninguna.
