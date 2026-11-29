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

### Candidato 2 — Pérdida de bosques naturales bajo riesgos múltiples

- **Artículo primario:** “A pervasive but uneven loss of global natural forests under multi-risk exposures”, *Nature Communications*, 28-nov-2026.
- **DOI:** https://doi.org/10.1038/s41467-026-79743-8
- **Crossref:** https://api.crossref.org/works/10.1038/s41467-026-79743-8 — verificado.
- **Texto primario:** https://www.nature.com/articles/s41467-026-79743-8
- **Observación:** el resumen informa 177 millones de hectáreas de pérdida de bosque natural entre 2001 y 2020 y que cerca del 70% de la deforestación analizada ocurre en bosques fragmentados o próximos a bordes.
- **Inferencia permitida:** la fragmentación espacial importa además del área total perdida; no atribuir causalidad adicional sin leer métodos y resultados completos.
- **Mapa:** escala global, coherente con el alcance del estudio.
- **Límite:** la lectura disponible en este corte fue principalmente el resumen; no se redacta guion con detalles metodológicos no comprobados.
- **Estado:** no seleccionado para el siguiente slot por proximidad temática con el storyboard de diversidad/resiliencia forestal del 1-dic y por ausencia de slot libre.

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
