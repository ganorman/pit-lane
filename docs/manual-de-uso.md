# Manual de uso de Pit Lane

Guía corta para instalar Pit Lane en Claude Code, usarlo en un proyecto y adaptarlo a otra IA.

## 1. Qué es

Pit Lane organiza el trabajo en tres roles:

- **Jefe de pits:** clasifica la tarea, redacta el contrato y el plan.
- **Mecánicos:** ejecutan los encargos, en paralelo y por oleadas de hasta 2 en Claude (y hasta 2 en otras IA, modo E).
- **Árbitro:** audita cada entregable con contexto limpio, contra el listón aprobado.

## 2. Instalación (Claude Code)

Desde el marketplace (se actualiza con `claude plugin update`):

```bash
claude plugin marketplace add ganorman/pit-lane
claude plugin install pit-lane@pit-lane
```

O clona el repo en tu carpeta personal de skills (en Windows, `C:\Users\<tu usuario>\.claude\skills\pit-lane`). Como trae `.claude-plugin/plugin.json`, se carga solo en cada sesión, sin instalarlo. Usa una sola de las dos vías: con las dos, tendrías el plugin cargado dos veces.

```bash
git clone https://github.com/ganorman/pit-lane.git ~/.claude/skills/pit-lane
claude plugin validate ~/.claude/skills/pit-lane
```

Abre una sesión nueva y comprueba que existen `/pit-lane:pit-lane`, `/pit-lane:gauntlet`, `/pit-lane:delegar` y los 7 agentes con prefijo `pit-lane:`. Si en otro equipo no carga, declara la carpeta en la variable `CLAUDE_CODE_PLUGIN_DIRS` de tu configuración de usuario (hipótesis H9).

## 3. Elegir el tamaño

| Tamaño | Cuándo | Qué usar |
|---|---|---|
| S | Tarea chica, sin riesgo | Pídelo directo, sin contrato |
| M | Un entregable con revisión | `/pit-lane:gauntlet` |
| L / XL | Varios entregables o fuentes | `/pit-lane:pit-lane` |
| Cualquiera | Quieres que otra IA haga una tarea suelta | `/pit-lane:delegar` |

## 4. Flujo paso a paso

1. **Pide la tarea completa.** Incluye fuentes, formato y destinatario. Ejemplo: *"Con Pit Lane: 3 DOCX con producción de las fuentes A y B. Español, cifras en `datos.xlsx`."*
2. **Triage.** El Jefe de pits responde con el tamaño y el motivo. Puedes vetarlo.
3. **Contrato.** Lee INSTRUCCIONES ORIGINALES y el LISTÓN. Es tu único veto. Responde las preguntas críticas (máximo 4).
4. **Plan** (L y XL). Revisa los encargos, modelos y esfuerzos. Cada encargo dice si se puede delegar a otra IA y por qué.
5. **Aprobación.** Aprueba contrato y plan en un bloque. En XL son dos aprobaciones, salvo que pidas una sola. Queda `Aprobado: AAAA-MM-DD` y el listón se congela. Junto con la aprobación te llega una sola pregunta: qué encargos delegas. Si dices que ninguno, todo sigue en Claude (R-60).
6. **Ejecución.** Los mecánicos construyen y prueban. Devuelven un informe de 15 líneas.
7. **Auditoría.** Un árbitro nuevo revisa cada encargo, con un máximo de 3 rondas (2 si es una herramienta de control). Al tope, nada abre un encargo nuevo sin tu OK: te llegan los pendientes con lo que ya costaron (R-52). En L y XL hay además una auditoría de coherencia entre los entregables.
8. **Cierre.** Recibes las rutas de los entregables, el resumen de auditoría y la lista "revisa tú".
9. **Retomar tras un corte.** Pide: *"Lee `pit-lane/estado.md` y reanuda."*

**Freno de gasto:** al 80 % de la ventana de 5 horas o del límite semanal, o si dices "freno", no se despacha nada nuevo. Si el trabajo tiene una fecha fija, el Jefe de pits calcula la ruta hacia atrás y te avisa el mismo día si no cabe antes del freno (R-57).

