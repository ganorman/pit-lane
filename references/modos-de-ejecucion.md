# Modos de ejecución

Cómo se lanzan los mecánicos. Origen: secciones 8, 9 y 10 del diseño (`docs/diseno.md`). Los agentes se nombran con prefijo: `pit-lane:mecanico`, `pit-lane:mecanico-experto`, `pit-lane:mecanico-auxiliar`, `pit-lane:arbitro`.

## Tabla

| Modo | Qué es | Cuándo | Cómo se fija modelo y esfuerzo | Estado |
|---|---|---|---|---|
| **A. Subagentes** | Mecánicos dentro de la sesión del Jefe de pits | Encargos de menos de una hora; lectura y análisis; funciona también en el chat | Parámetros del despacho o definición del agente | **v1** |
| **B. Sesiones paralelas** | Cada mecánico es una sesión completa de la pestaña Code, que el Jefe de pits crea con `start_session`, lista, lee y a la que escribe | Encargos de más de una hora, que escriben en un sistema vivo, o cuando quieres entrar a la sesión de un mecánico | El Jefe de pits los fija al crear la sesión; si la herramienta no lo permite, el selector de la sesión | **v1**; creación por el Jefe, **v1.4** |
| **C. Projects** | El Jefe de pits es el coordinador de un proyecto y cada mecánico es un hilo, en la nube o en el equipo del usuario | Trabajos de varias horas o días, con varios encargos, que el usuario quiere seguir desde el móvil o con el equipo apagado (R-61) | **Thread model** y **Thread effort** del proyecto; un encargo distinto lo pide en su tarea (R-61) | **v1.5**; sin piloto (H13 a H17) |
| **D. Agent teams** | Líder con compañeros y lista de tareas compartida | — | Se nombra el modelo al crear cada compañero | Fuera: experimental, sin reanudación |
| **E. Bahías externas** | Un encargo lo ejecuta una IA de otro proveedor (Codex, Antigravity, OpenCode) en una carpeta aislada; el Jefe de pits integra y audita en Claude | Los encargos delegables que el usuario elige delegar al aprobar (R-60); conviene más con 3 o más encargos independientes (R-47) | Selector de la herramienta externa; el modelo y el razonamiento van en el despacho (R-49, R-50) | **v1.3**; delegación a elección, **v1.5** |

El modo D está fuera por ser experimental. Un mismo trabajo puede mezclar A, B o C con E.

---

## Reglas comunes a los modos A y B

- Cada encargo y cada despacho declaran modelo y esfuerzo (R-12). Ver `references/enrutamiento.md`.
- Topes por oleada (R-14): hasta 2 mecánicos Claude y hasta 2 externos del modo E (1 por herramienta), 4 en total. Los mecánicos expertos corren solo en Claude: 1, o 2 si no hay otro mecánico Claude trabajando. El Jefe de pits despacha por oleadas.
- Dos encargos corren en paralelo solo si sus superficies de escritura no se solapan (R-11).
- Todo mecánico arranca con la línea estándar (R-15): *"Tu encargo está en `<ruta>`. Léelo entero antes de nada y sigue desde donde se quedó."*
- Un mecánico recibe su archivo de encargo, las normas y los datos maestros; no recibe la conversación del Jefe de pits.
- Lectores y árbitros no cargan `CLAUDE.md` ni `AGENTS.md`: lo que necesiten de esas reglas va escrito en el contrato o en el encargo (R-40).
- El Jefe de pits no construye entregables de tamaño L ni XL (R-37).
- El Jefe de pits no lee entregables completos: los mecánicos devuelven 15 líneas o menos y una ruta (R-16, R-31).
- Freno de gasto: al 80 % de la ventana de 5 horas o del límite semanal, o con la palabra "freno", no se despacha nada nuevo; cada mecánico escribe su avance y se detiene (R-30). Con una fecha fija, el aviso previo es el de R-57.
- Despacho del árbitro: con foco (criterios que fallaron y lo que cambió) y tope de tiempo (60 min por defecto, 90 en producto de error costoso). En código, antes de lanzarlo, el Jefe de pits corre las pruebas y el comando de regresión; si fallan, el trabajo vuelve al mecánico sin gastar una ronda (R-24, R-56).
- Una ronda de corrección arregla solo los NO PASA. Al tope, o con un encargo aprobado con observaciones, los pendientes se clasifican con R-52: ningún encargo nuevo sin el OK del usuario.

