# Control de cola CAPCOT — 2026-12-09

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**Corte:** 2026-12-09, 06:03–06:20 CDMX  
**Tipo:** auditoría de staging, backlog y handoff. No se generaron medios ni se publicó.

## 1. Fecha actual y ocupación

- Existe `docs/briefs/2026-12-09_RADAR_CAPCOT.md`; se enriqueció con páginas primarias individuales de tardígrados y cooperación hongo-bacteria. El radar sigue siendo investigación preliminar, no selección ni paquete.
- En la rama feature hay **0** storyboards con ID `2026-12-09`; el último storyboard de proyectos es `2026-12-03_bennu-fosfoesteres`.
- En `main` existe `proyectos/2026-12-09_eliade-ano-nuevo-crea-mundo/storyboard.json` (blob `a869762ee9bcde957ad773dafe3b3ee04cc74d05`). No contiene `fecha_objetivo`, `slot_local` ni campo equivalente de ventana. Por tanto, no se puede certificar que el slot del 9-dic esté libre ni declarar conflicto exacto de fecha+slot: **SLOT_NO_RECONCILIABLE_MAIN_SIN_SLOT_LOCAL**. No se crea storyboard en feature ni se reserva slot.
- No se encontraron salidas ni registros de publicación del 9-dic en main o feature.

## 2. Inventario de staging y recepción

Inventario de la rama feature:
- `proyectos/`: 99 storyboard JSON.
- `cola/entrada/`: cero JSON planos; un único paquete anidado, `2026-11-09_dato-robot-ensambla-orbita/storyboard.json`.
- `cola/estado/`: directorio/archivos ausentes (0 estados).
- `cola/bloqueados/`: 168 rutas/elementos.
- `salidas/`: 560 rutas/elementos; sin salida fechada 2026-12-09.
- `docs/briefs/`: 96 rutas/elementos; radar 9-dic presente.
- `publicaciones/`: directorio ausente; `data/publicaciones.json` consultado en solo lectura.

Para los 99 storyboard de proyectos, la ausencia completa de `cola/estado/<project_id>.json` implica **RECEPCION_GROK_NO_CONFIRMADA**. No se crearon ni modificaron estados Grok.

### Paquete heredado 2026-11-09

- Ruta anidada `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`.
- **NOT_DISPATCHABLE:** el workflow escucha `cola/entrada/*.json`; el selector manual busca `-maxdepth 1`. El paquete está un nivel más profundo y no es candidato de ese selector.
- Marker `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json`: `status=pending`, `receipt_id=repo-2026-11-09_dato-robot-ensambla-orbita-7ea62b5e0081`. Esto es un marker de buzón, no acuse de lectura por Grok.
- El estado individual sigue ausente: **RECEPCION_GROK_NO_CONFIRMADA**. No se redispatcha ni se mueve.

## 3. Revisión narrativa del backlog 5–7 nov

Se releeyeron los 12 storyboard de la instrucción de auditoría vigente y se cotejaron sus valores machine-readable con el control del 8-dic. Resultado sin cambios:

| Project ID | QA | Score | Blob actual |
|---|---:|---:|---|
| 2026-11-05_kids-dia-en-venus | PASS | 88 | `3660c16f866d6ec74471e6ad88e640ea7df7df1d` |
| 2026-11-05_comida-palomitas | FAIL | 82 | `8c913dc8ad16b005735da9ebe882206d285c96bf` |
| 2026-11-05_inter-arboles-se-comunican | FAIL | 78 | `05618f1d5d2cd8f713ee43ac802bcfb04bb9bb1d` |
| 2026-11-05_inter-rayo-globular | FAIL | 81 | `5cd02d9a5d21ecdbd416a2858e433395cb9acc63` |
| 2026-11-06_kids-ballena-azul-corazon | FAIL | 80 | `37eda55883011c0f7a2ec022c43e880d33b58313` |
| 2026-11-06_comida-aguacate-negro | FAIL | 79 | `d63b2afcbf22a579b7d5d8ced11265aca8b3dc2a` |
| 2026-11-06_inter-ranas-congeladas | FAIL | 83 | `84585c042be07fa1ea52f1c9de310e83a1105f16` |
| 2026-11-06_inter-arena-cantante | PASS | 94 | `386ad015311e277782a09f82a72b7e1118b72e69` |
| 2026-11-07_kids-huesos-bebe | FAIL | 82 | `981f384d44db08469ef8290b988b96fd26bc4cd0` |
| 2026-11-07_comida-hielo-caliente | FAIL | 81 | `fe8baf47a0e97f4c3607a187f6bac5524546e875` |
| 2026-11-07_inter-pulpo-suenos | FAIL | 72 | `89080ebda22783403d5d8033d52c93dd00bc5fde` |
| 2026-11-07_inter-nubes-pesan | FAIL | 78 | `190090e434d16acb4126e83d86fea17ad6e8f4e6` |

