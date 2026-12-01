# Control de cola CAPCOT — 2026-12-01

**Corte:** 2026-12-01 06:03, America/Mexico_City.
**Rama auditada:** feature/capcot-video-discovery-continuity.
**HEAD:** 98882786f42d597286112496f1222913a4325f03.

## 1. Ejecuciones, CI y estado de rama

- Última ejecución de preproducción observada: Actions run 46526348748, 2026-11-30 22:22Z, sobre c4542dd74621a40a99f31a9e04a906bc81674219. El job validó únicamente Kuroshio; no ejecutó --check-doi.
- HEAD actual 98882786f42d597286112496f1222913a4325f03 es posterior a ese run. El diff incluye dos briefs y 30 storyboards antiguos, además de estado de Kuroshio; el CI anterior no valida ese HEAD ni los tres storyboards del 1–2 de diciembre.
- No aparece una ejecución capcot-grok-dispatch entre las últimas 100 Actions consultadas. No se disparó workflow ni se envió payload.
- Issues abiertos observados: #16 (recepción externa Grok bloqueada) y #11 (auditoría de cola). PRs abiertos observados: #15, #14, #13, #9 y #3; ninguno se fusionó.
- El ledger ajustes_entre_modelos/LEDGER_ASIGNACIONES.md se leyó en main; sus asignaciones de recepción siguen bloqueadas. No se confundió con DELEGACIONES de U6.

## 2. Inventario, rutas y recepción

