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


## Reauditoría de cierre — 2026-12-01 15:42 CDMX

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**HEAD observado:** `2d54dd4b1c94e277a3fc620f33b490118414630a` (commit documental; no añadió storyboards).  
**Alcance:** relectura de briefs, inventario, contratos, plantilla, catálogo, todos los JSON de `data/`, registro, procesador, workflow, proyectos del día, lote 5–7 nov, backlog con QA pendiente/inválido/contradictorio, cola, bloqueados, handoffs, salidas, publicaciones, main y PR abiertos.

### 1. Briefs e inventario vigente

- `docs/briefs/2026-12-01_RADAR_CAPCOT.md` contiene cinco candidatos: resiliencia de bosques, integración social de elefantes huérfanos, minería/PM2.5, nanorrejillas presinápticas ELKS/RIM y bloqueo molecular de litio en perovskitas.
- En la rama feature hay **dos** storyboards con fecha objetivo 1-dic: `2026-12-01_diversidad-resiliencia-bosques` y `2026-12-01_elefantes-huerfanos-integracion-social`. Hay un borrador futuro: `2026-12-02_mineria-pm25-regional`. Los otros dos candidatos del radar no tienen storyboard en `proyectos/`.
- El árbol contiene 98 rutas `proyectos/*/storyboard.json`. Se hizo inventario de sus QA y estados; siete artefactos sin fecha son demos/lotes heredados, no slots activos. Los borradores fechados del lote 5–7 nov fueron creados/confirmados en GitHub el 18-nov, aunque su `fecha_objetivo` sea 5, 6 o 7-nov. Los tres proyectos 1–2 dic de feature tienen su último commit el 29-nov.
- No apareció un storyboard nuevo en feature después de la última ejecución del auditor; el HEAD actual posterior es documental. Sí apareció en **main** un paquete nuevo: `2026-12-01_biopykrete-super-hielo`, commit `f8c6f152c140e9c7f014dc3bc3d1b28faeabf5ad`, 2026-12-01 16:38:27Z.
- `cola/entrada/` de feature no contiene ningún JSON plano ni paquete del 1-dic. El único paquete de entrada de feature es el robot del 9-nov, anidado. En main hay un paquete del 1-dic para BioPykrete, también anidado.

### 2. Proyectos del día y del siguiente slot

| Project ID | Creación/último commit | Fecha objetivo / slot | Escenas | Palabras | Total con cortinilla | QA narrativo leído de GitHub | Estado de handoff |
|---|---|---|---:|---:|---:|---|---|
| `2026-12-01_diversidad-resiliencia-bosques` | 29-nov | 1-dic / 17:00 | 8 | 196 | 84 s | **FAIL 78** | NOT_DISPATCHABLE; RECEPCION_GROK_NO_CONFIRMADA |
| `2026-12-01_elefantes-huerfanos-integracion-social` | 29-nov | 1-dic / 07:00 | 8 | 189 | 84 s | **PASS 88** | NOT_DISPATCHABLE; RECEPCION_GROK_NO_CONFIRMADA |
| `2026-12-02_mineria-pm25-regional` | 29-nov | 2-dic / 07:00 | 8 | 188 | 84 s | **FAIL 78** | NOT_DISPATCHABLE; RECEPCION_GROK_NO_CONFIRMADA |

Los tres cumplen en revisión estática: 7–9 escenas, 170–235 palabras, gancho de máximo seis palabras, 78 s de escenas + cortinilla de 6 s, voz `edge-tts / es-MX-JorgeNeural / +7% / -2Hz`, seis campos de `narrative_contract`, `source_ids` resueltos, `prompt_base` literal del catálogo, mapa y capa de dato, ambiente/SFX, `approved_assets=[]`, `export.render_status=NOT_GENERATED` y ninguna ruta de assets. Esto es **revisión estática**, no ejecución del validador oficial. Los DOI almacenados como verificados no se revalidaron contra Crossref en este run.

