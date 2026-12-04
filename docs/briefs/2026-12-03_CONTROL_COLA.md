# Control de cola CAPCOT — 2026-12-03 (hallazgo parcial de ramas)

**Corte:** 2026-12-03 07:56, America/Mexico_City.  
**Rama de trabajo:** feature/capcot-video-discovery-continuity.  
**Main:** solo consulta.  
**Alcance de este registro:** dos proyectos del 3-dic localizados en main y contraste de sus rutas/slots con feature. No equivale a auditoría integral del backlog ni de los 12 IDs del lote 5–7 nov.

## Resultado verificable

Se localizaron en `main` dos proyectos con producción/publicación preexistente para el 3-dic:

| Proyecto | Slot local registrado | Evidencia en main | Estado de handoff |
|---|---:|---|---|
| `2026-12-03_animal-xin-xin` | 12:00 | `storyboard.json`, `publicacion.json`, `render.log`; render.log informa 85.90 s. `publicacion.json` registra uploadStatus=uploaded, privacyStatus=private y publishAt=2026-12-03T18:00:00Z (12:00 CDMX). | `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; `RECEPCION_GROK_NO_CONFIRMADA` |
| `2026-12-03_milgram-obediencia` | 18:00 | `storyboard.json`, `metadata.json`, `programacion.json` y `publicacion.json`. La publicación registra uploadStatus=uploaded, privacyStatus=private y publishAt=2026-12-04T00:00:00Z (18:00 CDMX). | `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; `RECEPCION_GROK_NO_CONFIRMADA` |

En feature, la lectura directa de los dos `proyectos/<id>/storyboard.json` devolvió 404 para ambos IDs. No se creó ninguna copia, no se promovió a `cola/entrada` y no se modificó main.

Los dos archivos individuales `cola/estado/<id>.json` devolvieron 404 en main y feature. Se registra exactamente `RECEPCION_GROK_NO_CONFIRMADA`; la presencia de programación, upload o archivos en main no demuestra recepción de Grok.

## Conflicto de calendario y medios

- Xin Xin declara 12:00 CDMX, fuera de las ventanas activas de main (06:30–07:30 y 16:30–18:00). El registro de publicación existente lo conserva como procesado/programado; no se cancela ni altera.
- Milgram declara 18:00 CDMX, límite final de la ventana 16:30–18:00. Ya tiene upload y programación en main; no se redispatcha ni se cancela.
- Si feature contiene o incorpora posteriormente un candidato para cualquiera de esos mismos pares fecha+slot, clasificarlo `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`: el render de Xin Xin se reporta en log y el resumen de serie lo describe como MP4 local no versionado; los archivos de publicación de ambos proyectos apuntan a rutas locales de workspace. No se comprobó el MP4 en el árbol GitHub.

## Workflow y límites de este corte

