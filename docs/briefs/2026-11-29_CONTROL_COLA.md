# Control CAPCOT — 2026-11-29

**Corte:** 2026-11-29 00:17 CST (America/Mexico_City)  
**Repositorio:** `marcojpad-hash/capcot-capsulas-imaginantes`  
**Rama de trabajo:** `feature/capcot-video-discovery-continuity`  
**HEAD antes de este registro:** `5f6aff860d4743292935d5ba60c2f61d6ea5af17`  
**Storyboards en la rama:** 98  
**Regla:** `main` se consultó en solo lectura; no se modificó ningún `data/*.json`, workflow, cola, salida ni medio.

## 1. Cambios ejecutados y lectura de vuelta

### 1.1 Diversidad y resiliencia forestal — 01-dic, 17:00

Archivo: `proyectos/2026-12-01_diversidad-resiliencia-bosques/storyboard.json`

- Se registró `narrative_qa.status=FAIL`, `score=0`, `review_basis=lectura_en_frio_solo_narracion`, siete checks explícitos en `false` y `critical_flags=["REVISION_INDEPENDIENTE_AUSENTE"]`.
- La pasada no acredita un auditor verdaderamente independiente; por contrato no se conserva un QA vacío ni se inventa un PASS.
- Se añadieron los bloqueos de recepción Grok no confirmada, validador estructural pendiente y no promoción.
- Lectura de vuelta: QA FAIL/0, fecha de revisión `2026-11-29T00:17:00-06:00`; narración idéntica antes/después.
- DOI primario: Crossref y resolvedor verificados.
- No se promovió a cola.

Commit final del archivo: `72755c9b0a563ca9fec538f0a475c9362f832fc3`  
Blob: `8a190669e5232f1d950ee34e81701508b12b4d05`

### 1.2 Minería y PM2.5 — 02-dic, 07:00

Archivo: `proyectos/2026-12-02_mineria-pm25-regional/storyboard.json`

- DOI `10.1038/s41598-026-81164-y`: Crossref y resolvedor respondieron correctamente. Se cambió el estado de verificación de pendiente a `VERIFICADO_CROSSREF`; `trend_source` registra ambos chequeos.
- Se registró QA FAIL/0 por ausencia de revisión narrativa verdaderamente independiente, con los siete checks explícitos en `false` y `REVISION_INDEPENDIENTE_AUSENTE`.
- Se retiraron notas obsoletas de DOI pendiente y de revisión pendiente; se conserva el bloqueo estructural y de recepción.
- Lectura de vuelta: DOI verificado, QA FAIL/0, revisión `2026-11-29T00:17:00-06:00`; narración idéntica antes/después.
- El slot 07:00 colisiona con el plan de `Odín` en `main`; no se promueve.

Commit final del archivo: `07edb894b7b70bb1fc453e019299128643e98444`  
Blob: `3cc85231cc68e27d516253d7234e940eaa6eaad4`

### 1.3 Líquenes y cereales — 30-nov, 17:00

Archivo: `proyectos/2026-11-30_liquen-gen-cereales/storyboard.json`

- DOI `10.1038/s41586-026-11151-w`: Crossref y resolvedor verificados.
- Se corrigió `trend_source.status` y la fecha de consulta; se retiraron notas obsoletas de DOI pendiente y de revisión independiente pendiente.
- Se preservó íntegro el QA existente PASS/93 y su fecha original `2026-11-27T12:32:00-06:00`; no se repitió la evaluación narrativa.
- Lectura de vuelta: 8 escenas, 199 palabras, 78 s de escenas + 6 s de cortinilla = 84 s. El storyboard actual contiene capa de dato y SFX en todas las escenas; el problema estructural descrito en el control anterior ya no aparece en el blob actual.
- Esto es una inspección manual del JSON, no un PASS del validador real. El lunes no es día preferente para la ventana de tarde; no se promovió.

Commit final del archivo: `41d74ff3085443983cd0577d2f08535d72f8252b`  
Blob: `ad6d34a1aab42a32b5c8c476b1c0b9130e5d0562`

## 2. Auditoría de proyectos recientes y backlog interdiario

| Proyecto | Fecha/slot | QA narrativo actual | Slot / producción | Decisión |
|---|---|---:|---|---|
| PAV1 bacteriófago | 27-nov, 07:00 | PASS/90 | Colisión con publicación de `main` | No redispatchar |
| Registros intermareales | 27-nov, 23:30 | PASS/90 | Slot ocupado en plan principal | No redispatchar |
| Llantas y albedo | 28-nov, 23:30 | PASS/90 | Slot ocupado por Tama; existe procesamiento previo en la rama principal | No redispatchar |
| Líquenes y cereales | 30-nov, 17:00 | PASS/93 | Lunes fuera de los días preferentes; validador real pendiente | Mantener borrador |
| Rapaces y clima | 30-nov, 07:00 | FAIL/82 | Colisión con Tiresias | No promover |
| Elefantes huérfanos | 01-dic, 07:00 | FAIL/0 | Colisión con Odiseo | No promover |
| Diversidad/resiliencia forestal | 01-dic, 17:00 | FAIL/0 | Sin colisión exacta en `main`; revisión independiente ausente | No promover |
| Minería y PM2.5 | 02-dic, 07:00 | FAIL/0 | Colisión con Odín | No promover |

Los QA PASS previos no se repitieron porque sus narraciones no cambiaron. Los FAIL existentes tampoco se recalificaron por segunda vez. Los dos QA ausentes de los borradores forestal y minero se registraron como FAIL/0, sin reescritura de narración ni claims.

## 3. Compuerta estructural, DOI y handoff Grok

### 3.1 Validador

- Se leyó `scripts/validar_storyboard.py` y se inspeccionaron sus requisitos de título/gancho, duración, palabras, escenas, mapa, capa de dato, ambiente/SFX, voz, assets y export.
- Se intentó obtener el runtime local; el contenedor devolvió literalmente: `ERROR: download failed because url not viewed in conversation before.` La descarga/clonación local no quedó disponible.
- No se ejecutó el validador estructural real sobre los proyectos actuales. La revisión manual no se etiqueta como PASS.
- La CI reciente `validar-kuroshio` run #28 fue específica de Kuroshio. El comando ejecutado fue `python scripts/validar_storyboard.py .../storyboard.json` sin `--check-doi`; por tanto, no verificó DOI ni valida los proyectos listados aquí.
- DOI/Crossref y resolvedor se verificaron por separado para Líquenes, Bosques y Minería.

### 3.2 Ruta Grok y recepción

- `.github/workflows/capcot-grok-dispatch.yml` acepta un JSON plano en el primer nivel de `cola/entrada/`; la búsqueda del workflow no recoge paquetes anidados como el directorio histórico del 09-nov.
- No hay entradas planas actuales para los proyectos recientes. No se promovió ninguna copia.
- `cola/estado/<project_id>.json` devolvió 404 para los 12 IDs del lote 05–07-nov y para los 8 proyectos recientes auditados. Estado registrado: `RECEPCION_GROK_NO_CONFIRMADA`.
- El último dispatch histórico disponible fue run #147 (01-nov): el log mostró `GROK_WEBHOOK_URL` vacío y falló con `Falta configurar GROK_WEBHOOK_URL`; `GROK_WEBHOOK_TOKEN` también apareció vacío en ese run. La API de secretos actual respondió HTTP 400, por lo que la presencia actual de secretos no se puede confirmar. No se leyeron valores.
- No se ejecutó `workflow_dispatch`, no se envió payload y no se creó ni modificó ningún estado Grok.
- Clasificación para los proyectos recientes: `NOT_DISPATCHABLE` a Grok en este corte: faltan QA PASS donde corresponde, validación estructural real y recepción verificable; además hay conflictos de slot en varios proyectos.

## 4. Auditoría de los 12 IDs del lote 05–07-nov

Se releyeron los 12 storyboards y sus hashes coinciden con el registro de la auditoría previa. No se repitió QA narrativo.

| ID | QA existente |
|---|---:|
| `2026-11-05_comida-palomitas` | FAIL/0 |
| `2026-11-05_inter-arboles-se-comunican` | FAIL/0 |
| `2026-11-05_inter-rayo-globular` | FAIL/0 |
| `2026-11-05_kids-dia-en-venus` | PASS/90 |
| `2026-11-06_comida-aguacate-negro` | FAIL/0 |
| `2026-11-06_inter-arena-cantante` | PASS/90 |
| `2026-11-06_inter-ranas-congeladas` | FAIL/0 |
| `2026-11-06_kids-ballena-azul-corazon` | FAIL/0 |
| `2026-11-07_comida-hielo-caliente` | FAIL/0 |
| `2026-11-07_inter-nubes-pesan` | FAIL/0 |
| `2026-11-07_inter-pulpo-suenos` | FAIL/0 |
| `2026-11-07_kids-huesos-bebe` | FAIL/0 |

- Seis copias preservadas en `cola/bloqueados`: Rayo globular, Aguacate negro, Arena cantante, Ranas congeladas, Nubes pesan y Huesos de bebé.
- No hay copia plana ni anidada de esos 12 IDs en `cola/entrada`; tampoco salidas actuales para ellos.
- `data/vistas_historico.json`: 111 registros. Se localizaron los cuatro IDs con vistas/actividad histórica: Palomitas, Aguacate, Ranas y Ballena.
- `data/publicaciones.json`: 62 registros; aparecen Hielo caliente y Nubes pesan entre los 12.
- `historial_youtube` no existe en el árbol actual. El snapshot de miniaturas es histórico y no permite certificar el estado de programación actual de YouTube. No se afirma que esos IDs estén o no estén todavía programados fuera del repositorio.
- No se abrió ninguna custodia ni se alteraron las copias bloqueadas.

## 5. Slots, rotación y producción preexistente

Se leyó `planes/2026-11-29_semana.md`, `data/horarios.json`, `data/rotacion.json`, `data/publicaciones.json` y el snapshot de miniaturas en `main`.

