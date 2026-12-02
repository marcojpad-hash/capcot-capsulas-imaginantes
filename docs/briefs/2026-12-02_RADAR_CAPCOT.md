# Radar CAPCOT — 2026-12-02
**Corte:** 00:00, America/Mexico_City  
**Rama:** feature/capcot-video-discovery-continuity  
**Tipo:** investigación y preproducción textual; no selección ni promoción.

## Fuentes de tendencias

Se leyó scripts/tendencias.py y se reintentaron los feeds configurados. El lector web no entregó XML/RSS parseable. Los errores registrados en el corte anterior se mantienen como limitación del lector, no como prueba de caída de los proveedores:

- ScienceDaily (science, health y space_time): HTTP 400, Unsupported content-type application/xml.
- Phys.org: HTTP 400, Unsupported content-type text/xml.
- NASA, Nature y UNAM Global: HTTP 400, Unsupported content-type application/rss+xml.
- ESA Space Science: HTTP 404 Not Found.
- EurekAlert, SINC y Google Trends RSS: URL not accessible via this tool.

No se ejecutó localmente scripts/tendencias.py. Se usó como respaldo la página HTML oficial de Google Trends México: muestra 165 tendencias activas; en la muestra de 25 términos revisada no aparece una señal científica clara. Predominan actualidad, entretenimiento, deporte, clima, búsquedas de servicios y economía. No se convirtió una tendencia general en afirmación científica.

## Candidatos científicos recientes

Los cinco artículos siguientes tienen fecha de publicación 25-nov-2026. El DOI aparece tanto en la página editorial de Nature como en el registro de PubMed. La comprobación directa de Crossref REST y del resolvedor doi.org no pudo completarse desde el lector web: ambos devolvieron que la URL no es accesible mediante esta herramienta. Por tanto, todos quedan PENDING_CROSSREF; no se consideran habilitados para storyboard hasta cerrar esa verificación.

### 1. Cemento producido por una vía líquida
**Artículo:** Zheng et al., “Sustainable cement production via a liquid-phase pathway”, Nature, 25-nov-2026.  
**DOI declarado:** 10.1038/s41586-026-11313-w.  
**Fuentes:** https://www.nature.com/articles/s41586-026-11313-w ; https://pubmed.ncbi.nlm.nih.gov/43086430/

- **Observación del artículo:** el método usa plasma de carbono calentado por microondas; reporta temperaturas localizadas de hasta 2,400 °C y reducción del tiempo estándar de procesamiento de horas a segundos. También procesa pasta de cemento hidratada procedente de concreto residual y obtiene fases de clínker que cumplen especificaciones de cemento Portland ordinario.
- **Cálculo:** no se hizo un cálculo propio; las cifras anteriores son las reportadas por los autores.
- **Inferencia editorial:** permite explicar por qué el cemento necesita formar clínker y cómo una ruta de calentamiento rápido cambia el proceso.
- **Límite:** no afirmar que ya existe una planta industrial operando a escala ni que el cemento es “cero emisiones”. El artículo declara solicitudes de patente y la formación de Circalite Inc.; esa relación debe mencionarse como contexto de interés, no ocultarse.
- **Prioridad editorial:** alta por mecanismo visual y contraste de tiempos.

### 2. Un circuito intestino-cerebro regula la ingestión de azúcar
**Artículo:** Cui et al., “A gut–brain sensory-motor circuit regulates sugar ingestion in Drosophila”, Nature, 25-nov-2026.  
**DOI declarado:** 10.1038/s41586-026-11315-8.  
**Fuentes:** https://www.nature.com/articles/s41586-026-11315-8 ; https://pubmed.ncbi.nlm.nih.gov/43086442/

- **Observación del artículo:** neuronas sensoriales del intestino detectan azúcar durante la ingestión y excitan neuronas cerebrales IN1. Estas inhiben neuronas motoras entéricas que controlan la entrada al buche, relajan el conducto y facilitan el paso del alimento.
- **Cálculo:** no se hizo cálculo propio.
- **Inferencia editorial:** el intestino no solo informa al cerebro; la señal vuelve a modificar el movimiento del aparato digestivo.
- **Límite:** el experimento es en moscas Drosophila. No extrapolar el circuito ni sus efectos directamente a seres humanos.
- **Prioridad editorial:** alta por la secuencia causal y la posibilidad de narrar el mecanismo paso a paso.

