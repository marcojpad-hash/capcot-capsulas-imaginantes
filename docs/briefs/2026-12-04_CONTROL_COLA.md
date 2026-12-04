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


## Reauditoría de inventario recursivo — 2026-12-04 02:01 CDMX

Se obtuvo y procesó el árbol Git recursivo de feature en HEAD `5b65914bfb4f36df11dd7be54434aa35031e882a` (1,396 entradas). Esto corrige el límite de inventario señalado arriba: ya existe un inventario de rutas completo para ese commit, aunque no equivale a QA individual de los 99 storyboards.

| Ruta / objeto | Conteo observado |
|---|---:|
| `proyectos/*/storyboard.json` | 99 |
| Proyectos fechados 1–4 dic | 4: dos del 1-dic, uno del 2-dic y Bennu del 3-dic; ninguno del 4-dic |
| `cola/entrada/*.json` planos | 0 |
| `cola/entrada/<id>/storyboard.json` anidados | 1: robot-ensambla-orbita (9-nov) |
| JSON bajo `cola/bloqueados/` | 61 |
| Storyboards bajo `salidas/` | 56 |
| Markers `handoffs/grok_inbox/*.json` | 1: robot-ensambla-orbita (9-nov) |
| Briefs 1–4 dic | 8 (4 controles y 4 radares) |

El selector del workflow vigente acepta solo `cola/entrada/*.json` y profundidad máxima 1; por tanto, el único paquete de entrada encontrado está **NOT_DISPATCHABLE por ruta**. El marker de handoff solo registra un payload pendiente; no confirma recepción individual. No apareció paquete nuevo del 4-dic en proyectos ni cola. Los conteos de bloqueados/salidas son inventario de rutas, no certificación de QA ni de estado de publicación de cada artefacto.

### Pull requests abiertos — revisión de alcance

- **PR #3**, `feature/capcot-video-discovery-continuity → main`: OPEN, DRAFT, NOT MERGED, actualizado el 4-dic. Su diff incluye el workflow de handoff y cambios operativos amplios; el cuerpo reconoce modificaciones a `data/*.json`, que son incompatibles con la regla de solo lectura. No fusionar ni tratarlo como integrado. Las Actions recientes asociadas al PR terminaron SUCCESS, pero eso no resuelve la objeción de alcance ni prueba recepción Grok.
- **PR #14**, `chatgpt/quasar-audit-fixes-20261115 → main`: OPEN, NOT MERGED. El diff afecta el ledger y el storyboard del cuásar; no se incorpora por estar abierto.
- **PR #15**, `fix/capcot-map-coordinate-types-20261122 → feature/capcot-video-discovery-continuity`: OPEN, NOT MERGED. Añade rechazo de booleanos en coordenadas/bounds y endurece la consulta DOI con HTTPS fijo y validación TLS. El propio PR declara sus pruebas unitarias pendientes; no se acredita PASS ni se depende de ese cambio para los cuatro DOI del radar.
- También permanecen abiertos PR #13, #6, #4 y actualizaciones Dependabot #7–#9; no se fusionó ni cerró ninguno.

### Estado de ramas y compuertas

- Feature auditada: `5b65914bfb4f36df11dd7be54434aa35031e882a`.
- Main observado: `75e3ef8361a30b1c3e95d5bce8eb167b19d2bb64` (solo lectura).
- No se modificaron `data/*.json`, main, cola, estados Grok, salidas, programación, workflows, secretos ni permisos.
- No se dispararon Actions ni se enviaron payloads. No se promovió ningún storyboard.
- El barrido recursivo cierra la incertidumbre de inventario de rutas para este HEAD, pero quedan pendientes la lectura/QA individual del backlog, la conciliación slot por slot con main, la consulta de estados Grok por cada proyecto elegible y la verificación Crossref de los DOI del radar.

## Corrección U7 relevante para continuidad (solo evidencia externa; no registrar datos operativos sensibles aquí)

El PR #41 del motor está **MERGED** en `alterno/cameo-pesos` mediante commit `7b79098d4402065646f29b69d21a71a8dab6d209`. La ruta entry-only y su workflow existen en el HEAD activo. El workflow solo se activa con un push que añada exactamente una nueva entrada en `casos/fabrica/entradas_solo/<CASE_ID>/entrada.json`; no se ejecutó en esta reauditoría. El runner no elimina la necesidad de fuente primaria, Z congelado, destino sellado por custodio independiente y recibos completos. No se preparó ni ejecutó una cohorte F007.


## DOI/Crossref — reintento de resolución 2026-12-04

