# Radar CAPCOT — 2026-11-30

**Corte:** 2026-11-30 10:03, America/Mexico_City  
**Rama:** `feature/capcot-video-discovery-continuity`  
**Estado:** investigación documental; no hay storyboard nuevo autorizado.

## Fuentes de tendencias y RSS

Se leyeron las URL declaradas en `scripts/tendencias.py` mediante una ruta alternativa de consulta de solo lectura. El script local no se ejecutó. Resultados:

- **Lectura obtenida:** ScienceDaily (ciencia, salud y espacio), Phys.org, NASA y UNAM Global.
- **Desajuste de contenido:** el endpoint de NASA configurado como “News Release” devolvió elementos de APOD/Earth Observatory, no una secuencia de comunicados científicos.
- **Feed obsoleto:** UNAM Global devolvió como elemento más reciente visible uno fechado el 18-may-2026; no se usó como fuente de actualidad.
- **Errores exactos del lector alternativo:** ESA Space Science RSS — `CRAWL_NOT_FOUND`; Nature RSS — `CRAWL_UNEXPECTED_CONTENT_TYPE`; EurekAlert RSS — `CRAWL_NOT_FOUND`; Agencia SINC RSS — `CRAWL_NOT_FOUND`; Google Trends RSS México — `CRAWL_UNEXPECTED_CONTENT_TYPE`.
- **Respaldo oficial de Trends:** se consultó la página HTML de Google Trends México: https://trends.google.com/trending?geo=MX. Señales visibles: “sismo hoy” (500K+), “Popocatépetl” (5K+), “Alaska” (2K+) y “tormenta eléctrica” (2K+). Son señales de búsqueda, no confirmación de eventos ni evidencia científica. No se forzó un tema de cápsula a partir de ellas.

## Candidatos recientes

### 1. Electrolito para baterías a temperaturas extremas

- **Fecha del artículo:** 2026-11-27.
- **Fuente primaria:** Nature Nanotechnology, https://www.nature.com/articles/s41565-026-02339-2
- **DOI:** 10.1038/s41565-026-02339-2
- **Crossref:** respuesta `ok`, DOI y título coincidentes.
- **Resolvedor DOI:** respuesta obtenida; destino coincidente con el artículo.
- **Observación:** el artículo describe un electrolito de solvatación ajustada por doble catión y pruebas en módulos de ion-litio de 48 V / 30 Ah, con operación reportada hasta −50 °C.
- **Cálculo:** no se hizo cálculo propio; 48 V, 30 Ah y −50 °C son valores reportados por el artículo.
- **Inferencia:** el resultado apunta a mejorar el desempeño de una química y configuración concretas en frío extremo; no demuestra que cualquier batería comercial funcione a −50 °C.
- **Recomendación:** candidato prioritario por contraste visual y promesa clara. Antes de storyboard se necesita seleccionar un mapa pertinente y documentado; no sustituirlo por coordenadas de afiliación sin relación con el experimento.
- **Estado:** fuente primaria y DOI verificados; mapa pendiente.

### 2. Diversidad de aves y transmisión de información sobre depredadores

- **Fecha del artículo:** 2026-11-24.
- **Fuente primaria:** PLOS Biology, https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3003805
- **DOI:** 10.1371/journal.pbio.3003805
- **Crossref:** respuesta `ok`, DOI y título coincidentes.
- **Resolvedor DOI:** respuesta obtenida; destino coincidente con el artículo.
- **Observación:** el estudio compara comunidades en diez reservas naturales y utiliza reproducciones de señales con tratamientos de riqueza de especies (1, 2, 4 y 8 especies) para estudiar el flujo de información sobre depredadores.
- **Cálculo:** no se hizo cálculo propio; diez reservas y los cuatro tratamientos se transcriben del estudio.
- **Inferencia:** la diversidad puede mejorar la propagación de información de alarma dentro de las comunidades observadas; no equivale a demostrar el mismo efecto en toda comunidad de aves.
- **Recomendación:** reserva editorial con buen arco posible. No redactar hasta verificar coordenadas reales de los sitios de estudio en la fuente primaria y comprobar que el mapa no repita el tema de otros proyectos ecológicos próximos.
- **Estado:** fuente primaria y DOI verificados; mapa y rotación pendientes.

