# Design

## Context

En el curso de OpenCode quedó una regla: los hechos, con código; la IA, para entender; la persona, para decidir. Qué se puede migrar es un hecho. `ADTR` se compila con Maven y el entorno ya tiene un índice del código (OpenGrok).

## Goals / Non-Goals

**Goals:**

- Que la respuesta sea exacta y siempre la misma para el mismo código.
- Que se lance con una orden corta desde el shell, sin abrir OpenCode.

**Non-Goals:**

- Migrar nada.
- Decidir por la persona en las clases que requieren criterio.

## Decisions

1. **Un goal de Maven, `mvn adujava:migrar -Drepo=<repo>`.** Maven ya está en todos los puestos y sabe compilar el proyecto. Alternativa descartada: un comando de OpenCode que le pregunte al modelo; cada vez daría una respuesta distinta.
2. **La forma del código se lee del árbol de `javac`.** Saber si un método «solo deriva» pide entender la sintaxis de Java. Alternativa descartada: buscar con expresiones regulares; falla con cualquier formato inesperado.
3. **Las dependencias entre repositorios se resuelven con los símbolos de OpenGrok.** Una clase de `ADTR` puede usar clases AduJava de otro repositorio que no está en el disco.
4. **«Derivar» es una sola sentencia** que llama a un servicio obtenido por su factoría, con los argumentos sin transformar. Cualquier otra cosa cuenta como lógica.
5. **Listas con `-Dlista=migrables|criterio|bloqueadas`.** Sin el parámetro, solo los totales.

## Risks / Trade-offs

- [El índice ve solo lo que se ha subido al remoto] → La salida avisa de que el código sale del índice, no del disco.
- [OpenGrok no responde] → El goal falla; no clasifica con datos a medias.
