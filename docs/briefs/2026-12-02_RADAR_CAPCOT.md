# RADAR CAPCOT — 2026-12-02

**Corte:** 2026-12-02, 05:00 CDMX. **Rama:** `feature/capcot-video-discovery-continuity`.  
**Estado:** cinco candidatos documentados; ninguno seleccionado ni asignado a slot. No se crea storyboard hasta reconciliar la parrilla y confirmar un slot libre.

## Ingesta y calidad de fuentes

Se leyó `scripts/tendencias.py` y se consultaron los feeds definidos. La lectura de RSS por el respaldo de consulta devolvió:

- **Accesibles:** ScienceDaily (science, health y space-time), Phys.org y NASA.
- **Errores exactos:** Google Trends RSS y Nature RSS: `CRAWL_UNEXPECTED_CONTENT_TYPE`; ESA Space Science, EurekAlert y SINC: `CRAWL_NOT_FOUND`.
- **UNAM Global:** accesible, pero el último elemento recuperado es del 18-may-2026; se considera obsoleto para este radar.
- La ejecución local de `scripts/tendencias.py` no se hizo: el contenedor no pudo resolver GitHub (`fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com`). No se presenta como una ejecución del script.

**Google Trends México:** el RSS falló con `CRAWL_UNEXPECTED_CONTENT_TYPE`. Se consultó la página HTML oficial como respaldo; devolvió 25 filas visibles, mayoritariamente entretenimiento, deporte, clima y actualidad, sin una tendencia científica clara que justifique un guion. La página mostraba 06:08 a. m., posterior a la marca de 05:00 de este corte; por esa discrepancia no se atribuye esa hora como sello fiable ni se afirma un total de tendencias activas.

**Descartes de ingesta:** la nota de ScienceDaily sobre patatas en suelo lunar se excluye como novedad porque el estudio primario es del 19-nov, fuera de la ventana de siete días. El titular de semiconductores fluorados no se incorpora: en esta pasada no quedó identificada una fuente primaria exacta. No se convierten titulares secundarios en afirmaciones.

## Candidatos priorizados

### 1. Mutación, deriva y selección del ADN mitocondrial humano