### 3. Modelo generativo de contexto largo para diseño de ARN

- **Fecha del artículo:** 2026-11-27.
- **Fuente primaria:** Nature Machine Intelligence, https://www.nature.com/articles/s42256-026-01321-w
- **DOI:** 10.1038/s42256-026-01321-w
- **Crossref:** respuesta `ok`, DOI y título coincidentes.
- **Resolvedor DOI:** respuesta obtenida; destino coincidente con el artículo.
- **Observación:** el artículo presenta EVA, entrenado con 114 millones de secuencias de ARN de longitud completa y contexto de hasta 8.192 tokens; informa resultados de referencia en siete de nueve tareas y validaciones experimentales de aptámeros.
- **Cálculo:** no se hizo cálculo propio; 114 millones, 8.192 y siete de nueve son cifras reportadas por el artículo.
- **Inferencia:** el modelo amplía el contexto disponible para diseñar secuencias; los resultados experimentales descritos no equivalen a terapias listas para uso clínico.
- **Recomendación:** reserva de actualidad tecnológica, pero la historia necesita explicar con precisión qué se diseñó y qué se validó. No inventar una localización geográfica para satisfacer el requisito de mapa.
- **Estado:** fuente primaria y DOI verificados; mapa narrativamente pertinente pendiente.

### 4. Membrana interbacteriana compartida en el cordón micobacteriano

- **Fecha del registro:** 2026-11-24.
- **Fuente primaria identificada:** Cell, https://www.cell.com/cell/fulltext/S0092-8674(26)01347-4
- **DOI:** 10.1016/j.cell.2026.11.002
- **Crossref:** respuesta `ok`, DOI y título coincidentes.
- **Resolvedor DOI:** la consulta agotó tiempo de espera; la página primaria no pudo inspeccionarse en esta pasada.
- **Observación:** el título y el registro bibliográfico describen una membrana interbacteriana compartida asociada al cordón micobacteriano.
- **Cálculo:** ninguno.
- **Inferencia:** no se infieren consecuencias clínicas, resistencia ni aplicaciones terapéuticas a partir del título.
- **Recomendación:** mantener en reserva hasta recuperar e inspeccionar el texto primario y delimitar exactamente el hallazgo.
- **Estado:** `PENDING_SOURCE` para desarrollo editorial; Crossref verificado, resolución y lectura primaria pendientes.

### 5. Imagen de luminiscencia retardada activada por peroxinitrito

- **Fecha del registro:** 2026-11-27.
- **Fuente primaria identificada:** Advanced Materials, https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.75854
- **DOI:** 10.1002/adma.75854
- **Crossref:** respuesta `ok`, DOI y título coincidentes.
- **Resolvedor DOI:** la consulta agotó tiempo de espera; la página primaria no pudo inspeccionarse en esta pasada.
- **Observación:** el registro bibliográfico describe una técnica de imagen de luminiscencia retardada activada por peroxinitrito, aplicada a modelos murinos en movimiento.
- **Cálculo:** ninguno; no se reutilizan cifras de agregadores secundarios.
- **Inferencia:** un resultado en ratones no constituye diagnóstico humano ni prueba clínica.
- **Recomendación:** mantener en reserva hasta inspeccionar el artículo primario y comprobar modelo, límites y métricas exactas.
- **Estado:** `PENDING_SOURCE` para desarrollo editorial; Crossref verificado, resolución y lectura primaria pendientes.

## Selección y compuertas

1. Prioridad documental: electrolito de batería; reserva: comunidad de aves; segunda reserva: diseño de ARN.
2. Los candidatos 4 y 5 permanecen `PENDING_SOURCE`; no se desarrollan.
3. No se creó storyboard. La parrilla de `main` para 2026-11-30 ya contiene cinco cápsulas; 07:00 está ocupado por Tiresias y 17:00 sería una sexta cápsula. No hay slot libre autorizado.
4. Los requisitos de mapa con coordenadas reales siguen siendo una compuerta independiente para los candidatos 1–3.
5. No se crearon medios, frames, imágenes, voz, audio, video, renders ni placeholders; no se consumieron créditos ni se publicó o programó contenido.


## Revalidación técnica de RSS y Trends — 2026-11-30 12:01 CDMX