- Bosques: `giro_cientifico_explicado=false`; flags `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO` y `STAKES_INSUFICIENTES`.
- Elefantes: los siete checks true y `critical_flags=[]`; se conserva PASS 88, sin repetir lectura porque la narración no cambió desde el commit de QA del 29-nov.
- Minería: `giro_cientifico_explicado=false`; flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`.

`slot_cesta` no está informado en los dos storyboards del 1-dic; minería conserva `manana`. No se infiere una cesta ausente.

### 3. Paquete nuevo en main y cruce de ramas

`main:proyectos/2026-12-01_biopykrete-super-hielo/programacion.json` fija `publish_at=2026-12-01T23:15:00Z`, equivalente a 17:15 CDMX, con `estado=programado_paquete_listo_falta_montar` y privacidad `private→público a esa hora`. El mismo paquete está en `main:cola/entrada/2026-12-01_biopykrete-super-hielo/storyboard.json`, pero en directorio anidado.

- No es el mismo minuto que bosques (17:00), pero sí cae dentro de la misma ventana activa 16:30–18:00: **CONFLICTO_DE_VENTANA_ENTRE_RAMAS / PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se crea un segundo paquete en esa ventana.
- El storyboard main tiene 7 escenas, 126 palabras, 71.5 s de escenas + 6 s de cortinilla = 77.5 s frente a target 85; carece de `narrative_contract`, `narrative_qa` y los seis campos narrativos por escena. Introduce `asset_filename` en las siete escenas y `export.filename=capsula.mp4`; no contiene `approved_assets=[]` ni `export.render_status=NOT_GENERATED`. No es preproducción apta.
- Las rutas `frames/scene_00*.jpg` y `capsula.mp4` referidas no aparecen en el árbol Git: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. No se afirma que esos medios existan.
- El plan main reserva 1-dic 07:00 para Odiseo; coincide con el slot de elefantes, aunque el plan no incluye un video_id para Odiseo. Se registra conflicto de slot por reserva explícita del plan, no recepción ni publicación confirmada.
- El plan main reserva 2-dic 07:00 para Odín, video_id `Cgh3iGoZp4M`: **CONFLICTO_DE_SLOT_ENTRE_RAMAS** con minería.
- La parrilla main del 30-nov reserva 07:00 para Tiresias, video_id `OBhUXGQVEm0`; feature tiene rapaces a 07:00. Main también tiene Silicio aromático programado a 17:15, misma ventana que el borrador de líquenes a 17:00.

**Corrección del conteo de cupo de 1-dic:** la lectura anterior 6/5 no incluía el paquete main BioPykrete añadido el 1-dic. El gate implementado lee el plan main y los paquetes main con `programacion.json`; para 1-dic observa cuatro entradas del plan + BioPykrete + dos proyectos feature = **7/5**. Para 2-dic observa cuatro entradas del plan + minería = **5/5**. Para 30-nov observa cuatro entradas del plan + Silicio a 17:15 + los dos proyectos feature = **7/5**. Es inferencia estática del camino de código, no salida de una ejecución de `rotacion.py`. El gate cuenta las entradas del plan por fecha incluso si 00:30/12:00 quedan fuera de ventanas activas.

### 4. Cola, dispatch y recepción Grok

- `.github/workflows/capcot-grok-dispatch.yml` escucha `cola/entrada/*.json`; el selector manual usa `cola/entrada/${project_id}.json` y el modo all ejecuta búsqueda con `-maxdepth 1`. No reconoce `cola/entrada/<project_id>/storyboard.json`.
- El procesador `scripts/procesar_cola.py` sí recorre archivos planos y `*/storyboard.json`, y filtra por fecha del archivo. Su fecha por defecto es la local CDMX actual, pero `--fecha` permite pasar una fecha histórica: el filtro depende del argumento y no impide explícitamente que se invoque con una fecha pasada.
- `scripts/registro_editorial.py` recorre storyboards a profundidad en proyectos/cola/bloqueados/salidas. Los handoffs de `handoffs/grok_inbox/` se reportan por una función separada; no se deben confundir con registros individuales de Grok.
- El único paquete feature en cola sigue siendo `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`: **NOT_DISPATCHABLE** por estar anidado. El marker `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json` tiene `status=pending`, `branch=main`, `created_at=2026-11-09T18:39:54-06:00` y receipt_id `repo-2026-11-09_dato-robot-ensambla-orbita-7ea62b5e0081`. Prueba marker/payload pendiente, no lectura por Grok.
- El paquete main BioPykrete también está anidado y no coincide con el selector plano.
- Se consultaron 20 rutas individuales `cola/estado/<project_id>.json` (los 3 proyectos 1–2 dic, los 12 del lote 5–7 nov, robot 9-nov, los 2 proyectos 18-nov y los 2 del 30-nov): **todas devolvieron HTTP 404**. Para cada una se conserva exactamente **RECEPCION_GROK_NO_CONFIRMADA**. La ruta de estado también devuelve 404 para BioPykrete en main.
- `data/cola.json` conserva un fallo histórico del 31-oct cuya ruta plana `cola/entrada/2026-10-31_pardelas-jetlag-solar.json` devuelve 404. No se reconstruyó ni se creó ningún archivo.

### 5. Lote obligatorio 5–7 nov: agenda, QA y estructura

Los 12 storyboards actuales coinciden exactamente con `data/horario_semana_2026-11-01_07.json` en `project_id`, `fecha_objetivo`, `slot_local` y `slot_cesta`. Sus fechas objetivo son 5–7 nov, pero los archivos fueron creados/confirmados el 18-nov. No hay desajuste de tema-slot en el lote. El storyboard canónico `2026-11-05_inter-arboles-se-comunican` sigue tratando redes micorrícicas comunes y Karst et al. 2023: **no se marca desajuste temático**. Su QA permanece FAIL 78 por apertura genérica, no por tema.

| Project ID | Escenas / palabras | QA vigente | Checks false | Critical flags |
|---|---:|---|---|---|
| `2026-11-05_kids-dia-en-venus` | 7 / 170 | PASS 88 | ninguno | [] |
| `2026-11-05_comida-palomitas` | 8 / 177 | FAIL 82 | apertura_in_medias_res; progresion_por_escena | `APERTURA_DEFINICIONAL_NO_IN_MEDIAS_RES`; `ESCENA_6_REITERA_CAUSAS_DE_GRANOS_NO_REVENTADOS_SIN_INFORMACION_NUEVA` |
| `2026-11-05_inter-arboles-se-comunican` | 7 / 169 | FAIL 78 | apertura_in_medias_res | `APERTURA_GENERICA_NO_IN_MEDIAS_RES` |
| `2026-11-05_inter-rayo-globular` | 7 / 178 | FAIL 81 | apertura_in_medias_res | `APERTURA_HISTORICA_DESCRIPTIVA_NO_IN_MEDIAS_RES` |
| `2026-11-06_kids-ballena-azul-corazon` | 7 / 170 | FAIL 80 | payoff_cierre_apertura | `PAYOFF_SOBREAFIRMA_CASI_SE_DETIENE` |
| `2026-11-06_comida-aguacate-negro` | 7 / 181 | FAIL 79 | progresion_por_escena; transiciones_causales | `REPETICION_ESCENAS_5_6_SIN_AVANCE_CAUSAL` |
| `2026-11-06_inter-ranas-congeladas` | 7 / 184 | FAIL 83 | progresion_por_escena; transiciones_causales | `REPETICION_ESCENAS_5_6_LIMITES_DE_ESPECIE_Y_CONDICIONES` |
| `2026-11-06_inter-arena-cantante` | 7 / 206 | PASS 94 | ninguno | [] |
| `2026-11-07_kids-huesos-bebe` | 7 / 179 | FAIL 82 | progresion_por_escena; transiciones_causales | `ESCENA_6_REPITE_VARIACION_DE_CONTEO_Y_FUSION` |
| `2026-11-07_comida-hielo-caliente` | 7 / 178 | FAIL 81 | apertura_in_medias_res | `APERTURA_DE_CREENCIAS_NO_IN_MEDIAS_RES` |
| `2026-11-07_inter-pulpo-suenos` | 7 / 173 | FAIL 72 | progresion_por_escena; transiciones_causales; giro_cientifico_explicado; limite_evidencia_explicito; payoff_cierre_apertura | `FUENTE_PRIMARIA_CORRESPONDE_A_OCTOPUS_LAQUEUS_NO_INSULARIS`; `REPETICION_ESCENAS_5_6_Y_PAYOFF_VAGO` |
| `2026-11-07_inter-nubes-pesan` | 7 / 227 | FAIL 78 | progresion_por_escena; transiciones_causales; payoff_cierre_apertura | `ESCENA_7_REITERA_CIFRA_Y_LIMITE_SIN_PAYOFF_DE_SUSPENSION` |

Los 12 tienen cortinilla de 6 s, target 84 s, total 84 s, gancho ≤6 palabras, voz correcta, source_ids resueltos, prompt_base del catálogo, ambiente/SFX y `approved_assets=[]`, `NOT_GENERATED`, sin `asset_filename`/rutas de assets. **La estructura estática no pasa en ninguno:** faltan en todas las escenas los seis campos exigidos por la plantilla/validador: `dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue` y `new_information`. Árboles además tiene 169 palabras (una debajo del mínimo) y no tiene capa de mapa ni de dato/gráfico. Por tanto, los dos PASS narrativos (Venus 88 y Arena 94) **no son promovibles**.

- Los bloqueados con alias `2026-11-05_inter-arboles-mito-respiran` y `2026-11-07_extra-nubes-pesan` son variantes/material de origen, no sustituyen al storyboard canónico. `extra-nubes-pesan` conserva el mismo project_id de nubes; no se cuenta como segundo proyecto.
- Main registra `2026-11-07_comida-hielo-caliente` con YouTube ID `HSgrnejAcaI`, publishAt 2026-11-11T19:30:00Z (13:30 CDMX), privacidad `private→public`; la nota dice que el ID ya no aparecía en el canal al 12-nov, pero TikTok/Facebook sí figuran publicados. Main registra `2026-11-07_inter-nubes-pesan` con YouTube ID `4Qpl17Ts_vI`, publishAt 2026-11-12T13:00:00Z (07:00 CDMX), privacidad public y TikTok/Facebook publicados. Ambos tienen QA narrativo FAIL registrado el 18-nov después de su publicación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**.
- Main tiene otro proyecto, `2026-11-07_arboles-comunicacion-bosque`, publicado 13-nov 13:30 con ID `EX0W3q-yKRw`; es un project_id distinto, pero comparte tema general con el storyboard canónico de árboles. Se registra solapamiento temático, no desajuste de tema-slot.
- Main tiene `2026-11-07_barreleye-4k` programado como paquete a 17:15 CDMX (`publish_at=2026-11-07T23:15:00Z`), `mp4=false`, `yt_programado=false`. Está en la misma ventana 16:30–18:00 que pulpo 17:00 y nubes 17:45: conflicto de ventana, aunque no publicación confirmada.
- Los registros de publicación de Hielo/Nubes/Árboles refieren MP4 que no aparecen en el árbol Git: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. No se afirma que existan localmente.

### 6. Backlog interdía y QA contradictorio

Los QA ya existentes se conservaron; no se repitió lectura fría cuando el commit más reciente solo tocó fuentes, metadatos o el propio registro QA y la narración no cambió.

- **31 borradores del 24–30 oct** mantienen `narrative_qa=FAIL`, score 0 y `REVISION_INDEPENDIENTE_AUSENTE`: 24-oct (abejas-bullying, ideonella-pet, osedax-comehuesos, serpientes-que-ruedan); 25-oct (ave-jurasica-sin-vuelo, corales-contacto, reina-olor, sueno-electricidad-qom); 26-oct (baffin-bay-ice-shelf, catrina-posada-monerismo, hongo-gente-diminuta, papel-picado-dia-muertos, papel-picado-dia-muertos_parte2, pimiento-verde-rojo); 27-oct (cempasuchil-ciencia, corneja-decision-rapida, ddm-parte3-pomuch, familia-ajolote, kids-serpiente-voladora, noct-anfibio-marino); 28-oct (ddm-parte4-templo-mayor, familia-voyager-disco-oro, kids-titanoboa, monarca-almas, mosquito-fruitless-audicion, noct-lince-milanos, pan-de-muerto-huesos); 29-oct (juno-choque-proa, muralismo-cu); 30-oct (arqueas-origen-eucariotas, kromdraai-primera-fecha).
- 31-oct: murcielagos FAIL 72; pardelas FAIL 0; sequías FAIL 56; SmartPE FAIL 80. 1-nov: cebolla FAIL 79 y pulpo FAIL 72. 2-nov: pan-duro FAIL 84.
- 9-nov robot: QA PASS 90 y revisión_basis correcta; su entrada anidada no es despachable y el marker pending no acredita recepción. Se conserva fuera de un nuevo dispatch.
- 15-nov Quasar: FAIL 0, con revisión independiente no acreditada; no se promueve.
- 18-nov catorce campos hidrotermales: FAIL 68, permanece en proyectos. Kuroshio: PASS 90; Actions run 46526348748 validó estructura, pero no ejecutó `--check-doi`; su `ESTADO_EJECUCION.md` conserva correctamente `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`.
- 19-nov luz/dos manos PASS 91 y estrella/dentro de estrella PASS 90, pero ambos `estado=BORRADOR_INVESTIGADOR_PENDIENTE_AUDITOR`: discrepancia documental porque el JSON ya contiene PASS independiente. No se cambió el estado ni se promovió; DOI y demás compuertas siguen pendientes.
- 20-nov sapropeles PASS 91 (DOI pendiente); marea cerebral FAIL 82.
- 21-nov Fentale PASS 90; Homo erectus FAIL 83; pulsar gamma FAIL 83.
- 22-nov BAO FAIL 84; genes/estatura FAIL 72; Voyager FAIL 83; yubarta PASS 90.
- 23-nov supersequías FAIL 82; biodiversidad tropical FAIL 82.
- 27-nov PAV1 PASS 90 pero falla estructura estática por ambiente/SFX incompleto; registros intermareales PASS 90 y estructura estática correcta, sin ejecución DOI.
- 28-nov llantas PASS 90 y estructura estática correcta, sin ejecución DOI.
- 30-nov líquenes PASS 93 pero falla estructura estática por ausencia de capa de dato/gráfico y ambiente/SFX incompleto; rapaces FAIL 82. Main reserva Tiresias 07:00 y Silicio 17:15, por lo que ambos slots feature chocan por minuto/ventana.
- Los siete artefactos demo/lote sin fecha no tienen narrative_qa; se conservan como material de prueba, fuera de selección y promoción.

### 7. Temas, estilos y frescura de data

Se leyeron todos los JSON de `data/` existentes; ninguno se modificó. La rama feature está más atrasada que main:

| Archivo | Feature | Main |
|---|---|---|
| `publicaciones.json` | 22 registros, último 31-oct | 62 registros, último 24-nov |
| `rotacion.json` | 27 registros, último 31-oct | 39 registros, último 21-nov |
| `horarios.json` | actualizado 9-nov | actualizado 23-nov |
| `temas_del_dia.json` | último 28-oct | último 28-oct |
| `estilos_usados.json` | 21 entradas, sin fecha propia | 32 entradas, referencias de proyecto hasta 11-nov |
| `cola.json` | conserva fallo del 31-oct con ruta inexistente | no reemplaza al inventario real de cola |

Los estilos del catálogo existen y sus prompt_base coinciden, pero la rotación no puede certificarse con registros incompletos. Repeticiones observables entre storyboards y outputs: `papel_rasgado_capas` (árboles 5-nov y ranas 6-nov; también sinergia-algas y árbol main publicado), `dibujo_cientifico_scratchboard` (ballena y ADN main), `linea_fina` (aguacate y comida main), `art_deco_poster` (arena y Juno main), `amigurumi` (pulpo 7-nov y elefantes 1-dic) y `atlas_antiguo` (nubes 7-nov, Kuroshio 18-nov, intermareales 27-nov y minería 2-dic). No se cambian estilos ni decisiones editoriales.
 
No existe archivo `historial_youtube` en los árboles consultados. Los 12 slots del lote 5–7 nov no contienen IDs históricos que indiquen duplicado. No se borró ni canceló ningún ID externo.

### 8. Actions, PRs y ejecución real

- Último CI de la rama: Actions **46526348748**, run 30, SUCCESS, 30-nov 22:22:02Z, commit `c4542dd74621a40a99f31a9e04a906bc81674219`. Ejecutó `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json` y comprobaciones de `approved_assets=[]` / `NOT_GENERATED`; no usó `--check-doi`, no valida los proyectos 1–2 dic ni el lote 5–7 nov, y no corresponde al HEAD actual.
- Último run del workflow `capcot-grok-dispatch` encontrado: run 129, 1-nov, FAILURE; GitHub no devolvió jobs ni logs, por lo que no hay error literal disponible para ese run.
- Último run de entrega automática legado: run 147, 1-nov, FAILURE. Log literal: **`Falta configurar GROK_WEBHOOK_URL.`** No se obtuvo evidencia de que `GROK_WEBHOOK_TOKEN` falte; no se consultaron valores de secretos.
- PR abiertos y no integrados: #3 feature→main (workflow, scripts, contratos, plantillas y data); #14 `chatgpt/quasar-audit-fixes-20261115`→main (storyboard/ledger, añade `asset_filename` a ocho escenas y conserva QA FAIL 82; no apto); #15 `codex/doi-and-map-validation`→feature (validador/tests; no ejecutado ni integrado); #6 `chatgpt/supervisor`→feature (workflow supervisor separado, `secrets: inherit`). No se hizo merge ni se trató ningún PR como integrado.
- No se revisaron APIs porque no se encontró un cambio oficial nuevo sustentado que afecte este contrato.

### 9. Resultado de este corte

- **Cero promociones.** Los dos PASS del lote 5–7 nov fallan estructura; elefantes 1-dic tiene PASS pero colisiona con el plan main y el cupo; el resto falla QA, estructura, DOI o slot.
- **Cero escrituras** en `cola/entrada/`, `cola/bloqueados/`, `cola/estado/`, `data/*.json`, storyboards, main, workflows, secretos o permisos.
- **Cero producción:** no se generaron cápsulas, frames, imágenes, voz, audio, video, renders o placeholders; no se publicó, no se despachó payload y no se consumieron créditos.
- Único cambio de este run: actualización de este documento de control. La revisión estática no se presenta como ejecución del validador oficial.


### Aclaración de QA en frío y tratamiento de bloqueados

- Los 12 JSON del lote 5–7 nov conservan `review_basis=lectura_en_frio_solo_narracion`, `reviewer_role=auditor_capcot_independiente`, siete checks explícitos y `critical_flags` conforme a sus valores actuales. Los tres proyectos 1–2 dic también conservan esa base y el rol auditor. Los scores/statuses de las tablas son los valores releídos, no una estimación nueva.
- No se repitió la lectura narrativa de ningún PASS cuyo texto de narración no cambió desde el commit de QA. Los FAIL existentes tampoco se reescribieron. No se insertó ni modificó ningún `narrative_qa` en esta pasada.
- No hay copias de los 12 proyectos del lote en `cola/entrada/`; por tanto no había una copia heredada FAIL que mover. Las variantes observadas ya están bajo `cola/bloqueados/` y se conservaron íntegras. Los FAIL actuales de 1-dic/2-dic tampoco tienen copia en entrada.
- No hay `salidas/<project_id>/` para los tres proyectos feature del 1–2 dic ni QA audiovisual que pueda sustituir la lectura narrativa. Ningún `salidas/*/qa.json` se usó como `narrative_qa`.
- Para el lote 5–7 nov, los dos PASS narrativos continúan sin promoción por los defectos estructurales descritos. Para los dos proyectos 1-dic, PASS 88 de elefantes sigue bloqueado por slot/cupo; bosques FAIL 78 no se promueve. Minería 2-dic FAIL 78 no se promueve.


### Identidad Git al cierre

El HEAD de código observado antes de escribir el informe fue `2d54dd4b1c94e277a3fc620f33b490118414630a`. El HEAD de código observado antes de documentar fue `2d54dd4b1c94e277a3fc620f33b490118414630a`. Los commits posteriores de este run modificaron únicamente este brief; no cambiaron storyboards, scripts, workflows, data, cola ni estados.


## Revalidación adicional — 2026-12-01 16:02 CDMX

**HEAD de feature al iniciar esta revisión:** `19c10aa0dc6182f92efeb236a9df0df80eaeed4b`. **HEAD de main observado:** `0c993155fe8ff5a9963d616c6063e7a86b33872d`. No se escribió en main.

### Conteos estructurales del lote 5–7 nov, leídos de vuelta

Se reprodujo únicamente el conteo de `scripts/validar_storyboard.py::words()` y `len(scenes)` sobre los 12 JSON vigentes; **no se ejecutó el validador oficial**. Los valores actuales son:

| Project ID | Escenas | Palabras | narrative_qa | Score | Mapa + dato |
|---|---:|---:|---|---:|---|
| 2026-11-05_kids-dia-en-venus | 7 | 170 | PASS | 88 | Sí |
| 2026-11-05_comida-palomitas | 7 | 173 | FAIL | 82 | Sí |
| 2026-11-05_inter-arboles-se-comunican | 8 | 169 | FAIL | 78 | No |
| 2026-11-05_inter-rayo-globular | 7 | 197 | FAIL | 81 | Sí |
| 2026-11-06_kids-ballena-azul-corazon | 7 | 174 | FAIL | 80 | Sí |
| 2026-11-06_comida-aguacate-negro | 7 | 170 | FAIL | 79 | Sí |
| 2026-11-06_inter-ranas-congeladas | 7 | 177 | FAIL | 83 | Sí |
| 2026-11-06_inter-arena-cantante | 7 | 206 | PASS | 94 | Sí |
| 2026-11-07_kids-huesos-bebe | 7 | 172 | FAIL | 82 | Sí |
| 2026-11-07_comida-hielo-caliente | 7 | 172 | FAIL | 81 | Sí |
| 2026-11-07_inter-pulpo-suenos | 7 | 170 | FAIL | 72 | Sí |
| 2026-11-07_inter-nubes-pesan | 7 | 221 | FAIL | 78 | Sí |

Los 12 conservan 78 s de escenas + 6 s de cortinilla = 84 s, objetivo 84 s, voz `edge-tts / es-MX-JorgeNeural / +7% / -2Hz`, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin `asset_filename`, `asset_type` ni `export.filename`. Los seis campos narrativos por escena (`dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue`, `new_information`) faltan en **cada escena**: 42 campos en cada storyboard de 7 escenas y 48 en Árboles, de 8 escenas. Los seis campos de `narrative_contract` sí están presentes. Árboles también carece de capa mapa y dato; los otros once tienen ambas. Por tanto, no hay PASS estructural ni promoción. La reproducción de conteos no sustituye la ejecución del validador oficial.

### Riesgo de afirmación en el paquete BioPykrete de main

La lectura del storyboard principal confirma que la escena 1 afirma que un bloque de hielo soporta el peso de un automóvil. El artículo primario describe ensayos de compresión no confinada y energía de fractura; no reporta una prueba con vehículo. La frase no está respaldada por el estudio. La escena 6 también llama al material “local”; la fuente no establece esa disponibilidad local. La biodegradabilidad sí aparece como propiedad propuesta, y el uso en infraestructura ártica sigue siendo prueba de concepto sujeto a pruebas adicionales. No se editó main ni se reescribieron claims. Se conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` y `RECEPCION_GROK_NO_CONFIRMADA` ya registrados para ese paquete.

