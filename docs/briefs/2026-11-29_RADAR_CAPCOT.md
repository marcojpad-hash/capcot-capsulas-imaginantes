# Radar CAPCOT — 2026-11-29

**Corte de investigación:** 2026-11-29 00:17 CST (America/Mexico_City)  
**Rama:** `feature/capcot-video-discovery-continuity`  
**Rol:** investigación y preproducción; sin medios, sin handoff y sin publicación.

## 1. Fuentes de descubrimiento consultadas

Se consultaron los endpoints definidos en `scripts/tendencias.py` y el RSS de Google Trends México.

| Fuente | Resultado del corte |
|---|---|
| ScienceDaily — science.xml | Lectura disponible; usado solo para descubrir temas, no como evidencia primaria |
| ScienceDaily — health.xml | Lectura disponible; usado solo para descubrir temas |
| ScienceDaily — space_time.xml | Lectura disponible; usado solo para descubrir temas |
| Phys.org RSS | Lectura disponible; usado solo para descubrir temas |
| NASA News Release RSS | Lectura disponible; no aportó un candidato primario mejor dentro del corte |
| UNAM Global RSS | Lectura disponible; respaldo institucional, no sustituye fuente primaria |
| Nature RSS | El endpoint respondió como RSS XML, pero el lector devolvió: `unexpected content type: application/rss+xml; charset=UTF-8` |
| ESA Space Science RSS | `ERROR: Page not found (404)` |
| EurekAlert RSS | `ERROR: Page not found (404)` |
| SINC RSS | `ERROR: Page not found (404)` |
| Google Trends RSS México | `ERROR: Request timed out` |

**Respaldo oficial de Trends:** se consultó la página HTML oficial  
https://trends.google.com/trending?geo=MX&hl=es-MX

En la vista recuperada apareció, entre otras búsquedas, «el niño 2026-2027», junto con tendencias deportivas y generales. Es una señal de interés de búsqueda, no evidencia científica. No se convirtió en claim ni en storyboard.

## 2. Candidatos recientes

Se comprobaron los DOI de los cinco candidatos mediante Crossref y el resolvedor DOI: respuesta de registro `status=ok`, DOI coincidente y página de destino resuelta. La verificación bibliográfica no sustituye la lectura del artículo primario ni la compuerta narrativa.

### Candidato 1 — Mercurio en la cuenca del Yukón

- **Artículo primario:** “Changing mercury exposure in the Yukon Watershed linked to traditional diet shifts and permafrost thaw”, *Nature Communications*, 27-nov-2026.
- **DOI:** https://doi.org/10.1038/s41467-026-79288-w
- **Crossref:** https://api.crossref.org/works/10.1038/s41467-026-79288-w — verificado.
- **Texto primario:** https://www.nature.com/articles/s41467-026-79288-w
- **Observación:** el estudio combina datos de cosecha/alimentación de la cuenca con escenarios de deshielo del permafrost.
- **Cálculo/modelo:** el máximo de hasta 486% corresponde a un escenario combinado modelado; no es un aumento medido en personas ni una predicción determinista.
- **Inferencia permitida:** cambios en la disponibilidad de alimentos y en la movilización de mercurio pueden interactuar y modificar la exposición modelada.
- **Mapa:** cuenca del río Yukón, Alaska. Punto de referencia geográfico comprobable: estación USGS 15565447, Pilot Station, 61.934444 N, 162.880556 W. Es una estación de referencia dentro de la cuenca, no el centroide del área.
- **Límite:** el contexto de dietas de subsistencia exige explicar con cuidado el alcance del modelo y no convertirlo en consejo dietario individual.
- **Estado:** candidato prioritario para un próximo slot libre; sin storyboard en este corte porque no hay slot autorizado disponible.

### Candidato 2 — Recirculación de agua de deshielo en fiordos de Groenlandia

