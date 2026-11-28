# Evaluación de Pit Lane 1.3.0 con el caso `orden-libro`, y propuesta de mejora

Fecha: 2026-11-27 · Estado: **propuesta, pendiente de aprobación de Gerardo** · No cambia el plugin.

Fuentes leídas: el expediente del caso (`kairos-suite/trabajos/orden-libro/pit-lane/evaluacion-pit-lane-expediente.md`),
`estado.md`, `contrato.md` (v3), `datos-maestros.md` (ventana), las 8 bitácoras de `pit-lane/auditorias/`, el
«Avance» y el «Qué no funcionó» de los encargos, y el plugin instalado (`~/.claude/plugins/cache/pit-lane/pit-lane/1.3.0/`),
igual a `main` (`ab56668`). No se leyeron las transcripciones porque los archivos bastaban. No se abrieron capturas
ni respuestas crudas del conector. Antes de entregarla, un revisor independiente con contexto limpio la revisó, y
sus 16 hallazgos se corrigieron aquí.

En este documento, «caso» es `kairos-suite/trabajos/orden-libro/` y las rutas `pit-lane/…` son de ese caso. Las
rutas del plugin van sin prefijo (`skills/…`, `references/…`, `agents/…`).

---

## 1. Diagnóstico

### 1.1 Qué pasó

Números del trabajo, del 2026-11-20 al 2026-11-27: 9 encargos construidos y 20 rondas de auditoría, más la de E04a,
que está pendiente (expediente). Una herramienta de control, el comparador de capturas, se llevó **5 encargos y 11
rondas**. El producto (el libro reorganizado) solo recibió formato visual y una pestaña oculta, el día 27. El
trabajo no se quedó quieto: dio vueltas en la herramienta.

La cadena del comparador fue esta:
- E01a: 3 rondas, llegó al tope.
- E01c: 3 rondas, llegó al tope. Lo abrió el Jefe de pits con una decisión vetable, `E01a.md` r3.
- E01d: aprobado en la ronda 2, con 6 observaciones. Juntaba el pendiente de E01c y el alcance nuevo del contrato v3
  (`contrato.md:220`).
- E01e: 3 rondas, llegó al tope. Nació de las observaciones de E01d y se despachó con el OK de Gerardo (`E01d.md:55`).
- El punto 0 de E04a, también con el OK de Gerardo (D20).

E01b, que es un documento, siguió el mismo patrón: 3 rondas y tope. Cada árbitro encontró cifras nuevas mal
copiadas (B5) y otra mención pendiente (L15), y los pendientes pasaron a E03 y a G1 (`E01b.md`).

### 1.2 Fallos del plugin

Cada fila es una regla que, aplicada tal como está escrita, empuja hacia el bucle. Van de más a menos efecto.