Se intentó una segunda lectura de las diez fuentes de `scripts/tendencias.py` y del RSS de Trends México mediante el lector web alternativo. Los errores siguientes pertenecen a ese lector; no se atribuyen a una ejecución del script local:

- ScienceDaily ciencia, salud y espacio: `(400) Unsupported content-type: application/xml`.
- Phys.org: `(400) Unsupported content-type: text/xml`.
- NASA News Release: `(400) Unsupported content-type: application/rss+xml`.
- ESA Space Science: `404 Not Found`.
- Nature: `(400) Unsupported content-type: application/rss+xml`.
- EurekAlert y Agencia SINC: `URL ... is not accessible via this tool.`
- UNAM Global: `(400) Unsupported content-type: application/rss+xml`.
- Google Trends RSS México: `URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool.`

**Respaldo oficial consultado:** la página HTML de Google Trends México abrió correctamente: https://trends.google.com/trending?geo=MX. Indicó México, últimas 24 horas y 253 tendencias; entre las señales visibles estaban “sismo hoy” (500K+), “Popocatépetl” (5K+) y “tormenta eléctrica” (2K+). Son señales de búsqueda, no confirmación de un evento ni evidencia científica; no se derivó un storyboard de ellas.

Los endpoints directos de Crossref y doi.org para los tres candidatos ya verificados en la pasada anterior tampoco fueron accesibles por este lector alternativo. Se conserva el estado previo documentado (Crossref/resolvedor verificados para candidatos 1–3) sin presentarlo como una nueva verificación en esta pasada. Los candidatos 4–5 siguen `PENDING_SOURCE`; no se añadieron candidatos ni se cambió la selección.


## Revalidación de fuentes y Trends — 2026-11-30 13:58 CDMX

- Se reintentó la lectura de las diez fuentes RSS definidas en `scripts/tendencias.py` y de Google Trends RSS México. El lector web reprodujo los errores de contenido/tipo y acceso registrados en la sección de 12:01; no se obtuvo ni se afirmó haber parseado XML. El script local no se ejecutó.
- **Respaldo oficial:** abrió `https://trends.google.com/trending?geo=MX`, México, últimas 24 horas, 233 tendencias. Entre las señales visibles: Guadalajara–Pachuca (1M+), “sismo hoy” (500K+), Chivas–Monterrey (200K+), México Sub-17–Argentina (100K+), “Cyber Monday” (10K+) y “tormenta eléctrica” (5K+). Son consultas de búsqueda, no confirmación de sucesos ni evidencia científica; ninguna se convirtió en claim o storyboard.
- Se detectó fuera del shortlist el artículo primario de Nature Medicine **“Integrated wastewater and clinical genomic surveillance for high-resolution tracking of measles virus evolution and transmission”**, publicado el 26-nov-2026, DOI declarado `10.1038/s41591-026-04754-3`, URL `https://www.nature.com/articles/s41591-026-04754-3`. No se incorpora a los cinco candidatos: el lector devolvió `URL https://api.crossref.org/works/10.1038/s41591-026-04754-3 is not accessible via this tool`, el mismo error para `https://doi.org/10.1038/s41591-026-04754-3`, y la página primaria redirigió a `idp.nature.com/authorize` con error 500. No se verificaron el DOI por resolvedor, las afirmaciones completas ni coordenadas/mapa. Estado: `PENDING_SOURCE`.
- La shortlist de cinco candidatos y su priorización previa permanecen sin cambios. No hay slot autorizado libre para desarrollar storyboard; no se creó uno.


## Snapshot de respaldo Google Trends — 2026-11-30 16:05 CDMX

La página oficial de Google Trends mostró México, últimas 24 horas, 214 tendencias (página 1–25 de 214). Entre las señales visibles: «sismo hoy» (500K+, iniciado hace 8 h), «tormenta eléctrica» (10K+, hace 9 h), «cambio climático» (1K+, hace 7 h) e «importación» (5K+, hace 4 h); la lista está dominada por búsquedas deportivas y de actualidad. Son señales de búsqueda, no confirmación de sucesos ni evidencia científica. No se convirtió ninguna en claim ni storyboard.

El lector web volvió a rechazar los RSS XML con los errores de tipo de contenido/acceso ya documentados a las 12:01 y 13:58; el script local `scripts/tendencias.py` no se ejecutó en esta pasada. La shortlist de cinco candidatos permanece intacta; no hay slot autorizado libre y no se creó storyboard.


