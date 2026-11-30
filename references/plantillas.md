# Plantillas de Pit Lane

Contrato, encargo, `estado.md`, despacho externo e instrucciones del proyecto (modo C). El resumen de auditoría y la bitácora no se repiten aquí: se usan las de `skills/gauntlet/references/plantillas.md` (secciones 2 y 3).

Estructura de carpetas de un trabajo L o XL. La carpeta del trabajo es la que indique el usuario o, si no indica ninguna, el directorio de trabajo de la sesión; `entrada/` y `entregables/` son la organización sugerida y el contrato puede fijar otras rutas:

```
<carpeta del trabajo>/
├── entrada/
├── entregables/
└── pit-lane/
    ├── contrato.md
    ├── datos-maestros.md
    ├── estado.md             ← una línea por encargo; solo la escribe el Jefe de pits
    ├── encargos/E01-….md
    ├── bahias/E03-codex/     ← solo modo E: AGENTS.md · ENCARGO.md · entrada/ · salida/ (R-48)
    └── auditorias/           ← E01.md, E02.md… (una por encargo: la lleva el Jefe de pits en modos A y E y el mecánico en modo B) y coherencia.md (el Jefe de pits)
```

---

## 1. Contrato — `pit-lane/contrato.md`

Es el contrato de gauntlet completo, con ocho añadidos (marcados con ✚). Antes de aprobar, el usuario lee INSTRUCCIONES ORIGINALES y el LISTÓN: es su único veto. Lo aprueba el usuario; al aprobarse, el listón queda congelado y solo el usuario lo cambia (R-05). En M, L y XL nada se construye sin contrato aprobado (R-03). Una aprobación por tarea; dos en XL, salvo que el usuario pida una (R-08).

```markdown
# Contrato — [trabajo] — tamaño [M | L | XL]
Aprobado: AAAA-MM-DD   ← lo escribe el Jefe de pits cuando el usuario aprueba
## TAREA            qué, para quién, qué debe incluir
## INSTRUCCIONES ORIGINALES ✚  el pedido del usuario, literal y numerado (P1, P2…), sin resumir
## FRONTERA ✚       qué no se toca y qué no se debe hacer; si un conector trae datos personales,
                    qué campos se piden y cuáles no (R-59)
## FECHAS ✚         solo si hay fecha fija (ventana, entrega): la fecha y la ruta crítica hacia atrás,
                    cada paso con duración estimada, holgura y consumo estimado (R-57)
## MÉTODO           fuentes (rutas), perfil de cada entregable (references/perfiles.md, R-63), skills que
                    se usan, modo, modelo y esfuerzo del árbitro, rondas máx. 3 (2 en control, R-53);
                    árbitro doble solo si se pide (XL y error difícil de revertir, R-24)
## LISTÓN           ID | se exige (PASA / NO PASA) | método cerrado | evidencia esperada
                    (método cerrado: comando, lista finita de casos o cotejo con un archivo, R-54;
                    si un dato externo lo permite, el método coteja contra él antes que contra lo que
                    el propio entregable afirma; en L y XL, 12 criterios de producto como máximo, R-58)
                    + criterios de partida del perfil de cada entregable, ajustados al pedido (R-63)
                    + listón base B1…B6 que aplique
                    + casos de aceptación de cada entregable de control (R-53)
                    + completitud ✚: cada punto P1, P2… aparece en el entregable, o su ausencia es una
                      decisión anotada y vetable; corregir un criterio no elimina contenido pedido
                      (lo no verificable se marca pendiente, no se borra)
                    + pasabilidad con pre-vuelo (gauntlet, Fase 0 paso 4; R-44): el método de cada criterio
                      se ejecuta una vez con las herramientas del árbitro; línea "Pre-vuelo: L1 ✔ · L2 ✘ → …";
                      un ✘ cambia de método o pasa a revisión humana antes de pedir la aprobación
                    + criterios de revisión humana (el árbitro no bloquea por ellos)
                    + fuentes externas: cada página web guardada en entrada/fuentes/ con su índice
                      LEEME.md (URL y fecha de consulta), o la lista de Drive del conector; el árbitro
                      coteja contra la copia; sin copia ni comprobación ejecutable, NO VERIFICABLE (R-35, R-42)
                    + criterios de coherencia entre entregables (solo L y XL) ✚
## ENTREGABLE       archivos, formato, restricciones
## DATOS MAESTROS ✚ ruta del archivo único con cifras, fechas, nombres y precios compartidos
## PLAN ✚           solo L y XL: tabla de encargos (ver sección 2) con clase (producto | control | apoyo,
                    R-53), modelo, esfuerzo y "Delegable" (sí, con la herramienta sugerida | no, con el
                    motivo, R-60); con FECHAS, columna "Ruta crítica" (R-57)
## PRESUPUESTO ✚    por oleada: Claude máx. 2 · externos máx. 2 (1 por herramienta) · total 4 · freno de gasto
                    (5 h y semanal, R-30) · rondas por entregable: 3 (2 en control) · rondas totales del
                    trabajo · horas estimadas por encargo (R-55)
## Decisiones tomadas (vétalas si no te sirven)
```

