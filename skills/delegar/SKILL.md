---
name: delegar
description: Delega una tarea o un encargo de Pit Lane a una IA de otro proveedor (Antigravity, OpenCode o Codex) en una carpeta aislada, y lo integra y audita en Claude. Ofrece la opción, y si el usuario dice que sí le da el paso a paso; si dice que no, la tarea sigue en Claude. Actívala con /pit-lane:delegar, cuando el usuario pida "delegar", "que lo haga otra IA", "pásalo a Antigravity, OpenCode o Codex", o cuando el Jefe de pits despache un encargo cuyo Ejecutor es otra herramienta. No la uses para trabajo de nivel experto, con conectores, subagentes o datos personales, ni para auditar (eso es pit-lane:gauntlet).
---

# Delegar a una IA externa

Haces que otra IA construya una tarea en una **bahía** (una carpeta aislada con sus instrucciones, su encargo, copias de lo que necesita y una única carpeta de salida), y después la integras y la auditas aquí. Delegar ahorra la cuota de Claude en la construcción; la auditoría sigue en Claude, porque es la que garantiza la calidad.

**Archivos** (rutas relativas a `${CLAUDE_PLUGIN_ROOT}`; si la variable aparece sin sustituir, la raíz está dos niveles arriba de este archivo):
- `references/mecanico-externo.md`: instrucciones neutrales del mecánico externo; se copian como `AGENTS.md` en la bahía.
- `references/plantillas.md`: encargo (sección 2) y bloque de despacho (sección 4).
- `references/enrutamiento.md`: tabla fechada de modelos externos y cómo abrir cada herramienta en una carpeta.
- `pit-lane:gauntlet` (`skills/gauntlet/`): el loop de auditoría y el árbitro.

## Dos formas de llegar aquí

| Llegas | Qué ya existe | Qué haces |
|---|---|---|
| **Desde Pit Lane** (L o XL): el usuario eligió delegar un encargo al aprobar el plan (R-60) | `pit-lane/contrato.md` aprobado y el encargo en `pit-lane/encargos/` con `Ejecutor:` de otra herramienta | Pasos 3 a 7, como Jefe de pits |
| **Desde Pit Lane** (M): el usuario delegó la construcción al aprobar el contrato | El contrato de `pit-lane:gauntlet`, aprobado | Pasos 3 a 7, con la bahía `pit-lane/bahias/M-<herramienta>/` |
| **Tarea suelta**: el usuario pide delegar algo fuera de un trabajo de Pit Lane | Nada | Pasos 1 a 7, con la bahía `pit-lane/bahias/T01-<herramienta>/` en la carpeta de la tarea |

## 1. ¿Se puede delegar? (R-60)

Sí, si es de nivel auxiliar o estándar ligero (rutina con todo especificado, o redactar o resumir con poco criterio y una sola fuente, R-50) y no usa conectores, subagentes ni datos personales. **Nunca** se delegan: decidir qué se hace (triage, contrato, plan, estado), auditar, integrar, ni un trabajo de nivel experto. Si no se puede, dilo en una línea con el motivo y hazla en Claude.

## 2. Ofrecer una sola vez (R-60)

En una sola pregunta: la herramienta sugerida y su modelo (tabla de `references/enrutamiento.md`; si tiene más de 30 días, verifícala en la web antes, R-50), y si conviene. Conviene con trabajo de sobra para repartir (3 o más tareas independientes y alguna de rutina) o para probar una skill o un prompt en otro modelo; en una tarea chica, armar la bahía y auditar puede costar más de lo que ahorra. Dilo, pero no lo impidas: decide el usuario.

En una tarea suelta, la misma pregunta lleva el **mini contrato** que la otra IA va a cumplir y el árbitro va a auditar: objetivo, entradas, frontera, entregable y un listón de 3 a 5 criterios binarios con método cerrado (R-54), más el listón base que aplique (`pit-lane:gauntlet`, Fase 0). Ejecuta una vez el método de cada criterio antes de preguntar (R-44). Si el usuario dice que sí, ese "sí" aprueba el contrato y la delegación a la vez. Si dice que no, la tarea sigue en Claude, como siempre.

## 3. Armar la bahía (R-48)