- 29-nov: domingo; el slot TikTok 23:30 ya está ocupado por Cabra británica.
- 30-nov: lunes; 07:00 Tiresias y otros slots principales ya están programados; la tarde no es ventana preferente.
- 01-dic: 07:00 Odiseo y 18:00 Oscar ya figuran en el plan; el borrador forestal ocupa el 17:00 de la ventana de tarde.
- 02-dic: 07:00 Odín y otros slots principales ya figuran en el plan; el borrador minero colisiona con Odín.
- No se añadió un sexto elemento a ningún día con máximo operativo de cinco.
- No se encontró una ventana autorizada libre que justifique crear otro storyboard en este corte.

## 6. Resultado del run

**Ejecutado y verificado**
- Tres storyboards leídos de vuelta y corregidos en metadatos/QA sin alterar narraciones.
- Un radar nuevo de cinco candidatos creado en `docs/briefs/2026-11-29_RADAR_CAPCOT.md`.
- Este control registra el estado de 98 storyboards, los 12 IDs, la recepción Grok y la rotación.

**No ejecutado**
- No se creó storyboard nuevo por falta de slot autorizado/cupo.
- No se promovió nada a `cola/entrada`.
- No se generaron imágenes, frames, voz, audio, video, renders ni placeholders.
- No se publicó ni programó.
- No se modificaron `data/*.json`, `main`, workflows, secretos, permisos, `cola/estado`, `salidas` ni assets.

**Bloqueos exactos que quedan**
1. Revisión narrativa verdaderamente independiente para Bosques y Minería; después, QA PASS con siete checks verdaderos.
2. Ejecución del validador estructural real sobre cada storyboard que pretenda promoción.
3. Recepción Grok por estado individual verificable; la carpeta de inbox no equivale a recibo.
4. Resolver acceso/estado de los secretos del webhook sin revelar valores.
5. Confirmar el estado de programación externo de YouTube mediante un registro vigente; el repositorio no contiene `historial_youtube`.

## 7. Issues, PRs y CI abiertos

- **Issue #16 — Pendientes Imaginantes 25-nov:** solicita reenviar 17 MP4, resubir diez publicaciones a TikTok y subir Pancho EN. No se enviaron mensajes, archivos ni publicaciones: son acciones externas y no están autorizadas por este operador.
- **Issue #11 / PR #13 / PR #14 — Cuásares:** la auditoría independiente sigue registrada como pendiente en varios hallazgos; PR #13 y #14 permanecen abiertos y apuntan a `main`. No se modificaron ni fusionaron.
- **PR #15 — tipos de coordenadas:** propone rechazar booleanos como coordenadas y fijar HTTPS al consultar Crossref. Sigue abierto contra esta rama. `Semgrep OSS` pasó, pero el check `semgrep` falló: `Findings: 26 (26 blocking)`, exit code 1. No se fusionó. El validador activo todavía no incorpora esa corrección; los storyboards auditados usan coordenadas numéricas.
- **PR #6 — supervisor genérico:** sigue abierto contra la rama activa. El workflow propuesto se dispara en todo push/PR, hereda secretos y concede `issues: write`; un run terminó success y otro falló con `COMMAND_FAILED`, `FAIL_FAST`, exit code 9. No se fusionó ni se activó.
- **PR #4 — frames ASTRA del 09-nov:** el registro afirma que existen nueve PNG en el chat de Grok, pero GitHub solo contiene el marcador/inbox y no los binarios. No se inventó una ruta ni se redispatchó.
- **PR #3** continúa abierto como PR de la rama operativa hacia `main`; no se fusionó. Las PRs de Dependabot #7–#9 permanecen abiertas; no se tocaron.

No se ejecutó ninguna acción externa ni se cambió estado de PR/Issue.

## Addendum 2026-11-29 04:21 CST — reconciliación posterior

Este addendum prevalece sobre los conteos puntuales anteriores cuando difieran. HEAD observado antes del registro: `08c8a1df534dddb7dfb97aa9c5dbae825d046612`.

### Ocho proyectos activos

| ID | Slot | QA | Escenas | Palabras |
|---|---:|---:|---:|---:|
| `2026-11-27_dato-pav1-bacteriofago` | 07:00 | PASS/90 | 8 | 187 |
| `2026-11-27_dato-registros-intermareales-1950s` | 23:30 | PASS/90 | 8 | 173 |
| `2026-11-28_llantas-hielo-albedo` | 23:30 | PASS/90 | 7 | 229 |
| `2026-11-30_liquen-gen-cereales` | 17:00 | PASS/93 | 8 | 199 |
| `2026-11-30_rapaces-clima-reino-unido` | 07:00 | FAIL/82 | 8 | 182 |
| `2026-12-01_diversidad-resiliencia-bosques` | 17:00 | FAIL/78 | 8 | 196 |
| `2026-12-01_elefantes-huerfanos-integracion-social` | 07:00 | PASS/88 | 8 | 189 |
| `2026-12-02_mineria-pm25-regional` | 07:00 | FAIL/78 | 8 | 188 |

Resultado: 5 PASS, 3 FAIL. La auditoría independiente posterior del 29-nov a las 02:08 CST actualizó Bosques a FAIL/78, Elefantes a PASS/88 y Minería a FAIL/78; no repetí esa revisión. Los ocho directorios no tienen `ESTADO_EJECUCION.md`; no había estados PREPARADO que corregir.

Un prechequeo programático parcial de voz, estilo, escenas, duración, palabras, mapas/coordenadas, capa de dato, fuentes, cierre, assets y exportación dio cero errores en esos controles. **No es el validador oficial**. El script Python no se ejecutó sobre estos ocho; no hay PASS estructural oficial ni verificación DOI/Crossref en este corte.

### Doce IDs del lote 5–7 nov

| ID | QA |
|---|---:|
| `2026-11-05_comida-palomitas` | FAIL/82 |
| `2026-11-05_inter-arboles-se-comunican` | FAIL/78 |
| `2026-11-05_inter-rayo-globular` | FAIL/81 |
| `2026-11-05_kids-dia-en-venus` | PASS/88 |
| `2026-11-06_comida-aguacate-negro` | FAIL/79 |
| `2026-11-06_inter-arena-cantante` | PASS/94 |
| `2026-11-06_inter-ranas-congeladas` | FAIL/83 |
| `2026-11-06_kids-ballena-azul-corazon` | FAIL/80 |
| `2026-11-07_comida-hielo-caliente` | FAIL/81 |
| `2026-11-07_inter-nubes-pesan` | FAIL/78 |
| `2026-11-07_inter-pulpo-suenos` | FAIL/72 |
| `2026-11-07_kids-huesos-bebe` | FAIL/82 |

Resultado: 2 PASS, 10 FAIL. `cola/estado/` devuelve 404: no hay estado individual de Grok para los 20 proyectos. `cola/bloqueados/` contiene 47 entradas, incluidas 12 copias JSON planas y 11 directorios del lote histórico; hay alias de slug y no se demostró una relación 1:1. No moví ni borré copias.

### Cola y producción preexistente

- La rama de trabajo no tiene JSON plano en `cola/entrada/`; conserva un paquete anidado del 9-nov. Su estado dice `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`; `frames/` contiene solo `.gitkeep`. El YouTube ID `ZG4iQgmWrLI` tenía `publishAt` 2026-11-21 19:00 CST, ya pasado; el estado externo actual no está revalidado. El paquete anidado no coincide con el selector de primer nivel de `capcot-grok-dispatch.yml`.
- `handoffs/grok_inbox/` conserva un marcador `pending` para ese paquete con `receipt_confirmed=false`; no es recibo de Grok.
- En `main` hay paquetes anidados de Arboles (7-nov), Hielo caliente (7-nov) y Hielo sucio/Beta Pictoris (18-nov). `main/salidas/` contiene salidas de Arboles y Hielo caliente; `data/publicaciones.json` registra además Arboles (13-nov), Hielo (11-nov) y Nubes (12-nov). No redispatchar.
- Siete proyectos históricos conservan sidecars TikTok/Facebook. Arena conserva el YouTube ID `ztIkYcXB91U` con `publishAt` histórico 2026-11-07 19:00 CST; su estado actual en Studio no está verificado. No cancelar ni volver a programar.
- `data/publicaciones.json` de main tiene 62 registros; `data/vistas_historico.json`, 111 registros, con último snapshot 28-nov 13:59 CST. No existe `historial_youtube` en el árbol; el snapshot no sustituye una lectura actual de Studio.
- `main` ya contiene producción/programación para 3–7 dic: Xin Xin 12:00 y Milgram 18:00 (3-dic); Balto 12:00 y Stanford 18:00 (4-dic); Dian Fossey 12:00 y Asch 18:00 (5-dic); Koko 12:00 y Genovese 18:00 (6-dic); Tsavo 12:00 (7-dic). Pagano/Aldeano ya tiene `storyboard_montaje.json`, sin horario confirmado. El plan semanal no refleja todos esos slots.
- El plan de main para 29-nov contiene seis publicaciones de YouTube, una sobre el máximo diario de cinco. No cancelé ni reprogramé.

### CI, automatizaciones y PRs

- `capcot-grok-dispatch.yml` selecciona JSON de primer nivel en `cola/entrada/`; no lo disparé. El endpoint de metadatos de secretos no está disponible mediante el conector; no declaré `GROK_WEBHOOK_URL` ni `GROK_WEBHOOK_TOKEN` como faltantes ni consulté valores.
- `Trabajador de cola` #46234442286 terminó con éxito; el endpoint de logs no devolvió contenido. El código consulta Issues abiertos con etiqueta `cola`; la lista actual no muestra ninguno, así que se espera salida temprana sin llamada a Groq, pero no afirmo esa línea sin log.
- El callback corre cada hora y solo crea Issues para delegaciones PENDIENTES dirigidas a Copilot. El tablero CAPCOT de main tiene pendientes para Imaginantes, Pecas o Marco, no para Copilot. No disparé el workflow.
- El orquestador corre a las 13:00 UTC y usa `GROQ_API_KEY`; `tools/orquestador/reporte.md` sigue fechado 28-nov 20:46 y desactualizado. No lo ejecuté.
- El último CI de la rama es Kuroshio #46192756148, exitoso sobre SHA anterior `589b00a`; el workflow invoca `validar_storyboard.py` sin `--check-doi`. No valida estos ocho ni DOI. No hay CI posterior al HEAD `08c8a1df`.
- PR #3 sigue DRAFT/OPEN y su diff incluye cambios en `data/*.json`, que son de solo lectura; no fusionar. PR #15 sigue OPEN con 27 hallazgos Semgrep reportados y pruebas pendientes. PR #4, #6, #13 y #14 siguen abiertos; no hubo merges.
- El ledger y `ajustes_entre_modelos/DELEGACIONES.md` de CAPCOT en `main` son el bus CAPCOT, distinto del tablero U6; sus registros son antiguos y no se modificaron.

