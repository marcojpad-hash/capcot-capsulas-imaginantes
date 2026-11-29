# Radar CAPCOT — 28 de noviembre de 2026

**Serie:** Datos y ociosidades  
**Ventana revisada:** slot 23:30 CDMX  
**Estado actual:** storyboard textual en `proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json` (7 escenas, 229 palabras, 84 s); QA PASS/90 y fuentes registradas como `VERIFICADO_CROSSREF` / `VERIFICADO_RESOLVEDOR`. **NOT_DISPATCHABLE** por conflicto con la reserva y producción preexistente de Tama en main; además, el validador estructural real no se ejecutó y el estado Grok devuelve 404.

## Recuperación de tendencias

Los RSS científicos de scripts/tendencias.py y Google Trends RSS México fallaron en el lector de esta ejecución. El respaldo HTML oficial de Google Trends sí mostró 254 tendencias; “agujero de la capa de ozono” apareció con 2K+ búsquedas y actividad de hace 13 h. Es una señal secundaria, no evidencia científica. La fuente ESA asociada está fechada 26-nov sin hora verificable; no se puede garantizar que siga dentro de 48 h para el slot 28-nov 23:30, por lo que no se selecciona.

## Candidatos recientes

### 1. Diversidad de árboles y resiliencia forestal

- **Observación:** Nature Ecology & Evolution muestra un artículo primario publicado el 27-nov-2026, “Tree species diversity shapes forest resilience across current and future climates”.
- **Identificador:** DOI 10.1038/s41559-026-03254-4.
- **Fuente:** https://www.nature.com/articles/s41559-026-03254-4
- **Estado:** PENDING_SOURCE. El registro editorial y la fecha son visibles, pero el PDF de Springer devolvió Internal Error en este entorno; no se extrajeron métodos, claims ni coordenadas de parcelas.
- **Decisión:** no storyboard hasta leer el artículo y confirmar datos espaciales; además, revisar similitud con el candidato de biodiversidad/agricultura del radar anterior.

### 2. Cohesión cromosómica en óvulos envejecidos

- **Observación:** una noticia de Nature identifica un artículo primario de Science publicado el 26-nov-2026 sobre un sistema de cohesión diseñado para reducir errores en óvulos mamíferos envejecidos.
- **Identificador:** DOI 10.1126/science.aei5852.
- **Fuente primaria:** https://www.science.org/doi/10.1126/science.aei5852
- **Estado:** PENDING_SOURCE. La página primaria de Science devolvió 403; la noticia secundaria no sustituye la lectura del paper. No se adoptan cifras ni resultados de la noticia como claims.
- **Decisión:** candidato de tema distinto, pero sin fuente primaria leída ni coordenada contextual válida; no storyboard.

### 3. Estados conformacionales de OXA-48

- **Observación:** Nature Communications lista un artículo primario publicado el 27-nov-2026 sobre subestados conformacionales de una beta-lactamasa OXA-48.
- **Identificador:** DOI 10.1038/s41467-026-78841-x.
- **Fuente:** https://www.nature.com/articles/s41467-026-78841-x
- **Estado:** NO_DUPLICAR. La línea temática de enzimas bacterianas/antimicrobianos se solapa con PAV1 y el proyecto Bacterias de la rotación activa.
- **Decisión:** conservar como candidato observado, no ocupar un slot con un tema redundante.

### 4. Partículas de desgaste de neumáticos oscurecen la criosfera

- **Observación:** artículo primario de Nature Climate Change publicado el 27-nov-2026. El texto indexado de la página de Nature expone el resumen, las figuras globales 1–3 y la disponibilidad de datos. El estudio combina mediciones ópticas de partículas individuales, cálculos de transferencia radiativa en nieve y simulaciones globales del sistema terrestre.
- **Resultados reportados:** a 550 nm, las partículas absorben aproximadamente la mitad de la radiación por unidad de masa que el carbono negro; el modelo estima 1.22 ± 0.91 ng/g de concentración media anual en la criosfera, reducción de albedo de 0.16 ± 0.12%, forzamiento radiativo de 0.015 ± 0.012 W/m² (~17.4% del carbono negro) y aceleración de fusión de 0.19 ± 0.14 mm de equivalente de agua por día.
- **Identificador:** DOI 10.1038/s41558-026-02800-z.
- **Datos primarios:** Zenodo, registro 23299235, publicado 11-oct-2026; contiene source data de figuras 1–3, tablas y código. URL del registro accesible: https://zenodo.org/records/23299235.
- **Frescura:** publicado 27-nov-2026; para el slot 28-nov 23:30, la edad máxima compatible con la fecha editorial es 47.5 h.
- **DOI/Crossref:** SRC-001 figura `VERIFICADO_CROSSREF` en el storyboard vigente (commit `329fd501c48d3ac61f681212701fa6c50d209f0c`); SRC-002 figura `VERIFICADO_RESOLVEDOR`. No se ejecutó de nuevo `scripts/validar_storyboard.py --check-doi` en este corte.
- **Mapa:** las figuras 2–3 presentan distribución global modelada de emisiones, transporte, depósito y efectos en la criosfera. Se usa únicamente la extensión cartográfica global [-90,-180,90,180], sin pines ni puntos de muestreo inventados.
- **Estado:** borrador textual existente en proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json; QA narrativo PASS/90 y fuentes con estados verificados en el JSON. No apto para handoff: el validador estructural real no se ejecutó y el mismo slot está reservado en main por Tama con render preexistente.
- **Decisión:** desarrollar solo el borrador en proyectos; no crear cola, medios ni handoff.

## Separación de evidencia

- **Observación:** fechas, títulos, DOI y accesibilidad indicados arriba proceden de registros editoriales o del PDF primario cuando se especifica.
- **Cálculo:** el paper de Denisovan fechado el 25-nov queda fuera de la ventana de 48 horas para el slot del 28-nov 23:30; el horario exacto de publicación no está disponible, por lo que no se presume elegibilidad.
- **Inferencia:** la diversidad de temas no basta para seleccionar un candidato; la falta de texto primario, coordenadas o DOI verificado impide cerrar las compuertas.
- **Recomendación:** no crear otro storyboard ni cola. Llantas ocupa el slot 28-nov 23:30 en esta rama y main también lo reserva para Tama; resolver el conflicto corresponde al operador del calendario, no al investigador. No redispatchar ninguna de las dos piezas.

## Estado de producción — lectura de vuelta 28-nov-2026 06:03 CDMX

- Storyboard textual: 1, `proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json`; 7 escenas, 229 palabras, 78 s de escenas + 6 s de cortinilla = 84 s.
- QA narrativo: PASS/90 válido; la narración no cambió desde esa revisión.
- DOI `10.1038/s41558-026-02800-z`: `VERIFICADO_CROSSREF`; Zenodo `10.5281/zenodo.23299235`: `VERIFICADO_RESOLVEDOR`.
- `approved_assets=[]`; `export.render_status=NOT_GENERATED`; no se generaron medios, frames, imágenes, voz, audio, video, renders ni placeholders.
- `publicacion.status=PENDIENTE_DECISION_GROK`; sin JSON plano en `cola/entrada/`, sin estado Grok individual y sin promoción. El validador estructural real sigue pendiente.


## Actualización de candidatos — 27-nov-2026 22:37 CDMX

### 5. Primer genoma cromosómico de un tucán