### 3. La huella climática persistente del drenaje de turberas
**Artículo:** Yu et al., “An enduring climatic burden from past peatland drainage”, Nature, 25-nov-2026.  
**DOI declarado:** 10.1038/s41586-026-11339-0.  
**Fuentes:** https://www.nature.com/articles/s41586-026-11339-0 ; https://pubmed.ncbi.nlm.nih.gov/43086434/

- **Observación del artículo:** una reconstrucción de 1800–2020 estima un forzamiento neto de calentamiento de +73 mW/m² (intervalo 48–99), equivalente a 2.7% (1.8–3.6%) del forzamiento de la era industrial, asociado a 0.4–0.5% de la superficie terrestre.
- **Cálculo:** los valores son resultados del conjunto de datos de flujos y de los modelos hidrológicos y de extensión de drenaje usados por el estudio; no son mediciones directas de todo el planeta.
- **Inferencia editorial:** el drenaje puede dejar una deuda climática prolongada porque la oxidación de la turba sigue liberando CO₂.
- **Límite:** el casi-doble de calentamiento acumulado hacia 2100 es un escenario condicionado a mantener las áreas actualmente drenadas; no presentarlo como predicción inevitable.
- **Prioridad editorial:** alta por el contraste entre el área pequeña y el efecto climático estimado.

### 4. Celdas solares tándem de perovskita
**Artículo:** Yang et al., “An in situ redox-converted molecule for all-perovskite tandem solar cells”, Nature, 25-nov-2026.  
**DOI declarado:** 10.1038/s41586-026-11465-9.  
**Fuentes:** https://www.nature.com/articles/s41586-026-11465-9 ; https://pubmed.ncbi.nlm.nih.gov/43085757/

- **Observación del artículo:** la celda tándem monolítica reporta 31.1% de eficiencia de conversión, con 30.8% certificado. La subcelda estrecha Sn-Pb reporta 25.4%, con 25.2% certificado. El artículo informa mayor estabilidad térmica y operativa bajo condiciones inertes.
- **Cálculo:** no se recalcularon eficiencias.
- **Inferencia editorial:** una molécula que cambia químicamente durante la fabricación ayuda a estabilizar una interfaz interna de la celda.
- **Límite:** no describir el 31.1% como rendimiento de panel comercial en campo; las pruebas de estabilidad citadas incluyen condiciones inertes.
- **Prioridad editorial:** media-alta; requiere explicar dos capas y una interfaz sin convertir la cápsula en una ficha técnica.

### 5. Polimerización enzimática de polisacáridos
**Artículo:** Yin et al., “Enzymatic living polymerization for polysaccharide synthesis”, Nature, 25-nov-2026.  
**DOI declarado:** 10.1038/s41586-026-11304-x.  
**Fuentes:** https://www.nature.com/articles/s41586-026-11304-x ; https://pubmed.ncbi.nlm.nih.gov/43086427/

- **Observación del artículo:** la técnica prepara polisacáridos con masas moleculares de hasta 660 kg/mol y polidispersidad inferior a 1.05. Los autores atribuyen el comportamiento “vivo” al equilibrio rápido entre iniciador unido y no unido a la polimerasa.
- **Cálculo:** no se hizo cálculo propio.
- **Inferencia editorial:** una enzima puede controlar el crecimiento de cadenas de azúcares con una precisión poco habitual.
- **Límite:** es un método de investigación de síntesis; no afirmar producción comercial ni aplicaciones clínicas ya demostradas.
- **Prioridad editorial:** media; es el más técnico de los cinco.

## Orden editorial provisional

1. Cemento por plasma de microondas.
2. Circuito intestino-cerebro en moscas.
3. Drenaje de turberas y forzamiento climático.
4. Celdas solares tándem de perovskita.
5. Polimerización enzimática de polisacáridos.