Balance: **2 PASS / 10 FAIL**. Los dos PASS no se promueven: no hay verificación estructural completa, DOI/Crossref con `--check-doi`, ni compuertas de producción/slot acreditadas. Los diez FAIL permanecen fuera de cola. No se repitió QA ni se reescribió narración.

## 4. Últimos storyboards del backlog

Lectura en frío de narración concatenada ya existente, cotejada con el QA registrado:

| Project ID | QA existente | Score | Palabras de narración | Dictamen |
|---|---:|---:|---:|---|
| 2026-12-01_diversidad-resiliencia-bosques | FAIL | 78 | 196 | Giro científico no explicado suficientemente; stakes insuficientes. |
| 2026-12-01_elefantes-huerfanos-integracion-social | PASS | 88 | 189 | Pregunta, comparación, asociación social y límites de causalidad/generalización reconstruibles. |
| 2026-12-02_mineria-pm25-regional | FAIL | 78 | 188 | Contraste regional presente, mecanismo del giro no explicado. |
| 2026-12-03_bennu-fosfoesteres | FAIL | 43 | 147 | Apertura no in medias res, transiciones débiles, límite de evidencia ausente y payoff incompleto. |

Los cuatro tienen ocho escenas. No se repitió ni sobrescribió `narrative_qa`; el PASS de elefantes se conserva porque el registro existente satisface el umbral. No se ejecutó el validador estructural real en esta sesión; estos dictámenes no equivalen a aptitud de handoff.

## 5. Workflow y Actions

- Leído `.github/workflows/capcot-grok-dispatch.yml`: trigger por push limitado a `cola/entrada/*.json`; el selector manual usa profundidad 1. No procesa el paquete anidado de 9-nov.
- La consulta de Actions por rama muestra como run más reciente visible `validar-kuroshio.yml`, run `46526348748`, concluido success el 30-nov-2026 22:22:12Z. No es dispatch ni recepción Grok.
- No se disparó ningún workflow ni se envió payload.
- No se inspeccionaron valores de secretos. No se creó ni modificó `cola/estado/`.

## 6. Decisión de este corte

- **EJECUTADO:** inventario de proyectos, cola, bloqueados, estados, salidas, briefs, data y publicaciones; revisión de los 12 IDs 5–7 nov; lectura narrativa de los cuatro storyboards más recientes; inspección del workflow y Actions.
- **EJECUTADO y VERIFICADO:** actualización de `2026-12-09_RADAR_CAPCOT.md` con dos páginas primarias individuales, DOI declarados por Nature y corroboración PubMed. Commit `133e9462b99dccb9901b4a61dd17638876a46ef0`; blob releído `bfedabe05aac9674c9e4e5627a674a76496117ff`.
- **PENDIENTE:** Crossref/resolvedor para ambos DOI. Respuesta literal de la herramienta: `URL is not accessible via this tool`.
- **PENDIENTE:** slot 9-dic, porque el storyboard de main no declara `slot_local` ni `fecha_objetivo`.
- **NO PROMOVER:** no hay storyboard del 9-dic en feature; los paquetes anteriores no superan todas las compuertas; el único paquete en cola es NOT_DISPATCHABLE.
- **Sin cambios:** no se modificaron `data/*.json`, main, secretos, permisos, estados Grok, medios, publicaciones ni decisiones editoriales.

## Actualización posterior de investigación — 2026-12-09