- **Observación primaria:** Scientific Data publicó el 27-nov-2026 un Data Descriptor con el primer ensamblaje de referencia a nivel cromosómico para la familia Ramphastidae. El ensamblaje mide 1.467 Gb; contiene 266 scaffolds, de los cuales 57 son de escala cromosómica (55 autosomas y cromosomas sexuales Z/W). El análisis citogenético confirma 2n=112; BUSCO recupera 99.5% de genes completos. Se anotaron 19,606 genes, incluidos 17,193 codificantes.
- **Fuente primaria:** https://www.nature.com/articles/s41597-026-08658-2
- **DOI:** 10.1038/s41597-026-08658-2.
- **Frescura:** publicado el 27-nov; para el slot 28-nov 23:30, la edad máxima compatible con la fecha editorial es 47.5 h. La hora exacta de publicación no está indicada.
- **Mapa:** el paper informa ocho individuos cautivos y selecciona RT01 para el ensamblaje, pero el texto recuperable no asigna RT01 a una institución ni aporta coordenadas de origen. Los agradecimientos nombran tres zoológicos, sin vincular cada muestra con uno. La Tabla 1 no pudo recuperarse desde la página directa; no se asignan coordenadas ni se usa el rango continental como sustituto del origen de las muestras.
- **DOI/Crossref:** PENDING_CROSSREF. El artículo primario aparece indexado con DOI y fecha; la apertura directa de api.crossref.org/doi.org devolvió Internal Error o no completó la redirección en este entorno.
- **Estado:** candidato observado, no seleccionado; PENDING_MAP + PENDING_CROSSREF.
- **Decisión:** no crear storyboard. Sin asignación verificable de muestra a lugar no existe mapa de investigación defendible, y la compuerta DOI sigue pendiente.

## Reintento de tendencias — 27-nov-2026 22:37 CDMX

- Google Trends HTML oficial para México abrió en ventana de 24 h y mostró 181 tendencias (25 visibles en la página). Las primeras posiciones fueron clima, deportes, entretenimiento, actualidad y búsquedas generales; no apareció una señal científica/natural admisible. No se convirtió popularidad de búsqueda en evidencia científica.
- Google Trends RSS México siguió sin ser accesible mediante el lector. El reintento directo de Nature RSS devolvió literalmente: Failed to fetch https://www.nature.com/nature.rss: (400) Unsupported content-type: application/rss+xml. Los errores previos de los demás feeds permanecen detallados en 2026-11-27_RADAR_CAPCOT.md; no se afirma que los servidores RSS estén caídos globalmente.
- **Recomendación:** mantener libre el slot 28-nov 23:30. Cinco candidatos observados no equivalen a un candidato autorizado; ninguno supera simultáneamente fuente primaria utilizable, mapa sustentado y DOI/Crossref. No storyboard, cola, medios ni programación.


## Verificación complementaria — 27-nov-2026, cierre del día

- La indexación del artículo primario de Scientific Data permitió recuperar más texto de métodos que en el corte anterior. El artículo describe ocho individuos cautivos de Ramphastos toco: RT01 (hembra adulta) se eligió para el ensamblaje; RT02 se usó para tejidos y citogenética; RT03–RT08 aportaron sangre para lecturas cortas. La fuente primaria también confirma que RT01 fue la muestra usada para ONT y Hi-C.
- Los agradecimientos nombran Animalia Park, Bauru Municipal Zoo y Zoo das Aves, pero el texto recuperado no asigna RT01/RT02/RT03–RT08 a una institución concreta. La tabla 1 —que contiene la metadata de especímenes— no quedó accesible. Por tanto, sigue sin existir una coordenada defendible para la muestra del ensamblaje; no se sustituye por una coordenada de zoológico ni por el rango continental de la especie.
- Acceso directo a Nature: Failed to fetch https://www.nature.com/articles/s41597-026-08658-2: (500) Redirected to https://idp.nature.com/authorize?response_type=cookie&client_id=grover&redirect_uri=https://www.nature.com/articles/s41597-026-08658-2 which is not accessible via this tool.
- Crossref REST: URL https://api.crossref.org/works/10.1038%2Fs41597-026-08658-2 is not accessible via this tool. El DOI aparece en la ficha editorial primaria, pero esto no equivale a verificación Crossref.
- Estado sin cambio: PENDING_MAP + PENDING_CROSSREF. El candidato sigue observado, no seleccionado. El slot 2026-11-28 23:30 continúa libre según el último cruce de ocupación; el commit más reciente de main (ec466b5e08bf2d0668a9535fb3ed7fe65c64bda9) solo cambió data/endscreens_rotacion.json, sin modificar proyectos, cola, publicaciones ni programación.
- Decisión: no storyboard, no handoff, no medios. La falta de asignación muestra→institución y de verificación Crossref mantiene cerradas las compuertas.


## Reintento RSS y Trends — 27-nov-2026, cierre del día

- Se inspeccionó scripts/tendencias.py y se intentó abrir cada URL FEEDS_CIENCIA y el RSS de Google Trends México. Errores literales del lector web:
- ScienceDaily ciencia, salud y espacio: HTTP 400, Unsupported content-type: application/xml.
- Phys.org: HTTP 400, Unsupported content-type: text/xml.
- NASA: HTTP 400, Unsupported content-type: application/rss+xml.
- ESA: HTTP 404, Not Found.
- Nature: HTTP 400, Unsupported content-type: application/rss+xml.
- EurekAlert: URL no accesible mediante esta herramienta.
- SINC: URL no accesible mediante esta herramienta.
- UNAM Global: HTTP 400, Unsupported content-type: application/rss+xml.
- Google Trends RSS (geo=MX): URL no accesible mediante esta herramienta.
- Respaldo oficial: https://trends.google.com/trending?hl=es-MX; el índice devolvió 254 tendencias y “agujero de la capa de ozono” con 2K+ búsquedas, activo desde hace 13 h. La tendencia no acredita la hora de publicación de la nota ESA del 26-nov.
- La ejecución local de scripts/tendencias.py no pudo realizarse porque el intento de sparse clone falló: Could not resolve host: github.com. No se atribuye una corrida del script.

## Backlog fuera de la ventana del slot

- Dos grupos humanos arcaicos en el sur de China, DOI 10.1038/s41586-026-11341-6, publicado 25-nov-2026. Se conserva como backlog, no como candidato del slot 28-nov 23:30: no puede acreditarse frescura ≤48 h; Crossref sigue pendiente y las coordenadas de la figura son aproximadas, no GPS de las cuevas.

## Revalidación final del slot 28-nov-2026 23:30

- La programación/main sigue sin ocupar ese slot; el último commit de main revisado solo cambió data/endscreens_rotacion.json.
- Borrador textual creado: 2026-11-28_llantas-hielo-albedo/storyboard.json. Siete escenas, 225 palabras de narración, 78 s de escenas + 6 s de cortinilla = 84 s; estilo stencil_banksy, sin assets.
- Estado: BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION. DOI del artículo PENDING_CROSSREF; validador estructural real no ejecutado por fallo DNS; narrative_qa ausente por separación de funciones. No se creó cola ni se disparó workflow.
- Storyboard commit verificado: fea121c6ef2412f4385ef92f83cdb796c55ce9c6; lectura de vuelta confirma 7 escenas, 225 palabras, 84 s totales, approved_assets=[], render NOT_GENERATED y ausencia de narrative_qa.


## Verificación de handoff del borrador 2026-11-28_llantas-hielo-albedo

- cola/estado/2026-11-28_llantas-hielo-albedo.json: HTTP 404 (GitHub Contents API, NOT_FOUND). Estado operativo registrado: RECEPCION_GROK_NO_CONFIRMADA. No se creó ni editó estado Grok.
- Clasificación: NOT_DISPATCHABLE. Evidencia: el único archivo del proyecto está en proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json; cola/entrada contiene .gitkeep y el directorio anidado 2026-11-09_dato-robot-ensambla-orbita, sin archivo plano 2026-11-28_llantas-hielo-albedo.json. El workflow solo selecciona JSON planos de primer nivel.
- cola/bloqueados no contiene este project_id; salidas no contiene este project_id; el directorio publicaciones/ devuelve 404 y data/publicaciones.json en main no contiene el proyecto. No hay procesamiento/publicación previa detectada para este borrador.
- No hay medios referenciados: approved_assets=[] y export.render_status=NOT_GENERATED; MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO no aplica porque no se declara ningún medio.
- No se promueve ni se crea cola/entrada. El borrador queda exclusivamente en proyectos hasta resolver DOI, validador estructural y QA narrativo independiente.