El workflow `.github/workflows/capcot-grok-dispatch.yml` se leyó en feature (blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`). Su selector por push solo detecta JSON planos en `cola/entrada/*.json`; el buzón de handoff y el webhook no sustituyen el estado individual Grok. No se disparó Actions ni se envió payload. No se inspeccionaron aquí los logs de las últimas Actions ni se completó la auditoría de todos los proyectos y del lote de 12; no se afirma que esos controles hayan pasado.

## Evidencia de lectura

- Main Xin Xin storyboard: blob `d7b43eddcc06e934ba86cdff0816994e38e3fcfd`.
- Main Xin Xin publicación: blob `de9755a511a72127df020c48ddeb2134058f50cf`.
- Main Xin Xin render log: blob `e2b182f348aa4968b2d2a6985a39e8cc5968e3dc`.
- Main Milgram storyboard: blob `732bc150637e8f8ba2f5a1f69c8ac200c6eeda83`.
- Main Milgram programación: blob `326aaef462faf00d2009cbce7db5ad785fe8ef08`.
- Main Milgram publicación: blob `e50f277fd64b1dad7497a5b6ba2d852c9caf961a`.
- Feature workflow: blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`.

## Clasificación

- **EJECUTADO:** lecturas de rutas de ambos proyectos en main y feature, de sus registros de publicación/programación/render y de los dos estados Grok individuales.
- **VERIFICADO:** los archivos de producción/programación existen en main; los storyboards equivalentes y estados Grok no existen en las rutas consultadas de feature; los estados individuales responden 404.
- **INFERENCIA:** cualquier candidato de feature que comparta esos pares fecha+slot colisiona con el procesamiento preexistente de main.
- **PENDIENTE:** auditoría integral de proyectos/backlog, lote 5–7 nov, inventario completo de cola/salidas/historial y últimas Actions/logs; requiere acceso a inventario de árbol/runs que no quedó disponible mediante las lecturas de archivo efectuadas en este corte.

No se modificaron `data/*.json`, main, estados Grok, secretos, permisos, medios ni workflows.


## Actualización de ejecución — 2026-12-03, revisión posterior al corte 07:56

- Radar de investigación creado en `docs/briefs/2026-12-03_RADAR_CAPCOT.md`, commit `7b84f5a221c80d970b1c53c03cecc57273203a1e`; lectura de vuelta confirmada (blob `6c56890fc95d73fa59ac1ae18877e2963ac12780`). Incluye cuatro artículos primarios recientes; DOI visibles/resueltos por ficha editorial, Crossref REST no verificado. No se creó storyboard ni se asignó slot.
- Relectura de inventario feature: `cola/entrada/` contiene solo `.gitkeep` y un directorio heredado `2026-11-09_dato-robot-ensambla-orbita`; `cola/bloqueados/` conserva backlog antiguo; `salidas/` contiene numerosas carpetas históricas. No se afirma auditoría integral de cada carpeta ni de los 12 IDs del lote 5–7 nov.
- GitHub Actions de main, run `47154703181` (Semgrep, 2026-12-03 16:47:07Z): **FAIL**. Log de job `144425414526`: escaneó 1,602 archivos con 361 reglas; 40 hallazgos bloqueantes; 37 archivos de más de 1 MB omitidos; exit code 1. No se descargó SARIF ni se atribuyeron hallazgos a archivos concretos. Gitleaks run `47154703386`: SUCCESS; push run `47154702481`: SUCCESS. Estos runs corresponden a main, no validan el storyboard del radar ni el validador CAPCOT.
- El inventario de ramas/producción conserva los conflictos Xin Xin 12:00 y Milgram 18:00 descritos arriba. El slot 23:30 no se asigna hasta reconciliar historial y rotación; los JSON de `data/` permanecen solo lectura.
- La ruta U7 `casos/fabrica/preparar_entrada_solo.py` existe en `alterno/cameo-pesos`; su código separa entrada y destino y la prueba correspondiente exige que solo se escriban `entrada.json` y `entrada.sha256`. No se ejecutó la prueba ni se preparó lote: F007 sigue sin ser cohorte independiente y no hay entrega verificable de custodia independiente.


## Hallazgo adicional — Bennu, 2026-12-03 (revisión posterior de main)

Se localizó el proyecto `2026-12-03_bennu-fosfoesteres` en `main`, commit `4bc4f20c78627db0a7897ac8b9f39aaa1997a451` (16:47:03Z). No existe storyboard equivalente en la rama feature ni estado individual Grok en main o feature (lecturas 404); registrar exactamente `RECEPCION_GROK_NO_CONFIRMADA`.

- **Conflicto/producción preexistente:** `main/proyectos/2026-12-03_bennu-fosfoesteres/programacion.json` (blob `d8f8260724dca01cb0b0b16fd87ec13bb7b222fd`) fija publicación privada para YouTube/TikTok a 2026-12-03 17:15 CDMX (`2026-12-03T23:15:00Z`), estado `programado_para_publicar`. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; cualquier candidato feature para ese mismo par fecha+slot sería `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No cancelar ni duplicar.
- El storyboard de main (blob `bc93b433e5cfe9af736c59c9d7ff7121477fe983`) tiene 8 escenas y 147 palabras de narración concatenada, por debajo del mínimo contractual de 170; contiene `asset_filename` en las ocho escenas y `export.filename=capsula.mp4`, aunque no se verificó el medio en el árbol. No aparece `narrative_qa`; no hay base para PASS ni promoción.
- El commit creó además `cola/entrada/2026-12-03_bennu-fosfoesteres/storyboard.json` (directorio anidado), mientras el workflow solo selecciona JSON planos `cola/entrada/*.json`. Por ruta, el paquete anidado no satisface el selector automático; no se ejecutó workflow ni se envió payload. La programación en main se mantiene intacta.
- En feature, tanto `cola/entrada/<id>.json`, `cola/entrada/<id>/storyboard.json`, como `cola/estado/<id>.json` devolvieron 404. No hay copia heredada que mover a bloqueados.

**Clasificación:** EJECUTADO = lecturas de commit, storyboard, programación, rutas de cola y estados individuales; VERIFICADO = programación futura y defectos estructurales del storyboard en main, ausencia de copia/acuse en feature; INFERENCIA = no-dispatch por incompatibilidad entre ruta anidada y selector plano; PENDIENTE = auditoría de inventario completo, logs Actions recientes, historial/rotación y lote de 12 IDs. No se modificó main ni el paquete existente.


## Auditoría de continuidad — corte 2026-12-03 15:16 CDMX

**Rama y árbol:** `feature/capcot-video-discovery-continuity`, HEAD observado `c51c9fc4a9f8a4ae19d907abb832c3b82685b72c` (árbol recursivo completo, 1,392 entradas, no truncado).

### Inventario del día en feature
- `proyectos/2026-12-03_*/storyboard.json`: ninguno.
- `cola/entrada/` para 2026-12-03: ninguno.
- `cola/estado/` para 2026-12-03: ninguno.
- `handoffs/grok_inbox/` para 2026-12-03: ninguno.
- Por tanto no hay paquete del día que pueda declararse DISPATCHABLE. La única entrada de cola detectada en feature es histórica y anidada: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`; no es del día y no satisface el selector de dispatch de JSON plano.

### Selector de dispatch
El workflow `.github/workflows/capcot-grok-dispatch.yml` fue releído. En push escucha únicamente `cola/entrada/*.json`; usa `git diff-tree` y exige exactamente un JSON nuevo/modificado de primer nivel. En workflow_dispatch, `all` usa `find cola/entrada -maxdepth 1 -type f -name '*.json'`; por ID arma exclusivamente `cola/entrada/${ID}.json`. El paquete histórico anidado no coincide con ninguna ruta seleccionable. El workflow escribe markers pendientes en `handoffs/grok_inbox/`; esos markers no son acuse Grok. No se disparó workflow ni se envió payload.

### Backlog de proyectos releído
- 2026-12-02 `2026-12-02_mineria-pm25-regional`: QA JSON FAIL/78; siete checks: seis true y `giro_cientifico_explicado=false`; flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`. Estructura observada: 8 escenas, 188 palabras, 84 s; `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin asset_filename/asset_type en escenas. Conflicto de slot 07:00 con el plan de main ya documentado en el control del 2-dic. No promoción.
- 2026-12-01 `2026-12-01_diversidad-resiliencia-bosques`: narrative_qa FAIL/78, flag de giro no explicado y stakes insuficientes; 8 escenas, 196 palabras, 84 s; approved_assets vacío, NOT_GENERATED, sin campos de assets en escenas.
- 2026-12-01 `2026-12-01_elefantes-huerfanos-integracion-social`: narrative_qa PASS/88, siete checks true, flags vacíos; 8 escenas, 189 palabras, 84 s; approved_assets vacío, NOT_GENERATED, sin campos de assets en escenas. Este PASS no autoriza promoción por sí solo: faltan aquí evidencia actual de --check-doi, conflicto de slot/main y guardia completa de producción/estado.
- 2026-11-18 `2026-11-18_dato-catorce-campos-hidrotermales`: QA vigente FAIL/68; checks false: pregunta central, progresión por escena, transiciones causales, giro científico y payoff. Flags: `PREGUNTA_CENTRAL_NO_RECONSTRUIBLE`, `SECUENCIA_DE_HALLAZGOS_SIN_PROGRESION_CAUSAL`, `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`, `CIERRE_RESUMEN_SIN_PAYOFF`. No promoción.

No se repitió lectura narrativa donde ya existe QA y no se observó cambio de narración en esta consulta. Los scores y checks arriba son los valores leídos del JSON actual, no resultados nuevos de esta corrida.

### Lote obligatorio 5–7 noviembre — relectura de JSON
Se releyeron los 12 storyboards canónicos; fechas/slots/cestas almacenados coinciden con los IDs y los slots indicados en el horario:
- 05-nov 07:00 kids Venus — PASS/88.
- 05-nov 13:30 comida palomitas — FAIL/82.
- 05-nov 17:00 inter árboles — FAIL/78. Se mantiene la identidad canónica de redes micorrícicas; no se marca desajuste temático.
- 05-nov 17:45 inter rayo globular — FAIL/81.
- 06-nov 07:00 kids ballena azul — FAIL/80.
- 06-nov 13:30 comida aguacate negro — FAIL/79.
- 06-nov 17:00 inter ranas congeladas — FAIL/83.
- 06-nov 17:45 inter arena cantante — PASS/94.
- 07-nov 07:00 kids huesos bebé — FAIL/82.
- 07-nov 13:30 comida hielo caliente — FAIL/81.
- 07-nov 17:00 inter pulpo sueños — FAIL/72.
- 07-nov 17:45 inter nubes pesan — FAIL/78.

Los PASS conservados no se consideran aptos para handoff sin evidencia estructural completa y --check-doi. Los FAIL permanecen fuera de cola. El detalle narrativo y los flags permanecen en cada JSON; no se reescribieron ni se modificaron. El slot 17:45 del 7-nov corresponde a `2026-11-07_inter-nubes-pesan`; la variante `2026-11-07_extra-nubes-pesan` no se trató como segundo proyecto.

### Recepción y cola
No existe ningún archivo bajo `cola/estado/` en el árbol feature. Para cada ID de storyboard revisado cuya ruta individual se consultó o cuya recepción se pretende acreditar, el resultado es `RECEPCION_GROK_NO_CONFIRMADA`. La presencia de proyectos, bloqueados o markers no se equipara con recepción.

### Pull requests abiertos
Consulta viva de PRs abiertos:
- **#14** `chatgpt/quasar-audit-fixes-20261115` → `main`, OPEN/NOT MERGED. Diff modifica storyboard y ledger; el storyboard añade `asset_filename` a ocho escenas y conserva QA histórico FAIL/82. No hay evidencia de ejecución de `validar_storyboard.py --check-doi`. No tratar como aprobado ni integrado.
- **#15** `fix/capcot-map-coordinate-types-20261122` → feature, OPEN/NOT MERGED. Diff toca `scripts/validar_storyboard.py` y tests: rechaza booleanos como coordenadas y agrega validación de bounds; añade pruebas unitarias y endurece la consulta DOI a host HTTPS fijo. Es cambio propuesto, no integrado.
- **#3** `feature/capcot-video-discovery-continuity` → `main`, OPEN/NOT MERGED. Diff extenso incluye workflow de descubrimiento/continuidad, tooling de APIs y contratos. No equivale a integración en main.
- También siguen abiertos #13, #9, #8, #7, #6 y #4; sus ramas/destinos no se interpretan como cambios integrados.

### Actions recientes observadas
- Run `47190842448`, CodeQL dinámico PR #3, SUCCESS, SHA `c51c9fc4a9f8a4ae19d907abb832c3b82685b72c`.
- Run `47169085734`, CodeQL dinámico PR #3, SUCCESS.
- Run `47168928217`, CodeQL dinámico PR #3, SUCCESS.
- Main: run `47154703181` Semgrep FAILURE; run `47154703386` Gitleaks SUCCESS; run `47154702481` CodeQL SUCCESS. Son de main y no validan storyboards de feature.
- Run `47141339893` Orquestador SUCCESS y `47131132115` Trabajador de cola SUCCESS, ambos main. No equivalen a validación de esta rama ni al QA narrativo.
- No se observó ejecución reciente del workflow `capcot-grok-dispatch.yml` en el conjunto de 20 runs consultado. No se atribuye un error de webhook ni se afirman secretos ausentes sin log concluyente. Los nombres de configuración relevantes son `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; el workflow los trata como opcionales y, si no están configurados, escribe solo el marker del buzón.

### Limitaciones de esta corrida
No se ejecutó runtime local del repositorio ni `scripts/validar_storyboard.py`; las verificaciones de estructura aquí son lecturas estáticas de JSON y se conserva la distinción respecto de --check-doi. No se completó un barrido campo por campo de todos los 90+ storyboards históricos, todas las carpetas de `salidas/`, todos los estados/publicaciones ni cada archivo de `data/`; el inventario del árbol sí identificó los proyectos de fecha actual (ninguno en feature), el backlog reciente y los 12 IDs obligatorios. No se modificaron storyboards, cola, estados Grok, data/*.json, workflows, secretos, permisos ni main. No se produjeron medios ni se consumieron créditos.


## Revalidación posterior — 2026-12-03 20:36 CDMX

### Bennu: lectura comparada de ambas ramas

- Feature `proyectos/2026-12-03_bennu-fosfoesteres/storyboard.json`, blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`: 8 escenas, 147 palabras, QA narrativo ya registrado **FAIL/43** con `review_basis=lectura_en_frio_solo_narracion`. Checks falsos: apertura in medias res, transiciones causales, límite explícito de evidencia y payoff. Flags: `APERTURA_NO_IN_MEDIAS_RES`, `TRANSICIONES_CAUSALES_DEBILES`, `LIMITE_DE_EVIDENCIA_AUSENTE`, `PAYOFF_INCOMPLETO`, `NARRACION_147_PALABRAS`.
- La copia de feature está mecánicamente limpia respecto de medios: `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin `asset_filename` ni ruta de medios. Sin embargo, no contiene `fecha_objetivo` ni `slot_local`; no satisface por sí sola el contrato de slot.
- La copia homónima en main, blob `bc93b433e5cfe9af736c59c9d7ff7121477fe983`, contiene ocho `asset_filename` y `export.filename=capsula.mp4`. Esto confirma material de producción preexistente en main; se conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No se modifica ni cancela.
- No se crea entrada de cola: QA FAIL, 147 palabras (mínimo 170), falta fecha/slot en el JSON y existe producción preexistente en main. La recepción individual Grok no se infiere; si el estado no existe, registrar exactamente `RECEPCION_GROK_NO_CONFIRMADA`.
- No se reescribió narración, no se cambió QA, no se promovió ni se generaron medios.

### U7: revalidación de la orden #465

- La lectura más reciente del issue #465 (comentario 2026-12-02) confirma una ejecución exploratoria `EXPLORATORIO_ANDREW_NG_20261202`, run `46821931594` SUCCESS, con RESULT/RECIBO/CEB/manifiesto auditados. Es una repetición corregida del mismo case_id, no F007 independiente ni incremento de n.
- La ruta entry-only `casos/fabrica/preparar_entrada_solo.py` existe en `alterno/cameo-pesos`; escribe únicamente `entrada.json` y `entrada.sha256`, valida fuente/fechas/duplicados y excluye campos de destino. No se ejecutó en esta revisión.
- La semilla F007 sigue siendo inelegible: ocho sujetos, dos cortes cada uno y referencias Wikipedia secundarias. No se abrió el módulo de destinos ni custodia. F007 independiente certificado sigue en 0 por ausencia de cohorte con custodia independiente entregada.
- El repositorio `motor-u6-storage` continúa apareciendo como público en los metadatos de Actions/API, en contradicción con la política documental de privacidad. No se escribió en U7 ni en repositorios adicionales.

### Clasificación

- **EJECUTADO:** lectura comparada de Bennu en feature/main, lectura del QA existente, inspección del contrato entry-only, consulta del issue #465 y de Actions.
- **VERIFICADO:** hashes de ambas versiones y sus diferencias de medios; QA FAIL/43; existencia del preparador entry-only; resultado SUCCESS del run exploratorio.
- **INFERENCIA:** no hay transición segura a handoff por compuertas fallidas y producción ya existente.
- **PENDIENTE:** auditoría integral restante de salidas/historial/12 IDs y ejecución de pruebas locales CAPCOT/U7. No se ejecutó workflow ni se modificó estado Grok, main, data, secretos, permisos o custodia.


### Relectura de los 12 storyboards del lote 5–7 noviembre — 20:39 CDMX

Se consultaron de nuevo los doce JSON en feature y se comprobaron blob, fecha/slot, QA, longitud, assets aprobados y estado de exportación. Los resultados coinciden con la clasificación previa:

| Fecha | Slot | Proyecto | QA | Palabras |
|---|---:|---|---:|---:|
| 05-nov | 07:00 | kids Venus | PASS/88 | 170 |
| 05-nov | 13:30 | comida palomitas | FAIL/82 | 173 |
| 05-nov | 17:00 | inter árboles | FAIL/78 | 170 |
| 05-nov | 17:45 | inter rayo globular | FAIL/81 | 197 |
| 06-nov | 07:00 | kids ballena azul | FAIL/80 | 174 |
| 06-nov | 13:30 | comida aguacate negro | FAIL/79 | 170 |
| 06-nov | 17:00 | inter ranas congeladas | FAIL/83 | 177 |
| 06-nov | 17:45 | inter arena cantante | PASS/94 | 206 |
| 07-nov | 07:00 | kids huesos bebé | FAIL/82 | 172 |
| 07-nov | 13:30 | comida hielo caliente | FAIL/81 | 172 |
| 07-nov | 17:00 | inter pulpo sueños | FAIL/72 | 170 |
| 07-nov | 17:45 | inter nubes pesan | FAIL/78 | 221 |

Los doce conservan `approved_assets=[]` y `export.render_status=NOT_GENERATED`. Los dos PASS no se promueven: continúan sujetos a validador estructural real, DOI/Crossref y comprobación de producción/slot. Los diez FAIL permanecen fuera de cola; no se reescribió narración ni se alteró QA. No se repitió PASS ni se atribuyó recepción Grok.