La ficha de tendencia marca publicación `2026-12`, pero PubMed indica `Epub 2026 Aug 2`; el registro de Hebrew University indica publicación en el número de diciembre. La nota de ScienceDaily es del 1-dic, pero no convierte el artículo en investigación publicada en línea esa semana. DOI presente en PubMed y en el registro institucional; **Crossref/resolvedor no verificados**.

### Actions y cierre

- Main: run `46693684565` (push) SUCCESS; run `46693683450` (Semgrep) FAILURE; run `46756422505` (Gitleaks) FAILURE. No se inspeccionaron logs de Gitleaks para evitar exposición de material de secretos; no se leyó ningún valor secreto.
- Feature: CodeQL check-run SUCCESS sobre `2d54dd4`; los commits documentales posteriores no equivalen a validación estructural. PR #3 sigue draft y no mergeable. No se encontró ejecución de `capcot-grok-dispatch`.
- No se dispararon workflows, no se enviaron payloads, no se leyó ni modificó ningún secreto, no se promovió ni redispatchó contenido y no se modificó ningún `data/*.json`.


## Corrección de lectura de Actions — 2026-12-01

La revisión de los endpoints individuales de runs/jobs corrigió la asignación de IDs del párrafo anterior:

- `46693684565` = **semgrep / push / FAILURE**, no SUCCESS. Su log confirma que el escaneo terminó, pero `--error` devolvió exit code 1 por **40 findings blocking**, 361 reglas y 1,593 archivos objetivo.
- `46693683450` = **Push on main / dynamic / SUCCESS**, no Semgrep.
- `46693684607` = **gitleaks / push / SUCCESS**.
- `46756422505` = **gitleaks / schedule / FAILURE**. No se inspeccionó su log para evitar exposición accidental de valores o huellas de secretos; causa exacta sin clasificar.
- Los checks dinámicos de PR #3 para los commits documentales `d4d168c` y `d5b8a31` concluyeron SUCCESS. No ejecutan el validador estructural CAPCOT ni acreditan DOI/Crossref.

La línea anterior que atribuía SUCCESS a Semgrep y FAILURE a `46693683450` queda **sustituida por esta corrección**. No se reintentó Semgrep, no se modificó main y no se inspeccionó ningún secreto.


## Registro de commits de esta ejecución

- Radar: commit `d4d168cfa60b3ae32834a237d4b42cbe4a06c9e2`; blob leído de vuelta `28f13dad7ab7e1095b240a68126271d9c6c5bc5e`.
- Control/QA y claims: commit `d5b8a317264985d396eeebc522a4e5bf1499fcd4`; blob leído de vuelta `d5620ffaf6ee454281b549db94b15c051dbba02b`.
- Corrección de Actions: commit `d038eed3492ff2a38bcbbb6612f3ea7aa50fa6b8`; blob leído de vuelta `4f798ea23f58a0b65d1e4b4e876e084a2626046a`.
- HEAD documental final observado: `d038eed3492ff2a38bcbbb6612f3ea7aa50fa6b8`. No se observó todavía una corrida del validador CAPCOT ni del dispatch sobre ese HEAD.


## Revalidación final de inventario, ramas y handoff — 2026-12-01

### Identidad Git y correcciones de este informe

- HEAD de `feature/capcot-video-discovery-continuity`: `d5b8a317264985d396eeebc522a4e5bf1499fcd4`.
- HEAD de `main`: `0c993155fe8ff5a9963d616c6063e7a86b33872d`. No se escribió en main.
- Desde el HEAD `19c10aa0dc6182f92efeb236a9df0df80eaeed4b`, los commits `d4d168cfa60b3ae32834a237d4b42cbe4a06c9e2` y `d5b8a317264985d396eeebc522a4e5bf1499fcd4` modificaron únicamente `docs/briefs/2026-12-01_RADAR_CAPCOT.md` y este control, respectivamente. No cambiaron storyboards, scripts, workflows, data, cola ni estados. Los narrative_qa leídos siguen siendo los valores vigentes.
- **Corrección de IDs de Actions en la nota 16:02:** la API viva confirma `46693683450` = `Push on main`, SUCCESS; `46693684565` = `semgrep`, FAILURE. La nota anterior intercambió los nombres/resultados de esos dos runs.
- **Corrección del inventario de fixtures:** hay ocho artefactos sin fecha, no siete: un respaldo `2026-11-xx_kids-flamencos-rosas_RESPALDO` y siete demo/lote. Los ocho carecen de `narrative_qa`; no son paquetes fechados ni se seleccionan para producción.
- No existe un archivo dedicado `historial_youtube` en ninguno de los dos árboles. Sin embargo, sí hay IDs de publicación para dos project_id del lote 5–7 nov en `main/data/publicaciones.json`; la afirmación anterior de que ninguno de los 12 slots tenía IDs debe entenderse limitada a la rama feature y no a main.

### Inventario exhaustivo de proyectos

El árbol feature contiene **98** archivos `proyectos/<project_id>/storyboard.json`: **90** IDs con fecha objetivo en el prefijo y ocho artefactos sin fecha. El prefijo identifica la fecha objetivo, no la fecha de creación. La creación no está normalizada en los JSON; los tres borradores 1–2 dic tienen commits de storyboard el 29-nov-2026 entre 08:08:50Z y 08:08:55Z.

IDs fechados encontrados, agrupados por fecha objetivo:

- **2026-10-24:** `2026-10-24_abejas-bullying`, `2026-10-24_ideonella-pet`, `2026-10-24_osedax-comehuesos`, `2026-10-24_serpientes-que-ruedan`.
- **2026-10-25:** `2026-10-25_ave-jurasica-sin-vuelo`, `2026-10-25_corales-contacto`, `2026-10-25_reina-olor`, `2026-10-25_sueno-electricidad-qom`.
- **2026-10-26:** `2026-10-26_baffin-bay-ice-shelf`, `2026-10-26_catrina-posada-monerismo`, `2026-10-26_hongo-gente-diminuta`, `2026-10-26_papel-picado-dia-muertos`, `2026-10-26_papel-picado-dia-muertos_parte2`, `2026-10-26_pimiento-verde-rojo`.
- **2026-10-27:** `2026-10-27_cempasuchil-ciencia`, `2026-10-27_corneja-decision-rapida`, `2026-10-27_ddm-parte3-pomuch`, `2026-10-27_familia-ajolote`, `2026-10-27_kids-serpiente-voladora`, `2026-10-27_noct-anfibio-marino`.
- **2026-10-28:** `2026-10-28_ddm-parte4-templo-mayor`, `2026-10-28_familia-voyager-disco-oro`, `2026-10-28_kids-titanoboa`, `2026-10-28_monarca-almas`, `2026-10-28_mosquito-fruitless-audicion`, `2026-10-28_noct-lince-milanos`, `2026-10-28_pan-de-muerto-huesos`.
- **2026-10-29:** `2026-10-29_juno-choque-proa`, `2026-10-29_muralismo-cu`.
- **2026-10-30:** `2026-10-30_arqueas-origen-eucariotas`, `2026-10-30_kromdraai-primera-fecha`.
- **2026-10-31:** `2026-10-31_murcielagos-viroma-global`, `2026-10-31_pardelas-jetlag-solar`, `2026-10-31_sequias-energia-renovable`, `2026-10-31_smartpe-edicion-plantas`.
- **2026-11-01:** `2026-11-01_dato-cambio-horario-corazon`, `2026-11-01_llorar-cebolla-quimica`, `2026-11-01_pulpo-tres-corazones`, `2026-11-01_red-electrica-pulso-minuto`.
- **2026-11-02:** `2026-11-02_camaron-mantis`, `2026-11-02_comida-pan-duro`.
- **2026-11-03:** `2026-11-03_dato-polvo-africano-microbios`, `2026-11-03_kids-leche-enchilado`.
- **2026-11-04:** `2026-11-04_cielo-azul-atardecer-rojo`, `2026-11-04_dato-polvo-atrapa-oro`.
- **2026-11-05:** `2026-11-05_comida-palomitas`, `2026-11-05_inter-arboles-se-comunican`, `2026-11-05_inter-rayo-globular`, `2026-11-05_kids-dia-en-venus`.
- **2026-11-06:** `2026-11-06_comida-aguacate-negro`, `2026-11-06_inter-arena-cantante`, `2026-11-06_inter-ranas-congeladas`, `2026-11-06_kids-ballena-azul-corazon`.
- **2026-11-07:** `2026-11-07_comida-hielo-caliente`, `2026-11-07_inter-nubes-pesan`, `2026-11-07_inter-pulpo-suenos`, `2026-11-07_kids-huesos-bebe`.
- **2026-11-09:** `2026-11-09_dato-robot-ensambla-orbita`.
- **2026-11-10:** `2026-11-10_comida-aprendizaje-sabor-nutriente`, `2026-11-10_dato-adn-sincroniza-flujo`.
- **2026-11-12:** `2026-11-12_dato-pedorreta-chimpances`.
- **2026-11-13:** `2026-11-13_dato-caracol-16-embriones`.
- **2026-11-14:** `2026-11-14_dato-microplasticos-pantanal`.
- **2026-11-15:** `2026-11-15_dato-dia-diapausa-lestes-sponsa`, `2026-11-15_dato-quasar-pareja-cosmic-dawn`.
- **2026-11-16:** `2026-11-16_dato-polen-desenreda-nanotubos`.
- **2026-11-17:** `2026-11-17_dato-suelo-dos-relojes`.
- **2026-11-18:** `2026-11-18_dato-catorce-campos-hidrotermales`, `2026-11-18_dato-kuroshio-puente-atmosferico`.
- **2026-11-19:** `2026-11-19_dato-dia-luz-dos-manos-oro-poroso`, `2026-11-19_dato-estrella-dentro-de-estrella`.
- **2026-11-20:** `2026-11-20_dato-dia-atlantico-humedad-sapropeles`, `2026-11-20_dato-marea-cerebral-en-sueno`.
- **2026-11-21:** `2026-11-21_fentale-metano-sin-erupcion`, `2026-11-21_homo-erectus-selva-tropical`, `2026-11-21_pulsar-gamma-reticulo`.
- **2026-11-22:** `2026-11-22_bao-estrella-fusion-andromeda`, `2026-11-22_genes-estatura-etapas`, `2026-11-22_voyager-1-un-dia-luz`, `2026-11-22_yubarta-genoma-soplo`.
- **2026-11-23:** `2026-11-23_supersequias-722-eventos`, `2026-11-23_tropical-biodiversity-turnover`.
- **2026-11-27:** `2026-11-27_dato-pav1-bacteriofago`, `2026-11-27_dato-registros-intermareales-1950s`.
- **2026-11-28:** `2026-11-28_llantas-hielo-albedo`.
- **2026-11-30:** `2026-11-30_liquen-gen-cereales`, `2026-11-30_rapaces-clima-reino-unido`.
- **2026-12-01:** `2026-12-01_diversidad-resiliencia-bosques`, `2026-12-01_elefantes-huerfanos-integracion-social`.
- **2026-12-02:** `2026-12-02_mineria-pm25-regional`.