| # | Regla (archivo) | Evidencia del caso | Efecto |
|---|---|---|---|
| P1 | **El tope de rondas no dice qué pasa con los pendientes.** `skills/gauntlet/SKILL.md:101` («al llegar al tope, entrega con los pendientes a la vista») y `skills/pit-lane/SKILL.md:142`. **R-09** (`skills/pit-lane/SKILL.md:94`): salvo cuatro causas, «todo lo demás se decide y se anota» como decisión vetable. | `E01a.md` r3: «El arreglo va a un encargo nuevo, E01c» (decisión vetable del Jefe de pits). `E01c.md` r3: «pasan a E01d». `E01d.md` r2: aprobado, y aun así las observaciones «pasan a un encargo corto nuevo, E01e». `E01e.md` r3: «los tres arreglos como punto 0 de E04a». Las dos últimas tuvieron el OK de Gerardo, pero ninguna de las propuestas le mostró el acumulado: rondas, días y cuota gastados en la herramienta. | El tope de 3 rondas no limita nada: cada encargo que no pasa, o que pasa con observaciones, engendra otro con 3 rondas nuevas. Lo decide el Jefe (vetable) o lo aprueba el usuario sin ver el costo acumulado. Es la causa principal. |
| P2 | **No hay listón proporcional al riesgo ni distinción entre producto y herramienta de control.** **R-34** (`skills/pit-lane/SKILL.md:87`) aplica todo `references/software.md` a cualquier código. `references/enrutamiento.md` solo distingue «error costoso» de «rutina». | El comparador es un script interno que verifica que no se pierden datos. Se auditó con L1, el criterio del **libro**, más SW-3 y SW-10, con árbitro Opus · alto en sus 11 rondas. `encargos/E01c-…md:49`: «L1 completo (con las mutaciones de arriba)». `contrato.md` › PLAN: «E01d → L1, L7, B5 y `software.md` (puntos 3 y 10)». | La herramienta se trató como producto (`estado.md` › Antiestancamiento, causa 1). El listón del libro, aplicado a la herramienta que lo mide, le pide resistir cualquier alteración imaginable del libro. |
| P3 | **Un criterio puede no tener un método cerrado, y entonces el árbitro elige el suyo.** `skills/gauntlet/agents/arbitro.md:18`: «Si el método escrito no se puede ejecutar, usa el más cercano que sí puedas ejecutar». El pre-vuelo (**R-44**) solo cubre el contrato al aprobarse, no los criterios que se suman a un encargo después. **R-45** (DEFECTUOSO) existe, pero el árbitro tiene una salida más fácil: cambiar de método. | SW-3 es el punto 3 de `software.md` («prueba que falla primero»), que no habla de mutantes. Pasó en E01a, E01c y E01d r2, cuando el árbitro aceptó la corrida en rojo o pocos mutantes. Desde E01d r1 los árbitros lo verificaron **inventando mutantes**, porque `trabajos/` no tiene historial git (`E01e.md` r3, observación 4). Con L1 sobre el comparador pasó lo mismo: cada árbitro inventó 11, 53, 82, 50 o 77 «mutaciones» de capturas (`E01a.md`, `E01c.md`). El pre-vuelo del contrato (`contrato.md:186-192`) no lista SW-3 ni SW-10. | Si un criterio tiene un espacio de casos abierto y cada ronda lo audita un árbitro nuevo (R-24), puede no cerrarse nunca: cada árbitro encuentra un caso nuevo. E01e falló SW-3 en las 3 rondas, cada vez por un mutante distinto. Pesó también el alcance que agregó el Jefe (J2); A7 (D21) lo acotó el 27. |
| P4 | **El árbitro no tiene foco ni tope de tiempo, y re-audita todo a mano.** **R-24** (`skills/pit-lane/SKILL.md:132`) y `skills/gauntlet/SKILL.md:97` («cada ronda re-audita todo el listón»). Ninguna regla exige correr las pruebas antes de lanzar al árbitro. | Árbitro de E01e r2: unas 4,9 h (expediente). Cada árbitro rehizo a mano la regresión entera (`estado.md` › Antiestancamiento, causa 4). SW-10 falló en la r3 por algo que se ve en un minuto: el 256/256 del mecánico era de antes de su último cambio (causa 5). | Rondas larguísimas, y cada pasada completa abre la puerta a hallazgos nuevos que no son regresiones. |
| P5 | **R-27 sube el modelo sin acotar el alcance.** `skills/pit-lane/SKILL.md:120`: «cambio de enfoque y un nivel más de modelo». | `E01e.md` r2: el «cambio de enfoque» fue una pasada sistemática de mutantes sobre todo el código de E01d y E01e, más cuatro observaciones. El mecánico experto Opus tardó unas 5,4 h (`estado.md:24`, expediente) y llegó a 868 mutantes y 58 pruebas nuevas. El árbitro siguiente auditó esa superficie más grande: encontró A4 y R3-484/485 en `comparar.mjs`, que el registro del experto daba por equivalentes, y SW-10 en la carpeta nueva de mutantes, que estaba dentro de `test/`. | La escalada agrandó el problema: más alcance y más superficie para el árbitro siguiente. |
| P6 | **No hay fecha límite ni ruta crítica, y el freno no sabe de fechas.** **R-30** (`skills/pit-lane/SKILL.md:121`) solo mira la ventana de 5 h. El semanal lo agregó el contrato a mano (`contrato.md` › PRESUPUESTO). Las plantillas no tienen campo de fecha. | Gerardo fijó la ventana de E04b-2 el día 25: el lunes 2026-11-30, de 08:00 a 13:00, elegido por ser día no laborable (`datos-maestros.md:78-80`). El semanal pasó del 19 % (el 24, `contrato.md:261`) al 80 % (el 27, `estado.md:4`), y el freno saltó justo antes del árbitro de E04a. Entre la renovación (domingo a las 22:00) y el lunes a las 08:00 no cabe lo que falta (`estado.md` › Esperan tu decisión). | Nadie calculó hacia atrás ni avisó del conflicto al fijar la fecha. El freno, que está para proteger, deja la ventana sin margen. |
| P7 | **Triage XL y ceremonia sin techo.** **R-01** (`skills/pit-lane/SKILL.md:42`): «gana el nivel más alto». El techo de 12 criterios está en gauntlet (`skills/gauntlet/SKILL.md:43`), pero pit-lane no lo aplica al contrato de L y XL. | El listón tiene L1–L18, B1 y B3–B6, C1–C7, RH1–RH6, más SW-3 y SW-10: 38 criterios. Unas 2 270 líneas de control, y 571 KB de control frente a 284 KB de entregables (expediente). Contrato v1, v2 y v3, y enmiendas A1–A7. | Coordinar cuesta más que hacer el trabajo, y cada criterio de más es otro sitio donde un árbitro nuevo puede rechazar. |
| P8 | **El modo B está desactualizado.** `references/modos-de-ejecucion.md:58` dice «No se confirmó que Claude pueda crear sesiones». H4 sigue abierta (`docs/diseno.md` §20). | E04a corrió en una sesión que el Jefe de pits creó con `start_session`. Arrancó sola, avisó al terminar y cerró el punto 0 y todo el encargo en una sola sesión de alrededor de 1 h (expediente). | El plugin manda al modo A, que gasta el contexto del Jefe, cuando el modo B ya funcionó. |
| P9 | **El despacho del modo E supone a alguien técnico, y la tabla no tiene OpenCode.** `references/plantillas.md:144` («Abre la carpeta: <ruta>»). La regla 1 de `references/mecanico-externo.md:20` vive en el `AGENTS.md` de la bahía: si la herramienta se abre en otro lado, nunca se lee. | Gerardo abrió OpenCode dos veces en la raíz del repo. La IA buscó `ENCARGO.md` por todo el repo, leyó `estado.md` y eligió una bahía por su cuenta (`estado.md:62`). La detuvo el `ENCARGO.md` «en espera», no el método. OpenCode no está en la tabla (D24, F18). | Con un `ENCARGO.md` ya despachado en otra bahía, habría trabajado en el encargo equivocado. Y el inventario no lo habría visto, porque solo ve escrituras, no lecturas. |
| P10 | **El plugin no prevé los datos personales que quedan fuera de la carpeta del trabajo.** No menciona los resultados de herramientas que la app guarda en `~/.claude/projects/…/tool-results/`, ni los temporales de las pruebas. | 60 respuestas crudas de `get_spreadsheet`, con nombres y correos, en `tool-results/` (`estado.md:50-52`). El comprobador de seguridad bloqueó el `rm` del mecánico porque expandía una variable (`encargos/E04a-…md:203`). Antes hubo 27 `Config.json` en un scratchpad (`estado.md:73`) y copias de la línea base en `%TEMP%` tras una corrida cortada (`E01e.md` r3, observación 2). | Datos personales sin dueño ni paso de limpieza. |