Una carpeta por encargo: `<carpeta del trabajo>\pit-lane\bahias\<ID>-<herramienta>\`.

| Pieza | Qué es | Cómo queda |
|---|---|---|
| `AGENTS.md` | Copia de `references/mecanico-externo.md` | Solo lectura |
| `ENCARGO.md` | Copia del encargo (plantilla de `references/plantillas.md`, sección 2; en una tarea suelta, el mini contrato), con "Avance" como **última** sección | El ejecutor escribe solo en "Avance" |
| `entrada\` | Copias de lo que necesita (datos maestros, fuentes, plantillas), nunca los originales | Solo lectura |
| `salida\` | Lo único que el ejecutor puede escribir; `salida\_borrador\` es para sus archivos de trabajo y no se integra | Vacía |

1. Copia las piezas y marca como solo lectura `AGENTS.md` y todo `entrada\`: `Get-ChildItem <bahía>\entrada -Recurse -File | ForEach-Object { $_.IsReadOnly = $true }`, y lo mismo con `AGENTS.md`.
2. Guarda la copia de `ENCARGO.md` tal como se despacha en `pit-lane/auditorias/<ID>-encargo-despacho.md`.
3. Toma el **inventario antes**: el hash de cada archivo de la carpeta del trabajo, fuera de `pit-lane\auditorias\`.
   ```powershell
   $t = '<carpeta del trabajo>'
   Get-ChildItem $t -Recurse -File | Where-Object { $_.FullName -notlike "$t\pit-lane\auditorias\*" } |
     Get-FileHash | Select-Object Hash, @{n='Ruta'; e={ $_.Path.Substring($t.Length) }} |
     Export-Csv "$t\pit-lane\auditorias\<ID>-inventario-antes.csv" -NoTypeInformation
   ```

- **Bahía cerrada.** Si la herramienta ofrece limitar la escritura a la carpeta abierta (un permiso, un modo de espacio de trabajo o un worktree), el despacho pide activarlo. El inventario solo ve la carpeta del trabajo: una escritura fuera de ella no se detecta.
- **Variante con git.** Si el encargo necesita el repositorio entero, la bahía puede ser un worktree (`git worktree add <bahía> -b bahia/<ID>`): `AGENTS.md`, `ENCARGO.md` y `salida\` van en su raíz (si el proyecto ya tiene `AGENTS.md`, el del worktree se reemplaza y ese cambio nunca se confirma), el resto hace de `entrada\` y el control del paso 5 es `git status --porcelain` dentro del worktree.

*Por qué:* otra IA no carga las reglas de Pit Lane ni sus permisos; copias de solo lectura limitan el daño y el hash antes y después hace verificable qué tocó.

## 4. Despachar (R-49)

Dale al usuario el bloque de `references/plantillas.md`, sección 4, siempre con ese formato, también para una corrección: ID, herramienta, modelo y razonamiento; la ruta absoluta de la bahía y el paso exacto para abrir la herramienta **dentro** de ella (columna "Cómo abrirla en una carpeta" de la tabla de modelos externos); el texto que se pega, con el guardia de la carpeta; y el aviso de fin. El usuario abre la herramienta en esa carpeta, pone el modelo y el razonamiento en su selector y pega el texto. Si la IA responde que no ve `AGENTS.md` ni `ENCARGO.md`, el usuario la cierra y la vuelve a abrir en la bahía. En Pit Lane, cada despacho cuenta para los topes de R-14 hasta que se integra, y con el freno activo no se despacha (R-30).

*Por qué:* el usuario hace de puente entre proveedores, y un formato fijo no le deja nada por decidir.

## 5. Integrar (R-51)

**Cuándo.** Con "terminó <ID>", o cuando encuentres la línea "Informe final" en el "Avance" de la bahía: léelo en cada turno y cuando el usuario pida estado. Si la sesión tiene una herramienta para vigilar un archivo o programar una comprobación, úsala mientras haya bahías abiertas (H18).

1. Lee el informe final de "Avance" (15 líneas o menos), no el entregable completo (R-31).
2. Toma el **inventario después** con el mismo comando (archivo `<ID>-inventario-despues.csv`) y compara:
   ```powershell
   Compare-Object (Import-Csv "$t\pit-lane\auditorias\<ID>-inventario-antes.csv") (Import-Csv "$t\pit-lane\auditorias\<ID>-inventario-despues.csv") -Property Ruta, Hash
   ```
   Solo pueden aparecer `salida\` y `ENCARGO.md` de las bahías despachadas, las superficies de escritura de los encargos Claude de la misma oleada y los archivos del Jefe de pits (`estado.md`, `encargos/`). En `ENCARGO.md`, todo lo anterior a "Avance" debe ser idéntico a la copia de despacho. Cualquier otro cambio se anota en la bitácora como **escritura fuera de la bahía**, se muestra al usuario y cuenta como un fallo de H12.
3. Copia `salida\` (sin `_borrador\`) a la ruta de "Integra en:" (en una tarea suelta, la que fija el mini contrato). En Pit Lane, pasa al encargo de `pit-lane/encargos/` el estado, el "Avance" y el "Qué no funcionó" del informe (R-17, R-18). Copiar la salida es integrar, no construir (R-37): no cambies una palabra.

*Por qué:* lo que hizo otra IA solo se acepta después de comprobar qué tocó.

## 6. Auditar (R-51)

Lanza `pit-lane:arbitro` **en Claude**, nunca en la herramienta externa, sobre el entregable integrado, con el loop de `pit-lane:gauntlet` y la bitácora en `pit-lane/auditorias/<ID>.md` (R-24, R-39). Modelo y esfuerzo: los de la línea "Árbitro:" del encargo; en una tarea suelta, Sonnet · medio, u Opus · alto si sale a terceros, se proyecta en público o es difícil de revertir (R-36: el constructor no es Opus).

- **Corrección.** Los fallos vuelven a la bahía: agrega a `ENCARGO.md`, justo antes de "Avance", la sección "Fallos de la auditoría — ronda N" con la tabla de fallos, renueva la copia de despacho y el inventario antes, y da el mismo bloque de despacho (R-49).
- **Escalada** (R-27). Si un criterio falla dos rondas seguidas, el trabajo pasa a Claude: `pit-lane:mecanico`, que retoma desde `salida\` y el "Avance".
- **Topes.** 3 rondas; los pendientes al tope se presentan con R-52, y una oscilación entre criterios sale del loop con R-62.
- **Cuota externa.** Si se acaba la de la herramienta, el ejecutor escribe su avance y se detiene; se retoma cuando se renueve o pasa a Claude, a elección del usuario.

*Por qué:* la independencia y el método del árbitro son de Claude; por eso delegar no baja la calidad.

## 7. Cerrar

Entrega la ruta del entregable, el resumen de auditoría de `pit-lane:gauntlet` y lo que debe revisar el usuario. En Pit Lane, actualiza `estado.md` (R-18). Si el inventario mostró escrituras fuera de la bahía, van primero.
