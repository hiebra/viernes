# Demos del curso de OpenSpec

Material para las demos del ponente. Todo está pensado para el VDI del curso de OpenCode: los proyectos `ADTR` y `TRIB-CALC` en `C:/AEAT/fwdit/projects/`, OpenCode 2.4.3 y OpenSpec 1.17.0.

Faltan las chuletas por demo con las horas: se escriben cuando esté cerrado el guion.

## Qué hay

| Ruta | Qué es |
|---|---|
| `ADTR/openspec/config.yaml` | La configuración del `apply` tarea a tarea (una tarea por sesión). Es la del usuario, sin cambios. |
| `ADTR/openspec/changes/` | **La cadena**: cuatro de los cinco eslabones con los que especificaríamos la solución a2j del jueves, cada uno con `proposal.md`, su delta de spec, `design.md` y `tasks.md`. |
| `plan-b/comprobar-migracion/` | El eslabón 4 ya escrito. En el curso se hace en directo; esto es por si la IA se atasca. |
| `hola-mundo/etapas/` | El cambio `tipo-marginal` en seis estados sucesivos, para retomar el flujo completo desde cualquier punto. |

## La cadena

Una intención por eslabón, que cabe en una frase:

| # | Cambio | Qué especifica | Capacidad | Delta |
|---|---|---|---|---|
| 1 | `clasificar-clases` | Clasificar sin IA cada clase pública de un repositorio AduJava como MIGRADA, MIGRABLE, REQUIERE CRITERIO o BLOQUEADA. | `a2j-clasificacion` | `ADDED` |
| 2 | `ficha-de-clase` | Dar la ficha de una clase migrable: sus datos exactos. | `a2j-ficha` | `ADDED` |
| 3 | `migrar-clase` | Crear el servicio JavaDit equivalente a una clase (`/a2j/migra`). | `a2j-migracion` | `ADDED` |
| 4 | `comprobar-migracion` | Comprobar una migración sin poder modificarla (`/a2j/comprueba`). **Se hace en directo.** | `a2j-comprobacion` | `ADDED` |
| 5 | `vaciar-clase-origen` | La migración termina vaciando la clase AduJava, que pasa a derivar en el servicio. | `a2j-migracion` | **`MODIFIED`** |

La cadena solo se especifica: la solución ya existe (es la del curso de OpenCode, más el paso determinista). No se aplica ningún eslabón.

El eslabón 5 modifica un requisito que añade el 3. Sirve para enseñar la regla del orden:

- `openspec validate vaciar-clase-origen --strict` lo da por válido, con un aviso: «Archive would refuse this delta».
- `openspec archive vaciar-clase-origen -y` se niega y no cambia nada mientras el 3 no esté archivado.
- Con el 3 archivado, `openspec show vaciar-clase-origen --diff` enseña el requisito antiguo frente al nuevo, y el archivado del 5 funciona.

Un `MODIFIED` tiene que llevar todos los escenarios del requisito que modifica. Por eso el escenario «Cambios en ADTR al terminar» está en los dos eslabones, con el mismo nombre y distinto contenido.

## El «hola mundo»

Cambio `tipo-marginal`, capacidad `tarifa-impuesto`: `TarifaImpuesto` informa del tipo marginal de una base. Un requisito, cuatro escenarios, un método nuevo (`tipoMarginal`) y cuatro tests. No toca `calcularCuota`.

Es el flujo completo: crear el cambio, sus cuatro artefactos, aplicarlo en dos sesiones (una por tarea) y archivarlo.

| Etapa | Qué contiene | Equivale a haber hecho |
|---|---|---|
| `1-proposal` | `proposal.md` | `new-change` y el primer `continue-change` |
| `2-specs` | más el delta de spec | el segundo `continue-change` |
| `3-design` | más `design.md` | el tercero |
| `4-tasks` | más `tasks.md`, con las dos tareas sin marcar | el cuarto |
| `5-tarea-1` | más el método en `TarifaImpuesto.java` y la tarea 1.1 marcada | la primera sesión de `apply` |
| `6-tarea-2` | más los tests y la tarea 1.2 marcada | la segunda sesión de `apply` |

Cada etapa lleva todo lo anterior. El archivado no tiene etapa: se hace con `openspec archive tipo-marginal -y`, que es determinista.

## Preparación en el VDI

Con la consola de PowerShell en esta carpeta `demos`.

1. **Activar el flujo ampliado.** `new-change` y `continue-change` no vienen en el perfil por defecto. Con el asistente:

   ```powershell
   openspec config profile
   ```

   Elige «Change delivery + workflows», entrega «Skills only» y marca al menos `new`, `continue`, `apply` y `archive`.

2. **Iniciar OpenSpec en `ADTR`** (si ya estaba iniciado, `openspec update` en lugar de `init`):

   ```powershell
   openspec init --tools opencode C:/AEAT/fwdit/projects/ADTR
   ```

   Deben quedar las skills `openspec-new-change`, `openspec-continue-change`, `openspec-apply-change` y `openspec-archive-change` en `ADTR/.opencode/skills/`. **Compruébalo:** si falta `openspec-new-change`, el modelo no avisa; carga `openspec-propose` y escribe los cuatro archivos seguidos (visto en el ensayo).