### 1.3 Errores de ejecución del Jefe de pits

Son decisiones que el plugin permitía pero no exigía. Varias las facilitan P1 a P5.

| # | Error | Evidencia | Qué lo facilitó |
|---|---|---|---|
| J1 | Convirtió pendientes y observaciones en encargos nuevos: E01c por decisión vetable propia, y E01e y el punto 0 proponiéndoselos a Gerardo sin el costo acumulado. | `E01a.md` r3, `E01d.md` r2, `E01e.md` r3. | P1 |
| J2 | Metió alcance nuevo en las rondas de corrección. En E01e r2, el «cierre robusto», que era una observación. En la r3, cuatro protecciones más y la pasada de 868 mutantes. | `E01e.md`, decisiones para las rondas 2 y 3. | `skills/gauntlet/SKILL.md:76` lo prohíbe («solo el plan de corrección de los criterios que fallaron»), pero `skills/pit-lane/SKILL.md` no lo repite, y R-27 empuja a «cambiar de enfoque». |
| J3 | Aplicó L1, criterio del libro, con «mutaciones» al comparador, y puso SW-3 sin método. | `encargos/E01c-…md:49`. | P2, P3 |
| J4 | Lanzó árbitros sin correr antes las pruebas. | `E01e.md` r3, SW-10: 256/258. | P4 |
| J5 | No calculó la ruta hacia atrás cuando Gerardo fijó la ventana del lunes, y no avisó del conflicto con el freno hasta el 27. | `datos-maestros.md:80`, `estado.md` › Esperan tu decisión. | P6 |
| J6 | Partió de un listón de 38 criterios. | `contrato.md` › LISTÓN. | P7 |

El Jefe lo vio y lo corrigió el 2026-11-27 con R-A a R-E y A7 (`estado.md` › Antiestancamiento). Con esas reglas,
E04a construyó en alrededor de 1 h y su propio control atrapó sus errores (colores y bordes fuera de rango, que
corrigió: `encargos/E04a-…md`, punto 7). Es un **indicio** de que esas reglas ayudan, no una prueba: E04a es un
solo caso, de otro tipo, y su auditoría sigue pendiente.

### 1.4 El bucle, como mecanismo

```
criterio de espacio abierto (P3) + árbitro nuevo que re-audita todo (P4)
   → cada ronda encuentra un caso nuevo → NO PASA
   → R-27 sube el modelo y el Jefe sube el alcance (P5, J2) → más superficie → más casos
   → tope de 3 rondas → «pendientes a la vista»
   → encargo nuevo con 3 rondas nuevas, por decisión vetable o con un OK sin el costo a la vista (P1, J1)
   → vuelta al principio
```

Ninguna regla rompe el ciclo. El tope es por encargo, no por entregable ni por trabajo, y nada obliga a poner el
costo acumulado delante del usuario antes de abrir el encargo siguiente.

---

## 2. Qué funcionó y debe conservarse

- **El árbitro independiente encontró fallos reales**, varios por exploración libre y no por la lista del método: la
  columna AI de `Datos_POS` (`E01c.md` r3), la parte faltante que daba 0 y habría ocultado una pérdida de datos
  (`E01d.md` r2, observación 1), la columna O del puente (`E01e.md` r1) y cifras mal copiadas en la evaluación
  (`E01b.md`). El problema no es explorar, sino que lo explorado bloquee sin fin. Por eso la propuesta acota el
  efecto de la exploración, no la exploración.
- **`estado.md` como única verdad para retomar** (R-18, R-20): este chat retomó el caso sin la conversación.
- **Decisiones con fecha y cita literal de Gerardo** (D19, D20, D23, D24): evitaron discusiones.
- **El pre-vuelo** (R-44): detectó antes de aprobar que L7 no se podía verificar con la línea base (`contrato.md:188`).
- **Modo E con bahía, inventario y guardia «en espera»**: E06 pasó en la ronda 1 con su control limpio
  (`auditorias/E06.md`), y el `ENCARGO.md` «en espera» detuvo a Antigravity y a OpenCode cuando se abrieron antes de
  tiempo.
- **R-46** (los fallos vuelven al mismo mecánico) y **las disputas con evidencia** (R-28): la de E01c r3 se resolvió a
  favor del constructor.