Reglas que el contrato hace cumplir:
- **TAREA y ambigüedades.** Ambigüedad crítica: hasta 4 preguntas con opción recomendada. Ambigüedad menor: se decide y se anota en "Decisiones tomadas" (R-04).
- **FRONTERA.** El contrato declara qué no se toca ni se debe hacer (R-06).
- **LISTÓN.** Cada criterio es binario, con método y evidencia esperada (R-05).
- **DATOS MAESTROS.** Lo compartido vive en `datos-maestros.md`; los encargos lo citan, no lo copian (R-07).
- **LISTÓN de coherencia (L y XL).** Un criterio por cada dato maestro que aparece en más de un entregable (R-29).
- **Criterios de revisión humana.** Un NO VERIFICABLE bloquea igual que un NO PASA, salvo que el contrato lo marque aquí como revisión humana (R-35).
- **Pre-vuelo.** El método de cada criterio se ejecuta una vez antes de pedir la aprobación; un ✘ cambia de método o pasa a revisión humana (R-44).
- **Fuentes web.** Cada página que se use como fuente se guarda como archivo en `entrada/fuentes/`, con su índice, y el árbitro coteja contra esa copia (R-42).
- **PRESUPUESTO.** Por oleada, hasta 2 mecánicos Claude y hasta 2 externos (1 por herramienta), 4 en total; expertos solo en Claude (R-14). Rondas por entregable y totales, y horas por encargo; al llegar a un tope, el Jefe de pits para y presenta R-52 (R-55).
- **Método cerrado y techo.** Ningún criterio de espacio abierto ("resiste cualquier…"); en L y XL, 12 criterios de producto como máximo (R-54, R-58).
- **Conciliar antes que afirmar.** Si el criterio se puede cotejar con un dato externo (el total de la fuente, un conteo del archivo de origen, la copia guardada de una página), ese es su método; comprobar lo que el propio entregable dice de sí mismo es el último recurso (R-54).
- **Perfil.** Cada entregable toma de `references/perfiles.md` las skills, los criterios de partida y la verificación de su tipo; los criterios se ajustan al pedido y pasan el pre-vuelo como cualquier otro (R-63).
- **Delegable.** En el PLAN, cada encargo dice si se puede delegar a una IA externa y por qué. Al pedir la aprobación, el Jefe de pits pregunta una sola vez cuáles delega el usuario (R-60).
- **Clase.** Cada entregable es producto, control o apoyo, con el listón de su clase (R-53).
- **FECHAS.** Con fecha fija, ruta crítica hacia atrás y aviso el mismo día si no cabe antes del freno (R-57).

---

## 2. Encargo — `pit-lane/encargos/E01-nombre.md`

Un archivo por encargo, con esta plantilla (R-10). Junta en un solo archivo lo que el mecánico necesita para trabajar sin la conversación: qué hacer, con qué, dónde puede escribir, contra qué se audita y por dónde va.