- Se leyó `scripts/tendencias.py` para identificar los feeds oficiales configurados. No se ejecutó el script por ausencia de runtime conectado al repositorio.
- La apertura directa de Google Trends RSS México, ScienceDaily `top/science.xml` y Phys.org RSS devolvió literalmente `URL is not accessible via this tool`. Se consultó como respaldo la página oficial Google Trends Trending Now México (últimas 24 h) y páginas oficiales de ScienceDaily/NASA. Se identificó “telescopio espacial Nancy Grace Roman” con 500+ búsquedas como señal secundaria, sin forzarla como tema científico.
- Se añadió un quinto candidato al radar: intercambio energético del viento solar, *The Astrophysical Journal* 1013, 87, publicado 7-dic-2026; página primaria del editor y DOI declarado 10.3847/1538-4357/aeb260. Crossref/resolvedor sigue pendiente.
- **Segundo cambio ejecutado y verificado:** commit `7f516f0e03ec0cfbbfead807740c4b35f47458e4`; blob de lectura de vuelta `6883fd765444fb11cb028a0ce429d7e254a93e8d`. El radar conserva cinco candidatos y la decisión NO_CREAR_STORYBOARD.

## Vigencia de datos operativos — verificación adicional

Los JSON de `data/` se mantuvieron en solo lectura. Sus cortes no cubren el 9-dic:
- **Feature:** `data/rotacion.json` termina en 2026-10-31 (27 registros); `data/publicaciones.json` termina en 2026-10-31 (22 registros); `data/temas_del_dia.json` termina en 2026-10-28.
- **Main:** `data/rotacion.json` termina en 2026-11-21 (39 registros); `data/publicaciones.json` termina en 2026-11-24 (62 registros); `data/temas_del_dia.json` termina en 2026-10-28; `data/horarios.json` declara actualización 2026-11-23.
- **Implicación:** estos registros no prueban unicidad ni ocupación/liberación de un slot el 9-dic. El storyboard de main del 9-dic tampoco declara `slot_local`. La decisión NO_CREAR_STORYBOARD se mantiene; no se altera ningún JSON de datos.

## Precisión de la propuesta que aparece en main — 2026-12-09

Se inspeccionaron los archivos auxiliares del proyecto `2026-12-09_eliade-ano-nuevo-crea-mundo` en `main`:
- `metadata.json` declara explícitamente “PROPUESTA — no programar / sin render”; `storyboard.json` dice “PROPUESTA — sin render, sin subir, sin programar”.
- `guion.md` propone jueves 10-dic-2026 a las 12:00 CDMX. Esa hora no pertenece a las ventanas activas del calendario de main (mañana 06:30–07:30, tarde 16:30–18:00; 23:30 fijo). No existe `fecha_objetivo` ni `slot_local` estructurado; no se declara conflicto exacto de fecha+slot con el 9-dic.
- Existe `storyboard_montaje.json` (plan textual de ocho escenas), no un MP4 montado. `storyboard.json` y `storyboard_montaje.json` referencian `frames/scene_001.jpg`–`scene_008.jpg` y `export.filename=capsula.mp4`. No hay archivos de esos frames ni `capsula.mp4` dentro de la carpeta del proyecto; tampoco hay carpeta de salida para ese ID.
- Clasificación adicional: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. No se afirma render, montaje final, programación ni publicación. No tocar ni duplicar la propuesta de main.

## Hallazgo de producción preexistente: Bennu 3-dic en main

