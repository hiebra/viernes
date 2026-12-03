# Design

## Context

El cambio `migrar-clase` deja el servicio creado y probado en el componente, y la clase de origen intacta. En AduJava hay clientes que llaman a esa clase y que no se van a tocar.

## Goals / Non-Goals

**Goals:**

- Que la lógica viva en un solo sitio: el servicio.
- Que ningún cliente de la clase AduJava tenga que cambiar.

**Non-Goals:**

- Borrar la clase AduJava o cambiar a sus clientes para que llamen al servicio.
- Vaciar una clase cuyo servicio no esté creado y probado.

## Decisions

1. **Vaciar y no borrar.** La clase se queda como fachada: mismas firmas, y cada método deriva. Alternativa descartada: borrar la clase y cambiar a sus clientes; obliga a tocar código que no se está migrando.
2. **El vaciado va después de que el componente compile y pasen sus tests**, como un paso más de la skill `servicio-javadit`. Si el servicio no está probado, no se vacía.
3. **`ADTR` depende solo del `_API`.** Es la regla entre componentes. La implementación (`_SRV`) hace falta al ejecutar: en los tests de `ADTR` entra con ámbito `test`.
4. **Los tests de la clase de origen no se tocan.** Ahora prueban la fachada y, a través de ella, el servicio.

## Risks / Trade-offs

- [El migrador pasa a escribir en dos proyectos] → Sus límites se amplían solo a la clase que se migra y al `pom.xml` de su proyecto.
- [Este cambio modifica un requisito de un cambio sin archivar] → Se archiva después de `migrar-clase`; si no se puede respetar ese orden, hay que sincronizar antes.
