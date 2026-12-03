Intento cortado a mano (2026-12-03, noche). No vale como ensayo.

En la máquina nueva, OpenSpec tenía el perfil por defecto (`core`), que no instala las skills
`openspec-new-change` ni `openspec-continue-change`. El encargo decía `@openspec-new-change ...`
y el modelo, sin avisar, cargó `openspec-propose` y empezó a escribir los cuatro archivos seguidos.

Lección para el VDI: antes de la demo, comprobar que existe la carpeta
`ADTR/.opencode/skills/openspec-new-change`. Si falta, el modelo no se queja: usa otra skill.