3. **Copiar la configuración y la cadena:**

   ```powershell
   Copy-Item -Recurse -Force ./ADTR/openspec C:/AEAT/fwdit/projects/ADTR/
   ```

4. **Comprobar:**

   ```powershell
   openspec list
   ```

   ```powershell
   openspec validate --all --strict
   ```

   Lanzados desde `C:/AEAT/fwdit/projects/ADTR`. Deben salir cuatro cambios, los cuatro válidos, y el aviso del eslabón 5.

5. **Guardar este estado en la rama `curso`**, para poder volver a él entre ensayos:

   ```powershell
   git -C C:/AEAT/fwdit/projects/ADTR add openspec .opencode
   ```

   ```powershell
   git -C C:/AEAT/fwdit/projects/ADTR commit -m "OpenSpec preparado para el curso"
   ```

## El «hola mundo» en directo

OpenCode abierto en `ADTR`. Las skills se cargan nombrándolas con `@` en el prompt.

1. Sesión nueva. Crear el cambio:

   ```text
   @openspec-new-change tipo-marginal. Quiero que TarifaImpuesto informe del tipo marginal de una base: el tipo del tramo en el que cae (0,10 hasta 10.000; 0,20 hasta 30.000; 0,30 por encima; cada límite pertenece al tramo inferior). No debe cambiar calcularCuota. Especifica solo lo nuevo. Los artefactos, en español, con los títulos de las secciones y SHALL y MUST en inglés.
   ```

2. Un artefacto por invocación, cuatro veces (proposal, specs, design y tasks), leyendo cada uno antes de pedir el siguiente:

   ```text
   @openspec-continue-change tipo-marginal
   ```

3. Sesión nueva. Aplicar la primera tarea; con el `config.yaml` del proyecto, se detiene al terminarla:

   ```text
   @openspec-apply-change tipo-marginal
   ```

4. **Otra sesión nueva** y la misma orden: retoma en la primera tarea sin marcar. Así hasta que diga que no queda ninguna.

5. Comprobar, desde `ADTR`:

   ```powershell
   mvn test -B
   ```

   ```powershell
   openspec validate tipo-marginal --strict
   ```

6. Archivar y enseñar lo que queda en el repositorio (`openspec/specs/tarifa-impuesto/spec.md`, la carpeta en `openspec/changes/archive/` y `git status`):

   ```powershell
   openspec archive tipo-marginal -y
   ```

   > Di: «Fijaos: la spec solo habla de lo nuevo y la clase hace más cosas. Eso es el código antiguo; el detalle está en el apéndice.»

**Plan B:** si un paso se atasca, se copia la etapa que lo da por hecho y se sigue desde ahí. Por ejemplo, para tener ya los cuatro artefactos:

```powershell
Copy-Item -Recurse -Force ./hola-mundo/etapas/4-tasks/* C:/AEAT/fwdit/projects/ADTR/
```

**Volver al principio** entre ensayos (con el paso 5 de la preparación hecho):

```powershell
git -C C:/AEAT/fwdit/projects/ADTR restore .
```

```powershell
git -C C:/AEAT/fwdit/projects/ADTR clean -fd openspec
```

## El eslabón 4 en directo

Igual que el «hola mundo», pero solo hasta `tasks.md`: `@openspec-new-change` con la intención del eslabón («comprobar una migración sin poder modificarla») y cuatro veces `@openspec-continue-change comprobar-migracion`. Plan B:

```powershell
Copy-Item -Recurse -Force ./plan-b/comprobar-migracion C:/AEAT/fwdit/projects/ADTR/openspec/changes/
```

## Qué está comprobado y qué no

Comprobado con OpenSpec 1.17.0 en Linux, sobre una copia de `ADTR`:

- Los cinco eslabones y el «hola mundo» pasan `openspec validate --strict`.
- El orden de archivado de los eslabones 3 y 5: la negativa, el `--diff` y el archivado correcto en orden.
- El «hola mundo» de punta a punta, hecho a mano: `mvn test -B` termina con 9 tests y ningún fallo, y `openspec archive` crea `openspec/specs/tarifa-impuesto/spec.md`.
- `openspec instructions apply` devuelve las cuatro entradas de `operations.apply.guidance` del `config.yaml`.

Sin comprobar, hay que ensayarlo en el VDI:

- Los comandos de PowerShell de esta página.

Ensayado en Linux con OpenCode 2.4.3 y `qwen3.8-27b` (`ensayo-qwen/resultados/ensayo-2`, con el encargo de arriba):

- `new-change` crea el cambio y se detiene sin escribir ningún archivo (24 s).
- Cada `continue-change` escribe un solo archivo: 81, 68, 41 y 46 s.
- Cada sesión de `apply` hace una sola tarea y se detiene: entre 60 y 95 s.
- Los archivos salen en español, con `SHALL` y `MUST` en inglés: `openspec validate --strict` pasa sin avisos.
- Al final, `mvn test -B` sin fallos y `openspec archive` correcto.
- **Lo que cambia de una vez a otra:** el número de tareas (dos a mano, tres en el primer ensayo, cinco en el segundo) y el de requisitos (uno a mano, dos en el segundo ensayo). Con cinco tareas hacen falta cinco conversaciones de `apply`.
- **Un aviso que no bloquea:** el modelo tradujo los títulos de la propuesta («Por qué» en vez de «Why») y `openspec archive` lo avisa, pero archiva igual.