## 5. Usarlo en otro proyecto

**Con Claude Code**
1. Instala el plugin (sección 2). No hace falta copiar archivos al proyecto.
2. La primera vez, el Jefe de pits crea `pit-lane/` dentro del proyecto.
3. Fija tus valores del listón base (idioma, nombres, marcas) en `~/.claude/pit-lane-liston-base.md`; el formato está en `skills/gauntlet/references/liston-base-ejemplo.md`.
4. Si un entregable es código o una especificación de software, el Jefe de pits aplica el proceso de `references/software.md`: no hace falta instalar nada más.

**Delegar a otra IA (modo E)**
Si tienes Codex (app de escritorio de ChatGPT), Antigravity u OpenCode, puedes delegarles encargos para ahorrar cuota de Claude. Tú decides cuáles, al aprobar el plan (en M, al aprobar el contrato). Por cada encargo que delegues, el Jefe de pits arma una carpeta aislada (la bahía) y te da el paso a paso: en qué carpeta abrir la herramienta y cómo, el modelo, el texto que pegas y el aviso que le devuelves, *"terminó E03"*. Si ve el informe antes, sigue solo. Después comprueba qué archivos se tocaron, integra y audita en Claude.
- Nunca se delegan el plan, la auditoría, los encargos expertos ni los que usan conectores o datos personales.
- Delegar ahorra la construcción, no la auditoría. En trabajos con pocos encargos, el Jefe de pits te avisa si no conviene; decides tú.
Para una tarea suelta, fuera de un trabajo de Pit Lane, pide `/pit-lane:delegar`: te propone un mini contrato de 3 a 5 criterios y la herramienta; con tu sí, arma la bahía y, al terminar, audita en Claude. Pasos en `skills/delegar/SKILL.md`.

**Projects (modo C)**
Si tienes Projects en la pestaña Code de la app, el Jefe de pits puede coordinar un proyecto y cada mecánico es un hilo: sigue solo en la nube, también con el equipo apagado, y lo ves desde el móvil en el panel Overview. Antes de crear el proyecto te da los ajustes:
1. **Modelos:** hilos en Sonnet con esfuerzo medio (un proyecto nuevo trae Opus con esfuerzo alto, que gasta el plan más rápido); coordinador en Opus con esfuerzo alto para planificar.
2. **Plugin:** Pit Lane en Project settings > Plugins.
3. **Instrucciones del proyecto:** un texto que te da listo para pegar, con el tope de hilos y el freno.
Los encargos que necesitan tu equipo (por ejemplo, revisar un Word o un Excel con Office) van en un hilo local, con **Work locally**. Si llegas al 80 % del plan y los hilos no se detienen solos, pausa el proyecto. Para preguntarle a un hilo cómo va sin gastar su contexto, prueba `/btw`. Pasos en `references/modos-de-ejecucion.md`.

**Con otra IA (ChatGPT, Gemini, etc.) sin Claude**
No tiene subagentes ni enrutamiento de modelos. Solo se traslada el método:
1. Copia la plantilla de contrato de `references/plantillas.md`.
2. Pide el contrato en el chat y espera tu aprobación.
3. Construye en una conversación.
4. Audita en **otra conversación nueva**, con un prompt que solo contenga el contrato y los archivos. El resumen debe decir **AUDITORÍA NO INDEPENDIENTE**.

## 6. Qué es tuyo y qué es del plugin

El repo es público. Las reglas no nombran a ninguna persona y el listón base B1 a B6 es genérico. Lo tuyo vive fuera del plugin y no se sube a ningún lado:

- `~/.claude/pit-lane-liston-base.md`: tus valores del listón base.
- `~/.claude/pit-lane-uso.json`: el uso de tu plan, si activas el script del freno.
- La carpeta `pit-lane/` de cada trabajo, dentro de tu proyecto.

`agents/arbitro.md` no es una copia: es un envoltorio que remite al método de `skills/gauntlet/agents/arbitro.md`, que es la única fuente.
