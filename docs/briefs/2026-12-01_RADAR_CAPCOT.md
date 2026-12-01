# Radar CAPCOT — 2026-12-01

**Corte:** 2026-12-01 06:03, America/Mexico_City.
**Rama:** feature/capcot-video-discovery-continuity. **HEAD observado:** 98882786f42d597286112496f1222913a4325f03.

## Captura de tendencias y límites de consulta

Se leyó scripts/tendencias.py y se intentó consultar su conjunto de diez feeds científicos y Google Trends RSS México. Esta ejecución no ejecutó el script dentro del repositorio; los intentos de lectura XML/RSS desde la herramienta de consulta web devolvieron respuestas no parseables por tipo MIME o inaccesibilidad. No se interpreta eso como caída del proveedor.

| Fuente | Resultado de la consulta web |
|---|---|
| ScienceDaily science.xml | XML rechazado por tipo MIME application/xml |
| ScienceDaily health.xml | XML rechazado por tipo MIME application/xml |
| ScienceDaily space_time.xml | XML rechazado por tipo MIME application/xml |
| Phys.org rss-feed | XML rechazado por tipo MIME text/xml |
| NASA news-release/feed | RSS rechazado por tipo MIME application/rss+xml |
| ESA Space Science RSS | HTTP 404 |
| Nature nature.rss | RSS rechazado por tipo MIME application/rss+xml |
| EurekAlert news.xml | No accesible desde esta herramienta |
| Agencia SINC /rss | No accesible desde esta herramienta |
| UNAM Global /feed | RSS rechazado por tipo MIME application/rss+xml |
| Google Trends RSS geo=MX | No accesible desde esta herramienta |

**Respaldo oficial:** se abrió la página HTML de Google Trends México: https://trends.google.com/trending?geo=MX. La página mostró 196 tendencias y 25 resultados por página. Entre las señales visibles estaban búsquedas de sismo, fútbol, producción e importación; no apareció una señal científica suficientemente específica para convertirla en afirmación. Trends se usa solo como señal de interés, nunca como evidencia científica.

## Candidatos recientes (27–28 de noviembre de 2026)

### 1. Resiliencia de bosques y diversidad

- **Fuente primaria:** Nature Ecology & Evolution, DOI 10.1038/s41559-026-03254-4 — https://www.nature.com/articles/s41559-026-03254-4
- **Observación:** el estudio combina aproximadamente 0.7 millones de parcelas forestales; reporta asociaciones positivas entre diversidad y resiliencia en 51.5% de los casos y negativas en 48.5%. La relación cambia con el contexto climático y ambiental.
- **Cálculo:** los porcentajes son los reportados por el artículo; no se recalcularon a partir de los datos brutos.
- **Inferencia permitida:** la diversidad no funciona como una receta universal; el contexto climático modifica la relación observada. No afirmar causalidad universal ni que plantar más especies garantice resiliencia.
- **Recomendación:** candidato editorial fuerte, pero ya existe storyboard para 2026-12-01 17:00. Su narrative_qa vigente es FAIL, score 78. No duplicar ni reescribir durante auditoría.

### 2. Integración social de elefantes huérfanos

- **Fuente primaria:** Scientific Reports, DOI 10.1038/s41598-026-81354-8 — https://www.nature.com/articles/s41598-026-81354-8
- **Observación:** tras tres años de liberación gradual, el estudio no encuentra diferencias significativas entre grupos en los marcadores fisiológicos comparados; sí reporta asociaciones entre vínculos sociales y marcadores fecales fGCM/fT3.
- **Cálculo:** no se recalcularon correlaciones; se conservan los resultados del artículo.
- **Inferencia permitida:** los vínculos sociales se asocian con ciertos marcadores fisiológicos en esta cohorte. No convertir la asociación en causalidad ni afirmar que la orfandad mejora la integración.
- **Recomendación:** candidato con arco claro; ya existe storyboard para 2026-12-01 07:00 con narrative_qa PASS 88. El slot coincide con el plan main de Odiseo; no promover.

