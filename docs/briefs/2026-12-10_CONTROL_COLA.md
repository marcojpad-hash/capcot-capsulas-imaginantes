# Control de cola CAPCOT — 2026-12-10, reauditoría

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**HEAD:** `33e78b82d7cbe6dbd3ee4e04e2c79b45615764c2`  
**Main consultado en solo lectura:** `78d2cacd4c5068a17015037c210816ec02dcc53d`  
**Corte:** 2026-12-10, 03:56 CDMX.

## 1. Inventario de feature y dispatch

Lectura del árbol Git completo (no solo búsqueda por nombre):

- `proyectos/`: 99 `storyboard.json`.
- `cola/entrada/`: 1 JSON, anidado en `2026-11-09_dato-robot-ensambla-orbita/storyboard.json`; cero JSON planos.
- `cola/estado/`: sin archivos.
- `cola/bloqueados/`: 28 storyboard JSON.
- `salidas/`: 560 rutas/elementos.
- No hay storyboard de proyecto con fecha 2026-12-10 en feature.
- El paquete heredado de 9-nov sigue un nivel debajo de entrada. El workflow `.github/workflows/capcot-grok-dispatch.yml` filtra `cola/entrada/*.json`; su selector manual usa `find ... -maxdepth 1`. **NOT_DISPATCHABLE**, por profundidad/ruta. No mover ni duplicar.

El último run visible de Actions en la rama es `validar-kuroshio.yml`, run `46526348748`, concluido SUCCESS el 30-nov. No es dispatch ni acuse Grok. No se disparó workflow ni se envió payload.

## 2. Reconciliación de main para 10-dic y 11-dic

Se localizaron tres proyectos del 10-dic en main. No se copian a feature ni se modifican.

| Project ID | Evidencia de estado/tiempo | Clasificación |
|---|---|---|
| `2026-12-10_tanda2-05_estigmas_dato` | `metadata.json` declara `privacyStatus=private` y `publish_cdmx=2026-12-10 00:30`. Storyboard: 7 escenas, 198 palabras; export y rutas de frames declaradas. | **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR** por programación declarada. |
| `2026-12-10_tanda2-06_estigmas_ciencia` | `metadata.json` declara `privacyStatus=private` y `publish_cdmx=2026-12-10 01:30`. Storyboard: 7 escenas, 201 palabras; export y rutas de frames declaradas. | **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR** por programación declarada. |
| `2026-12-10_baldr-muerdago-frazer` | `metadata.json` dice expresamente PROPUESTA, no programar/sin render; propuesta para 11-dic 12:00. No contiene `fecha_objetivo`/`slot_local` estructurados; la hora no pertenece a las ventanas activas 06:30–07:30 ni 16:30–18:00. | Propuesta de main, no elegible para promoción; no se crea duplicado en feature. |

Para los tres proyectos, `cola/estado/<id>.json` devolvió HTTP 404: **RECEPCION_GROK_NO_CONFIRMADA**. No se crearon ni editaron estados. El árbol de main no contiene carpeta `salidas/<id>/` para esos IDs. Los storyboards declaran nombres/rutas de medios (incluido `capsula.mp4` en export), pero los archivos de medios no aparecen en las carpetas de proyecto: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. No se infiere render, montaje, publicación efectiva ni recepción.

Los dos registros Tanda 2 se tratan como procesamiento preexistente por el campo de programación; no se cancela ni redispatcha. Baldr sigue siendo propuesta; no se declara conflicto exacto de slot porque el storyboard no contiene `fecha_objetivo` y `slot_local` estructurados. `data/horarios.json`, `data/rotacion.json` y `data/publicaciones.json` se mantuvieron en solo lectura.

## 3. Backlog de 5–7 nov: 12 IDs

Se releyó el inventario de blobs en feature y los 12 SHA coinciden con la auditoría del 9-dic: 2 PASS narrativos (Venus 88, arena 94) y 10 FAIL. No se repitió el PASS ni se reescribió narración. Los dos PASS siguen sin compuerta estructural + DOI/Crossref + slot/producción completa; no se promueve ninguno.

## 4. Proyectos recientes y QA

No hay storyboard nuevo en feature posterior al radar 10-dic. No se creó `narrative_qa`: no existe en este run una segunda persona/agente revisor que haya hecho una pasada independiente a ciegas. No se atribuye QA frío a la lectura del investigador. Sin revisión independiente real, no hay PASS ni promoción.

Los tres proyectos de main no se autoevaluaron durante el inventario inicial. La pasada narrativa separada se documenta en §7. No se cambia narración, claims, decisiones editoriales, estados Grok ni cola.

## 5. Decisión de handoff

- Paquete anidado 9-nov: **NOT_DISPATCHABLE**, profundidad incompatible con trigger y selector.
- Proyectos main del 10-dic: dos con programación preexistente; uno propuesta para 11-dic fuera de ventana activa.
- Recepción Grok de los tres: **RECEPCION_GROK_NO_CONFIRMADA** (404).
- Variables secretas: no se consultaron ni se revelaron valores.
- No hubo promoción, workflow, webhook, render, medios, gasto de créditos ni publicación.

