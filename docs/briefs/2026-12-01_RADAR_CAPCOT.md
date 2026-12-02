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

## Corte complementario — 2026-12-01 16:29 CDMX

### Ingesta y respaldo

Se reintentaron las fuentes definidas en `scripts/tendencias.py` y Google Trends México. Errores exactos observados en este corte:

- ScienceDaily `top/science.xml`, `top/health.xml` y `space_time.xml`: `400 Unsupported content-type: application/xml`.
- Phys.org: `400 Unsupported content-type: text/xml`.
- NASA News Release RSS: `400 Unsupported content-type: application/rss+xml`.
- ESA Space Science RSS: `404 Not Found`.
- Nature RSS: `400 Unsupported content-type: application/rss+xml`.
- EurekAlert RSS, SINC RSS y Google Trends RSS México: `URL ... is not accessible via this tool`.
- UNAM Global: `request timed out`.
- Respaldo oficial: la página HTML de Google Trends México sí abrió y mostró 164 tendencias; no apareció una señal científica clara entre las primeras 25.

Se usaron páginas primarias de revistas y registros bibliográficos oficiales como respaldo. Las llamadas REST de Crossref para los cinco DOI devolvieron `URL https://api.crossref.org/works/{DOI} is not accessible via this tool`; no se declara verificación Crossref donde no existe. Se conserva el estado individual del resolvedor:

### Cinco candidatos adicionales (24–27 nov 2026)

No duplican los temas del corte previo. Ninguno queda seleccionado ni asignado a un slot por este hallazgo.

1. **APTO_DOI_RESUELTO — Reconexión magnética y energización electrónica**
   - Publicación: 25 nov 2026. *Kinetic Pathway for Electron Energization during Strong Guide-Field Magnetic Reconnection*, Physical Review Letters.
   - Observación: el estudio informa mediciones resueltas en el tiempo en PHASMA; ondas lower-hybrid drift en la separatriz coinciden con realces de la distribución electrónica a sus velocidades de fase, que se ensanchan hacia mesetas en aproximadamente 2 microsegundos.
   - Fuente primaria: https://journals.aps.org/prl/abstract/10.1103/w5l7-jc9r
   - DOI: https://doi.org/10.1103/w5l7-jc9r — el resolvedor llegó a la página de APS y la página primaria muestra el DOI.
   - Cálculo: no se recalcularon magnitudes; se conserva el intervalo temporal reportado por el artículo.
   - Inferencia editorial: permite explicar cómo ondas y partículas intercambian energía sin presentar el experimento de laboratorio como una réplica de una llamarada solar.
   - Recomendación: candidato prioritario por mecanismo físico claro y visualizable; verificar el texto completo antes de redactar afirmaciones más específicas.

2. **PENDING_SOURCE — Ruido de medición en modelos celulares**
   - Publicación: 26 nov 2026. *A measurement noise scaling law for cellular representation learning*, Nature Machine Intelligence.
   - Observación: el artículo compara más de 2,000 modelos en tres modalidades de datos y describe cómo el ruido de medición se relaciona con el rendimiento de las representaciones celulares; el resumen también distingue robustez al ruido y rendimiento entre familias de modelos.
   - Fuente primaria: https://www.nature.com/articles/s42256-026-01332-7
   - DOI: 10.1038/s42256-026-01332-7. La búsqueda identifica la página y el DOI, pero la apertura directa respondió `500` con redirección a `idp.nature.com`; el PDF no pudo abrirse. El DOI no se declara resuelto y Crossref REST tampoco estuvo accesible.
   - Cálculo: no se extrapoló la ley a modalidades o modelos fuera de los evaluados.
   - Inferencia editorial: buen tema para explicar que un modelo no puede recuperar información que la medición no capturó; evitar presentarlo como una ley universal de toda IA biológica.
   - Recomendación: reserva de alta calidad; completar verificación del DOI antes de promoción.

3. **PENDING_SOURCE — Membrana compartida en el cordaje de micobacterias**
   - Publicación: 24 nov 2026. *A shared interbacterial membrane underlies mycobacterial cording*, Cell.
   - Observación: el resumen bibliográfico informa que, tras la división por snapping, las células hijas conservan una membrana compartida que puede extenderse lateralmente mientras se alinean y forman cordones.
   - Registro oficial: https://pubmed.ncbi.nlm.nih.gov/43078101/
   - Fuente editorial: https://www.cell.com/cell/fulltext/S0092-8674(26)01347-4 — respondió `403 Forbidden`; el resolvedor DOI también respondió `403 Forbidden`.
   - DOI listado en PubMed: 10.1016/j.cell.2026.11.002. No se considera resuelta la compuerta DOI en este corte.
   - Cálculo: ninguno.
   - Inferencia editorial: mecanismo visualmente fuerte, pero no debe atribuirse a todas las bacterias ni a todas las especies de micobacterias.
   - Recomendación: mantener `PENDING_SOURCE` hasta recuperar la página primaria y resolver el DOI.

