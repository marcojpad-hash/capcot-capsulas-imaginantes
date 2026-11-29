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