## Revalidación de RSS, DOI y Trends — 2026-11-30 17:56 CDMX

Se volvió a solicitar la lectura de las diez fuentes de `scripts/tendencias.py` y Google Trends RSS México mediante el lector web alternativo. La respuesta por lotes no expuso cada resultado individual; los errores exactos por fuente que siguen disponibles son los documentados en las pasadas de 12:01 y 13:58. Describen la limitación de este lector y no demuestran por sí solos que los servicios RSS estén caídos. El script local `scripts/tendencias.py` no se ejecutó en esta pasada.

- ScienceDaily ciencia, salud y espacio (tres endpoints): `(400) Unsupported content-type: application/xml`.
- Phys.org: `(400) Unsupported content-type: text/xml`.
- NASA News Release: `(400) Unsupported content-type: application/rss+xml`.
- ESA Space Science: `404 Not Found`.
- Nature: `(400) Unsupported content-type: application/rss+xml`.
- EurekAlert, Agencia SINC y Google Trends RSS México: `URL ... is not accessible via this tool`.
- UNAM Global: `(400) Unsupported content-type: application/rss+xml`.

**Respaldo oficial:** abrió la página HTML de Google Trends México, últimas 24 horas, con **217 tendencias**. Entre las señales visibles: Guadalajara–Pachuca (1M+), «sismo hoy» (500K+), «tormenta eléctrica» (10K+), «cambio climático» (2K+) e «importación» (10K+). Son búsquedas, no confirmación de sucesos ni evidencia científica; no se convirtieron en claims.

El reintento por lotes de Crossref/doi.org no produjo una respuesta individual legible para los diez endpoints, así que no se atribuye un resultado a todos. Verificación individual visible en esta pasada: `https://api.crossref.org/works/10.1038/s41565-026-02339-2` devolvió `URL ... is not accessible via this tool`; `https://doi.org/10.1016/j.cell.2026.11.002` devolvió `403 Forbidden`. Ninguno de esos errores demuestra DOI inválido. Se conserva la evidencia previa de Crossref/resolvedor para los candidatos 1–3 sin presentarla como verificación nueva; los candidatos 4–5 permanecen `PENDING_SOURCE`. No se añadieron candidatos ni se cambió la selección.

La shortlist de cinco candidatos permanece intacta. No hay slot autorizado libre para desarrollar storyboard; no se creó storyboard ni medio.


## Revalidación de cierre 2026-11-30 20:05 CDMX

### Fuentes de tendencias: errores exactos y respaldo

Se reintentaron los RSS definidos en `scripts/tendencias.py` y Google Trends RSS México. Resultados de esta pasada:

- ScienceDaily `top/science.xml`, `top/health.xml`, `space_time.xml`: `CRAWL_UNEXPECTED_CONTENT_TYPE: 400: text/html`.
- Phys.org `rss-feed/`: `CRAWL_UNEXPECTED_CONTENT_TYPE: 400: text/html`.
- NASA `news-release/feed/`: `CRAWL_UNEXPECTED_CONTENT_TYPE: 400: text/html`.
- ESA `Our_Activities/Space_Science`: `404 Not Found`.
- Nature `nature.rss`: `CRAWL_UNEXPECTED_CONTENT_TYPE: 400: text/html`.
- EurekAlert `rss/news.xml`, Agencia SINC `/rss` y Google Trends RSS México: `CRAWL_LIVECRAWL_FALLBACK_FAILED`.
- UNAM Global `/feed/`: `CRAWL_UNEXPECTED_CONTENT_TYPE: 400: text/html`.

**Respaldo oficial:** la página HTML de Google Trends México abrió correctamente en `https://trends.google.com/trending?geo=MX` (200 tendencias, 25 resultados visibles). Ningún término de Trends se elevó a afirmación científica sin fuente primaria.

### Shortlist vigente — cinco candidatos

Los candidatos 1–3 del corte anterior se conservan sin cambios. Se actualiza el cuarto y se sustituye el quinto por una fuente primaria más accesible:

