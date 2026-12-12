# Radar CAPCOT — 2026-12-12

**Corte:** 2026-12-12, investigación web.  
**Rol:** radar documental; no selección editorial, QA ni handoff.  
**Resultado operativo:** cuatro candidatos recientes. **NO_CREAR_STORYBOARD**: los proyectos de fecha 2026-12-12 ya aparecen en `main` (Keiko, mitos del Sol y dos piezas de la tanda sobre vudú); la fecha está ocupada entre ramas. No se asigna otro slot ni se crea storyboard duplicado.

## Ingesta y rotación

- Se leyó `scripts/tendencias.py`: feeds científicos definidos (ScienceDaily, Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global) y Google Trends RSS México.
- No se pudo ejecutar el script desde el conector GitHub. Las URLs directas RSS de Nature, Phys.org y Google Trends RSS México no pudieron consultarse en esta interfaz; no se atribuye una ejecución del script ni se inventan errores de Python.
- Se usó respaldo oficial/editorial de NASA y comunicados institucionales de investigación, más páginas de artículos primarios.
- `main` contiene cuatro proyectos con prefijo 2026-12-12: `2026-12-12_animal-keiko`, `2026-12-12_lang-mitos-sol`, `2026-12-12_tanda2-07_vudu_dato` y `2026-12-12_tanda2-08_vudu_ciencia`. Se inspeccionaron los cuatro storyboards. No se crea un quinto paquete ni se asume que alguno esté publicado.
- El inventario de feature mantiene proyectos hasta 2026-12-03 y no aporta un slot nuevo del 12-dic. `cola/entrada` contiene material heredado anidado; el workflow solo admite JSON plano en raíz. No se promueve ni se redispatcha nada.

## Candidatos recientes

### 1. Un electrón libre y un fotón quedan entrelazados
- **Estudio primario:** Jan-Wilke Henke, Hao Jeng, Murat Sivis y Claus Ropers, “Observation of quantum entanglement between free electrons and photons”, *Nature Physics*, publicado 9-dic-2026.
- **URL primaria:** https://www.nature.com/articles/s41567-026-03508-9
- **DOI editorial:** https://doi.org/10.1038/s41567-026-03508-9 — **PENDING_CROSSREF** (artículo y DOI visibles en el editor; consulta API Crossref no accesible en esta sesión).
- **OBSERVADO:** el estudio usa un microscopio electrónico, prepara el electrón en una superposición de dos trayectorias y reconstruye el estado conjunto electrón-fotón mediante tomografía cuántica. La prueba de separabilidad de Peres–Horodecki se viola por más de siete desviaciones estándar.
- **LÍMITE:** no significa que dos partículas se comuniquen ni que el microscopio ya tenga una aplicación comercial cuántica. Las aplicaciones de imagen mejorada son potenciales.
- **CÁLCULO:** no se añadió cálculo propio.
- **INFERENCIA editorial:** buen gancho visual: un microscopio no solo observa electrones; puede producir y medir correlaciones cuánticas con la luz que emiten.
- **RECOMENDACIÓN:** prioridad alta; explicar primero qué se midió y qué significa entrelazamiento sin personificarlo.

### 2. Las larvas de mosca también participan en la microbiología del vino
- **Estudio primario:** Hübner et al., “Drosophila larvae drive the amplification of grape yeasts behind wine fermentation”, *Proceedings of the Royal Society B*, 2026; artículo 293:20261068.
- **Comunicado institucional:** https://www.inrae.fr/en/news/importance-fly-larvae-winemaking
- **DOI editorial:** https://doi.org/10.1098/rspb.2026.1068 — **PENDING_CROSSREF**.
- **OBSERVADO:** INRAE informa que el estudio combinó identificación de levaduras transportadas por moscas adultas, cuantificación en uvas y experimentos de laboratorio con uvas infestadas por huevos/larvas. El comunicado reporta entre 100,000 y un millón de veces más células de levadura en una uva infestada que en una sana.
- **LÍMITE:** el resultado no demuestra que las larvas sean necesarias en toda fermentación ni que determinen por sí solas el sabor final. El rango numérico debe cotejarse con el artículo íntegro y sus condiciones experimentales.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** la fermentación espontánea puede depender de una cadena ecológica menos obvia que “la levadura aparece en la uva”.
- **RECOMENDACIÓN:** prioridad alta por claridad narrativa; leer métodos y distinguir moscas adultas, huevos, larvas y levaduras antes de redactar.

### 3. Las rocas lunares conservan una cronología de impactos
- **Fuente institucional:** NASA Science, “Rock Patterns on Moon Reveal Hidden History, NASA Scientists Find”, 10-dic-2026.
- **URL:** https://science.nasa.gov/blogs/science-news/2026/12/10/moon-rock-patterns-reveal-hidden-history/
- **Estudio primario:** comunicado cita un artículo en *Geophysical Research Letters* del 7-dic; DOI y metadatos primarios **PENDING_SOURCE** en este corte.
- **OBSERVADO:** NASA resume una relación entre abundancia de rocas y edad de superficies en llanuras volcánicas lunares; también describe agrupaciones alrededor de cráteres pequeños, cráteres secundarios y fallas tectónicas.
- **LÍMITE:** la posible disminución del bombardeo hace unos 3,500 millones de años se presenta como interpretación de los patrones, no como datación directa de un único evento.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** la superficie lunar funciona como archivo geológico que se modifica lentamente por impactos y acumulación de regolito.
- **RECOMENDACIÓN:** prioridad media; no producir hasta recuperar y leer el artículo primario.

