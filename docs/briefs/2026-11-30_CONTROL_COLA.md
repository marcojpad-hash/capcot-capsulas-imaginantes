# Control de cola y auditoría — 2026-11-30

**Corte:** 2026-11-30 10:03, America/Mexico_City  
**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**Fuente de programación:** `main`, solo lectura  
**Radar del día:** [2026-11-30_RADAR_CAPCOT.md](2026-11-30_RADAR_CAPCOT.md)

## Inventario y continuidad

- Inventario releído: **98** archivos `proyectos/*/storyboard.json` en **111** directorios de proyecto.
- El commit de rama anterior a este control cambió únicamente el control del 29-nov, `scripts/registro_editorial.py` y sus pruebas; no cambió storyboards. Por eso no se repitió QA narrativo PASS válido.
- El radar del día se agregó en commit `2f94df575f3b423352cbc8b698099cb9aac2a588`; lectura de vuelta confirmada.
- Los JSON de `data/` en esta rama son copias antiguas (varios horarios llegan solo a 9–11 nov). El código vigente de `registro_editorial.py` consulta `main:data/horarios.json`, parrilla semanal, publicaciones, rotación y árbol de `main` en modo solo lectura. No se modificó ningún `data/*.json`.

## Proyectos del 30-nov

| Proyecto | Slot | QA narrativo existente | Estructura revisada | Estado de promoción |
|---|---:|---|---|---|
| `2026-11-30_liquen-gen-cereales` | 17:00 | PASS 93; 7/7 checks true; flags vacías; `lectura_en_frio_solo_narracion` | 8 escenas, 200 palabras, 78 s + cortinilla 6 s = 84 s; voz es-MX-JorgeNeural +7% / −2Hz; estilo `rubber_hose_1930s`; capas mapa/dato presentes; assets vacíos; render NOT_GENERATED | No promover |
| `2026-11-30_rapaces-clima-reino-unido` | 07:00 | FAIL 82; `giro_cientifico_explicado=false`; flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO` | 8 escenas, 184 palabras, 78 s + cortinilla 6 s = 84 s; voz es-MX-JorgeNeural +7% / −2Hz; estilo `papel_rasgado_capas`; capas mapa/dato presentes; assets vacíos; render NOT_GENERATED | No promover |

Detalles comunes: ambos mantienen `approved_assets=[]`, `export.render_status=NOT_GENERATED`, `publicacion.status=PENDIENTE_DECISION_GROK` y no contienen `asset_filename`, `asset_type`, rutas de medios ni `export.filename`. No se generó medio alguno.

- Para ambos, `cola/estado/<project_id>.json` devolvió 404. Registrar exactamente **RECEPCION_GROK_NO_CONFIRMADA**; no se creó ni editó ningún estado.
- No existe copia de ninguno en `cola/entrada/` ni salida en `salidas/`. Clasificación: **NOT_DISPATCHABLE**, porque siguen en `proyectos/<id>/storyboard.json` y no en la ruta que observa el workflow.
- El PASS 93 de líquenes ya estaba registrado y no se repitió. El artefacto declara rol de auditor independiente, pero no registra identidad del redactor; esa separación no puede comprobarse solo con el JSON. Se conserva el QA existente, sin convertirlo en autorización de promoción.
- No se ejecutó el validador estructural en esta pasada. La inspección manual confirma campos de mapa/dato, coordenadas, ambiente y SFX; la compuerta de validador real sigue sin recibo de ejecución para estos dos proyectos.
- DOI/Crossref y resolvedor se reconsultaron: líquenes, `10.1038/s41586-026-11151-w`, y rapaces, `10.3389/fevo.2026.1922294`, devolvieron metadatos coincidentes y destino DOI.

### Conflictos con main para 2026-11-30

La parrilla semanal de `main` ya contiene cinco cápsulas: 00:30, 01:30, 07:00, 12:00 y 18:00. El slot 07:00 está asociado a Tiresias y contiene el ID de video `OBhUXGQVEm0`. El límite duro de rotación es **5 cápsulas por día**.

- Rapaces, 07:00: **CONFLICTO_DE_SLOT_ENTRE_RAMAS** y **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No duplicar ni cancelar.
- Líquenes, 17:00: no hay slot libre; agregarlo elevaría el día a seis cápsulas. No promover.

## Lote de 12 IDs — 5 a 7 nov

Se releen los 12 storyboards de proyecto. No hubo cambios de storyboard desde la auditoría anterior; se conservaron sus QA existentes sin repetir PASS.

| Project ID | QA existente |
|---|---|
| `2026-11-05_comida-palomitas` | PASS 91 |
| `2026-11-05_inter-arboles-se-comunican` | PASS 90 |
| `2026-11-05_inter-rayo-globular` | PASS 88 |
| `2026-11-05_kids-dia-en-venus` | FAIL 72 |
| `2026-11-06_comida-aguacate-negro` | FAIL 78 |
| `2026-11-06_inter-arena-cantante` | FAIL 81 |
| `2026-11-06_inter-ranas-congeladas` | FAIL 80 |
| `2026-11-06_kids-ballena-azul-corazon` | PASS 87 |
| `2026-11-07_comida-hielo-caliente` | FAIL 75 |
| `2026-11-07_inter-nubes-pesan` | FAIL 80 |
| `2026-11-07_inter-pulpo-suenos` | FAIL 82 |
| `2026-11-07_kids-huesos-bebe` | FAIL 70 |

Resultado: **4 PASS / 8 FAIL**. Los doce archivos `cola/estado/<project_id>.json` devolvieron 404: **RECEPCION_GROK_NO_CONFIRMADA** para cada uno. No hay entrada de cola en la rama auditada para esos IDs. La carpeta `cola/bloqueados/` contiene doce JSON de variantes/alias temáticos; algunos slugs no coinciden literalmente con el `project_id` de `proyectos/`. Permanecen bloqueados y no se movieron ni se promovieron.

### Producción preexistente en main

Para `2026-11-07_comida-hielo-caliente`, `main` contiene `cola/entrada/2026-11-07_comida-hielo-caliente/storyboard.json`, `salidas/2026-11-07_comida-hielo-caliente/` y registro de publicación. El slot coincide en **2026-11-07 13:30**. El registro guarda `videoId=HSgrnejAcaI`, `publishedAt=2026-11-10T21:01:55Z` y `publishAt=2026-11-11T19:30:00Z`; la auditoría posterior anotó que el ID de YouTube ya no se encontraba el 12-nov, mientras TikTok y Facebook constaban publicados.

Clasificación obligatoria: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR** y **CONFLICTO_DE_SLOT_ENTRE_RAMAS**. No duplicar, reprogramar ni cancelar. Para los otros once IDs no se encontró entrada/salida de producción en el árbol de `main`.

## Workflow, Actions, Issues y PRs

- `.github/workflows/capcot-grok-dispatch.yml` observa `cola/entrada/*.json` y `workflow_dispatch`; el selector usa `find -maxdepth 1`. Los storyboards bajo `proyectos/` no son dispatchables y las rutas anidadas no quedan cubiertas por ese selector.
- El último `Trabajador de cola` observado terminó SUCCESS con “sin trabajo en cola”. No aparece ejecución reciente de `capcot-grok-dispatch` en las últimas 100 Actions consultadas.
- El workflow referencia los nombres de secretos `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; el endpoint de metadatos de secretos no fue accesible. No se afirma que falten y no se consultaron valores.
- Gitleaks en `main`, run `46442723498`, terminó FAILURE con **3 hallazgos `generic-api-key`**. No se leyeron valores, no se copiaron al informe y no se modificaron secretos. Requiere revisión y rotación por el propietario.
- Issues abiertos relevantes: **#16** conserva tareas de medios, resubidas TikTok y publicación externa; no se subieron archivos ni se enviaron mensajes. **#11** figura como hecho, pero permanece abierto; no se cerró.
- PRs abiertos sin merge: **#3, #4, #6, #13, #14 y #15**. #15 aborda validación de coordenadas booleanas; no se fusionó ni se alteró la rama.

## Resultado de esta auditoría

- Storyboards nuevos: 0.
- Promociones a `cola/entrada`: 0.
- Cambios a `cola/estado`: 0.
- Reenvíos/dispatches: 0.
- Medios/renders/publicaciones: 0.
- Créditos consumidos: 0.

No se ejecutó una transición restringida ni se eludió una compuerta. El resultado material de investigación queda en el radar del día; los proyectos permanecen en staging y las copias heredadas siguen bloqueadas.


## Backlog interdiario posterior al corte anterior

El control del 2026-11-29 ya cubre los **15 proyectos** del backlog interdiario. La comparación de inventario y del último commit de rama confirma que, después de ese control, no se modificó ningún `proyectos/*/storyboard.json`; el commit posterior tocó únicamente el control del día anterior, `scripts/registro_editorial.py` y sus pruebas. Por tanto, se conservan los QA y estados del informe del 29-nov, sin repetir PASS ni reescribir narraciones. El inventario completo se releyó y sigue en 98 storyboards; no apareció un nuevo borrador de backlog posterior a ese corte.


## Revalidación posterior al corte — 2026-11-30 12:01 CDMX

- HEAD de esta rama: `410bf7913b7bcbd13846dd074ebd99089c4b83f4`. No hubo cambios de storyboard después del control de las 10:24 CDMX.
- Después de ese corte, `main` avanzó a `9d7a3f6d910cf852652e7cff652db3a3cd08c566` y añadió `2026-11-30_silicio-aromatico`.
- El storyboard de `main/proyectos/2026-11-30_silicio-aromatico/storyboard.json` y la copia `main/cola/entrada/2026-11-30_silicio-aromatico/storyboard.json` tienen el mismo blob SHA `eb75ac8dcf5296747f2f15481fe8a56dadca8d4a`; lectura de ambas rutas confirmada.
- `programacion.json` declara `publish_at=2026-11-30T23:15:00Z`, `hora_cdmx=2026-11-30 17:15`, `privacidad=private` y `estado=programado_private_hasta_hora`. El DOI del storyboard es `10.1126/science.aed1802`, con fecha de publicación declarada 2026-02-05; no es uno de los candidatos de actualidad de esta semana.
- `main/cola/estado/2026-11-30_silicio-aromatico.json` devolvió 404 y `main/salidas/2026-11-30_silicio-aromatico/` devolvió 404. Registrar **RECEPCION_GROK_NO_CONFIRMADA**; no inferir recepción. Por la copia en inbox y la programación existente, clasificar además **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No duplicar, cancelar ni reprogramar.
- La parrilla semanal de main ya enumera cinco cápsulas (00:30, 01:30, 07:00, 12:00 y 18:00); el paquete de 17:15 agrega una sexta programación visible. Registrar discrepancia de cupo: **MAIN_SOBRECUPO_DIARIO_6_DE_5**. No se corrige desde esta rama.
- Líquenes permanece en 17:00: no es el mismo valor exacto de `slot_local` que 17:15, por lo que no se inventa una colisión exacta; aun así, el día ya carece de capacidad libre y no se promueve. Rapaces 07:00 mantiene conflicto exacto con Tiresias en main y procesamiento previo.
- No se modificó main, `data/*.json`, cola, estados Grok, programación, workflows, secretos ni medios.


## Revalidación de auditoría y capacidad — 2026-11-30 13:58 CDMX (run 11)

### Inventario, estado Grok y rutas

- HEAD de la rama de trabajo: `50945739d0cc03f960334a60944051c6691b37e6`. Los commits posteriores al corte de 12:01 actualizaron documentación/bitácora; no modificaron los storyboards revisados.
- Inventario releído: 98 storyboards, 61 archivos JSON bajo `cola/bloqueados/`, 560 rutas bajo `salidas/`, una sola entrada JSON heredada y cero archivos JSON bajo `cola/estado/`.
- Se volvieron a leer los 12 storyboards del lote 5–7 nov y sus rutas individuales `cola/estado/<project_id>.json`: los 12 estados devolvieron 404. Los dos proyectos del 30-nov también devolvieron 404. En todos corresponde `RECEPCION_GROK_NO_CONFIRMADA`; no se creó ni editó ningún estado.
- `.github/workflows/capcot-grok-dispatch.yml` escucha `cola/entrada/*.json` y selecciona con `find ... -maxdepth 1`. La entrada heredada del 9-nov está anidada en `cola/entrada/<id>/storyboard.json`: `NOT_DISPATCHABLE_POR_SELECTOR`. `scripts/procesar_cola.py` sí enumera rutas anidadas, pero eso no cambia el selector del workflow. La entrada conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; sus medios y programación ya están verificados en main, y su estado Grok sigue ausente.
- No se disparó workflow. La consulta de Actions no encontró ejecuciones `repository_dispatch`; las cuatro ejecuciones `workflow_dispatch` visibles corresponden a **Orquestador**, no a Grok. La ejecución más reciente de la rama, `46314590907`, fue el validador de Kuroshio y terminó SUCCESS; no valida estos dos storyboards ni ejecuta el handoff.

### Proyectos del 30-nov

| Proyecto | Slot feature | QA narrativo existente | Estructura observada | Decisión |
|---|---:|---|---|---|
| `2026-11-30_rapaces-clima-reino-unido` | 07:00 | FAIL 82; `giro_cientifico_explicado=false`; flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO` | 182 palabras; 8 escenas; 78 s de escenas + 6 s de cortinilla = 84 s; SFX presentes; `approved_assets=[]`; `NOT_GENERATED` | `NOT_DISPATCHABLE`; conflicto exacto 07:00 con Tiresias en main; no reescribir ni promover |
| `2026-11-30_liquen-gen-cereales` | 17:00 | PASS 93; siete checks true; flags vacías | 199 palabras; 8 escenas; 78 s + 6 s = 84 s; SFX presentes; `approved_assets=[]`; `NOT_GENERATED` | PASS conservado sin repetir QA; sin promoción por estructura y capacidad |

- El validador vigente `scripts/validar_storyboard.py` exige en escenas una capa `capa` o `layer` de tipo mapa y otra de tipo dato/gráfico, con geometría/fuente verificables. Ninguno de los dos JSON contiene esos campos: los mapas y gráficos aparecen solo como instrucciones dentro de `visual_description`. **Inferencia estática:** ambos fallarían las compuertas de capa de mapa y dato/gráfico. No se ejecutó el validador real en esta pasada; por ello la estructura queda `NO_VERIFICADA_POR_EJECUCION` y ninguno es apto para promoción. No se inventaron coordenadas ni se añadieron capas.
- La parrilla semanal de main lista cinco slots para el 30-nov (00:30, 01:30, 07:00, 12:00 y 18:00). Además, `main/proyectos/2026-11-30_silicio-aromatico/programacion.json` declara `publish_at=2026-11-30T23:15:00Z` / 17:15 CDMX y `programado_private_hasta_hora`, sin aparecer en esa fila semanal. Main tiene así al menos seis programaciones visibles frente al tope de cinco. El slot 17:15 no es idéntico al 17:00 de líquenes, por lo que no se etiqueta una colisión exacta; sí comparte la ventana de tarde y no existe capacidad libre. Rapaces sí coincide exactamente con el 07:00 de Tiresias. No se alteró main ni su programación.

### Revalidación de los 12 IDs del lote 5–7 nov

Los doce storyboards actuales se leyeron; sus narrative QA existentes no se repitieron porque no hubo cambio de narración desde el control anterior. Los doce estados Grok individuales devolvieron 404:

| Fecha | Proyecto | QA vigente |
|---|---|---:|
| 05-nov | `kids-dia-en-venus` | PASS 88 |
| 05-nov | `comida-palomitas` | FAIL 82 |
| 05-nov | `inter-arboles-se-comunican` | FAIL 78 |
| 05-nov | `inter-rayo-globular` | FAIL 81 |
| 06-nov | `kids-ballena-azul-corazon` | FAIL 80 |
| 06-nov | `comida-aguacate-negro` | FAIL 79 |
| 06-nov | `inter-ranas-congeladas` | FAIL 83 |
| 06-nov | `inter-arena-cantante` | PASS 94 |
| 07-nov | `kids-huesos-bebe` | FAIL 82 |
| 07-nov | `comida-hielo-caliente` | FAIL 81 |
| 07-nov | `inter-pulpo-suenos` | FAIL 72 |
| 07-nov | `inter-nubes-pesan` | FAIL 78 |

- Reconciliación nueva en main: `2026-11-07_comida-hielo-caliente` tiene entrada y salida completas, QA audiovisual de 21/21 checks y duración medida 89.83 s; YouTube ID `HSgrnejAcaI`, `publishAt=2026-11-11T19:30:00Z`. Se clasifica `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, independientemente del FAIL narrativo de la copia de feature.
- `2026-11-07_inter-nubes-pesan` tiene registro de publicación en main con YouTube ID `4Qpl17Ts_vI` y `publishAt=2026-11-12T13:00:00Z`, aunque no se encontró carpeta actual de salida. También se clasifica `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` por ID/fecha de publicación registrados.
- Los registros actuales de `main:data/publicaciones.json` no contienen una coincidencia para los IDs/títulos de Venus y arena mencionados en el control histórico; tampoco existe un archivo `historial_youtube` en el árbol. Ese historial previo queda **no verificable en el repositorio actual**: no se cancela, recrea ni redispatcha nada.
- Permanecen las copias bloqueadas heredadas de palomitas, rayo, aguacate, ranas, arena, huesos y nubes (algunas bajo slugs anteriores). No se movieron ni sobrescribieron.

### Reconciliación de datos

- Los JSON de `data/` de feature se leyeron en solo lectura. La copia de feature contiene 22 registros en `publicaciones.json` y 27 en `rotacion.json`; main contiene 62 y 39 respectivamente. La memoria local de feature está desfasada respecto a main y no se usó para certificar unicidad ni ocupación. No se modificó ningún `data/*.json`.
- Resultado del run: cero storyboards nuevos, cero promociones, cero estados Grok creados, cero dispatches, cero cambios en main y cero medios/renders/créditos.


### Commits y lectura de vuelta — run 11

- Control de cola: commit `e644275d89234d4d8f3e6961f9fae52b82dcdc9f`; blob verificado por lectura posterior: `f7bad7b35ff90d9f4e4e48acfb7aaa1a38ca0f5e`.
- Radar: commit `9f9b3acaff868ba9e0c575f2b59a2487261c6c4d`; blob verificado por lectura posterior: `a5536b61850edd37d77882565e5fec94995c7ea7`.
- No se ejecutó el validador estructural sobre los dos storyboards del 30-nov ni se disparó Actions; la inferencia de estructura se basa en el contrato del validador y la ausencia comprobada de `capa/layer` en las escenas.


### Revalidación de ejecución, slots y medios — 2026-11-30 16:05 CDMX

- Inventario releído en el HEAD de feature: 98 storyboards, 112 directorios de proyecto, 61 JSON bloqueados, 560 rutas bajo `salidas/`, 1 storyboard JSON heredado bajo `cola/entrada/`, 0 archivos en `cola/estado/` y 2 rutas en `handoffs/grok_inbox/`. Los 12 IDs del lote 5–7 nov se releyeron: 4 PASS y 8 FAIL; sus 12 estados Grok devuelven 404. Los tres borradores interdiarios 27–28 nov conservan PASS 90; no se repitió su QA.
- Los dos borradores del 30-nov siguen sin copia en cola y sin estado Grok: `rapaces-clima-reino-unido` (07:00, FAIL 82) tiene conflicto exacto con el slot 07:00 de main; `liquen-gen-cereales` (17:00, PASS 93) cae dentro de la ventana 16:30–18:00 ya ocupada por la programación de main. Ambos estados devuelven exactamente HTTP 404: `RECEPCION_GROK_NO_CONFIRMADA`. No hay slot libre ni promoción autorizada.
- La copia heredada del 09-nov permanece PASS 90 y anidada; su handoff sigue `pending`, el estado Grok da 404 y main conserva `programacion.json` con estado `programado` y hora 23:30 CDMX. Se mantiene `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- En main, `2026-11-30_silicio-aromatico` tiene programación previa `programado_private_hasta_hora`, `publish_at=2026-11-30T23:15:00Z` (17:15 CDMX) para YouTube/TikTok. Sus siete referencias `frames/scene_001.jpg`–`scene_007.jpg` no existen en el árbol y tampoco existe `salidas/2026-11-30_silicio-aromatico/capsula.mp4`: marcar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. Es un sexto paquete frente a los cinco slots de la parrilla; no se cancela ni duplica.
- Actions posteriores al corte anterior: `Trabajador de cola` run 47 terminó SUCCESS, pero su log dice literalmente `[trabajador] sin trabajo en cola.`; callback run 133 terminó SUCCESS y no creó nuevos issues. PR #3 run 1407 (CodeQL) terminó SUCCESS.
- CI de main: Semgrep run 407 terminó FAILURE con 40 hallazgos bloqueantes en 1,586 archivos; no se publicó SARIF ni se obtuvieron reglas/rutas individuales, así que no se inventa un diagnóstico ni se cambia código. Gitleaks run 445 terminó SUCCESS con `no leaks found`, pero ejecutó `--log-opts=-1` (último commit solamente): no invalida los 3 hallazgos `generic-api-key` del run histórico 46442723498. No se leyeron valores ni se rotaron secretos.
- No se ejecutó el validador estructural real ni `--check-doi` sobre los dos borradores del 30-nov. No se disparó workflow, no se envió webhook/payload y no se crearon medios, renders ni publicaciones.


### Clasificación de recepción y profundidad — 2026-11-30 16:05 CDMX

- La lectura recursiva del árbol de feature confirma que `cola/estado/` contiene 0 archivos. Por tanto, para los 98 storyboards bajo `proyectos/` la recepción no está confirmada: `RECEPCION_GROK_NO_CONFIRMADA`. No se creó ni modificó ningún estado.
- Los 98 storyboards de `proyectos/` no son entradas de cola: `NOT_DISPATCHABLE`. La única copia heredada de `cola/entrada/` está anidada en `2026-11-09_dato-robot-ensambla-orbita/storyboard.json`; el workflow y su selector solo aceptan `cola/entrada/*.json` en raíz, así que también es `NOT_DISPATCHABLE`. El marcador `handoffs/grok_inbox` permanece `pending` y no demuestra recepción.
- En main, el paquete anidado de silicio tampoco coincide con el selector de raíz y además tiene programación previa; se conserva `NOT_DISPATCHABLE` + `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No existe paquete `DISPATCHABLE` acreditado en esta pasada.