### 3. Minería y PM2.5 regional

- **Fuente primaria:** Scientific Reports, DOI 10.1038/s41598-026-81164-y — https://www.nature.com/articles/s41598-026-81164-y
- **Observación:** el análisis cubre alrededor de 35,000 sitios mineros en 119 países y estima cambios regionales de PM2.5; el máximo comunicado llega a una reducción de 4.4% dentro de 100 km, con persistencia estimada de hasta una década.
- **Cálculo:** 4.4% es el resultado reportado, no un cálculo nuevo. No se convierte en toneladas de emisiones evitadas.
- **Inferencia permitida:** el resultado es un cambio regional estimado y no una medición directa de emisiones de cada mina. Evitar atribuirlo automáticamente a una reducción de emisiones mineras; el propio análisis considera cambios socioeconómicos concurrentes.
- **Recomendación:** candidato contraintuitivo, pero ya existe storyboard para 2026-12-02 07:00 con narrative_qa FAIL 78 y conflicto con el plan main de Odín. No duplicar ni promover.

### 4. Nanorrejillas presinápticas ELKS/RIM

- **Fuente primaria:** Nature Nanotechnology, DOI 10.1038/s41565-026-02340-9 — https://www.nature.com/articles/s41565-026-02340-9
- **Observación:** el artículo describe autoorganización de proteínas de zona activa en patrones nanométricos; informa puntos de aproximadamente 60 nm y separación cercana a 130 nm.
- **Cálculo:** se conservan las dimensiones publicadas; no se infiere una escala mayor.
- **Inferencia permitida:** la arquitectura presináptica puede emerger de interacciones entre proteínas estructurales. No afirmar que el patrón explique por sí solo memoria o aprendizaje.
- **Recomendación:** reserva visual fuerte para un slot futuro. No crear storyboard en este run: no hay cupo editorial libre confirmado.

### 5. Bloqueo molecular de iones de litio en perovskitas

- **Fuente primaria:** Nature Energy, DOI 10.1038/s41560-026-02173-9 — https://www.nature.com/articles/s41560-026-02173-9
- **Observación:** el artículo informa una eficiencia de laboratorio de 26.73% y retenciones de rendimiento de 95% tras 1,000 h bajo seguimiento de máxima potencia y tras 1,000 h a 85 °C; reporta 91% tras 1,600 h bajo sesgo de 1.5 V.
- **Cálculo:** cifras transcritas del artículo; no se extrapolan a vida útil comercial.
- **Inferencia permitida:** el bloqueo molecular reduce ciertos mecanismos de degradación en las condiciones ensayadas. No presentar las horas de prueba como años de uso real.
- **Recomendación:** reserva con potencial, pero requiere explicar migración iónica y separar pruebas aceleradas de rendimiento en campo.

## Verificación de DOI

Las páginas editoriales primarias muestran DOI y fecha de publicación para los cinco candidatos. En este run, las consultas directas a api.crossref.org y doi.org no fueron accesibles desde la herramienta web; por tanto, no se registra una nueva verificación Crossref/resolvedor. Los tres storyboards existentes conservan su campo histórico VERIFICADO_CROSSREF, pero ese campo no se presenta como una revalidación realizada hoy. Los dos candidatos de reserva quedan PENDING_CROSSREF para promoción.

## Decisión de preproducción

- No se creó storyboard nuevo. La política vigente de horarios en main define ventanas 06:30–07:30 y 16:30–18:00, más slot fijo 23:30; no contiene una ventana activa de mediodía.
- El plan main del 1 de diciembre incluye 07:00 Odiseo y 23:30 Cher Ami; el storyboard de bosques ya ocupa 17:00 en feature. El plan incluye además cuatro entradas del día, y feature aporta dos borradores: el conteo manual llega a seis frente a MAX_POR_DIA=5.
- El 2 de diciembre, el plan main incluye 07:00 Odín y cuatro entradas del día; feature aporta un borrador: el conteo manual llega a cinco, el máximo diario. El borrador de minería además coincide con 07:00.
- La rotación main está atrasada: publicaciones llega a 2026-11-24, rotación a 2026-11-21, estilos usados a 2026-11-11 y temas del día a 2026-10-28. No se asigna un slot adicional con rotación incompleta.
- No se crearon imágenes, frames, voz, audio, video, renders ni placeholders; no se consumieron créditos ni se publicó/programó.