No se creó storyboard nuevo, no se promovió ninguno, no se generaron medios, no se dispararon workflows, no se enviaron payloads y no se canceló ni reprogramó contenido.

## Addendum 2026-11-29 — backlog interdiario 18–23 nov y reconciliación horaria

### Auditoría de 15 proyectos de backlog

Se releyeron los 15 storyboard.json del 18–23-nov. Los QA existentes ya contienen review_basis=lectura_en_frio_solo_narracion, siete checks y reviewer_role=auditor_capcot_independiente; no se repitieron ni se alteró narración.

| Proyecto | Slot CDMX | QA | Palabras | Escenas | Total |
|---|---:|---:|---:|---:|---:|
| 2026-11-18_dato-catorce-campos-hidrotermales | 23:30 | FAIL/68 | 198 | 8 | 84 s |
| 2026-11-18_dato-kuroshio-puente-atmosferico | 17:00 | PASS/90 | 222 | 8 | 84 s |
| 2026-11-19_dato-dia-luz-dos-manos-oro-poroso | 23:30 | PASS/91 | 188 | 8 | 84 s |
| 2026-11-19_dato-estrella-dentro-de-estrella | 17:00 | PASS/90 | 197 | 8 | 84 s |
| 2026-11-20_dato-dia-atlantico-humedad-sapropeles | 23:30 | PASS/91 | 215 | 8 | 84 s |
| 2026-11-20_dato-marea-cerebral-en-sueno | 17:00 | FAIL/82 | 218 | 8 | 84 s |
| 2026-11-21_fentale-metano-sin-erupcion | 23:30 | PASS/90 | 172 | 8 | 84 s |
| 2026-11-21_homo-erectus-selva-tropical | 07:00 | FAIL/83 | 195 | 8 | 84 s |
| 2026-11-21_pulsar-gamma-reticulo | 17:00 | FAIL/83 | 208 | 8 | 84 s |
| 2026-11-22_bao-estrella-fusion-andromeda | 13:30 | FAIL/84 | 192 | 8 | 84 s |
| 2026-11-22_genes-estatura-etapas | 23:30 | FAIL/72 | 229 | 8 | 84 s |
| 2026-11-22_voyager-1-un-dia-luz | 07:00 | FAIL/83 | 180 | 8 | 84 s |
| 2026-11-22_yubarta-genoma-soplo | 17:00 | PASS/90 | 180 | 8 | 84 s |
| 2026-11-23_supersequias-722-eventos | 23:30 | FAIL/82 | 220 | 8 | 84 s |
| 2026-11-23_tropical-biodiversity-turnover | 13:30 | FAIL/82 | 171 | 8 | 84 s |

Resultado: 6 PASS y 9 FAIL. El prechequeo programático parcial de estos 15 encontró 170–235 palabras, 8 escenas, 78 s de escenas + 6 s de cortinilla, mapa, capa de dato/gráfico, referencias de fuente válidas por escena, voz declarada correcta, ambiente/SFX por escena, approved_assets=[] y export.render_status=NOT_GENERATED. Este prechequeo no ejecuta scripts/validar_storyboard.py, no comprueba el prompt_base exacto ni sustituye la verificación de coordenadas y DOI/Crossref. No se declara PASS estructural.

### Estado Grok y estados de ejecución

- No hay archivos en cola/estado/ para estos 15 IDs: RECEPCION_GROK_NO_CONFIRMADA en los 15.
- No hay JSON plano de ninguno en cola/entrada/; tampoco hay copias suyas en cola/bloqueados/. Todos quedan NOT_DISPATCHABLE por ausencia de entrada plana y recepción individual, además de que sus fechas objetivo ya pasaron.
- Solo existen dos ESTADO_EJECUCION.md en este grupo: Catorce campos y Kuroshio. Ambos ya declaran BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION; no requirieron corrección mecánica. Catorce campos conserva FAIL/68. Kuroshio conserva PASS/90 y CI estructural #46173968948 SUCCESS, pero ese comando no usó --check-doi; su DOI sigue pendiente de resolvedor.
- La ruta de producción no contiene medios aprobados para estos 15; no se generó ni se redispatchó nada.

### Reconciliación de slots contra main