### 4. Una prueba de pulsos para estimar desgaste de baterías usadas
- **Estudio reportado:** “A rapid and scalable observable for battery capacity loss detection enabled by symmetric bipolar pulse perturbations”, *Joule*, publicado 11-dic-2026.
- **Referencia secundaria de localización:** https://stemsynapse.org/papers/2026-12-12/
- **DOI reportado:** 10.1016/j.joule.2026.102758 — **PENDING_CROSSREF**; falta recuperar la página primaria del editor y verificar métodos/dataset.
- **OBSERVADO en la fuente secundaria:** describe pulsos eléctricos simétricos y una respuesta de voltaje asimétrica asociada con pérdida irreversible de capacidad en baterías comerciales retiradas, de tres químicas. Reporta una prueba completa de unos tres minutos.
- **LÍMITE:** no afirmar que el método diagnostica cualquier batería, ni extrapolar exactitud, vida útil restante o seguridad sin leer el artículo.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** una prueba breve podría estimar parte del desgaste sin reconstruir todo el historial de uso.
- **RECOMENDACIÓN:** prioridad media; pendiente artículo primario, tamaño de muestra, métricas de error y validación externa.

## Verificación independiente y decisión

- **DOI/Crossref:** ninguno queda marcado como verificado por Crossref. La página editorial confirma DOI para los dos primeros estudios; el candidato lunar carece aún de DOI primario recuperado y el de baterías solo tiene referencia secundaria en este corte.
- **Fuentes:** se priorizaron páginas editoriales/institucionales y artículos primarios cuando fueron accesibles. La fuente secundaria de baterías se usa solo para descubrir el candidato, no para cerrar claims.
- **Slot:** no crear storyboard para 2026-12-12; cuatro proyectos de esa fecha ya constan en `main`. El radar no ocupa slot.
- **Estado:** radar documental creado; ningún storyboard, QA, handoff, workflow, medio, publicación o programación generado.


## Addendum de verificación — 2026-12-12 12:00 CDMX

Esta sección actualiza únicamente el estado de fuentes; no cambia selección, slot ni autorización editorial.

### Candidato lunar — DOI y artículo primario recuperados
- **OBSERVADO / CROSSREF VERIFICADO:** Crossref devuelve registro journal-article para Nypaver y Morgan, “Constraining the Distribution and Evolution of Surface Rock Populations Across the Lunar Maria”, *Geophysical Research Letters*, DOI `10.1029/2026gl122906`, publicado en línea el 7-dic-2026; volumen 53, número 23. El registro incluye resumen y enlace del editor AGU/Wiley.
- **URL del registro:** https://api.crossref.org/works/10.1029/2026GL122906
- **URL editorial registrada:** https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2026GL122906
- **Corrección de estado:** el candidato 3 deja de estar `PENDING_SOURCE` para identificación bibliográfica/DOI. El artículo primario está localizado y su resumen es accesible; lectura del texto completo y evaluación metodológica siguen pendientes. No se convierte en storyboard porque el slot 2026-12-12 está ocupado en main.
- **Límite de claim:** el resumen atribuye dos correlaciones entre densidad de rocas y edad superficial, relacionadas con variaciones del flujo de impactos; no autoriza narrar como hecho demostrado que el bombardeo cesó exactamente hace 3,500 millones de años. NASA lo formula como posible pista.

### Candidato de baterías — corrección de cronología y fuente
- La página institucional de Chalmers confirma el título, autores, revista *Joule*, volumen 11, artículo 102758 y DOI `10.1016/j.joule.2026.102758`. Sin embargo, la ficha de Chalmers lo etiqueta como artículo de **2027**, aunque su DOI contiene 2026 y su última actualización figura 30-nov-2026.
- **Estado:** mantener `PENDING_CROSSREF` y no presentarlo como publicación del 11-dic-2026 hasta resolver la discrepancia de año/fecha en el registro editorial/Crossref. La fuente secundaria usada para descubrirlo no cierra esa compuerta.
- **Fuente institucional:** https://research.chalmers.se/en/publication/555128

### DOI restantes
- Los endpoints Crossref consultados para `10.1098/rspb.2026.1068` y `10.1016/j.joule.2026.102758` no fueron accesibles desde esta interfaz (error de apertura del endpoint); no se marca Crossref verificado por inferencia a partir del DOI editorial.
- Para el estudio de larvas, INRAE sí enlaza el DOI y da la referencia completa del artículo primario, pero el estado Crossref permanece pendiente hasta una respuesta verificable del registro.

### Fuentes consultadas en este addendum
- NASA Science, 10-dic-2026: https://science.nasa.gov/blogs/science-news/2026/12/10/moon-rock-patterns-reveal-hidden-history/
- Crossref, registro lunar: https://api.crossref.org/works/10.1029/2026GL122906
- Chalmers, ficha del artículo de baterías: https://research.chalmers.se/en/publication/555128
- INRAE, comunicado de larvas y vinificación, 9-dic-2026: https://www.inrae.fr/en/news/importance-fly-larvae-winemaking

**Resultado operativo:** investigación bibliográfica ampliada y estado de fuentes corregido; no se creó storyboard ni se ocupó un slot, no se ejecutó workflow, no se generaron medios ni se publicó.