Este orden mide potencial narrativo, no calidad absoluta ni selección editorial. Ninguno está aprobado para storyboard mientras Crossref/resolvedor permanezca pendiente.

## Decisión de producción

No se creó storyboard. El plan semanal de main asigna 07:00 del 2-dic a Odín; el proyecto de feature 2026-12-02_mineria-pm25-regional también declara 07:00. La combinación deja el día en el máximo de cinco registros observado y produce conflicto entre ramas. La rotación principal tiene 39 registros y su último registro es del 21-nov; temas_del_dia llega al 28-oct y estilos_usados al 21-nov. No hay base suficiente para asignar un slot ni afirmar rotación limpia.

No se generaron medios, imágenes, frames, voz, audio, video, renders ni placeholders. No se modificó data/*.json, cola, main, programación, publicación ni estados Grok.

### Nota de capacidad horaria

La ventana tarde 16:30–18:00 tiene 17:00 libre en el plan main; sin embargo, exigir_cupo suma los cuatro registros main del día aunque tres estén fuera de la ventana activa o en su extremo excluido. Con el registro feature, MAX_POR_DIA=5 queda consumido. No se asignó 17:00 ni se eludió el límite; queda pendiente aclarar la discrepancia entre el conteo diario y las ventanas activas.

## Revalidación de fuentes y tendencias — 2026-12-02 04:03 CDMX

- Se reintentaron los RSS definidos en `scripts/tendencias.py` y Google Trends RSS México. En esta sesión, la apertura directa de cada URL devolvió el error literal `URL ... is not accessible via this tool`; esto describe la limitación del lector usado, no demuestra que los proveedores estén caídos.
- Respaldo oficial consultado: [Google Trends México — Tendencias actuales](https://trends.google.com/trending?geo=mx&hl=es-mx). El snapshot disponible muestra **169 tendencias activas** y 25 visibles; la muestra está dominada por actualidad, deporte, entretenimiento, clima y economía. No se observó una señal científica clara. No se convirtió una tendencia general en afirmación científica.
- Se cotejaron de nuevo los cinco DOI del radar contra las páginas editoriales de Nature y los registros PubMed. Los identificadores coinciden en ambos registros:
  - Cemento líquido: `10.1038/s41586-026-11313-w` — [Nature](https://www.nature.com/articles/s41586-026-11313-w) / [PubMed 43086430](https://pubmed.ncbi.nlm.nih.gov/43086430/).
  - Circuito intestino-cerebro en Drosophila: `10.1038/s41586-026-11315-8` — [Nature](https://www.nature.com/articles/s41586-026-11315-8) / [PubMed 43086442](https://pubmed.ncbi.nlm.nih.gov/43086442/).
  - Drenaje de turberas: `10.1038/s41586-026-11339-0` — [Nature](https://www.nature.com/articles/s41586-026-11339-0) / [PubMed 43086434](https://pubmed.ncbi.nlm.nih.gov/43086434/).
  - Tándem de perovskitas: `10.1038/s41586-026-11465-9` — [Nature](https://www.nature.com/articles/s41586-026-11465-9) / [PubMed 43085757](https://pubmed.ncbi.nlm.nih.gov/43085757/).
  - Polimerización enzimática: `10.1038/s41586-026-11304-x` — [Nature](https://www.nature.com/articles/s41586-026-11304-x) / [PubMed 43086427](https://pubmed.ncbi.nlm.nih.gov/43086427/).
- **Crossref/resolvedor siguen pendientes:** las aperturas directas de `api.crossref.org/works/{doi}`, `doi.org/{doi}` y Crossmark devolvieron `URL ... is not accessible via this tool`. Nature + PubMed corroboran DOI, título y fecha, pero no sustituyen la comprobación directa de Crossref/resolvedor exigida por el contrato. Los cinco candidatos conservan `PENDING_CROSSREF`.
- No se creó storyboard nuevo a partir de estos cinco candidatos: el inventario ya contiene un borrador del 2-dic a las 07:00 y ese slot está ocupado/conflictivo entre ramas.