```markdown
# E01 — [nombre]
Estado: pendiente | en curso | en auditoría | terminado | espera decisión
Ejecutor: claude | codex | antigravity | opencode
Delegable: sí — <herramienta sugerida> | no — <motivo>   (R-60; lo decide el usuario al aprobar)
Clase: producto | control | apoyo   (R-53)
Origen: plan | derivado de E0x (R-52: con el OK del usuario, una ronda, solo los pendientes (a))
Presupuesto: rondas usadas por su entregable x/y · horas estimadas (R-55)
Modelo: sonnet · Esfuerzo: medium · Modo: subagente | sesión | bahía
                            (externo: Modelo: GPT-6 Luna · Razonamiento: High · Modo: bahía, R-50)
Árbitro: sonnet · medium   (opus · high si sale a terceros, se proyecta en público o es difícil de revertir;
                            corre siempre en Claude, R-51)
Integra en: <ruta del entregable>   ← solo modo E: dónde copia el Jefe de pits la salida
Depende de: — | E0x
## Objetivo
## Entradas                 rutas (incluye normas y datos-maestros.md; si es código, instrucciones
                            para otra IA o una especificación de software, la ruta absoluta de references/software.md, R-34)
## Superficie de escritura  únicas rutas que puede crear o modificar
                            (en modo B incluye su bitácora: pit-lane/auditorias/E01.md;
                            si busca fuentes en la web, incluye entrada/fuentes/, R-42;
                            en modo E es solo salida\ y la sección Avance, R-48)
## Frontera                 qué no tocar ni decidir
## Listón aplicable         IDs, con su método cerrado (R-54); incluye los IDs B del listón base
                            que apliquen a este entregable; un criterio que se suma aquí pasa
                            el pre-vuelo al escribir el encargo (R-44)
## Decisiones ya tomadas
## Qué devolver             estado (HECHO | HECHO CON DUDAS | BLOQUEADO | FALTA CONTEXTO),
                            auditoría (aprobada en ronda N | con pendientes | pendiente),
                            rutas, decisiones propias, en ≤15 líneas; si leyó datos personales
                            con un conector, dónde quedaron copias (R-59)
## Avance                   [fecha hora] hecho … / sigue …      ← lo escribe el mecánico
## Qué no funcionó y por qué                                     ← lo escribe el mecánico
```

Reglas que el encargo hace cumplir:
- **Modelo y esfuerzo.** Cada encargo y cada despacho los declaran siempre (R-12). Detalle en `references/enrutamiento.md`.
- **Superficie de escritura.** Cada encargo declara la suya; dos encargos corren en paralelo solo si sus superficies no se solapan (R-11).
- **Qué devolver.** El mecánico prueba sobre el archivo real y devuelve uno de los cuatro estados en 15 líneas o menos (R-16).
- **Avance y Qué no funcionó.** El mecánico actualiza "Estado", "Avance" y "Qué no funcionó" en su propio encargo (R-17).
- **Ejecutor externo (modo E).** La copia de la bahía (`ENCARGO.md`) deja "Avance" como última sección y el mecánico externo solo escribe ahí, con su informe final; el Jefe de pits pasa el estado y el "Qué no funcionó" de ese informe al encargo de `pit-lane/encargos/` (R-48, R-51).

### Línea de arranque (todo mecánico)

Todo mecánico arranca con esta línea (R-15):

> Tu encargo está en `<ruta>`. Léelo entero antes de nada y sigue desde donde se quedó.

---

## 3. Estado — `pit-lane/estado.md`

Una línea por encargo. Solo lo escribe el Jefe de pits, y lo hace leyendo los encargos (R-18). Usa cuatro grupos, para que el usuario vea de un vistazo qué le toca: **trabajando**, **esperan tu decisión**, **pendientes aceptados** (R-52) y **terminados** (R-18).

```markdown
# Estado — [trabajo] — actualizado [AAAA-MM-DD hh:mm]
Rondas del trabajo: x/y · día d de D · uso semanal: n % · [fecha fija y holgura, si hay]   (R-55, R-57)

## Trabajando
- E01 — [nombre] — [modelo · esfuerzo] — [en qué va] — rondas de su entregable x/3
- E05 — [nombre] — en cola: espera a E01   ← aún no arranca; sale de aquí cuando termine E01

## Esperan tu decisión
- E02 — [nombre] — [qué se necesita decidir; para un pendiente (a), costo acumulado y las tres opciones de R-52]

## Pendientes aceptados
- E03 — [pendiente (b) o (a) aceptado por el usuario] — [por qué no bloquea]

## Terminados
- E04 — [nombre] — [auditoría: aprobada en ronda N | con pendientes]
```

El documento fija los grupos y "una línea por encargo" (el de "pendientes aceptados" y el contador de la cabecera, desde la v1.4); el encabezado y los campos de cada línea son los de esta plantilla, aceptados tras el piloto (decisión 2026-11-14).

Reglas que usan `estado.md`:
- Tras un corte, el Jefe de pits lee `estado.md` y los encargos antes de confiar en lo que recuerda (R-20).
- Un mecánico bloqueado pasa a "Esperan tu decisión" (R-19). Detalle en `references/modos-de-ejecucion.md`.
- Al tope de rondas, o con un encargo aprobado con observaciones, cada pendiente va a "Esperan tu decisión" (a) o a "Pendientes aceptados" (b) (R-52). El contador de la cabecera dice cuándo se llega a un tope (R-55).

---

## 4. Despacho externo (modo E)

El Jefe de pits le da al usuario un bloque por encargo externo, siempre con este formato (R-49). La misma plantilla sirve para una corrección que vuelve a la bahía.