---

## Modo A — Subagentes

Cumple el requisito de que el Jefe de pits despache tras la aprobación del usuario.

1. El usuario aprueba contrato, plan y enrutamiento (R-08).
2. El Jefe de pits escribe `pit-lane/contrato.md`, `pit-lane/datos-maestros.md` y un archivo por encargo en `pit-lane/encargos/` (R-10).
3. Comprueba que ninguna variable de entorno anule el enrutamiento (R-38).
4. Lanza los mecánicos por oleadas de hasta 2 (R-14), como subagentes, con el agente que corresponda según la tabla de enrutamiento (`pit-lane:mecanico`, `pit-lane:mecanico-experto` o `pit-lane:mecanico-auxiliar`) y con el modelo y el esfuerzo del plan escritos en el despacho (R-12). El despacho contiene la línea de arranque (R-15).
5. Cada mecánico construye, prueba sobre el archivo real y devuelve uno de los cuatro estados más "auditoría: pendiente", en 15 líneas o menos (R-16).
6. Por cada encargo, el Jefe de pits lanza `pit-lane:arbitro` con el modelo y el esfuerzo de la línea "Árbitro:" del encargo, lleva la bitácora, devuelve los fallos al mecánico y repite hasta aprobar o llegar a 3 rondas (2 en control, R-53; al tope, R-52) (R-24, R-39; ver "Quién lanza cada auditoría").
   - **Los fallos van al mismo mecánico** (R-46): el Jefe de pits continúa el subagente que construyó, con SendMessage y el ID del agente, y le pasa la tabla de fallos. El mecánico conserva lo que ya leyó y probó, así que no vuelve a empezar de cero. Solo se lanza un mecánico nuevo si el anterior ya no responde o si R-27 obliga a subir de modelo; ese mecánico nuevo retoma desde "Avance" (R-17, R-20).
   - **El árbitro, en cambio, es nuevo en cada ronda** (R-24): la independencia la necesita quien juzga, no quien corrige.
   - **Disputa exprés** (R-46): si lo único pendiente son disputas y el entregable no cambió desde la ronda auditada, el Jefe de pits lanza un árbitro nuevo solo para los criterios disputados. No es una ronda completa ni consume una ronda. Si el entregable cambió, la ronda siguiente es completa, como siempre.
7. El Jefe de pits actualiza `estado.md` leyendo los encargos (R-18).

**Escalada en el modo A** (R-27): si un criterio falla dos rondas seguidas, el Jefe de pits relanza el encargo con el modelo de un nivel superior y un enfoque distinto. Aquí sí se lanza un mecánico nuevo, porque cambia el modelo.

**Si continuar al mecánico no funciona** (hipótesis H11): si SendMessage no llega al subagente o este ya no recuerda el encargo, el Jefe de pits vuelve a lanzar uno nuevo con la línea de arranque (R-15) y lo anota en la bitácora.

**Cómo se entera el Jefe de pits de que un mecánico terminó:** el resultado vuelve solo.

---

## Modo B — Sesiones paralelas

En la app de escritorio, el Jefe de pits crea la sesión de cada mecánico con `start_session`, recibe el aviso cuando termina y le escribe con `SendMessage` (H4 se cumple: encargo E04a de `orden-libro`, 2026-11-27). Es el modo preferido para encargos de más de una hora o que escriben en un sistema vivo, porque el trabajo no gasta el contexto del Jefe de pits.

