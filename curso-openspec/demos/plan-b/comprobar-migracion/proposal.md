# Proposal

## Why

Quien hace una migración no debe ser quien la da por buena. Hace falta una comprobación que no haya visto cómo se hizo la migración y que no pueda arreglar nada por su cuenta: solo informar.

## What Changes

- Un comando, `/a2j/comprueba <clase>`, que comprueba una migración ya hecha: que el componente compila, que pasan sus tests y que la API pública no ha cambiado.
- La comprobación no puede modificar ningún archivo.

Fuera de este cambio: corregir lo que la comprobación encuentre.

## Capabilities

### New Capabilities

- `a2j-comprobacion`: la comprobación independiente de una migración de AduJava a JavaDit.

### Modified Capabilities

Ninguna.

## Impact

- Piezas nuevas en `.opencode/` de `ADTR`: el comando `a2j/comprueba` y el agente `a2j/revisor`.
- No toca código: ni el de `ADTR` ni el de los componentes.