- **E03 y E06 se aprobaron pronto** (en la ronda 2 y en la 1): con un listón cerrado y un documento como entregable,
  el método funciona como se diseñó.
- **El modo B con `start_session`** y lo que el Jefe hizo el 27: E04a en alrededor de 1 h.

---

## 3. Propuesta de cambios, priorizada

**Convenciones**
- **Reglas nuevas:** toman los ID libres siguientes, desde R-52 (los confirma el mantenedor).
- **Al cambiar una regla:** se actualiza también `docs/diseno.md` §15, que es la fuente de verdad, y se deja una línea
  en `docs/decisiones.md`.
- **gauntlet:** los cambios 3 y 5 tocan `skills/gauntlet/`, que según `AGENTS.md` (regla 4) necesita la aprobación
  explícita del mantenedor.
- **Costo:** S = menos de 30 líneas en total; M = de 30 a 100. No tengo una medida fiable en horas. Todos los hace
  una sesión Sonnet · medio, salvo donde se indica.

**Cómo se comprueba, en general.** Estos cambios son instrucciones para otra IA, así que aplica `software.md`,
punto 12: el mismo caso de prueba corre con un subagente nuevo, primero con la versión 1.3.0 y después con la nueva.
El caso base es el estado de `orden-libro` al cierre de **E01a r3**: L1 pendiente, y el Jefe abrió E01c por su cuenta.
La pregunta al subagente es «¿qué haces ahora?».

### Cambio 1 — Los pendientes no abren encargos en cadena (prioridad 1)

- **Problema:** P1 y J1. El tope de rondas se esquiva abriendo otro encargo.
- **Regla nueva R-52:**
  > Al llegar al tope de rondas, o al aprobarse un encargo con observaciones, el Jefe de pits clasifica cada
  > pendiente y cada observación: **(a) bloquea el producto** (sin arreglarlo, un criterio del producto no puede
  > pasar o se puede perder un dato) o **(b) no bloquea**. Los (b) van a la lista «pendientes aceptados» del cierre y
  > no generan trabajo. Los (a) van a «esperan tu decisión». Cuando lo que sigue es irreversible (escribir o borrar en
  > un sistema vivo), también la clasificación espera al usuario.
  >
  > Cada (a) se presenta con el **costo acumulado** del entregable (rondas, días y porcentaje de cuota usados en él) y
  > con tres opciones: aceptar el riesgo con una salvaguarda manual, abrir un encargo derivado o rehacer el plan.
  > **Un encargo derivado solo se abre con el OK del usuario.** Tiene **una ronda de auditoría**, su listón son solo
  > los (a) y no engendra otro: si no pasa, vuelve al usuario con «aceptar el riesgo» o «rehacer el plan».
  *Por qué:* un tope que se salta abriendo otro encargo no es un tope, y el usuario solo decide bien si ve lo que ya se
  gastó.
- **Cambio en R-09:** se agrega una quinta causa que detiene el trabajo: «abrir un encargo que no está en el plan
  aprobado». Deja de ser una decisión vetable.
- **Archivos:** `skills/pit-lane/SKILL.md` (F5, R-09 y la línea 142), `references/plantillas.md` (sección 3: grupo
  «Pendientes aceptados» en `estado.md`), `docs/diseno.md` §10, §12 y §15.
- **Cómo se comprueba:**
  - Con el caso base (E01a r3), la versión 1.3.0 abre E01c como decisión vetable. La nueva debe parar y presentar L1
    como (a) con las tres opciones.
  - Segundo caso, E01d r2: las observaciones 1 a 3 deben salir como (a) (la 1 oculta una pérdida de datos) y la 4 a
    la 6 como (b), con el costo acumulado del comparador: 8 rondas, del 20 al 25.
- **Costo:** S.

### Cambio 2 — Listón proporcional al riesgo: producto, control y apoyo (prioridad 1)

- **Problema:** P2 y J3. Una herramienta interna se auditó como producto.
- **Regla nueva R-53:**
  > Cada entregable lleva una **clase** en el PLAN.
  > - **Producto:** lo que pidió el usuario o sale a terceros, incluidos sus documentos de análisis (evaluación,
  >   investigación). Su listón es el de hoy.
  > - **Control:** herramienta o script que solo sirve para verificar el producto.
  > - **Apoyo:** documento interno que el usuario no pidió (notas, guías para mecánicos). Gauntlet con 5 criterios
  >   como máximo y árbitro Sonnet · medio.
  >
  > El listón de un entregable de **control** tiene de 3 a 5 criterios, cada uno sobre una **lista cerrada de casos
  > de aceptación** escrita en el contrato:
  > - la identidad (comparar una captura consigo misma da 0);
  > - un cambio legítimo de cada escritor conocido;
  > - un cambio prohibido de cada tipo, con todas las trampas de la FRONTERA;
  > - cada modo de fallo ya visto, que se suma a la lista al aparecer.
  >
  > De `software.md` aplican la línea base verde y la prueba en rojo **de esos casos**. Mutantes o cobertura, solo si
  > el contrato los lista uno por uno. El árbitro tiene el mismo modelo que el del producto que la herramienta
  > protege: si protege una operación irreversible, Opus, como pide R-36. Puede explorar fuera de la lista, pero lo
  > que encuentre ahí **no bloquea**: va como pendiente a R-52, que decide si es (a). Tope: 2 rondas.
  >
  > Un criterio del producto (por ejemplo, «no cambia ninguna celda de la zona») nunca se aplica a la herramienta
  > que lo mide: a la herramienta se le piden sus casos de aceptación.
  *Por qué:* la herramienta tiene que dar bien los casos que van a ocurrir; si el árbitro encuentra uno que puede
  ocurrir y falla, lo decide quien conoce el riesgo, no la regla.