- **Artículo primario:** “Exchange between ocean and Greenland fjords regulated by recirculating meltwater in glacial troughs”, *Nature Geoscience*, 25-nov-2026.
- **DOI:** https://doi.org/10.1038/s41561-026-02147-2
- **Crossref:** https://api.crossref.org/works/10.1038/s41561-026-02147-2 — revalidado el 29-nov: `status=ok`, DOI y título coincidentes.
- **Resolvedor:** https://doi.org/10.1038/s41561-026-02147-2 — resuelve a la página del artículo con título y fecha coincidentes.
- **Texto primario:** https://www.nature.com/articles/s41561-026-02147-2
- **Observación:** el estudio combina datos hidrográficos de barco, reanálisis oceánico y modelado numérico en canales profundos del oeste de Groenlandia. Describe recirculación anticiclónica recurrente de agua de deshielo en el canal interior de Uummannaq, que aísla el fiordo de la entrada de agua atlántica subsuperficial y limita la penetración de calor oceánico. El canal de Jakobshavn presenta intercambio más eficiente.
- **Datos asociados:** la disponibilidad del artículo enlaza el levantamiento Healy 2021 (DOI 10.18739/A2DB7VR5M), datos hidrográficos históricos y el modelo ARC60 (DOI 10.5683/SP3/D4A9CL).
- **Mapa:** la figura 1 identifica seis transectos/sectores de observación: P, U1, U2, J1, J2 y J3. La extracción de esta ejecución no obtuvo coordenadas exactas de las estaciones desde el dataset; no sustituirlas por coordenadas de pueblos o glaciares cercanos.
- **Límite:** el texto recuperado permitió comprobar resumen, leyendas de figuras y disponibilidad de datos/código, pero no una lectura íntegra de métodos y resultados. No añadir cifras ni generalizar el mecanismo a todos los fiordos.
- **Estado:** `PENDING_MAP` para coordenadas exactas de estaciones y revisión de métodos; candidato de reserva, sin storyboard.

### Candidato 3 — Oxidación de SO₂ y sensibilidad de las nubes a aerosoles

- **Artículo primario:** “Chemical processing of sulfur dioxide enhances cloud sensitivity to aerosols”, *Nature Geoscience*, 27-nov-2026.
- **DOI:** https://doi.org/10.1038/s41561-026-02140-9
- **Crossref:** https://api.crossref.org/works/10.1038/s41561-026-02140-9 — verificado.
- **Texto primario:** https://www.nature.com/articles/s41561-026-02140-9
- **Observación:** el resumen reporta que incluir la química de oxidación de SO₂ modifica la respuesta de las nubes a aerosoles y aumenta el albedo modelado frente al caso sin esa química.
- **Cálculo reportado en el resumen:** diferencia relativa de 29%; no se usa como claim hasta comprobar el contexto exacto en el texto completo.
- **Límite:** no se obtuvo texto completo suficiente para verificar métodos, sitios y denominador de la comparación.
- **Estado:** `PENDING_SOURCE`; no storyboard.

### Candidato 4 — Pluma deformada en el margen de la gran provincia de baja velocidad del Pacífico

- **Artículo primario:** “A growing distorted plume at the Pacific LLVP’s margin”, *Nature Geoscience*, 27-nov-2026.
- **DOI:** https://doi.org/10.1038/s41561-026-02151-6
- **Crossref:** https://api.crossref.org/works/10.1038/s41561-026-02151-6 — verificado.
- **Texto primario:** https://www.nature.com/articles/s41561-026-02151-6
- **Observación:** el resumen y la figura de ubicación describen una estructura de baja velocidad sísmica en el manto profundo.
- **Inferencia permitida:** una estructura compatible con una pluma deformada es una interpretación geofísica; no es una fotografía directa de material ascendiendo.
- **Mapa:** la figura 1 contiene la vista regional del estudio; las coordenadas finas deben tomarse de la figura/texto completo antes de redactar escenas.
- **Límite:** no se verificó el texto completo ni todos los datos de ubicación.
- **Estado:** `PENDING_SOURCE`; no storyboard.

### Candidato 5 — Interacciones m6A–proteína de unión al ARN

- **Artículo primario:** “TransRBP unravels m6A-RBP interaction and reveals its disease implications”, *Nature Communications*, 28-nov-2026.
- **DOI:** https://doi.org/10.1038/s41467-026-79776-z
- **Crossref:** https://api.crossref.org/works/10.1038/s41467-026-79776-z — verificado.
- **Texto primario:** https://www.nature.com/articles/s41467-026-79776-z
- **Observación:** el trabajo presenta un marco computacional para predecir sitios de unión de proteínas a ARN y modificaciones asociadas.
- **Límite:** no se identificó un sitio geográfico de estudio que permita construir el mapa geográfico exigido por el contrato; un diagrama de arquitectura no sustituye ese mapa.
- **Estado:** `PENDING_MAP`; no storyboard.

