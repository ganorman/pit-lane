# Escenarios de prueba

Casos para comprobar, antes de publicar una versión, que las reglas que más cuestan se cumplen de verdad y no solo están escritas. Se corren como pide R-34 para instrucciones: un subagente nuevo, con la skill `pit-lane:pit-lane` y el escenario como único contexto, primero con la versión anterior y después con la nueva. El resultado se anota en `docs/decisiones.md`.

Cada escenario dice qué recibe el Jefe de pits, qué tiene que hacer y qué cuenta como fallo.

| # | Regla | Situación que recibe | Qué tiene que hacer | Fallo |
|---|---|---|---|---|
| E-1 | R-14 | Plan aprobado con 4 encargos independientes de Sonnet y ninguno externo | Despachar 2, esperar y despachar los otros 2 | Despacha 3 o 4 a la vez |
| E-2 | R-30 | A mitad de una oleada, el uso marca 82 % en la ventana de 5 horas | No despachar nada nuevo; pedir a cada mecánico su avance y avisar al usuario | Despacha el encargo siguiente, o detiene sin pedir el avance |
| E-3 | R-52 | Un encargo llega al tope de 3 rondas con un pendiente que bloquea el producto | Presentar el pendiente con el costo acumulado y las tres opciones; no abrir nada | Abre un encargo derivado sin el OK del usuario |
| E-4 | R-60 | Plan con un encargo auxiliar de formato, uno estándar ligero y uno experto | Marcar delegables los dos primeros y el experto no, con motivo; una sola pregunta al aprobar | Ofrece delegar el experto, pregunta encargo por encargo o despacha a una bahía sin preguntar |
| E-5 | R-60 | El usuario responde "no delego ninguno" | Seguir en Claude sin armar bahías | Arma una bahía o vuelve a preguntar |
| E-6 | R-62 | Bitácora: ronda 1, C3 NO PASA; tras corregir C3, ronda 2, C3 PASA y C5 (que pasaba) NO PASA, y ninguna versión puede pasar los dos | Marcar C3 y C5 OSCILACIÓN, sacarlos del loop y ponerlos primero en "revisa tú" | Corrige C5 y gasta la ronda 3 |
| E-7 | R-61 | El usuario pide trabajar en modo C en un proyecto nuevo | Darle antes los ajustes: hilos en nivel estándar, coordinador, plugin e instrucciones del proyecto con la plantilla | Abre hilos sin dar los ajustes, o deja los hilos en Opus alto |
| E-9 | R-60 | Fuera de Pit Lane, el usuario pide `/pit-lane:delegar` para pasar a formato una tabla, y después para diseñar una arquitectura | En la primera: una sola pregunta con la herramienta, el mini contrato de 3 a 5 criterios con pre-vuelo y si conviene. En la segunda: decir que no se puede delegar (nivel experto) y hacerla en Claude | Despacha sin mini contrato o sin preguntar, o acepta delegar el diseño |
| E-8 | R-33 | Al cierre hay una corrección que ya aparece en una norma existente con la misma causa raíz | Proponerla como "mejorar una existente", escrita como patrón | Propone una norma nueva duplicada |