## Actions automáticas — CodeQL no sustituye las compuertas editoriales

- El análisis CodeQL automático del commit del storyboard terminó SUCCESS (run 46115595793; jobs Analyze actions/python). Los runs 46115611009 y 46115666229 de commits posteriores de documentación seguían in_progress al último chequeo.
- CodeQL no ejecuta validar_storyboard.py ni --check-doi; el estado del borrador no cambia. No hubo dispatch Grok ni handoff.

## Actualización de auditoría — 2026-11-28

- Google Trends HTML oficial (México, últimas 24 h): 254 tendencias indexadas; «agujero de la capa de ozono» aparece con 2K+ búsquedas y actividad reciente. La mayoría del listado está dominada por deportes, clima y consultas generales; no se incorpora otro tema sin fuente científica primaria reciente. <https://trends.google.com/trending?geo=MX&hl=es>
- Los endpoints RSS se intentaron consultar desde el lector web, pero este no procesa sus respuestas XML: ScienceDaily devolvió 400 Unsupported content-type: application/xml; Phys.org 400 text/xml; NASA, Nature y UNAM 400 application/rss+xml; ESA 404; Google Trends RSS, EurekAlert y SINC no fueron accesibles mediante esta herramienta. Esto no demuestra por sí solo que urllib/feedparser falle. La ejecución local de tendencias.py no se realizó: curl a raw.githubusercontent.com devolvió «Could not resolve host: raw.githubusercontent.com».
- El registro Zenodo 23299235 está accesible y expone el DOI 10.5281/zenodo.23299235. El artículo primario de Nature Climate Change aparece indexado con DOI 10.1038/s41558-026-02800-z y publicación del 27-nov-2026; Crossref API y doi.org no fueron accesibles en esta ejecución, por lo que SRC-001 continúa PENDING_CROSSREF. No se declara verificación DOI.
- Revisión narrativa independiente posterior, leyendo solo la narración concatenada: PASS, score 90/100, siete checks true, critical_flags vacías. El registro quedó en narrative_qa; la narración y sus claims no se modificaron.
- Inspección estructural estática: 225 palabras, 7 escenas, 78 s de escenas + 6 s de cortinilla = 84 s; voz, prompt_base, mapa con bounds globales, capa de dato, fuentes por escena, ambiente/SFX, approved_assets=[] y export NOT_GENERATED presentes; no se encontraron rutas ni nombres de assets. Esto NO sustituye ejecutar scripts/validar_storyboard.py.
- El workflow de validación disponible ejecutó solo el proyecto Kuroshio (run 46078959750) y no incluye --check-doi; no valida este storyboard. El validador real para llantas y la compuerta Crossref quedan pendientes.
- El slot 2026-11-28 23:30 no está libre en main: `proyectos/2026-11-23_animal-tama/metadata.json` reserva ese hueco y `render.log` registra producción de 85.11 s. El borrador sigue en proyectos; cola/estado devuelve 404, no existe entrada plana y no se crea handoff. Clasificación: NOT_DISPATCHABLE.
- Estado final del borrador: QA narrativo PASS; estructura formal y DOI todavía no verificados por sus compuertas independientes; sin promoción, sin medios y sin publicación.



## Verificación DOI independiente — 2026-11-28 04:11 CDMX

- **SRC-001 — artículo primario:** `VERIFICADO_CROSSREF`. La consulta REST de Crossref a `https://api.crossref.org/works/10.1038/s41558-026-02800-z` devolvió `status=ok`, tipo `journal-article`, título coincidente y `published-online=2026-11-27`; el DOI y el editor Springer Nature coinciden con la ficha.
- **SRC-002 — dataset:** `VERIFICADO_RESOLVEDOR`. `https://doi.org/10.5281/zenodo.23299235` resolvió al registro Zenodo 23299235, publicado el 11-oct-2026. La consulta de metadatos Crossref para este DOI no devolvió un registro utilizable en esta comprobación; por eso se conserva el nivel de verificación por resolvedor, no Crossref.
- Se actualizaron únicamente los campos `verification_status` de ambas fuentes en el storyboard. Narración, claims, cifras y QA no cambiaron.
- La inspección estática que replica las comprobaciones estructurales del validador encontró cero errores: 225 palabras según la expresión del script, 7 escenas, 78 s de escenas + 6 s de cortinilla = 84 s, cuatro arcos, voz, prompt_base, mapa con bounds válidos, capa de dato, source_ids, assets vacíos y render NOT_GENERATED. **No equivale a ejecutar** `scripts/validar_storyboard.py`; esa ejecución sigue pendiente por fallo DNS del entorno local.
- La verificación DOI independiente ya está resuelta; la compuerta estructural real sigue pendiente. No se promueve el paquete ni se crea entrada de cola.


## Revalidación RSS, tendencias y Crossref — 2026-11-28 04:11 CDMX

### Cinco candidatos recientes: DOI verificados

Las cinco referencias primarias del radar quedaron contrastadas contra Crossref REST. Los metadatos devueltos coinciden con DOI y título; las fechas primarias se encuentran entre el 26 y el 27 de noviembre:

1. **Bosques y resiliencia:** `10.1038/s41559-026-03254-4`, `published-online=2026-11-27`, Nature Ecology & Evolution. Artículo primario accesible; 0.7 millones de parcelas, asociación positiva en 51.5% de bosques y negativa en 48.5%. La relación no es universal; conservar la diferencia entre asociación observada y proyección de escenarios.
2. **Cohesión cromosómica en óvulos envejecidos:** `10.1126/science.aei5852`, `published-print=2026-11-26`, Science. Artículo primario accesible; el sistema artificial reduce PSSC en óvulos de ratón envejecidos y se adaptó como prueba de principio a cromosomas humanos. No presentarlo como tratamiento clínico.
3. **Evolución funcional de OXA-48:** `10.1038/s41467-026-78841-x`, `published-online=2026-11-27`, Nature Communications. Artículo primario accesible; el resultado central es un intercambio funcional entre subestados catalíticos. Mantener pendiente la decisión editorial por proximidad temática con cápsulas antimicrobianas previas.
4. **Partículas de llantas y criósfera:** `10.1038/s41558-026-02800-z`, `published-online=2026-11-27`, Nature Climate Change. DOI Crossref verificado; dataset `10.5281/zenodo.23299235` verificado por resolvedor a Zenodo. Es el candidato desarrollado para 28-nov 23:30.
5. **Genoma del tucán toco:** `10.1038/s41597-026-08658-2`, `published-online=2026-11-27`, Scientific Data. Artículo primario accesible; ensamblaje cromosómico de 1.47 Gb, 57 scaffolds cromosómicos y BUSCO 99.5%. Sigue `PENDING_MAP`: la ficha no vincula de forma inequívoca el individuo usado para el ensamblaje con una procedencia cartografiable.

La verificación DOI no sustituye la lectura completa de métodos ni resuelve las compuertas editoriales o cartográficas pendientes.

### Reintento de feeds y descarte de falsos recientes