4. **PENDING_SOURCE — Imagen de afterglow y estrés oxidativo en ratones APP/PS1**
   - Publicación: 27 nov 2026. *Peroxynitrite-Activated Afterglow Imaging of Oxidative Stress in Freely Moving Alzheimer's Disease Mice*, Advanced Materials.
   - Observación: el resumen bibliográfico reporta un límite de detección de 4.6 nM y pruebas de penetración a través de 4.0 cm de tejido de pollo; el modelo biológico descrito es de ratones APP/PS1.
   - Registro oficial: https://pubmed.ncbi.nlm.nih.gov/43104626/
   - DOI listado: 10.1002/adma.75854. El resolvedor redirigió a Wiley, pero la página final no fue accesible; Crossref REST tampoco.
   - Cálculo: no se extrapolan sensibilidad ni penetración a tejido humano.
   - Inferencia editorial: puede explicar la diferencia entre detectar una señal química en un modelo animal y disponer de una prueba clínica.
   - Recomendación: mantener `PENDING_SOURCE` hasta acceder a la fuente editorial; prohibido presentarlo como diagnóstico humano o tratamiento del Alzheimer.

5. **APTO_CON_RESTRICCION — Ensayo PITSTOP-Fluids en sepsis prehospitalaria**
   - Publicación en línea: 24 nov 2026. *Prehospital Fluid Resuscitation for Patients With Suspected Sepsis: The PITSTOP-Fluids Factorial Randomized Clinical Trial*, JAMA.
   - Observación: el ensayo informa 1,686 participantes aleatorizados y 1,646 analizados; la estrategia de fluidos más liberal no redujo la mortalidad frente a la atención habitual en la población y el contexto estudiados.
   - Registro oficial PubMed con resumen y DOI: https://pubmed.ncbi.nlm.nih.gov/43076208/
   - Artículo original: https://jamanetwork.com/journals/jama/fullarticle/2857282 — la apertura directa no pudo completarse.
   - DOI: 10.1001/jama.2026.25614. El registro PubMed incluye el DOI y el resumen; el resolvedor redirigió a `cdn.jamanetwork.com/article-minimal/2857282`, destino que no abrió desde esta herramienta. Crossref REST tampoco.
   - Cálculo: se conservan los tamaños de muestra publicados; no se recalculan porcentajes ni subgrupos.
   - Inferencia editorial: el resultado no equivale a “menos líquidos siempre es mejor” ni a una recomendación para pacientes individuales.
   - Recomendación: candidato secundario; solo desarrollar con contexto prehospitalario explícito y sin consejo clínico.

### Compuertas del corte

- DOI/resolvedor: APS resuelto. Nature devolvió redirección 500 a `idp.nature.com`; Cell devolvió 403 tanto en editor como en resolvedor; Wiley redirigió con 500 a la página editorial; JAMA redirigió con 500 a su CDN. Crossref REST no pudo consultarse para ninguno.
- Acceso: solo APS dejó abrir la página de revista y resolver el DOI. Nature, Cell y Advanced Materials quedan `PENDING_SOURCE`; JAMA queda `APTO_CON_RESTRICCION` únicamente para afirmaciones presentes en el resumen PubMed, sin extrapolar ni añadir detalles de texto completo.
- No se creó storyboard: los slots del 1 y 2 dic ya están ocupados o en conflicto con la programación de `main`, y la rotación de la rama sigue desactualizada. No se asignó tema, estilo ni estado editorial.



## Corte complementario — 2026-12-01, 16:59 CDMX

### Candidatos recientes (26–30 nov 2026)

Los cuatro artículos siguientes no duplican los cinco temas del corte anterior. Se mantienen como candidatos de investigación, no como temas seleccionados ni storyboards autorizados.