```
E05 · OpenCode · DeepSeek V4.1 Flash Free · razonamiento: el que declare el ejecutor
1. Abre la herramienta DENTRO de esta carpeta: <ruta absoluta de la bahía>
   <el paso exacto de la columna "Cómo abrirla en una carpeta" de la tabla de modelos externos;
    para OpenCode, en PowerShell:  cd "<ruta absoluta de la bahía>"; opencode>
2. Pega: "Primero di en qué carpeta estás. Si en ella no están AGENTS.md y ENCARGO.md, detente y
   dímelo: no busques en otras carpetas. Si están, léelos y ejecuta el encargo. Escribe solo en
   salida\ y en la sección Avance de ENCARGO.md."
   Si la herramienta ofrece limitar la escritura a la carpeta abierta, actívalo antes de pegar (R-48).
Cuando termine, escríbeme: "terminó E05". Si yo veo antes su "Informe final" en Avance, sigo solo.
```

- La primera línea sale de la línea "Ejecutor:" y "Modelo:" del encargo y de la tabla de modelos externos (`references/enrutamiento.md`, R-50): ID, herramienta y dónde se ejecuta, modelo, razonamiento.
- El paso 1 sale de la columna "Cómo abrirla en una carpeta" de esa tabla. Si la columna está vacía para esa herramienta, el Jefe de pits lo dice y pide al usuario que confirme la carpeta en la respuesta del paso 2 antes de dejarla trabajar.
- **Ofrecer antes de despachar** (R-60). Este bloque solo se da para los encargos que el usuario eligió delegar al aprobar el plan (o el contrato, en M). Si no delegó ninguno, no hay bloque: los encargos siguen en Claude.
- El texto que se pega no cambia entre encargos ni entre rondas: lo que cambia es el `ENCARGO.md` de la bahía. Lleva el guardia de la carpeta porque es lo único que la IA lee aunque la abran en otro sitio (`orden-libro`, 2026-11-27: abierta en la raíz del repo, buscó `ENCARGO.md` por su cuenta).

---

## 5. Instrucciones del proyecto (modo C)

En el modo C (R-61), el Jefe de pits es el coordinador de un proyecto de Projects y los mecánicos son sus hilos. Este texto va en **Project settings > Memory > Project instructions**, que llega a cada hilo nuevo y al coordinador. El límite es de 16 000 caracteres: el texto resume y remite al plugin, no lo copia. El Jefe de pits lo llena con los datos del trabajo y se lo da al usuario para pegarlo.

```markdown
# Pit Lane — [trabajo]
Este proyecto trabaja con el plugin Pit Lane. Carpeta del trabajo: [ruta o repositorio].
Contrato aprobado: pit-lane/contrato.md. Estado: pit-lane/estado.md. Los archivos mandan sobre
la conversación y sobre la memoria del proyecto.

## Coordinador (Jefe de pits)
- Sigue la skill /pit-lane:pit-lane. No construye entregables (R-37).
- Un hilo por encargo; como máximo [2] hilos trabajando a la vez (R-14). Antes de cada oleada,
  propone los hilos y espera el OK del usuario.
- Modelo de cada hilo: el de la línea "Modelo:" de su encargo; si no es el de Project settings,
  lo pide en la tarea del hilo (R-12).

## Cada hilo (mecánico)
- Primera acción: "Tu encargo está en <ruta>. Léelo entero antes de nada y sigue desde donde
  se quedó." (R-15)
- Escribe solo en la superficie de escritura de su encargo (R-11).
- Audita con pit-lane:gauntlet y pit-lane:arbitro, siempre con el prefijo pit-lane: (R-39).
  Nunca con otra skill de auditoría que tenga el mismo nombre sin prefijo.
- Informa en 15 líneas o menos y actualiza Estado, Avance y Qué no funcionó (R-16, R-17).

## Freno (R-30)
- Al 80 % de la ventana de 5 horas o del límite semanal, o si el usuario dice "freno": ningún
  hilo nuevo; cada hilo escribe su avance y se detiene. Si un hilo no puede leer el uso, sigue
  hasta terminar su paso y se detiene; el usuario puede pausar el proyecto entero.

## Normas aprobadas (R-33)
- [una línea por norma que el usuario aprobó en este trabajo]
```

- La memoria del proyecto guarda hechos del trabajo (datos, decisiones). Una norma nueva entra aquí solo después de que el usuario la apruebe (R-33).
- Los hilos que corren en el equipo del usuario no cargan la memoria del proyecto, pero sí estas instrucciones: lo que todos deben saber va aquí.