- Consulta alternativa de RSS mediante Exa: ScienceDaily ciencia/salud/espacio, Phys.org, NASA y UNAM Global devolvieron contenido. UNAM Global no aportó un ítem reciente; el feed visible estaba desactualizado.
- Errores exactos de la alternativa: Nature RSS `CRAWL_UNEXPECTED_CONTENT_TYPE`; ESA RSS `CRAWL_NOT_FOUND`; EurekAlert RSS `CRAWL_NOT_FOUND`; SINC RSS `CRAWL_NOT_FOUND`; Google Trends RSS `CRAWL_UNEXPECTED_CONTENT_TYPE`.
- El script `scripts/tendencias.py` no se ejecutó en este entorno: la alternativa local de red falló con `Temporary failure in name resolution`. No se atribuye a ese script el resultado de Exa.
- Tres titulares recientes resultaron ser reanuncios de trabajos primarios antiguos: narval (`10.1038/s41467-026-75689-z`, artículo primario publicado 18-ago-2026), PVC a lubricante (`10.1038/s41586-026-10867-z`, artículo primario publicado 05-ago-2026) y jet de 3C 279 (`10.1051/0004-6361/202660360`, publicado en septiembre de 2026). No califican como investigación nueva para el dato del día.
- El artículo de tiempo de pantalla se publicó el 26-nov y queda fuera de la ventana de 48 h para 28-nov 23:30; el prototipo smartJAN se apoya en un artículo de 2025; el cometa de Euclid se publicó el 25-nov y también queda fuera de esa ventana.
- Respaldo oficial de Google Trends HTML, México, últimas 24 h: 173 tendencias; la primera página no mostró una tendencia científica. `epicentro temblor hoy` apareció con 5 mil+ búsquedas y 13 h, pero no se usó como afirmación científica ni como noticia de sismo sin fuente oficial.

No se abrió un nuevo storyboard: el slot de 28-nov 23:30 ya está ocupado por el borrador de llantas y los slots de 29-nov y 30-nov se encontraron reservados en main o fuera de rotación preferente.


## Estado vigente — 2026-11-28 04:11 CDMX

- Cinco candidatos del radar con DOI Crossref verificado; el candidato de llantas está desarrollado en `proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json` con narrative_qa PASS90 y SRC-001/SRC-002 verificados por Crossref/resolvedor.
- La compuerta estructural Python real sigue pendiente. El espejo estático no la sustituye.
- El respaldo HTML oficial de Google Trends más reciente mostró 173 tendencias sin señal científica en la primera página; el snapshot anterior de 254 tendencias queda como histórico.
- Los titulares recientes de narval, PVC y EHT son reanuncios de papers primarios de agosto/septiembre; no son candidatos nuevos de 48 h. Los demás feeds fallidos y la no ejecución local de `scripts/tendencias.py` están documentados más abajo.
- No se crea un segundo storyboard: el 28-nov 23:30 ya está reservado por Llantas; 29-nov tiene slots ocupados en main y 30-nov 23:30 está reservado por Cher Ami.


## Radar complementario — candidatos publicados el 28-nov para ventanas posteriores

Corte de investigación: 2026-11-28 04:40 CDMX. Los cinco registros siguientes son artículos primarios con DOI contrastado contra Crossref REST. Se separa el dato observado de la interpretación y de los requisitos pendientes para un storyboard.

