# Prompt del «hola mundo» sin el `config.yaml` del curso

Sirve para pedir el cambio de ejemplo (`informar-tipo-marginal`) cuando el proyecto **no** lleva las reglas del curso (`entregables/openspec.yaml`): el `openspec/config.yaml` solo tiene `schema: spec-driven`, como lo deja `openspec init`.

Sin esas reglas, el modelo no pregunta antes de escribir. Por eso el prompt lleva ya las respuestas a lo que preguntaba en los ensayos: el porqué, qué cambia, qué no se toca, cómo se expone y el nombre de la capacidad.

**Sin ensayar con el modelo.** Está escrito a partir del encargo ensayado de `demos/LEEME.md` y de los artefactos de `etapas/`.

## El texto

```text
informar-tipo-marginal

Por qué: quien usa TarifaImpuesto solo puede preguntarle cuánto se paga por una base. No puede preguntarle a qué tipo tributa el último euro de esa base, el tipo marginal, y para saberlo tiene que copiar los límites de los tramos en su propio código.

Qué quiero: que TarifaImpuesto informe del tipo marginal de una base, es decir, el tipo del tramo en el que cae: 0,10 hasta 10.000; 0,20 hasta 30.000; 0,30 por encima. Cada límite pertenece al tramo inferior. Una base nula o negativa se rechaza igual que al calcular la cuota.

Qué no quiero: que cambien calcularCuota ni sus tests. Especifica solo lo nuevo, no lo que la clase ya hace.

Cómo: un método público nuevo, tipoMarginal(BigDecimal base), que devuelve el tipo en tanto por uno con dos decimales y reutiliza las constantes de los tramos que ya tiene la clase. Un test por cada escenario de la spec.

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