1. **Structural plasticity of a dissipative neuromorphic material enables temporal information processing** — Nature Nanotechnology, publicado en línea el 30 nov 2026. [Artículo primario](https://www.nature.com/articles/s41565-026-02333-8) · DOI declarado: 10.1038/s41565-026-02333-8.
   - **Observación:** nanopartículas de oro funcionalizadas con viologen se autoensamblan y desensamblan junto a un electrodo. Secuencias de pulsos con una diferencia de potencial de 100 mV producen crecimiento/encogimiento y perfiles de concentración que conservan información temporal. Los autores describen habituación y procesamiento de secuencias; el experimento usa 30 pulsos y dos nodos virtuales, y distingue nueve secuencias.
   - **Cálculo:** no se recalculan resultados; 100 mV y nueve secuencias son valores reportados por el artículo.
   - **Inferencia:** el material tiene una respuesta eléctrica dependiente de su historial. No equivale a conciencia, cerebro biológico ni red neuronal completa; los autores identifican el acoplamiento entre varios electrodos como un paso futuro.
   - **Recomendación:** alto potencial narrativo por el giro “un material puede habituarse”, siempre explicando que se trata de una respuesta física/electroquímica y no de aprendizaje consciente.
   - **Estado de fuente:** texto primario accesible; PENDING_CROSSREF porque no se obtuvo confirmación del registro Crossref ni redirección DOI en este corte.

2. **Exploring nonlinear body oscillations for natural quadruped gaits** — Nature Machine Intelligence, publicado en línea el 27 nov 2026. [Artículo primario](https://www.nature.com/articles/s42256-026-01320-x) · DOI declarado: 10.1038/s42256-026-01320-x.
   - **Observación:** el robot cuadrúpedo elástico eBert presenta seis modos normales no lineales; se validan en simulación y hardware. Cuatro modos produjeron las marchas previstas en el robot físico; dos no se sostuvieron por deslizamiento de transmisiones. El sistema usa un controlador de retroalimentación sencillo para compensar fricción y levantar los pies.
   - **Cálculo:** se conserva el conteo publicado (6 modos; 4 con marcha reproducida en hardware); no se extrapola eficiencia ni velocidad.
   - **Inferencia:** la mecánica del cuerpo puede organizar parte de la coordinación locomotora, pero no es un robot sin control ni todos los modos funcionaron físicamente.
   - **Recomendación:** candidato visual fuerte para explicar cómo el diseño mecánico produce distintas marchas; el fallo de dos modos aporta el límite experimental.
   - **Estado de fuente:** resumen y contenido principal del editor accesibles en la búsqueda; PENDING_CROSSREF.

3. **Accelerating inverse materials design using generative diffusion models with reinforcement learning (MatInvent)** — Nature Machine Intelligence, publicado en línea el 26 nov 2026. [Artículo primario](https://www.nature.com/articles/s42256-026-01334-5) · DOI declarado: 10.1038/s42256-026-01334-5.
   - **Observación:** combina difusión generativa y aprendizaje por refuerzo para proponer estructuras cristalinas dirigidas por propiedades. En tareas de un solo objetivo, los autores reportan convergencia hacia valores objetivo en unas 60 iteraciones y alrededor de 1,000 evaluaciones de propiedades; también estudian imanes de menor riesgo de suministro y dieléctricos de alta constante.
   - **Cálculo:** no se recalculan iteraciones ni evaluaciones; son cifras del artículo.
   - **Inferencia:** reduce parte del coste computacional de búsqueda en los problemas evaluados; no demuestra que los materiales propuestos se hayan sintetizado ni probado en laboratorio.
   - **Recomendación:** buen candidato para contar el cambio de “buscar a ciegas” a “optimizar hacia una propiedad”, dejando explícito que el resultado es diseño computacional.
   - **Estado de fuente:** PDF primario accesible; PENDING_CROSSREF.

4. **Generating proteins with computationally predicted functions and multiple states via multimodal diffusion (ProDiT)** — Nature Machine Intelligence, publicado en línea el 27 nov 2026. [Artículo primario](https://www.nature.com/articles/s42256-026-01329-2) · DOI declarado: 10.1038/s42256-026-01329-2.
   - **Observación:** ProDiT integra secuencia y estructura y fue entrenado con 128 millones de proteínas; el artículo informa diseños con función predicha para 463 términos Gene Ontology y un procedimiento para generar dos estados estructurales asociados a una misma secuencia. La evaluación funcional usa predicciones computacionales, entre ellas DeepFRI y ESMFold.
   - **Cálculo:** no se recalculan cifras ni tasas de éxito; se conservan las reportadas por los autores.
   - **Inferencia:** amplía el diseño de proteínas in silico, pero no prueba que las proteínas generadas funcionen en laboratorio. El propio artículo advierte que DeepFRI puede comportarse de forma variable con proteínas sintéticas y que los resultados dependen de la disponibilidad de datos.
   - **Recomendación:** candidato técnico con buen gancho sobre proteínas de dos estados; no afirmar que se fabricaron enzimas funcionales ni que se comprobó su actividad experimental.
   - **Estado de fuente:** página primaria y resumen accesibles; PENDING_CROSSREF.

### Compuertas y tendencias

- Se intentaron abrir los cuatro registros en api.crossref.org y los resolutores doi.org/dx.doi.org; la herramienta devolvió “URL not accessible” o “Internal Error”. Por tanto, ningún DOI queda marcado como verificado en Crossref o por resolución HTTP. Los DOI anteriores se transcriben únicamente desde las páginas editoriales y permanecen PENDING_CROSSREF.
- Los endpoints RSS definidos en scripts/tendencias.py se consultaron de nuevo; el acceso automatizado no produjo una lectura utilizable en este corte. Google Trends RSS México volvió a fallar por resolución del host; el respaldo HTML de Trends sí abrió y mostró 157 tendencias. En las primeras 25 visibles no apareció un tema científico apto; no se promovió ningún trend.
- **Decisión de preproducción:** no se creó storyboard. Los slots del 1–2 dic siguen ocupados o en conflicto; el escaneo de main del 3 dic encontró dos proyectos con publicación/video ya existente y una discrepancia entre el plan semanal y los metadatos de proyecto. No se asignó tema, estilo ni estado editorial.


## Corte complementario de radar — 2026-12-01 18:25 CDMX

### Ingesta y respaldo

Se reintentaron los feeds enumerados por `scripts/tendencias.py` y Google Trends México. Los endpoints RSS devolvieron estos errores:

- ScienceDaily `science.xml`: HTTP 400, `Unsupported content-type: application/xml`.
- ScienceDaily `health.xml`: HTTP 400, `Unsupported content-type: application/xml`.
- ScienceDaily `space_time.xml`: HTTP 404, `Not Found`.
- Phys.org: HTTP 400, `Unsupported content-type: text/xml`.
- NASA: HTTP 400, `Unsupported content-type: application/rss+xml`.
- ESA: HTTP 404, `Not Found`.
- Nature: HTTP 400, `Unsupported content-type: application/rss+xml`.
- EurekAlert: HTTP 404, `Not Found`.
- Agencia SINC: HTTP 404, `Not Found`.
- UNAM Global: HTTP 400, `Unsupported content-type: application/rss+xml`.
- Google Trends RSS México (`geo=MX`): HTTP 404, `Not Found`.

Respaldo oficial: la página HTML de Google Trends México sí cargó; los términos visibles estuvieron dominados por deportes, entretenimiento, finanzas, apoyos y clima. No apareció una tendencia científica útil para seleccionar tema. Se usaron páginas primarias de editoriales como respaldo documental, sin convertir tendencias de búsqueda en evidencia científica.

### Cinco candidatos recientes

| Prioridad | Candidato y fuente primaria | Observación verificable | Cálculo / inferencia | Recomendación y estado DOI |
|---|---|---|---|---|
| Alta | **Quaternary ammonium compounds in freshwater mussels**, *Environmental Chemistry Letters*, publicado 27-11-2026. DOI: `10.1007/s10311-026-01935-x`. [Artículo primario](https://link.springer.com/article/10.1007/s10311-026-01935-x) | El estudio analizó 88 muestras de dos especies, nueve compuestos y seis sitios fluviales alemanes, con muestras de 1997–2021. Hexadecyltrimethylammonium fue el compuesto más frecuente; se detectó en 57% de las muestras, con mediana reportada de 83 ng/g de peso seco y máximo de 4,500 ng/g. La acumulación no fue uniforme entre compuestos. | No se recalcularon los estadísticos. Inferencia limitada: ciertos QAC pueden quedar registrados en tejido de mejillones de agua dulce; esto no demuestra exposición ni daño en personas. | Candidato ambiental fuerte. Antes de storyboard se necesitan coordenadas publicadas de los seis sitios y revisión del suplemento. DOI visible en la página editorial; Crossref/resolvedor no quedó verificado en este run: `PENDING_CROSSREF`. |
| Alta | **Deep learning versus machine learning for biomarker discovery in cancer genomes**, *Genome Medicine*, publicado 27-11-2026; versión de registro 30-11-2026. DOI: `10.1186/s13073-026-01829-1`. [Artículo primario](https://link.springer.com/article/10.1186/s13073-026-01829-1) | El análisis comparó modelos en 5,365 muestras. En datos WES, deep learning no superó de forma consistente a los métodos clásicos; en datos de panel, HRD alcanzó PR-AUC 0.94 frente a 0.89. El rendimiento dependió del tipo de dato y biomarcador. | No se recalcularon las métricas. Inferencia: un modelo más complejo no gana automáticamente; la representación y el tipo de ensayo importan. | Buen candidato de alfabetización sobre IA y biomedicina. No presentarlo como herramienta clínica lista ni como recomendación diagnóstica; requiere validación externa. DOI visible; Crossref/resolvedor pendiente: `PENDING_CROSSREF`. |
| Alta | **Impact-stiffening materials modulated by host–guest interactions in polypseudorotaxanes**, *Nature Communications*, publicado 26-11-2026. DOI: `10.1038/s41467-026-78743-y`. [Artículo primario](https://www.nature.com/articles/s41467-026-78743-y) | El artículo describe un material flexible bajo deformación lenta que se endurece bajo impacto rápido; reporta un aumento de 48 veces en el módulo de almacenamiento bajo las condiciones experimentales indicadas y propiedades de autorreparación y reprocesabilidad. | Se conserva el factor 48 tal como lo reporta el artículo; no se extrapola a protección corporal probada en humanos. Inferencia: la velocidad de deformación cambia la respuesta mecánica del material. | Potencial visual alto. Debe explicarse como resultado de laboratorio, no como equipo protector ya validado. DOI visible en el artículo; Crossref/resolvedor pendiente: `PENDING_CROSSREF`. |
| Media | **Identification of fibril-forming antimicrobial peptides reveals structural plasticity and diverse amyloid architectures**, *Nature Communications*, publicado 27-11-2026. DOI: `10.1038/s41467-026-79584-5`. [Artículo primario](https://www.nature.com/articles/s41467-026-79584-5) | El trabajo muestra que péptidos antimicrobianos y asociados a virulencia seleccionados computacionalmente pueden formar fibrillas y adoptar estados estructurales regulados por el ambiente. | No se extrapola a todos los péptidos ni a enfermedad humana. Inferencia: las fibrillas amiloides no son exclusivamente un fenómeno patológico; algunas estructuras pueden cumplir funciones biológicas. | Candidato conceptual; requiere lectura completa de métodos y límites antes de guion. DOI visible; Crossref/resolvedor pendiente: `PENDING_CROSSREF`. |
| Baja / cautela | **Nuclear factor I connects H3K27M to a targetable purine dependency in diffuse intrinsic pontine glioma**, *Nature Communications*, publicado 26-11-2026. DOI: `10.1038/s41467-026-79694-0`. [Artículo primario](https://www.nature.com/articles/s41467-026-79694-0) | El estudio relaciona la mutación H3K27M con actividad de NFI y reprogramación del metabolismo de purinas. La inhibición de una enzima de la vía redujo la aptitud tumoral, ralentizó progresión ortotópica y prolongó supervivencia en ratones. | Los resultados descritos son preclínicos; no equivalen a eficacia ni tratamiento en pacientes. | Solo considerar con caveat explícito de modelos celulares/animales y sin promesas terapéuticas. DOI visible; Crossref/resolvedor pendiente: `PENDING_CROSSREF`. |

### Descartes por falsa novedad

Se excluyeron como candidatos nuevos los comunicados recientes cuyo artículo primario es anterior a la ventana de siete días: el remanente Pa 30 (10-10-2026), reciclaje de PVC (05-08-2026), dispositivo neuromórfico (09-04-2026), estudio de tiempo de pantalla (03-06-2026), metaanálisis de ultraprocesados (22-09-2026) y estudio de tortugas laúd (19-10-2026). El comunicado no se confundió con la fecha de publicación del artículo.

### Compuerta de salida

Los cinco candidatos quedan en radar, no en selección ni producción. La API de Crossref y el resolvedor DOI no fueron accesibles desde esta ejecución; por tanto, ninguno se marca `VERIFIED_CROSSREF`. No se creó storyboard: el cupo vigente del 01-12 y 02-12 está ocupado, y ningún candidato nuevo supera todavía todas las compuertas de DOI, coordenadas y slot.


### Límite de acceso y verificación DOI — corte 18:25

Las páginas primarias de Springer para QAC y Genome Medicine se abrieron y se leyó el resumen/artículo visible. Para los tres artículos de Nature Communications se obtuvo metadata y resumen desde los resultados indexados de la editorial, pero el acceso directo al sitio devolvió error interno/puerta de identidad; no se leyó el texto completo. Los resultados de resumen bastan para mantenerlos como candidatos de radar, no para escribir todavía una narración. Las consultas directas a `api.crossref.org` y `doi.org` tampoco fueron accesibles. Por tanto, los cinco DOI permanecen `PENDING_CROSSREF`; no se atribuye verificación Crossref ni se autoriza storyboard por esta revisión.


## Revalidación de fuentes 2026-12-01 18:54 CDMX

### Acceso a RSS y Trends
Se intentó abrir desde el lector web cada URL declarada en `scripts/tendencias.py` y Google Trends RSS. Resultados del lector web: ScienceDaily ciencia/salud/espacio = `Unsupported content-type application/xml`; Phys.org = `Unsupported content-type text/xml`; NASA, Nature y UNAM Global = `Unsupported content-type application/rss+xml`; ESA = `404 Not Found`; EurekAlert, SINC y Google Trends RSS = `URL not accessible`. La página HTML oficial de Google Trends México tampoco pudo abrirse directamente; el índice de búsqueda devolvió solo una instantánea parcial. **Estos son errores del lector web, no errores de ejecución de urllib en `tendencias.py`**: el script no se ejecutó en este turno y no se atribuyen estos mensajes al runtime del script. Se conserva el registro previo de errores de RSS como evidencia separada.

### Fuentes primarias abiertas
- Springer Nature, “Do biocidal quaternary ammonium compounds accumulate in freshwater mussels?”, publicado 27-nov-2026. Texto primario accesible: 88 muestras de dos especies; ATMAC-C16 detectado en 57%, máximo 4,500 ng/g de peso seco y mediana 83 ng/g. El propio artículo matiza que la señal de varios QAC puede deberse a material particulado ingerido; la evidencia de acumulación en tejido es más clara para ATMAC-C16 y, en menor grado, ADBAC-C18. DOI declarado por el editor: `10.1007/s10311-026-01935-x`. URL: https://link.springer.com/article/10.1007/s10311-026-01935-x
- Springer Nature, “End-to-end deep learning versus machine learning for biomarker discovery in cancer genomes”, publicado 27-nov-2026; versión de registro 30-nov-2026. Texto primario accesible: cohortes combinadas n=5,365; los resultados dependen del ensayo y del tipo de dato; la transferencia WES→panel no es uniforme y los autores recomiendan calibración/reentrenamiento específico antes de uso clínico. No convertirlo en afirmación de superioridad universal de DL ni en consejo médico. DOI declarado por el editor: `10.1186/s13073-026-01829-1`. URL: https://link.springer.com/article/10.1186/s13073-026-01829-1
- Los tres artículos de Nature Communications del radar siguen con acceso directo bloqueado por redirección 500 a `idp.nature.com/authorize`; solo hubo texto de índice de búsqueda. No se amplían sus claims a partir de ese acceso parcial.

### DOI y decisión editorial
Las consultas directas al endpoint de Crossref y a `doi.org` para los cinco DOI del radar devolvieron `URL not accessible` en este lector web. Que el editor muestre el DOI en la URL/cita no equivale a una comprobación Crossref/resolvedor. Mantener esos registros como `PENDING_CROSSREF`; no declarar DOI verificado ni crear storyboard. La preselección de candidatos sigue siendo investigación, no selección/producción; los slots del 01-dic y 02-dic continúan sin cupo libre según el control de cola.


## Corte complementario 2026-12-01 20:01 CDMX — investigación primaria

**Estado:** tres candidatos nuevos, ninguno seleccionado. No se creó storyboard: los slots 07:00 del 1 y 2 de diciembre están ocupados en main (Odiseo y Odín); los proyectos ya existentes en esta rama tampoco se duplican. Los tres candidatos quedan **PENDING_CROSSREF**: el editor del artículo muestra el DOI, pero no se logró verificarlo independientemente en Crossref/resolvedor.

### Candidatos

1. **Superconductividad en cupratos de capa infinita, con dopaje de huecos y electrones.**
   - Fuente primaria: Nature, publicado 2026-12-01 — https://www.nature.com/articles/s41586-026-11486-4
   - DOI declarado por el editor: 10.1038/s41586-026-11486-4.
   - **Observación:** el artículo reporta superconductividad en películas monocristalinas delgadas de (Ca,Li)CuO₂+δ y (Sr,Eu)CuO₂. Para el material dopado con huecos, el artículo informa dopaje aproximado de 0.07, inicio de transición por encima de 40 K y resistencia cero a 24 K.
   - **Cálculo:** ninguno añadido; se conservan los valores reportados por el artículo.
   - **Inferencia:** el interés no es “superconductividad a temperatura ambiente”, sino haber abierto una plataforma experimental para estudiar el dopaje de huecos en una estructura de capa infinita.
   - **Límite:** películas y condiciones experimentales específicas; no generalizar a materiales comerciales ni a temperatura ambiente.
   - **Estado DOI:** PENDING_CROSSREF.

2. **Bioelectrónica que se adapta a la piel mediante una transición reversible sólido-líquido.**
   - Fuente primaria: Nature Nanotechnology, versión de registro publicada 2026-11-30 — https://www.nature.com/articles/s41565-026-02318-7
   - DOI declarado por el editor: 10.1038/s41565-026-02318-7.
   - **Observación:** una red polimérica supramolecular se vuelve fluida al calentarse alrededor de 42 °C y vuelve a solidificarse al enfriarse. En la demostración sobre piel psoriásica, los electrodos reportan aproximadamente 96 % menos impedancia específica de área que electrodos comerciales de gel y registran señales electrocardiográficas de alta fidelidad.
   - **Cálculo:** ninguno añadido; el 96 % se conserva como comparación reportada por el artículo.
   - **Inferencia:** la transición permite que un dispositivo ya fabricado copie irregularidades de una superficie antes de recuperar rigidez; es una solución de interfaz, no una cura dermatológica.
   - **Límite:** no extrapolar el resultado de la demostración a todos los pacientes, sensores implantables ni uso clínico general.
   - **Estado DOI:** PENDING_CROSSREF.

3. **Inmovilización de iones para fabricar termoelectricidad de telururo de bismuto a escala de kilogramo.**
   - Fuente primaria: Nature Energy, versión de registro publicada 2026-11-30 — https://www.nature.com/articles/s41560-026-02167-7
   - DOI declarado por el editor: 10.1038/s41560-026-02167-7.
   - **Observación:** el artículo reporta barras cristalinas de escala kilogramo, factor de mérito máximo ZT = 1.41 a 400 K y módulos completos con eficiencia máxima cercana a 8 % bajo un gradiente de 200 K; informa estabilidad durante 500 ciclos térmicos y 1,200 horas a 493 K.
   - **Cálculo:** ninguno añadido; las cifras son las reportadas por el artículo.
   - **Inferencia:** el resultado apunta a recuperar parte del calor residual con módulos termoeléctricos más estables; no implica conversión eficiente de cualquier fuente de calor.
   - **Límite:** material, gradiente, módulos y protocolo de envejecimiento concretos; no generalizar a todos los generadores termoeléctricos.
   - **Estado DOI:** PENDING_CROSSREF.

### Consulta de tendencias y verificación

- Los feeds RSS definidos por `scripts/tendencias.py` se intentaron leer directamente; el lector no aceptó los tipos XML/RSS. Errores exactos:
  - ScienceDaily science, health y space_time: `400 Unsupported content-type: application/xml`.
  - Phys.org: `400 Unsupported content-type: text/xml`.
  - NASA: `400 Unsupported content-type: application/rss+xml`.
  - ESA Space Science: `404 Not Found`.
  - Nature RSS: `500 Redirected to https://idp.nature.com/authorize?... (non-retryable error)`.
  - EurekAlert y Agencia SINC: `URL ... is not accessible via this tool`.
  - UNAM Global: `400 Unsupported content-type: application/rss+xml`.
- Google Trends RSS México (`https://trends.google.com/trending/rss?geo=MX`) devolvió `URL ... is not accessible via this tool`. Respaldo oficial HTML: https://trends.google.com/trending?geo=MX, México / últimas 24 h; la página mostró 166 tendencias, con 25 en la primera vista. No apareció un tema científico claro entre esas primeras 25; “tormenta” fue tendencia, pero no se convirtió en candidato sin una fuente primaria y un ángulo verificable.
- Las consultas directas a `https://api.crossref.org/works/{DOI}` y `https://doi.org/{DOI}` para los tres DOI devolvieron `URL ... is not accessible via this tool`. No se marca ningún DOI como verificado.
- **Recomendación no vinculante:** bioelectrónica adaptable primero por su demostración visual y límite fácil de explicar; cupratos después por novedad científica con mayor complejidad; termoelectricidad tercero por aplicación industrial. No equivale a selección editorial ni autoriza un slot.
- No se ejecutó `scripts/tendencias.py` en el entorno del repositorio; este corte documenta los intentos de lectura directa y sus errores. No se generaron medios ni se consumieron créditos.


## Corte complementario — 2026-12-01 22:00 CDMX

### Reintento de feeds y respaldo de tendencias

Se reintentó abrir desde el visor web cada feed declarado en `scripts/tendencias.py` y Google Trends RSS México. Errores observados en esta interfaz:

| Fuente | Resultado exacto |
|---|---|
| ScienceDaily ciencia, salud y espacio | `400 Unsupported content-type: application/xml` |
| Phys.org | `400 Unsupported content-type: text/xml` |
| NASA News Release, Nature RSS y UNAM Global | `400 Unsupported content-type: application/rss+xml` |
| ESA Space Science | `404 Not Found` |
| EurekAlert, Agencia SINC y Google Trends RSS México | `URL ... is not accessible via this tool` |

Estos errores describen el visor web; **no prueban que los servidores estén caídos ni son errores de ejecución de `scripts/tendencias.py`**. El script no se ejecutó en este turno.

Respaldo oficial: Google Trends HTML México abrió en “Past 24 hours” y mostró 1–25 de 171 tendencias. Los primeros 25 términos visibles se concentraron en entretenimiento, deportes, becas, cotización y fechas; no apareció una tendencia científica admisible. No se convirtió ningún término en candidato sin fuente primaria.

### Dos candidatos nuevos — no seleccionados

#### 4. Un cuadrúpedo cuyos modos mecánicos producen distintas marchas

- **Artículo primario:** Annika Schmidt et al., “Exploring nonlinear body oscillations for natural quadruped gaits”, *Nature Machine Intelligence*, publicado el 27-11-2026. https://www.nature.com/articles/s42256-026-01320-x
- **DOI declarado por la editorial:** `10.1038/s42256-026-01320-x`.
- **Observación:** el robot eBert tiene 12 grados de libertad. Los autores identifican seis modos normales no lineales y los validan en simulación y hardware. En hardware, cuatro modos producen las marchas previstas; dos no llegan a desarrollarse plenamente por deslizamiento de las transmisiones de correa.
- **Inferencia:** parte de la coordinación del movimiento puede quedar codificada en la elasticidad y la geometría del robot, reduciendo la cantidad de control explícito necesaria.
- **Límite:** es una prueba de concepto en un robot concreto; los modos que funcionaron en simulación no se trasladaron todos al hardware. No afirmar que el robot camina sin control.
- **Recomendación:** candidato visual fuerte; el arco puede contrastar “el cuerpo también calcula” con los dos modos que fallaron en el prototipo.
- **Estado DOI:** `PENDING_CROSSREF`. El endpoint Crossref y `doi.org` devolvieron `URL ... is not accessible via this tool`; el DOI sí aparece en la página primaria.

#### 5. Microglía: proteger al cerebro del virus tiene un costo sináptico en ratones

- **Artículo primario:** Andrea Mihalić et al., “Chronically activated microglia restrict the reactivation of latent viral infection at the expense of neuronal synaptic connectivity”, *Nature Neuroscience*, publicado el 30-11-2026. https://www.nature.com/articles/s41593-026-02508-5
- **DOI declarado por la editorial:** `10.1038/s41593-026-02508-5`.
- **Observación:** en un modelo de infección latente por citomegalovirus murino, la microglía permaneció activada y ayudó a controlar la reactivación viral. En paralelo, se observó eliminación excesiva de espinas dendríticas en CA1 del hipocampo y deterioro del aprendizaje espacial en ratones; la depleción de microglía abolió esos déficits en el modelo.
- **Inferencia:** en este modelo animal, la vigilancia antiviral sostenida se asocia con un costo para la integridad sináptica.
- **Límite:** los resultados cognitivos son de ratones. El artículo incluye observaciones de tejido fetal humano y ensayos en cortes cerebrales, pero eso no demuestra deterioro cognitivo equivalente en personas. No convertirlo en consejo médico ni en afirmación clínica humana.
- **Recomendación:** candidato de alta curiosidad, condicionado a mantener explícito el modelo animal y separar los resultados humanos de los resultados conductuales murinos.
- **Estado DOI:** `PENDING_CROSSREF`. Crossref REST no fue accesible; `doi.org` redirigió a la puerta de identidad de Nature y el visor devolvió error 500. El DOI aparece en el resultado de la página primaria, pero no se declara resuelto por Crossref.

### Decisión del corte

Los tres candidatos prioritarios del corte anterior (superconductividad en películas delgadas, bioelectrónica adaptable y termoeléctricos con iones fijados) permanecen sin cambios. Con estos dos nuevos candidatos hay cinco opciones recientes en la lista prioritaria del 1-dic. Ninguna se marca como seleccionada ni en producción. No se crea storyboard: los slots del 1–2 dic siguen ocupados o en conflicto y los dos DOI nuevos permanecen `PENDING_CROSSREF`.