La búsqueda por ID en ambas ramas encontró que `2026-12-03_bennu-fosfoesteres` no está aislado en feature:
- **main/proyectos** y **main/cola/entrada** contienen el mismo storyboard, blob `bc93b433e5cfe9af736c59c9d7ff7121477fe983`.
- `main/proyectos/2026-12-03_bennu-fosfoesteres/programacion.json` y su copia de cola son idénticas (blob `d8f8260724dca01cb0b0b16fd87ec13bb7b222fd`): YouTube/TikTok, `publish_at=2026-12-03T23:15:00Z` = 17:15 CDMX, ventana `tarde`, estado `programado_para_publicar`. Es una programación previa, no prueba de publicación.
- La copia feature del mismo ID tiene narración de 147 palabras y `narrative_qa.status=FAIL`, score 43 (blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`); no declara `slot_local`. Por ello se marca **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se afirma `CONFLICTO_DE_SLOT_ENTRE_RAMAS` como hecho exacto porque falta el slot estructurado en feature; el par de slot queda **CONFLICTO_DE_SLOT_NO_DETERMINABLE**.
- La entrada de main está anidada bajo `cola/entrada/2026-12-03_bennu-fosfoesteres/`: **NOT_DISPATCHABLE** por el selector de profundidad 1. No se modifica ni se mueve.
- No existe `cola/estado/2026-12-03_bennu-fosfoesteres.json`: **RECEPCION_GROK_NO_CONFIRMADA**. No se crea estado.
- No hay `salidas/2026-12-03_bennu-fosfoesteres/`, `frames/scene_001.jpg`–`scene_008.jpg` ni `capsula.mp4` en el árbol para ese proyecto: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.
- La búsqueda de `historial_youtube` no devolvió archivo. `data/publicaciones.json` en main llega al 24-nov y no acredita publicación de Bennu. No se infiere si la programación del 3-dic se ejecutó, falló o sigue pendiente.
- **Decisión:** no redispatchar, no duplicar, no cancelar ni editar. La programación pasada y el resultado de publicación requieren verificación del sistema de publicación por el responsable; hasta entonces se conserva como procesamiento preexistente sin resultado confirmado.

## Revalidación de producción del lote 5–7 nov

Se inspeccionaron de nuevo los 14 sidecars sociales presentes en feature (siete proyectos × Facebook/TikTok), las rutas de `salidas/` en main y los registros de publicación disponibles:

| Proyecto | Facebook | TikTok | YouTube citado en sidecar |
|---|---|---|---|
| 2026-11-05_kids-dia-en-venus | PUBLICADO 7-nov 17:58; post `2544385142727016` | PUBLICADO 7-nov 17:00; post `7705488176793652481` | No declarado |
| 2026-11-05_comida-palomitas | PUBLICADO 8-nov 07:00; post `1167496802382795` | PUBLICADO 8-nov 07:00; post `7705593452003691794` | `zTP5akrGA9M`, sin reconciliación de estado |
| 2026-11-06_kids-ballena-azul-corazon | PROGRAMADO 11-nov 07:00; sin post_id confirmado | PUBLICADO 11-nov 07:00; post `7705594333574991122` | `wbFrlM2e_YE`, sin reconciliación de estado |
| 2026-11-06_comida-aguacate-negro | PROGRAMADO 10-nov 07:00; sin post_id confirmado | PUBLICADO 10-nov 07:00; post `7705594217136966920` | `nSS_q2tj2P0`, sin reconciliación de estado |
| 2026-11-06_inter-ranas-congeladas | PROGRAMADO 9-nov 07:00; sin post_id confirmado | PUBLICADO 9-nov 07:00; post `7705596671807245586` | `UBFuKBU3cx0`, sin reconciliación de estado |
| 2026-11-06_inter-arena-cantante | PUBLICADO 7-nov 17:58; post `2224920108452190` | PUBLICADO 7-nov 13:30; post `7705502155427368212` | `m4RqQRaz55k` público y `ztIkYcXB91U` descrito como programado 19:00; riesgo de ID antiguo pendiente |
| 2026-11-07_comida-hielo-caliente | PUBLICADO 11-nov 13:30 según `salidas/facebook.json` | PROGRAMADO 11-nov 13:30; post `7706905447424347393` | `HSgrnejAcaI`; snapshot YouTube: privacyStatus `private`, publishAt `2026-11-11T19:30:00Z` (13:30 CDMX), sin confirmación actual de publicación |

Clasificación de los siete: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No hay entrada plana dispatchable para ninguno; las copias de cola existentes son anidadas o están en bloqueados. Los sidecars referencian MP4 en rutas `/workspace/...` que no forman parte del árbol GitHub; para los siete aplica **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. En Hielo sí existe una carpeta `salidas/` con frames, QA y metadatos, pero no el MP4 binario dentro del árbol.

### Riesgo de IDs de YouTube

- No existe archivo `historial_youtube` en el árbol consultado.
- `data/publicaciones.json` de main (62 registros, último 24-nov) solo contiene coincidencia para Hielo: `HSgrnejAcaI`. No contiene los IDs de Popcorn, Ballena, Aguacate, Ranas o Arena.
- El snapshot de Hielo conserva `privacyStatus=private` y `publishAt` pasado; Arena conserva dos IDs, uno público y otro descrito como programado. Los IDs restantes aparecen en sidecars sin un estado YouTube reconciliado.
- Para los 12 IDs no hay archivos individuales en `cola/estado/`: **RECEPCION_GROK_NO_CONFIRMADA**. La existencia de sidecars, IDs o programación no sustituye el acuse Grok ni permite inferir publicación actual.
- Los cinco IDs restantes sin sidecars/producción hallada son inter-arboles, rayo globular, huesos de bebé, pulpo y nubes. Sus QA FAIL permanecen bloqueados o solo en proyectos; no se promueven.

No se abrieron cuentas externas ni se modificó, canceló o reprogramó ningún post. El estado de los IDs antiguos que no aparecen en el historial sigue sin poder confirmarse desde el repositorio.

## Paquete nuevo en main: Noctámbulos / Pachita (Issue #17)

Se inspeccionó el encargo abierto #17 (actualizado 8-dic 21:12Z) y se leyeron en frío, por separado, las narraciones concatenadas de ambos storyboards antes de consultar sus metadatos. Las fuentes adjuntas identifican el artículo de Ávalos-Flórez (2025) como análisis de representaciones/testimonios, no como validación clínica.

### Cápsula 1 — `2026-12-08_noctambulos-pachita-01`

- Blob: `8df3b44d51b411e38491de91b4a6da5f56d7ba59`.
- Lectura en frío: 204 palabras; 6 escenas.
- **FAIL / 71** — `review_basis=lectura_en_frio_solo_narracion`.
- Checks: `pregunta_central_reconstruible=true`, `apertura_in_medias_res=true`, `progresion_por_escena=true`, `transiciones_causales=true`, `giro_cientifico_explicado=false`, `limite_evidencia_explicito=false`, `payoff_cierre_apertura=false`.
- Flags: `GIRO_CIENTIFICO_NO_EXPLICADO`, `LIMITE_EVIDENCIA_NO_HABLADO`, `PAYOFF_INCOMPLETO`, `SEIS_ESCENAS_FUERA_DE_CONTRATO`.
- La narración abre con una acción concreta, pero el cierre anuncia la cápsula siguiente en vez de pagar la pregunta de apertura. La distinción entre tipos de testimonio aparece, pero no se dice que esos relatos no demuestran eficacia médica.

### Cápsula 2 — `2026-12-08_noctambulos-pachita-02`

- Blob: `0df2d1f4eff05dfa7bcecad260196da287f2e9a2`.
- Lectura en frío: 196 palabras; 6 escenas.
- **FAIL / 70** — `review_basis=lectura_en_frio_solo_narracion`.
- Checks: `pregunta_central_reconstructible=true`, `apertura_in_medias_res=false`, `progresion_por_escena=true`, `transiciones_causales=true`, `giro_cientifico_explicado=false`, `limite_evidencia_explicito=true`, `payoff_cierre_apertura=false`.
- Flags: `APERTURA_EXPOSITIVA`, `GIRO_CIENTIFICO_NO_EXPLICADO`, `PAYOFF_INCOMPLETO`, `SEIS_ESCENAS_FUERA_DE_CONTRATO`.
- Declara límites documentales y distingue descripción de comprobación médica, pero el estudio de 2025 solo se menciona: no se explica qué encontró ni cómo cambia la lectura de los testimonios.

### Estado estructural y handoff

- Ambos JSON están en `main/cola/entrada/<project_id>/storyboard.json`, un nivel anidado: **NOT_DISPATCHABLE** por el selector de profundidad 1.
- Ambos carecen de `narrative_qa`; la revisión independiente anterior se registra aquí porque **main es solo lectura** en este corte. No se escribieron campos QA en main.
- Ambos declaran seis escenas y `export.filename=capsula.mp4`; no hay frames, MP4, `salidas/<id>/`, `programacion.json` ni publicación para ninguno.
- No existen `cola/estado/<project_id>.json`: **RECEPCION_GROK_NO_CONFIRMADA**.
- La voz `Arroyo` coincide con el lock específico del issue #17. No se sustituye por JorgeNeural. El issue pide seis escenas, mientras el contrato maestro vigente pide 7–9; no se altera la decisión editorial en main. El paquete no se promueve ni se monta desde este rol.
- El issue #17 declara montaje pendiente y prohíbe publicar/programar sin autorización. No se enviaron mensajes a Muse ni se disparó workflow.

## Issues CAPCOT abiertos — corte 9-dic

- **#17 — Noctámbulos/Pachita:** actualizado 8-dic; guiones y fuentes entregados, montaje pendiente. QA frío de ambas narraciones FAIL (ver arriba); no se montó ni se publicó.
- **#16 — Pendientes Imaginantes 25-nov:** sigue abierto, sin comentarios. Pide 17 MP4, 10 resubidas TikTok y una subida Pancho EN. Son envíos/publicaciones externos; no se ejecutan sin autorización expresa y este run no abrió ni operó cuentas externas.
- **#11 — Auditoría cuásares:** sigue abierto, 10 comentarios; últimos comentarios del 16-nov enlazan PR #12 y #13 y artefacto `AUDITORIA.md`. No se repitió la auditoría ni se modificó el issue.

## Backlog interdiario adicional en main — 4 a 8 dic

Se inspeccionaron los siete proyectos de main posteriores al último bloque de diciembre, sus `programacion.json`, `metadata.json`, storyboard y rutas de cola/salidas. Main permanece sin cambios.

| Project ID | PublishAt / hora local registrada | QA / estructura | Resultado en árbol |
|---|---|---|---|
| 2026-12-04_stanford-carcel | 5-dic 00:00Z / 4-dic 18:00 CDMX | Sin narrative_qa; 5 escenas, 211 palabras | Sin cola, frames, MP4 ni salidas. Estado: paquete listo, faltan frames+voz. |
| 2026-12-05_asch-conformidad | 6-dic 00:00Z / 5-dic 18:00 CDMX | Sin narrative_qa; 5 escenas, 195 palabras | Sin cola, frames, MP4 ni salidas; privacidad private. |
| 2026-12-06_bennu-fosfoesteres | 6-dic 23:15Z / 6-dic 17:15 CDMX | Sin narrative_qa; 6 escenas, 135 palabras | Copia anidada en cola; nota indica que falta montaje FFmpeg+Edge TTS; sin salida. |
| 2026-12-06_genovese-espectador | 7-dic 00:00Z / 6-dic 18:00 CDMX | Sin narrative_qa; 5 escenas, 192 palabras | Sin cola, frames, MP4 ni salidas; privacidad private. |
| 2026-12-07_diamantes-cuanticos | 7-dic 23:15Z / 7-dic 17:15 CDMX | Sin narrative_qa; 7 escenas, 98 palabras | Copia anidada en cola; estado dice que falta montar MP4; sin salida. |
| 2026-12-08_corales-extincion | Sin programación válida | Storyboard, fuentes, metadata y programación son texto literal `PLACEHOLDER_*`, no JSON | Copia anidada en cola; **NOT_DISPATCHABLE**, sin fuente utilizable, QA ni medios. |
| 2026-12-08_tercera-ola | 9-dic 00:00Z / 8-dic 18:00 CDMX | Sin narrative_qa; 5 escenas, 192 palabras | Sin cola, frames, MP4 ni salidas; publishAt ya pasó y privacyStatus private. |

### Clasificación común

- Los seis proyectos con `publishAt` quedan **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. Es una programación declarada en metadatos; no prueba que el video exista ni que se haya publicado.
- No se halló `salidas/<project_id>/`, MP4, video_id, ni archivo `historial_youtube` para esos siete IDs. Los storyboards que declaran `export.filename=capsula.mp4` no tienen el archivo en el árbol: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.
- No existen estados individuales en `cola/estado/`: **RECEPCION_GROK_NO_CONFIRMADA**. Los paquetes anidados de Bennu-6, Diamantes y Corales son **NOT_DISPATCHABLE** por el selector de profundidad 1.
- Ninguno tiene `narrative_qa`; no se hizo una revisión en frío de estos siete porque el corte actual ya había leído metadatos/títulos antes de aislar las narraciones. Para el gate, la revisión independiente sigue ausente: **FAIL / score 0 / REVISION_INDEPENDIENTE_AUSENTE**. No se escribió QA en main.
- Bennu-6 comparte el DOI `10.1038/s41586-026-11329-2` con Bennu-3 (mismo hallazgo y mismo artículo). Se marca **RIESGO_DE_DUPLICACIÓN_TEMÁTICA**; no se decide ni reescribe el paquete.
- Tercera Ola tenía publishAt 8-dic 18:00 CDMX, ya pasado al corte. No hay video ID ni registro de publicación; no se infiere si quedó privado, se publicó o falló. No se duplica.
- Corales permanece **PENDING_SOURCE / PLACEHOLDER_NO_APTO**: no se sustituye el placeholder ni se crea un storyboard desde esta auditoría.

No se activó ningún workflow, no se enviaron payloads y no se alteró programación ni publicación.

## Dos proyectos adicionales de main — 1 y 3 dic

- **2026-12-01_biopykrete-super-hielo:** storyboard en main con 7 escenas, 126 palabras, sin `narrative_qa`, `export.filename=capsula.mp4`; programación `publish_at=2026-12-01T23:15:00Z` (17:15 CDMX), estado `programado_paquete_listo_falta_montar`. Copia anidada en cola, sin MP4 ni salida. **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**, **NOT_DISPATCHABLE**, **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**, **RECEPCION_GROK_NO_CONFIRMADA**. No se declara publicado.
- **2026-12-03_milgram-obediencia:** storyboard en main con 5 escenas, 197 palabras, sin `narrative_qa`, `export.filename=capsula.mp4`. Existe `publicacion.json` con video ID `OSK4fB6yxM8`, `uploadStatus=uploaded`, `privacyStatus=private`, `publishAt=2026-12-04T00:00:00Z`. El proyecto contiene portadas JPG, pero no MP4 ni carpeta `salidas/<id>/`. No existe `historial_youtube` ni registro coincidente en `data/publicaciones.json` (corte 24-nov). **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR** y **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. El estado actual del video después de su publishAt no puede inferirse del snapshot; no duplicar ni cancelar.


## Addendum de auditoría — 2026-12-09, corte 15:08 CDMX

### Relectura y staging
Se releyeron desde GitHub los contratos operativos, Plan Maestro, Receta, Guía, Flujo Externo, contrato Grok, QA narrativo, workflow, validador, registro editorial, catálogo/plantilla y data disponible. No se ejecutó producción, publicación, programación ni consumo de créditos.

- El radar 9-dic existe (blob `6883fd765444fb11cb028a0ce429d7e254a93e8d`) y mantiene `NO_CREAR_STORYBOARD`; no hay storyboard fechado 9-dic en feature. Último storyboard fechado: `2026-12-03_bennu-fosfoesteres`.
- El listado actual de `proyectos/` contiene 112 entradas de directorio, no equivalentes necesariamente a 112 storyboards (incluye respaldos, demos y lotes). El corte anterior contabilizó 99 storyboard JSON; no se declara un nuevo total de JSON sin un inventario recursivo completo.
- `cola/entrada/` tiene una sola carpeta de paquete, `2026-11-09_dato-robot-ensambla-orbita/`; no hay JSON plano. El storyboard anidado fue releído (blob `fac47f592abdb6f6ea129bd242095da287a53595`). `frames/` contiene únicamente `.gitkeep`: no es medio.
- El workflow (blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`) escucha `cola/entrada/*.json`; dispatch manual usa `find ... -maxdepth 1`. El paquete 9-nov está anidado: **NOT_DISPATCHABLE**.
- `cola/estado/` no existe en feature: **RECEPCION_GROK_NO_CONFIRMADA** para los proyectos vigentes y el paquete heredado. El marker pending en `handoffs/grok_inbox/` no acredita lectura de Grok.
- El sidecar `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/ESTADO_EJECUCION.md` conserva YouTube ID `ZG4iQgmWrLI` y programación histórica; el proyecto sigue **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se redispatcha.