- El único conflicto exacto del grupo es 22-nov 13:30: Bao coincide con main/proyectos/2026-11-22_pulsar-criptografia/programacion.json, que declara publish_at=2026-11-22T19:30:00Z y hora_cdmx=13:30. Marcar CONFLICTO_DE_SLOT_ENTRE_RAMAS y PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- La política de main/data/horarios.json con corte 23-nov deja activas solo 06:30–07:30 y 16:30–18:00; 13:00–14:30 está en prueba. Por tanto, los dos borradores de 13:30 (Bao y Tropical) no son slots activos. 23:30 es un slot fijo reservado al dato del día, no una ventana variable.
- Los programas de main de 18-nov (13:30), 19-nov (13:30), 20-nov (13:45) y 23-nov (09:00, 11:00, 17:00) no coinciden exactamente con los demás slots de este grupo. No se infiere por ello que el slot externo esté libre; todas las fechas ya pasaron y no hay recepción Grok.
- La rama feature conserva data/horarios.json con corte anterior (09-nov), mientras main tiene política 23-nov. Además, scripts/rotacion.py aún declara mediodía como ventana general. Es una discrepancia de política entre ramas; data/*.json permanece de solo lectura y no se parcheó. Aplicar manualmente la política vigente de main y no tratar 13:00–14:30 como activa.

### Reconfirmación de proyectos activos y automatizaciones

- Los ocho proyectos activos mantienen 5 PASS y 3 FAIL. En main hay conflictos exactos para PAV1 (27-nov 07:00 con Microondas), Registros intermareales (27-nov 23:30 con Stubbs), Llantas (28-nov 23:30 con Tama), Rapaces (30-nov 07:00 con Tiresias), Elefantes (01-dic 07:00 con Odiseo) y Minería (02-dic 07:00 con Odín). Liquen (30-nov 17:00) no coincide exactamente con Thomas Harris (18:00), pero el plan del 30-nov ya tiene cinco publicaciones de YouTube; agregar una sexta violaría el máximo diario. Bosques (01-dic 17:00) conserva FAIL/78.
- El plan de main del 29-nov contiene seis publicaciones de YouTube, una sobre el límite duro de cinco. No se canceló ni reprogramó ninguna.
- La política vigente de main confirma que 13:30 es prueba, no ventana activa. No se creó storyboard para el 29-nov ni para una fecha futura: el radar vigente conserva cinco candidatos y no hay una fuente nueva con DOI/Crossref comprobado y slot libre.
- Worker de cola #46234442286 y callback #46243819783 terminaron SUCCESS. El endpoint de logs devolvió contenido vacío; no se afirma salida interna no observada. No hay ejecución reciente de capcot-grok-dispatch.yml; no se disparó workflow ni se envió payload.

### Trends

La página HTML oficial de Google Trends México volvió a mostrar evento de El Niño de 2026-2027 con 2K+ búsquedas, activo desde hace unas cinco horas y aumento indicado de 1,000%. Es una señal de interés, no evidencia científica; el tema ya está cubierto y queda NO_DUPLICAR. No se añadió candidato ni storyboard.

No se modificaron data/*.json, main, estados Grok, cola, salidas, medios, programación, secretos, permisos, Issues ni PRs.

## Addendum — ejecución y CI del 29 de noviembre (corte de esta ejecución)

### Auditoría de Actions y seguridad

- PR #3, HEAD `a01d8c847c4af8837869170f45715358ff83ad81`: CodeQL, Analyze (actions) y Analyze (python) finalizaron correctamente el 29-nov a las 12:16–12:17 UTC. Son comprobaciones de código; no ejecutaron el validador estructural de todos los storyboards ni `--check-doi`. PR #3 sigue en borrador y no mergeable. Su diff todavía incluye archivos `data/*.json`; permanecen fuera de alcance.
- En `main`, Semgrep run [#46228857991](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46228857991) terminó en fallo: 40 hallazgos bloqueantes sobre 1,575 archivos. No se modificó `main`.
- En `main`, Gitleaks run [#46264433222](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46264433222) terminó en fallo con tres detecciones `generic-api-key`. Se revisó el artefacto SARIF redactado:
  - `data/diagnostico_bajas_vistas_2026-11-23.json:9`, commit `20f9ea52959622645d3a832fcf863fff5e95260e`: identificador público de canal de YouTube de 24 caracteres, no una credencial.
  - `data/auditoria_hashtags_titulos_2026-11-24.json:46`, commit `052c2f9725250dee9440ab4492b1e7c9fc72ab3a`: identificador operativo de 20 caracteres; no presenta prefijo de credencial conocido.
  - `docs/SKILL_DRAFT_capsula_diaria.md:17`, commit `a4ccf1974a8966d5801a991ac25609ef4d7cdca7`: literal de ejemplo `CAPCOT_LLM_API_KEY=...`, sin valor de clave.
  - Clasificación: `PROBABLES_FALSOS_POSITIVOS_PENDIENTES_DE_TRIAGE`. No se copió ningún valor, no se añadió allowlist y no se modificó ningún JSON ni historial.
- Trabajador de cola [#46234442286](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46234442286): terminó correctamente con `[trabajador] sin trabajo en cola.`; no llamó a Groq.
- Callback [#46243819783](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46243819783): revisó delegaciones pendientes para Copilot; no registró creación de Issues ni asignaciones. La operación de etiqueta `callback` fue idempotente (`|| true`).
- PR #15 permanece abierto. En su HEAD `947df50e1ee895e7744e54cc43f3865c78eedf13`, Semgrep OSS pasó y el check bloqueante `semgrep` falló con 26 hallazgos. No hubo merge.

### Prechequeo estructural y límites de ejecución

- Relectura de los ocho storyboards activos: 5 narrative QA PASS y 3 FAIL, sin repetir auditoría narrativa. El prechequeo local no oficial confirma en los campos examinados 7–9 escenas, 170–235 palabras, 84 segundos totales con cortinilla de 6 segundos, voz y prompt_base del catálogo, referencias por escena, mapa con región/puntos/áreas, capa de dato, ambiente/SFX, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, publicación pendiente y ausencia de rutas de medios.
- No se ejecutó el validador estructural oficial ni `--check-doi`. El intento de clonación de solo lectura falló literalmente con `fatal: unable to access 'https://github.com/...': Could not resolve host: github.com`. El prechequeo anterior no se eleva a PASS estructural.
- No se promovió ningún proyecto, no se creó storyboard nuevo y no se escribió en `cola/entrada` ni `cola/estado`. La ruta Grok sigue aceptando solo JSON planos en el primer nivel de `cola/entrada`; el paquete anidado no es dispatchable.

## Addendum — cambios nuevos de main y programación (29-nov, 14:20 UTC)

- Main avanzó a `a5283d46a89538361efb3f15e42bfd596be34e84` por un commit de Grok Bot: `Pantallas finales 2026-11-29_08 aplicadas 9/9`. El único archivo cambiado fue `data/endscreens_rotacion.json` (248 adiciones, 21 eliminaciones). No se modificó desde este operador.
- Gitleaks run [#46272285810](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46272285810) pasó en ese nuevo commit. El log indica `gitleaks detect ... --log-opts=-1` y `no leaks found`: el éxito cubre el último commit, no borra el fallo anterior de #46264433222 ni sustituye su triage. Semgrep run [#46272285743](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46272285743) volvió a fallar con 40 hallazgos bloqueantes sobre 1,575 archivos. Push on main #46272285803 completó Analyze (actions/python) con éxito; no fue despacho Grok.
- Main ya contiene procesamiento/publicación futura adicional:
  - `2026-12-06_animal-koko`: `publicacion.json` registra video subido, privacidad privada y `publishAt=2026-12-06T18:00:00Z` (12:00 CDMX), con ID de YouTube presente. Marcar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
  - `2026-12-07_animal-tsavo`: video subido, privado y `publishAt=2026-12-07T18:00:00Z` (12:00 CDMX), con ID presente. Marcar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
  - `2026-12-06_genovese-espectador`: `programacion.json` registra `publishAt=2026-12-07T00:00:00Z` (18:00 CDMX del 6-dic); no se encontró `publicacion.json`.
  - `2026-12-07_pagano-aldeano`: existen `storyboard_montaje.json` y `storyboard_montaje_en.json`; procesamiento preexistente, sin hora de publicación verificada.
  - `2026-12-07_tanda2-01_exorcismo_dato` y `2026-12-07_tanda2-02_exorcismo_ciencia`: storyboards en main, sin `fecha_objetivo`, `slot_local` ni programación identificable; no se les asigna slot por inferencia.
- Para Koko y Tsavo, el expediente contiene `render.log`, QA y registro de YouTube, pero no los MP4 ni la portada referenciada por la ruta local. Clasificación: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`; no se redispatcha porque ya hay publicación programada.
- Los registros globales están retrasados respecto de esos expedientes: `data/rotacion.json` tiene 39 registros y termina el 21-nov; `data/publicaciones.json` tiene 62 y termina el 24-nov. `historial_youtube` sigue devolviendo 404. No se corrigieron porque `data/*.json` y main son de solo lectura.
- Con esos registros incompletos no se declara libre ningún slot adicional para 6–7 dic. No se creó storyboard ni se promovió nada.


## Addendum de revalidación — 2026-11-29 10:11 CST

### Inventario, QA y recepción

- Se releyeron desde GitHub los 35 storyboards auditados: 15 de backlog interdiario (6 PASS/9 FAIL), 8 recientes (5 PASS/3 FAIL) y los 12 IDs del lote 5–7-nov (2 PASS/10 FAIL). Los status/scores coinciden con sus JSON; no se repitió lectura narrativa de un PASS ya registrado.
- Para los 35, el árbol de la rama no contiene `cola/estado/<project_id>.json`: `RECEPCION_GROK_NO_CONFIRMADA`. Tampoco hay copias planas actuales en `cola/entrada/`; la ruta del dispatcher selecciona únicamente JSON de primer nivel, por lo que los proyectos permanecen `NOT_DISPATCHABLE`. El paquete anidado histórico del 9-nov no satisface esa ruta y conserva su bloqueo anterior.
- No se promovió ni movió ningún archivo. No se creó ni modificó estado Grok.

### Main: producción preexistente y medios no verificables

Corte de solo lectura en main `a5283d46a89538361efb3f15e42bfd596be34e84`. Los expedientes del 3–7-dic confirman producción/programación preexistente:

| Proyecto | Evidencia de main | Publicación local/UTC |
|---|---|---|
| `2026-12-03_animal-xin-xin` | video_id `FtYrlU7AGeE`, privado | 3-dic 12:00 CST / 18:00Z |
| `2026-12-03_milgram-obediencia` | video_id `OSK4fB6yxM8`, privado | 3-dic 18:00 CST / 4-dic 00:00Z |
| `2026-12-04_animal-balto-togo` | video_id `bcqF6K7E-XE`; upload registrado 29-nov 00:23:05Z; sin `publishAt` en el JSON | horario no confirmado |
| `2026-12-04_stanford-carcel` | `programacion.json`, privado | 4-dic 18:00 CST / 5-dic 00:00Z |
| `2026-12-05_animal-dian-fossey` | video_id `EDIwjV3_Dyw`; upload registrado 29-nov 00:23:12Z; sin `publishAt` en el JSON | horario no confirmado |
| `2026-12-05_asch-conformidad` | `programacion.json`, privado | 5-dic 18:00 CST / 6-dic 00:00Z |
| `2026-12-06_animal-koko` | video_id `WEh9gyURv0I`, privado | 6-dic 12:00 CST / 18:00Z |
| `2026-12-06_genovese-espectador` | `programacion.json`, privado | 6-dic 18:00 CST / 7-dic 00:00Z |
| `2026-12-07_animal-tsavo` | video_id `-CueX5o0wHU`, privado | 7-dic 12:00 CST / 18:00Z |
| `2026-12-07_pagano-aldeano` | `storyboard_montaje.json` y `storyboard_montaje_en.json` | montaje preexistente; horario no confirmado |
| `2026-12-07_tanda2-01_exorcismo_dato` | storyboard en main, sin `fecha_objetivo`, `slot_local` ni programación | no asignar slot |
| `2026-12-07_tanda2-02_exorcismo_ciencia` | storyboard en main, sin `fecha_objetivo`, `slot_local` ni programación | no asignar slot |

Los doce storyboards declaran `export.filename=capsula.mp4`, pero ningún `capsula.mp4` aparece en el árbol de main para esos directorios. Los expedientes con publicación también refieren una portada/thumbnail local que no aparece en el árbol. Clasificación para los doce: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. La existencia de video_id, publishAt, programación o montaje implica `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no se reenvía ni se cancela nada. Para Balto y Dian solo se afirma que hay video_id; no se infiere privacidad ni horario ausente del JSON.

### Registros globales y rotación

Relectura de los JSON de main, sin modificarlos:

- `data/rotacion.json`: 39 registros; último día 21-nov.
- `data/publicaciones.json`: 62 registros; último día 24-nov.
- `data/temas_del_dia.json`: cinco claves, del 24 al 28-oct.
- No existe `historial_youtube` en el árbol.
- `data/endscreens_rotacion.json` sí tiene el cambio de Grok Bot del 29-nov (9/9 pantallas), ya documentado arriba.

La rotación y el registro de temas están atrasados frente a los expedientes de main; no se reconstruyen ni modifican porque `data/*.json` y main son de solo lectura. La ausencia de historial de YouTube impide certificar desde el repositorio el estado actual en Studio.

### Actions y validador

- `capcot-grok-dispatch.yml`: el último run recuperado es #41254224883 (run 81, 31-oct 23:51Z), `failure`; el anterior #41252610621 también falló. GitHub devolvió cero jobs para ambos y no hay logs de job; no se atribuye una causa específica ni se declara que los secretos actuales falten. La consulta de runs con evento `workflow_dispatch` devolvió cero. No se disparó workflow ni se enviaron payloads.
- Kuroshio #46192756148 terminó `success`, pero su log ejecuta el validador sobre Kuroshio sin `--check-doi`. No acredita DOI ni estructura de los 35 storyboards actuales.
- El intento de checkout local de solo lectura falló literalmente: `fatal: unable to access 'https://github.com/...': Could not resolve host: github.com`. No se pudo ejecutar localmente el validador oficial; el prechequeo estático previo no se eleva a PASS estructural.
- RSS: los errores por endpoint están registrados en `2026-11-29_RADAR_CAPCOT.md`. El respaldo HTML oficial de Google Trends se recuperó en el corte 29/11/26 1:06 a.m.; los primeros diez resultados visibles fueron deportes/noticias generales, sin señal científica seleccionable. No se tomó tendencia como evidencia.

### Decisión de ejecución

No hay storyboard nuevo ni promoción segura: los slots 29-nov a 2-dic están cubiertos por parrilla, conflicto o cupo diario; main ya contiene producción/programación 3–7-dic; no se encontró parrilla autorizada posterior al 5-dic. Se conserva el radar de cinco candidatos actualizado en el commit `8df235bb88aeee75fd7c7d9375ae41adad59c3e2`. No se tocaron `data/*.json`, main, cola/estado, workflows, secretos, permisos, publicaciones ni medios.


## Addendum de QA/estructura — 2026-11-29 10:11 CST

### Integridad de los registros de QA narrativo

Se releen los 35 objetos `narrative_qa`. Todos usan `review_basis=lectura_en_frio_solo_narracion` y `reviewer_role=auditor_capcot_independiente`. Los 13 PASS cumplen score ≥85, siete checks verdaderos y `critical_flags=[]`; los 22 FAIL conservan sus scores y flags. No se repitió lectura narrativa de los PASS ni se reescribió narración.

### Prechequeo estructural estático contra el código vigente

Se compararon los JSON con las reglas visibles de `scripts/validar_storyboard.py` y `scripts/estilos.json`: campos requeridos, contrato narrativo, voz, catálogo/prompt_base, fuentes, arcos, metadatos por escena, source_ids, mapa (lat/lon o RA/Dec cuando corresponde), dato/gráfico, palabras, cortinilla, suma de duración, cierre y ausencia de assets/filename en storyboard_only. **Esto es una réplica estática de reglas, no la ejecución oficial del script ni una verificación DOI.**

- 8 proyectos recientes: 8/8 sin errores en este prechequeo; 5 PASS narrativos y 3 FAIL.
- 15 proyectos del backlog 18–23-nov: 14/15 sin errores; `2026-11-23_supersequias-722-eventos` conserva etiquetas de arco no admitidas por el validador (`hook/question/method/result/threshold/validation_examples/validation_limit/payoff`). No se remapearon porque eso decidiría la función narrativa de las escenas. Su fuente `SRC-001` carecía de `cita_corta`; se completó mecánicamente con los metadatos existentes como `Niu et al., Scientific Data (2026)`, commit `49b3f701570721069b9c1051cd944f8edb9fc27f`, lectura de vuelta confirmada. El DOI sigue `PENDIENTE_RESOLVEDOR` y el QA sigue FAIL/82 por stakes no explicados.
- 12 IDs del lote 5–7-nov: 0/12 sin errores estructurales. Persisten faltantes de metadatos narrativos por escena, arcos no normalizados, mapa/dato en varios casos y una narración de 169 palabras. Dos tienen QA narrativo PASS, pero no pasan la estructura y no son promovibles. No se cambiaron porque varias correcciones requerirían decisiones narrativas, fuentes/coordenadas nuevas o tocar expedientes con procesamiento previo.

Resultado del prechequeo: **22/35 sin errores estáticos; 13/35 con errores estructurales**. No equivale a PASS oficial. El validador real sigue sin ejecutarse sobre el lote actual y DOI/Crossref sigue siendo una compuerta independiente.

### Estados de ejecución heredados

Se releen los únicos dos `ESTADO_EJECUCION.md` encontrados en este conjunto (Catorce campos y Kuroshio). Ambos ya están en `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; no se modificaron. Kuroshio conserva validaciones CI históricas sin `--check-doi`, por lo que su DOI y recepción Grok siguen pendientes.


## Addendum de cruce de ramas — 2026-11-29 12:04 CST

Main avanzó después del corte anterior: commit `df44eb3d` (“Cola entrada paquete narval”). La nueva ubicación en `cola/entrada/` es una carpeta anidada con README, no un JSON plano de primer nivel; por tanto no coincide con el selector actual del dispatcher. El expediente asociado en `proyectos/` contiene programación preexistente, pero no se encontró `cola/estado/<project_id>.json` (404), `ESTADO_EJECUCION.md`, `publicacion.json` ni medio renderizado en el árbol.

Clasificación de ese paquete: `NOT_DISPATCHABLE`, `RECEPCION_GROK_NO_CONFIRMADA`, `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No hay un storyboard equivalente en feature que permita afirmar conflicto de rama para el mismo proyecto. No se escribe en main, no se promueve, no se redispatcha y no se altera su programación.

Por la discrepancia persistente entre visibilidad pública y documentación de privacidad, este addendum omite el identificador, título y hora de publicación del paquete; la fuente de verdad permanece en main.


## Revisión de cola, slots y publicaciones — 2026-11-29 13:59 CDMX

### Main — 29 de noviembre
- `proyectos/2026-11-29_narval-doble-helice/programacion.json` declara `publish_at=2026-11-29T23:15:00Z` (17:15 CDMX), `estado=programado_paquete`, privacidad privada y falta de montaje MP4; no hay `video_id` ni `publicacion.json` en el proyecto. El storyboard referencia `capsula.mp4`, pero no existe medio verificable en el árbol: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- El estado individual `cola/estado/2026-11-29_narval-doble-helice.json` devuelve 404: `RECEPCION_GROK_NO_CONFIRMADA`. No hay copia plana `cola/entrada/2026-11-29_narval-doble-helice.json`, salida ni handoff de este ID. Se clasifica `NOT_DISPATCHABLE` y `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` por el `publish_at` ya registrado.
- La parrilla semanal main para el domingo 29 no contiene 17:15: YouTube tiene 18:00 Lecter; TikTok 23:30 cabra británica. El paquete de 17:15 es preexistente pero no coincide con la parrilla vigente. No se corrige ni cancela desde auditoría.

### Feature — borradores del 30 de noviembre
- `2026-11-30_liquen-gen-cereales`: `narrative_qa=PASS/93` ya existente y sin cambio de narración; 8 escenas, 199 palabras, 78 s más cortinilla de 6 s, voz y cierre exactos, prompt_base del catálogo, mapa/dato y ambiente/SFX por escena. `approved_assets=[]`, `NOT_GENERATED`, sin rutas de medios y publicación pendiente. No se repitió PASS. El slot 17:00 del lunes no está en la parrilla semanal y el lunes no es día preferente para la ventana de tarde; no se promueve.
- `2026-11-30_rapaces-clima-reino-unido`: `narrative_qa=FAIL/82` ya existente y sin cambio de narración; 8 escenas, 182 palabras, 78 s más cortinilla de 6 s, voz/cierre y mapa/datos presentes. El slot 07:00 coincide con Tiresias en main: `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No se reescribe narración ni se promueve.
- Para ambos IDs, `cola/estado/<id>.json` devuelve 404 (`RECEPCION_GROK_NO_CONFIRMADA`); no existe JSON plano en `cola/entrada`, ni salida, ni carpeta bloqueada específica. Ambos quedan `NOT_DISPATCHABLE`. El validador estructural real con `--check-doi` no se ejecutó; las comprobaciones anteriores son inspección manual y no sustituyen esa compuerta.

### Selector, historial y riesgo de IDs programados
- `.github/workflows/capcot-grok-dispatch.yml` observa `cola/entrada/*.json` en nivel plano; no se dispara para storyboards en `proyectos/` ni para entradas anidadas. No se disparó el workflow ni se enviaron payloads.
- No existe un archivo/ruta `historial_youtube` en el árbol de main. Se contrastaron `data/publicaciones.json` (62 registros; último fechado 24-nov), `data/vistas_historico.json` (111 registros; último corte 28-nov), `data/rotacion.json` (último registro 21-nov), `data/temas_del_dia.json` (último registro 28-oct) y la parrilla semanal 29-nov–5-dic. La parrilla semanal es la fuente vigente para los slots; los JSON de data permanecen solo lectura.
- Los proyectos main del 3 al 12 de diciembre ya contienen `publicacion.json` con video IDs y `publishAt` futuros (uploads privados preexistentes). Se marcan `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no son candidatos nuevos. `data/publicaciones.json` no refleja todavía esos registros de publicación, por lo que hay una discrepancia de sincronización que no se corrige porque `data/*.json` es solo lectura.
- `cola/entrada` de main conserva un paquete NBP del 26-nov con `publish_at` ya pasado y sin medio/video ID; no se trata como publicación futura. No se detectaron IDs antiguos con `publishAt` futuro fuera de los proyectos futuros ya identificados.


## Addendum 2026-11-29 14:26 CDMX — desincronización de rotación y capacidad

### Fuentes de rotación desincronizadas
- En `feature/capcot-video-discovery-continuity`, `data/publicaciones.json` contiene 22 registros y llega a 2026-10-31; `data/rotacion.json` contiene 27 registros y también llega a 2026-10-31; `data/horarios.json` está actualizado a 2026-11-09.
- En `main`, los equivalentes tienen 62 publicaciones hasta 2026-11-24, 39 registros de rotación hasta 2026-11-21 y `data/horarios.json` actualizado a 2026-11-23.
- El plan vigente `planes/2026-11-29_semana.md` existe en `main`, pero la carpeta `planes/` no existe en la rama feature. `scripts/registro_editorial.py` recorre `data/horario_*.json`, `proyectos/`, `cola/entrada/` y `salidas/`; no lee `planes/*.md`. `scripts/rotacion.py` usa `registro_editorial.registros_dia` y fija `MAX_POR_DIA=5`. Por tanto, la compuerta automática de la rama feature trabaja con datos locales más antiguos y no ve el plan semanal de main. Es una brecha de integración confirmada; no se copiaron ni modificaron los `data/*.json`.

### Capacidad y paquete preexistente del 29-nov
- El plan semanal de main enumera seis cápsulas distintas en la columna YouTube para el 29-nov: 00:30, 01:30, 07:00, 10:00, 12:00 y 18:00. El límite duro de `rotacion.py` es cinco cápsulas por día.
- Además, `proyectos/2026-11-29_narval-doble-helice/programacion.json` registra otro paquete para YouTube y TikTok a las 17:15 CDMX (`publish_at=2026-11-29T23:15:00Z`, `status=programado_paquete`, privacidad `private`) y anota que falta el montaje MP4. No aparece en el plan semanal. El conjunto documentado suma al menos siete paquetes/slots para un límite de cinco; no se corrigió el calendario ni se canceló nada.
- No existe salida `salidas/2026-11-29_narval-doble-helice/` ni MP4 verificable en el árbol. El storyboard de main referencia `export.filename=capsula.mp4`, pero el archivo no está presente. El estado individual `cola/estado/2026-11-29_narval-doble-helice.json` no está disponible (404). Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`, `RECEPCION_GROK_NO_CONFIRMADA`, `NOT_DISPATCHABLE`.

### Siguiente paso mínimo
- Exponer al verificador de slots de feature una fuente de lectura solamente del plan vigente de main (o una instantánea estructurada con fecha y hash) y hacer que la compuerta compare contra ella antes de declarar un slot libre. Requiere una integración de lectura entre ramas; no se modificó main, no se disparó el dispatcher, no se tocaron colas, estados, publicaciones ni datos JSON.



## Addendum de auditoría — 2026-11-29 15:44 CDMX

**Ramas releídas:** feature HEAD 4047735c67b21ea7c2d3974fc60d9db95618e223; main HEAD 1e13b81732e2f30977a148f58b77fe647686e281 (árbol bd6a8ff2ed1190a16578780bc93b0a931b6d866a). No se escribió en main.

### Inventario y paquetes del 29-nov

- Feature contiene 98 rutas proyectos/*/storyboard.json. No hay storyboard con fecha objetivo 2026-11-29 ni carpeta de proyecto 2026-11-29. La lista completa está abajo.
- Main contiene 116 storyboards y exactamente un proyecto del día: 2026-11-29_narval-doble-helice. No existe copia equivalente en feature.
- cola/entrada en feature: cero JSON planos y un paquete histórico anidado, cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json. En main, cola/entrada/2026-11-29_narval-doble-helice/ solo contiene README.md; no contiene storyboard.json ni JSON plano. Por tanto, no hay entradas JSON de cola del 29-nov en ninguna rama.
- cola/estado no contiene archivos JSON en feature ni en main. Para Narval y todos los proyectos auditados de feature: RECEPCION_GROK_NO_CONFIRMADA.
- handoffs/grok_inbox: feature contiene solo el marker 2026-11-09_dato-robot-ensambla-orbita (pending); main contiene ese marker y dos markers del 24-nov (serie_cuantica_evolucion y serie_thomas_harris), ambos pending. No hay marker del 29-nov. Ninguno confirma lectura de Grok.

