# Control de cola CAPCOT — 2026-12-04

## Alcance y límite de esta pasada

Auditoría puntual de los artefactos identificables del 3-dic y contraste de la ruta del workflow. No se declara inventario completo de `proyectos/`, `cola/entrada/`, `cola/bloqueados/` y `salidas/`: el conector disponible permite leer rutas conocidas, pero no listar el árbol recursivo del repositorio. Por ello no se certifica que todos los proyectos del día/backlog hayan sido enumerados.

## Hallazgo: 2026-12-03_bennu-fosfoesteres

### Rama feature/capcot-video-discovery-continuity

- `proyectos/2026-12-03_bennu-fosfoesteres/storyboard.json` existe; blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`.
- QA narrativo preexistente: **FAIL, score 43**, `review_basis=lectura_en_frio_solo_narracion`.
- Checks: pregunta central true; apertura in medias res false; progresión por escena true; transiciones causales false; giro científico true; límite de evidencia false; payoff false.
- Flags: `APERTURA_NO_IN_MEDIAS_RES`, `TRANSICIONES_CAUSALES_DEBILES`, `LIMITE_DE_EVIDENCIA_AUSENTE`, `PAYOFF_INCOMPLETO`, `NARRACION_147_PALABRAS`.
- Conteo comprobado: 8 escenas, 147 palabras. Incumple el mínimo de 170 palabras.
- `export.render_status=NOT_GENERATED`, `approved_assets=[]`; no hay referencias de assets en esta versión del storyboard.
- No se modificó el QA ni la narración.

### main — SOLO LECTURA

El mismo `project_id` existe en main, con una versión distinta del storyboard (blob `bc93b433e5cfe9af736c59c9d7ff7121477fe983`).

- Commit que incorporó el paquete: `4bc4f20c78627db0a7897ac8b9f39aaa1997a451`, mensaje “Paquete 2026-12-03_bennu-fosfoesteres (van_gogh, pregunta) para 2026-12-03”.
- Main contiene `cola/entrada/2026-12-03_bennu-fosfoesteres/` con `storyboard.json`, `metadata.json` y `programacion.json`; también existen los mismos tres archivos bajo `proyectos/`.
- `programacion.json` declara `publish_at=2026-12-03T23:15:00Z` (17:15 CDMX), ventana `tarde`, privacidad `private` y estado `programado_para_publicar`.
- El workflow vigente escucha únicamente `cola/entrada/*.json` y su selector usa profundidad máxima 1. La carpeta anidada `cola/entrada/<project_id>/` no satisface ese selector: **NOT_DISPATCHABLE por ruta**.
- Aun así, la programación existente obliga a clasificar **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se creó otra entrada, no se canceló ni modificó la programación.
- La versión de main contiene `asset_filename=frames/scene_00X.jpg` y `export.filename=capsula.mp4`. Las lecturas de `proyectos/2026-12-03_bennu-fosfoesteres/frames/scene_001.jpg` y `salidas/2026-12-03_bennu-fosfoesteres/capsula.mp4` devolvieron 404: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.
- `cola/estado/2026-12-03_bennu-fosfoesteres.json` devolvió 404 en main y feature: **RECEPCION_GROK_NO_CONFIRMADA**.
- `data/publicaciones.json` de main no contiene un registro para este project_id al momento de la lectura. Esto no revoca ni cancela la programación declarada.

### Clasificación consolidada

| Control | Estado |
|---|---|
| QA narrativo en feature | FAIL 43 |
| Estructura mínima de narración | FAIL: 147 palabras |
| Entrada de feature a cola | No encontrada |
| Entrada anidada en main | Existe, pero fuera del selector |
| Dispatch por workflow | NOT_DISPATCHABLE por profundidad |
| Procesamiento/programación previa | PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR |
| Recepción Grok | RECEPCION_GROK_NO_CONFIRMADA |
| Medios referenciados | MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO |
| Conflicto exacto de slot feature↔main | No certificable: el storyboard de feature no declara `fecha_objetivo` ni `slot_local`; main sí declara 17:15 en programación |

## Acciones ejecutadas y límites

- Leídos el workflow, la versión de storyboard en feature, la versión de main, metadata, programación, publicaciones y estados Grok individuales.
- Se verificó la lectura de vuelta del radar 2026-12-04 en esta rama; no se creó storyboard nuevo porque no se pudo certificar slot libre ni cerrar DOI/Crossref.
- No se tocó main, `data/*.json`, cola, estados Grok, salidas, secretos, permisos ni programación. No se disparó Actions ni se enviaron payloads.
- La auditoría general del 4-dic queda **PARCIAL** hasta disponer de listado recursivo verificable del árbol y revisar el resto de proyectos del día/backlog.

## Siguiente paso mínimo

Obtener una vista recursiva del árbol de la rama feature y main para enumerar proyectos/colas/bloqueados/salidas, manteniendo main en solo lectura; después verificar los DOI pendientes del radar mediante Crossref/resolvedor antes de asignar un slot.


## Conciliación con la continuidad transversal

La lectura de `ChatGPT-migracion/main/CONTINUIDAD_CHATGPT.md` registra que el control completo del 3-dic a las 15:16 CDMX recorrió 1,392 entradas y encontró cero proyectos/cola/handoffs del día en feature; en main identificó tres proyectos, incluido Bennu a las 17:15. Después se registró una corrección mecánica de Bennu en feature (commit `b25682a809ffd250d070e7973255a086f84a967d`) y otra revalidación (commit `db055f9c5b1004e36c9beb1aa601aca23d9980b7`). La lectura actual del blob feature `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1` arroja 147 palabras y QA FAIL/43, por lo que no se hereda el conteo de 150 palabras consignado en el corte anterior. La versión main sigue teniendo referencias a medios y programación. Se conserva la autoridad de los blobs actuales; no se aplicó una corrección editorial ni se alteró main.

La diferencia entre los cortes se explica por commits posteriores al inventario de las 15:16. Este control registra la reaparición posterior del paquete Bennu y evita tratar el inventario anterior como estado actual.


## Actions y logs observados

Para el commit main `4bc4f20c78627db0a7897ac8b9f39aaa1997a451` se consultaron los runs asociados al evento push:
- Semgrep `47154703181`: FAILURE. Job `semgrep`; el log ejecutó `semgrep scan --config p/default --config p/python --sarif --output semgrep.sarif --error`, escaneó 1,602 archivos y reportó **40 findings (40 blocking)**; salida 1. El log no se usó para atribuir esos hallazgos a Bennu en particular.
- Gitleaks `47154703386`: SUCCESS.

Para el commit de métricas `75e3ef8361a30b1c3e95d5bce8eb167b19d2bb64`:
- Gitleaks `47236162895`: SUCCESS.
- Semgrep `47236162975`: FAILURE.

No se disparó ni reintentó ningún workflow. Los checks de seguridad no sustituyen el validador CAPCOT, QA narrativo ni Crossref.