**Estado:** RADAR_COMPLETADO; storyboard nuevo: NO_CREADO_POR_CUPO_Y_ROTACION_NO_RECONCILIADA.

## Revalidación de fuentes y agenda — 2026-12-01 06:30 CDMX

- scripts/tendencias.py define los RSS científicos de ScienceDaily, Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global. El visor web no pudo consumir las respuestas XML; esto no demuestra que los servidores RSS estén caídos. Google Trends RSS México devolvió literalmente: “URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool”.
- Respaldo oficial: Google Trends HTML mostró México · últimas 24 h, 188 tendencias y 25 por página. Las principales fueron sismo hoy, fútbol Sub-17, producción, importación, fuerzas especiales y búsquedas de actualidad; “luna” y “tormenta” no identifican una pregunta científica concreta. No apareció un tema de Trends que justifique un storyboard nuevo.
- Revalidación editorial de los cinco candidatos ya registrados: las páginas editoriales de Nature muestran los DOI y fechas de publicación de los trabajos de bosques (10.1038/s41559-026-03254-4), elefantes (10.1038/s41598-026-81354-8), minería/PM2.5 (10.1038/s41598-026-81164-y), perovskitas (10.1038/s41560-026-02173-9) y nanogrid (10.1038/s41565-026-02340-9). Crossref API y el resolvedor DOI no pudieron consultarse desde el visor; por tanto, esta pasada acredita URL editorial/metadata, no una nueva verificación Crossref. No cambiar los estados históricos de los storyboards ni promover por esta sola comprobación.
- Agenda corregida por fecha local: 1-dic 07:00 está ocupado por Odiseo en main y entra en conflicto con el borrador de elefantes; 17:00 está ocupado por el borrador de bosques, sin conflicto exacto con main, pero ese borrador conserva FAIL 78. 2-dic 07:00 está ocupado por Odín en main y entra en conflicto con minería; 17:00 no tiene asignación rotacional confirmada. Las entradas main de 00:30 y 12:00 quedan fuera de ventanas activas; 18:00 es fin exclusivo. Cher Ami corresponde a 30-nov 23:30 CDMX aunque su timestamp UTC sea 1-dic 05:30Z.
- La cuenta anterior de capacidad 1-dic=6 y 2-dic=5 queda supersedida: incluía horas fuera de ventana y atribuía Cher Ami al día local equivocado. No se creó storyboard nuevo porque los huecos restantes no tienen selección respaldada por rotación/estilo; no por un supuesto exceso de capacidad.
- Sin cambios en data/*.json, proyectos, cola, medios ni programación. No se ejecutó el validador oficial, no se disparó el workflow y no se envió payload.


## Revalidación de fuentes — 2026-12-01 09:58 CDMX

- RSS consultados según `scripts/tendencias.py`: ScienceDaily `top/science.xml`, `top/health.xml` y `space_time.xml` devolvieron **400 Unsupported content-type: application/xml**; Phys.org `rss-feed/` devolvió **400 Unsupported content-type: text/xml**; NASA News Release, Nature RSS y UNAM Global devolvieron **400 Unsupported content-type: application/rss+xml**; ESA Space Science devolvió **404 Not Found**; EurekAlert y Agencia SINC devolvieron **URL ... is not accessible via this tool**. Google Trends RSS México también devolvió **URL ... is not accessible via this tool**.
- Respaldo oficial: Google Trends HTML México abrió en “Past 24 hours”; muestra **1–25 de 161 tendencias**. Los 25 primeros términos visibles no aportan candidato científico admisible. Este corte reemplaza el conteo anterior de 188 para la consulta actual; no se infiere una tendencia científica a partir de términos generales.
- Crossref REST y `doi.org` se intentaron para los cinco DOI de la ficha; los diez accesos devolvieron **URL ... is not accessible via this tool**. Cuatro páginas editoriales de Nature redirigieron a `idp.nature.com` y no fueron accesibles; sí abrió `https://www.nature.com/articles/s41565-026-02340-9`, que indica publicación el 27-nov-2026 y expone el resumen del estudio de nanolattices. Esto no equivale a verificación Crossref nueva. Se conservan los estados de fuente ya registrados; no se elevó ningún DOI por inferencia.

**No se generó candidato ni storyboard nuevo:** la consulta de tendencias no aportó tema admisible y los slots del 1–2 dic siguen ocupados/bloqueados por las compuertas anteriores.


## Aclaración de cupo — lectura del gate, 2026-12-01 09:58 CDMX

La afirmación anterior de que el conteo 6/5 y 5/5 quedaba descartado al excluir horas fuera de ventana no representa el comportamiento del gate ejecutable. `calendario_principal` incorpora todas las filas YouTube de `main:planes/2026-11-29_semana.md`; `registros_dia` suma los proyectos de feature; `exigir_cupo` usa `MAX_POR_DIA=5` y no filtra por ventana activa. Los temas distintos en una misma hora se conservan como dos ocupaciones. Resultado estático: **1-dic 6/5** (4 main + 2 feature) y **2-dic 5/5** (4 main + 1 feature). La diferencia entre política de ventanas y límite diario queda como `DISCREPANCIA_POLITICA_CODIGO`; no se modifica el código ni la política sin decisión expresa. No se asigna storyboard nuevo.


## Revalidación de fuentes — 2026-12-01 16:02 CDMX

- **Google Trends oficial, respaldo HTML:** México · Past 24 hours; la página mostró 1–25 de 164 tendencias. Los términos visibles se concentraron en entretenimiento, becas, deportes, clima y cotización (por ejemplo, Michael Caine, pago de beca Benito Juárez, tormenta y cotización). No surgió un tema científico concreto con fuente primaria; no se generó candidato desde Trends.
- **RSS:** se repitieron las aperturas directas de los diez feeds declarados en `scripts/tendencias.py` y del RSS de Google Trends México, pero el visor no entregó XML legible ni un nuevo error textual. Se conservan los errores exactos ya registrados en la revalidación de las 09:58 CDMX; no se afirma que las fuentes hayan cambiado.
- **BioPykrete queda fuera del radar de novedad científica de siete días:** el registro de PubMed identifica el DOI `10.1016/j.colsurfb.2026.116037`, número de diciembre de 2026, pero especifica publicación electrónica el **2-ago-2026**. El registro institucional de Hebrew University lo clasifica como artículo revisado por pares y publicado en diciembre de 2026; la nota de ScienceDaily es del 1-dic, pero es cobertura secundaria, no una nueva publicación primaria. El DOI aparece en PubMed y en el registro institucional; Crossref REST, el resolvedor DOI y search.crossref.org no fueron accesibles en esta consulta, por lo que **Crossref no queda verificado**.
- El resumen primario informa 10× la resistencia a compresión y 70× la energía hasta el fallo frente al hielo estándar; describe resistencia próxima a la del concreto y advierte que aún faltan pruebas de durabilidad, ciclos congelación-descongelación, fluencia y ciclo de vida. No documenta una prueba de carga con automóvil. No se crea storyboard duplicado: el paquete ya existe en `main` y tiene programación preexistente.

Fuentes consultadas:
- PubMed: https://pubmed.ncbi.nlm.nih.gov/42664601/
- Registro institucional Hebrew University: https://cris.huji.ac.il/en/publications/biomimetic-engineering-of-a-fortified-ice-composite-with-enhanced/
- Cobertura ScienceDaily: https://www.sciencedaily.com/releases/2026/11/261129014726.htm
- Google Trends México: https://trends.google.com/trending?geo=MX