### Inventario completo de storyboard.json en feature (98 rutas)
- 2026-10-24: 2026-10-24_abejas-bullying, 2026-10-24_ideonella-pet, 2026-10-24_osedax-comehuesos, 2026-10-24_serpientes-que-ruedan.
- 2026-10-25: 2026-10-25_ave-jurasica-sin-vuelo, 2026-10-25_corales-contacto, 2026-10-25_reina-olor, 2026-10-25_sueno-electricidad-qom.
- 2026-10-26: 2026-10-26_baffin-bay-ice-shelf, 2026-10-26_catrina-posada-monerismo, 2026-10-26_hongo-gente-diminuta, 2026-10-26_papel-picado-dia-muertos, 2026-10-26_papel-picado-dia-muertos_parte2, 2026-10-26_pimiento-verde-rojo.
- 2026-10-27: 2026-10-27_cempasuchil-ciencia, 2026-10-27_corneja-decision-rapida, 2026-10-27_ddm-parte3-pomuch, 2026-10-27_familia-ajolote, 2026-10-27_kids-serpiente-voladora, 2026-10-27_noct-anfibio-marino.
- 2026-10-28: 2026-10-28_ddm-parte4-templo-mayor, 2026-10-28_familia-voyager-disco-oro, 2026-10-28_kids-titanoboa, 2026-10-28_monarca-almas, 2026-10-28_mosquito-fruitless-audicion, 2026-10-28_noct-lince-milanos, 2026-10-28_pan-de-muerto-huesos.
- 2026-10-29: 2026-10-29_juno-choque-proa, 2026-10-29_muralismo-cu.
- 2026-10-30: 2026-10-30_arqueas-origen-eucariotas, 2026-10-30_kromdraai-primera-fecha.
- 2026-10-31: 2026-10-31_murcielagos-viroma-global, 2026-10-31_pardelas-jetlag-solar, 2026-10-31_sequias-energia-renovable, 2026-10-31_smartpe-edicion-plantas.
- 2026-11-01: 2026-11-01_dato-cambio-horario-corazon, 2026-11-01_llorar-cebolla-quimica, 2026-11-01_pulpo-tres-corazones, 2026-11-01_red-electrica-pulso-minuto.
- 2026-11-02: 2026-11-02_camaron-mantis, 2026-11-02_comida-pan-duro.
- 2026-11-03: 2026-11-03_dato-polvo-africano-microbios, 2026-11-03_kids-leche-enchilado.
- 2026-11-04: 2026-11-04_cielo-azul-atardecer-rojo, 2026-11-04_dato-polvo-atrapa-oro.
- 2026-11-05: 2026-11-05_comida-palomitas, 2026-11-05_inter-arboles-se-comunican, 2026-11-05_inter-rayo-globular, 2026-11-05_kids-dia-en-venus.
- 2026-11-06: 2026-11-06_comida-aguacate-negro, 2026-11-06_inter-arena-cantante, 2026-11-06_inter-ranas-congeladas, 2026-11-06_kids-ballena-azul-corazon.
- 2026-11-07: 2026-11-07_comida-hielo-caliente, 2026-11-07_inter-nubes-pesan, 2026-11-07_inter-pulpo-suenos, 2026-11-07_kids-huesos-bebe.
- 2026-11-09: 2026-11-09_dato-robot-ensambla-orbita.
- 2026-11-10: 2026-11-10_comida-aprendizaje-sabor-nutriente, 2026-11-10_dato-adn-sincroniza-flujo.
- 2026-11-12: 2026-11-12_dato-pedorreta-chimpances.
- 2026-11-13: 2026-11-13_dato-caracol-16-embriones.
- 2026-11-14: 2026-11-14_dato-microplasticos-pantanal.
- 2026-11-15: 2026-11-15_dato-dia-diapausa-lestes-sponsa, 2026-11-15_dato-quasar-pareja-cosmic-dawn.
- 2026-11-16: 2026-11-16_dato-polen-desenreda-nanotubos.
- 2026-11-17: 2026-11-17_dato-suelo-dos-relojes.
- 2026-11-18: 2026-11-18_dato-catorce-campos-hidrotermales, 2026-11-18_dato-kuroshio-puente-atmosferico.
- 2026-11-19: 2026-11-19_dato-dia-luz-dos-manos-oro-poroso, 2026-11-19_dato-estrella-dentro-de-estrella.
- 2026-11-20: 2026-11-20_dato-dia-atlantico-humedad-sapropeles, 2026-11-20_dato-marea-cerebral-en-sueno.
- 2026-11-21: 2026-11-21_fentale-metano-sin-erupcion, 2026-11-21_homo-erectus-selva-tropical, 2026-11-21_pulsar-gamma-reticulo.
- 2026-11-22: 2026-11-22_bao-estrella-fusion-andromeda, 2026-11-22_genes-estatura-etapas, 2026-11-22_voyager-1-un-dia-luz, 2026-11-22_yubarta-genoma-soplo.
- 2026-11-23: 2026-11-23_supersequias-722-eventos, 2026-11-23_tropical-biodiversity-turnover.
- 2026-11-27: 2026-11-27_dato-pav1-bacteriofago, 2026-11-27_dato-registros-intermareales-1950s.
- 2026-11-28: 2026-11-28_llantas-hielo-albedo.
- 2026-11-30: 2026-11-30_liquen-gen-cereales, 2026-11-30_rapaces-clima-reino-unido.
- 2026-12-01: 2026-12-01_diversidad-resiliencia-bosques, 2026-12-01_elefantes-huerfanos-integracion-social.
- 2026-12-02: 2026-12-02_mineria-pm25-regional.
- Respaldo con fecha incompleta: 2026-11-xx_kids-flamencos-rosas_RESPALDO.
- Legacy/identificadores sin fecha: demo-001, guiones_lote_01, lote01-01-el-nino, lote01-02-petroleo, lote01-03-balon-curva, lote01-04-tardigrado, lote01-05-chicxulub.