## 3. Rotación y disponibilidad de slots

- **29-nov:** domingo; no es día preferente para las ventanas variables. El slot fijo de 23:30 ya figura ocupado en el plan semanal de TikTok por “Cabra británica”. No se crea storyboard.
- **30-nov:** lunes; no es día preferente para la ventana de tarde. El proyecto de líquenes ya ocupa un borrador de 17:00 y no se promueve.
- **01-dic:** el slot 17:00 ya tiene borrador de diversidad/resiliencia forestal; el 07:00 de elefantes colisiona con el plan de Odiseo.
- **02-dic:** el 07:00 de minería colisiona con el plan de Odín. No se añade un sexto elemento al día: el plan principal ya contiene cuatro slots y el borrador existente consume el quinto cupo diario.

**Decisión de investigación:** conservar el candidato del Yukón como el más completo para un próximo slot libre, sujeto a revisión editorial del enfoque. No se crea storyboard anticipado ni se fuerza una fecha.

## 4. Salida del radar

- Candidatos reunidos: 5.
- DOI/Crossref y resolvedor: verificados para los 5.
- Fuente apta para desarrollo futuro: Yukón, con límites de modelo explícitos.
- Pendientes de texto completo: SO₂ y pluma del Pacífico.
- Pendiente de mapa geográfico: TransRBP.
- No duplicar en el corto plazo: pérdida de bosque, por proximidad temática con el storyboard forestal ya existente.
- **Medios:** ninguno.
- **`approved_assets`:** no se modificó ningún storyboard.
- **`export.render_status`:** sin cambios; no generado.
- **Publicación/programación:** ninguna.

## Addendum 2026-11-29 04:21 CST — reintento de feeds y respaldo oficial

Leí `scripts/tendencias.py` y sus fuentes. El script local no se ejecutó porque no quedó un checkout local del repositorio. Las consultas de los endpoints RSS mediante el lector web fallaron en la capa de recuperación; esto **no demuestra** que los feeds estén caídos:

- ScienceDaily `top/science.xml`, `top/health.xml` y `space_time.xml`: `400 Unsupported content-type: application/xml`.
- Phys.org RSS: `400 Unsupported content-type: text/xml`.
- NASA News Release RSS y Nature RSS: `400 Unsupported content-type: application/rss+xml`.
- ESA Space Science RSS: `404 Not Found`.
- UNAM Global RSS: `400 Unsupported content-type: application/rss+xml`.
- EurekAlert RSS, SINC RSS y Google Trends RSS: el lector devolvió `URL not accessible via this tool`; no se obtuvo cuerpo RSS.

Respaldo oficial consultado: páginas editoriales de Nature/Nature Geoscience para artículos primarios ya incluidos en este radar y la página HTML oficial de Google Trends México. El estudio de mercurio del Yukón conserva una distinción obligatoria: el máximo de 486% corresponde a un escenario/modelo, no a una medición de exposición humana. La señal de Google Trends `evento de El Niño de 2026-2027` aparecía con 2K+ búsquedas recientes; es señal de interés, no evidencia científica, y se descarta como tema nuevo por duplicar la cobertura previa.

Los cinco candidatos del radar se mantienen; no agregué un sexto ni cambié selección editorial. La verificación Crossref/resolvedor que figura en el radar es la del pase anterior; este reintento no ejecutó una nueva consulta Crossref. No hay slot libre confirmado frente a la producción/programación ya presente en main para 3–7 dic. No se creó storyboard ni medio.

## Addendum — revalidación de tendencias (2026-11-29)

- Se reintentaron los RSS definidos en `scripts/tendencias.py`. El lector no recuperó cuerpos RSS; los errores específicos por fuente permanecen en la sección de incidencias anterior. No se interpretó la falta de respuesta como cero resultados.
- Respaldo oficial: Google Trends HTML México, ventana de 24 horas: 251 tendencias. «evento de el niño de 2026-2027» aparece con 5K+ búsquedas, aumento indicado de 1,000% y actualización hace 16 horas. Es señal de interés, no evidencia científica. Se mantiene `NO_DUPLICAR`: el tema ya está cubierto.
  - Fuente: https://trends.google.com/trending?geo=MX
