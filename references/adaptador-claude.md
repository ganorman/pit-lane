# Adaptador de Claude Code

El método de Pit Lane habla de capacidades y de niveles: lanzar un mecánico, leer el uso del plan, un modelo de nivel estándar. Este archivo dice cómo se hace cada una en Claude Code. Origen: sección 17 del diseño (`docs/diseno.md`).

**Para qué sirve.** Si cambia un nombre de herramienta o de modelo, se corrige aquí. Si algún día Pit Lane corre su Jefe de pits en otra plataforma, se copia esta tabla con la columna de esa plataforma y el método no cambia. Para que otra IA sea solo mecánico, no hace falta: el modo E ya usa instrucciones neutrales (`references/mecanico-externo.md`).

**Estado (v1.5).** La skill y las otras referencias todavía nombran algunas herramientas de Claude, siempre con su regla. Este archivo es la referencia; la separación completa queda para cuando exista un segundo adaptador (decisión 2026-11-30).

## Niveles de modelo y esfuerzo

| Nivel de Pit Lane | En Claude Code (plan Pro) | Quién lo usa |
|---|---|---|
| Experto | Opus 5.5 | Jefe de pits al planificar, `pit-lane:mecanico-experto`, árbitro de error costoso |
| Estándar | Sonnet 5.5 | `pit-lane:mecanico`, lectores, árbitro de rutina |
| Auxiliar | Haiku 5.5 | `pit-lane:mecanico-auxiliar`, subagentes de búsqueda |
| Esfuerzo bajo · medio · alto | `low` · `medium` · `high` | Todos; la tabla por rol está en `references/enrutamiento.md` |

## Capacidades

| Capacidad | En Claude Code | Regla |
|---|---|---|
| Lanzar un mecánico, un lector o un árbitro con modelo y esfuerzo | Herramienta de agentes con el agente `pit-lane:<nombre>` y los parámetros `model` y `effort` (esfuerzo por invocación desde la v2.1.292) | R-12 |
| Continuar un subagente que ya terminó su turno | `SendMessage` con el ID del agente | R-46, H11 |
| Crear la sesión completa de un mecánico | `start_session` (app de escritorio): nombre, modelo, esfuerzo y línea de arranque | Modo B, R-27 |
| Leer el uso del plan | `mcp__ccd_session_mgmt__get_usage` (app de escritorio), campos "5-hour limit" y "Weekly"; respaldo: `~/.claude/pit-lane-uso.json`, que escribe `scripts/uso-statusline.ps1` en la terminal | R-30, R-57 |
| Revisor sin las instrucciones del proyecto | `omitClaudeMd: true` en el frontmatter del agente | R-40 |
| Variables que anulan el enrutamiento | `CLAUDE_CODE_EFFORT_LEVEL`, `CLAUDE_CODE_SUBAGENT_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` | R-38 |
| Raíz del plugin y de gauntlet | `${CLAUDE_PLUGIN_ROOT}` y `${CLAUDE_SKILL_DIR}` | "Antes de empezar" de la skill |
| Pregunta lateral sin gastar el contexto de una sesión | `/btw` | Modo C, H17 |
| Ver las sesiones desde el móvil | `/remote-control` (`/rc`) | Modo B |
| Vigilar el "Avance" de una bahía | La herramienta de la sesión que programe una comprobación o vigile un archivo, si existe; si no, lectura en cada turno | R-51, H18 |
| Render y recálculo de Office | `skills/gauntlet/scripts/verificar_office.py` con Microsoft Office en Windows (LibreOffice como alternativa para el render) | Sección 10 del diseño |

## Projects (modo C)

Nombres tal como aparecen en la app (documentación consultada el 2026-11-30, `docs/diseno.md`, sección 17).

| Qué | Dónde | Regla |
|---|---|---|
| Modelo y esfuerzo del coordinador | Project settings > General > **Coordinator model** y **Coordinator effort** | R-61 |
| Modelo y esfuerzo de los hilos | Project settings > General > **Thread model** y **Thread effort**; para un solo hilo, pedirlo en su tarea o usar el selector del hilo | R-61, R-12 |
| Plugins de los hilos en la nube | Project settings > **Plugins** | R-61, H13 |
| Instrucciones para todos los hilos | Project settings > Memory > **Project instructions** (hasta 16 000 caracteres) | R-61; plantilla en `references/plantillas.md`, sección 5 |
| Memoria del proyecto | Project settings > Memory (índice `MEMORY.md`, la escribe Claude) | R-33 |
| Estado de los hilos | Panel **Overview**: Ready for review, Waiting on you, Working, Idle, Resolved; pestaña **Library** con los archivos | R-18 |
| Consumo por hilo | Project settings > **Usage** | R-57 |
| Detener todo | **Pause** del proyecto | R-30 |
| Hilo en el equipo del usuario | **Work locally** en el menú **+**; el equipo necesita Remote Control activo (app: Settings > Claude Code) | R-61 |
| Límite real | 200 hilos nuevos al día; un tope pedido en la conversación es una preferencia, no un límite | R-14, H16 |