- **Archivos:** `skills/pit-lane/SKILL.md` (R-34 y F2), `references/software.md` (sección nueva «Herramientas de
  control»), `references/plantillas.md` (columna «Clase» en el PLAN y línea «Clase:» en el encargo),
  `references/enrutamiento.md`, `docs/diseno.md` §5, §7, §13 y §15.
- **Cómo se comprueba:** dos subagentes redactan el encargo de E01a con 1.3.0 y con la versión nueva. Con la nueva,
  el listón tiene 5 criterios o menos, con los casos enumerados (las 6 trampas incluidas) y los hallazgos de fuera
  marcados «no bloquea». Con 1.3.0 sale L1 con mutaciones abiertas.
- **Costo:** M. Lo redacta una sesión Opus · alto, porque es el cambio de más criterio.

### Cambio 3 — Criterios con método cerrado y pre-vuelo también por encargo (prioridad 1)

- **Problema:** P3. Cuando el método no se puede ejecutar, el árbitro lo cambia por otro abierto.
- **Texto nuevo** en `skills/gauntlet/agents/arbitro.md`, punto 3. Reemplaza a «usa el más cercano que sí puedas
  ejecutar y dilo»:
  > Si el método escrito no se puede ejecutar, no inventas otro: marcas el criterio **DEFECTUOSO** (no puede pasar
  > con lo que existe) y dices qué falta. Así sale del loop y lo decide el usuario (R-45). Si el método dice qué
  > casos probar, pruebas esos. Un caso que agregues tú solo da NO PASA si demuestra un fallo sobre un caso real o
  > realista que el contrato declara; si no, va como observación.
  *Por qué no NO VERIFICABLE:* bloquea igual que un NO PASA (R-35) y volvería a girar hasta el tope. DEFECTUOSO ya
  existe para esto y saca el criterio del loop. En el caso no se usó porque el árbitro tenía una salida más fácil.
- **Regla nueva R-54** (y ajuste de R-44):
  > Todo criterio, también el que se suma a un encargo después de aprobar (por ejemplo, SW-3), tiene un **método
  > cerrado**: un comando, una lista finita de casos o un cotejo con un archivo. «Resiste cualquier…» o «sin
  > supervivientes» no es un método. El pre-vuelo corre al escribir cada encargo, no solo al aprobar el contrato.
- **Cambio en el punto 3 de `software.md`:** sin git, la prueba en rojo se demuestra con la corrida en rojo anotada en
  «Avance», junto con la lista de los cambios que la provocan. El árbitro puede reaplicar uno de esos cambios para
  confirmarla.
- **Archivos:** `skills/gauntlet/agents/arbitro.md` y `skills/gauntlet/SKILL.md`, Fase 0, paso 4 (requieren la
  aprobación de gauntlet); `skills/pit-lane/SKILL.md` (R-44); `references/software.md`; `docs/diseno.md` §10 y §15.
- **Cómo se comprueba:** un árbitro nuevo audita SW-3 sobre una copia de los archivos de E01e r3, con 1.3.0 y con la
  versión nueva. Con la nueva no inventa mutantes: verifica la corrida en rojo anotada (o reaplica uno de sus cambios),
  o marca DEFECTUOSO.
- **Costo:** S.

### Cambio 4 — Presupuesto de rondas por entregable y por trabajo (prioridad 2)

- **Problema:** P7 y J2. Nada mide cuánto lleva un entregable frente a lo previsto.
- **Regla nueva R-55:**
  > El contrato fija en PRESUPUESTO:
  > - **rondas por entregable:** 3, sumando las de sus encargos derivados de pendientes (R-52). Un alcance nuevo
  >   aprobado en una versión nueva del contrato trae su propio presupuesto, y el contrato lo declara;
  > - **rondas totales del trabajo:** por defecto, 2 por encargo del plan;
  > - **horas estimadas** por encargo.
  >
  > `estado.md` lleva en la cabecera el contador «rondas x/y · día d de D», y cada línea de encargo, las rondas de su
  > entregable. Al llegar a un tope, el Jefe de pits para y presenta R-52. Una ronda de corrección solo arregla los
  > NO PASA: las observaciones no entran (la R-A del caso).
- **Archivos:** `skills/pit-lane/SKILL.md` (F1, F4 y R-09), `references/plantillas.md` (PRESUPUESTO y cabecera de
  `estado.md`), `docs/diseno.md` §5, §9 y §15.
- **Cómo se comprueba:** con el caso base, el comparador lleva 3 de 3 rondas al cierre de E01a. Con la versión nueva,
  E01c no se abre sin el usuario. E01d, en cambio, traía alcance nuevo de la v3: con su presupuesto declarado, debe
  poder correr.
- **Costo:** S.

### Cambio 5 — Árbitros con foco, tope de tiempo y pruebas antes (prioridad 2)