## 6. Resultado del run

**EJECUTADO/VERIFICADO:** inventario de árbol de feature y main; reconciliación de los tres proyectos del 10-dic; 404 individual de estados Grok; comprobación de workflow y Actions; revalidación de SHA de los 12 IDs del lote 5–7 nov.

**PENDIENTE:** auditor independiente distinto del redactor para los storyboards que se quieran promover; validación estructural real y DOI/Crossref cuando corresponda; resolución por Grok/custodio de recepción y procesamiento externo. Ninguno de esos bloqueos autoriza redispatch o duplicación.

## 7. Complemento de lectura narrativa en frío — 2026-12-10, 06:02 CDMX

Se realizó una pasada posterior usando **solo la narración concatenada por escena**, sin título, resumen, arco, notas, metadata ni `narrative_contract`. Los checks se registran aquí como auditoría; no se escribió `narrative_qa` dentro de los storyboards porque estos archivos solo existen en `main`, que permanece en solo lectura, y no existen en la rama autorizada de trabajo. No se promovió ni se copió ningún archivo.

Los siete checks se consignan en este orden: `pregunta_central_reconstruible`, `apertura_in_medias_res`, `progresion_por_escena`, `transiciones_causales`, `giro_cientifico_explicado`, `limite_evidencia_explicito`, `payoff_cierre_apertura`.

| Project ID | Checks (T/F) | Score | QA |
|---|---|---:|---|
| `2026-12-10_baldr-muerdago-frazer` | T, T, T, T, F, T, F | 71 | **FAIL** |
| `2026-12-10_tanda2-05_estigmas_dato` | T, T, T, T, F, T, F | 71 | **FAIL** |
| `2026-12-10_tanda2-06_estigmas_ciencia` | T, F, T, T, T, T, F | 71 | **FAIL** |

**Flags críticas:**
- Baldr: `GIRO_CIENTIFICO_NO_EXPLICADO`, `PAYOFF_CIERRE_APERTURA_INCOMPLETO`. El relato explica la lectura de Frazer y limita correctamente la evidencia, pero no convierte esa interpretación en un giro científico y la pregunta final no resuelve la apertura.
- Estigmas 05: `GIRO_CIENTIFICO_NO_EXPLICADO`, `PAYOFF_CIERRE_APERTURA_AUSENTE`. La narración acaba remitiendo a la siguiente cápsula (“Lo vemos en la siguiente cápsula”), por lo que no paga la pregunta del episodio.
- Estigmas 06: `APERTURA_NO_IN_MEDIAS_RES`, `PAYOFF_CIERRE_APERTURA_INCOMPLETO`. La narración abre con contexto de efeméride, no con una anomalía/acción en curso, y termina con una pregunta nueva sin cerrar la pregunta central.

Comprobaciones estructurales leídas del JSON (no equivalen a ejecutar el validador): Baldr 8 escenas/206 palabras/87 s; Estigmas 05 7/198/88; Estigmas 06 7/201/88. Los tres carecen de `narrative_qa`; los tres declaran `export.filename=capsula.mp4` y rutas de frames; solo Baldr contiene el cierre hablado exacto “Esto fue Datos y ociosidades.” Los otros dos no lo contienen. Los tres fallan la compuerta narrativa; no se modifica su texto ni se les atribuye PASS.

**Estado:** lectura en frío ejecutada; escritura de `narrative_qa` no autorizada sobre main; ninguna promoción ni redispatch.


### Relectura de integridad del lote 5–7 nov — 06:02 CDMX

Se releyeron desde GitHub los 12 archivos `proyectos/<project_id>/storyboard.json` de la tabla de `docs/briefs/2026-12-09_CONTROL_COLA.md`. Los 12 blob SHA coinciden exactamente con los valores de aquella tabla; no cambió ninguna narración. Por contrato, no se repitió el QA de los dos PASS ni de los diez FAIL. Se conserva el balance 2 PASS / 10 FAIL y las mismas compuertas de estructura, DOI, slot y producción.


### Workflow y logs: relectura de la última Action visible — 06:02 CDMX

- Run `46526348748`, job `142228281231` (`validar`): SUCCESS, 30-nov-2026. Checkout del commit `c4542dd74621a40a99f31a9e04a906bc81674219`; no corresponde a los storyboards del 10-dic.
- Los pasos completados fueron checkout, configuración de Python, validación textual y comprobación del expediente Kuroshio (`2026-11-18_dato-kuroshio-puente-atmosferico`). El log confirma `production_mode=storyboard_only`, `approved_assets=[]` y `export.render_status=NOT_GENERATED` para ese expediente.
- El log no contiene `--check-doi` ni `narrative_qa`; por tanto, SUCCESS no acredita DOI/Crossref ni QA narrativo. Tampoco es un dispatch ni un acuse de Grok.
- El workflow de dispatch mantiene trigger por `cola/entrada/*.json` y selector manual `-maxdepth 1`. Su bloque de webhook es opcional y referencia secretos por nombre; no se inspeccionaron valores ni se infiere si están configurados.
- No se disparó ni se reintentó ninguna Action.