### Proyecto actual localizado solo en main: Narval

Ruta: proyectos/2026-11-29_narval-doble-helice/storyboard.json; fecha objetivo 29-nov; programacion.json marca publish_at 17:15 CDMX, privacidad private y estado programado_paquete, sin video_id. El plan semanal main no incluye Narval: ya enumera seis slots YouTube para el día. La séptima entrada de Narval excede el MAX_POR_DIA=5 de la rama feature y no tiene autorización visible en la parrilla. No se trata como selección editorial de feature.

Lectura estructural estática del JSON main: 7 escenas; 88 palabras; 70 s de escenas + cortinilla de 6 s = 76 s, mientras target_duration_seconds dice 82. Tiene 6 s de cortinilla y voz es-MX-JorgeNeural, ambiente y SFX en las siete escenas. No alcanza 170–235 palabras; falta titulo/gancho de máximo seis palabras, narrative_contract y narrative_qa; el primer tramo abre con una pregunta definicional, no in medias res. No hay mapa ni capa de datos/gráfico; source_ids está vacío en la escena 7. El DOI aparece en sources, pero el storyboard no registra estado de verificación DOI ni se ejecutó --check-doi para este paquete.

El objeto no contiene approved_assets=[] ni export.render_status=NOT_GENERATED; en cambio export.filename apunta a capsula.mp4 y las siete escenas contienen asset_filename bajo frames/. No hay archivos de frames ni MP4 en el árbol GitHub: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. La carpeta de cola solo tiene README; el README dice listo para montaje, mientras programacion.json reconoce que falta el MP4. No existe narrative_qa en el JSON. La lectura en frío del auditor es FAIL por gancho genérico, progresión sin puentes causales suficientes, límite de evidencia ausente y cierre sin payoff; no se escribe score ni se modifica main. Clasificación: NOT_DISPATCHABLE; RECEPCION_GROK_NO_CONFIRMADA; PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR por el registro programado preexistente. No hay video_id ni publicación confirmada.

El estilo teatro_sombras existe en docs/ESTILOS_VISUALES.md y el primer image_prompt usa el prefijo literal documentado. Sin embargo, el catálogo declara que scripts/estilos.json es la fuente canónica y ese archivo no existe en el árbol de feature; el template vertical todavía lo referencia. El campo prompt_base/visual_identity tampoco está presente en Narval. La validación exacta de catálogo queda sin fuente JSON.

### QA narrativo actual: 35 storyboards

### QA narrativo releído directamente de los 35 JSON vigentes
Todos conservan review_basis=lectura_en_frio_solo_narracion y los siete checks explícitos. Los siguientes valores son los del JSON, no un resumen de memoria. La narración no cambió desde la última evaluación; la única modificación de storyboard posterior a ese corte fue metadata/cita de Supersequias, no narración.