4. **A shared interbacterial membrane underlies mycobacterial cording** — *Cell*, 24-nov-2026. DOI `10.1016/j.cell.2026.11.002`. Crossref devuelve `status=ok` y coincide título/DOI. Se leyó la página editorial primaria. **Corrección mecánica:** el PII editorial correcto es `S0092-8674(26)01347-4`; se corrigió el enlace anterior que terminaba en `01302-3`. El estudio describe cómo la división por snapping genera una membrana interbacteriana compartida y cómo esa estructura se relaciona con el cordaje micobacteriano; no convertirlo en una afirmación clínica ni en una promesa terapéutica. Fuente primaria: [Cell](https://www.cell.com/cell/fulltext/S0092-8674(26)01347-4). Crossref: [registro DOI](https://api.crossref.org/works/10.1016%2Fj.cell.2026.11.002). El acceso directo a `doi.org` devolvió 403 en esta sesión; la coincidencia Crossref–editorial sí quedó verificada.

5. **Exploring nonlinear body oscillations for natural quadruped gaits** — *Nature Machine Intelligence*, 27-nov-2026. DOI `10.1038/s42256-026-01320-x`. Crossref devuelve `status=ok` y coincide título/DOI; página editorial primaria leída. El trabajo estudia modos de oscilación corporal no lineales para producir patrones de marcha cuadrúpeda en un robot; no generalizar el resultado a locomoción animal ni a robots comerciales. Fuente primaria: [Nature Machine Intelligence](https://www.nature.com/articles/s42256-026-01320-x). Crossref: [registro DOI](https://api.crossref.org/works/10.1038%2Fs42256-026-01320-x).

### Reservas, fuera de los cinco candidatos principales

- **Peroxynitrite-Activated Afterglow Imaging...** — DOI `10.1002/adma.75854`. Crossref devuelve `status=ok`, pero el artículo primario de Wiley no pudo recuperarse en esta pasada (timeout); PubMed no sustituye la lectura de la fuente primaria. Permanece `PENDING_SOURCE`; no storyboard.
- **Generating proteins with computationally predicted functions and multiple states via multimodal diffusion (ProDiT)** — *Nature Machine Intelligence*, 27-nov-2026, DOI `10.1038/s42256-026-01329-2`. Crossref y página editorial primaria coinciden. Reserva técnica: distinguir siempre funciones predichas computacionalmente de validación experimental; no se incorpora al top 5 de esta rotación.

No se creó storyboard nuevo: los slots autorizados del 30-nov están ocupados o en conflicto, según la auditoría de cola. No se modificó ningún `data/*.json`.


## Revalidación de cierre — 2026-11-30 22:59 CDMX

### RSS y Google Trends

Se reintentaron las diez fuentes RSS declaradas en `scripts/tendencias.py` y Google Trends RSS México. La ruta HTTP del contenedor devolvió en los once endpoints el mismo error exacto: `urllib.error.URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. Es un fallo DNS del ejecutor; no demuestra que los servidores de las fuentes estén caídos. El lector web tampoco entregó cuerpos XML parseables en esta pasada.

Respaldo oficial: la página HTML de Google Trends México abrió correctamente: https://trends.google.com/trending?geo=MX (188 tendencias totales, 25 visibles). «sismo hoy» apareció entre las señales visibles; no se elevó ningún término de Trends a afirmación científica ni a candidato sin fuente primaria.

### Novedades evaluadas; shortlist principal sin cambios

1. **Ozone hole one of the largest in decades** — ESA, 26-nov-2026. Fuente oficial: https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/copernicus/sentinel-5p/ozone-hole-one-of-the-largest-in-decades. Contraste de datos: Copernicus Atmosphere Monitoring Service, https://atmosphere.copernicus.eu/monitoring-ozone-layer. La ESA reporta 27.3 millones km² el 20-sep-2026, 31% por encima del promedio de 20 años para esa fecha; la profundidad permaneció cerca del promedio y la recuperación de largo plazo sigue en curso. No hay DOI porque es una actualización oficial de observación/monitorización, no un artículo de revista. **RESERVA_APTA_URL_PRIMARIA**. La narración debe distinguir extensión de profundidad y variabilidad interanual.

2. **BepiColombo safely in Mercury orbit despite unexpected challenge** — ESA, 23-nov-2026. Fuente oficial: https://www.esa.int/et/articles/about-us/directorates/operations/bepicolombo-safely-in-mercury-orbit-despite-unexpected-challenge. La inserción orbital ocurrió el 21-nov; el encendido terminó antes de lo previsto tras un problema de software, pero la nave quedó en órbita estable y logró aproximadamente 77% del cambio de velocidad planeado. La separación de orbitadores estaba prevista para 9-dic (10-dic en Japón) y las operaciones científicas para abril de 2027. No hay DOI: es una actualización operacional de misión, no un artículo de resultados científicos. **RESERVA_MISION_OFICIAL**; no presentar el incidente como fallo de la misión ni anticipar resultados científicos.

3. **Loss of ancient crustal reservoirs marks a shift in Earth's geodynamic regime** — cobertura de 28-nov-2026, DOI citado: `10.1098/rspa.2026.0587`. La página primaria de Royal Society no pudo leerse; el endpoint Crossref no fue accesible y el resolvedor DOI devolvió 403. **PENDING_SOURCE** hasta verificar el registro Crossref y leer la fuente primaria. No storyboard.

4. **Euclid breaks own quasar record by 40 million years** — ESA, 24-nov-2026; DOI localizado `10.1051/0004-6361/202662243`. **NO_DUPLICAR**: ya existe `2026-11-15_dato-quasar-pareja-cosmic-dawn` («Dos cuásares casi se tocan»). No se reabre ese tema ni se crea otro storyboard.

5. **Hera reveals stadium-sized asteroid crater from spacecraft impact** — ESA, 25-nov-2026. **NO_DUPLICAR**: ya existe el paquete `cola/entrada/2026-11-16_hera-didymos/storyboard.json` («Hera llega a ver el golpe de DART»).

6. Los titulares recientes de ScienceDaily sobre el dispositivo neuronal de Princeton y la goma xantana no se cuentan como investigación recién publicada: los artículos originales citados datan de 23-abr-2026 y 15-abr-2026, respectivamente. El segundo es un estudio en ratas; no extrapolarlo a personas.

La shortlist principal de cinco candidatos se conserva. Las novedades anteriores no desplazan candidatos ya verificados: una es reserva de datos oficiales, otra es actualización de misión, una permanece PENDING_SOURCE y dos duplican temas ya presentes. No se creó storyboard ni medio.


## Revalidación de cierre — 2026-11-30 23:57 CDMX

### RSS y Google Trends

Se recuperaron cuerpos RSS mediante una ruta alternativa para ScienceDaily (ciencia, salud y espacio), Phys.org, NASA News Release y UNAM Global. El feed de NASA no funciona como radar de comunicados científicos: los elementos visibles fueron una imagen de Hubble, APOD y Earth Observatory. UNAM Global conserva como elemento más reciente visible uno fechado el 18-may-2026; no se usó como actualidad.

Errores exactos de la ruta alternativa:
- ESA Space Science: `CRAWL_NOT_FOUND`.
- Nature RSS: `CRAWL_UNEXPECTED_CONTENT_TYPE`.
- EurekAlert: `CRAWL_NOT_FOUND`.
- Agencia SINC: `CRAWL_NOT_FOUND`.
- Google Trends RSS México: `CRAWL_UNEXPECTED_CONTENT_TYPE`.

El respaldo oficial HTML de Google Trends abrió correctamente: https://trends.google.com/trending?geo=MX. México, últimas 24 horas, 189 tendencias; entre las visibles: «sismo hoy» (500K+), «México sub-17 - Argentina sub-17» (100K+), «importación» (20K+), «diciembre» (20K+) y «luna» (2K+). Son señales de búsqueda, no evidencia científica ni confirmación de eventos. Ninguna se convirtió en claim.

### Dos reservas nuevas con fuente primaria y DOI verificados

1. **Supramolecular protein block copolymers encode presynaptic active-zone nanolattices** — *Nature Nanotechnology*, 27-nov-2026. DOI `10.1038/s41565-026-02340-9`. Fuente primaria: https://www.nature.com/articles/s41565-026-02340-9. Crossref respondió `status=ok`, con título y DOI coincidentes; el resolvedor DOI llegó al artículo.
   - **Observación:** ELKS y RIM forman nanodominios periódicos al reconstituirse en células no neuronales; los puntos ELKS miden aproximadamente 60 nm y el espaciamiento típico de la red es de 130 nm. Cambiar la proporción de proteínas o incorporar proteínas cliente modifica el espaciamiento y la morfología.
   - **Cálculo:** ninguno; las medidas se transcriben del artículo.
   - **Inferencia:** el trabajo identifica reglas de autoorganización de una arquitectura presináptica; no demuestra una función neuronal programable ni una aplicación clínica.
   - **Recomendación:** `RESERVA_VERIFICADA`. Tiene buen potencial visual, pero el mapa geográfico aún no es narrativamente pertinente; no forzar coordenadas de afiliación.

2. **Molecular locking of lithium ions for improved efficiency and stability of perovskite solar cells** — *Nature Energy*, 27-nov-2026. DOI `10.1038/s41560-026-02173-9`. Fuente primaria: https://www.nature.com/articles/s41560-026-02173-9. Crossref respondió `status=ok`, con título y DOI coincidentes; el resolvedor DOI llegó al artículo.
   - **Observación:** moléculas fosfonato con cadenas ciano coordinan litio en dos sitios y estabilizan el entorno dopante de la capa Spiro-OMeTAD. Las celdas optimizadas reportan 26.73% de eficiencia máxima; retuvieron 95% tras 1,000 h de seguimiento en punto de máxima potencia, 95% tras 1,000 h a 85 °C y 91% tras 1,600 h bajo polarización de 1.5 V.
   - **Cálculo:** ninguno; cifras reportadas por el artículo.
   - **Inferencia:** el resultado corresponde a la formulación y pruebas descritas; no demuestra estabilidad de todas las celdas de perovskita ni rendimiento de campo.
   - **Recomendación:** `RESERVA_VERIFICADA`. Es distinto del electrolito para baterías de frío, aunque comparte el eje editorial de litio/materiales energéticos. Mapa del sitio experimental aún por verificar; no usar afiliaciones como sustituto.

### Correcciones de ventana y descarte de titulares reciclados

- **Loss of ancient crustal reservoirs marks a shift in Earth's geodynamic regime**, DOI `10.1098/rspa.2026.0587`: Crossref devolvió `status=ok` y el resolvedor llegó al registro con resumen. La publicación impresa figura el 04-nov-2026 y la publicación en línea el 11-nov-2026; la página editorial directa agotó tiempo de espera. Se corrige el estado anterior `PENDING_SOURCE` a `DOI_Y_RESUMEN_VERIFICADOS_FUERA_DE_VENTANA`: la cobertura de 28-nov no convierte el artículo en una investigación publicada en los últimos siete días.
- **Denoised vibrometry reveals noncanonical filtering at the apex of the cochlea**, DOI `10.1126/sciadv.aei4634`: Crossref y resolvedor coinciden; publicación 20-nov-2026. La nota de ScienceDaily del 30-nov es cobertura posterior, no publicación nueva. Fuera de la ventana de siete días; además, los experimentos fueron en cobayas, no en personas.
- **Enhancing Safety and Crashworthiness of Vehicles Using Composite Metal Foam**, DOI `10.3390/jcs10090474`: publicación 03-sep-2026; la nota del 30-nov no es una investigación nueva. El resultado compara modelos de elementos finitos; no son pruebas de choque en vehículos reales.
- **Revised dust content and grain size of exposed water ice at the North Pole of Mars**, DOI `10.1038/s44453-026-00054-9`: publicación 08-sep-2026; fuera de ventana.
- **Evolutionary drivers of encephalization and facial reduction in the genus Homo**, DOI `10.1038/s41467-026-74739-w`: Crossref/resolvedor confirman publicación 06-jul-2026; fuera de ventana.
- **Engineering pH-Responsive trans-Ferulic Acid/κ-Carrageenan Beads...**, DOI `10.1021/acsomega.6c01871`: Crossref/resolvedor confirman publicación 26-oct-2026; la nota institucional del 23-nov y la nota de Phys.org del 30-nov no son la fecha del artículo. Fuera de ventana.
- La nota «600 years of collective happiness research» no se incorpora: no se verificó un artículo primario/DOI en esta pasada y no debe interpretarse «600 years» como una serie longitudinal de datos.

La shortlist principal de cinco candidatos no cambia. Las dos reservas nuevas quedan verificadas, pero no desplazan la selección ni autorizan storyboard. No hay slot libre autorizado para el 30-nov; no se creó storyboard ni medio.
