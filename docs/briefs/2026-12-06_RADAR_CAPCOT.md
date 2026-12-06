# Radar CAPCOT — 2026-12-06

**Corte:** 2026-12-06, consulta web del día.  
**Rol:** investigación/documentación; no selección editorial ni handoff.  
**Decisión:** `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`. Main ya contiene tres proyectos fechados 6-dic: Koko con render/QA/publicación, Bennu programado a 17:15 CDMX y Genovese programado a 18:00 CDMX. El control de cola del día se registra en `2026-12-06_CONTROL_COLA.md`.

## Ingesta: resultado y errores exactos

Se intentaron las diez URL RSS definidas en `scripts/tendencias.py` y Google Trends RSS México (`geo=MX`) mediante el acceso web disponible. Las diez fuentes científicas y Google Trends devolvieron literalmente **`URL is not accessible via this tool`**; no se obtuvo respuesta HTTP/XML y no se afirma que el feed esté caído en origen.

Feeds intentados:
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

**Respaldo usado:** páginas primarias de Nature / Nature Communications consultadas directamente. No se usaron notas secundarias para sostener los claims.

## Candidatos recientes

### 1. Las neuronas de la cuadrícula siguen la distancia al objetivo
- **Estudio:** “Grid cells encode distance along goal-directed trajectories during path integration in cue-rich environments”, Kuroki y Royer, *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80436-5
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-80436-5
- **OBSERVADO:** en ratones macho que corrían sobre una cinta con señales visuales, las células de cuadrícula se desacoplaron de los puntos de referencia y codificaron distancia recorrida hacia una recompensa; la actividad se reajustó al completar trayectos recompensados. El artículo compara integración de trayectoria, búsqueda en campo abierto y navegación guiada por señales.
- **INFERENCIA editorial:** el mapa neuronal puede representar una ruta hacia una meta, no únicamente la posición respecto del entorno.
- **LÍMITE:** experimento de laboratorio en ratones y tarea específica; no afirmar que demuestre cómo navegan las personas ni que toda célula de cuadrícula codifique metas.
- **DOI/Crossref:** `PENDING_CROSSREF`. La ficha del editor presenta DOI y fecha; el endpoint Crossref y el resolvedor DOI no fueron accesibles desde esta herramienta.

### 2. Las comparaciones de proteínas pueden exagerar la semejanza
- **Estudio:** “Statistical significance of protein structure alignments”, Edgar y Sahakyan, *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79924-5
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-79924-5
- **OBSERVADO:** los autores muestran que los puntajes de alineamiento estructural no siguen bien la distribución de valores extremos asumida por métodos habituales; DALI, Foldseek y TM-align pueden sobreestimar la significancia. Proponen valores p calibrados empíricamente e implementados en Reseek.
- **INFERENCIA editorial:** dos proteínas que parecen encajar no necesariamente tienen una semejanza estadística tan sólida como reporta el método.
- **LÍMITE:** el resultado trata de significancia estadística en búsquedas estructurales; no invalida todos los alineamientos ni prueba que las proteínas comparadas no sean homólogas.
- **DOI/Crossref:** `PENDING_CROSSREF`; DOI y metadatos visibles en el editor, pero no cotejados contra Crossref.

### 3. La luz estira un enlace entre hierro y óxido nítrico
- **Estudio:** “Crystallographic observation of Fe–NO bond photoactivation in a nonheme iron nitrosyl complex”, Sun et al., *Nature Communications*, publicado 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80128-0
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-80128-0
- **OBSERVADO:** la fotocristalografía bajo luz visible capturó elongación escalonada del enlace Fe–NO en un complejo cristalino no hemo; el artículo también informa estudios en solución y cálculos multiconfiguracionales.
- **INFERENCIA editorial:** la luz puede empujar una molécula a reorganizar un enlace de forma observable, cuadro a cuadro mediante difracción.
- **LÍMITE:** complejo químico modelo; no equivale a observar directamente una enzima viva ni demuestra por sí solo una ruta fisiológica completa.
- **DOI/Crossref:** `PENDING_CROSSREF`; DOI visible en el editor, cotejo Crossref pendiente.

### 4. Un anillo molecular convierte reacciones en giro dirigido
- **Estudio:** “A pillar[5]arene-based unidirectional rotary molecular motor”, Guo et al., *Nature Communications*, publicado 2026-12-04.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79844-4
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-79844-4
- **OBSERVADO:** el motor usa un andamio pillar[5]arene y un mecanismo tipo trinquete de información; acopla esterificación reversible con resolución cinética dinámica. El artículo reporta barreras de inversión conformacional distintas para estados fenol y éster, y acilación asimétrica de 92% ee.
- **INFERENCIA editorial:** una secuencia química puede sesgar movimientos moleculares aleatorios para obtener rotación en una dirección.
- **LÍMITE:** sistema sintético de laboratorio; no es una máquina biológica ni una aplicación macroscópica ya demostrada.
- **DOI/Crossref:** `PENDING_CROSSREF`; DOI visible en el editor, cotejo Crossref pendiente.

## Priorización documental, no selección editorial

1. **Células de cuadrícula:** mejor gancho visual y pregunta central; novedad del día y mecanismo espacial explicable. Requiere explicar la cinta y la recompensa sin antropomorfizar.
2. **Alineamientos de proteínas:** buen ángulo de “la estadística también puede engañar”; exige simplificar EVD, valores p y homología con mucho cuidado.
3. **Enlace Fe–NO:** observación visual fuerte y mecanismo concreto; riesgo de convertir un complejo modelo en biología general.
4. **Motor molecular:** imagen clara de trinquete químico; conceptos de quiralidad y barreras conformacionales elevan la dificultad oral.

## Estado y compuertas

- **EJECUTADO:** consulta individual de diez RSS científicos y Google Trends México; consulta de cuatro páginas primarias de Nature Communications.
- **VERIFICADO:** los cuatro artículos, fechas de publicación, DOI mostrados por el editor y claims descritos en esta ficha.
- **PENDIENTE:** cotejo DOI/Crossref/resolvedor para los cuatro candidatos. La respuesta exacta del acceso a esos endpoints fue `URL is not accessible via this tool`.
- **PENDIENTE:** ejecución real de `scripts/tendencias.py` desde runtime de repositorio; esta interfaz no ejecuta el script local.
- **NO_ASIGNAR_SLOT:** main ya contiene Koko con render/QA/publicación, Bennu a 17:15 CDMX y Genovese a 18:00 CDMX.
- **NO CREADO:** storyboard, entrada de cola, estado Grok, medios, frames, voz, audio, render ni programación.
- No se modificó `data/*.json`, main, secretos, permisos ni decisiones editoriales.