- **Primaria:** Nature Genetics, 02-dic-2026. [Artículo](https://www.nature.com/articles/s41588-026-02858-7). **DOI:** [10.1038/s41588-026-02858-7](https://doi.org/10.1038/s41588-026-02858-7). Crossref REST: `status=ok`, título y DOI coincidentes.
- **Observación:** el estudio analiza 4,049 colonias derivadas de células individuales hematopoyéticas de 12 personas y 3,831 genomas adicionales de distintos tejidos. En las células madre/progenitoras hematopoyéticas adultas estima una replicación del ADN mitocondrial cada 4–18 semanas y una acumulación de alrededor de 0.008 mutaciones puntuales por genoma y año. La selección depende de la heteroplasmia: el trabajo reporta selección positiva por debajo de aproximadamente 20% y negativa por encima en ese sistema.
- **Cálculo:** las tasas y ventanas anteriores son resultados estimados por los autores; no se recalculan ni extrapolan a todas las células.
- **Inferencia:** el ADN mitocondrial funciona como una población evolutiva dinámica dentro de las células; mutación, deriva y selección cambian qué variantes persisten.
- **Límite:** no demuestra que esas mutaciones causen por sí solas el envejecimiento humano ni que la frecuencia observada en células hematopoyéticas se aplique a todos los tejidos. La muestra de colonias procede de 12 individuos.
- **Recomendación:** prioridad alta. Gancho posible: «Tus mitocondrias no se quedan quietas». Explicar que la ventana de 4–18 semanas corresponde al sistema hematopoyético estudiado, no a cada célula del cuerpo.

### 2. El potencial de inundación en la cuenca del Indo

- **Primaria:** Environmental Research Letters / IOP Publishing, publicación en línea 02-dic-2026. [Artículo del editor](https://iopscience.iop.org/article/10.1088/1748-9326/aec0b7). **DOI:** [10.1088/1748-9326/aec0b7](https://doi.org/10.1088/1748-9326/aec0b7). Crossref REST: `status=ok`, título y DOI coincidentes. El registro Crossref muestra fecha de impresión 14-dic-2026; se conserva separada de la fecha de publicación en línea indicada por el editor.
- **Observación:** el estudio estima un aumento de humedad atmosférica en cerca de 79% de la cuenca (aprox. 874,000 km²), en contraste con tendencias de secado anteriores. Los autores atribuyen parte importante de ese cambio a la reducción de la demanda evaporativa atmosférica y estudian cómo la expansión del riego puede sumarse a las tendencias climáticas.
- **Cálculo:** el porcentaje de superficie y la contribución de la demanda evaporativa son resultados del análisis de los autores; no son una predicción de inundaciones puntuales.
- **Inferencia:** la combinación de precipitación, menor demanda evaporativa y riego puede mantener suelos y atmósfera más húmedos y aumentar el potencial de peligro por inundación.
- **Límite:** potencial de peligro no equivale a atribuir una inundación concreta ni a pronosticar fecha, lugar o víctimas. La explicación incluye análisis y modelización, no una demostración de que cada evento futuro tendrá esa causa.
- **Recomendación:** prioridad media-alta. Gancho posible: «El riego también cambia las inundaciones». Mantener explícita la diferencia entre tendencia hidrológica y evento individual.

### 3. El sistema progenitor de la supernova Iax 2024vjm

- **Primaria:** Nature Astronomy, 26-nov-2026. [Artículo](https://www.nature.com/articles/s41550-026-03024-z). **DOI:** [10.1038/s41550-026-03024-z](https://doi.org/10.1038/s41550-026-03024-z). Crossref REST: `status=ok`, título y DOI coincidentes.
- **Observación:** las imágenes de Euclid anteriores a la explosión no muestran una fuente puntual identificable en la posición de la supernova; el estudio fija un límite superior al brillo del sistema progenitor y analiza las propiedades del evento Iax.
- **Cálculo:** el límite de brillo es una restricción observacional del artículo, no una detección de la estrella progenitora ni de un remanente.
- **Inferencia:** los resultados restringen qué sistemas de enanas blancas pueden producir una supernova Iax tenue. La idea de que una enana blanca sobreviva a una explosión parcial es una interpretación de modelos, no una observación directa de una superviviente en este estudio.
- **Límite:** no decir «Euclid fotografió una enana blanca superviviente». La fuente primaria informa ausencia de detección puntual previa y un límite de brillo.
- **Recomendación:** prioridad media-alta por su fuerza visual, con el límite observacional en el centro del relato. Gancho posible: «La estrella que no apareció».

### 4. Producción de cemento mediante una ruta de fase líquida

- **Primaria:** Nature, 25-nov-2026. [Artículo](https://www.nature.com/articles/s41586-026-11313-w). **DOI:** [10.1038/s41586-026-11313-w](https://doi.org/10.1038/s41586-026-11313-w). Crossref REST: `status=ok`, título y DOI coincidentes.
- **Observación:** los autores presentan una ruta de producción de fases de clínker mediante plasma de carbono generado por microondas, con temperaturas reportadas de hasta aproximadamente 2,400 °C y tiempos de proceso mucho menores que los de la ruta convencional. También estudian el reprocesamiento de pasta de concreto hidratada.
- **Cálculo:** temperatura y tiempos son condiciones experimentales reportadas, no una estimación de costo industrial.
- **Inferencia:** la ruta podría abrir una alternativa de proceso para fabricar o recuperar materiales cementicios.
- **Límite:** no equivale a cemento de cero emisiones, ni demuestra operación comercial a escala industrial o costo competitivo.
- **Recomendación:** prioridad alta por la conexión entre concreto usado y nuevo material. Gancho posible: «¿Se puede rehacer el cemento?».

### 5. Circuito intestino-cerebro que regula la ingestión de azúcar en Drosophila

- **Primaria:** Nature, 25-nov-2026. [Artículo](https://www.nature.com/articles/s41586-026-11315-8). **DOI:** [10.1038/s41586-026-11315-8](https://doi.org/10.1038/s41586-026-11315-8). Crossref REST: `status=ok`, título y DOI coincidentes.
- **Observación:** el trabajo describe un circuito sensorial-motor en moscas de la fruta: señales intestinales relacionadas con el azúcar modulan neuronas motoras que controlan el paso del alimento por el buche.
- **Cálculo:** no se añade una cifra propia; se conserva la secuencia funcional descrita por el artículo.
- **Inferencia:** la ingestión no depende solo del sabor detectado en la boca; señales internas pueden ajustar el movimiento del alimento durante la comida.
- **Límite:** es un circuito estudiado en Drosophila. No prueba que exista el mismo mecanismo ni la misma función en humanos.
- **Recomendación:** prioridad media-alta. Gancho posible: «El intestino también decide».

## Verificación DOI y estado editorial

Los cinco DOI anteriores se consultaron individualmente en `api.crossref.org/works/{doi}`; las cinco respuestas devolvieron `status=ok` y metadatos compatibles con los títulos de las páginas editoriales. La verificación Crossref queda **VERIFICADA** para estos cinco candidatos. No se confunde esa verificación bibliográfica con QA narrativo ni con validación estructural.

## Rotación, slot y decisión

- `data/rotacion.json`: 39 registros; último 21-nov-2026.
- `data/temas_del_dia.json`: última fecha 28-oct-2026.
- `data/estilos_usados.json`: 32 registros; último proyecto 09-nov-2026.
- `main/planes/2026-11-29_semana.md` reserva Odín a las 07:00 del 02-dic (ID `Cgh3iGoZp4M`). El borrador `2026-12-02_mineria-pm25-regional` de feature también ocupa 07:00; se conserva `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. La ventana de 17:00 no queda liberada por el solo hecho de que el radar tenga candidatos.
- **Decisión:** los cinco quedan como `PROPUESTA_NO_SELECCIONADA`; no se asigna `fecha_objetivo + slot_local`, no se crea storyboard y no se altera rotación ni `data/*.json`.

No se generaron imágenes, frames, voz, audio, video, renders ni placeholders. No se creó entrada de cola, no se programó ni publicó, y no se consumieron créditos.


## Revisión complementaria de respaldo — 2026-12-02 06:04 CDMX

### Ingesta RSS y respaldo

Se intentó la lectura de los 10 feeds científicos definidos en `scripts/tendencias.py` y de Google Trends RSS con `geo=MX` (11 endpoints efectivos). Los 11 fallaron en esta ejecución con el mismo error literal:

`URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`

El lector web tampoco pudo abrir los endpoints RSS. Se continuó con búsqueda de respaldo en páginas primarias de Nature y registros bibliográficos de PubMed. El endpoint Crossref y el resolvedor DOI también fallaron por DNS con el mismo `URLError`; por tanto, los DOI siguientes coinciden entre la página editorial y PubMed, pero quedan **PENDING_CROSSREF**. No se les atribuye verificación Crossref.

### Candidatos complementarios — no seleccionados

1. **Interacciones sensibles a temperatura de N⁶-metiladenosina y transmisión de malaria.** Nature Microbiology, publicado el 25-nov-2026. DOI: `10.1038/s41564-026-02516-y`. La investigación estudia cómo interacciones de m⁶A preparan la transición rápida de gametocitos a gametos durante la transmisión. Fuentes: [artículo primario](https://www.nature.com/articles/s41564-026-02516-y) · [registro PubMed](https://pubmed.ncbi.nlm.nih.gov/43086403/). Límite editorial: no convertir un mecanismo molecular estudiado en laboratorio en una afirmación sobre reducción de transmisión en campo.

2. **Un gen de un hongo liquen extremófilo mejora la tolerancia a sequía y el rendimiento de cereales.** Nature, publicado el 25-nov-2026. DOI: `10.1038/s41586-026-11151-w`. El artículo reporta aumentos de rendimiento bajo déficit hídrico en cinco cultivares de trigo y en ensayos de arroz y maíz; las magnitudes dependen del cultivo y del diseño experimental. Fuentes: [artículo primario](https://www.nature.com/articles/s41586-026-11151-w) · [registro PubMed](https://pubmed.ncbi.nlm.nih.gov/43086429/). Límite editorial: conservar las condiciones experimentales y declarar que el artículo informa una solicitud de patente relacionada; no presentarlo como garantía universal de rendimiento.

3. **Estructura del complejo que integra ADN guiado por ARN en sistemas CAST tipo I.** Nature, publicado el 25-nov-2026. DOI: `10.1038/s41586-026-11196-x`. El estudio presenta estructuras del ensamblaje transpososomal, incluido un complejo de aproximadamente 1.2 MDa, y describe el acoplamiento entre reconocimiento del ADN, oligomerización y activación catalítica. Fuentes: [artículo primario](https://www.nature.com/articles/s41586-026-11196-x) · [registro PubMed](https://pubmed.ncbi.nlm.nih.gov/43086443/). Límite editorial: es una base mecanística para ingeniería genética, no una terapia clínica ya disponible.

4. **Oscilaciones coherentes de paridad en cadenas de Kitaev mínimas acopladas.** Nature, publicado el 25-nov-2026. DOI: `10.1038/s41586-026-11309-6`. El trabajo demuestra rotaciones coherentes y dependientes del tiempo entre estados de paridad codificados en cuatro modos de Majorana de cadenas mínimas acopladas. Fuentes: [artículo primario](https://www.nature.com/articles/s41586-026-11309-6) · [registro PubMed](https://pubmed.ncbi.nlm.nih.gov/43086435/). Límite editorial: los modos mínimos estudiados no poseen por sí mismos protección topológica; no describir el resultado como un qubit topológicamente protegido ya logrado.

### Estado

- Los cinco candidatos principales de este radar conservan su verificación Crossref previa; esta ejecución no la invalida.
- Los cuatro candidatos complementarios quedan como descubrimientos de respaldo con DOI editorial/PubMed coincidente y Crossref pendiente.
- Ninguno queda seleccionado ni recibe `fecha_objetivo + slot_local`; no se crea storyboard mientras persistan el conflicto del 07:00 y el límite diario.



## Revalidación de ingesta y candidatos adicionales — 2026-12-02 08:03 CDMX

### Reconsulta de feeds y Trends

La ejecución local de scripts/tendencias.py **no se realizó**: el intento de clonación volvió a devolver exactamente "fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com". Como alternativa, se consultaron directamente los endpoints definidos por el script; esto acredita lectura alternativa de feeds, no ejecución del script.

- **Recuperados:** ScienceDaily (science, health y space-time), Phys.org y NASA. NASA devolvió principalmente material APOD, sin un comunicado de investigación reciente aprovechable en este corte.
- **Errores exactos:** ESA Space Science, EurekAlert y Agencia SINC: CRAWL_NOT_FOUND; Nature RSS y Google Trends RSS México: CRAWL_UNEXPECTED_CONTENT_TYPE.
- **UNAM Global:** el feed respondió, pero su elemento más reciente visible continúa fechado el 18-may-2026; se conserva como fuente obsoleta para este radar.
- **Google Trends México, respaldo HTML oficial:** la página mostró 175 tendencias; las primeras 25 filas visibles se concentraron en actualidad, entretenimiento, deporte, clima y búsquedas generales. No apareció una señal científica clara que justifique desplazar la rotación editorial.
- **Descartes revalidados:** la nota de ScienceDaily sobre patatas en simulantes de regolito lunar enlaza a un artículo primario del 19-nov-2026, fuera de la ventana de siete días; el titular sobre el edulcorante remite a investigación antigua y no se trata como hallazgo nuevo. Ninguno se cuenta entre los candidatos recientes de este corte.

### Tres candidatos adicionales — no seleccionados

#### 1. Colapso semántico en sistemas de varios modelos de lenguaje

- **Primaria:** Nature Machine Intelligence, publicado el 01-dic-2026. [Artículo del editor](https://www.nature.com/articles/s42256-026-01345-2) · [DOI](https://doi.org/10.1038/s42256-026-01345-2) · [registro Crossref](https://api.crossref.org/works/10.1038/s42256-026-01345-2).
- **Verificación:** Crossref devolvió status=ok con título y DOI coincidentes; el resolvedor DOI abrió la página de Nature.
- **Observación:** los autores probaron sistemas de varios LLM en bucles cerrados durante 200–1,000 rondas y en distintas familias de modelos. Las expresiones léxicas variaron mientras las representaciones semánticas convergían; no hubo reentrenamiento ni actualización de pesos. Ninguna de las 13 intervenciones evaluadas restauró de forma fiable la diversidad semántica.
- **Cálculo:** 200–1,000 rondas y 13 intervenciones son el diseño experimental reportado, no una estimación propia.
- **Inferencia:** la realimentación cerrada entre modelos puede estrechar la exploración semántica aunque el vocabulario parezca variar.
- **Límite:** no demuestra que todos los LLM ni todas las conversaciones humano-IA colapsen; la conclusión se restringe a los sistemas cerrados y configuraciones estudiadas. No convertir el resultado en «la IA no puede crear».
- **Recomendación:** prioridad alta para una cápsula de IA. Gancho de trabajo: «Cambian las palabras, no las ideas».

#### 2. Señalización inmunitaria TIR en bacterias

- **Primaria:** Cell, publicado el 30-nov-2026. [Listado oficial de artículos nuevos de Cell](https://www.cell.com/cell/newarticles) · [DOI](https://doi.org/10.1016/j.cell.2026.11.001) · [registro Crossref](https://api.crossref.org/works/10.1016/j.cell.2026.11.001).
- **Verificación:** Crossref devolvió status=ok y título coincidente; el listado editorial de Cell identifica el artículo. El rastreador del resolvedor DOI no devolvió contenido en esta pasada, por lo que la verificación declarada es Crossref más listado del editor, no resolución HTTP independiente. La versión primaria anterior está disponible como [preprint de bioRxiv (03-dic-2025)](https://www.biorxiv.org/content/10.64898/2025.12.03.692087v1); la publicación en Cell es la versión de revista, no la primera aparición pública del tema.
- **Observación:** la descripción editorial informa sistemas Thoeris basados en dominios TIR extendidos en bacterias, alrededor de 30 proteínas efectoras y 15 sistemas TIR nuevos verificados experimentalmente; el estudio sitúa estos sistemas en al menos 8% de los genomas bacterianos; las moléculas de señalización se relacionan con señales conocidas en bacterias, plantas y humanos.
- **Cálculo:** los recuentos son los reportados por el editor/artículo; no se extrapolan a todas las especies.
- **Inferencia:** hay conservación de moléculas y lógicas de señalización entre ramas de la vida; eso no implica que los sistemas inmunitarios completos sean idénticos.
- **Límite:** existe una versión preprint anterior (2025); la publicación en Cell es reciente, pero no debe presentarse como si el tema hubiera aparecido públicamente por primera vez en noviembre de 2026.
- **Recomendación:** prioridad media-alta. Gancho de trabajo: «Las bacterias también tienen alarmas».

#### 3. Músculos neumáticos artificiales amplificados por vacío

- **Primaria:** Advanced Materials, publicado el 30-nov-2026. [Página editorial Wiley](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.75876) · [DOI](https://doi.org/10.1002/adma.75876) · [registro Crossref](https://api.crossref.org/works/10.1002/adma.75876).
- **Verificación:** Crossref devolvió status=ok; la página editorial Wiley fue recuperada y contiene el resumen del artículo.
- **Observación:** el diseño anida un elemento de contracción ventilado dentro de una estructura accionada por vacío. La descripción editorial de Wiley reporta una mano robótica que levanta 10 kg, una pinza que sostiene una mochila, un dispositivo de asistencia para dedos y un sistema portátil que tira de un automóvil de 1,400 kg hasta que la rueda trasera supera un obstáculo de 30 mm.
- **Cálculo:** las comparaciones dependen del diámetro, presión y montaje descritos por los autores; no son prestaciones universales de cualquier músculo neumático.
- **Inferencia:** combinar colapso exterior y expansión interior permite mejorar fuerza y respuesta en determinadas arquitecturas de actuadores blandos.
- **Límite:** son prototipos y demostraciones específicas; el automóvil no fue levantado: el sistema lo jaló hasta que la rueda trasera superó el obstáculo. No equivale a capacidad general para mover vehículos ni a un dispositivo comercial validado.
- **Recomendación:** prioridad alta por potencial visual y demostraciones mecánicas. Gancho de trabajo: «Un músculo que tira con vacío».

### Leads no admitidos en los tres candidatos verificados

- **Upcycling electrocatalítico de PLA a ácido pirúvico:** Crossref devolvió status=ok para el DOI 10.1021/jacs.6c17491, pero la página primaria de ACS devolvió CRAWL_LIVECRAWL_TIMEOUT; se conserva como PENDING_SOURCE, sin usar sus cifras en un guion.
- **Bioink de ácido lipoico para andamios óseos:** Crossref devolvió status=ok para el DOI 10.1002/adma.75880, pero la página primaria Wiley no pudo recuperarse en esta pasada; se conserva como PENDING_SOURCE.
- Ninguno de los tres candidatos adicionales recibe selección, fecha_objetivo o slot_local. La parrilla del 02-dic sigue al límite diario y el 07:00 mantiene conflicto entre ramas. No se crea storyboard.


## Reconsulta de RSS y tendencias — 2026-12-02 10:03 CDMX

### Fuentes y errores de acceso

Se intentó abrir directamente cada endpoint RSS definido en `scripts/tendencias.py`: ScienceDaily (science, health y space), Phys.org, NASA, ESA Space Science, Nature, EurekAlert, SINC y UNAM Global. En esta sesión, cada apertura devolvió `Internal Error ()` y el mensaje de que la URL no era accesible mediante esta herramienta. Google Trends RSS México (`https://trends.google.com/trending/rss?geo=MX`) devolvió el mismo error.

El script no se ejecutó localmente: el intento de clonar la rama falló por resolución DNS de `github.com` (`Could not resolve host: github.com`). Esto no demuestra que los feeds estén caídos; solo deja la consulta de RSS **NO_VERIFICADA_EN_ESTE_RUNTIME**. No se registró una falsa caída de los proveedores.

### Respaldo oficial de Google Trends México

La página oficial HTML de Google Trends sí abrió, con región México y ventana “Past 24 hours”. Entre las señales visibles aparecieron “inundaciones en Tijuana” (50K+ búsquedas) y “cueva” (500+). Son señales de interés, no evidencia científica ni candidatos editoriales por sí solos. Fuente: https://trends.google.com/trending?geo=MX

### Leads recientes no admitidos

La búsqueda de respaldo produjo tres pistas que no se incorporan al grupo de candidatos verificados:

- **“Paleomagnetic evidence suggesting atmospheric Hadley Cells at 3.4 Ga”**, PNAS, DOI 10.1073/pnas.2614799123.
- **“Satellite observations and causal inference reveal substantial health toll of oil-induced land contamination”**, PNAS, DOI 10.1073/pnas.2627574123.
- **“Fastest known bacterium powers emergent collective motility with internal respiratory membranes”**, preprint bioRxiv: los resultados consultados mostraron dos identificadores DOI distintos (10.64898/2026.11.30.769182 y 10.64898/2026.11.30.770408) para el mismo título.

Las páginas primarias PNAS/bioRxiv y los endpoints Crossref/resolvedor no pudieron verificarse en esta pasada (`Internal Error ()`). Los tres quedan **PENDING_SOURCE**; el preprint queda además **DOI_CONFLICT**. No se usan sus cifras ni afirmaciones en un guion.

### Decisión de radar

Se conservan los cinco candidatos priorizados y sus estados de verificación previos; no se sustituye ninguno por una pista sin fuente primaria accesible. No hay selección editorial nueva, fecha_objetivo, slot_local ni storyboard nuevo.


## Revalidación de fuentes RSS y Google Trends — 2026-12-02 12:27 CDMX

### RSS consultados en esta pasada

Se intentó abrir cada endpoint definido por la configuración de tendencias. Los once devolvieron el mismo error de acceso del lector: `Internal Error ()`; mensaje visible: `URL ... is not accessible via this tool`. No hubo respuesta HTTP/XML que permita atribuir el fallo al servidor ni extraer artículos.

- ScienceDaily Science: https://www.sciencedaily.com/rss/top/science.xml
- ScienceDaily Health: https://www.sciencedaily.com/rss/top/health.xml
- ScienceDaily Space: https://www.sciencedaily.com/rss/space_time.xml
- Phys.org: https://phys.org/rss-feed/
- NASA News Releases: https://www.nasa.gov/news-release/feed/
- ESA Space Science: https://www.esa.int/rssfeed/Our_Activities/Space_Science
- Nature: https://www.nature.com/nature.rss
- EurekAlert: https://www.eurekalert.org/rss/news.xml
- Agencia SINC: https://www.agenciasinc.es/rss
- UNAM Global: https://unamglobal.unam.mx/feed/
- Google Trends RSS México: https://trends.google.com/trending/rss?geo=MX

### Respaldo oficial

La página HTML oficial de Google Trends México sí abrió: https://trends.google.com/trending?geo=MX. Indicó 165 tendencias; la primera página mostró 25 filas. En esas 25 no apareció una tendencia científica o de investigación claramente aprovechable. Esta observación se limita a la página visible; no demuestra que ninguna de las 165 sea científica.

### Revalidación DOI y páginas primarias

Se intentó consultar Crossref para los cinco DOI ya incluidos en el radar y abrir sus páginas editoriales primarias. Los endpoints de Crossref y las páginas editoriales devolvieron el mismo error de acceso del lector (`Internal Error ()`; URL no accesible). No se asigna una verificación nueva en esta pasada ni se invalida la verificación Crossref que ya estaba registrada para los cinco candidatos en la pasada anterior.

El DOI del borrador `2026-12-02_mineria-pm25-regional` permanece con el estado que figura en su storyboard: resolvedor DOI verificado y URL primaria verificada, pero `CROSSREF_API_NOT_CHECKED`. Crossref y resolvedor siguen siendo compuertas separadas.

### Decisión editorial de esta pasada

Se conservan los cinco candidatos del radar previo. No se añade candidato ni se crea otro storyboard: la rotación fija `MAX_POR_DIA=5`, el día ya está al cupo y los slots disponibles están ocupados por la parrilla de main. No se confunde la lectura HTML de tendencias con selección editorial.


## Actualización de Google Trends HTML — 2026-12-02 12:43 CDMX

Se reabrió la página oficial de Trends México: https://trends.google.com/trending?geo=MX. En esta lectura el contador cambió a **168 tendencias**, con filas visibles **1–25 de 168**. El conteo anterior de 165 corresponde a la lectura de las 12:27 y queda como snapshot histórico, no como total actual. Las primeras 25 siguen dominadas por deporte, finanzas, sucesos y búsquedas generales; no aparece un tema científico/de investigación claramente aprovechable. No se añade candidato.
