# Perfiles por tipo de entregable (R-63)

Un perfil dice, para un tipo de entregable, qué se carga, con qué criterios arranca el listón y cómo se verifica. El Jefe de pits lo nombra en MÉTODO, toma los criterios de partida, los ajusta al pedido y los pasa por el pre-vuelo como cualquier otro (R-44). Origen: sección 5 del diseño (`docs/diseno.md`).

Reglas comunes:
- **Los criterios de partida no son obligatorios.** Se quitan los que no aplican y se ajustan los que sí. Cuentan para el techo de 12 criterios de producto (R-58).
- **Método cerrado** (R-54). Cada criterio de partida ya trae el suyo; si se cambia, sigue siendo un comando, una lista finita de casos o un cotejo con un archivo, y se prefiere el cotejo con un dato externo.
- **La verificación por tipo es de `pit-lane:gauntlet`** (`skills/gauntlet/references/verificacion-por-tipo.md`). Este archivo solo dice qué sección usa cada perfil; no la repite.
- **El listón base B1…B6** se suma siempre, según aplique (`pit-lane:gauntlet`, Fase 0).
- Un entregable que no encaja en ningún perfil se trabaja sin perfil, como hasta la v1.4.

## Tabla de perfiles

| Perfil | Ejemplos | Qué se carga | Verificación (`verificacion-por-tipo.md`) |
|---|---|---|---|
| **Documento** | Informe, guía, procedimiento, carta, estudio | La skill del formato (docx o pdf) y las del usuario para ese tipo de documento | §1 DOCX o §4 PDF; §7 si lleva cifras; §8 si lleva citas textuales; §11 si es material de entrenamiento o un procedimiento |
| **Propuesta** | Propuesta de proyecto, de servicio o de cambio | Como Documento | Como Documento |
| **Presentación** | Diapositivas para proyectar o enviar | La skill de pptx y las del usuario para presentaciones | §2 PPTX; §9 si lleva imágenes o diagramas |
| **Hoja de cálculo** | Modelo con fórmulas, registro, tablero | La skill de xlsx | §3 XLSX y §7 Datos y cifras |
| **Investigación** | Análisis o comparación con fuentes, estado de un tema | Las herramientas de búsqueda de la sesión; las páginas se guardan en `entrada/fuentes/` (R-42) | §7 Datos y cifras; §8 si cita textos |
| **Código o automatización** | Script, macro, aplicación, integración | `references/software.md`, sección 1 (R-34) | §5 Código y scripts |
| **Instrucciones para otra IA** | Skill, prompt, agente | `references/software.md`, "Skills, prompts y agentes" (R-34) | §12 Instrucciones o prompts |
| **Especificación** | Diseño de un sistema antes de construirlo | `references/software.md`, sección 2 (R-34) | La revisión antes de aprobar de esa sección |
| **Herramienta de control** | Comparador, validador, script que solo verifica el producto | `references/software.md`, sección 0 (R-53) | Sus casos de aceptación cerrados |

## Criterios de partida

### Documento

La completitud (cada punto P1, P2… en el entregable) ya va en todo listón (`pit-lane:gauntlet`, Fase 0): no se repite aquí.

| ID | Se exige | Método cerrado |
|---|---|---|
| DOC1 | Cada cifra, fecha y nombre coincide con su fuente o con `datos-maestros.md` | Cotejo uno a uno con la fuente o el archivo de datos maestros |
| DOC2 | La estructura es la que fija el contrato (secciones y orden) | Lista de encabezados del archivo contra la lista del contrato |
| DOC3 | Se ve bien impreso o proyectado: sin texto cortado, tablas partidas sin encabezado ni páginas en blanco | Render a PDF (`verificar_office.py --render`) y revisión página por página |

### Propuesta

Los de Documento, más:

| ID | Se exige | Método cerrado |
|---|---|---|
| PRO1 | El objetivo cabe en dos oraciones sin jerga | Lectura de la sección de objetivo: dos oraciones o menos, sin siglas sin definir |
| PRO2 | Dice cómo se hace hoy y qué límite tiene eso | La sección existe y nombra al menos un límite concreto |
| PRO3 | Dice qué cambia, para quién y qué gana cada parte | Tabla parte interesada → qué cambia → beneficio, con todas las partes del contrato |
| PRO4 | Declara riesgos, costo y plazo, con su fuente o marcados como estimación | Cotejo de cada cifra con su fuente; las que no tienen fuente dicen "estimado" |
| PRO5 | Dice cómo se medirá el éxito | Al menos un indicador con valor actual y valor meta, o marcado pendiente |

### Presentación

| ID | Se exige | Método cerrado |
|---|---|---|
| PRE1 | Una idea por diapositiva, con un título que la dice | Lista de títulos: cada uno es una afirmación, no un tema |
| PRE2 | Ningún texto se sale de su cuadro ni queda tapado | Render a PDF y revisión diapositiva por diapositiva |
| PRE3 | Cifras y nombres coinciden con la fuente o los datos maestros | Cotejo uno a uno |
| PRE4 | Número de diapositivas dentro del rango del contrato | Conteo del archivo |

### Hoja de cálculo

| ID | Se exige | Método cerrado |
|---|---|---|
| HOJ1 | Ninguna celda con error (#REF!, #DIV/0!, #N/A, #VALUE!) | Recálculo de una copia (`verificar_office.py --recalcular`) y búsqueda de errores |
| HOJ2 | Los totales cuadran con la fuente | Cotejo de cada total con el total de la fuente o de los datos maestros |
| HOJ3 | Las entradas están separadas de los cálculos y las fórmulas no tienen valores fijos escondidos | Lista de celdas con fórmula que contienen números escritos a mano: vacía o justificada en el contrato |
| HOJ4 | Funciona con un caso nuevo | Un caso de prueba del contrato, cargado en una copia, da el resultado esperado |

### Investigación

| ID | Se exige | Método cerrado |
|---|---|---|
| INV1 | Cada afirmación de hecho tiene su fuente guardada | Lista de afirmaciones → archivo de `entrada/fuentes/` (R-42) |
| INV2 | Los hechos están separados de las inferencias y de las opiniones | Las inferencias están marcadas como tales; muestra de 10 afirmaciones (o todas, si son menos) |
| INV3 | Cada conclusión declara su nivel de confianza (alto, medio o bajo) y por qué | Lista de conclusiones: todas tienen nivel y motivo |
| INV4 | Las fuentes que se contradicen se señalan, no se esconden | Lista de contradicciones encontradas en las fuentes guardadas: todas aparecen en el entregable |
| INV5 | Cada fuente tiene fecha de consulta | Índice `entrada/fuentes/LEEME.md` |

Los perfiles de código, instrucciones, especificación y herramienta de control toman sus criterios de `references/software.md`.