### Narrativa y estructura
- Los 12 IDs del lote 5–7 nov conservan los resultados del corte de la mañana: **2 PASS / 10 FAIL**. PASS: `2026-11-05_kids-dia-en-venus` 88 y `2026-11-06_inter-arena-cantante` 94. FAIL: palomitas 82; árboles 78; rayo globular 81; ballena azul 80; aguacate 79; ranas 83; huesos bebé 82; hielo caliente 81; pulpo 72; nubes 78. No se repitió QA PASS válido ni se promovió: DOI/validador/slot y producción previa siguen siendo compuertas independientes.
- `2026-11-18_dato-catorce-campos-hidrotermales` releído, blob `912fb2222ea5106d763c9e94bd95d9f9d66ebe41`: **FAIL / 68**, cuatro critical flags. Sigue en proyectos.
- `2026-12-03_bennu-fosfoesteres` releído, blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`: **FAIL / 43**, 8 escenas, 147 palabras, duración declarada 85 s más cortinilla 6 s, `approved_assets=[]`, `render_status=NOT_GENERATED`. Falta `narrative_contract`; narración corta, apertura expositiva, transiciones débiles, límite no hablado y payoff incompleto. No apto; además hay procesamiento/programación preexistente del mismo ID en main, por lo que no se redispatcha.
- Los resultados narrativos previos de 1–3 dic se conservan según JSON ya releídos en el corte anterior; no se sobrescriben. La programación en main no prueba recepción Grok.

### Procesador, PR y ejecución
- `docs/FLUJO_EXTERNO.md` indica que `procesar_cola.py` selecciona entradas cuya fecha coincide con `--fecha`, no la cola histórica más antigua.
- PR #15 sigue OPEN/NOT MERGED; rama `fix/capcot-map-coordinate-types-20261122` → `feature/capcot-video-discovery-continuity`. Diff limitado a `scripts/validar_storyboard.py` y `tests/test_validar_storyboard_textual.py`; endurece validación de coordenadas/bounds y conexión HTTPS Crossref. Su descripción declara pruebas unitarias pendientes. No toca cola, ledger, workflows, contratos ni datos.
- PR #14 no apareció en la lista viva de PR abiertos consultada; no se infiere su estado actual ni se trata como integrado.
- Revisión estática solamente: no hubo runtime conectado al repositorio; no se ejecutaron `registro_editorial.py`, validador, tests ni `--check-doi`. Tampoco se obtuvo listado de Actions/logs en este corte; no se inventa error literal ni se afirma ausencia de secretos.
- No se revisaron APIs: no apareció evidencia oficial nueva que requiriera actualización.

**Decisión del corte:** NO PROMOVER / NO REDISPATCHAR. No se crea storyboard 9-dic, no se modifica `data/*.json`, main, workflow, estado Grok ni medios. La recepción sigue sin confirmar donde falta el estado individual.


## Reconciliación posterior entre ramas — 2026-12-09, operador

Se corrigió una atribución del run anterior tras comparar el árbol completo de la rama de trabajo con `main`:

- **Rama feature:** HEAD `696f2de39061f90f08dcd5f3e43b59cc1c3697b6`; el árbol recursivo contiene cero rutas `2026-12-09_hotaru-tijeras-mtDNA` y cero storyboards con fecha 9-dic. El inventario vigente de feature no contiene ese paquete.
- **Main:** HEAD `0ca4321d076ab580a2c12710be803a07dc7eabe2`; sí contiene `proyectos/2026-12-09_hotaru-tijeras-mtDNA/storyboard.json`, `metadata.json` y `programacion.json`. El commit de creación es `6625402004151ae35a8424b466cb474825e6bcfa`, ancestro directo del HEAD de main, no del HEAD de feature. La comparación feature/main devuelve ramas divergidas.
- **Slot:** `programacion.json` declara 2026-12-09 17:15 CDMX (23:15Z), ventana tarde. Esa hora cae dentro de la ventana activa 16:30–18:00 de main. Se clasifica como ocupación preexistente del slot en main; cualquier segundo paquete de feature para esa misma fecha/hora debe bloquearse como `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. En feature no existe un segundo paquete que promover.
- **Procesamiento:** el mismo archivo declara `estado=programado_paquete_listo_sin_mp4`, `mp4=false`, `yt_programado=false` y subida TikTok manual. Existe programación/plan de publicación, pero no evidencia de render ni publicación completada: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no afirmar que el video esté montado o publicado.
- **Dispatch:** en main, `cola/entrada/2026-12-09_hotaru-tijeras-mtDNA/` contiene únicamente `LEEME.md`; no contiene JSON de storyboard en esa ruta. El workflow de feature busca `cola/entrada/*.json` y el selector manual usa profundidad 1. El paquete de main no es dispatchable por esa ruta y tampoco pertenece a la rama configurada de trabajo.
- **Recepción:** `cola/estado/2026-12-09_hotaru-tijeras-mtDNA.json` devuelve 404 en main; `cola/estado/` no existe en feature. Estado: **RECEPCION_GROK_NO_CONFIRMADA**.
- **Medios:** el storyboard de main contiene `asset_filename` en escenas y `export.filename=capsula.mp4`, pero el árbol de main no contiene frames, MP4 ni carpeta de salida para el ID. Estado: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. No se crean placeholders ni se modifica main.
- **Compuertas editoriales:** el storyboard de main no aporta `narrative_qa` independiente y contiene rutas de medios en el JSON. No es apto para promover ni para copiar a feature. No se reescribió ni se movió.

**Corrección de atribución:** el run anterior identificó el commit `6625402` como paquete nuevo de la rama feature. La comparación de árboles demuestra que ese commit pertenece a la historia actual de `main`; no está presente en el HEAD de feature. Prevalece la evidencia de los árboles y commits actuales. No se hizo merge, cherry-pick, dispatch, publicación ni modificación de main.