| project_id | narrative_qa |
|---|---:|
| 2026-11-18_dato-catorce-campos-hidrotermales | FAIL/68 |
| 2026-11-18_dato-kuroshio-puente-atmosferico | PASS/90 |
| 2026-11-19_dato-dia-luz-dos-manos-oro-poroso | PASS/91 |
| 2026-11-19_dato-estrella-dentro-de-estrella | PASS/90 |
| 2026-11-20_dato-dia-atlantico-humedad-sapropeles | PASS/91 |
| 2026-11-20_dato-marea-cerebral-en-sueno | FAIL/82 |
| 2026-11-21_fentale-metano-sin-erupcion | PASS/90 |
| 2026-11-21_homo-erectus-selva-tropical | FAIL/83 |
| 2026-11-21_pulsar-gamma-reticulo | FAIL/83 |
| 2026-11-22_bao-estrella-fusion-andromeda | FAIL/84 |
| 2026-11-22_genes-estatura-etapas | FAIL/72 |
| 2026-11-22_voyager-1-un-dia-luz | FAIL/83 |
| 2026-11-22_yubarta-genoma-soplo | PASS/90 |
| 2026-11-23_supersequias-722-eventos | FAIL/82 |
| 2026-11-23_tropical-biodiversity-turnover | FAIL/82 |
| 2026-11-27_dato-pav1-bacteriofago | PASS/90 |
| 2026-11-27_dato-registros-intermareales-1950s | PASS/90 |
| 2026-11-28_llantas-hielo-albedo | PASS/90 |
| 2026-11-30_liquen-gen-cereales | PASS/93 |
| 2026-11-30_rapaces-clima-reino-unido | FAIL/82 |
| 2026-12-01_diversidad-resiliencia-bosques | FAIL/78 |
| 2026-12-01_elefantes-huerfanos-integracion-social | PASS/88 |
| 2026-12-02_mineria-pm25-regional | FAIL/78 |
| 2026-11-05_comida-palomitas | FAIL/82 |
| 2026-11-05_inter-arboles-se-comunican | FAIL/78 |
| 2026-11-05_inter-rayo-globular | FAIL/81 |
| 2026-11-05_kids-dia-en-venus | PASS/88 |
| 2026-11-06_comida-aguacate-negro | FAIL/79 |
| 2026-11-06_inter-arena-cantante | PASS/94 |
| 2026-11-06_inter-ranas-congeladas | FAIL/83 |
| 2026-11-06_kids-ballena-azul-corazon | FAIL/80 |
| 2026-11-07_comida-hielo-caliente | FAIL/81 |
| 2026-11-07_inter-nubes-pesan | FAIL/78 |
| 2026-11-07_inter-pulpo-suenos | FAIL/72 |
| 2026-11-07_kids-huesos-bebe | FAIL/82 |

Resumen JSON: 13 PASS y 22 FAIL. La tabla anterior del corte inicial que mostraba FAIL/0 para varios IDs del lote 05–07-nov queda supersedida por estos scores actuales.

### Lote obligatorio 05–07-nov: horario, tema y producción previa

Los 12 project_id, fecha_objetivo, slot_local y slot_cesta de sus storyboards coinciden exactamente con data/horario_semana_2026-11-01_07.json en feature. El tema del canónico 2026-11-05_inter-arboles-se-comunican sí corresponde a redes micorrícicas comunes y Karst et al. 2023; no hay desajuste temático, aunque su JSON sigue FAIL/78 y tiene 169 palabras. La variante inter-arboles-mito-respiran en bloqueados es otro artefacto. 2026-11-07_inter-nubes-pesan es exactamente el ID del slot 17:45/intermedio_2; extra-nubes-pesan es material distinto y no un segundo proyecto. La copia del horario en main aún muestra 19:00 para Nubes; queda registrada como desincronización entre ramas, sin alterar el horario canónico de feature.

QA de esos 12: Venus PASS/88 y Arena cantante PASS/94; los otros diez FAIL con los scores de la tabla. Aun los dos PASS fallan la compuerta estructural: 0/12 estructuralmente aptos para promoción. Pulpo-sueños mantiene desajuste entre especie/claim y SRC-001. No se promovió ni movió ningún artefacto.

Guardia de producción en main:
- 2026-11-07_comida-hielo-caliente tiene salida/QA audiovisual, YouTube ID HSgrnejAcaI, privacidad private y publishAt 2026-11-11T19:30Z; TikTok figura publicado. Su QA mide 89.83 s, dentro de 75–90, pero no es narrative_qa. El MP4 y los frames referenciados no están en el árbol: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.
- 2026-11-07_inter-nubes-pesan figura en data/publicaciones con YouTube ID 4Qpl17Ts_vI, privacidad public, publishAt 2026-11-12T13:00Z y TikTok publicado. No se redispatcha; los medios locales no están verificados en el árbol.
- 2026-11-07_arboles-comunicacion-bosque es otro project_id, publicado con YouTube ID EX0W3q-yKRw el 13-nov; no se confunde con el canónico 05-nov_inter-arboles-se-comunican.
- data/vistas_historico.json contiene 111 snapshots; hay actividad histórica para Palomitas, Aguacate, Ranas y Ballena. No existe archivo historial_youtube en el árbol. No se deduce programación actual fuera del repositorio.

### Dispatch, procesador y registro editorial