Se intentó abrir directamente `https://api.crossref.org/works/<DOI>` para los cuatro DOI del radar (10.1038/s41586-026-11365-y; 10.1038/s41586-026-11363-0; 10.1038/s41586-026-11193-0; 10.1038/s41586-026-11360-3). Los cuatro intentos devolvieron literalmente `URL is not accessible via this tool` (la capa de búsqueda también devolvió `Internal Error: URL is not accessible via this tool`). No se marca ningún DOI como verificado por Crossref; permanecen `PENDING_CROSSREF`. La página primaria de Nature y el DOI declarado por el editor no sustituyen esta comprobación independiente.


## Revalidación de main — 2026-12-04, corte posterior

Se consultó el commit main observado por búsqueda GitHub `cfd1690f0ee0a3349e0f70b7e923ac79ee7aed9c`. Esta lectura detecta dos paquetes fechados 4-dic en main que no aparecen en el inventario feature de 02:01. No se modifica main.

### `2026-12-04_animal-balto-togo`
- Storyboard blob `ceb1bd4d15774cb7cd175ca4944621038ed3bf32`: 6 escenas, 200 palabras, duración declarada 88 s. Incumple 7–9 escenas; incluye `asset_filename` en cada escena y `export.filename=capsula.mp4`.
- `render.log` blob `7fa7f00607417b40ac1c9cddd16c1e98dae12e88` registra MP4 de 85.60 s.
- `publicacion.json` blob `163c7aa0022d16a7d4150d12503e008cc519164b` contiene video_id `bcqF6K7E-XE` y `publishedAt=2026-11-29T00:23:05Z`.
- Clasificación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. `cola/estado/2026-12-04_animal-balto-togo.json` devolvió HTTP 404 NOT_FOUND: **RECEPCION_GROK_NO_CONFIRMADA**.

### `2026-12-04_stanford-carcel`
- Storyboard blob `b89f1d60e457f7f22b1dc11dd2de6e5dfe202be2`: 5 escenas, 211 palabras, duración declarada 88 s. Incumple 7–9 escenas; contiene `asset_filename` y `export.filename`.
- `metadata.json` blob `eb8745d4594e938451a49c959401ab2a1d0ca565` y `programacion.json` blob `a792701e0afc04a52d08772932d81acb4c67ab` registran YouTube/TikTok para 2026-12-04 18:00 CDMX (2026-12-05T00:00Z); la nota indica que falta montar frames+voz.
- Clasificación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR** por programación registrada. `cola/estado/2026-12-04_stanford-carcel.json` devolvió HTTP 404 NOT_FOUND: **RECEPCION_GROK_NO_CONFIRMADA**.

### QA narrativo y decisión
- Se extrajo y leyó la narración concatenada de ambos JSON sin usar título, resumen, arco, notas ni `narrative_contract` para puntuar. No se escribió `narrative_qa`: los dos artefactos auditados están en main, que permanece solo lectura; no existe copia equivalente en feature para registrar el dictamen.
- Ambos paquetes ya tienen procesamiento o programación preexistente; ninguno se promueve ni redispatcha. El slot 18:00 de main está ocupado. No se asigna otro slot ni se declara libre 23:30 sin reconciliación completa de rotación/historial.
- El radar 2026-12-03 ya contiene cuatro candidatos recientes; no se duplicó ni se creó un radar/storyboard adicional.

**Estado de esta ampliación:** EJECUTADO = lecturas de los dos storyboards, render log, publicación, metadata y programación; VERIFICADO = blobs citados y dos 404 de estados Grok. PENDIENTE = auditoría individual del resto de proyectos/salidas y estados, validación estructural ejecutable, DOI/Crossref y reconciliación integral de slots.


## Reintento de feeds científicos y Google Trends — 2026-12-04

- ScienceDaily Science RSS (`https://www.sciencedaily.com/rss/top/science.xml`): la herramienta devolvió literalmente `Internal Error ()` y `URL is not accessible via this tool`.
- Phys.org RSS (`https://phys.org/rss-feed/`): devolvió literalmente `Internal Error ()` y `URL is not accessible via this tool`.
- Google Trends RSS México (`https://trends.google.com/trending/rss?geo=MX`): devolvió literalmente `Internal Error ()` y `URL is not accessible via this tool`.
- Respaldo oficial Google Trends Trending Now México abrió, pero la página fue servida con marca de rastreo de cinco días y muestra un panel “Past 24 hours” relativo a esa captura. Por antigüedad no se usa como observación vigente del 4-dic ni como fuente científica.
- No se declara que `scripts/tendencias.py` se haya ejecutado ni que XML se haya ingerido. No se generó radar nuevo ni se asignó tema/slot. El radar de 3-dic conserva sus cuatro candidatos; DOI Crossref siguen pendientes según el registro previo.