Artefactos sin fecha: `2026-11-xx_kids-flamencos-rosas_RESPALDO`, `demo-001`, `guiones_lote_01`, `lote01-01-el-nino`, `lote01-02-petroleo`, `lote01-03-balon-curva`, `lote01-04-tardigrado`, `lote01-05-chicxulub`. No tienen narrative_qa; se conservan como respaldo/demo/lote, sin fecha objetivo operativa ni promoción.

### Cola, dispatch y recepción

- En feature, `cola/entrada/` contiene exactamente un storyboard y está **anidado**: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`. El marker de handoff declara creación `2026-11-09T18:39:54-06:00`, objetivo 9-nov, slot 23:30 CDMX, branch main y status `pending`. Clasificación de ruta: **NOT_DISPATCHABLE** por el workflow actual; la ruta no coincide con `cola/entrada/*.json` ni con el selector `find ... -maxdepth 1 -name '*.json'`. El procesador sí reconoce el patrón anidado de un nivel, pero su filtro por fecha actual excluye el 9-nov en este run.
- No hay JSON planos `cola/entrada/*.json` en feature ni entradas de cola para 1-dic. Los tres storyboards 1–2 dic siguen en `proyectos/`, por lo que son **NOT_DISPATCHABLE** desde la cola.
- En main hay una entrada del día, también anidada: `cola/entrada/2026-12-01_biopykrete-super-hielo/storyboard.json`, objetivo 1-dic, programación 17:15 CDMX (`publish_at=2026-12-01T23:15:00Z`). También es **NOT_DISPATCHABLE** por el selector de primer nivel.
- `procesar_cola.py` establece la fecha por defecto con `America/Mexico_City`, recoge JSON planos y `cola/entrada/*/storyboard.json`, y compara la fecha del ID con `--fecha`. El procesador filtra por fecha; no convierte un paquete histórico en entrada del día.
- `registro_editorial.py` recorre storyboards anidados en proyectos, cola, bloqueados y salidas. El inventario de `handoffs/grok_inbox/` es separado y no debe confundirse con recepción.
- `handoffs/grok_inbox/` contiene solo el marker pendiente del robot y su README. El marker prueba que se escribió un payload/marker, no que Grok lo leyera.
- La rama feature no contiene ningún JSON bajo `cola/estado/`. Para los tres proyectos 1–2 dic, los 12 del lote 5–7 nov y el robot: **RECEPCION_GROK_NO_CONFIRMADA**. No se creó ni modificó ningún estado Grok.

### Proyectos vigentes 1–2 dic: lectura de vuelta y compuertas

| Project ID | Creación Git del storyboard | Fecha objetivo / slot | Escenas | Palabras | Total con cortinilla | narrative_qa releído |
|---|---|---|---:|---:|---:|---|
| `2026-12-01_diversidad-resiliencia-bosques` | 29-nov 08:08:53Z | 1-dic / 17:00 | 8 | 196 | 84 s | FAIL / 78 |
| `2026-12-01_elefantes-huerfanos-integracion-social` | 29-nov 08:08:50Z | 1-dic / 07:00 | 8 | 189 | 84 s | PASS / 88 |
| `2026-12-02_mineria-pm25-regional` | 29-nov 08:08:55Z | 2-dic / 07:00 | 8 | 188 | 84 s | FAIL / 78 |

Los tres conservan gancho de seis palabras o menos, voz `edge-tts / es-MX-JorgeNeural / +7% / -2Hz`, `source_ids` resolubles, DOI con estado almacenado `VERIFICADO_CROSSREF`, `narrative_contract` con seis campos, los seis campos narrativos por escena, `prompt_base` coincidente con el catálogo, mapa y gráfico, ambiente/SFX completos, cortinilla de 6 s, `approved_assets=[]`, `export.render_status=NOT_GENERATED` y ausencia de `asset_filename`, `asset_type` y rutas de medios. No se encontró exportación ni carpeta de salida. La estructura se revisó estáticamente; no se ejecutó el validador oficial ni `--check-doi` en estos tres proyectos. No se repitió la lectura narrativa: los JSON no cambiaron desde sus commits QA del 29-nov.

- Bosques permanece FAIL 78: el giro científico se nombra, pero no se explica por qué la diversidad cambia de asociación con la resiliencia; stakes insuficientes.
- Elefantes conserva PASS 88 y siete checks verdaderos, pero no se promueve: main reserva 1-dic 07:00 para Odiseo en `planes/2026-11-29_semana.md`. La reserva no trae video_id, pero sí ocupa el mismo slot en la parrilla. Además, el gate estático de cupo arroja 1-dic **6/5** y 2-dic **5/5**.
- Minería permanece FAIL 78: el giro que contrasta la caída regional de PM2.5 con aumentos en algunos países no explica el mecanismo de la caída global. Main reserva 2-dic 07:00 para Odín con YouTube ID `Cgh3iGoZp4M`: conflicto exacto de slot.
- Bosques 17:00 se solapa en la ventana activa con el paquete BioPykrete de main a 17:15. No son la misma hora exacta, pero sí una colisión de ventana. BioPykrete no aparece en `planes/2026-11-29_semana.md` y por eso no entra en el conteo 6/5 del gate; si se considera esa programación adicional, el total operativo del 1-dic sería 7/5. Se registra como discrepancia de inventario/cupo, no se altera el gate.

### Lote obligatorio 5–7 nov: QA vigente y estructura real

Los scores/statuses siguientes son los valores exactos de los JSON releídos en feature; no se recalculó ni sustituyó ningún narrative_qa:

| Project ID | narrative_qa | Score |
|---|---:|---:|
| `2026-11-05_kids-dia-en-venus` | PASS | 88 |
| `2026-11-05_comida-palomitas` | FAIL | 82 |
| `2026-11-05_inter-arboles-se-comunican` | FAIL | 78 |
| `2026-11-05_inter-rayo-globular` | FAIL | 81 |
| `2026-11-06_kids-ballena-azul-corazon` | FAIL | 80 |
| `2026-11-06_comida-aguacate-negro` | FAIL | 79 |
| `2026-11-06_inter-ranas-congeladas` | FAIL | 83 |
| `2026-11-06_inter-arena-cantante` | PASS | 94 |
| `2026-11-07_kids-huesos-bebe` | FAIL | 82 |
| `2026-11-07_comida-hielo-caliente` | FAIL | 81 |
| `2026-11-07_inter-pulpo-suenos` | FAIL | 72 |
| `2026-11-07_inter-nubes-pesan` | FAIL | 78 |

Comprobaciones estructurales reproducidas estáticamente: todos tienen 78 s de escenas + 6 s de cortinilla = 84 s; siete escenas salvo Árboles, que tiene ocho; 170–221 palabras salvo Árboles, que tiene 169; voz y prompt_base presentes; `source_ids` resolubles; `approved_assets=[]`; `export.render_status=NOT_GENERATED`; sin `asset_filename`, `asset_type` ni `export.filename`. Los seis campos de escena `dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue` y `new_information` faltan en todas las escenas de los 12 JSON. `ambiente` está presente, pero `sfx=[]` en todas las escenas de diez proyectos y en parte de las escenas de Rayo globular y Arena cantante. Árboles no contiene capa mapa ni dato/gráfico; los otros once sí. Los seis campos de `narrative_contract` están presentes. No hay PASS estructural ni promoción; los dos PASS narrativos (Venus y Arena) también quedan bloqueados.

La comparación de `project_id`, fecha objetivo, `slot_local` y `slot_cesta` con `data/horario_semana_2026-11-01_07.json` coincide en los 12. Árboles 5-nov es el storyboard canónico sobre redes micorrícicas comunes y Karst et al. 2023; no hay desajuste temático. `2026-11-05_inter-arboles-mito-respiran` es una variante separada en bloqueados. El slot 7-nov 17:45 pertenece exactamente a `2026-11-07_inter-nubes-pesan`; `2026-11-07_extra-nubes-pesan` es material de origen, no un segundo proyecto.

#### Producción y publicaciones preexistentes del lote

- `2026-11-07_comida-hielo-caliente`: main conserva `salidas/`, ID YouTube `HSgrnejAcaI`, `publishAt=2026-11-11T19:30:00Z`, TikTok/Facebook marcados publicados. El QA audiovisual es 21/21 y mide **89.83 s**, dentro de 75–90 s; no es narrative_qa. `metadata.json` y el resultado de `publicacion.json` aún muestran `privacyStatus=private`, mientras `data/publicaciones.json` registra `private→public`. La ficha de horario main todavía dice `pedir_chatgpt`. No se confirma aquí el estado público actual. El árbol de salida no contiene MP4 ni frames de escena verificables: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.
- `2026-11-07_inter-nubes-pesan`: main `data/publicaciones.json` registra ID `4Qpl17Ts_vI`, `publishAt=2026-11-12T13:00:00Z`, privacidad `public`, TikTok/Facebook publicados. No hay carpeta `salidas/` ni paquete de medios verificable para este ID. La ficha de horario main lo mantiene como `pedir_chatgpt` y hora 19:00, mientras el horario feature canónico fija 17:45. Discrepancia documental; **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**.
- `2026-11-05_inter-arboles-se-comunican` no es el mismo project_id que `2026-11-07_arboles-comunicacion-bosque`, pero main ya tiene un output de tema relacionado bajo este último ID: YouTube `EX0W3q-yKRw`, programación 13-nov 13:30 CDMX, TikTok/Facebook publicados. Su QA audiovisual es 21/21 y mide **87.50 s**; no sustituye el narrative_qa del storyboard canónico. `metadata.json` y `publicacion.json` muestran `privacyStatus=private` mientras `programacion.json` dice `private→público`. No se encontraron MP4 ni frames en el árbol: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. Es un output de tema relacionado, no una variante que cambie la identidad del storyboard canónico.

No hay copias de los 12 project_id en `cola/entrada/`; las variantes ya bloqueadas se conservaron íntegras. No se movió ni creó ninguna entrada.

### Backlog, exclusiones y estados

- El escaneo de los 69 storyboards fechados anteriores al 19-nov encontró narrative_qa presente y con esquema válido, salvo las tres excepciones expresamente excluidas: datos del día 23:30 del 3-nov, kids 3-nov 07:00 y dato del día 4-nov 23:30. No se revisaron narrativamente ni se modificaron. Machu Picchu 4-nov 19:00 permanece fuera del alcance y bloqueado. Los ocho fixtures sin fecha tampoco se revisaron narrativamente.
- 18-nov hidrotermales conserva FAIL 68 y el estado documental correcto `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. Kuroshio conserva PASS 90, pero el DOI `10.1038/s41561-026-02139-2` sigue `PENDIENTE_RESOLVEDOR`; el run 46526348748 ejecutó el comando sin `--check-doi`, resultado `OK` estructural, y el estado permanece no apto.
- 19–30 nov: los narrative_qa existentes son válidos y no se repitieron lecturas PASS con narración sin cambios. Permanecen los bloqueos ya registrados: marea cerebral FAIL 82; Homo erectus FAIL 83; pulsar FAIL 83; BAO FAIL 84; genes FAIL 72; Voyager FAIL 83; supersequías FAIL 82; biodiversidad FAIL 82; PAV1 PASS 90 pero estructura ambiente/SFX incompleta; intermareales PASS 90 sin ejecución DOI; llantas PASS 90 sin ejecución DOI; líquenes PASS 93 pero sin capa de dato/gráfico y con ambiente/SFX incompleto; rapaces FAIL 82. Los dos PASS del 19-nov mantienen estado conservador `BORRADOR_INVESTIGADOR_PENDIENTE_AUDITOR`; no se promovieron.

### PRs, Actions y evidencia operativa

PRs abiertos, ninguno integrado:

