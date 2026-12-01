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


---

## Addendum de corrección, backlog y compuertas — 2026-11-30 16:42 CDMX

Este addendum prevalece sobre cualquier resumen anterior de este mismo archivo cuando contradiga los JSON releídos desde GitHub. Rama auditada: feature/capcot-video-discovery-continuity, HEAD previo a este addendum b2f8638a3aa20aaa9bc56fcbbc8c1285c8e1f00e. Main consultado en solo lectura: HEAD 9d7a3f6b. No se hizo merge ni escritura en main.

### Inventario actual y briefs

- El radar 2026-11-30 existe y fue releído. Sus cinco candidatos están propuestos, pero no autoriza un storyboard nuevo en esta fecha. Los dos borradores existentes con fecha objetivo 30-nov fueron creados antes del radar; no hay evidencia documental de que hayan sido seleccionados por ese brief.
- Hay 98 archivos proyectos/*/storyboard.json: 2 con fecha objetivo 30-nov, 16 del backlog 19–28 nov, 2 del 18-nov, 67 con prefijo anterior al 18-nov y 8 artefactos legacy/demo sin prefijo de fecha; además hay 3 borradores futuros del 1–2 dic dentro de esos 98.
- Para el día actual: 2 borradores en proyectos y 0 entradas en cola/entrada con fecha objetivo 30-nov. No existe copia de ninguno de los dos en cola/entrada, salidas o cola/bloqueados.
- El único JSON de cola/entrada en feature sigue siendo el paquete histórico anidado cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json. Su commit de creación corresponde al 9-nov 18:40 CDMX; fecha objetivo 9-nov, slot 23:30. No es una entrada del día actual.
- No hay archivos JSON en cola/estado. Para los 98 storyboards de proyectos, la recepción formal no está acreditada: RECEPCION_GROK_NO_CONFIRMADA. No se creó ni modificó ningún estado Grok.

### Borradores del 30-nov: fechas, QA y estructura

Los storyboards no contienen un campo de creación; se tomó la primera fecha de commit del archivo:

| Proyecto | Creación en GitHub (CDMX) | Fecha objetivo / slot | slot_cesta | Narrativa | Revisión estructural estática |
|---|---|---|---|---|---|
| 2026-11-30_liquen-gen-cereales | 27-nov 08:14 | 30-nov / 17:00 | AUSENTE | PASS / 93 | Sin errores en la revisión estática del contrato |
| 2026-11-30_rapaces-clima-reino-unido | 26-nov 20:23 | 30-nov / 07:00 | AUSENTE | FAIL / 82 | Sin errores en la revisión estática del contrato |

Ambos tienen 8 escenas, duración total de 84 s con cortinilla de 6 s, conteo dentro de 170–235 palabras, gancho dentro del máximo, voz es-MX-JorgeNeural, fuentes y source_ids consistentes, prompt_base coincidente con el catálogo, capas estructuradas de mapa y dato, ambiente/SFX, approved_assets=[] y export.render_status=NOT_GENERATED. No contienen asset_filename, asset_type, rutas de medios ni export.filename. Los DOI de sus fuentes figuran como verificados por Crossref en el JSON.

Corrección importante respecto del resumen anterior: los JSON actuales sí contienen capas de mapa y dato en ambos storyboards. La afirmación anterior de que esas capas faltaban era incorrecta. La revisión estática actual no detecta errores estructurales; no equivale a una ejecución del validador oficial. No se ejecutó scripts/validar_storyboard.py localmente ni se disparó Actions para estos dos archivos. Por tanto, no se afirma que el validador oficial haya pasado.

El PASS 93 de líquenes se conserva sin repetir lectura narrativa; la narración no cambió. Rapaces conserva FAIL 82 y el critical_flag GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO. Ninguno se promueve: rapaces tiene conflicto exacto de slot y QA FAIL; líquenes carece de slot_cesta, no tiene ejecución oficial del validador y no dispone de capacidad diaria libre en main.

### Cruce con main y producción preexistente

- Main contiene el plan semanal del 30-nov con cinco publicaciones: 00:30, 01:30, 07:00, 12:00 y 18:00. El slot 07:00 ya está asociado a Tiresias, video_id OBhUXGQVEm0. Por tanto, 2026-11-30_rapaces-clima-reino-unido queda en CONFLICTO_DE_SLOT_ENTRE_RAMAS / PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- Main también contiene 2026-11-30_silicio-aromatico con programación previa para 17:15 CDMX (2026-11-30T23:15:00Z), YouTube/TikTok y privacidad private hasta la hora. El plan semanal conserva además la publicación de 18:00; la programación de Silicio aparece como un sexto paquete no reflejado en ese plan. El slot 17:00 de líquenes no es idéntico al 17:15 de Silicio, pero cae en la misma ventana vespertina y el cupo diario ya está agotado. No se promociona un séptimo paquete.
- Silicio queda clasificado PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. Su storyboard de main contiene referencias asset_filename a frames, pero el árbol no contiene esos frames ni un MP4 de salida: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. No se corrige ni cancela nada en main.
- El paquete del 9-nov tiene una copia en main con programacion.json, video_id ZG4iQgmWrLI, publishAt 21-nov 19:00 CDMX, y medios reales en el árbol (capsula.mp4, nueve frames JPG, SRT/ASS y QA audiovisual). El QA audiovisual registra 21/21 y 87.57 s; no sustituye el narrative_qa. El marcador de handoffs/grok_inbox sigue status=pending y no existe cola/estado/2026-11-09_dato-robot-ensambla-orbita.json: RECEPCION_GROK_NO_CONFIRMADA. Es producción preexistente, no redispatch.
- En main, 2026-11-07_comida-hielo-caliente tiene salida, storyboard de producción, qa.json, publicacion.json, metadata.json y licencias.json. El registro conserva video_id HSgrnejAcaI, programación privada→pública y publicación de TikTok/Facebook; QA audiovisual 21/21, duración medida 89.83 s. El MP4 referido no aparece en el árbol: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. El ID se anotó como no encontrado en el canal el 12-nov; existe riesgo de duplicado si se intenta volver a cargar.
- Main registra 2026-11-07_inter-nubes-pesan con video_id 4Qpl17Ts_vI, publicación pública programada para 12-nov 07:00 CDMX y registros de TikTok/Facebook. No hay salida/MP4 en el árbol: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- No se encontró el campo historial_youtube en la búsqueda de código del repositorio. Los IDs anteriores sí aparecen en data/publicaciones; no se borró, canceló ni reprogamó nada.

### Lote 5–7 nov: JSON vigente y horario

Los doce project_id, fecha_objetivo, slot_local y slot_cesta coinciden con data/horario_semana_2026-11-01_07.json. Los valores de esta tabla se releen de narrative_qa en cada storyboard; sustituyen la tabla previa de este control que decía 4 PASS / 8 FAIL:

| Project ID | narrative_qa.status | score |
|---|---:|---:|
| 2026-11-05_kids-dia-en-venus | PASS | 88 |
| 2026-11-05_comida-palomitas | FAIL | 82 |
| 2026-11-05_inter-arboles-se-comunican | FAIL | 78 |
| 2026-11-05_inter-rayo-globular | FAIL | 81 |
| 2026-11-06_kids-ballena-azul-corazon | FAIL | 80 |
| 2026-11-06_comida-aguacate-negro | FAIL | 79 |
| 2026-11-06_inter-ranas-congeladas | FAIL | 83 |
| 2026-11-06_inter-arena-cantante | PASS | 94 |
| 2026-11-07_kids-huesos-bebe | FAIL | 82 |
| 2026-11-07_comida-hielo-caliente | FAIL | 81 |
| 2026-11-07_inter-pulpo-suenos | FAIL | 72 |
| 2026-11-07_inter-nubes-pesan | FAIL | 78 |

Resultado vigente: 2 PASS y 10 FAIL, no 4 PASS y 8 FAIL. No se repitió lectura narrativa ya registrada; se conservaron los JSON actuales. Todos los storyboards tienen los siete checks explícitos y critical_flags coherentes con su status. Los dos PASS no pasan la compuerta estructural.

Revisión estática de estructura: 0/12 aptos. Los doce tienen 7–9 escenas, cortinilla de 6 s, duración total 75–90 s, approved_assets=[] y export.render_status=NOT_GENERATED; no se encontraron asset_filename, asset_type ni rutas de medios. En las escenas faltan los seis campos narrativos exigidos por el validador: dramatic_beat, scene_function, causal_bridge_from_previous, question_state, reason_to_continue y new_information. El storyboard canónico de árboles sí corresponde a redes micorrícicas comunes y Karst et al. 2023; no se marca desajuste temático. Su FAIL 78 proviene de la apertura genérica. La variante de respiración nocturna permanece como artefacto distinto en cola/bloqueados.
El storyboard de pulpo conserva un desajuste de fuente: la fuente primaria citada corresponde a Octopus laqueus, no a Octopus insularis; se mantiene FAIL 72. El slot 2026-11-07 17:45 sigue siendo exactamente 2026-11-07_inter-nubes-pesan. extra-nubes-pesan es material de origen, no un segundo proyecto.
No existe copia de estos doce IDs en cola/entrada ni estado Grok. Las variantes ya presentes en cola/bloqueados no se mezclan con los canónicos ni se mueven.

### Backlog interdiario 19–28 nov

Se releen los 16 storyboards actuales; la cifra previa de 15 era incompleta. La narración no cambió y se conservaron los QA ya registrados:

| Fecha | PASS | FAIL |
|---|---|---|
| 19-nov | dato-dia-luz-dos-manos-oro-poroso 91; dato-estrella-dentro-de-estrella 90 | — |
| 20-nov | dato-dia-atlantico-humedad-sapropeles 91 | dato-marea-cerebral-en-sueno 82 |
| 21-nov | fentale-metano-sin-erupcion 90 | homo-erectus-selva-tropical 83; pulsar-gamma-reticulo 83 |
| 22-nov | yubarta-genoma-soplo 90 | bao-estrella-fusion-andromeda 84; genes-estatura-etapas 72; voyager-1-un-dia-luz 83 |
| 23-nov | — | supersequias-722-eventos 82; tropical-biodiversity-turnover 82 |
| 27-nov | dato-pav1-bacteriofago 90; dato-registros-intermareales-1950s 90 | — |
| 28-nov | llantas-hielo-albedo 90 | — |

Total: 8 PASS y 8 FAIL. Ninguno se promueve en esta pasada: no se ejecutó el validador oficial sobre esos archivos y no hay recepción Grok confirmada. El caso 2026-11-18_dato-catorce-campos-hidrotermales sigue FAIL 68 y su ESTADO_EJECUCION.md ya dice BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION. 2026-11-18_dato-kuroshio-puente-atmosferico conserva PASS 90 y validador estructural CI exitoso, pero DOI pendiente.

### Registro QA legacy y proyectos no preparados

Se agregaron únicamente metadatos narrative_qa a 32 storyboards fechados del 24–31 oct que carecían de revisión independiente. Cada uno quedó FAIL, score 0, review_basis=lectura_en_frio_solo_narracion, los siete checks false y critical_flags=[REVISION_INDEPENDIENTE_AUSENTE]. La nota aclara que no se realizó lectura en frío; no se inventó una revisión. No se tocaron narraciones, claims, fuentes, contratos ni estados editoriales. Commit: b2f8638a3aa20aaa9bc56fcbbc8c1285c8e1f00e. La falta de narrative_contract permanece como bloqueo adicional.
Los ocho artefactos sin prefijo de fecha siguen sin narrative_qa y no se tratan como proyectos de horario: 2026-11-xx_kids-flamencos-rosas_RESPALDO, demo-001, guiones_lote_01 y lote01-01 a lote01-05. Se conservan sin promoción. Las exclusiones expresas del lote 5–7 nov no se modificaron.

### Dispatch, procesador, registro y Actions

- .github/workflows/capcot-grok-dispatch.yml escucha cambios en cola/entrada/*.json; su selector usa find -maxdepth 1 y filtra rutas raíz. La única entrada vigente es anidada y por eso NOT_DISPATCHABLE. Los dos proyectos del 30-nov no están en cola: NOT_DISPATCHABLE.
- scripts/procesar_cola.py recoge JSON planos y storyboard.json anidados a un nivel, pero filtra por el prefijo de fecha del archivo/directorio. Por defecto usa la fecha CDMX actual; el argumento --fecha permite una fecha arbitraria y no valida que fecha_objetivo coincida con el prefijo. No procesa históricos automáticamente, pero no está limitado de forma inmutable a hoy.
- Corrección del addendum de registro: el scripts/registro_editorial.py actual usa rglob para los storyboards a distintas profundidades e incluye una función handoffs_grok_inbox en su salida. Por tanto, la afirmación de que el script actual no recorre handoffs ni profundidades superiores a un nivel está desactualizada; la inspección directa de handoffs sigue siendo necesaria para distinguir marker de receipt.
- Último run relevante de dispatch: run 147, ID 41306776689, 1-nov 06:29 CDMX, FAILURE. Error literal: “Falta configurar GROK_WEBHOOK_URL.” En ese run faltaban GROK_WEBHOOK_URL y GROK_WEBHOOK_TOKEN; solo se registran los nombres. El workflow actual trata el webhook como opcional y no hay ejecución reciente de dispatch que pruebe entrega.
- Último CI relevante: run 46526348748, 30-nov, SUCCESS, commit c4542dd. Comando exacto: python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json. Resultado: OK. No incluyó --check-doi; acredita estructura, no verificación Crossref/DOI. ESTADO_EJECUCION.md de Kuroshio ya registra ese run y mantiene DOI pendiente. No se dispararon workflows.

### PR abiertos y contratos

| PR | Origen → destino | Estado | Revisión |
|---|---|---|---|
| #3 | feature/capcot-video-discovery-continuity → main | OPEN / DRAFT / NOT MERGED | 736 archivos; contiene cambios de storyboards, cola, ledger, workflows y contratos. Es la rama auditada; no se integra automáticamente. |
| #4 | fix/robot-frame-location-20261113 → feature/capcot-video-discovery-continuity | OPEN / NOT MERGED | Solo estado documental del paquete robot; sus afirmaciones no sustituyen cola/estado. |
| #6 | fix/supervisor-guardia-20261113 → feature/capcot-video-discovery-continuity | OPEN / NOT MERGED | Supervisor genérico; no cambia el selector CAPCOT. |
| #7–#9 | dependabot/* → main | OPEN / NOT MERGED | Actualizaciones de acciones; no cambian el selector CAPCOT en los diffs revisados. |
| #13 | trabajador/11 → main | OPEN / NOT MERGED | Documento de auditoría; no integra cambios de storyboard. |
| #14 | chatgpt/quasar-audit-fixes-20261115 → main | OPEN / NOT MERGED | Añade asset_filename a las ocho escenas, conserva QA histórico FAIL/82 y no ejecuta --check-doi. Conflicto con el contrato de preproducción; no apto. |
| #15 | fix/capcot-map-coordinate-types-20261122 → feature/capcot-video-discovery-continuity | OPEN / NOT MERGED | Endurece coordenadas; la rama feature actual ya contiene validación de booleanos, bounds y comprobación HTTPS de DOI. No se hace merge. |

### Datos, documentos y ejecución

- data/temas_del_dia.json y data/estilos_usados.json siguen con último registro 28-oct; data/rotacion.json, tendencias_estilos.json y cola.json están alrededor del 31-oct; data/horarios.json de feature llega al 9-nov y publicaciones.json al 1-nov. Main está más actualizado (horarios 23-nov, rotacion 21-nov y publicaciones 24-nov), pero tampoco es una fuente completa de los slots del 30-nov. Los archivos históricos de horario semanal 1–7 nov se usaron solo para validar ese lote.
- docs/LINEAS_TEMATICAS.md conserva una recomendación antigua de 70–90 s y cupo sugerido de tres cápsulas; Plan Maestro y validador vigentes fijan 75–90 s y la capacidad actual de cinco. Se registra como contradicción documental; no se modifica.
- No se detectó cambio oficial nuevo de API que active la revisión de integraciones; no se hizo investigación de APIs.
- No hubo runtime local ni checkout ejecutable. La revisión estructural de los proyectos sin CI fue estática; el único resultado de validador ejecutado citado arriba es el CI de Kuroshio, sin --check-doi.

### Resultado del run

- Cero promociones y cero nuevos handoffs.
- Cero archivos de estado Grok creados o modificados.
- Cero cambios en data/*.json, main, workflows, secretos o permisos.
- No se generaron cápsulas, frames, imágenes, voz, audio, video, renders ni publicaciones; no se consumieron créditos.
- Único cambio de storyboards: 32 objetos narrative_qa FAIL/0 por ausencia de revisión independiente, sin tocar contenido editorial.


## Addendum de revalidación de cola, programación y CI — 2026-11-30 17:56 CDMX

### Estado de rama, CI y PRs

- Corte anterior auditado: HEAD `69cbba9ee2c6ab866ee119399a67b741339dd66d`; `main` observado en `6397fbd9`. Antes de esta actualización documental, la comparación daba 1,721 commits ahead y 647 behind. PR #3 sigue draft/open y `mergeable=false`, con 758 archivos en su diff; 13 son `data/*.json`. No se hizo merge ni se escribió en main o en data. El diff del commit `69cbba9` mostró únicamente el control de cola; no aparecieron nuevos storyboards después del corte 16:42. El radar recibió un addendum documental separado (commit `e4f7f79a103bc48a8d6ea4bee7c13b1d977795ff`).
- El HEAD anterior no tenía status checks ni runs asociados. El último run estructural exitoso observado, #46526348748 sobre `c4542dd`, validó Kuroshio sin `--check-doi`; no acredita DOI ni valida los dos storyboards del 30-nov.
- PR #15: Semgrep run #45310165026 terminó FAILURE: 26 hallazgos bloqueantes, 1,104 archivos y 360 reglas; las pruebas unitarias siguen sin evidencia de ejecución. PR #13 continúa abierto; su informe Groq enumera líneas del storyboard y hallazgos de estructura/DOI, pero no acredita lectura ciega solo de narración, no registra `review_basis` ni los siete checks requeridos. PR #14 continúa abierto; añade `asset_filename` a 8/8 escenas, conserva el QA histórico FAIL/82 y no aporta nueva auditoría independiente. Issue #11 permanece abierto. PR #12 está cerrado sin merge. No se fusionó ni cerró ningún PR/Issue.

### Paquetes de main con programación preexistente (solo lectura)

- `2026-11-30_silicio-aromatico`: `programacion.json` declara `publish_at=2026-11-30T23:15:00Z` (17:15 CDMX) y `estado=programado_private_hasta_hora`; la hora ya había transcurrido al corte 17:56. Main contiene storyboard y copia anidada en `cola/entrada/2026-11-30_silicio-aromatico/storyboard.json`, con el mismo blob SHA. La ruta anidada no satisface el selector de raíz (`cola/entrada/*.json`, `find -maxdepth 1`): `NOT_DISPATCHABLE`. `cola/estado`, `salidas/qa.json`, `salidas/metadata.json`, `proyectos/.../capsula.mp4`, la copia de MP4 en cola y el primer frame devolvieron 404. El storyboard tiene 7 escenas, 118 palabras, 82 s, no contiene `narrative_qa`, sí 7 `asset_filename` y `export.filename`. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `RECEPCION_GROK_NO_CONFIRMADA`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No se encontró `video_id` ni registro de publicación que confirme que salió; no se infiere publicación por haber pasado la hora.
- `2026-11-23_animal-cher-ami`: su metadata fija el hueco `2026-11-30 23:30 America/Mexico_City` (`2026-12-01T05:30:00Z)) y anota orden de Mj del 23-nov. Main contiene storyboard y metadata, pero no entrada, estado Grok, salida, MP4 ni primer frame en el árbol. El storyboard tiene 6 escenas, 211 palabras y 88 s objetivo; metadata declara 86.33 s medidos. No contiene `narrative_qa`, sí 6 `asset_filename` y `export.filename`; `mp4_es` apunta a una ruta local no verificable en GitHub. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `NOT_DISPATCHABLE`, `RECEPCION_GROK_NO_CONFIRMADA`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No cancelar, duplicar ni alterar la programación existente.
- `main:data/publicaciones.json` contiene 62 registros y ninguno con fecha 30-nov/1-dic. El snapshot `data/miniaturas_auditoria_2026-11-21.json` conserva IDs antiguos programados hasta 29-nov 19:00 CDMX (ya pasado al corte); no aparece un video_id actual para Silicio o Cher Ami. No se localizó un archivo con nombre exacto `historial_youtube`; `scripts/registro_editorial.py` reconcilia `main:data/publicaciones.json`, `main:data/rotacion.json` y metadata/programación de proyectos. La publicación de ambos paquetes sigue sin confirmación verificable.

### Staging, backlog y recepción

- Los dos borradores de feature con fecha objetivo 30-nov permanecen sin promoción: Rapaces conserva FAIL/82 y conflicto exacto de 07:00 con el video de main `OBhUXGQVEm0`; Líquenes conserva PASS/93, pero no tiene `slot_cesta` y no hay capacidad libre. No se repitió PASS ni se modificó narrativa.
- Relectura de los 12 IDs del lote 5–7-nov: 2 PASS vigentes (Venus 88; Arena 94) y 10 FAIL. Los 12 archivos `cola/estado/<id>.json` devolvieron 404; no se promovió ninguno. El backlog interdiario 19–28-nov sigue en 16 proyectos, 8 PASS/8 FAIL; el diff posterior al corte no modificó storyboards.
- Inventario vigente: 98 storyboards en `proyectos/`, 0 archivos JSON en `cola/estado/` y una sola copia histórica anidada en `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`. Esa copia tiene narrative QA PASS/90, 9 escenas, 210 palabras, `approved_assets=[]` y `render_status=NOT_GENERATED`; su estado individual devolvió 404 y la ruta anidada no la selecciona el workflow. No hay paquete `DISPATCHABLE` acreditado.
- El run histórico #41306776689 registró `GROK_WEBHOOK_URL` ausente. No se inspeccionaron valores ni se consultó el estado actual de secretos; el workflow ofrece buzón como fallback, pero no existe recibo individual. No se creó ni modificó `cola/estado`.

Resultado de esta pasada: se actualizaron únicamente briefs documentales en la rama feature; no hubo cambios en `main`, `data/*.json`, storyboards, cola, estados Grok, secretos o permisos. No se disparó dispatch, no se enviaron payloads, no se generaron medios, no se publicó/programó contenido y no se consumieron créditos.


### Errata de comparación PR #3 posterior a los addenda

La comparación posterior a los dos commits documentales confirma: `main HEAD=9d7a3f6d910cf852652e7cff652db3a3cd08c566`; `merge-base=6397fbd9cc615040c14dfca6f0c08a5456408974` (también el `base_sha` actual del PR #3); `feature HEAD=72850d8dc504a558c535e1f0417005c6aef1e4c2`; 1,723 commits ahead y 647 behind. La mención previa de `6397fbd9` como “main observado” corresponde al merge-base/base del PR, no al HEAD actual de main. PR #3 continúa abierto, draft y no mergeable; no se hizo merge.


### Registro de commits documentales y estado final de rama

- Brief radar: `e4f7f79a103bc48a8d6ea4bee7c13b1d977795ff` y corrección de precisión `3ff1c45f99f992d088dcbe3944528efe4d098722`.
- Brief control: `72850d8dc504a558c535e1f0417005c6aef1e4c2` y errata de comparación `92dfc4ae1ac10f02c9a7303069108471bcc63038`.
- Los cuatro commits modificaron únicamente los dos briefs documentales, usaron `[skip ci]` y fueron leídos de vuelta. Los cuatro quedaron sin workflow runs ni status checks; no se disparó CI ni dispatch.
- Último estado consultado antes de este postscript: feature HEAD `3ff1c45f99f992d088dcbe3944528efe4d098722`; main HEAD `9d7a3f6d910cf852652e7cff652db3a3cd08c566`; merge-base/PR #3 base `6397fbd9cc615040c14dfca6f0c08a5456408974`; 1,725 ahead y 647 behind. PR #3 sigue abierto, draft y no mergeable.


## Revalidación de cierre 2026-11-30 20:05 CDMX

### Inventario y cambios desde el corte anterior

- HEAD de feature observado antes de este postscript: 96be28c5c2df8385f7c9aa31e468a9b50b2f86b2. El radar recibió una revalidación documental y una corrección del PII editorial de Cell; el último commit del radar es 96be28c. La comparación desde el corte 72850d8 no muestra cambios en proyectos, cola, salidas, handoffs ni data. No apareció ningún storyboard nuevo.
- HEAD de main: f98547780bc5997e565419879a06d55de59d7068. El avance posterior al corte 9d7a3f6 fue documental/métrico; no cambió proyectos, cola, salidas, data ni programación.
- Inventario feature: 98 storyboards en proyectos/, 0 JSON en cola/estado/, 1 copia histórica anidada en cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json, 28 storyboards bajo cola/bloqueados/ y 560 rutas bajo salidas/. Hay 1 marcador en handoffs/grok_inbox/. El marcador no es recibo de Grok.
- Resultado por proyecto: RECEPCION_GROK_NO_CONFIRMADA para los 98 storyboards porque no existe estado individual. La única copia de entrada sigue NOT_DISPATCHABLE: está anidada y el selector del workflow busca solo cola/entrada/*.json con find -maxdepth 1. No hay entrada raíz ni paquete DISPATCHABLE acreditado.
- Los 12 IDs del lote 5–7-nov permanecen en 2 PASS y 10 FAIL; sus 12 estados individuales siguen 404. El backlog interdiario 19–28-nov permanece en 16 proyectos, 8 PASS y 8 FAIL. No hubo cambios de narración y no se repitió QA.
- No se modificó data/*.json.

### QA narrativo en frío: independencia comprobada por cronología

Se resolvió la duda del corte anterior sobre la separación del redactor y auditor. Los commits muestran una pasada posterior y separada; la narración actual coincide exactamente con la versión revisada:

- Líquenes: borrador inicial 27-nov 14:14Z; commit de QA 27-nov 18:36Z. El objeto conserva review_basis=lectura_en_frio_solo_narracion, reviewer_role=auditor_independiente, score 93 y siete checks true. La narración no cambió después de ese QA. PASS vigente; no se repite.
- Rapaces: borrador inicial 27-nov 02:23Z; commit de QA 27-nov 08:04Z. El objeto conserva review_basis=lectura_en_frio_solo_narracion, score 82 y FAIL por giro_cientifico_explicado=false, con flag GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO. La narración no cambió después de ese QA. FAIL vigente; no se reescribe ni se repite.

### Compuertas de los dos borradores del 30-nov

- Líquenes: 199 palabras, 8 escenas, 78 s de escenas + 6 s de cortinilla = 84 s; voz es-MX-JorgeNeural +7%, -2Hz; prompt_base presente dentro de visual_identity; approved_assets=[]; export.render_status=NOT_GENERATED; publicacion.status=PENDIENTE_DECISION_GROK. ESTADO permanece BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION. Falta slot_cesta y la ventana 16:30–18:00 ya tiene el paquete preexistente Silicio a las 17:15. No se promueve.
- Rapaces: 182 palabras, 8 escenas, 78 s de escenas + 6 s de cortinilla = 84 s; voz y prompt_base presentes; approved_assets=[]; export.render_status=NOT_GENERATED; publicacion.status=PENDIENTE_DECISION_GROK; ESTADO permanece BORRADOR. El DOI 10.3389/fevo.2026.1922294 quedó verificado con Crossref REST: status=ok, título y fecha 26-nov coinciden con la página primaria de Frontiers. Aun así, narrative_qa es FAIL/82 y slot_local 07:00 coincide exactamente con el paquete de main Tiresias; clasificación CONFLICTO_DE_SLOT_ENTRE_RAMAS. No se promueve.
- Para ambos, el cálculo temporal y los campos fueron inspeccionados, pero no se ejecutó el validador estructural real en estos dos proyectos. El run de Kuroshio no sustituye esa prueba ni verifica DOI. No se crea cola/entrada.

### Main: programación y producción preexistentes

- 2026-11-30 Tiresias ocupa 07:00 y conserva el video_id OBhUXGQVEm0 en el plan semanal. Rapaces tiene conflicto exacto de fecha y slot.
- 2026-11-30_silicio-aromatico conserva publish_at=2026-11-30T23:15:00Z (17:15 CDMX), status privado y sin video_id. Es procesamiento/programación preexistente: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. Su estado individual devolvió 404: RECEPCION_GROK_NO_CONFIRMADA.
- 2026-11-23_animal-cher-ami conserva publishAt=2026-12-01T05:30:00Z (23:30 CDMX). Su mp4_es apunta a una ruta local fuera del árbol: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. No se halló estado Grok individual: RECEPCION_GROK_NO_CONFIRMADA. Clasificación PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR; no cancelar ni duplicar.
- data/publicaciones.json conserva 62 registros y ninguno del 30-nov/1-dic. No existe archivo con nombre exacto historial_youtube. El snapshot de miniaturas conserva IDs antiguos hasta 29-nov 19:00; no acredita publicación de Silicio o Cher Ami. No se infiere recepción ni publicación por la hora programada.
- No hay slot libre en las ventanas activas del 30-nov: 07:00 está ocupado, 16:30–18:00 contiene Silicio y el slot fijo 23:30 está programado para Cher Ami.

### Actions, Issues y selector

- Trabajador de cola #46512101136 terminó success, pero su log dice literalmente “[trabajador] sin trabajo en cola.” No hubo procesamiento.
- Validación Kuroshio #46526348748 terminó success; verificó storyboard textual y ausencia de medios declarados. No usó --check-doi y no valida Líquenes ni Rapaces.
- Gitleaks #46545925877 terminó success. Semgrep #46545925967 terminó failure con 40 hallazgos bloqueantes. El paso de carga SARIF quedó skipped y no hay artefacto SARIF. La consulta de code-scanning por API y por interfaz fue rechazada por el conector; no se obtuvieron ubicaciones individuales y no se aplicó ninguna corrección a ciegas.
- PR #3 sigue open/draft, mergeable=false, 1,727 commits y 758 archivos en el diff. El commit documental del radar produjo PR run #46560763424, success. No hubo merge.
- El último capcot-grok-dispatch conocido (#41306776689) falló al comprobar GROK_WEBHOOK_URL ausente. La comprobación terminó antes de verificar GROK_WEBHOOK_TOKEN; su estado no se infiere. No hubo dispatch ni payload.
- Issue #16 sigue open y sin etiqueta de cola. Sus tareas requieren re-subir/publicar material o comunicación externa, acciones no autorizadas en esta pasada. El snapshot métrico menciona el Short de Pancho, pero no contiene URL/video_id. La búsqueda pública no encontró una coincidencia exacta del canal; los resultados de terceros son antiguos y no se sustituyeron como evidencia. No se re-subió ni publicó nada.
- La ruta de dispatch sigue limitada a profundidad 1; el marcador histórico de handoff no prueba recepción. No se modificó workflow, estado Grok, secreto, permiso ni programación.

### Resultado de esta pasada

EJECUTADO: revalidación de inventario, comparación de árboles, revisión de Actions/Issues, comprobación de independencia de QA, verificación Crossref de Rapaces y actualización del radar documental.

VERIFICADO: ningún proyecto/cola/salida/data cambió desde el corte anterior; los dos QA existentes siguen válidos y sin cambios de narración; no existe slot autorizado libre; no hay recepción Grok individual.

PENDIENTE: validador estructural real para los dos borradores; detalle de los 40 hallazgos Semgrep porque no se publicó SARIF; configuración de GROK_WEBHOOK_URL; decisión externa de Issue #16. No se disparó workflow ni dispatch, no se enviaron payloads, no se generaron medios, no se publicó ni programó contenido y no se consumieron créditos.


## Revalidación puntual — 2026-11-30 22:59 CDMX

### Cambios desde el corte 20:05

- Feature HEAD observado antes de esta nota: `9453fd93ca4bbcb1ac13c80627e45928c8f811e3`. Sus tres commits más recientes modificaron únicamente briefs documentales; no aparecieron cambios nuevos en `proyectos/`, `cola/`, `salidas/` ni `data/`. Main HEAD observado: `45404bc195579ef71313e2658eeeac16badf5fdb`; contiene el reporte diario y conserva el paquete Silicio y la parrilla semanal.
- No se creó storyboard nuevo. No se ejecutó el workflow, no se envió payload, no se creó ni editó `cola/estado/`, no se promovió nada y no se modificó `data/*.json`.

### Compuertas individuales de los dos borradores del 30-nov

- `2026-11-30_liquen-gen-cereales`: el QA PASS/93 permanece vigente; revisión independiente GPT-6 del 27-nov, `review_basis=lectura_en_frio_solo_narracion`, siete checks true y flags vacías. No se repitió porque la narración no cambió. 199 palabras, 8 escenas, 78 s de escenas + 6 s de cortinilla = 84 s. Voz y prompt_base presentes; `approved_assets=[]`; `render_status=NOT_GENERATED`; publicación pendiente. Estado conservado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`.
- `2026-11-30_rapaces-clima-reino-unido`: QA FAIL/82 permanece vigente; `giro_cientifico_explicado=false` y flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`. No se reescribió ni se repitió. 182 palabras, 8 escenas, 78 s + 6 s = 84 s. Voz, prompt_base, `approved_assets=[]`, `render_status=NOT_GENERATED` y publicación pendiente.
- Para ambos proyectos, las consultas exactas a `cola/estado/<project_id>.json`, `cola/entrada/<project_id>.json`, `salidas/<project_id>/` y `cola/bloqueados/<project_id>/` devolvieron 404. Se conserva `RECEPCION_GROK_NO_CONFIRMADA`; no se crea ni edita estado Grok. La ausencia de entrada raíz impide DISPATCHABLE. No se ejecutó el validador estructural real para estos dos proyectos; el run Kuroshio no lo sustituye. Las marcas previas `VERIFICADO_CROSSREF` de los storyboards se conservan como evidencia previa; la consulta directa de Crossref no pudo repetirse por el fallo DNS de esta pasada y la página Nature redirigió a IdP.

### Revalidación de programación en main

- `planes/2026-11-29_semana.md` confirma para el lunes 30: Tiresias a las 07:00 (video_id `OBhUXGQVEm0`), y la paloma de 1918 a las 23:30 en TikTok. La entrada feature Rapaces a las 07:00 tiene conflicto exacto con Tiresias.
- `2026-11-30_silicio-aromatico/programacion.json` conserva `publish_at=2026-11-30T23:15:00Z` (17:15 CDMX), privado/programado. La ventana activa 16:30–18:00 ya contiene ese paquete; Líquenes a las 17:00 no tiene hueco seguro.
- `2026-11-23_animal-cher-ami/metadata.json` conserva `publishAt_utc=2026-12-01T05:30:00Z` (30-nov 23:30 CDMX). El campo `mp4_es` apunta a `/workspace/capcot_main/...`, fuera del árbol GitHub: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No cancelar ni duplicar.
- `data/publicaciones.json` conserva 62 registros y ninguno con fecha 30-nov/1-dic. La búsqueda de código de `historial_youtube` devolvió cero archivos. La parrilla semanal y los `metadata.json` son la evidencia disponible; no se infiere publicación a partir de un horario privado.

### RSS, Trends y candidatos

- La consulta directa de los diez RSS de `scripts/tendencias.py` y Google Trends RSS México, mediante la ruta de red del contenedor, devolvió en cada endpoint: `urllib.error.URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. Es fallo DNS del ejecutor, no prueba de caída de las fuentes.
- El respaldo HTML oficial de Google Trends México abrió: 188 tendencias totales, 25 visibles. «sismo hoy» apareció como señal; no se usó como evidencia científica.
- El radar añadió dos reservas con URL primaria oficial: ozono antártico (ESA/Copernicus, 26-nov; área y profundidad deben distinguirse) y BepiColombo (ESA, 23-nov; actualización operacional, no paper). La posible investigación sobre el cambio del régimen tectónico permanece `PENDING_SOURCE` por Crossref/resolvedor inaccesibles. Euclid/quásar y Hera/DART se marcaron `NO_DUPLICAR` por paquetes ya presentes. Los dos titulares de ScienceDaily sobre Princeton y xantana se excluyeron como «recientes»: sus artículos originales son de abril de 2026.

### Actions, Issues y límites

- Última validación CAPCOT consultada: run `46526348748`, success, limitado a Kuroshio. No valida Líquenes ni Rapaces. El run exitoso de PR #3 `46560763424` no sustituye el validador de esos proyectos. No se disparó ningún workflow en esta pasada.
- PR #3 sigue open/draft y no mergeable; conserva un diff amplio con cambios a `data/*.json`, por lo que no se integra. Issue #16 sigue open y pide reenvíos, resubidas y publicaciones externas; no se realizaron.
- El último dispatch conocido falló por `GROK_WEBHOOK_URL` ausente; el estado de `GROK_WEBHOOK_TOKEN` no se infiere porque el paso no llegó a comprobarlo.

Resultado: inventario y slots revalidados; dos QA existentes conservados sin repetición; ningún paquete apto para promoción; ninguna recepción Grok confirmada; radar actualizado con las novedades y límites de evidencia de esta pasada.