- Se conservan los cinco candidatos científicos ya documentados; no se agrega otro ni se crea storyboard porque no hay slot libre confirmado.
- Los estados Crossref/resolvedor registrados en la revisión previa se conservan sin elevarlos. En esta ejecución, las aperturas nuevas de los DOI y del endpoint JSON de Crossref no devolvieron respuesta utilizable; no se registra una nueva verificación Crossref.


## Addendum de revalidación — 2026-11-29 10:11 CST

### Feeds y respaldo de Trends

Se reintentaron las URL exactas de `scripts/tendencias.py` y el RSS de Google Trends México. El lector web devolvió:

- ScienceDaily science.xml, health.xml y space_time.xml: `400 Unsupported content-type: application/xml`.
- Phys.org RSS: `400 Unsupported content-type: text/xml`.
- NASA News Release RSS: `400 Unsupported content-type: application/rss+xml`.
- ESA Space Science RSS: `404 Not Found`.
- Nature RSS: `400 Unsupported content-type: application/rss+xml`.
- UNAM Global RSS: `400 Unsupported content-type: application/rss+xml`.
- EurekAlert y SINC: `URL not accessible via this tool`.
- Google Trends RSS México: el lector web devolvió `URL not accessible via this tool`; el lector alternativo devolvió `CRAWL_UNEXPECTED_CONTENT_TYPE`.

**Respaldo oficial:** la página HTML de Google Trends México sí se recuperó mediante el lector alternativo. La página mostraba el corte `29/11/26, 1:06 a.m.`; los primeros diez resultados recuperados estaban dominados por deportes y noticias generales. No se tomó una tendencia de búsqueda como evidencia científica ni se infirió que no existan tendencias relevantes fuera de esos diez resultados.

### DOI y selección

Se revalidaron por Crossref y resolvedor los cinco candidatos activos: Yukón, SO₂/nubes, pluma del Pacífico, TransRBP y fiordos de Groenlandia. Los cinco registros Crossref devolvieron `status=ok` con DOI/título coincidentes y los cinco DOI resolvieron a sus artículos correspondientes.

El candidato de pérdida de bosques naturales se retira de la lista activa y queda `NO_DUPLICAR` por proximidad temática con el storyboard forestal existente del 1-dic. Se sustituye por el artículo de fiordos de Groenlandia; no se crea storyboard porque faltan coordenadas exactas de los transectos y no hay slot autorizado confirmado.

### Slots

La parrilla `planes/2026-11-29_semana.md` cubre 29-nov a 5-dic. Main ya contiene producción/programación del 6 al 7-dic. No se localizó una parrilla autorizada para 8–12-dic; la ausencia de esa parrilla no se interpreta como slot libre. Se conserva el candidato Yukón como prioridad futura, sujeto a slot autorizado y revisión editorial.


## Addendum de investigación — 2026-11-29 12:04 CST

### Reintento de RSS y Google Trends

Se reintentaron las fuentes declaradas en `scripts/tendencias.py` y Google Trends México. El lector devolvió estos errores exactos:

- ScienceDaily science.xml, health.xml y space_time.xml: `400 Unsupported content-type: application/xml`.
- Phys.org RSS: `400 Unsupported content-type: text/xml`.
- NASA News Release RSS: `400 Unsupported content-type: application/rss+xml`.
- ESA Space Science RSS: `404 Not Found`.
- Nature RSS: `500 Redirected to https://idp.nature.com/authorize?response_type=cookie&client_id=grover&redirect_uri=https://www.nature.com/articles/s41561-026-02122-x; destination not accessible`.
- EurekAlert y SINC: `URL not accessible via this tool`.
- UNAM Global RSS: `400 Unsupported content-type: application/rss+xml`.
- Google Trends RSS México y página HTML de Trends: `URL not accessible via this tool`.