- **#3** `feature/capcot-video-discovery-continuity` → `main`: 760 archivos; toca storyboards, cola, ledger, workflows, contratos, plantillas y data. Sigue **OPEN / DRAFT / NOT MERGEABLE / DIRTY**; HEAD `d5b8a317...`.
- **#14** `chatgpt/quasar-audit-fixes-20261115` → `main`: storyboard + ledger; añade `asset_filename` a ocho escenas y conserva narrative_qa FAIL/82. No apto.
- **#15** `fix/capcot-map-coordinate-types-20261122` → feature: solo validador y tests; abierto, no integrado.
- **#13** `trabajador/11` → main: auditoría narrativa de cuásares; abierto, no integrado.
- **#6** `fix/supervisor-guardia-20261113` → feature: workflow supervisor y `guardia.config.json`.
- **#4** `fix/robot-frame-location-20261113` → feature: solo `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/ESTADO_EJECUCION.md`.
- **#7**, **#8** y **#9** → main: cambios de dependencias de workflows (`actions/checkout`, `setup-python`, `codeql-action`/Semgrep); no modifican contratos narrativos.

Actions observadas:

- CodeQL PR #3 runs `46759024241` y `46759013063` estaban en progreso para HEAD `d5b8a317` y su padre `d4d168c`; el run completado `46756431801` SUCCESS corresponde al commit anterior `19c10aa` y no ejecuta el validador CAPCOT.
- Worker de cola run `46627387163`, commit `45404bc195579ef71313e2658eeeac16badf5fdb`, comando `python3 scripts/trabajador_cola.py`, SUCCESS; log literal: `[trabajador] sin trabajo en cola.`
- Kuroshio run `46526348748`, commit `c4542dd74621a40a99f31a9e04a906bc81674219`, comando exacto `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`, resultado `OK`; no incluyó `--check-doi`.
- Main: `46693683450` Push on main SUCCESS; `46693684565` Semgrep FAILURE con 40 hallazgos bloqueantes y error literal `Process completed with exit code 1.`; `46756422505` Gitleaks FAILURE con tres coincidencias de tipo secreto en archivos históricos. No se reproducen valores.
- No aparece ejecución de `capcot-grok-dispatch` en las últimas 100 ejecuciones consultadas. El último run conocido sigue siendo #129 del 1-nov, FAILURE, sin jobs/logs disponibles. La entrega legado run #147 falló con el texto literal `Falta configurar GROK_WEBHOOK_URL.`; no hay evidencia de que `GROK_WEBHOOK_TOKEN` falte. No se consultó ningún valor de secreto.

No se ejecutó un validador local: no hay runtime local del repositorio en esta sesión. Se hizo revisión estática y se leyeron logs CI disponibles. Ningún CI reciente ejecutó `scripts/validar_storyboard.py --check-doi` para los proyectos 1–2 dic ni para el lote 5–7 nov. No se revisaron APIs porque no se identificó un cambio oficial nuevo que afecte el contrato.

### Resultado final

