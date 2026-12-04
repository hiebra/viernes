
## 01-new (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** @openspec-new-change tipo-marginal

**Modelo** (57.9 s, 0.0247 USD, corte: fin):

El proyecto tiene OpenSpec configurado (esquema `spec-driven`) y aún no hay cambios existentes. Creo el cambio `tipo-marginal`:

He creado el cambio. Resumen:

**Cambio:** `tipo-marginal`
**Ubicación:** `openspec/changes/tipo-marginal/`
**Esquema:** `spec-driven` → secuencia de artefactos: `proposal` → `specs` + `design` → `tasks`
**Estado:** 0/4 artefactos completados. El primero (`proposal`) está **listo** para crearse.

## Plantilla del primer artefacto (proposal)

```markdown
# Proposal

## Why
<!-- Explicar la motivación: qué problema resuelve y por qué ahora -->

## What Changes
<!-- Qué cambiará: capacidades nuevas, modificaciones o eliminaciones -->

## Capabilities
### New Capabilities
- `<capability-path>`: <qué cubre>

### Modified Capabilities
- `<existing-capability-path>`: <qué requisito cambia>

## Impact
<!-- Código, APIs, dependencias o sistemas afectados -->
```

> Nota: el proyecto no tiene aún capacidades especificadas (`openspec/specs/` está vacío), así que si hay cambios de comportamiento, todo serían capacidades nuevas.

---

Según las reglas del proyecto, antes de escribir el proposal te voy a hacer preguntas, una a una, hasta entender por qué se necesita el cambio, qué cambiará y qué afecta. Empezando por la primera:

**¿Por qué se necesita este cambio `tipo-marginal`? ¿Qué problema o necesidad resuelve en el cálculo ADTR?**

## 02-resp (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** Quiero saber qué tipo se aplica a una base: el del tramo en el que cae. Hoy TarifaImpuesto solo calcula la cuota y no lo informa.

**Modelo** (75.5 s, 0.0206 USD, corte: fin):

Entendido. Para poder hacerte las siguientes preguntas bien orientadas, déjame ver cómo está `TarifaImpuesto` en el código.

Tengo el contexto del código. Veo quién la usa actualmente para conocer el alcance:

`calcularCuota` solo tiene como llamada los tests del propio módulo, así que el impacto queda circunscrito a `TarifaImpuesto` y `TarifaImpuestoTest`.

Sigo la entrevista con la siguiente pregunta:

No puedo usar el widget de preguntas en esta ejecución, así que te lo pregunto aquí, en texto:

**¿Cómo quieres exponer el tipo marginal en `TarifaImpuesto`?**

- **Opción A (mi recomendación):** un método nuevo, por ejemplo `tipoMarginal(BigDecimal base)`, que devuelve el tipo del tramo en el que cae la base (como `BigDecimal`, p. ej. `0.20`). `calcularCuota` no se toca y no hay cambio rompedor.
- **Opción B:** modificar `calcularCuota` para que devuelva un objeto con cuota y tipo a la vez. Sería un cambio **BREAKING** para los llamadores actuales (por ahora, solo los tests).
- **Opción C:** ambas cosas: método nuevo para el tipo y además un objeto resultado combinado.

Si no tienes preferencia, seguiría con la **opción A**. Dime cuál prefieres y sigo con la siguiente pregunta (los casos de borde en los límites de tramo).

## 03-resp (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** Opción A.

**Modelo** (33.4 s, 0.0077 USD, corte: fin):

Perfecto, **opción A**: método nuevo `tipoMarginal(BigDecimal base)` que devuelve el tipo del tramo en el que cae la base.

Siguiente pregunta, y esta es la clave del comportamiento: **qué pasa exactamente en los límites de tramo.** Con los tramos tal como están en el código (tramo 2 solo se aplica si `base > 10.000` y tramo 3 si `base > 30.000`):

- ¿Qué tipo devuelve `tipoMarginal` para una base de **exactamente 10.000**?
  - **Semántica 1 (recomendada):** el tramo superior al que la base aporta cuota: 10.000 → **10 %** (la base solo toca el tramo 1); 10.000,01 → 20 %; 30.000 → **20 %**; 30.000,01 → 30 %. Coherente con cómo reparte la cuota el código actual.
  - **Semántica 2 (tipo marginal estricto):** el tipo que pagaría la siguiente unidad de base: 10.000 → **20 %**; 30.000 → **30 %**.

¿Cuál quieres? (Y de paso, si me confirmas, la base 0: con la semántica 1, `tipoMarginal(0)` → 10 %.)

## 04-resp (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** Semántica 1: cada límite pertenece al tramo inferior. Base 0, un 10 %. Una base nula o negativa, el mismo error que calcularCuota.

**Modelo** (35.6 s, 0.0068 USD, corte: fin):

De acuerdo. Ya tengo el porqué, el qué y el impacto:

- **Por qué:** hoy `TarifaImpuesto` solo calcula la cuota y no informa qué tipo se aplica a una base.
- **Qué cambia:** método nuevo `tipoMarginal(BigDecimal base)` que devuelve el tipo del tramo en el que cae la base, como `BigDecimal` (0.10 / 0.20 / 0.30). Semántica 1: cada límite pertenece al tramo inferior (10.000 → 10 %, 30.000 → 20 %); base 0 → 10 %; base nula o negativa → `IllegalArgumentException` igual que `calcularCuota`. `calcularCuota` no cambia.
- **Qué afecta:** solo `TarifaImpuesto` y `TarifaImpuestoTest` en el módulo ADTR (paquete `es.aeat.dit.adu.adtr`); no hay llamadores de producción.

Última pregunta para el proposal: las capacidades del proyecto están vacías (`openspec/specs/` no tiene nada), así que será una **capacidad nueva**. La nombro **`tarifa-progresiva`** (el comportamiento duradero: la tarifa por tramos, que ya cubre la cuota y ahora también el tipo marginal, en lugar de atarme al nombre de la clase o de la tarea).

¿Te parece bien este nombre o prefieres otro? Si es bueno, te lo confirmo y escribo el proposal para que lo revises.

## 05-resp (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** Sí, tarifa-progresiva me vale. Escríbelo.

**Modelo** (39.8 s, 0.0105 USD, corte: fin):

Escribí el proposal en `openspec/changes/tipo-marginal/proposal.md`:

- **Why:** la tarifa calcula la cuota pero no informa qué tipo se aplica a la base.
- **What Changes:** método nuevo `tipoMarginal(BigDecimal base)` → `BigDecimal` (0.10/0.20/0.30); límites al tramo inferior (10.000 → 10 %, 30.000 → 20 %); base 0 → 10 %; nula/negativa → `IllegalArgumentException` como `calcularCuota`; sin cambio rompedor.
- **Capabilities:** nueva capacidad `tarifa-progresiva`; no modifica capacidades existentes.
- **Impact:** `TarifaImpuesto` y `TarifaImpuestoTest` en el paquete `es.aeat.dit.adu.adtr`; sin otros llamadores afectados.

Revísalo y dime las correcciones; las meto en el archivo.

## 06-ok (sesión ses_dc114a699ffe7Wf82zlmLh7oRr)

**Usuario:** Aprobado.

**Modelo** (4.9 s, 0.0034 USD, corte: fin):

El proposal está listo y guardado. Abre una sesión nueva y lanza /openspec-continue-change tipo-marginal.