No se obtuvo un corte nuevo de Trends. Se conserva como último respaldo oficial el HTML recuperado en el addendum de las 10:11 CST; no se extrapola ese corte ni se inventan tendencias actuales.

### Candidato examinado fuera de la lista activa — VERIFICADO / RESERVA_ROTACIONAL

**Tetard et al., “Last glacial North Pacific oxygenation due to North Atlantic circulation changes”, Nature Geoscience (publicado 2026-11-23).** La verificación posterior corrigió el estado provisional del corte anterior:

- **Crossref:** `status=ok`; DOI `10.1038/s41561-026-02122-x`, título, tipo `journal-article` y editorial coinciden. Registro: https://api.crossref.org/works/10.1038/s41561-026-02122-x
- **Resolvedor DOI:** resuelve a la página editorial de Nature Geoscience, con título y fecha coincidentes: https://doi.org/10.1038/s41561-026-02122-x
- **Artículo primario y abierto:** https://www.nature.com/articles/s41561-026-02122-x
- **Datos asociados:** https://zenodo.org/records/21784350; el registro identifica el XLSX con ubicaciones de núcleos, censos bentónicos y reconstrucciones de oxígeno.
- **Evidencia:** reconstrucción de 55 mil años, 2,569 mediciones de foraminíferos en 11 núcleos y simulaciones del sistema terrestre. La expansión de la zona mínima de oxígeno durante episodios Dansgaard–Oeschger cálidos coexiste con contracción/reoxigenación durante episodios Heinrich y debilitamiento de la circulación atlántica. No permite reducir la respuesta futura a “calentamiento = expansión” sin considerar circulación y productividad.