1. El usuario aprueba contrato, plan y enrutamiento (R-08).
2. El Jefe de pits escribe `contrato.md`, `datos-maestros.md` y los archivos de encargo (R-10), y comprueba las variables de entorno (R-38).
3. Para cada mecánico de la oleada (hasta 2, R-14), el Jefe de pits crea la sesión con `start_session`: un nombre corto con el ID del encargo, el modelo y el esfuerzo del encargo (R-12) y la línea de arranque como tarea (R-15). Si la herramienta no está disponible o no deja fijar modelo y esfuerzo, le da al usuario esas cuatro cosas para que abra la sesión a mano, ponga el modelo y el esfuerzo en el selector y pegue la línea de arranque.
4. Cada mecánico construye y prueba como en el modo A, pero pasa él mismo el loop de `pit-lane:gauntlet`: lanza `pit-lane:arbitro` con el modelo y el esfuerzo de la línea "Árbitro:" de su encargo, con foco y tope de tiempo (R-24), y lleva su bitácora (R-39). Antes de lanzarlo corre sus pruebas y el comando de regresión (R-56). Devuelve el estado y el resultado de la auditoría en 15 líneas o menos (R-16).
5. El Jefe de pits lista las sesiones, lee su actividad y les escribe con `SendMessage` cuando haga falta. Que el árbitro lo lance la sesión del mecánico falta probarlo en un encargo real; si no puede, devuelve "auditoría: pendiente" y lo lanza el Jefe de pits (R-39).

**Escalada en el modo B** (R-27): el Jefe de pits relanza el encargo en una sesión nueva con `start_session` y el modelo de un nivel más; la sesión nueva retoma desde "Avance" (R-17, R-20).

**Cómo se entera el Jefe de pits de que un mecánico terminó:** la sesión creada con `start_session` le avisa sola al terminar su turno. Si la sesión la abrió el usuario a mano, relee los encargos cada vez que el usuario pide estado o avisa "terminó E0x".

**Ajuste pequeño y localizado:** se le pide directo al mecánico (R-22). Pasarlo por el Jefe de pits procesa el contexto dos veces.

---

## Modo E — Bahías externas

Un encargo lo ejecuta la IA de otro proveedor, en la misma máquina y el mismo proyecto. El mecánico externo trabaja en una **bahía**: una carpeta aislada con sus instrucciones, su encargo, copias de lo que necesita y una única carpeta de salida. La integración y la auditoría siguen en Claude. Del bloque de reglas comunes valen R-11, R-12, R-14, R-30, R-31, R-37 y R-40; la línea de arranque (R-15) la reemplaza el texto del despacho (R-49).

### Cuándo (R-60, R-47)

- **Lo decide el usuario** (R-60). En el PLAN, cada encargo trae "Delegable": sí, con la herramienta sugerida, o no, con el motivo. Al pedir la aprobación, el Jefe de pits pregunta una sola vez: «¿Delegas alguno? Se pueden E02 y E04». Los que el usuario elige pasan a `Ejecutor:` de esa herramienta y se despachan aquí; los demás siguen en Claude sin cambios.
- **Es delegable** un encargo de nivel auxiliar o estándar ligero (R-50) que no usa conectores, subagentes ni datos personales. **Nunca se delegan:** el triage, el contrato, el plan y `estado.md`; el árbitro y la auditoría de coherencia (R-51); un encargo de `pit-lane:mecanico-experto`; integrar la salida al entregable (R-37).
- **Cuándo conviene** (R-47): con 3 o más encargos independientes y alguno de rutina, o para probar una skill o un prompt en otro modelo. Fuera de eso, armar la bahía e integrar puede costar más de lo que se ahorra, y la auditoría sigue gastando Claude. El Jefe de pits lo dice al ofrecer la delegación; no la impide.
- **En M** la pregunta va con el contrato: si el usuario delega la construcción, la sesión arma una bahía en `pit-lane/bahias/M-<herramienta>/`, integra con "terminó" y sigue el loop de `pit-lane:gauntlet` con el árbitro en Claude. **En S** no se ofrece, salvo que el usuario lo pida.
- El encargo declara `Ejecutor:` con la herramienta, y en "Modelo" el modelo y el razonamiento del proveedor (`references/plantillas.md`, sección 2).
- Antes de despachar, si la tabla de modelos externos de `references/enrutamiento.md` tiene más de 30 días, el Jefe de pits la verifica en la web (R-50).

### Armar la bahía (R-48)