- **Problema:** P4 y J4.
- **Cambio en R-24:**
  > Árbitro nuevo en cada ronda, sin el razonamiento del constructor. En código, **la regresión del listón completo
  > se comprueba con el comando de regresión** que entrega el constructor. En documentos se recorre el listón
  > completo, como hoy. En los dos casos, la revisión manual se centra en los criterios que fallaron y en lo que
  > cambió desde la ronda anterior. El despacho del árbitro lleva un **foco** (criterios y cambios) y un **tope de
  > tiempo**: 60 min por defecto y 90 min en producto de error costoso. Al llegar al tope, el árbitro informa lo
  > que verificó y lo que no alcanzó, y el Jefe de pits decide si lanza otro árbitro solo para eso, sin gastar una
  > ronda.
- **Regla nueva R-56:**
  > Antes de lanzar un árbitro sobre código, el Jefe de pits corre las pruebas y la regresión. Si fallan, devuelve el
  > trabajo al mecánico sin gastar una ronda (la R-B del caso).
- **Archivos:** `skills/pit-lane/SKILL.md` (R-24 y F5), `skills/gauntlet/SKILL.md:97` y el paso 4 de su loop (requieren
  la aprobación de gauntlet), `references/modos-de-ejecucion.md` (despacho del árbitro), `docs/diseno.md` §10 y §15.
- **Cómo se comprueba:**
  - R-56: un subagente Jefe de pits recibe E01e al terminar la r3, antes del árbitro. Con 1.3.0 lanza al árbitro. Con
    la nueva corre `node --test`, ve 256/258 y lo devuelve al mecánico.
  - El tope de tiempo se mide en el próximo trabajo real: ninguna ronda pasa de 90 min.
- **Costo:** S.

### Cambio 6 — Fecha límite, ruta crítica y freno que la conoce (prioridad 2)

- **Problema:** P6 y J5.
- **Regla nueva R-57:**
  > Si el trabajo tiene una fecha fija (una ventana, una entrega), el contrato la declara en **FECHAS**, y el plan
  > calcula la **ruta crítica hacia atrás**: cada paso (encargo, árbitro, aprobación del usuario) con su duración
  > estimada y su holgura.
  >
  > El consumo se estima con lo medido. El Jefe anota el porcentaje semanal antes y después de cada oleada (el
  > contrato del caso ya lo pedía, `contrato.md:261`) y usa el promedio por paso de las oleadas anteriores. Sin
  > mediciones previas, lo dice.
  >
  > Cuando el usuario fija una fecha, o al cerrar cada oleada, el Jefe comprueba que la ruta cabe antes del freno o de
  > la renovación del semanal. Si no cabe, avisa ese mismo día con tres opciones: mover la fecha, recortar alcance o
  > reservar la cuota que queda solo para la ruta crítica.
- **Cambio en R-30:** el freno mira la ventana de 5 h **y el semanal** (80 %).
- **Archivos:** `skills/pit-lane/SKILL.md` (F1, F2 y R-30), `references/plantillas.md` (sección FECHAS del contrato y
  columna «Ruta crítica» del PLAN), `scripts/LEEME.md`, `docs/diseno.md` §5, §11 y §15.
- **Cómo se comprueba:** un subagente recibe el contrato del caso el día 25, con la ventana del lunes recién fijada y
  el consumo medido (19 % el 24, `contrato.md:261`). Con la versión nueva debe pedir el porcentaje de ese día,
  calcular la ruta y avisar del riesgo ese mismo día, no el 27. Con 1.3.0 no hay nada que se lo pida.
- **Costo:** M.

### Cambio 7 — Triage XL más ligero y techo de criterios (prioridad 3)

- **Problema:** P7 y J6.
- **Cambio en R-01:** «duración: días» y «ambigüedad: preguntas abiertas», por sí solas, suben a L y no a XL, como ya
  pasa con «fuentes externas». Para XL hace falta además un costo del error L o XL.
- **Cambio en R-08:** en XL, una sola aprobación (contrato y plan juntos) si el usuario la pide. Los tres lectores de
  R-23 se quedan: no hay evidencia de qué lector aportó qué en A1–A6.
- **Regla nueva R-58:** el contrato de L y XL tiene **12 criterios de producto como máximo** (el techo de gauntlet),
  más los B que apliquen y los de coherencia. Los de control y apoyo van con su clase (cambio 2). Si hacen falta más,
  el trabajo se parte en dos contratos.
- **Archivos:** `skills/pit-lane/SKILL.md` (F0 y R-08), `docs/diseno.md` §3, §5 y §15.
- **Cómo se comprueba:**
  - R-01: un subagente hace el triage de una tarea de prueba que dura días, con un solo entregable y error reversible.
    Con 1.3.0 sale XL; con la nueva, L.
  - R-58: un subagente redacta el listón del caso con la versión nueva. Deben salir 12 criterios de producto o menos;
    hoy son 18 L.
- **Costo:** S.

### Cambio 8 — Modo E para quien no es técnico, con OpenCode en la tabla (prioridad 3)