- capcot-grok-dispatch.yml: push paths y selector solo aceptan cola/entrada/*.json en el primer nivel. workflow_dispatch usa find -maxdepth 1 -type f. No despacha cola/entrada/<id>/storyboard.json ni carpetas anidadas. La única entrada anidada de feature (09-nov) es NOT_DISPATCHABLE; Narval no contiene JSON y también es NOT_DISPATCHABLE.
- scripts/procesar_cola.py toma JSON planos y storyboard.json de un nivel anidado. La fecha por defecto es la fecha CDMX actual y filtra por prefijo del nombre/ruta, pero --fecha permite elegir cualquier fecha histórica; no es una restricción inmutable a hoy. Tampoco contrasta fecha_objetivo del JSON con la fecha derivada del path. Procesa todas las candidatas de esa fecha hasta agotar cupo.
- scripts/registro_editorial.py recorre con rglob cualquier profundidad bajo proyectos, cola/entrada, cola/bloqueados, cola y salidas; también toma JSON planos de entrada/bloqueados. handoffs_grok_inbox() existe, pero devuelve inventario separado y no lo incorpora a registros()/rotación. No lee planes/*.md ni reconcilia automáticamente main.
- El último dispatch run de ese workflow sigue siendo #147, ID 41306776689, 2026-11-01T12:29:58Z, branch feature, commit c2791e806fbf44940f4dd87b64753ba48e04da6f, conclusión failure. Error literal: “Falta configurar GROK_WEBHOOK_URL.” En ese log GROK_WEBHOOK_URL y GROK_WEBHOOK_TOKEN aparecen sin valor; no se exponen valores. El workflow vigente ahora trata el webhook como opcional y escribe markers; no hay ejecución posterior del dispatcher. El marker sigue sin equivaler a recepción.

### Data, catálogo y contradicciones

- Feature: publicaciones 22 (última fecha 31-oct), rotación 27 (31-oct), temas del día 28-oct, estilos usados 28-oct, horarios actualizado 09-nov. Main: publicaciones 62 (24-nov), rotación 39 (21-nov), temas del día 28-oct, estilos usados 21-nov, horarios actualizado 23-nov. El desfase de main no está incorporado en feature.
- La rotación de feature conserva MAX_POR_DIA=5. El plan main del 29-nov tiene seis slots YouTube y Narval añade un séptimo paquete fuera del plan. No se modifica el cupo ni se valida la parrilla main desde feature.
- docs/ESTILOS_VISUALES.md declara 50 estilos y señala scripts/estilos.json como fuente canónica, pero scripts/estilos.json no existe en feature. data/tendencias_estilos.json (31-oct) es ponderación de tendencias, no reemplaza el catálogo. templates/storyboard_vertical.template.json referencia el JSON ausente; el template legacy storyboard.template.json todavía contiene asset_filename/asset_type, mientras el vertical no.
- docs/FLUJO_EXTERNO y guías antiguas conservan referencias de 3 cápsulas/día, ventanas previas y paquetes con frames; el Plan Maestro/contrato vigente exige 5 máximo, storyboard-only, sin medios previos. Se conserva el conflicto documental; no se reescriben contratos en esta auditoría.
- El radar 29-nov conserva cinco candidatos activos, tres reservas nuevas y North Pacific como reserva rotacional. El Yukón sigue prioritario para un slot futuro; no hay slot autorizado disponible. El Narval de main no aparece como selección del radar de feature.

### Pull requests abiertos revisados

- #3 (draft), feature/capcot-video-discovery-continuity -> main: paquete grande de continuidad, data, scripts y workflow; no merged. El workflow mantiene selector plano y el procesador permite --fecha manual. No se trata como integrado.
- #14, chatgpt/quasar-audit-fixes-20261115 -> main, OPEN/NOT MERGED: añade asset_filename a ocho escenas, conserva narrative_qa FAIL/82 y no acredita --check-doi. No apto para promoción.
- #15, fix/capcot-map-coordinate-types-20261122 -> feature, OPEN/NOT MERGED: modifica validador de coordenadas y pruebas; no ejecutado ni integrado.
- #13, trabajador/11 -> main, OPEN: añade auditoría narrativa de Cuásares; no modifica el storyboard.
- #6, fix/supervisor-guardia-20261113 -> feature, OPEN; #4, fix/robot-frame-location-20261113 -> feature, OPEN.
- #7, #8 y #9 son actualizaciones Dependabot de checkout, setup-python y CodeQL hacia main; siguen abiertas. Ningún PR se integró en esta auditoría.

### Actions y ejecución local

- Trabajador de cola run #44, ID 46286211644, main, 2026-11-29T16:50:09Z, success; log: “[trabajador] sin trabajo en cola.” No procesó Narval.
- Semgrep run #404, ID 46285353111, main, 2026-11-29T16:40:41Z, failure; resumen: 40 hallazgos bloqueantes; error final literal: “Process completed with exit code 1.”
- Kuroshio run #28, ID 46192756148, job 141127085460, 2026-11-28T21:40:12Z, commit 589b00a1446cf148e117d9e2481a2e3603e3f088; comando exacto python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json; resultado literal OK. No incluyó --check-doi ni suite de tests. Los blobs de storyboard, validador y workflow siguen iguales en HEAD; el run acredita estructura de Kuroshio, no Crossref. Se actualizó ESTADO_EJECUCION.md en feature; el bloqueo DOI y BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION permanecen.
- Clon local intentado; error literal: fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com. No se ejecutó validador local. Revisión estática únicamente para los demás proyectos.
- No se encontraron cambios oficiales nuevos de APIs que justificaran revisión adicional; no se modificaron integraciones.

### Resultado y límites del run

No se creó storyboard, no se promovió entrada, no se movió ningún bloqueado, no se disparó workflow ni webhook, no se creó/alteró cola/estado, no se modificó data/*.json ni main, no se generaron medios ni se consumieron créditos. Únicas escrituras: actualización mecánica de ESTADO_EJECUCION.md de Kuroshio para registrar el run #28 y este control de auditoría.


## Revalidación 2026-11-29 16:24 CDMX — run 3

### Corrección de inventario

- La afirmación anterior de que `scripts/estilos.json` no existe en feature es incorrecta para el HEAD actual. El archivo existe, su JSON parsea y contiene **50 estilos** (blob `9eb6bcdc31c5dedb4df37f3904a5f4b432f38ade`). `docs/ESTILOS_VISUALES.md` lo identifica correctamente como fuente canónica y también declara 50 estilos. Se corrige la conclusión anterior; no se modifica el catálogo ni `data/*.json`.
- HEAD de feature al corte: `68c19f49d31d21af3e308e90128aca6fae8606f4`. PR #3 continúa DRAFT/OPEN y no mergeable. El diff contiene 733 archivos, incluidos 13 `data/*.json`; no se integra ni se altera su contenido. CodeQL del HEAD actual: run 46314914976, jobs Analyze (python) y Analyze (actions), ambos SUCCESS; esto no equivale a ejecutar pytest ni a validar storyboards.

### Plan semanal de main — lectura de solo lectura

Fuente: `main:planes/2026-11-29_semana.md`, blob `d444865f523df176d670f13e7a3705635338ba1b`.

- YouTube 29-nov: 6 slots (00:30, 01:30, 07:00, 10:00, 12:00, 18:00), uno por encima del límite duro de 5.
- 30-nov: 5 slots (00:30, 01:30, 07:00, 12:00, 18:00). El borrador Líquenes/Cereales a 17:00 sería un sexto slot: **CONFLICTO_DE_CAPACIDAD_DIARIA**, aunque no coincida exactamente con otra hora.
- 01-dic: 4 slots existentes; Diversidad/Resiliencia a 17:00 sería el quinto, pero su QA narrativo actual es FAIL/78.
- 02-dic: 4 slots existentes; Minería/PM2.5 a 07:00 colisiona exactamente con Odín a 07:00 y tiene QA FAIL/78.
- 03, 04 y 05-dic: 2 slots YouTube cada día en la parrilla leída.

La brecha de automatización sigue confirmada: `registro_editorial.py` no lee `planes/*.md` ni reconcilia main; `rotacion.exigir_cupo()` cuenta la vista local de `registros_dia()`. Por ello, el cupo de main no queda aplicado automáticamente al generar propuestas desde feature. Este control lo detecta manualmente; no se cambió código ni calendario.

### Lectura de vuelta de los cuatro borradores próximos

| Proyecto | Fecha/slot | QA narrativo | Palabras / escenas / duración total | DOI | Decisión |
|---|---|---:|---:|---|---|
| Líquenes y cereales | 30-nov 17:00 | PASS/93 (27-nov, no repetido) | 199 / 8 / 84 s | 10.1038/s41586-026-11151-w, Crossref + resolvedor declarados verificados | No promover: sexto slot diario y validador estructural real no ejecutado |
| Rapaces y clima | 30-nov 07:00 | FAIL/82 | 182 / 8 / 84 s | 10.3389/fevo.2026.1922294; no se revalidó resolver en este corte | No promover: conflicto exacto con Tiresias y flag de giro no explicado |
| Diversidad forestal | 01-dic 17:00 | FAIL/78 | 196 / 8 / 84 s | No hay DOI en `trend_source` del storyboard leído | No promover: flags de giro no explicado y stakes insuficientes |
| Minería y PM2.5 | 02-dic 07:00 | FAIL/78 | 188 / 8 / 84 s | 10.1038/s41598-026-81164-y, Crossref + resolvedor declarados verificados | No promover: conflicto exacto con Odín y flag de giro no explicado |

En los cuatro proyectos se releyeron `approved_assets=[]`, `export.render_status=NOT_GENERATED` y `publicacion.status=PENDIENTE_DECISION_GROK`. Para cada ID, `cola/estado/<id>.json`, `salidas/<id>/` y `cola/bloqueados/<id>/` devolvieron 404. Se registra **RECEPCION_GROK_NO_CONFIRMADA**; no hay salida ni bloqueo previo visible en esas rutas. No se creó cola, no se movió ningún archivo y no se disparó workflow/webhook.

### Límite de esta revalidación

No se modificaron `main`, `data/*.json`, storyboards, cola, estados Grok, salidas, programación, workflows, secretos ni medios. Única escritura de este corte: este addendum de control en feature.


### Reconciliación de radar posterior — run 3

- El radar recibió después de este control un candidato adicional como reserva: “Differential active adhesion and a capillary instability drive global eversion and dissemination of bacterial colonies”, *Nature Physics*, 27-nov-2026, DOI 10.1038/s41567-026-03530-x.
- Estado honesto: página primaria identificada, pero Crossref y resolvedor DOI no fueron accesibles en esta pasada; `PENDING_CROSSREF_RESOLVER`. No desplaza los cinco candidatos activos ni autoriza storyboard.
- Commit de radar: `346d00a31d4689503aa5b83acfe504e5c6e21fda`; lectura de vuelta confirmada.


### Verificación de identidad de auditoría narrativa — run 3

Los cuatro storyboards registran `review_basis=lectura_en_frio_solo_narracion`, `reviewer_role=auditor_capcot_independiente`, `reviewer_model=GPT-6` y los siete checks explícitos. Las tres revisiones FAIL conservan sus flags originales. Líquenes conserva el PASS/93 ya registrado y no se repitió la evaluación porque la narración no cambió.

**Límite de verificación:** ninguno de los cuatro storyboards registra la identidad/modelo del redactor. Por ello, aunque hay una pasada posterior documentada, no puede certificarse con estos artefactos que GPT-6 fuera distinto del redactor, requisito de independencia intermodelo citado en el issue #11. Se conserva el resultado QA histórico sin falsificar ni recalcularlo; la independencia intermodelo queda `NO_VERIFICADA` y no se usa ese PASS como autorización suficiente para promoción.


### CI y workflows revalidados — run 3

- `validar-kuroshio`: run 46314590907, SUCCESS, 29-nov 15:52 CDMX. El log ejecutó `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json` **sin `--check-doi`**. Es una validación estructural de Kuroshio, no acredita DOI y no valida los cuatro borradores de 30-nov a 02-dic.
- `semgrep` en **main**: run 46285353111, FAILURE, commit `df44eb3d`. El escaneo terminó técnicamente, pero devolvió **40 findings (40 blocking)** en 1,580 archivos con 361 reglas y exit code 1. El endpoint de alertas/SARIF no fue accesible por la conexión de lectura; no se atribuye una causa por archivo ni se modificó main.
- En la primera página de 100 Actions recientes no aparece un run de `capcot-grok-dispatch.yml` ni de `capcot-descubrimiento.yml`. No se disparó ningún workflow ni webhook en esta ejecución.


## 11. Integración de política horaria y parrilla de main — 29-nov

**Corrección ejecutada en feature:** `scripts/registro_editorial.py` consulta por GitHub Contents API, en solo lectura, `main:data/horarios.json` y `main:planes/<domingo>_semana.md`. La respuesta conserva el blob SHA de cada fuente. Si la política o la parrilla no se pueden leer, el asignador falla cerrado; no usa la copia local antigua como sustituto.

- `registros_dia()` incorpora los slots de YouTube del plan principal, además de la memoria local.
- `ocupacion_slots()` muestra los slots de main y detecta conflictos entre ramas por fecha+hora.
- `rotacion.exigir_cupo()` cuenta las publicaciones de la parrilla principal antes de aceptar otra cápsula; el origen del plan se clasifica como desconocido y se aplica conservadoramente a los topes por origen.
- `rotacion.hora_publicacion()` usa únicamente ventanas activas de main. Las ventanas de prueba no son asignables; `23:30` sigue reservado al dato del día y no se asigna como ventana variable.
- Los defaults de fecha en registro editorial, rotación y orquestador diario se calculan con `America/Mexico_City`, no con la fecha UTC del runner; se agregó una prueba del cruce 02:17Z → 20:17 CDMX del día anterior.
- Se agregaron pruebas para política remota, ausencia de fallback obsoleto, lectura de la columna YouTube, conflictos entre ramas, ventanas activas y cupo diario.

**Límite de verificación:** el intento de clonación local devolvió `Could not resolve host: github.com`. La edición se hizo mediante el conector GitHub y se verificará por lectura de vuelta. No se disparó ningún workflow manualmente; la revisión automática de PR, si se activa, no sustituye la ejecución de la suite unitaria. Las pruebas nuevas quedan **AGREGADAS / PENDIENTES DE EJECUCIÓN** hasta disponer de un runner verificable.


### Reconciliación ampliada de main

La lectura remota ya no se limita a la parrilla semanal: también inspecciona el árbol de main para proyectos, cola/entrada, cola/bloqueados y salidas con prefijo de fecha; consulta data/publicaciones.json y data/rotacion.json. Los paquetes con publish_at, video_id, montaje o programación quedan como PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. Las entradas de cola y bloqueados se conservan como fuentes separadas. Si el árbol o una fuente requerida no se puede leer, el calendario queda INCOMPLETO y el asignador no autoriza nuevos slots.

Pruebas agregadas para programacion.json de proyecto, entrada plana de cola e historial de publicaciones. Pendiente ejecución de la suite unitaria; CodeQL es análisis estático y no sustituye esas pruebas.
