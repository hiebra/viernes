# Design

## Context

El goal `mvn adujava:migrar` del cambio `clasificar-clases` ya analiza cada clase para darle un estado. La ficha sale de ese mismo análisis.

## Goals / Non-Goals

**Goals:**

- Que la ficha se pueda copiar del shell y pegar detrás de un comando de OpenCode.

**Non-Goals:**

- Explicar qué hace cada método: eso es entender, y es trabajo del modelo.
- Dar ficha de las clases que no son migrables.

## Decisions

1. **Un parámetro del mismo goal, `-Dclase=<nombre completo>`.** Reutiliza el análisis y no obliga a aprender otra orden. Alternativa descartada: un goal aparte; duplicaría la configuración.
2. **Texto plano y no JSON.** Lo lee una persona y lo pega en un comando; el modelo lo entiende igual.
3. **La primera línea es la ruta del archivo.** Así el comando que recibe la ficha sabe qué archivo abrir sin buscarlo.
4. **Un test «nombra» una clase** cuando la usa en su código. Es un dato exacto, aunque no mida la cobertura.

## Risks / Trade-offs

- [«La nombra un test» no significa que esté bien probada] → La ficha lo llama así, «tests que la nombran», y lista aparte los métodos públicos que ningún test nombra.