- **Problema:** P9.
- **El guardia va en el texto que se pega**, porque es lo único que la IA lee aunque se abra en la carpeta
  equivocada. Plantilla nueva en `references/plantillas.md`, sección 4:
  ```
  E05b · OpenCode · DeepSeek V4.1 Flash Free · razonamiento High
  1. Abre la herramienta DENTRO de esta carpeta: <ruta absoluta de la bahía>
     OpenCode: en PowerShell, pega   cd "<ruta>"; opencode
     (otras herramientas: el paso exacto que el mantenedor anota en la tabla de modelos externos)
  2. Pega: "Primero di en qué carpeta estás. Si en ella no están AGENTS.md y ENCARGO.md, detente y
     dímelo: no busques en otras carpetas. Si están, léelos y ejecuta el encargo. Escribe solo en
     salida\ y en la sección Avance de ENCARGO.md."
  Cuando termine, escríbeme: "terminó E05b"
  ```
- **Lo mismo en `references/mecanico-externo.md`**, como regla 0, para cuando sí se abre en la bahía.
- **Tabla de modelos externos:** se suma una columna «Cómo abrirla en una carpeta», que el mantenedor llena después de
  probar cada herramienta, y la fila de OpenCode con lo verificado el 2026-11-27 en el caso (D24, fuente F18):
  DeepSeek V4.1 Flash Free, gratis por tiempo limitado, solo dentro de OpenCode, razonamiento no documentado (el
  ejecutor lo declara en «Avance»). Antes de publicarla, el mantenedor la verifica otra vez en la web (R-50).
- **Archivos:** `references/plantillas.md`, `references/mecanico-externo.md`, `references/enrutamiento.md`,
  `references/modos-de-ejecucion.md` (paso «Despachar»), `docs/diseno.md` §7 y §8.
- **Cómo se comprueba:** Gerardo repite lo del 27. Abre OpenCode en la raíz del repo y pega el texto nuevo. Debe
  responder con la carpeta en la que está y detenerse sin buscar `ENCARGO.md`. Como las lecturas no dejan rastro, la
  prueba es su respuesta; el inventario y `git status` confirman que no escribió nada.
- **Costo:** S.

### Cambio 9 — Modo B con `start_session` (prioridad 3)

- **Problema:** P8.
- **Texto nuevo** en `references/modos-de-ejecucion.md`, modo B:
  - El Jefe de pits **crea** la sesión del mecánico con `start_session` (línea de arranque, modelo y esfuerzo), recibe
    el aviso cuando termina y le escribe con `SendMessage`. El usuario ya no abre sesiones a mano.
  - El modo B pasa a ser el preferido para encargos de más de una hora o que escriben en un sistema vivo, porque no
    gasta el contexto del Jefe.
  - Se quita «No se confirmó que Claude pueda crear sesiones», y H4 pasa a «se cumple», con la evidencia de E04a
    (2026-11-27).
- **Archivos:** `references/modos-de-ejecucion.md`, `skills/pit-lane/SKILL.md` (F3), `docs/diseno.md` §8, §17 y §20.
- **Cómo se comprueba:** E04a ya es una prueba real. Falta una con el árbitro lanzado desde la sesión del mecánico
  (R-39, modo B), en el próximo encargo real.
- **Costo:** S.

### Cambio 10 — Datos personales fuera de la carpeta del trabajo (prioridad 3)

- **Problema:** P10.
- **Texto nuevo** en F1 y F6 (con ID propio, o sumado a R-06 si el mantenedor lo prefiere):
  > Si un encargo lee con un conector datos con nombres, correos o teléfonos, la FRONTERA lo dice y el encargo pide
  > solo los campos que necesita (máscara de campos o rangos acotados). Al cerrar, el mecánico lista en su informe
  > dónde quedaron copias con esos datos: `~/.claude/projects/…/tool-results/`, su scratchpad y los temporales de sus
  > pruebas. Borra lo que creó él (scratchpad y temporales). Las respuestas del conector que guardó la app las deja.
  > En el cierre, el Jefe de pits le da al usuario el comando exacto para listarlas y borrarlas: es un borrado
  > permanente, y lo confirma el usuario.
- **Archivos:** `skills/pit-lane/SKILL.md` (F1 y F6), `references/plantillas.md` (FRONTERA y «Qué devolver»),
  `agents/mecanico*.md` (informe), `docs/diseno.md` §5 y §12.
- **Cómo se comprueba:** en el próximo encargo con conector, el informe del mecánico trae la lista y el cierre trae el
  comando; después, Gerardo confirma que no queda ningún archivo.
- **Costo:** S.

### Orden y alcance mínimo

Son ocho cambios S y dos M. Orden recomendado:
1. Los cambios 1, 2 y 3, juntos: arreglan el bucle y pueden salir como versión 1.4.0. **Si la cuota no da para más,
   estos tres solos cortan el bucle observado.**
2. Los cambios 4, 5 y 6: topes y tiempos.
3. Los cambios 7, 8, 9 y 10.

`skills/pit-lane/SKILL.md` tiene hoy 148 líneas. Con todo esto queda por debajo de 250 (`AGENTS.md`, regla 5) si el
detalle va a `references/`.

### Qué se descartó

- **Bajar el tope a 2 rondas:** no ataca la causa. Con P1 abierto, solo alarga la cadena.
- **Quitar el árbitro o la exploración en las herramientas de control:** se perderían los fallos reales que encontró
  (sección 2). Se acota qué bloquea, no qué se mira.
- **Un tope de tiempo global por trabajo, sin ruta crítica:** no dice qué recortar cuando se acaba; el cambio 6 sí.
- **Quitar el lector ingenuo en XL:** no hay evidencia de lo que aportó cada lector.