Una carpeta por encargo externo: `<carpeta del trabajo>\pit-lane\bahias\E0x-<herramienta>\`.

| Pieza | Qué es | Cómo la deja el Jefe de pits |
|---|---|---|
| `AGENTS.md` | Copia de `references/mecanico-externo.md` | Solo lectura |
| `ENCARGO.md` | Copia del encargo de `pit-lane/encargos/`, con "Avance" como **última** sección | Escribible: el ejecutor solo escribe en "Avance" |
| `entrada\` | Copias de lo que el encargo necesita (datos maestros, fuentes, plantillas), nunca los originales | Solo lectura |
| `salida\` | Lo único que el ejecutor puede escribir. `salida\_borrador\` es para sus archivos de trabajo y no se integra | Vacía |

**Bahía cerrada** (R-48). Si la herramienta externa ofrece limitar la escritura a la carpeta que se abrió (un permiso, un modo de espacio de trabajo o un worktree), el despacho pide activarlo. El inventario sigue siendo la comprobación: solo ve la carpeta del trabajo, así que una escritura fuera de ella no se detecta.

1. Copia las piezas y marca como solo lectura `AGENTS.md` y todo `entrada\`: `Get-ChildItem <bahía>\entrada -Recurse -File | ForEach-Object { $_.IsReadOnly = $true }`, y lo mismo con `AGENTS.md`.
2. Guarda una copia de `ENCARGO.md` tal como se despacha en `pit-lane/auditorias/E0x-encargo-despacho.md`.
3. Toma el **inventario antes**: el hash de cada archivo de la carpeta del trabajo, fuera de `pit-lane\auditorias\`.
   ```powershell
   $t = '<carpeta del trabajo>'
   Get-ChildItem $t -Recurse -File | Where-Object { $_.FullName -notlike "$t\pit-lane\auditorias\*" } |
     Get-FileHash | Select-Object Hash, @{n='Ruta'; e={ $_.Path.Substring($t.Length) }} |
     Export-Csv "$t\pit-lane\auditorias\E0x-inventario-antes.csv" -NoTypeInformation
   ```
- **Variante con git.** Si el proyecto usa git y el encargo necesita el repositorio entero como entrada, la bahía puede ser un worktree (`git worktree add <bahía> -b bahia/E0x`). `AGENTS.md`, `ENCARGO.md` y `salida\` van en su raíz (si el proyecto ya tiene `AGENTS.md`, el del worktree se reemplaza y ese cambio nunca se confirma), el resto del repositorio hace de `entrada\` y el control del paso "Integrar" es `git status --porcelain` dentro del worktree.

### Despachar (R-49)

El Jefe de pits le da al usuario un bloque por encargo, con la plantilla de `references/plantillas.md`, sección 4: ID, herramienta, modelo y razonamiento; la ruta absoluta de la bahía y el paso exacto para abrir la herramienta **dentro** de ella (columna "Cómo abrirla en una carpeta" de `references/enrutamiento.md`); el texto que se pega, con el guardia de la carpeta; y el aviso de fin. El usuario abre la herramienta en esa carpeta, pone el modelo y el razonamiento en su selector y pega el texto. Si la IA responde que no ve `AGENTS.md` ni `ENCARGO.md`, el usuario la cierra y la vuelve a abrir en la bahía. Cada despacho cuenta para los topes de R-14 hasta que se integra.

### Aviso de fin (R-51)

No hay aviso entre proveedores. Por eso el Jefe de pits **lee el "Avance" de cada bahía despachada en cada turno** y cuando el usuario pide estado: si encuentra la línea "Informe final" del mecánico externo, integra sin esperar más. Si la sesión tiene una herramienta para vigilar un archivo o programar una comprobación, la usa para leer ese "Avance" cada pocos minutos mientras haya bahías abiertas (hipótesis H18). El aviso del usuario, **"terminó E0x"**, sigue valiendo siempre.

### Integrar (R-51)

Con "terminó E0x":
1. Lee el informe final de "Avance" (15 líneas o menos). No lee el entregable completo (R-31).
2. Toma el **inventario después** con el mismo comando (archivo `E0x-inventario-despues.csv`) y compara:
   ```powershell
   Compare-Object (Import-Csv "$t\pit-lane\auditorias\E0x-inventario-antes.csv") (Import-Csv "$t\pit-lane\auditorias\E0x-inventario-despues.csv") -Property Ruta, Hash
   ```
   Solo pueden aparecer `salida\` y `ENCARGO.md` de las bahías despachadas, las superficies de escritura de los encargos Claude de la misma oleada y los archivos del Jefe de pits (`estado.md`, `encargos/`). En `ENCARGO.md`, todo lo anterior a "Avance" debe ser idéntico a `E0x-encargo-despacho.md`. Cualquier otro cambio se anota en la bitácora como **escritura fuera de la bahía**, se muestra al usuario y cuenta como un fallo de H12.
3. Copia `salida\` (sin `_borrador\`) a la ruta de la línea "Integra en:" del encargo, y pasa al encargo de `pit-lane/encargos/` el estado, el "Avance" y el "Qué no funcionó" del informe (R-17, R-18). Copiar la salida es integrar, no construir (R-37): el Jefe de pits no cambia una palabra del entregable.

### Auditar (R-51)

El Jefe de pits lanza `pit-lane:arbitro` **en Claude**, sobre el entregable integrado, con el modelo y el esfuerzo de la línea "Árbitro:" del encargo, y lleva la bitácora en `pit-lane/auditorias/E0x.md`, como en el modo A (R-24, R-39). El árbitro corre siempre en Claude, nunca en la herramienta externa. Como el constructor no es Opus, si el error es costoso el árbitro es Opus (R-36).

- **Corrección.** Los fallos vuelven a la bahía: el Jefe de pits agrega a `ENCARGO.md`, justo antes de "Avance", la sección "Fallos de la auditoría — ronda N" con la tabla de fallos, renueva la copia de despacho y el inventario antes, y le da al usuario el mismo formato de despacho (R-49).
- **Escalada** (R-27). Si un criterio falla dos rondas seguidas, el encargo pasa a Claude: `pit-lane:mecanico` en modo A, que retoma desde `salida\` y el "Avance".
- **Freno** (R-30). Con el freno activo tampoco se despachan bahías: su auditoría corre en Claude. La cuota de la herramienta externa es aparte; si se acaba, el ejecutor escribe su avance y se detiene.

---

## Mecánico bloqueado o sin contexto (R-19)

1. El Jefe de pits resuelve con el contrato y los datos maestros si alcanzan.
2. Si no alcanzan, pasa el encargo a **"esperan tu decisión"** en `estado.md`.
3. Detiene también los encargos que dependen de él.
4. Sigue despachando los encargos independientes.
5. Al resolverse, relanza el encargo **con el mismo modelo**.

---

## Quién lanza cada auditoría (R-39)

| Tamaño | Quién lanza el árbitro | Bitácora |
|---|---|---|
| M | La sesión que construye | Junto al entregable |
| L y XL, modo A | El Jefe de pits lanza el árbitro de cada encargo (`pit-lane:arbitro`, con el modelo y el esfuerzo de la línea "Árbitro:" del encargo) | `pit-lane/auditorias/E0x.md`, la lleva el Jefe de pits |
| L y XL, modo B | Cada mecánico lanza el árbitro de su encargo (`pit-lane:arbitro`, con el modelo y el esfuerzo de la línea "Árbitro:" del encargo, no los suyos) | `pit-lane/auditorias/E0x.md`, la lleva el mecánico |
| L y XL, modo C | Cada hilo lanza el árbitro de su encargo como subagente (H14); si no puede, el coordinador abre un hilo aparte, de solo lectura, que hace de árbitro | `pit-lane/auditorias/E0x.md`, la lleva el hilo |
| L y XL, modo E | El Jefe de pits, en Claude, sobre el entregable integrado (R-51) | `pit-lane/auditorias/E0x.md`, la lleva el Jefe de pits |
| L y XL, coherencia entre entregables | El Jefe de pits, cuando todos los encargos terminaron | `pit-lane/auditorias/coherencia.md` |

- En modo A el Jefe de pits lanza siempre los árbitros: no se cuenta con que un subagente lance a otro (hipótesis H10, decisión 2026-11-14). En modo B, si un mecánico no puede lanzar subagentes, devuelve "auditoría: pendiente" y la lanza el Jefe de pits (R-39).
- La auditoría de coherencia lleva un criterio por cada dato maestro que aparece en más de un entregable (R-29).
- Un árbitro nuevo por ronda, sin el razonamiento del constructor, sobre todo el listón, con foco y tope de tiempo, máximo 3 rondas (2 en control, R-53); al tope, R-52 (R-24).
- Un árbitro que falló o no corrió se reintenta una vez; si vuelve a fallar se registra "no ejecutado", nunca "sin hallazgos" (R-25).
- Sin subagentes (por ejemplo, en un chat que no los tenga): modo degradado de gauntlet, y el resumen empieza con **AUDITORÍA NO INDEPENDIENTE** (R-26).

## Tras un corte (R-20)

El Jefe de pits lee `estado.md` y los encargos **antes** de confiar en lo que recuerda, y reanuda cada mecánico en su última línea de avance. Si cambia un dato compartido, edita `datos-maestros.md` y avisa solo a los mecánicos cuyos encargos lo citan (R-21).

## Modo C — Projects (R-61)

El Jefe de pits trabaja como coordinador de un proyecto de Projects (pestaña Code de la app, web o móvil; no en la terminal) y cada mecánico es un hilo: una sesión completa, en la nube o en el equipo del usuario. Projects pone la infraestructura (hilos que siguen con el equipo apagado, panel Overview, Library, móvil); Pit Lane pone las reglas. Los nombres de los ajustes están en `references/adaptador-claude.md`. Sin piloto todavía: las hipótesis H13 a H17 dicen qué falta confirmar.

**Antes de crear el proyecto** (el usuario lo hace con los datos que le da el Jefe de pits):
1. **Modelos.** Thread model y Thread effort = los del mecánico estándar (Sonnet · medio); un proyecto nuevo trae Opus con esfuerzo alto, que gasta el plan más rápido. Coordinator model = Opus con esfuerzo alto para F0 a F2; después, medio para coordinar (R-12, R-13).
2. **Plugin.** Pit Lane en Project settings > Plugins: los hilos en la nube no cargan los plugins del equipo ni las skills de un repositorio (H13).
3. **Instrucciones del proyecto** con la plantilla de `references/plantillas.md`, sección 5: tope de hilos, línea de arranque, auditoría con prefijo `pit-lane:` y freno. Un tope pedido en la conversación es una preferencia, no un límite: escrito en las instrucciones llega a cada hilo (R-14, H16).
4. **Carpeta del trabajo.** Un repositorio de GitHub o archivos subidos al proyecto (se copian hasta 100 archivos y 200 MB por carpeta). `pit-lane/` sigue siendo la verdad: Overview muestra el estado, pero `estado.md` es el que manda (R-18, R-20).

**Pasos:**
1. El usuario aprueba contrato, plan y enrutamiento en el proyecto (R-08). El coordinador escribe los archivos de `pit-lane/` (R-10).
2. El coordinador despacha por oleadas de hasta 2 hilos (R-14), sin pedir otro OK: la aprobación del plan basta (R-08). Si en el primer trabajo abre más hilos de los que dicen las instrucciones (H16), desde ahí propone cada oleada y espera el OK. Cada hilo arranca con la línea estándar (R-15) y, si su modelo no es el del proyecto, lo pide en su tarea (R-12).
3. **Encargos que necesitan el equipo del usuario** (render o recálculo de Office con `verificar_office.py`, una base local, una carpeta que no se sube): hilo en el equipo del usuario (**Work locally**). Ese hilo usa los plugins y ajustes del equipo, pero no carga la memoria del proyecto: lo que deba saber va en las instrucciones o en su encargo.
4. Cada hilo construye, prueba, lanza su árbitro como subagente y lleva su bitácora (R-39, H14). El coordinador ve en Overview qué hilo terminó o espera respuesta y actualiza `estado.md` leyendo los encargos (R-18).
5. **Freno** (R-30). Al 80 %, ningún hilo nuevo y cada hilo escribe su avance y se detiene. En Projects, un hilo que llega al límite espera y sigue solo cuando se renueva: si los hilos no pueden leer el uso (H15), el usuario pausa el proyecto entero (Pause).
6. **Correcciones.** El usuario puede escribir en la caja del hilo para un ajuste pequeño (R-22). Para preguntar cómo va un hilo sin gastar su contexto, la pregunta lateral de la app (`/btw`), si funciona en el hilo (H17).
7. **Memoria del proyecto.** Guarda hechos del trabajo (datos, decisiones). Una norma nueva solo entra a las instrucciones del proyecto después de que el usuario la apruebe (R-33).

**Escalada en el modo C** (R-27): el coordinador abre un hilo nuevo con el modelo de un nivel más, pedido en su tarea; el hilo retoma desde "Avance" (R-17).

## Modo D

Fuera (decisión 2026-11-14): experimental y sin reanudación.
