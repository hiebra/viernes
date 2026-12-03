# Instrucciones para Claude

> **Empieza por [`mapa.md`](mapa.md)** y después lee [`ESTADO.md`](ESTADO.md). El mapa dice qué hay en cada sitio; el estado, por dónde vamos. Abre solo lo necesario y actualiza el mapa cada vez que cambie la estructura.

## Objetivo de cada conversación

**Alimentar este repositorio y alimentarse de él**, para que la conversación sea prescindible lo antes posible.

- **Alimentarse:** al empezar, lee `mapa.md` y `ESTADO.md`, y desde ahí solo lo pertinente.
- **Alimentar:** en cuanto surja algo con visos de durar (decisiones, preferencias, contexto, encargos, resultados), guárdalo aquí, haz commit y súbelo sin esperar al final.
- Las instrucciones duraderas van en este `CLAUDE.md`; el estado vivo, en `ESTADO.md`.

## Forma de trabajar (aprendida en `hiebra/jueves`)

- **No adelantarse.** Confirmar el planteamiento con el usuario antes de producir contenido. Proponer, esperar el visto bueno y solo entonces hacer.
- Revisión **diapositiva a diapositiva**: se toman notas y se aplican los cambios cuando el usuario lo diga.
- Todo dato técnico se comprueba en `curso-openspec/fuentes/` antes de afirmarlo.

## Repositorios

- **`hiebra/viernes` es el repositorio de trabajo**: todo lo que se produzca se guarda, se commitea y se sube aquí (rama de trabajo indicada en cada sesión).
- **`hiebra/jueves` es solo de consulta**: el curso anterior (OpenCode 2.4.3), en la rama `claude/fervent-hamilton-73do8w`. Sirve de modelo de método, formato, herramientas, entorno y terminología. No se escribe en él.
- **`hiebra/platform`**: solo lectura y solo si el usuario lo pide.
- **`hiebra/knowledge-base`**: solo de consulta. Define la wiki (`nvk/llm-wiki`) como complemento de OpenSpec; la rama `alibaba/qwen3.8-27b/medium/oc2_4/op1_17/nl1_0` es el stack certificado con el modelo del departamento. No se escribe en él.

## OpenSpec

- **La versión de trabajo es la 1.17.0** (publicada el 9-11-2026). Todo lo que se explique o configure debe corresponder a ella. La más reciente es otra (2.x): si una fuente es de otra versión, compruébalo y avisa de las diferencias.
- Fuentes oficiales de la 1.17.0 en `curso-openspec/fuentes/` (tomadas de la etiqueta `v1.17.0` de `Fission-AI/OpenSpec`).