- La workflow capcot-grok-dispatch.yml escucha cola/entrada/*.json en profundidad plana. scripts/procesar_cola.py admite rutas anidadas, pero eso no convierte una carpeta anidada en entrada despachable.
- En feature, cola/entrada contiene solo el paquete anidado 2026-11-09_dato-robot-ensambla-orbita; no hay JSON plano cola/entrada/<id>.json.
- handoffs/grok_inbox contiene un marcador de ese robot con estado pendiente. Un marcador pendiente no es acuse de Grok.
- Para cada uno de los 8 proyectos recientes y los 12 IDs del lote 5–7 nov, cola/estado/<project_id>.json devolvió 404. Estado exacto: RECEPCION_GROK_NO_CONFIRMADA.
- El robot 2026-11-09 también carece de cola/estado; su ruta anidada no coincide con el disparador plano. El paquete main contiene montaje y programación previos, por lo que se clasifica PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- No se pudo establecer con una ejecución reciente si faltan GROK_WEBHOOK_URL o GROK_WEBHOOK_TOKEN; no se declaran ausentes ni se muestran valores.

## 3. Proyectos recientes y backlog interdiario

| Project ID | Slot | Narrative QA vigente | Estructura manual | Decisión |
|---|---:|---|---|---|
| 2026-11-27_dato-pav1-bacteriofago | 07:00 | PASS 90 | 8 escenas / 187 palabras | Slot vencido; NOT_DISPATCHABLE |
| 2026-11-27_dato-registros-intermareales-1950s | 23:30 | PASS 90 | 8 / 173 | Slot vencido; NOT_DISPATCHABLE |
| 2026-11-28_llantas-hielo-albedo | 23:30 | PASS 90 | 7 / 229 | Slot vencido; NOT_DISPATCHABLE |
| 2026-11-30_liquen-gen-cereales | 17:00 | PASS 93 | 8 / 199 | Slot vencido; NOT_DISPATCHABLE |
| 2026-11-30_rapaces-clima-reino-unido | 07:00 | FAIL 82 | 8 / 182 | FAIL y slot vencido; NOT_DISPATCHABLE |
| 2026-12-01_diversidad-resiliencia-bosques | 17:00 | FAIL 78 | 8 / 196 | FAIL; NOT_DISPATCHABLE |
| 2026-12-01_elefantes-huerfanos-integracion-social | 07:00 | PASS 88 | 8 / 189 | Conflicto exacto con Odiseo en main; NOT_DISPATCHABLE |
| 2026-12-02_mineria-pm25-regional | 07:00 | FAIL 78 | 8 / 188 | FAIL y conflicto exacto con Odín en main; NOT_DISPATCHABLE |

En los tres storyboards del 1–2 dic se comprobaron manualmente: formato 9:16; voz es-MX-JorgeNeural, rate +7%, pitch -2Hz; 8 escenas; duración de escenas 78 s + cortinilla de 6 s = 84 s; mapa y gráfico presentes; ambiente y SFX en cada escena; prompt_base coincide con el catálogo; approved_assets=[]; export.render_status=NOT_GENERATED; sin asset_filename, asset_type ni rutas de medios. Esta comprobación manual no sustituye ejecutar el validador estructural real. No se promovió ninguno.

El storyboard de bosques no tiene conflicto exacto de slot en main, pero falla narrative_qa. El plan main coloca 18:00, fuera del intervalo vespertino end-exclusive 16:30–18:00. Aun así, el cupo diario ya está excedido: 4 entradas del plan main + 2 borradores feature = 6 frente a MAX_POR_DIA=5.

Para 2026-12-02, el plan main suma cuatro entradas y feature un borrador: 5/5. No se crea otro storyboard aunque la ventana vespertina parezca libre.

Los ocho proyectos recientes carecen de cola/estado individual (404), entrada plana y salida en feature. Recepción: RECEPCION_GROK_NO_CONFIRMADA. Dispatch: NOT_DISPATCHABLE.

## 4. Lote canónico de 12 IDs (5–7 nov)

Los storyboard.json actuales son la fuente de verdad. El control del 30 nov contiene secciones contradictorias que informan 4 PASS/8 FAIL y 2 PASS/10 FAIL. La lectura actual de los 12 archivos confirma 2 PASS y 10 FAIL:

| Project ID | Slot | QA | Score |
|---|---:|---|---:|
| 2026-11-05_comida-palomitas | 13:30 | FAIL | 0 |
| 2026-11-05_inter-arboles-se-comunican | 17:00 | FAIL | 0 |
| 2026-11-05_inter-rayo-globular | 17:45 | FAIL | 0 |
| 2026-11-05_kids-dia-en-venus | 07:00 | PASS | 88 |
| 2026-11-06_comida-aguacate-negro | 13:30 | FAIL | 0 |
| 2026-11-06_inter-arena-cantante | 17:00 | PASS | 94 |
| 2026-11-06_inter-ranas-congeladas | 17:45 | FAIL | 0 |
| 2026-11-06_kids-ballena-azul-corazon | 07:00 | FAIL | 0 |
| 2026-11-07_comida-hielo-caliente | 13:30 | FAIL | 0 |
| 2026-11-07_inter-nubes-pesan | 17:00 | FAIL | 0 |
| 2026-11-07_inter-pulpo-suenos | 17:45 | FAIL | 0 |
| 2026-11-07_kids-huesos-bebe | 07:00 | FAIL | 0 |

Todos tienen cola/estado 404 y están fuera de fecha. Los dos PASS no son promovibles por vencimiento y procesamiento previo. Los diez FAIL no son promovibles por QA. Los 12 se clasifican NOT_DISPATCHABLE.

## 5. Producción preexistente, salidas y YouTube

- Siete proyectos del lote 5–7 nov tienen sidecars TikTok/Facebook y/o IDs de YouTube: Palomitas, Venus, Ballena, Aguacate, Ranas, Arena y Hielo. Además, main/data/publicaciones.json contiene registros para Hielo (HSgrnejAcaI) y Nubes (4Qpl17Ts_vI). Se aplica PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- Los sidecars y los registros de Hielo/Nubes apuntan a archivos MP4 bajo rutas /workspace o a IDs externos; esos medios no están en el árbol Git consultado. Clasificación: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.
- main/salidas/2026-11-07_comida-hielo-caliente contiene metadata, publicacion, qa y storyboard, pero no capsula.mp4. Su qa.json reporta 89.83 s y 21/21 checks; eso no sustituye narrative_qa FAIL 0 del storyboard actual ni verifica el MP4 ausente.
- main/cola/entrada/2026-11-09_dato-robot-ensambla-orbita sí contiene capsula.mp4 (25.8 MB), frames, programación y recibo audiovisual; duración reportada 87.57 s. Su estado es PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. No se reenvía.
- Los ocho JSON de cola/bloqueados existentes siguen bloqueados. Algunos usan project_id alias (Palomitas, Árboles, Venus, Ballena) y no son copias exactas de los 12 IDs actuales. No se creó ni retiró ninguna copia.
- No existe archivo historial_youtube en los árboles consultados. Se revisaron cierres diarios, publicaciones y snapshot pendientes/analisis/datos_2026-11-17/yt_videos_api.json: ocho IDs privados con publishAt hasta 22 nov, todos con fecha pasada al corte. m4RqQRaz55k aparece como público; ztIkYcXB91U no aparece en el snapshot ni en búsqueda de código actual. No hay evidencia actual suficiente para afirmar que ese ID siga programado.

## 6. Cambios de storyboard posteriores al último CI

El diff entre el HEAD del último CI (c4542dd) y el HEAD actual (98882786) incluye 30 storyboard.json antiguos de 24–31 oct. Se comparó la narración concatenada entre ambas revisiones: no cambió en los 30. Los registros narrative_qa vigentes son FAIL, score 0, con critical_flags=[REVISION_INDEPENDIENTE_AUSENTE]. No se repitió QA ni se marcó PASS. Ninguno de los estados leídos dice PREPARADO; no se necesitó corrección mecánica.

## 7. Datos de rotación y límites

- main/data/horarios.json actualizado 23 nov: ventanas 06:30–07:30 y 16:30–18:00 (fin exclusivo), más slot fijo 23:30; no existe ventana activa de mediodía.
- main/data/publicaciones.json: 62 registros, último 24 nov.
- main/data/rotacion.json: 39 registros, último 21 nov.
- main/data/estilos_usados.json: 32 registros, último 11 nov.
- main/data/temas_del_dia.json: último 28 oct.
- Las copias feature de publicaciones y rotación son aún más antiguas (1 nov y 31 oct). No se modificó ningún data/*.json.
- scripts/rotacion.py fija MAX_POR_DIA=5. Conteo manual del plan main más proyectos feature: 1 dic = 6; 2 dic = 5. No hay cupo para crear otro storyboard.

## 8. Resultado de este run

- EJECUTADO: lectura de inventario, data, Issues/PRs, workflow, Actions/logs, sidecars, salidas, estados Grok y fuentes de continuidad.
- VERIFICADO: 8 proyectos recientes + 12 IDs lote 5–7 nov tienen recepción Grok no confirmada y no son despachables; el robot 9 nov y los registros de producción antiguos no se redispatchan.
- VERIFICADO: el conteo real de los 12 storyboard.json es 2 PASS/10 FAIL, no 4/8.
- INFERENCIA: el cupo diario 1 dic está excedido y el 2 dic está completo, según plan main y MAX_POR_DIA.
- PENDIENTE: ejecutar el validador estructural real sobre los storyboards recientes; revalidar DOI/Crossref cuando el resolvedor/API sea accesible; recibir acuse Grok individual; reconciliar rotación/publicaciones después de 24 nov.
- No se escribió en cola/entrada, cola/estado, data/*.json, main, secretos ni permisos. No se generó medio, no se publicó, no se programó y no se consumieron créditos.

## Revalidación posterior — 2026-12-01 06:30 CDMX

### Rama, CI e incidencias
- HEAD observado: f2e275a227b94c6fe10905f87ce6cc6efe757ea5. Los dos commits inmediatamente anteriores son el registro del radar y el control de cola, ambos del 1-dic a las 12:28Z.
- El último CI exitoso sigue siendo Actions 46526348748, sobre c4542dd, 30-nov 22:22Z. Sus pasos fueron validación textual del storyboard y del expediente; no ejecutó --check-doi y no valida el HEAD actual.
- Las 30 Actions más recientes consultadas siguen siendo validaciones de preproducción Kuroshio; no hay ejecución del workflow capcot-grok-dispatch. No se disparó ningún workflow.
- Siguen abiertos Issues #16 y #11. PRs abiertos observados: #15, #14, #13, #9, #8, #7, #6, #4 y #3. PR #3 mantiene la rama feature contra main; PR #15 sigue siendo la corrección de tipos de coordenadas. No se fusionó ni comentó ninguno.
- El workflow escucha únicamente cola/entrada/*.json y su selector manual usa maxdepth 1. El único paquete de entrada es el robot 9-nov, anidado; por ruta es NOT_DISPATCHABLE. Los demás 20 storyboards auditados están en proyectos/ o bloqueados, no en una entrada plana.

### Corrección de las puntuaciones narrativas del lote 5–7 nov
La lectura de vuelta de los 12 storyboard.json confirma 2 PASS y 10 FAIL, pero los diez FAIL no tienen score 0. Sus narrative_qa vigentes incluyen review_basis=lectura_en_frio_solo_narracion, reviewer_role=auditor_capcot_independiente, siete checks y revisión fechada 18-nov. La tabla anterior que mostraba cero para todos los FAIL queda corregida por estos scores:

| Project ID | QA | Score vigente |
|---|---|---:|
| 2026-11-05_comida-palomitas | FAIL | 82 |
| 2026-11-05_inter-arboles-se-comunican | FAIL | 78 |
| 2026-11-05_inter-rayo-globular | FAIL | 81 |
| 2026-11-05_kids-dia-en-venus | PASS | 88 |
| 2026-11-06_comida-aguacate-negro | FAIL | 79 |
| 2026-11-06_inter-arena-cantante | PASS | 94 |
| 2026-11-06_inter-ranas-congeladas | FAIL | 83 |
| 2026-11-06_kids-ballena-azul-corazon | FAIL | 80 |
| 2026-11-07_comida-hielo-caliente | FAIL | 81 |
| 2026-11-07_inter-nubes-pesan | FAIL | 78 |
| 2026-11-07_inter-pulpo-suenos | FAIL | 72 |
| 2026-11-07_kids-huesos-bebe | FAIL | 82 |

No se repitió QA PASS ni se modificaron narraciones. Los 12 siguen NOT_DISPATCHABLE por fecha vencida, falta de estado individual y, en los casos afectados, producción previa. Los 12 archivos cola/estado/<id>.json devolvieron 404: RECEPCION_GROK_NO_CONFIRMADA.

### Correcciones de agenda y producción preexistente
- data/horarios.json (main, actualizado 23-nov) fija ventanas activas 06:30–07:30 y 16:30–18:00, con fin exclusivo, más slot fijo 23:30. La franja 13:00–14:30 está en prueba, no activa.
- 1-dic: el plan main tiene Odiseo a las 07:00; choca exactamente con elefantes. Bosques a las 17:00 no tiene conflicto exacto en main, pero su narrative_qa es FAIL 78. Las entradas del plan a 00:30 y 12:00 quedan fuera de ventanas; 18:00 es el límite excluido.
- 2-dic: Odín ocupa 07:00 en main y choca exactamente con minería. El slot 17:00 está libre, pero no tiene asignación respaldada por rotación/estilo; no se creó storyboard.
- La cifra anterior de 1-dic=6 y 2-dic=5 sobrecontaba entradas fuera de ventana y una publicación cuya fecha local era distinta. No se excede MAX_POR_DIA con los slots activos observados; la razón para no crear otro storyboard es que no existe una asignación editorial/rotacional respaldada para el hueco restante.
- Cher Ami: metadata.json fija fecha_cdmx=2026-11-30 y hueco 23:30; publishAt_utc=2026-12-01T05:30Z equivale a 30-nov 23:30 CDMX, no a un slot del 1-dic. Hay render logs y QA, pero no capsula.mp4 ni frames en el árbol Git. Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR y MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.
- Robot 9-nov: main contiene capsula.mp4 (25,795,339 bytes), portada.jpg, nueve frames, metadata, qa y programacion. El ID ZG4iQgmWrLI tiene publishAt pasado (21-nov 19:00 CDMX). La lectura actual de vistas_historico.json sí encuentra una nota histórica del 21-nov 19:00 con 11 vistas y 0 likes; por tanto, la afirmación previa de que el ID no aparecía allí queda corregida. Esto no prueba su estado actual: metadata conserva privacyStatus=private y programacion dice programado. No cancelar, reprogramar ni redispatchar. No existe archivo historial_youtube en el árbol.
- main/data/publicaciones.json conserva 62 registros (última fecha 24-nov; último publishAt 24-nov 23:00Z); main/data/rotacion.json 39 (último 21-nov); main/data/estilos_usados.json 32 (último proyecto fechado 11-nov); temas_del_dia.json llega a 28-oct; data/cola.json conserva un fallo del 31-oct. No se modificó ningún data/*.json.

### Compuertas y límites de ejecución
- Revalidación manual de los tres storyboards 1–2 dic: 8 escenas, 84 s con cortinilla, voz y prompt_base correctos, capas de mapa/dato presentes, ambiente/SFX por escena, approved_assets=[], NOT_GENERATED y sin rutas de medios. Esto no es ejecución del validador oficial.
- Se intentó checkout sparse de la rama para ejecutar scripts/validar_storyboard.py; falló literalmente con “Could not resolve host: github.com”. El intento alternativo de descarga directa quedó bloqueado porque el visor devolvió DisabledError para raw.githubusercontent.com. Por tanto, el validador estructural real sigue PENDIENTE; no se declara validado.
- Google Trends RSS no fue accesible desde el visor web; la página HTML de respaldo mostró 188 tendencias de México en las últimas 24 h. No se inspeccionó ni modificó ningún secreto. GROK_WEBHOOK_URL y GROK_WEBHOOK_TOKEN aparecen como referencias en el workflow; no se afirma que falten.
- Se mantiene RECEPCION_GROK_NO_CONFIRMADA para los 8 proyectos recientes, los 12 IDs del lote 5–7 nov y el robot 9-nov. No se promovió, movió, canceló ni redispatchó ningún paquete.


### Registro de commits y lectura de vuelta
- Control corregido: commit 533dc114bc6e2ae8eb12616ca90c2ff86623291f; blob verificado 0f25898cb9508780f2abc6b3aa3d71f906716e3e.
- Radar revalidado: commit 8898945acd3aed396e35e0b11924b3168218c475; blob verificado 8eadb764e40a9ce11e461be271289f428ad9f80f.
- La consulta posterior confirmó que esos commits de documentación no dispararon CI ni el workflow Grok; el estado combinado del commit de radar no reporta checks. No se atribuye ejecución de validador a esos commits.


## Reconciliación del cupo ejecutable — 2026-12-01 09:58 CDMX

**Hallazgo de código; no se ejecutó el validador ni se cambió la política.** La nota anterior que concluyó que no se excedía `MAX_POR_DIA` al contar solo ventanas activas no coincide con el gate implementado:

- `scripts/registro_editorial.py::calendario_principal` lee todas las entradas de la columna YouTube del plan semanal de `main` y crea una ocupación por cada una; no filtra por ventana horaria.
- `registros_dia` suma esas ocupaciones con los proyectos de feature. `_merge_main_occupations` solo fusiona por mismo `project_id` o por misma fecha + hora + tema normalizado; dos temas distintos en la misma hora permanecen como conflicto separado.
- `scripts/rotacion.py::exigir_cupo` usa `MAX_POR_DIA=5`; excluye el proyecto que se está evaluando y registros `_source=bloqueado`, pero no filtra por ventana activa.

Recuento que ve ese código para el plan de YouTube de `main:planes/2026-11-29_semana.md`:

| Fecha | Main | Proyectos feature | Total observado por el gate | Resultado |
|---|---:|---:|---:|---|
| 2026-12-01 | 4 (00:30, 07:00, 12:00, 18:00) | 2 (bosques 17:00; elefantes 07:00) | 6 | **6/5 — límite excedido** |
| 2026-12-02 | 4 (00:30, 07:00, 12:00, 18:00) | 1 (minería 07:00) | 5 | **5/5 — cupo lleno** |

Además, elefantes 07:00 colisiona con Odiseo en `main`; minería 07:00 colisiona con Odín. El borrador de bosques ya ocupa 17:00. Por tanto, no se crea storyboard alterno ni se promueve contenido para esas fechas. La diferencia entre “ventanas activas” y “cupo diario total” queda como **DISCREPANCIA_POLITICA_CODIGO**; requiere decisión del propietario antes de cambiar la gate. No se tocaron `data/*.json`, horarios, código ni proyectos.

**Clasificación:** código leído y verificado; los totales 6/5 y 5/5 son inferencia aritmética del camino de código, no salida de una ejecución de `rotacion.py`.


## Revalidación de fuentes — 2026-12-01 09:58 CDMX

- RSS consultados según `scripts/tendencias.py`: ScienceDaily `top/science.xml`, `top/health.xml` y `space_time.xml` devolvieron **400 Unsupported content-type: application/xml**; Phys.org `rss-feed/` devolvió **400 Unsupported content-type: text/xml**; NASA News Release, Nature RSS y UNAM Global devolvieron **400 Unsupported content-type: application/rss+xml**; ESA Space Science devolvió **404 Not Found**; EurekAlert y Agencia SINC devolvieron **URL ... is not accessible via this tool**. Google Trends RSS México también devolvió **URL ... is not accessible via this tool**.
- Respaldo oficial: Google Trends HTML México abrió en “Past 24 hours”; muestra **1–25 de 161 tendencias**. Los 25 primeros términos visibles no aportan candidato científico admisible. Este corte reemplaza el conteo anterior de 188 para la consulta actual; no se infiere una tendencia científica a partir de términos generales.
- Crossref REST y `doi.org` se intentaron para los cinco DOI de la ficha; los diez accesos devolvieron **URL ... is not accessible via this tool**. Cuatro páginas editoriales de Nature redirigieron a `idp.nature.com` y no fueron accesibles; sí abrió `https://www.nature.com/articles/s41565-026-02340-9`, que indica publicación el 27-nov-2026 y expone el resumen del estudio de nanolattices. Esto no equivale a verificación Crossref nueva. Se conservan los estados de fuente ya registrados; no se elevó ningún DOI por inferencia.

**No se generó candidato ni storyboard nuevo:** la consulta de tendencias no aportó tema admisible y los slots del 1–2 dic siguen ocupados/bloqueados por las compuertas anteriores.


## Corte de verificación adicional — 2026-12-01 09:58 CDMX

- **Inventario de storyboards:** se releen los 8 proyectos recientes (27-nov a 2-dic) y los 12 IDs del lote 5–7 nov. Los 20 estados individuales `cola/estado/<id>.json` devolvieron HTTP 404; se conserva `RECEPCION_GROK_NO_CONFIRMADA` y `NOT_DISPATCHABLE`. No se creó ni modificó estado Grok.
- **Estructura manual:** los 20 expedientes revisados declaran `approved_assets=[]`, `export.render_status=NOT_GENERATED` y duración total 84 s; escenas entre 7 y 8. El proyecto `2026-11-05_inter-arboles-se-comunican` tiene 169 palabras, una por debajo del mínimo contractual de 170. No se reescribió la narración ni se cambió su QA FAIL 78. Esta cuenta manual no sustituye la ejecución del validador oficial.
- **QA narrativo ya registrado:** 8 proyectos recientes: 5 PASS / 3 FAIL; lote 5–7 nov: 2 PASS / 10 FAIL. Se conservaron los registros existentes; no se repitió ningún PASS.
- **Actions main:** run trabajador `46627387163` SUCCESS (2026-12-01 10:31:11Z); el log termina en `[trabajador] sin trabajo en cola.` Run callback `46630432104` SUCCESS (10:49:36Z); el log no muestra salida `creado:` ni `ya existe:`, por lo que no hay evidencia de issues callback nuevos en ese run.
- **Actions feature:** run `46526348748` SUCCESS valida únicamente `proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`; ejecuta `validar_storyboard.py` sin `--check-doi`. No acredita DOI/Crossref ni valida los 20 expedientes de este corte.
- Sin promoción, redispatch, workflow manual, cambios de `data/*.json`, producción ni publicación.
