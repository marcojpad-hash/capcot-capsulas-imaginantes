# Radar CAPCOT — 2026-12-07

**Corte:** 2026-12-07, 00:01 CDMX.  
**Rol:** investigación y documentación; no selección editorial ni handoff.  
**Decisión:** `NO_CREAR_STORYBOARD` en este run. Se identificaron candidatos recientes de fuente primaria, pero el endpoint Crossref y el resolvedor DOI no pudieron verificarse desde la herramienta disponible. Se conserva el radar; no se asigna slot ni se crea storyboard hasta cerrar esa compuerta.

## Ingesta RSS y error observado

Se intentaron las diez URL científicas definidas en `scripts/tendencias.py` y Google Trends RSS México. En cada apertura, la herramienta devolvió literalmente:

`URL is not accessible via this tool`

Fuentes:
- ScienceDaily ciencia: https://www.sciencedaily.com/rss/top/science.xml
- ScienceDaily salud: https://www.sciencedaily.com/rss/top/health.xml
- ScienceDaily espacio: https://www.sciencedaily.com/rss/space_time.xml
- Phys.org: https://phys.org/rss-feed/
- NASA: https://www.nasa.gov/news-release/feed/
- ESA: https://www.esa.int/rssfeed/Our_Activities/Space_Science
- Nature: https://www.nature.com/nature.rss
- EurekAlert: https://www.eurekalert.org/rss/news.xml
- SINC: https://www.agenciasinc.es/rss
- UNAM Global: https://unamglobal.unam.mx/feed/
- Google Trends México: https://trends.google.com/trending/rss?geo=MX

Esto describe el acceso de esta herramienta, no demuestra que los feeds estén caídos en origen. Respaldo utilizado: artículos primarios del editor Nature Communications, publicados el 6-dic-2026.

## Candidatos

### 1. Un receptor detecta lo alcalino en la mosca de la fruta
- **Estudio:** “Structural mechanism of alkaline sensation by an ionotropic taste receptor”, Chen et al., *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80086-7
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-80086-7
- **OBSERVADO:** el equipo combina estructuras cryo-EM a distintos pH y electrofisiología. Describe un canal de cloruro activado por pH alcalino en *Drosophila*; un par histidina-tirosina actúa como sensor de pH y su cambio conformacional participa en la apertura del canal.
- **INFERENCIA editorial:** el sabor alcalino en esta mosca puede explicarse por un mecanismo molecular identificable, no solo por una etiqueta sensorial.
- **LÍMITE:** no extrapolar el receptor de *Drosophila* a humanos ni afirmar que explica por sí solo toda percepción del sabor.
- **DOI/Crossref:** `PENDING_CROSSREF`. La página editorial muestra DOI y fecha; el endpoint `api.crossref.org/works/10.1038/s41467-026-80086-7` y el resolvedor no fueron accesibles: `URL is not accessible via this tool`.

### 2. El virus de Epstein-Barr aparece en más rincones del tejido amigdalino
- **Estudio:** “The spatial landscape of infectious mononucleosis tonsils”, Leahy et al., *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79962-z
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-79962-z
- **OBSERVADO:** atlas espacial de amígdalas de 11 personas con mononucleosis infecciosa; integra transcriptómica espacial e inmunofluorescencia en más de 1.2 millones de células. Reporta infección epitelial por EBV rara pero reproducible y microambientes inmunes espacialmente diferenciados.
- **INFERENCIA editorial:** observar el tejido en su arquitectura permite ver patrones que una medición agregada podría ocultar.
- **LÍMITE:** muestra de 11 personas con infección sintomática; no convertir asociaciones espaciales en causalidad ni generalizar a toda infección por EBV.
- **DOI/Crossref:** `PENDING_CROSSREF`. La página editorial muestra DOI y fecha; el endpoint `api.crossref.org/works/10.1038/s41467-026-79962-z` y el resolvedor no fueron accesibles: `URL is not accessible via this tool`.

### 3. Un hidrogel de clara de huevo funciona como bomba de protones mecánica
- **Estudio:** “Mechanically driven proton pump via carbon dots linked egg white hydrogel for piezo-protonic device”, Wu et al., *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80354-6
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-80354-6
- **OBSERVADO:** el trabajo describe un hidrogel de clara de huevo reticulado con puntos de carbono que genera protones localmente bajo estímulo mecánico y permite conducción protónica a larga distancia; los autores atribuyen parte del transporte a una contribución tipo Grotthuss.
- **INFERENCIA editorial:** una matriz basada en clara de huevo puede convertir presión mecánica en señal protónica, como principio de un dispositivo blando.
- **LÍMITE:** prototipo/material de laboratorio; no afirmar que sea un órgano artificial ni un sensor clínico listo para uso.
- **DOI/Crossref:** `PENDING_CROSSREF`. La página editorial muestra DOI y fecha; el endpoint `api.crossref.org/works/10.1038/s41467-026-80354-6` y el resolvedor no fueron accesibles: `URL is not accessible via this tool`.

### 4. Una película flexible detecta amoníaco sin batería
- **Estudio:** “Centimeter-scale, flexible, conductive metal-organic framework thin films for wireless gas-sensing system”, Jiang et al., *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80104-8
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-80104-8
- **OBSERVADO:** los autores fabrican películas flexibles Cu/Co-HHTP y las integran con un circuito NFC para detectar amoníaco; el artículo informa detección de 140 ppb y desempeño después de flexión cíclica.
- **INFERENCIA editorial:** la comunicación NFC puede alimentar/leer un parche sensor flexible sin una batería convencional en el propio parche.
- **LÍMITE:** prototipo experimental; no presentarlo como dispositivo comercial ni afirmar validación ambiental o clínica fuera de las pruebas del artículo.
- **DOI/Crossref:** `PENDING_CROSSREF`. La página editorial muestra DOI y fecha; el endpoint `api.crossref.org/works/10.1038/s41467-026-80104-8` y el resolvedor no fueron accesibles: `URL is not accessible via this tool`.

## Control de rotación y producción

- La rotación y el inventario de temas se consultaron en `main` en solo lectura. No se encontró coincidencia textual en la búsqueda del repositorio para estos cuatro títulos/temas; la búsqueda no sustituye una deduplicación semántica exhaustiva.
- La programación y producción ya presentes para el 7-dic en `main` incluyen Tsavo (render local registrado, 89.17 s, programación a las 12:00 CDMX), además de paquetes de otras series. No se duplican ni redispatchan.
- `data/*.json` permanecen sin cambios.
- No se asignó el slot fijo 23:30: primero debe cerrarse DOI/Crossref, la deduplicación completa y el control final fecha+slot contra main y programación.
- No se creó storyboard, narrative_qa, entrada de cola ni estado Grok. No se crearon medios ni se consumieron créditos.

## Estado

- **EJECUTADO:** búsqueda de cuatro artículos primarios recientes; consulta de inventario/rotación y lectura de los registros del 7-dic en main; intentos de acceso a las diez fuentes RSS científicas y Google Trends RSS.
- **VERIFICADO:** cuatro páginas editoriales muestran artículos y DOI; los cuatro endpoint Crossref y resolvedores no pudieron verificarse desde esta herramienta; existen proyectos del 7-dic con producción/programación preexistente.
- **PENDING_SOURCE:** no aplica a la identidad editorial de los cuatro artículos; sí queda pendiente la validación independiente de registro/resolución DOI necesaria para habilitar un storyboard.
- **NO_CREAR_STORYBOARD:** compuerta DOI/Crossref sin cerrar y deduplicación completa pendiente.