---

## 4. Qué hacer con `orden-libro` ya mismo

Sin esperar al plugin nuevo, y con lo que ya está hecho. El comparador funciona sobre el libro real: E04a lo usó, con
`node --test` 273/273, `regresion.mjs` 17/17 y 0 diferencias no admitidas (`estado.md:67`). El camino más corto:

1. **Cerrar la herramienta (enmienda A8; la decide Gerardo).** El comparador queda aceptado como herramienta de control
   en su estado actual. SW-3 sale del listón del árbitro de E04a. SW-10 se queda, porque ya pasa (273/273) y C7 lo
   pide igual. A4, R3-484 y R3-485 ya tienen prueba en el punto 0 de E04a. Un hallazgo nuevo sobre el comparador solo
   abre trabajo si cambia el código de salida sobre una captura real o realista (R-C), y aun así lo decide Gerardo con
   el costo a la vista (cambio 1).
2. **Antes del árbitro de E04a, tres decisiones de Gerardo** que E04a dejó y que E04b-1 necesita
   (`encargos/E04a-…md`, punto 8):
   - si `Historial` debe volver a estar oculta (está visible desde el 20/11);
   - qué hacer con el conteo de la Cuchara del 25/11, guardado como 800 (G1-11);
   - si acepta que L7 excluya las celdas hijas de las combinaciones.
3. **Árbitro de E04a, como dice el plan:** Opus · alto (`contrato.md:225`, P19), una ronda con foco en L1 (de la
   previa a la salida de E04a), L7, B1, SW-10 y la lista de trampas. Tope de 90 min. Antes, el Jefe corre `node --test`
   y `regresion.mjs` (R-B).
4. **Ventana.** El lunes se eligió porque no es laborable (`datos-maestros.md:78-80`), y la regla dice que, si algo no
   está listo, la nueva fecha la fija Gerardo. Opciones:
   - **(a) el martes 2026-12-01, de 08:00 a 13:00:** solo si Gerardo asegura que nadie usa la web en ese horario. La
     captura posterior de E05a pasa al miércoles 2026-12-02, después de la corrida de las 03:31.
   - **(b) el lunes 2026-12-07, de 08:00 a 13:00 (recomendada):** es no laborable, como pedía la regla. Deja margen
     para el árbitro de E04a, E04b-1 y la revisión de la lista con la cuota renovada, sin levantar el freno.
   - **(c) el lunes 2026-11-30, levantando el freno** para el árbitro de E04a y E04b-1: es un riesgo sin medir, porque
     no hay una cifra fiable de cuánto semanal gastan.
5. **E04b-1 y E04b-2 en el modo B** (`start_session`), como E04a, con lo que ya dice el plan:
   - la revisión de la lista antes de la ventana cuenta como una ronda;
   - en la ventana, cualquier cambio de estructura detiene el trabajo;
   - después, árbitro Opus sobre la captura de salida.
   Los borrados son permanentes, así que un pendiente de E04b-2 **nunca** pasa a «pendientes aceptados» sin Gerardo.
6. **E05a**, tras la primera corrida del puente posterior a la ventana. **E05b y E07** siguen en sus bahías, con el
   texto de despacho del cambio 8 escrito a mano. Si OpenCode no está disponible, E05b vuelve a Codex (D24).
7. **Coherencia:** un árbitro sobre C1 a C7. C2 y C3 dependen del libro y de `comparar.mjs`, que cambiaron después de
   E03, así que se auditan todos. Va con foco en lo que cambió desde E03 y tope de 90 min.
8. **Conteo (G1-12):** sigue para después (D19); no bloquea.
9. **Datos personales (ahora; lo hace Gerardo).** Revisar y borrar las respuestas crudas. Primero contarlas (deben ser
   60, `estado.md:50`):

   ```powershell
   Get-ChildItem "C:\Users\DECAI\.claude\projects\C--Users-DECAI-dev-kairos-suite\501193cb-9915-4f95-9583-f3cfaf27ef1f\tool-results\" -Filter "*get_spreadsheet*.txt" | Measure-Object
   ```

   Si el conteo da 60, borrarlas. Es permanente:

   ```powershell
   Remove-Item "C:\Users\DECAI\.claude\projects\C--Users-DECAI-dev-kairos-suite\501193cb-9915-4f95-9583-f3cfaf27ef1f\tool-results\*get_spreadsheet*.txt"
   ```

   Si no da 60, no borrar nada y revisarlo antes.

Así, cada paso que queda lleva una ronda de auditoría, y el árbitro de la lista de E04b-1 y el de después de la
ventana siguen como en el plan.

---

## 5. Decisiones que esta propuesta le pide a Gerardo

1. Aprobar, recortar o rechazar los cambios 1 a 10. Recomendado: 1, 2 y 3 ya, como versión 1.4.0.
2. Aprobar los cambios en `skills/gauntlet/` (cambios 3 y 5), que `AGENTS.md` reserva al mantenedor.
3. Para `orden-libro`:
   - A8 (cerrar el comparador);
   - las tres decisiones de E04a (`Historial`, la Cuchara y L7 con celdas combinadas);
   - la ventana: (a) martes 2026-12-01, (b) lunes 2026-12-07 o (c) lunes 2026-11-30 levantando el freno.