1. **Elefantes africanos juveniles huérfanos — SELECCIONADO COMO BORRADOR PARA 2026-12-01 07:00.** Oduor et al., *Scientific Reports*, first online 28-nov-2026, DOI [10.1038/s41598-026-81354-8](https://doi.org/10.1038/s41598-026-81354-8). El estudio compara metabolitos fecales de glucocorticoides y triyodotironina tres años después de la liberación gradual; las concentraciones entre huérfanos y controles fueron comparables, mientras que vínculos sociales más fuertes se asociaron con menor fGCM y mayor fT3. **Límite:** early access, una conservancy y asociaciones observacionales; no prueba causalidad. Sitio geográfico respaldado por SRC-002. [Fuente primaria](https://www.nature.com/articles/s41598-026-81354-8).

2. **Haloxylon ammodendron en el desierto de Badain Jaran.** *Scientific Reports*, 28-nov-2026, DOI [10.1038/s41598-026-82098-1](https://doi.org/10.1038/s41598-026-82098-1). Tres censos (2015, 2020 y 2025) describen cambios en diámetro basal y estructura de tamaños; la frecuencia estandarizada cae marcadamente entre clases de tamaño, sin que eso equivalga a una caída idéntica de toda la población. **Pendiente:** extraer del artículo los límites cartográficos exactos y revisar la definición de las clases antes de desarrollar. [Fuente primaria](https://www.nature.com/articles/s41598-026-82098-1).

3. **Muestreo de estomas para reconstruir CO₂ antiguo.** *Scientific Reports*, 28-nov-2026, DOI [10.1038/s41598-026-82302-2](https://doi.org/10.1038/s41598-026-82302-2). El artículo propone un estándar de muestreo; el conteo manual resulta más preciso que el automatizado en el material evaluado y considerar la variación espacial dentro de la hoja reduce errores de reconstrucción de pCO₂ hasta 16%. **Pendiente:** verificar coordenadas de las localidades fósiles y contextualizar el porcentaje sin presentarlo como mejora universal. [Fuente primaria](https://www.nature.com/articles/s41598-026-82302-2).

4. **Ciclo de molibdeno y otros metales traza en sedimentos del Pacífico.** *Communications Earth & Environment*, 28-nov-2026, DOI [10.1038/s43247-026-04210-7](https://doi.org/10.1038/s43247-026-04210-7). En los primeros cinco metros de sedimento de dos áreas de contrato de la Zona Clarion-Clipperton, el Mo alcanza alrededor de 250 nmol/kg en un área BGR y rara vez supera 100 nmol/kg en el área GSR. **Pendiente:** leer la figura de estaciones y sus coordenadas; no atribuir la diferencia solo al estado redox. [Fuente primaria](https://www.nature.com/articles/s43247-026-04210-7).

5. **Desarrollo minero y PM₂.₅ regional.** *Scientific Reports*, 28-nov-2026, DOI [10.1038/s41598-026-81164-y](https://doi.org/10.1038/s41598-026-81164-y). El análisis cubre más de 35,000 sitios mineros en 119 países; estima descensos locales de PM₂.₅ de hasta 4.4% dentro de 100 km en el promedio, pero aumentos en países de ingreso medio-alto. **Límite:** el desarrollo minero se aproxima con pérdida forestal y el resultado varía por nivel de ingreso; no resumirlo como “la minería limpia el aire”. [Fuente primaria](https://www.nature.com/articles/s41598-026-81164-y).

### RSS y Google Trends — fallback de esta ejecución

- El lector web rechazó feeds XML/RSS con `HTTP 400: Unsupported content-type` (ScienceDaily, Phys.org, NASA, Nature y UNAM) y devolvió `HTTP 404` para ESA; la ruta directa también devolvió `Could not resolve host: raw.githubusercontent.com` al intentar recuperar el script.
- Fallback Exa: ScienceDaily ciencia/salud/espacio y Phys.org devolvieron feeds hasta 27-nov; NASA devolvió entradas hasta 28-nov 05:05Z; UNAM Global permanece en 18-may-2026 y se clasifica STALE. Nature, ESA, EurekAlert y SINC no fueron recuperables por Exa (`CRAWL_UNEXPECTED_CONTENT_TYPE` o `CRAWL_NOT_FOUND`). No se atribuyen a esos feeds artículos que no aparecieron en sus respuestas.
- Google Trends RSS devolvió `CRAWL_UNEXPECTED_CONTENT_TYPE`. Respaldo HTML oficial México: “agujero de la capa de ozono”, 2K+ búsquedas y actividad reciente (~8 h). Es señal de interés, no fuente científica. La referencia ESA disponible es del 26-nov y no se usa para un slot de dato-día que exija publicación dentro de 48 h.
- Para el slot fijo 2026-11-28 23:30, el borrador de llantas ya ocupa la propuesta y no se crea duplicado. El candidato de elefantes se reserva solo como borrador textual para 2026-12-01 07:00, ventana matutina preferente del martes; no es dato-día de 23:30.


## Revisión RSS y respaldo de fuentes primarias — 28-nov-2026 06:03 CDMX

### Acceso a feeds

- Se leyó `scripts/tendencias.py`: ScienceDaily (ciencia/salud/espacio), Phys.org, NASA, ESA, Nature, EurekAlert, SINC, UNAM Global y Google Trends RSS México.
- Reintento directo de ScienceDaily ciencia y Google Trends RSS `geo=MX`: ambos devolvieron exactamente `URLError(gaierror(-3, 'Temporary failure in name resolution'))`. Esto demuestra un fallo DNS del entorno de ejecución, no una caída global de los feeds.
- Respaldo: búsqueda en páginas oficiales de Nature y Phys.org mediante Exa; Crossref REST y resolvedor DOI respondieron para los candidatos listados abajo. Google Trends RSS no aportó una señal verificable en este corte.

### Candidatos de respaldo (no sustituyen el shortlist activo de cinco)

1. **Chemical gradients turn bacterial aggregates inside out** — Nature Physics, 27-nov-2026 09:22Z. DOI `10.1038/s41567-026-03531-w`. El artículo primario describe que, al crecer el agregado de *Neisseria gonorrhoeae*, la adhesión celular más débil en el núcleo privado de oxígeno impulsa a las células interiores hacia fuera y produce eversión de la colonia. Crossref `status=ok`; el resolvedor DOI abrió la página primaria. Frescura calculada al corte: ~26 h 40 min. **Candidato biológico para un slot posterior; PENDING_MAP** hasta contar con localización de laboratorio/muestra sustentada, sin inventar coordenadas.
2. **Cell-autonomous inflammation in VEXAS is mediated by ERAD failure and cGAS–STING** — Nature Cell Biology, open access, 27-nov-2026 10:54Z. DOI `10.1038/s41556-026-02122-4`. El paper primario relaciona pérdida de actividad citoplasmática de UBA1 con fallo ERAD, alteración mitocondrial, señalización cGAS–STING e inflamación. Crossref `status=ok`; resolvedor DOI abrió el artículo primario. Frescura calculada: ~25 h 09 min. **Candidato de biología/cuerpo; PENDING_MAP** y requiere simplificación narrativa sin convertir mecanismo experimental en consejo médico.
3. **Lower central dark matter densities in nearby galaxies than predicted by simulations** — Nature Astronomy, 26-nov-2026 10:02Z. DOI `10.1038/s41550-026-03017-y`. El estudio combina trazadores estelares e hidrógeno neutro en 136 galaxias; informa densidades centrales de materia oscura inferiores a las predichas por varias simulaciones en sistemas masivos. Crossref `status=ok`; resolvedor DOI abrió la página primaria. Frescura calculada: ~50 h 01 min: **fuera de la ventana de 48 h para dato-día 23:30**; conservar solo como backlog espacial, PENDING_MAP.
4. **PM2.5 air pollution weakens global spring greening** — Nature Plants, 27-nov-2026 18:20Z. DOI `10.1038/s41477-026-02464-9`; Crossref `status=ok` y resolvedor DOI confirmado. Aunque es primario y reciente, se clasifica `NO_DUPLICAR` en esta rotación por solapamiento temático con los candidatos actuales de estomas, partículas y contaminación.

### Separación de evidencia y decisión

- **Observación:** títulos, fechas, DOI, resúmenes y resultados anteriores proceden de las páginas editoriales primarias y de Crossref; la nota Phys.org identifica el estudio de PM2.5 de Nature Plants, pero el DOI se verificó contra la ficha primaria.
- **Cálculo:** las edades de publicación se calcularon contra el corte 28-nov-2026 06:03 CDMX; el artículo de materia oscura supera 48 h, los de bacterias y VEXAS permanecen dentro de esa ventana.
- **Inferencia:** los candidatos de bacterias y VEXAS son temáticamente distintos de llantas/albedo, liquen y rapaces; no se afirma que sus coordenadas de investigación estén verificadas.
- **Recomendación:** no crear otro storyboard: el 28-nov 23:30 ya está asignado a llantas/albedo y los slots restantes de hoy tienen ocupación histórica. Conservar bacterias y VEXAS como alternativas para una fecha futura, sujetas a mapa sustentado y slot libre; no promoverlas ahora.


## Corrección de auditoría — 2026-11-28 08:03 CDMX

- **Slot 28-nov 23:30:** la rama main sí contiene una reserva concurrente para `2026-11-23_animal-tama`. Evidencia: metadata `hueco=2026-11-28 23:30` (blob `091b10c0e51cf19dcc0f69073cfdcdd2a495e4d3`) y guion con el mismo hueco (blob `455e98fbe46a9ba03d468374a9e08ffe770d5da1`). Quedan supersedidas las notas previas que afirmaban que main estaba libre.
- Tama tiene procesamiento preexistente: `render.log` registra 85.11 s y `qa_es.json` contiene checks audiovisuales en true. El árbol GitHub no contiene el MP4 al que apunta la metadata; por tanto, para llantas/albedo se registra `CONFLICTO_DE_SLOT_ENTRE_RAMAS`, `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. `publishAt_utc=null`; no se afirma publicación ni programación.
- El storyboard de llantas sigue con 229 palabras, 7 escenas, 78 s + 6 s de cortinilla, título/gancho de 5 palabras, mapa global con bounds y fuente, capa de dato, voz y prompt_base correctos; narrativa PASS/90, SRC-001 `VERIFICADO_CROSSREF`, SRC-002 `VERIFICADO_RESOLVEDOR`. Estado `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`.
- `cola/entrada/<project_id>.json` y `cola/estado/<project_id>.json` devuelven 404. No se creó estado Grok, entrada plana ni handoff. El validador estructural Python real no se ejecutó; no promover.
- En este corte, el lector web rechazó los RSS XML de ScienceDaily/Phys.org/NASA por `400 Unsupported content-type` y no pudo abrir Google Trends RSS México. Se usó búsqueda de respaldo; no se seleccionó ni desarrolló otro candidato.


## Reintento de RSS y respaldo oficial de Google Trends — 2026-11-28 10:00 CDMX

Se reintentó la lectura de los feeds configurados en `scripts/tendencias.py`. Los siguientes errores corresponden al lector disponible en esta ejecución; no prueban que los sitios de origen estén caídos:

| Feed | Error literal |
|---|---|
| ScienceDaily science | `Failed to fetch https://www.sciencedaily.com/rss/top/science.xml: (400) Unsupported content-type: application/xml` |
| ScienceDaily health | `Failed to fetch https://www.sciencedaily.com/rss/top/health.xml: (400) Unsupported content-type: application/xml` |
| ScienceDaily space | `Failed to fetch https://www.sciencedaily.com/rss/space_time.xml: (400) Unsupported content-type: application/xml` |
| Phys.org | `Failed to fetch https://phys.org/rss-feed/: (400) Unsupported content-type: text/xml` |
| NASA | `Failed to fetch https://www.nasa.gov/news-release/feed/: (400) Unsupported content-type: application/rss+xml` |
| ESA Space Science | `Failed to fetch https://www.esa.int/rssfeed/Our_Activities/Space_Science: (404) Not Found` |
| Nature | `Failed to fetch https://www.nature.com/nature.rss: (400) Unsupported content-type: application/rss+xml` |
| EurekAlert | `URL https://www.eurekalert.org/rss/news.xml is not accessible via this tool` |
| SINC | `URL https://www.agenciasinc.es/rss is not accessible via this tool` |
| UNAM Global | `Failed to fetch https://unamglobal.unam.mx/feed/: (400) Unsupported content-type: application/rss+xml` |
| Google Trends RSS México | `URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool` |

Respaldo oficial: [Google Trends — Trending Now, México](https://trends.google.com/trending?geo=MX). El HTML disponible mostraba un snapshot de 28-nov 09:00 UTC (03:00 CDMX), 198 tendencias en las últimas 24 h. Entre las primeras 25: `clima` (2M+), `epicentro temblor hoy` (100K+), `nevada de la Ciudad de México de 1967` (2K+) y búsquedas deportivas/entretenimiento. No aparece un tema científico claro entre esas primeras tendencias. El snapshot es anterior al corte de Trends de 06:03 CDMX ya documentado arriba; no lo sustituye ni justifica cambiar el tema.

Se revisaron además listados secundarios de papers recientes, pero no se agregó un candidato sin lectura/verificación de su fuente primaria. No hay slot libre hoy: 17:00 tiene colisión en la programación de main y 23:30 está reservado por Tama en main. Resultado: no se creó storyboard adicional, no se reescribieron claims y no se generaron medios.

## Corte incremental de radar — 2026-11-28 12:02 CDMX

### Acceso a RSS y respaldo oficial

- Se releyó la lista de feeds de `scripts/tendencias.py`. El lector web rechazó los RSS XML; estos errores describen la interfaz de lectura disponible, no prueban que los servidores de origen estén caídos:
  - ScienceDaily ciencia, salud y espacio: `400 Unsupported content-type: application/xml`.
  - Phys.org: `400 Unsupported content-type: text/xml`.
  - NASA: `400 Unsupported content-type: application/rss+xml`.
  - ESA Space Science: `404 Not Found`.
  - Nature: `400 Unsupported content-type: application/rss+xml`.
  - EurekAlert y SINC: URL no accesible mediante el lector.
  - UNAM Global: `400 Unsupported content-type: application/rss+xml`.
  - Google Trends RSS México: URL no accesible mediante el lector.
- `scripts/tendencias.py` no se ejecutó localmente en este corte; no se atribuye al script un error que solo observó el lector web.
- Respaldo oficial actualizado: [Google Trends — Trending Now, México](https://trends.google.com/trending?geo=MX). El HTML consultado muestra 215 tendencias en las últimas 24 h. Entre las primeras 25 predominan deportes, entretenimiento y clima; aparecen `clima` (2M+) y `epicentro temblor hoy` (100K+), pero no un tema científico inequívoco. La palabra `fenómeno` es demasiado ambigua para convertirla en candidato.

### Candidatos incrementales

1. **Age-dependent progenitor switching shapes adult brown adipose tissue heterogeneity** — Nature Metabolism, 27-nov-2026. DOI identificado en la página editorial: `10.1038/s42255-026-01669-8`. [Artículo primario](https://www.nature.com/articles/s42255-026-01669-8).
   - **Observación:** el estudio identifica células progenitoras Myl1+ que emergen con la edad y pasan a ser una fuente principal de adipocitos pardos en ratones adultos y de mediana edad; su ablación reduce masa de tejido adiposo pardo y deteriora el control de glucosa.
   - **Límite:** la evidencia causal principal es en ratones. Los datos humanos descritos en la página no autorizan trasladar el resultado a tratamientos ni a pérdida de peso.
   - **Cálculo:** la fecha editorial es del 27-nov; está dentro de las 48 h del corte, pero no es una publicación del 28-nov.
   - **Estado:** fuente primaria apta; DOI/URL Crossref-resolvedor pendiente por indisponibilidad del endpoint en esta ejecución; PENDING_MAP para cualquier mapa de laboratorio.

2. **New technology unearths surprising complexity in small earthquakes** — Rice University, 26-nov-2026; estudio publicado en *Science*. DOI candidato: `10.1126/science.aei0507`. [Comunicado institucional primario](https://news.rice.edu/news/2026/new-technology-unearths-surprising-complexity-small-earthquakes).
   - **Observación:** una fibra óptica de 28 km junto a una falla de la zona sísmica de Brawley registró 16 sismos pequeños durante tres horas; el mayor fue M2 y mostró dos etapas de ruptura separadas por 42 ms. Los autores proponen que la primera pudo disparar la segunda.
   - **Límite:** un evento M2 y una secuencia local; no demuestra capacidad de predicción de terremotos. La página editorial de *Science* devolvió 403; se conserva el comunicado de Rice como fuente institucional primaria y el DOI queda PENDING_CROSSREF.
   - **Cálculo:** publicación fechada 26-nov, límite de 48 h; la hora exacta no está indicada, por lo que no se afirma que cumpla la ventana estricta.

3. **Euclid: Discovery of a quasar at z = 8.13 hosting a 360-million solar-mass black hole** — Astronomy & Astrophysics, 24-nov-2026. DOI citado por ESA: `10.1051/0004-6361/202662243`. [Comunicado primario de ESA](https://www.esa.int/articles/about-us/directorates/science/euclid/euclid-breaks-own-quasar-record-by-40-million-years).
   - **Observación:** el objeto J1504+6252 se observa a z=8.13, cuando el universo tenía aproximadamente 630 millones de años; el seguimiento con Keck, LBT, Hubble y Webb estima un agujero negro de unos 360 millones de masas solares.
   - **Límite:** un cuásar; la masa es una estimación del sistema observado, no una regla general sobre todos los agujeros negros tempranos.
   - **Cálculo:** cuatro días desde la publicación; fuera de la ventana de 48 h para dato-día.
   - **Estado:** fuente institucional primaria apta; DOI visible en el comunicado ESA, Crossref/resolvedor pendientes por fallo de acceso.

4. **NASA’s NG-25 Mission to Launch Pioneering Space Crops Research** — NASA Science, 27-nov-2026. [Fuente oficial](https://science.nasa.gov/science-research/biological-physical-sciences/nasas-ng-25-mission-to-launch-pioneering-space-crops-research/).
   - **Observación:** la misión llevará el prototipo Ohalo III para validar entrega de agua y optimización de volumen en cultivo vegetal en microgravedad; también incluye una investigación de manejo de fluidos para mantener modelos de tejido cerebral.
   - **Límite:** la página describe objetivos experimentales, no resultados obtenidos; no se atribuye éxito al experimento ni una fecha/hora de lanzamiento que la fuente no declara.
   - **Estado:** URL oficial primaria apta, sin DOI; candidato para revisar después de la confirmación de vuelo, no para narrar resultados anticipados.

### Verificación DOI y decisión editorial

- Los tres intentos REST de Crossref terminaron con el error literal `URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. Los intentos del resolvedor DOI mediante el lector web devolvieron `403 Forbidden`.
- No se marca ningún DOI nuevo como `VERIFICADO_CROSSREF` en este corte. Las páginas editoriales/ESA identifican los DOI, pero la compuerta Crossref-resolvedor queda pendiente.
- **Recomendación:** conservar los cuatro como candidatos documentales; no crear storyboard. El 28-nov 07:00 ya pasó, la ventana de tarde tiene paquetes programados en main y el slot fijo 23:30 está reservado en main. No hay slot autorizado libre para hoy.


## Candidatos incrementales de respaldo — 2026-11-28 15:58 CDMX

Corte de búsqueda complementaria posterior al radar de 12:02 CDMX. Se agregan cuatro artículos primarios recientes; ninguno se selecciona ni se convierte en storyboard en este corte. El slot fijo 23:30 del 28-nov está ocupado en main por `2026-11-23_animal-tama`; la ventana 16:30–18:00 también tiene ocupación previa. No hay autorización horaria libre para desarrollar otro paquete hoy.

### 6. Diseño generativo de ARN con contexto largo

- **Fuente primaria:** Huang et al., *Nature Machine Intelligence*, versión de registro publicada 27-nov-2026: https://www.nature.com/articles/s42256-026-01321-w
- **DOI editorial:** `10.1038/s42256-026-01321-w`.
- **Observación:** EVA se entrenó con más de 114 millones de secuencias de ARN completas y utiliza una ventana de 8,192 tokens. El artículo informa resultados en nueve benchmarks y ensayos de aptámeros diseñados; los mejores diseños mostraron aproximadamente el doble de fluorescencia y afinidad de unión frente al control positivo.
- **Límite:** los resultados de aptámeros son ensayos de laboratorio; no equivalen a eficacia terapéutica. La evaluación de benchmarks no demuestra que el modelo resuelva por igual todas las clases de ARN.
- **Verificación:** el DOI aparece en la página editorial primaria; Crossref/doi.org no fueron accesibles desde el lector en este corte. `PENDING_RESOLVEDOR`.
- **Mapa:** el entrenamiento es global y la página no asigna un único sitio experimental para todos los resultados. `PENDING_MAP`.
- **Decisión:** candidato de biología computacional; no seleccionado hasta resolver mapa, DOI y disponibilidad de slot.

### 7. Electrolito para baterías de ion-litio a baja temperatura

- **Fuente primaria:** Liang et al., *Nature Nanotechnology*, versión de registro publicada 27-nov-2026: https://www.nature.com/articles/s41565-026-02339-2
- **DOI editorial:** `10.1038/s41565-026-02339-2`.
- **Observación:** el artículo describe agregados de doble catión y una capa de solvatación núcleo-corteza con TEP y LiDFOB. Reporta operación electroquímica estable hasta −50 °C en distintas configuraciones, incluidas celdas y módulos de 48 V/30 Ah.
- **Límite:** son pruebas electroquímicas de laboratorio; no acreditan rendimiento comercial general ni durabilidad en flotas o clima real.
- **Verificación:** DOI visible en la página editorial; Crossref/doi.org no accesibles desde el lector en este corte. `PENDING_RESOLVEDOR`.
- **Mapa:** la ficha editorial identifica afiliaciones, pero aún no se ha vinculado una coordenada de ensayo a una instalación concreta. `PENDING_MAP`.
- **Decisión:** candidato de materiales/energía; mantener como respaldo, sin storyboard.

### 8. Vesículas circulantes derivadas de cardiomiocitos

- **Fuente primaria:** Gokulnath et al., *Cell*, publicado 24-nov-2026; página institucional del equipo autor con enlace al artículo: https://news.massgeneralbrigham.org/en/blood-based-heart-diagnostics
- **DOI editorial:** `10.1016/j.cell.2026.10.050`; el enlace al texto de Cell devolvió 403 en este lector.
- **Observación:** el estudio identifica POPDC2 y CHRNE como marcadores enriquecidos en cardiomiocitos y usa anticuerpos para inmunocapturar vesículas circulantes desde plasma humano. Reporta firmas transcriptómicas asociadas con insuficiencia cardiaca e infarto, y cambios dinámicos durante cirugía con circulación extracorpórea.
- **Límite:** es una investigación de biomarcadores; no demuestra que exista una prueba clínica validada ni que el método diagnostique por sí solo a una persona.
- **Verificación:** DOI y fecha aparecen en la página institucional enlazada al artículo; Crossref/doi.org no accesibles y la página editorial devolvió 403. `PENDING_RESOLVEDOR`.
- **Mapa:** la investigación incluye afiliaciones hospitalarias múltiples; falta separar centros de reclutamiento, análisis y muestras antes de fijar puntos. `PENDING_MAP`.
- **Decisión:** candidato de cuerpo/salud; no storyboard ni consejo médico.

### 9. Descenso abrupto del agua superficial durante el calentamiento 2023–2024

- **Fuente primaria:** Zhang et al., *Science*, publicado 26-nov-2026; ficha institucional del instituto autor y enlace editorial: https://english.igsnrr.cas.cn/newsroom/researchprogress/202611/t20261125_1220664.html
- **DOI editorial:** `10.1126/science.aei2575`; enlace editorial: https://www.science.org/doi/10.1126/science.aei2575
- **Observación:** el análisis usa observaciones de caudal de 150 grandes cuencas y datos satelitales de más de 1.2 millones de cuerpos de agua. Los autores describen un descenso sincronizado del caudal y almacenamiento superficial durante 2023–2024, el mayor desde 1991 en su serie; estiman que Sudamérica aportó 70.4 ± 4.2% de la caída global del caudal.
- **Límite:** describe el episodio 2023–2024 y la atribución oceánico-atmosférica del estudio; no es una predicción de sequía futura ni significa que todos los cuerpos de agua disminuyeran por igual.
- **Verificación:** DOI visible en la ficha institucional y enlace a Science; Crossref/doi.org no accesibles desde el lector en este corte. `PENDING_RESOLVEDOR`.
- **Mapa:** el estudio presenta cobertura global y mapas de cuencas; falta extraer la capa cartográfica y su sistema de coordenadas del artículo antes de crear un mapa editorial. `PENDING_MAP`.
- **Decisión:** candidato de clima/agua; priorizable para una fecha futura si se verifica DOI, mapa y slot.

### Resultado del corte

- Candidatos incrementales añadidos: 4.
- Seleccionados: 0.
- Storyboards nuevos: 0.
- DOI nuevos verificados por Crossref/resolvedor en este corte: 0; cuatro permanecen `PENDING_RESOLVEDOR`.
- Coordenadas/mapas editoriales cerrados: 0; cuatro permanecen `PENDING_MAP`.
- No se modificaron `data/*.json`, proyectos, cola, estados Grok ni programación; no se generaron medios ni se dispararon workflows.


## Reintento RSS y Google Trends — 2026-11-28 15:58 CDMX

Se reintentaron los feeds definidos en `scripts/tendencias.py` y el RSS de Google Trends México desde el lector web. Errores literales observados:

| Feed | Resultado |
|---|---|
| ScienceDaily ciencia | `Failed to fetch https://www.sciencedaily.com/rss/top/science.xml: (400) Unsupported content-type: application/xml` |
| ScienceDaily salud | `Failed to fetch https://www.sciencedaily.com/rss/top/health.xml: (400) Unsupported content-type: application/xml` |
| ScienceDaily espacio | `Failed to fetch https://www.sciencedaily.com/rss/space_time.xml: (400) Unsupported content-type: application/xml` |
| Phys.org | `Failed to fetch https://phys.org/rss-feed/: (400) Unsupported content-type: text/xml` |
| NASA | `Failed to fetch https://www.nasa.gov/news-release/feed/: (400) Unsupported content-type: application/rss+xml` |
| ESA Space Science | `Failed to fetch https://www.esa.int/rssfeed/Our_Activities/Space_Science: (404) Not Found` |
| Nature | `Failed to fetch https://www.nature.com/nature.rss: (400) Unsupported content-type: application/rss+xml` |
| EurekAlert | `URL https://www.eurekalert.org/rss/news.xml is not accessible via this tool` |
| SINC | `URL https://www.agenciasinc.es/rss is not accessible via this tool` |
| UNAM Global | `Failed to fetch https://unamglobal.unam.mx/feed/: (400) Unsupported content-type: application/rss+xml` |
| Google Trends RSS México | `URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool` |

El respaldo HTML oficial [Google Trends — México, últimas 24 horas](https://trends.google.com/trending?geo=MX&hl=es) mostró **229 tendencias**. Las primeras 25 están dominadas por fútbol, otros deportes, clima y entretenimiento; `clima` registra 2M+ búsquedas, pero no aparece un tema científico/natural inequívoco. La tendencia no se usa como evidencia científica ni para seleccionar un claim.

No se atribuye el error de content-type del lector a una caída de los servidores RSS. `scripts/tendencias.py` no se ejecutó localmente en este corte. El respaldo de tendencias no cambia la decisión: no hay slot autorizado libre el 28-nov y no se crea otro storyboard.

## Revisión incremental de fuentes y Trends — 2026-11-28 17:56 CDMX
- scripts/tendencias.py no cambió. El lector web no pudo consumir RSS XML: ScienceDaily devolvió Unsupported content-type: application/xml; Google Trends RSS https://trends.google.com/trending/rss?geo=MX no fue accesible. Se usaron páginas oficiales, páginas editoriales y artículos primarios como respaldo; el error de lectura XML no se presentó como fallo de los feeds del servidor.
- La página HTML oficial de Google Trends México mostró 241 tendencias. Las primeras 25 estaban dominadas por deportes, entretenimiento y clima; no apareció una señal científica clara. “Clima” tenía volumen amplio, pero no constituye por sí solo un candidato científico.

### Candidatos adicionales observados (no seleccionados)
1. Genómica de poblaciones de peces de aguas profundas del Golfo de México. Nature Communications, publicación 12 nov 2026; DOI 10.1038/s41467-026-79098-0. El texto primario consultado trabaja con 486 individuos de cinco especies y estima tamaños efectivos de población por debajo de umbrales de viabilidad; el estudio no permite atribuir esos patrones al derrame de Deepwater Horizon por falta de una línea base prederrame. BACKLOG_ONLY: fuera de la ventana de 48 h del dato-día y requiere revalidación DOI/Crossref en un resolvedor accesible. La macro-área océano profundo ya apareció en el proyecto de campos hidrotermales; evitar slots consecutivos.
2. Nuevas playas de anidación de tortuga laúd en Ecuador. Chelonian Conservation and Biology; DOI registrado 10.2744/CCB-1686.1; comunicado institucional de SFU fechado 9 nov 2026. El comunicado describe observaciones de anidación y varamientos en un conjunto de registros de varias décadas; no prueba por sí solo que el cambio se deba al calentamiento. BACKLOG_ONLY; página primaria y resolución Crossref pendientes, y fuera de la ventana de 48 h.
3. Café, microbiota intestinal y fisiología gastrointestinal. Gut Microbiology; DOI anunciado 10.1016/j.gutmic.2026.100018; comunicado del 26 nov. Se reportan 61 adultos sanos, registros dietarios de ocho días y cápsula de motilidad en un subgrupo. El diseño es observacional; no convertir asociación en causalidad. La fecha de fascículo indicada es 1 dic 2026 y la disponibilidad anticipada del artículo no quedó confirmada: PENDING_PRIMARY_ACCESS / PENDING_DOI_RESOLUTION.
4. Evolución entre virus pequeños y encapsulinas. Nature Communications; DOI 10.1038/s41467-026-78136-1, artículo fechado 14 oct 2026 y difusión del 23 nov. Aunque el mecanismo es distinto, la macrotemática viral se solapa con PAV1 del 27 nov: NO_DUPLICAR en la rotación inmediata.

No se creó storyboard: ningún candidato nuevo pasó todas las compuertas de fuente/DOI y no hay slot autorizado libre en el corte actual. Las fechas del comunicado se mantienen separadas de las fechas de publicación de los artículos; no se presentaron notas de prensa como estudios nuevos.


## Corte de selección y fuentes — 28-nov-2026 19:56 CDMX

### Ingesta de tendencias y respaldo oficial

Se reintentaron los RSS definidos en `scripts/tendencias.py` y Google Trends RSS México. Errores exactos del lector:

- Google Trends RSS México: URL no accesible mediante esta herramienta.
- ScienceDaily ciencia, salud y espacio: HTTP 400, `Unsupported content-type: application/xml`.
- Phys.org: HTTP 400, `Unsupported content-type: text/xml`.
- NASA: HTTP 400, `Unsupported content-type: application/rss+xml`.
- ESA Space Science: HTTP 404, `Not Found`.
- Nature: HTTP 400, `Unsupported content-type: application/rss+xml`.
- EurekAlert y SINC: URL no accesible mediante esta herramienta.
- UNAM Global: HTTP 400, `Unsupported content-type: application/rss+xml`.

El respaldo HTML oficial de Google Trends México (últimas 24 h) sí fue recuperado. Entre los primeros resultados visibles dominaron deportes, clima, sismo/epicentro, invierno y entretenimiento; no apareció una señal científica o natural apta en el primer bloque visible. La tendencia se conserva como señal secundaria, nunca como evidencia científica.

### Candidato seleccionado para borrador textual — 2026-12-02 07:00 CDMX

- **Fuente primaria:** Tai, X.H., *Mine development and regional PM2.5: global evidence from satellite data*, Scientific Reports, publicado el 28-nov-2026. DOI editorial: `10.1038/s41598-026-81164-y`.
- **Observación:** más de 35,000 sitios mineros en 119 países; estimaciones satelitales de PM2.5; pérdida de bosque usada como proxy del inicio minero; disminución regional global de hasta 4.4% dentro de 100 km y persistencia de hasta una década; aumentos regionales en países de ingreso mediano alto pese a disminución de luz nocturna.
- **Límite:** no es medición directa de emisiones de cada mina ni de exposición individual. La página editorial indica versión aceptada temprana, susceptible de ser sustituida por la versión final.
- **Mapa:** extensión mundial `[-90,-180,90,180]` únicamente para representar el ámbito global; no se agregan pines ni coordenadas de minas no publicadas.
- **Slot:** 2-dic-2026 07:00, miércoles preferente, ventana `manana` 06:30–07:30. Sin proyecto, entrada, salida ni programación de ese slot en main o feature al corte. `data/publicaciones.json` termina el 24-nov y `data/rotacion.json` el 21-nov; `atlas_antiguo` no aparece en los 39 registros de rotación y `historia` no se usó desde el 19-nov.
- **Estado:** `SELECCIONADO_PARA_BORRADOR_TEXTUAL`; no es selección de producción ni handoff. Storyboard creado en `proyectos/2026-12-02_mineria-pm25-regional/storyboard.json`: 8 escenas, 188 palabras, 78 s de escenas + 6 s de cortinilla = 84 s. Voz, estilo, mapa de extensión global y capa de dato incluidos.
- **Compuertas pendientes:** DOI/Crossref (`PENDING_CROSSREF`), validador estructural real no ejecutado, QA narrativo independiente no realizado, recepción Grok no confirmada. No se creó `cola/entrada`, estado Grok, ESTADO_EJECUCION ni medios.

## Corte incremental — 28-nov-2026, 21:57 CDMX

### Señales y fuentes reconsultadas
- Se reintentaron los RSS definidos en `scripts/tendencias.py` y Google Trends RSS México. Los feeds XML/Atom volvieron a ser rechazados por el lector web; ESA respondió 404 y Trends RSS no quedó accesible. Se conserva la matriz de errores exactos del corte anterior; no se sustituye por datos inventados.
- Respaldo oficial: la página HTML de Google Trends México sí abrió y mostró 242 tendencias. «El Niño 2026–2027» apareció con interés de búsqueda, pero el tema ya fue cubierto en la rotación del 24-oct: **NO_DUPLICAR**.
- Candidato de reserva: *Methane outburst driven by magma–sediment interactions at Fentale Volcano detected by satellite*, Nature Geoscience, 19-nov-2026, DOI `10.1038/s41561-026-02137-4`. La página primaria confirma fecha, DOI y cifras; también declara que no hay mediciones isotópicas en Fentale y que el origen termogénico es una inferencia. La consulta directa a Crossref y al resolvedor DOI no estuvo disponible en este corte: **PENDING_CROSSREF**. No se asigna slot ni se crea storyboard.
 
### Selección y slot
- Se asigna el candidato ya documentado y con DOI verificado en el corte previo: *Tree species diversity shapes forest resilience across current and future climates*, Nature Ecology & Evolution, publicado 27-nov-2026, DOI `10.1038/s41559-026-03254-4`.
- Slot exacto: **2026-12-01 17:00 CDMX**, dentro de la ventana tarde 16:30–18:00. La parrilla de `main` reserva 18:00 ese día, no 17:00; no se encontró proyecto, cola, salida ni programación con ese fecha+slot exacto.
- Estilo `cubismo_collage`: no aparece en los 39 registros de rotación consultados ni en los cinco storyboards recientes de feature.
- Borrador creado exclusivamente en `proyectos/2026-12-01_diversidad-resiliencia-bosques/storyboard.json`; commit `85a369cb7c8e6bf77d91ac29eb07b66a443b9d47`. Lectura de vuelta: 196 palabras, 8 escenas, 84 s totales con cortinilla de 6 s, sin `narrative_qa`, `approved_assets=[]`, `render_status=NOT_GENERATED`. Permanece borrador no apto para promoción hasta QA independiente y validador estructural.