Las 11 ubicaciones se transcribieron del XLSX del estudio alojado en Zenodo (archivo: https://zenodo.org/records/21784350/files/Dissolved_O2_data_from_benthic_foraminifera.xlsx?download=1). Coordenadas decimales:

| Núcleo | Latitud | Longitud | Fuente |
|---|---:|---:|---|
| MD01-2415 | 53.951500 | 149.958667 | Zenodo 21784350 |
| SO201-2-85KL | 54.394333 | 162.222333 | Zenodo 21784350; conflicto con PANGAEA 873903 |
| U1342 | 54.828333 | 176.916667 | Zenodo 21784350; cotejo PANGAEA 876177 |
| U1419 | 59.532167 | -144.133833 | Zenodo 21784350; cotejo IODP Site U1419 |
| ODP 893A | 34.287500 | -120.036667 | Zenodo 21784350; cotejo PANGAEA 831235 |
| MD02-2503 | 34.286167 | -120.036500 | Zenodo 21784350; cotejo PANGAEA 820937 |
| MD02-2504 | 34.233167 | -119.868000 | Zenodo 21784350; cotejo Biogeosciences, tabla de sitios |
| MD02-2508 | 23.465167 | -111.595667 | Zenodo 21784350; cotejo Biogeosciences, tabla de sitios |
| MD02-2519 | 22.514833 | -106.650000 | Zenodo 21784350, core de este estudio |
| M77/2-52-2 | -5.483500 | -81.450000 | Zenodo 21784350; cotejo PANGAEA 900467 |
| MD02-2529 | 8.205500 | -84.122000 | Zenodo 21784350; cotejo PANGAEA 761421 |

Se detectó una discrepancia puntual: el archivo del estudio sitúa SO201-2-85KL en 54.394333, 162.222333, mientras PANGAEA 873903 y otros registros del mismo identificador lo sitúan en 57.505000, 170.413167. No se ha determinado la causa. Para representar el conjunto del artículo se conserva el dato de su propio archivo y se mantiene `CONFLICT_SO201_PANGAEA_VS_ZENODO`; no se sustituye silenciosamente. Los otros diez puntos se mantienen según el archivo primario del estudio; los cotejos independientes disponibles no revelaron otra discrepancia.

Estado bibliográfico: `VERIFIED_CROSSREF`, `DOI_RESOLVED`; mapa: `MAP_COORDINATES_FROM_PRIMARY_DATASET_WITH_ONE_CONFLICT`.

**Decisión editorial:** se conserva como reserva, fuera de los cinco candidatos activos, por proximidad temática con Yukón y Groenlandia en la rotación marina de este corte. No se convierte en un sexto candidato activo ni desplaza la prioridad actual del Yukón. No hay slot autorizado libre confirmado; no se abre proyecto ni storyboard.


## Revalidación RSS y Google Trends — 2026-11-29 13:59 CDMX

Se reintentaron las fuentes RSS configuradas en `scripts/tendencias.py`: ScienceDaily science/health/space, Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global. Las once solicitudes RSS, incluida `https://trends.google.com/trending/rss?geo=MX`, devolvieron el error exacto `Internal Error ()` en el lector disponible. No se sustituyeron por resultados inventados.
Respaldo oficial: la página Trending Now de Google Trends México (`https://trends.google.com/trending?geo=MX&hl=es-MX`) sí fue localizable. La señal visible vuelve a ser `evento de el niño de 2026-2027` (5K+ búsquedas, crecimiento superior a 1000%, activa hace aproximadamente 20 h en la captura). Ya está registrada en este radar como `NO_DUPLICAR`; no se añadió como sexto candidato ni se cambió la selección.
Se intentó revalidar en esta pasada Crossref y el resolvedor DOI para los dos storyboards existentes (`10.1038/s41586-026-11151-w` y `10.3389/fevo.2026.1922294`); ambos endpoints devolvieron `Internal Error ()`. Se conservan las verificaciones Crossref previas registradas en los storyboards, pero esta pasada no las vuelve a acreditar. Las páginas editoriales primarias siguen siendo las referencias de lectura.
Resultado: se mantienen los cinco candidatos ya documentados; la señal de El Niño queda como demanda, no como candidato adicional ni selección editorial.


## Addendum 2026-11-29 14:26 CDMX — relectura de feeds y reservas

### Lectura de feeds y respaldo
- Se consultó la lista de fuentes definida en `scripts/tendencias.py`. La lectura RSS alternativa recuperó ScienceDaily Science/Health (actualización 29-nov, 08:37 EST), ScienceDaily Space-Time (27-nov, 05:15 EST), Phys.org (29-nov, 11:40 EST) y NASA News Release (29-nov, 05:05 UTC; el feed devolvió APOD, no un comunicado científico nuevo).
- Fallos exactos del lector alternativo: Nature RSS y Google Trends RSS → `CRAWL_UNEXPECTED_CONTENT_TYPE`; ESA Space Science, EurekAlert y SINC → `CRAWL_NOT_FOUND`. UNAM Global respondió, pero su último elemento era del 18-may-2026; se considera obsoleto para este radar.
- Google Trends México: el RSS no pudo leerse; se recuperó la página HTML oficial como respaldo. La captura mostró 251 tendencias y los primeros elementos eran deportivos/entretenimiento, sin una señal científica útil para CAPCOT.
- La lectura directa de feeds con el visor web devolvió errores 400 por tipo de contenido no admitido; Exa recuperó los feeds indicados arriba. No se afirma que se haya ejecutado localmente el script Python.

### Tres reservas nuevas — DOI y fuente primaria verificados
1. **Circuito intestino-cerebro que regula la ingestión de azúcar en Drosophila.** Nature, 25-nov-2026. DOI [10.1038/s41586-026-11315-8](https://doi.org/10.1038/s41586-026-11315-8). [Artículo primario](https://www.nature.com/articles/s41586-026-11315-8). Crossref respondió `status=ok` y el resolvedor DOI llevó al artículo de Nature. El trabajo identifica un circuito sensorial-motor que conecta detección intestinal de azúcar, neuronas IN1 y control del conducto del buche en moscas. **Límite:** resultado en Drosophila; no trasladarlo a humanos.
2. **Carga climática persistente del drenaje histórico de turberas.** Nature, 25-nov-2026. DOI [10.1038/s41586-026-11339-0](https://doi.org/10.1038/s41586-026-11339-0). [Artículo primario](https://www.nature.com/articles/s41586-026-11339-0). Crossref y resolvedor verificados. Reconstrucción global 1800–2020: forzamiento radiativo estimado de 73 mW/m² (intervalo 48–99), equivalente a 2.7% (1.8–3.6%) del forzamiento industrial acumulado. **Límite:** reconstrucción histórica/modelada; no presentarla como medición directa de cada turbera ni como predicción local.
3. **Sensado cuántico con 500 fotones mediante Fock-space confocal focusing.** Nature, 25-nov-2026. DOI [10.1038/s41586-026-11353-2](https://doi.org/10.1038/s41586-026-11353-2). [Artículo primario](https://www.nature.com/articles/s41586-026-11353-2). Crossref y resolvedor verificados. El experimento informa una ganancia de 19.20 ± 0.20 dB sobre el límite cuántico estándar con hasta 500 fotones medios en una plataforma de circuitos superconductores QED. **Límite:** resultado de esa plataforma experimental; no generalizarlo a cualquier microscopio óptico.

### Reserva pendiente de resolución
- **Aislamiento social y longevidad de obreras de abejorro.** Biology Letters, 25-nov-2026, DOI 10.1098/rsbl.2026.0384. Crossref devolvió `status=ok` y la página primaria de Royal Society es accesible; el resolvedor `doi.org` devolvió `CRAWL_LIVECRAWL_TIMEOUT`. Estado `PENDING_RESOLVER`; no se incorpora a los cinco candidatos activos.

Los cinco candidatos activos del radar anterior se conservan; estas tres investigaciones quedan como reservas, no como selección editorial. No hay slot libre confirmado y todavía falta cerrar coordenadas cartográficas respaldadas para cada reserva. No se creó storyboard ni se promovió nada a cola.


## Addendum 2026-11-29 16:24 CDMX — reintento RSS y reserva bacteriana

### Fuentes consultadas y errores de esta pasada

La configuración vigente de `scripts/tendencias.py` define diez RSS científicos y el RSS de Google Trends México. El lector disponible no pudo consumir directamente cuatro endpoints reintentados:
- Nature RSS: `400 Unsupported content-type: application/rss+xml`.
- ScienceDaily science.xml: `400 Unsupported content-type: application/xml`.
- Google Trends RSS México: `URL ... is not accessible via this tool`.
- EurekAlert RSS: `URL ... is not accessible via this tool`.

Respaldo oficial: la página HTML de Trending Now de Google Trends México sí fue localizada el 29-nov. Los términos visibles principales fueron «ciudad de méxico», «multa», «christian martinoli», «roma - monza» y «everton - liverpool»; ninguno ofrece un ángulo científico verificable. Se conservan como señal de demanda, no como evidencia ni como candidato editorial.

### Nuevo candidato observado — RESERVA / PENDING_CROSSREF_RESOLVER

**“Differential active adhesion and a capillary instability drive global eversion and dissemination of bacterial colonies”**, Stephan Wimmi et al., *Nature Physics*, publicado el 27-nov-2026.

- Página primaria identificada: https://www.nature.com/articles/s41567-026-03530-x
- DOI declarado por la página primaria: https://doi.org/10.1038/s41567-026-03530-x
- RSS/índice institucional que reproduce el registro de Nature Physics: https://www.physics.uoc.gr/en/rss-nature-physics
- **Observación del artículo:** en colonias de *Neisseria gonorrhoeae*, el agotamiento local de oxígeno reduce la actividad de los motores de pili tipo IV; el núcleo pierde cohesión relativa frente a la cubierta y puede ocurrir una evaginación global que dispersa células. El modelo identifica una inestabilidad análoga a la capilar cuando la cubierta cohesiva cae bajo un espesor crítico.
- **Límite de evidencia:** no extrapolar el mecanismo a todas las bacterias ni afirmar que el experimento demuestre transmisión o infección en humanos. El artículo indica que la dispersión podría favorecer la propagación; eso es una implicación potencial, no una medición clínica.
- **Estado bibliográfico:** la página primaria y el DOI están identificados, pero el endpoint Crossref devolvió `URL ... is not accessible via this tool` y el resolvedor DOI también devolvió `URL ... is not accessible via this tool`. Por tanto, queda `PENDING_CROSSREF_RESOLVER`; no se declara DOI verificado en esta pasada.
- **Estado editorial:** reserva nueva, no sustituye ninguno de los cinco candidatos activos. No se crea storyboard: no hay slot autorizado libre confirmado y falta cerrar Crossref/resolvedor.

No se modifican `data/*.json`, calendario, proyectos, cola, estados Grok ni medios.
