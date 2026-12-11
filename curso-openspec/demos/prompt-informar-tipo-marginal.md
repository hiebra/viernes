# Prompt del ejemplo del curso (`informar-tipo-marginal`) sin las reglas del `config.yaml`

Es el ejemplo de las diapositivas del flujo (`new`, `continue`, `apply`): saber qué tipo se aplica a una base, cuando hoy solo se calcula la cuota.

Sirve para pedir ese mismo cambio con `propose`, `new` o `ff` cuando el proyecto **no** lleva las reglas del curso: el `openspec/config.yaml` solo tiene `schema: spec-driven`, como lo deja `openspec init`.

Sin esas reglas, el modelo no pregunta antes de escribir: lo que no diga el prompt lo decide él. Por eso el prompt es corto y solo lleva lo que no debe decidir el modelo: el porqué, el caso del límite y lo que no se toca. La última frase evita un aviso al archivar (visto en el ensayo: el modelo tradujo los títulos).

**Sin ensayar con el modelo.** El usuario lo quiere corto (2026-12-11): una versión larga, con todas las respuestas, se descartó.

## El texto

```text
informar-tipo-marginal. Quiero saber qué tipo se aplica a una base; hoy TarifaImpuesto solo calcula la cuota. Cada límite es del tramo inferior: 10.000 justos van al 10 %. No toques calcularCuota. Artefactos en español, con los títulos de las secciones y SHALL y MUST en inglés.
```

## Cómo se usa con cada skill

El texto va detrás del nombre de la skill, en el mismo mensaje.

| Skill | Mensaje | Qué hace |
|---|---|---|
| `propose` | `@openspec-propose` + el texto | Crea el cambio y escribe los cuatro artefactos seguidos. |
| `new` | `@openspec-new-change` + el texto | Crea el cambio y se para. Después, en **la misma sesión**, `@openspec-continue-change informar-tipo-marginal` una vez por artefacto. |
| `ff` | `@openspec-ff-change` + el texto | Escribe de una vez los artefactos que falten. El cambio tiene que existir ya (creado con `new`). |

Ojo con `new` y `continue`: `new` no escribe ningún archivo, así que el texto solo vive en la conversación. Si se abre una sesión nueva antes del primer `continue`, hay que volver a pegarlo.
