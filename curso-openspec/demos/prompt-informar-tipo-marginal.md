# Prompt del ejemplo del curso (`informar-tipo-marginal`) sin las reglas del `config.yaml`

Es el ejemplo de las diapositivas del flujo (`new`, `continue`, `apply`): saber qué tipo se aplica a una base, cuando hoy solo se calcula la cuota.

Sirve para pedir ese mismo cambio con `propose`, `new` o `ff` cuando el proyecto **no** lleva las reglas del curso: el `openspec/config.yaml` solo tiene `schema: spec-driven`, como lo deja `openspec init`.

Sin esas reglas, el modelo no pregunta antes de escribir. Por eso el prompt lleva ya las respuestas a lo que Qwen preguntó en el ensayo, que son las preguntas de las diapositivas: el porqué, el tipo de una base de 10.000 justos, los dos decimales, si se toca `calcularCuota` y qué va primero, el método o los tests.

**Sin ensayar con el modelo.**

## El texto

```text
informar-tipo-marginal

Por qué: quiero saber qué tipo se aplica a una base. Hoy TarifaImpuesto solo calcula la cuota, y quien necesita el tipo tiene que copiar los límites de los tramos en su propio código.

Qué quiero: que TarifaImpuesto informe del tipo marginal de una base, es decir, el tipo del tramo en el que cae: el 10 % hasta 10.000, el 20 % hasta 30.000 y el 30 % por encima. Cada límite es del tramo inferior: una base de 10.000 justos va al 10 %. Una base nula o negativa se rechaza igual que al calcular la cuota.

Qué no quiero: que se toque calcularCuota, ni por dentro, ni sus tests. Especifica solo lo nuevo, no lo que la clase ya hace.

Cómo: un método público nuevo, tipoMarginal(BigDecimal base), que devuelve el tipo en tanto por uno, siempre con dos decimales (0.10, 0.20, 0.30), y reutiliza las constantes de los tramos que ya tiene la clase. Primero el método y después los tests, uno por cada escenario de la spec.

Forma: una capacidad nueva, tarifa-impuesto. Los artefactos, en español, con los títulos de las secciones y SHALL y MUST en inglés. Sin tareas de archivar. No me preguntes nada: lo que no esté aquí, decídelo tú y dime al final qué has decidido por tu cuenta.
```

## Cómo se usa con cada skill

El texto va detrás del nombre de la skill, en el mismo mensaje.

| Skill | Mensaje | Qué hace |
|---|---|---|
| `propose` | `@openspec-propose` + el texto | Crea el cambio y escribe los cuatro artefactos seguidos. |
| `new` | `@openspec-new-change` + el texto | Crea el cambio y se para. Después, en **la misma sesión**, `@openspec-continue-change informar-tipo-marginal` una vez por artefacto. |
| `ff` | `@openspec-ff-change` + el texto | Escribe de una vez los artefactos que falten. El cambio tiene que existir ya (creado con `new`). |

Ojo con `new` y `continue`: `new` no escribe ningún archivo, así que el texto solo vive en la conversación. Si se abre una sesión nueva antes del primer `continue`, hay que volver a pegarlo.
