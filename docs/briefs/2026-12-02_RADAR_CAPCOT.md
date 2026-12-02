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