- Cero promociones y cero redispatches.
- Cero cambios en storyboards, narrative_qa, data/*.json, cola, bloqueados, estados Grok, workflows, secretos, permisos o main.
- Único archivo modificado por esta actualización: este brief de control en la rama feature.
- No se generaron cápsulas, imágenes, frames, voz, audio, video, renders ni placeholders; no se publicó ni se consumieron créditos.


## Relectura post-commit y estado vivo — 2026-12-01

- HEAD actual de feature después de escribir este informe: `d73280253ea17eb7e5287ce193155b521f5b011f`. HEAD main sigue en `0c993155fe8ff5a9963d616c6063e7a86b33872d`.
- El HEAD `d5b8a317...` mencionado en la sección anterior es el snapshot previo a este addendum. Entre ese snapshot y el HEAD actual, los commits `d038eed3492ff2a38bcbbb6612f3ea7aa50fa6b8`, `85e366df02f04c3dc18c83bd7c1d9c7d64a682db` y `d73280253ea17eb7e5287ce193155b521f5b011f` modificaron únicamente este brief. `d4d168cfa60b3ae32834a237d4b42cbe4a06c9e2` modificó únicamente el radar. No hubo cambios en storyboards, scripts, workflows, data, cola ni estados.
- PR #3 sigue OPEN / DRAFT / NOT MERGEABLE / DIRTY; su head actual es `d73280253ea17eb7e5287ce193155b521f5b011f`, base main. No se hizo merge.
- Relectura de Actions: los CodeQL runs `46759013063`, `46759024241`, `46759438779` y `46759523971` concluyeron SUCCESS. El run más reciente `46759968572` para `d7328025` seguía en progreso al último sondeo. Son checks CodeQL; ninguno ejecuta `scripts/validar_storyboard.py` ni `--check-doi`.
- El estado de `main` y los resultados de Semgrep/Gitleaks no cambian esta conclusión. La revisión del log de Gitleaks solo registra el conteo de tres coincidencias históricas; no se copia ningún valor ni huella de secreto.
- Por tanto, las referencias a runs CodeQL “en progreso” de los commits `d4d168c` y `d5b8a31` en la sección previa describen un snapshot anterior: ambos ya concluyeron SUCCESS. No equivalen a QA estructural ni DOI.

## Revalidación adicional — 2026-12-01 16:29 CDMX

### HEAD, inventario y Actions

- Rama de trabajo: `feature/capcot-video-discovery-continuity`, HEAD `0565a1056cd3661e70ae22574737b50fad9bd65c`.
- `main` consultada en solo lectura, HEAD `0c993155fe8ff5a9963d616c6063e7a86b33872d`.
- Inventario de la rama de trabajo: 98 `storyboard.json` en `proyectos/`, 90 con fecha en el ID y 8 sin fecha. Los tres borradores actuales siguen siendo los dos del 1 dic y el del 2 dic; no apareció un cuarto borrador posterior.
- Última Action de validación de preproducción: run `46526348748`, Kuroshio, éxito. El log ejecutó `python scripts/validar_storyboard.py` sin `--check-doi`; acredita esa validación estructural de Kuroshio, no DOI/Crossref.
- `capcot-grok-dispatch.yml`: los últimos 100 runs no muestran ejecución reciente; las últimas ejecuciones de ese workflow son del 1 nov y fallaron. No se disparó ningún workflow.
- En `main`, `Push on main` terminó en éxito; Gitleaks `46756422505` falló el 1 dic 22:07Z y Semgrep `46693684565` falló el 1 dic 16:38Z. No se abrieron logs de Gitleaks para evitar exponer posibles valores sensibles.

### Borradores actuales en la rama de trabajo

Lectura estática y de metadatos; no se ejecutó el validador sobre estos tres archivos y no se repitió QA narrativo:

| Proyecto | SHA del storyboard | QA existente | Escenas / palabras | Duración con cortinilla | Gancho/título | Estado |
|---|---|---:|---:|---:|---:|---|
| `2026-12-01_diversidad-resiliencia-bosques` | `80d02f8551c1993d423ac2f32e74ee01f1fb2a88` | FAIL / 78 | 8 / 196 | 84 s | 5 palabras | BORRADOR; no apto |
| `2026-12-01_elefantes-huerfanos-integracion-social` | `cf9d76d343a9b8017e140ccdf646f3dc7ececdec` | PASS / 88 | 8 / 189 | 84 s | 6 palabras | QA PASS existente; no promovible por slot |
| `2026-12-02_mineria-pm25-regional` | `17dd8328ccf92d3d12b7ec7beacf6c88d66553e7` | FAIL / 78 | 8 / 188 | 84 s | 6 palabras | BORRADOR; no apto |

Comprobaciones estáticas de los tres: 9:16, voz `es-MX-JorgeNeural` con `+7%` y `-2Hz`, `prompt_base` coincidente con el catálogo para sus tres estilos, capas `mapa` y `dato`, ambiente y SFX por escena, 78 segundos de escenas + cortinilla de 6 segundos, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin `export.filename` y `publicacion.status=PENDIENTE_DECISION_GROK`. No se encontró `ESTADO_EJECUCION.md` para estos proyectos. No se alteró ningún `narrative_qa`.

### Slots y procesamiento preexistente en main

- **1 dic, 07:00:** el plan de `main` reserva el slot para Odiseo. Coincide exactamente con `2026-12-01_elefantes-huerfanos-integracion-social`: `CONFLICTO_DE_SLOT_ENTRE_RAMAS`.
- **1 dic, 17:00:** el storyboard de bosques no coincide exactamente con el programa de BioPykrete a las 17:15, pero ambos están en la misma ventana de tarde y la capacidad diaria está completa: `CONFLICTO_DE_VENTANA_ENTRE_RAMAS`, no conflicto de hora exacta.
- **BioPykrete, 1 dic, 17:15:** el proyecto de `main` tiene 7 escenas, 126 palabras, `export.filename=capsula.mp4` y `programacion.json` con `publish_at=2026-12-01T23:15:00Z` y estado `programado_paquete_listo_falta_montar`. La copia anidada en `cola/entrada/` no coincide: tiene 1 escena y 15 palabras, y no contiene `programacion.json`. No se encontró el medio referenciado ni una salida verificable. Etiquetas: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` y `CONFLICTO_DE_VENTANA_ENTRE_RAMAS`.
- **2 dic, 07:00:** el plan de `main` reserva el slot para Odín; coincide exactamente con `2026-12-02_mineria-pm25-regional`: `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No se encontró storyboard ni copia de cola de Odín; la fila del plan sigue reservando el slot.
- **30 nov, 17:15 — Silicio aromático:** `main` conserva el mismo storyboard en `proyectos/` y `cola/entrada/`, SHA `eb75ac8dcf5296747f2f15481fe8a56dadca8d4a`, 7 escenas y 118 palabras. El proyecto declara `export.filename=capsula.mp4` y `programacion.json` fija `publish_at=2026-11-30T23:15:00Z`; no hay registro en `data/publicaciones.json`, archivo en `salidas/2026-11-30_silicio-aromatico/` ni medio `capsula.mp4` en el árbol. No se redispatcha: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. Su recepción Grok tampoco está confirmada.

No se modificó `main`, no se canceló programación y no se intentó recuperar, montar ni publicar medios.

### Lote de 12 IDs — 5 a 7 nov

Relectura de los 12 storyboards de proyecto. Los estados narrativos existentes siguen siendo 2 PASS y 10 FAIL; no se repitió PASS. La compuerta estructural continúa cerrada:

- 12/12 carecen de los seis campos por escena `dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue` y `new_information`.
- 11/12 tienen capas `mapa` y `dato`; `2026-11-05_inter-arboles-se-comunican` no tiene capa.
- SFX: 10/12 no tienen SFX en ninguna escena; 2/12 tienen SFX solo parcialmente (`2026-11-05_inter-rayo-globular` y `2026-11-06_inter-arena-cantante`). Ambiente sí está presente en los 12.
- Los 12 mantienen `approved_assets=[]`, `NOT_GENERATED` y publicación pendiente. Ninguno es promovible.
- Hay copias heredadas ya bloqueadas para siete IDs: `2026-11-05_inter-rayo-globular`, `2026-11-06_comida-aguacate-negro`, `2026-11-06_inter-ranas-congeladas`, `2026-11-06_inter-arena-cantante`, `2026-11-07_kids-huesos-bebe`, `2026-11-07_inter-pulpo-suenos` y `2026-11-07_inter-nubes-pesan`. No se duplicaron ni movieron.
- `2026-11-07_comida-hielo-caliente` tiene copia en `main/cola/entrada` y video ID publicado en `data/publicaciones.json`: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- `2026-11-07_inter-nubes-pesan` tiene video ID en `data/publicaciones.json`, aunque no tiene carpeta de salida ni copia de entrada: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- `2026-11-05_inter-arboles-se-comunican` tiene un tema relacionado con la salida `2026-11-07_arboles-comunicacion-bosque`, pero son IDs distintos; se registra como riesgo de solapamiento temático, no como identidad de proyecto.

### Recepción Grok y ruta de dispatch

Se consultaron individualmente los estados de los 12 IDs del lote, los tres borradores actuales, el proyecto anidado del 9 nov y los proyectos de main del 30 nov y 1 dic. Los 18 intentos devolvieron el mismo 404 de GitHub Contents:

`NOT_FOUND: Error code: NOT_FOUND; Error: GitHub API error 404: {"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/contents#get-repository-content","status":"404"}`

Para cada uno corresponde registrar exactamente `RECEPCION_GROK_NO_CONFIRMADA`. No se creó ni editó ningún `cola/estado`.

El workflow escucha `cola/entrada/*.json` y su selección manual recorre profundidad máxima 1. Las copias existentes están en directorios anidados con `storyboard.json`; los tres borradores actuales permanecen en `proyectos/`. Por tanto, la ruta actual observada es `NOT_DISPATCHABLE`; `DISPATCHABLE=0`. El proyecto anidado de robot del 9 nov tampoco satisface el patrón plano. No se enviaron payloads. La disponibilidad de nombres de secretos no pudo comprobarse mediante la integración; no se consultaron valores.

### Datos y cierre

- `data/horarios.json` de la rama de trabajo sigue en una revisión del 9 nov; `main` tiene una revisión del 23 nov. `data/rotacion.json`, `data/temas_del_dia.json`, `data/estilos_usados.json` y `data/tendencias_estilos.json` siguen desactualizados (últimas entradas entre 28 y 31 oct). Todos los `data/*.json` se mantuvieron en solo lectura.
- `data/publicaciones.json` de main contiene 62 registros y los IDs históricos indicados. No existe archivo separado `historial_youtube` ni carpeta independiente `publicaciones/` en el árbol consultado.
- No se promovió storyboard, no se creó entrada de cola, no se cambió un estado Grok, no se ejecutó workflow, no se creó medio, no se modificó `main` y no se consumieron créditos.
- El radar complementario y los cinco candidatos nuevos están registrados en `docs/briefs/2026-12-01_RADAR_CAPCOT.md`.

### Intento de ejecución local del validador

Se intentó clonar la rama de trabajo en modo de solo lectura para ejecutar el validador real. Error literal: `fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com`. La descarga alternativa del archivo raw tampoco quedó disponible: `DisabledError` al abrir el URL y `download failed because url not viewed in conversation before` en el intento de descarga. La alternativa compatible fue leer por GitHub Connector el código actual de `scripts/validar_storyboard.py`, catálogo y storyboards, y hacer comprobaciones estáticas de campos. Esto no equivale a ejecutar el validador; por esa razón no se acredita compuerta estructural ejecutada ni se promueve ningún proyecto.

### Corrección de acceso a fuentes del radar — 2026-12-01

Se reabrieron las URL directas antes de cerrar la bitácora. La clasificación conservadora queda así: APS es el único artículo con página de revista accesible y DOI resuelto en este corte; JAMA queda utilizable solo con el resumen oficial de PubMed; Nature, Cell y Advanced Materials quedan `PENDING_SOURCE` hasta recuperar la fuente editorial/resolver el DOI. En concreto: Nature redirige a `idp.nature.com` con error 500; Cell devuelve 403; Wiley y JAMA redirigen con error 500 a sus destinos editoriales/CDN. Los registros PubMed de Cell, Advanced Materials y JAMA sí exponen sus resúmenes, pero no se trataron como acceso al texto editorial completo. No se creó storyboard con ninguno de estos candidatos.



### Revalidación complementaria de ocupación futura — 2026-12-01 16:59 CDMX

Se inspeccionaron en main los dos paquetes de proyectos/2026-12-03_* y sus metadatos de publicación, programación, QA y render. Ambos son procesamiento preexistente; no se creó copia ni se redispatchó.

- **2026-12-03_animal-xin-xin:** publicacion.json contiene YouTube ID FtYrlU7AGeE y publishedAt=2026-11-29T00:22:54Z. metadata.json conserva publishAt=2026-12-03T18:00:00Z (12:00 CDMX); no existe programacion.json. render.log registra capsula.mp4 con duración 85.90 s y qa.json contiene 21 comprobaciones satisfactorias. Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- **2026-12-03_milgram-obediencia:** publicacion.json contiene YouTube ID OSK4fB6yxM8 y publishedAt=2026-11-29T00:21:09Z; metadata.json y programacion.json conservan publishAt=2026-12-04T00:00:00Z, equivalente a 2026-12-03 18:00 CDMX. Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- **Desalineación de calendario:** planes/2026-11-29_semana.md reserva el 3 dic a 00:30 y 07:00 para otros temas, mientras los dos paquetes reales de main muestran publicación/agenda a 12:00 y 18:00. No se trató la diferencia como slot libre ni se reasignó.
- data/rotacion.json no contiene entradas posteriores al 29 nov y data/temas_del_dia.json no ofrece registros para estos días. scripts/registro_editorial.py reconstruye la vista mediante proyectos, cola, salidas y registros de main; la ausencia en esos snapshots no prueba disponibilidad.
- Resultado: no se preparó storyboard para el 3 dic. Los dos proyectos se marcan PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR; la discrepancia plan/paquetes queda documentada para revisión de calendario, sin cancelar ni modificar programación.



### Compuerta de cupo y alternativa de ejecución local — 2026-12-01 16:59 CDMX

- scripts/rotacion.py mantiene MAX_POR_DIA=5 y documenta 23:30 como slot fijo de dato del día, separado de las ventanas variables. El slot 23:30 no aparece ocupado por un paquete de 1 dic en los árboles consultados, pero el conteo reconciliado ya es 6/5 para 1 dic y 5/5 para 2 dic. No se fuerza cupo ni se crea storyboard adicional.
- Los snapshots de data/temas_del_dia.json, data/rotacion.json y data/cierre_diario/ están atrasados respecto de los paquetes recientes. No se interpreta su ausencia como disponibilidad; se conserva la reconciliación con proyectos, cola, publicaciones y calendario de main.
- Alternativa local intentada: git ls-remote al repositorio CAPCOT. Error literal: fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com (exit 128). Alternativa utilizada: GitHub Connector para leer y verificar los archivos remotos y los estados individuales. No se ejecutó localmente validar_storyboard.py; por tanto, esta pasada no marca el validador estructural ni la compuerta DOI como PASS y no promueve entradas.


## Revalidación de cierre — 2026-12-01 18:25 CDMX

### Estado del árbol y cambios desde el corte anterior

- Inventario releído: 98 `storyboard.json` en la rama de trabajo y 118 en `main`. El último commit previo a este corte era `bb0de72`; después se actualizó este radar en el commit `0ebb378800e2c6d9ffdc2a38f72dd28f4a7b91d3`, leído de vuelta.
- La rama de trabajo no contiene `proyectos/2026-11-29_narval-doble-helice/storyboard.json`; el proyecto sí existe en `main`, con programación a las 17:15 CDMX. No se reconstruyó ni duplicó en la rama de trabajo.
- No se modificó ningún `data/*.json`, storyboard, cola, estado Grok, salida, publicación, secreto ni workflow. No se creó medio ni placeholder.

### Auditoría de proyectos recientes

| Proyecto | fecha / slot de storyboard | narrative_qa existente | Resultado estructural observado |
|---|---|---|---|
| `2026-11-27_dato-pav1-bacteriofago` | 27-11 / 07:00 | PASS 90 | 8 escenas, 187 palabras, 84 s; mapa de Bari con coordenada publicada y capas de dato/gráfico presentes. |
| `2026-11-27_dato-registros-intermareales-1950s` | 27-11 / 23:30 | PASS 90 | 8 escenas, 174 palabras, 84 s; mapa por bounds GBIF y dato de 6,925 registros presentes. |
| `2026-11-28_llantas-hielo-albedo` | 28-11 / 23:30 | PASS 90 | 7 escenas, 225 palabras, 84 s; mapa global y dato de fusión modelada presentes. |
| `2026-11-30_liquen-gen-cereales` | 30-11 / 17:00 | PASS 93 | 8 escenas, 200 palabras, 84 s; mapa con cuatro puntos lat/lon válidos y dato de rendimiento presentes. |
| `2026-11-30_rapaces-clima-reino-unido` | 30-11 / 07:00 | FAIL 82 | 8 escenas, 184 palabras, 84 s; mapa del dominio UK y capas de datos presentes; QA FAIL. |
| `2026-12-01_diversidad-resiliencia-bosques` | 01-12 / 17:00 | FAIL 78 | 8 escenas, 196 palabras, 84 s; mapa global y dato 51.5%/48.5% presentes; QA FAIL. |
| `2026-12-01_elefantes-huerfanos-integracion-social` | 01-12 / 07:00 | PASS 88 | 8 escenas, 189 palabras, 84 s; bounds publicados de Sera y dato hormonal presentes. |
| `2026-12-02_mineria-pm25-regional` | 02-12 / 07:00 | FAIL 78 | 8 escenas, 188 palabras, 84 s; mapa global y dato PM2.5 presentes; QA FAIL. |

En los ocho storyboards se comprobaron voz `es-MX-JorgeNeural` con `+7%` y `-2Hz`, 7–9 escenas, 170–235 palabras, 78 s de escenas más 6 s de cortinilla, ambiente y SFX por escena, una capa de mapa y una de dato/gráfico con fuente, `approved_assets=[]`, `export.resolution=1080x1920` y `export.render_status=NOT_GENERATED`. Los cinco PASS existentes no se repitieron. La metadata de QA registra `review_basis=lectura_en_frio_solo_narracion` y `reviewer_role=auditor_capcot_independiente`.

**Compuerta estructural:** el código de `scripts/validar_storyboard.py` exige al menos una capa de mapa con fuente y puntos/regiones válidos, y una capa de dato/gráfico con fuente. Las ocho fichas contienen ambas; se releyeron las capas y se validaron manualmente puntos, bounds, fuentes, prompt_base, arcos, narrativa contractual, campos por escena, duración, cortinilla, cierre, voz, resolución, assets y estado de publicación. La réplica estática de las reglas encontró cero errores estructurales no narrativos en los cinco storyboards con QA PASS; los otros tres fallan por `narrative_qa` (status/score/checks/flags). Esto no sustituye una ejecución del validador Python: no se declara `VALIDATOR_PASS` ni se ejecutó `--check-doi`. La fuente de minería conserva la discrepancia entre `VERIFICADO_CROSSREF` y el aviso de Crossref pendiente en la cortinilla.

### Cola, recepción y dispatch

- Se releyeron `cola/entrada/` en ambas profundidades, `cola/bloqueados/`, `salidas/` y los estados individuales.
- No existe JSON plano en `cola/entrada/*.json` en la rama de trabajo. Solo permanece un paquete anidado heredado del 09-11; el workflow actual selecciona entradas planas de profundidad 1. Resultado: los ocho storyboards recientes son `NOT_DISPATCHABLE`; no se envió payload ni se disparó workflow.
- Para los 12 IDs del lote 05–07 nov, los ocho storyboards recientes de la rama de trabajo, el Narval que solo existe en `main` y los tres proyectos adicionales de `main` (Biopykrete, Xin Xin y Milgram), `cola/estado/<project_id>.json` devolvió 404 en cada lectura: 24 IDs únicos. `2026-11-07_comida-hielo-caliente` también se releyó en `main` y su estado falta. Registrar `RECEPCION_GROK_NO_CONFIRMADA` para los 24 IDs; no se crearon ni editaron estados.
- De los 12 IDs antiguos, siete conservan copia en `cola/bloqueados/`. `2026-11-07_comida-hielo-caliente` aparece además en cola y salida de `main`: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No se reactivó ni duplicó.
- Última ejecución del workflow Grok observada: `41306776689`, fallida el 01-11-2026. Su log de esa revisión antigua mostró `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN` vacíos; la presencia actual de secretos no es consultable. El YAML actual permite inbox de repositorio sin webhook y sigue limitado a entradas planas. No hubo ejecución posterior observada.

### Ocupación de main y producción preexistente

- `main` contiene programación a las 17:00–17:15 CDMX el 27, 28, 29 y 30 de noviembre, y el 01-12. Las entradas de la rama de trabajo a las 17:00 del 30-11 y 01-12 quedan a 15 minutos de las programaciones de `main`; no se declara conflicto exacto de `slot_local`, pero no se promueve nada.
- `2026-12-01_biopykrete-super-hielo` en `main` tiene `publish_at=2026-12-01T23:15:00Z` (17:15 CDMX) y estado `programado_paquete_listo_falta_montar`. A las 18:25 CDMX la hora ya pasó y el montaje sigue marcado faltante. Se registra `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no se canceló ni reprogramó.
- `2026-12-03_animal-xin-xin` tiene video ID `FtYrlU7AGeE` y `publishAt` para 12:00 CDMX; `2026-12-03_milgram-obediencia` tiene video ID `OSK4fB6yxM8` y `publishAt` para 18:00 CDMX. Ambos son `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No se encontraron sus medios en `salidas/`: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No se duplicaron.
- No existe archivo `historial_youtube` ni carpeta `publicaciones/` en el árbol. `data/publicaciones.json` de `main` tiene 62 registros y su último tramo llega a 23–24 nov; no sustituye los `publicacion.json` individuales de diciembre.

### Actions y cierre de compuertas

- La ejecución más reciente de Actions en la rama de trabajo fue `46768253796` (PR #3, 01-12, 17:17 CDMX), exitosa; no ejecutó el validador estructural ni `--check-doi`.
- No se promovió ningún proyecto. No se generaron medios, no se publicó, no se programó, no se consumieron créditos y no se modificó ninguna cola.
- Siguiente paso mínimo: ejecutar `scripts/validar_storyboard.py` en un entorno autorizado y resolver DOI/Crossref con una vía verificable; después revisar slot, estado Grok individual y producción preexistente. Los tres QA FAIL no se promueven ni se reevalúan mientras la narración permanezca sin cambios.


### Revisión estructural del lote 05–07 nov — corrección de lectura

La lectura de las 12 fichas antiguas se repitió inspeccionando todas las escenas, no solo la primera:

- 11 de 12 contienen una capa de mapa y una de dato; `2026-11-05_inter-arboles-se-comunican` es la única sin ambas y además tiene 169 palabras, por debajo del mínimo de 170.
- Las 12 fichas carecen de los seis campos narrativos por escena exigidos por el validador (`dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue`, `new_information`). Por ello, incluso las dos QA PASS no pasan estructura.
- QA existente: `2026-11-05_kids-dia-en-venus` PASS 88 y `2026-11-06_inter-arena-cantante` PASS 94; las otras diez son FAIL. No se repitió ni alteró ninguna revisión.
- Se mantienen siete copias bloqueadas y el procesamiento preexistente de `2026-11-07_comida-hielo-caliente` en `main`; no se reactivó ni redispatchó nada.

**Corrección explícita:** la afirmación anterior de que los ocho storyboards recientes carecían de capas mapa/dato fue producto de inspeccionar solo las claves superficiales de escena. La relectura de todos los objetos `capa` demuestra que las ocho sí contienen ambas capas. La afirmación anterior sobre una coordenada inválida en Lichen también se retira: los puntos `lat/lon` están dentro de rango; los valores mayores de 90 corresponden al campo `region`, que no es el campo de bounds que valida el script.


## Revalidación 2026-12-01 18:54 CDMX — ejecución 11

### Estado de rama y proyectos
- Rama de trabajo: `feature/capcot-video-discovery-continuity`, HEAD observado `69338198817051a99f2d86a19019e41592e3f986`. Los commits posteriores a la auditoría anterior modifican briefs/control; no se detectó cambio de storyboard en esa secuencia.
- Relectura de los 8 storyboards recientes (27-nov a 02-dic): 5 conservan QA almacenado PASS (PAV1, registros intermareales, llantas/albedo, líquenes y elefantes); 3 conservan FAIL (rapaces, bosques y minería PM2.5). No se repitió ni se emitió PASS nuevo. Los 8 archivos siguen en proyectos/ y no tienen acuse individual.
- Relectura de los 12 IDs exactos de `ajustes_entre_modelos/PARA_CHATGPT_5-7nov_PASS_auditor.md`: 2 QA almacenados PASS (Venus, score 88; arena cantante, score 94) y 10 FAIL. Los 12 conservan ausencia de los seis campos dramáticos/causales exigidos por escena; uno carece además de capa mapa y dato/gráfico. No se reescribió narración ni claims.
- Para los 20 IDs anteriores, `cola/estado/<project_id>.json` devuelve 404: registrar `RECEPCION_GROK_NO_CONFIRMADA`. No crear ni modificar estados.

### Cola, producción previa y selector
- `feature/.../cola/entrada/` contiene únicamente el paquete heredado del 09-nov en una carpeta anidada; no hay JSON plano en la raíz. El workflow actual selecciona `cola/entrada/*.json` y, en dispatch manual, `find ... -maxdepth 1 -type f -name '*.json'`. Por ruta, el paquete anidado y los storyboards que siguen en proyectos son `NOT_DISPATCHABLE`.
- El paquete anidado del robot tiene QA almacenado PASS/90, pero conserva `video_id`, `publishAt` y estado de publicación previo. La carpeta `cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` devuelve 404. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `RECEPCION_GROK_NO_CONFIRMADA`; no mover ni reenviar.
- En main, `2026-12-01_biopykrete-super-hielo` tiene `programacion.json` con publicación prevista a las 17:15 CDMX y estado `programado_paquete_listo_falta_montar`; existe copia anidada en `cola/entrada/`. No existe `salidas/<id>/`, no aparecen los frames referenciados ni en proyectos ni en la copia de cola, y `cola/estado/<id>.json` devuelve 404. Marcar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` y `RECEPCION_GROK_NO_CONFIRMADA`.
- El borrador de bosques de feature usa 17:00 CDMX; BioPykrete en main usa 17:15. No son el mismo `slot_local` exacto, por lo que no se declara `CONFLICTO_DE_SLOT_ENTRE_RAMAS`; sí comparten la ventana vespertina y la capacidad diaria ya está al límite. Se conserva el límite reportado de 6/5 para 01-dic y 5/5 para 02-dic. No promover ni crear storyboard nuevo.
- El último dispatch histórico localizado sigue siendo el run #147 del 01-nov, fallido en una versión anterior del workflow por `Falta configurar GROK_WEBHOOK_URL.` El YAML actual cambió a webhook opcional y buzón `handoffs/grok_inbox`; el estado actual de secretos no se consultó. No se disparó workflow ni se envió payload.

### Issues y PRs
- Issue #11 continúa OPEN con etiqueta `hecho`, pero el campo de evidencia sigue vacío; no se da por cerrado.
- Issue #16 continúa OPEN y solicita cargas/resubidas externas; no se realizaron por requerir publicación externa.
- PR #3 sigue DRAFT/OPEN (760 archivos modificados); no se fusionó ni se alteró.

### Límite de ejecución
- Se inspeccionaron el workflow y el validador real. No se ejecutó `validar_storyboard.py` ni `--check-doi` en un runtime del repositorio; el estado estructural/DOI no se presenta como prueba de CI. No se promovió nada a `cola/entrada`, no se generaron medios y no se modificó `data/*.json` ni main.


## Revalidación del operador único — 2026-12-01 20:01 CDMX

### Referencias y alcance

- Rama de trabajo: `feature/capcot-video-discovery-continuity`, HEAD observado `51eb22bb077ec88d17fe1f529c4707783fd27234`. Main observado: `0c993155fe8ff5a9963d616c6063e7a86b33872d`.
- Se releyeron inventarios, briefs, workflow de dispatch, selector y procesador de cola, registros de rotación/publicación y los storyboards de los ocho proyectos recientes y los doce IDs del lote 5–7 nov.
- No se disparó workflow, no se envió payload, no se creó cola, no se modificó `data/*.json`, main, secretos ni estados Grok.

### Auditoría de los ocho proyectos recientes

| Proyecto | QA narrativo vigente | Estructura observada | Resultado de auditoría |
|---|---:|---|---|
| `2026-11-27_dato-pav1-bacteriofago` | PASS / 90 | 8 escenas, 189 palabras, 84 s; SFX 8/8 | NOT_DISPATCHABLE: recepción no confirmada y DOI/Crossref no acreditado por CI |
| `2026-11-27_dato-registros-intermareales-1950s` | PASS / 90 | 8 escenas, 174 palabras, 84 s; SFX 0/8 | NOT_DISPATCHABLE: falta SFX por escena, recepción no confirmada y DOI/Crossref pendiente |
| `2026-11-28_llantas-hielo-albedo` | PASS / 90 | 7 escenas, 234 palabras, 84 s; SFX 0/7 | NOT_DISPATCHABLE: falta SFX por escena, recepción no confirmada y DOI/Crossref pendiente |
| `2026-11-30_liquen-gen-cereales` | PASS / 93 | 8 escenas, 202 palabras, 84 s; SFX 8/8 | NOT_DISPATCHABLE: recepción no confirmada, DOI/Crossref no acreditado y slot/ventana principal ya ocupada |
| `2026-11-30_rapaces-clima-reino-unido` | FAIL / 82 | 8 escenas, 187 palabras, 84 s; SFX 0/8 | NOT_DISPATCHABLE: FAIL narrativo, falta SFX y main ya ocupa 07:00 |
| `2026-12-01_diversidad-resiliencia-bosques` | FAIL / 78 | 8 escenas, 198 palabras, 84 s; SFX 0/8 | NOT_DISPATCHABLE: FAIL narrativo, falta SFX y misma ventana de main (17:00 frente a 17:15; no son horas idénticas) |
| `2026-12-01_elefantes-huerfanos-integracion-social` | PASS / 88 | 8 escenas, 189 palabras, 84 s; SFX 0/8 | NOT_DISPATCHABLE: falta SFX, recepción no confirmada y conflicto exacto 07:00 con Odiseo en main |
| `2026-12-02_mineria-pm25-regional` | FAIL / 78 | 8 escenas, 192 palabras, 84 s; SFX 0/8 | NOT_DISPATCHABLE: FAIL narrativo, falta SFX y conflicto exacto 07:00 con Odín en main |

Los ocho conservan voz `es-MX-JorgeNeural`, rate `+7%`, pitch `-2Hz`, prompt_base del catálogo, cortinilla de 6 s, capa de mapa y dato/gráfico. Los ocho tienen ambiente por escena; solo PAV1 y líquenes tienen SFX no vacíos en todas las escenas. Los seis restantes no superan la estructura exigida aunque tengan narrative_qa PASS. Todos conservan `approved_assets=[]`, `export.render_status=NOT_GENERATED` y ausencia de rutas/archivos de medios.

No se repitió ningún PASS narrativo: los objetos QA ya contienen `review_basis=lectura_en_frio_solo_narracion`, `reviewer_role=auditor_capcot_independiente`, fecha, siete checks y flags. Los tres FAIL vigentes siguen siendo: rapaces (82; giro no explicado), bosques (78; giro no explicado y stakes insuficientes) y minería (78; giro no explicado).

### Lote 5–7 nov: doce IDs

- QA vigente: 2 PASS (Venus 88; arena cantante 94) y 10 FAIL (palomitas 82; árboles 78; rayo globular 81; ballena 80; aguacate 79; ranas 83; huesos 82; hielo caliente 81; pulpo 72; nubes 78).
- Los doce storyboards conservan entre 7 y 8 escenas y 84 s; `2026-11-05_inter-arboles-se-comunican` tiene 169 palabras, por debajo del mínimo de 170.
- Los doce carecen, en todas sus escenas, de los seis campos estructurales de función/beat/puente causal/estado de pregunta/razón para continuar/información nueva. Los PASS narrativos no compensan ese fallo estructural.
- Hay copias históricas en `cola/bloqueados/` para palomitas, rayo, aguacate, ranas, arena, huesos y nubes. Sus blob SHAs no coinciden con los storyboards actuales de `proyectos/`; se conservaron sin sobrescribir ni retirar originales.
- En main ya hay procesamiento/publicación preexistente para `2026-11-07_comida-hielo-caliente` (YT ID `HSgrnejAcaI`, 11-nov; TT/FB publicados), `2026-11-07_inter-nubes-pesan` (YT ID `4Qpl17Ts_vI`, 12-nov; público y TT/FB publicados) y el tema de árboles en `2026-11-07_arboles-comunicacion-bosque` (YT ID `EX0W3q-yKRw`, publishAt 13-nov; TT/FB publicados el 15-nov). Se clasifican `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. Main también conserva la salida de Barreleye (`YV_3JgGv1kg`), que no se confunde con uno de los doce IDs.
- No se promovió ni se duplicó ninguno de los doce.

### Recepción Grok, cola y dispatch

- Para los veinte IDs auditados, `cola/estado/<project_id>.json` devolvió 404. Registro operativo exacto: `RECEPCION_GROK_NO_CONFIRMADA` para cada uno.
- Ninguno de los veinte aparece en `cola/entrada/`; no hay salida correspondiente en la rama feature. Clasificación de los veinte: `NOT_DISPATCHABLE`.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` se dispara por push solo ante `cola/entrada/*.json` en profundidad raíz. El procesador admite también `cola/entrada/<id>/storyboard.json`, pero esa forma anidada no satisface el filtro de paths del workflow. El dispatch manual `all` también busca solo JSON raíz. El workflow escribe marcador `pending` en `handoffs/grok_inbox/`; el webhook es opcional y exige ambos secretos.
- El último dispatch histórico (#41306776689, 2026-11-01) mostró vacíos `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; ambos faltaban entonces. El estado actual de secretos no pudo verificarse por esta conexión; no se leyó ningún valor.
- El run de validación CAPCOT #46526348748 (2026-11-30) fue SUCCESS, pero el comando ejecutó `validar_storyboard.py` sin `--check-doi`; no acredita DOI/Crossref.
- Main: Semgrep #46693684565 terminó FAILURE con 40 hallazgos bloqueantes en 1,593 archivos; Gitleaks programado #46756422505 terminó FAILURE. No se inspeccionaron logs de Gitleaks por riesgo de exponer hallazgos de secretos. No se modificó main.
- PR #3 sigue OPEN con checks dinámicos recientes SUCCESS; PR #15 sigue OPEN. Issue #16 permanece abierto con tareas externas de Imaginantes que no se ejecutaron. No se hizo merge ni se enviaron mensajes.

### Estado de fuentes de rotación

- `data/temas_del_dia.json` en main llega solo a 2026-10-28; `data/rotacion.json` en main llega a 2026-11-21 y en feature a 2026-11-29; `data/publicaciones.json` en main tiene 62 registros y su cola temporal llega a 2026-11-23. `data/horarios.json` no aporta registros para 2026-12-01 a 2026-12-03.
- Estos archivos permanecen solo lectura. Para los días 1–3 dic se contrastó el plan semanal y los `programacion.json` de main: Odiseo 1-dic 07:00, Odín 2-dic 07:00, Hades 3-dic 07:00; BioPykrete 1-dic 17:15 y Silicio 30-nov 17:15. No se asignó un slot nuevo.
- En los ocho proyectos recientes no se observó estado `PREPARADO`; los estados leídos son BORRADOR o BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION. No existió corrección mecánica de estado que ejecutar.

### Trabajo y bloqueos

- **EJECUTADO / VERIFICADO:** lectura de 20 storyboards, 20 estados Grok (404), inventarios de cola/bloqueados/salidas, main de solo lectura, workflow/selector/procesador y Actions/logs no sensibles.
- **PENDIENTE:** completar SFX por escena en seis proyectos recientes; reparar los seis campos estructurales en los doce storyboards históricos requiere una pasada de investigación/redacción, no se hizo durante auditoría; Crossref/resolvedor para los candidatos; recepción individual Grok; resolver el conflicto de visibilidad antes de escribir datos operativos sensibles en repositorios públicos.
- No se creó cola, no se creó/modificó `cola/estado`, no se promovió storyboard, no se generó medio, no se consumieron créditos y no se publicó.


### Evidencia de persistencia de este run

- Radar complementario: commit `f8f31cd5db6a608437720158306dc8899fe336ea`; lectura de vuelta verificada, blob `1e3129be08ae92d4c311be5bb8299fe4a3a78303`.
- Control de cola y auditoría: commit `ab76453e4bead00dc2290df6173859f2d96c30d3`; lectura de vuelta verificada, blob `71e701927543e7dbe9cec9597a1dfd43250b3f44`.
- Este apunte se agrega después de verificar ambos commits; no modifica storyboards, cola, estados Grok ni `data/*.json`.


## Revalidación incremental — 2026-12-01 22:00 CDMX

### Corrección de estructura/SFX por lectura directa de los ocho storyboards recientes

Se releyeron los arrays `sfx`, `ambiente` y los seis campos narrativos estructurales escena por escena. El conteo correcto es:

| Proyecto | QA existente | Escenas | SFX no vacío | Ambiente | Seis campos estructurales |
|---|---:|---:|---:|---:|---:|
| `2026-11-27_dato-pav1-bacteriofago` | PASS 90 | 8 | 0/8 | 8/8 | 8/8 |
| `2026-11-27_dato-registros-intermareales-1950s` | PASS 90 | 8 | 8/8 | 8/8 | 8/8 |
| `2026-11-28_llantas-hielo-albedo` | PASS 90 | 7 | 7/7 | 7/7 | 7/7 |
| `2026-11-30_liquen-gen-cereales` | PASS 93 | 8 | 0/8 | 8/8 | 8/8 |
| `2026-11-30_rapaces-clima-reino-unido` | FAIL 82 | 8 | 8/8 | 8/8 | 8/8 |
| `2026-12-01_diversidad-resiliencia-bosques` | FAIL 78 | 8 | 8/8 | 8/8 | 8/8 |
| `2026-12-01_elefantes-huerfanos-integracion-social` | PASS 88 | 8 | 8/8 | 8/8 | 8/8 |
| `2026-12-02_mineria-pm25-regional` | FAIL 78 | 8 | 8/8 | 8/8 | 8/8 |

**Corrección que supersede el conteo anterior:** la nota previa atribuía SFX 8/8 a PAV1 y líquenes y ausencia de SFX a los otros seis. La lectura directa de los JSON demuestra lo contrario: PAV1 y líquenes tienen `sfx` vacío/ausente en las ocho escenas; los otros seis tienen SFX no vacío en todas sus escenas. También están presentes ambiente, función de escena, beat dramático, puente causal, estado de pregunta, razón para continuar e información nueva en cada escena de los ocho proyectos. La atribución anterior estaba invertida y queda reemplazada por esta tabla.

No se reescribió narración, no se volvió a ejecutar QA y no se repitió ningún PASS válido. Los estados narrativos existentes permanecen sin cambio. Los SFX son descripciones de diseño; no se generó audio.

### Relectura de los tres proyectos más recientes y compuerta Grok

- `2026-12-01_diversidad-resiliencia-bosques`: QA existente FAIL 78; 8 escenas, 196 palabras por conteo de texto concatenado en esta lectura, voz es-MX-JorgeNeural +7% / -2Hz, SFX y ambiente 8/8, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin rutas de medios.
- `2026-12-01_elefantes-huerfanos-integracion-social`: QA existente PASS 88; 8 escenas, 189 palabras, misma configuración de voz, SFX y ambiente 8/8, sin medios ni rutas.
- `2026-12-02_mineria-pm25-regional`: QA existente FAIL 78; 8 escenas, 188 palabras, misma configuración de voz, SFX y ambiente 8/8, sin medios ni rutas.
- Para los tres, `cola/estado/<project_id>.json` devolvió literalmente HTTP 404 `Not Found`. Se conserva `RECEPCION_GROK_NO_CONFIRMADA`; no se creó ni editó ningún estado.
- La rama feature no contiene copias planas de estos IDs en `cola/entrada/<project_id>.json`. El único handoff encontrado sigue anidado bajo `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/`.
- El workflow de dispatch sigue limitado a JSON plano en la raíz de `cola/entrada/`; el disparo manual busca con profundidad máxima 1. El registro editorial recorre storyboards recursivamente, pero ese inventario no acredita dispatch ni recepción. Resultado: los tres proyectos recientes son `NOT_DISPATCHABLE`.
- No hubo ejecuciones recientes de `capcot-grok-dispatch.yml` en las últimas 100 Actions consultadas. No se disparó workflow ni se envió payload.

### Colisión y procesamiento preexistente en main

- En `main`, `2026-12-01_biopykrete-super-hielo` existe en `proyectos/` y como carpeta anidada en `cola/entrada/`, no como JSON plano.
- Su `programacion.json` contiene `publish_at=2026-12-01T23:15:00Z` (17:15 CDMX), `privacidad=private→público a esa hora` y `estado=programado_paquete_listo_falta_montar`. A las 22:00 CDMX esa hora ya había pasado. Se clasifica `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no se cancela ni se duplica.
- No hay `video_id` en `metadata.json` ni en `programacion.json`; `data/publicaciones.json` contiene 62 registros, ninguno de 1-dic ni de BioPykrete; el árbol `main` no contiene `historial_youtube` ni una salida `salidas/2026-12-01_biopykrete-super-hielo/`. El estado Grok individual de BioPykrete también devolvió 404. Por tanto, el `publish_at` es una programación documental preexistente, no prueba de publicación ni de programación efectiva en YouTube.
- El horario de 07:00 para Elefantes coincide con la ocupación de main ya registrada para Odiseo; Bosques (17:00) cae en la misma ventana que BioPykrete (17:15), aunque no es igualdad literal de `slot_local`; Minería (2-dic 07:00) coincide con la ocupación de main ya registrada para Odín. No promover ninguno.

### Inspección de seguridad de Actions — corrección de la nota previa

La nota anterior decía que no se habían inspeccionado los logs de Gitleaks. Esa afirmación queda supersedida: se inspeccionó el log del job con salida redactada, sin leer, copiar ni registrar valores de secretos.

- **Gitleaks:** run `46756422505`, job `143033088135`, commit escaneado `b8a594ea514ff44cadb5342986c68b1eac6e22ed`, versión 8.24.3, comando `gitleaks detect --redact -v --exit-code=2 --report-format=sarif --report-path=results.sarif --log-level=debug`. Resultado: tres detecciones `generic-api-key`:
  1. `data/diagnostico_bajas_vistas_2026-11-23.json`, commit histórico `20f9ea52959622645d3a832fcf863fff5e95260e`.
  2. `data/auditoria_hashtags_titulos_2026-11-24.json`, commit histórico `052c2f9725250dee9440ab4492b1e7c9fc72ab3a`.
  3. `docs/SKILL_DRAFT_capsula_diaria.md`, commit histórico `a4ccf1974a8966d5801a991ac25609ef4d7cdca7`.
- El log usó `--redact`; no se consultaron los archivos de datos ni se recuperaron valores. Son coincidencias potenciales que el propietario debe verificar y, si corresponden a credenciales reales, revocar/rotar por el gestor del proveedor. No se cambió ningún secreto, permiso ni historial.
- **Semgrep:** run `46693684565`, job `142807697693`. Comando observado: `semgrep scan --config p/default --config p/python --sarif --output semgrep.sarif --error`. Escaneó 1,593 archivos con 361 reglas; el resumen del run registra 40 hallazgos bloqueantes y el proceso terminó con código 1. El log del job no expone el detalle de hallazgos y no se encontró un SARIF cargado; no se inventa una lista de findings ni se declara remediación.
- CodeQL dinámico de la rama feature terminó SUCCESS en los commits recientes; no equivale a QA editorial, validación DOI ni dispatch Grok.
- PR #3 continúa abierto/Draft; PR #15 y #14 siguen abiertos; issue #16 permanece abierto. No hubo merge ni cierre.

### Cierre de este corte

No se modificaron `data/*.json`, `main`, storyboards, cola, bloqueados, estados Grok, secretos, permisos ni archivos canónicos. No se crearon medios, no se publicó ni programó contenido y no se consumieron créditos. Las dos únicas escrituras de este corte son los briefs de radar y control en la rama feature; no se disparó el workflow Grok.


### Persistencia y verificación de cambios de este corte

- Radar actualizado y releído: commit `84450ee5a678d1b8ebffa20a3862b98ab119e29d`, blob `6c2744b21abee22aa770d7cee5fe06712994947b`.
- Este control actualizado y releído: commit `86d46f37681e35f6d03f90dd1690962c0c26e7b6`, blob `74fda7f042d7e3f7c31035dae1bff8335577db07`.
- HEAD de la rama feature después de ambos commits: `86d46f37681e35f6d03f90dd1690962c0c26e7b6`. `main` no se modificó.
- CodeQL automático de PR #3 para ambos commits: run `46808060593` (radar) y `46808348900` (control), ambos `SUCCESS`. No se ejecutó el workflow Grok ni se envió payload.


## Corrección de auditoría SFX — 2026-12-02

La lectura directa de los ocho storyboard.json actuales, escena por escena, corrige el conteo de SFX del corte anterior. No hubo cambios de storyboard posteriores a los commits indicados; el error fue de lectura del informe, no una modificación nueva de narración:

- 2026-11-27_dato-pav1-bacteriofago: SFX 8/8, ambiente 8/8 (blob 987cffe804c63e2fd7143cfb91478a80c31a8ed1; último commit de storyboard 6413d6b7744e262f5f0c4f939d80206204c1d2c0).
- 2026-11-27_dato-registros-intermareales-1950s: 8/8 y 8/8.
- 2026-11-28_llantas-hielo-albedo: 7/7 y 7/7.
- 2026-11-30_liquen-gen-cereales: 8/8 y 8/8 (blob ad6d34a1aab42a32b5c8c476b1c0b9130e5d0562; último commit 41d74ff3085443983cd0577d2f08535d72f8252b).
- 2026-11-30_rapaces-clima-reino-unido: 8/8 y 8/8.
- 2026-12-01_diversidad-resiliencia-bosques: 8/8 y 8/8.
- 2026-12-01_elefantes-huerfanos-integracion-social: 8/8 y 8/8.
- 2026-12-02_mineria-pm25-regional: 8/8 y 8/8.

Por tanto, los ocho proyectos recientes tienen SFX en todas sus escenas y ambiente en todas sus escenas. Se retira la afirmación anterior de que PAV1 y Líquenes tenían SFX vacío/ausente. Sus QA, puntuaciones y flags no cambian.

El lote 5–7 nov se volvió a contar por separado: 10/85 escenas con SFX y 85/85 con ambiente; las 75 escenas restantes siguen sin SFX. Sus 510 ausencias de campos de progresión se mantienen.