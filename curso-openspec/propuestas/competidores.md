# OpenSpec frente a sus competidores (investigación del 2026-12-04)

Datos para la diapositiva de comparativa. Sin aplicar todavía.

## Quiénes son
- **GitHub Spec Kit** (1.0.0, 21-8-2026). Comandos dentro del agente: constitution → specify → plan → tasks → implement. Se instala con Python (`uv`). Soporta OpenCode (`--integration opencode`). Cada funcionalidad tiene su carpeta; **no hay specs delta ni fusión automática en una spec viva**: el equipo elige entre cuatro modelos, «None is the default» (how-to/persisting-specs). Su propio repo ignora `specs/` en git. Fuente: https://github.github.io/spec-kit/
- **Kiro** (AWS). Es un IDE propio (base VS Code), de pago por créditos: gratis con 50 créditos y desde 20 $/usuario/mes. Prohíbe usarlo a través de herramientas de terceros. No consta compatibilidad con OpenCode. Fuente: https://kiro.dev/pricing
- **BMAD Method** (v6.12 estable, v7 en preparación). Es un método ágil completo con muchos agentes con rol (analista, PM, arquitecto…). Necesita Node 22+ y uv. OpenCode no aparece entre las herramientas soportadas. Fuente: https://github.com/bmad-code-org/BMAD-METHOD
- **OpenSpec**. Funciona con más de 30 herramientas, OpenCode incluida. Specs delta: al archivar, se suman a las specs. Pensado primero para código existente. Lo dice su README: Spec Kit es «Thorough but heavyweight», y Kiro te ata a su IDE (es fuente interesada).

## Uso (estadísticas)
| | Estrellas GitHub (16-11-2026, Lockstep) | Descargas último mes |
|---|---|---|
| Spec Kit | 149 987 | no comparable: se instala sobre todo desde git; el paquete PyPI `specify-cli` dio 164 992, pero la propia documentación duda de que sea oficial |
| OpenSpec | 74 944 | 6 248 174 (npm `@fission-ai/openspec`, del 3-11 al 2-12-2026) |
| BMAD | 55 407 | 117 252 (npm `bmad-method`, mismo periodo) |
| Kiro | no aplica (cerrado) | sin cifra pública reciente; más de 250 000 desarrolladores en los 3 primeros meses de la versión preliminar (2025) |

Ojo: las descargas de npm incluyen las automáticas (CI). Sirven para comparar paquetes del mismo registro, no para contar personas.
Fuentes: https://www.getlockstep.dev/blog/spec-kit-vs-kiro-vs-openspec-vs-bmad · https://api.npmjs.org/downloads/point/last-month/@fission-ai/openspec · https://pypistats.org/api/packages/specify-cli/recent · https://www.geekwire.com/2025/amazons-surprise-indie-hit-kiro-launches-broadly-in-bid-to-reshape-ai-powered-software-development/

## Banco de pruebas (Uvik, actualizado el 2-12-2026)
50 tickets reales de Python sobre código existente, el mismo modelo en todos y revisión a ciegas.
| | Fusionados | Coste/ticket fusionado | Tiempo hasta fusionar | Minutos escribiendo la spec | Desfase spec-código | Montaje por repo |
|---|---|---|---|---|---|---|
| Spec Kit | 80 % | 3,33 $ | 44 min | 18 | 12,5 % | 18 min |
| Kiro | 82 % | 2,35 $ | 41 | 16 | 4,9 % | 12 |
| BMAD | 82 % | 4,23 $ | 55 | 28 | 12,2 % | 28 |
| OpenSpec | 84 % | 2,71 $ | 36 | 12 | 2,4 % | 10 |
| Sin spec | 72 % | 2,43 $ | 29 | 0 | — | — |
Pegas: no es independiente (Uvik vende servicios). La diferencia de fusionados entre herramientas cae dentro de su propio margen de ruido (±10 puntos). Solo Python, un equipo y un modelo. Fuente: https://uvik.net/blog/spec-driven-development-benchmark/
