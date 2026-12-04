# RADAR CAPCOT — 2026-12-03

**Corte:** 2026-12-03, consulta de fuentes en esta ejecución. **Rama:** `feature/capcot-video-discovery-continuity`.
**Estado:** cuatro candidatos recientes documentados. Ninguno seleccionado ni asignado a storyboard. El control del día ya registra producción/publicación preexistente en main para 12:00 y 18:00; 23:30 es el slot fijo de dato del día, pero no se asigna sin reconciliar primero la rotación, el historial y los registros de publicación. No se crea storyboard en este run.

## Ingesta y límites

Se leyó `scripts/tendencias.py`; sus fuentes configuradas son ScienceDaily (tres feeds), Phys.org, NASA, ESA Space Science, Nature, EurekAlert, SINC, UNAM Global y Google Trends RSS México.

La apertura directa de los cinco endpoints probados desde esta interfaz no permitió recuperar el contenido RSS. Error visible común del navegador de consulta: `Internal Error: URL is not accessible via this tool`. Esto no equivale a haber ejecutado el script ni permite atribuir un error HTTP al servidor RSS. No se atribuye ingesta XML. Google Trends RSS México tampoco pudo leerse; no se sustituye con una afirmación de tendencias ni se inventa un resultado del HTML.

Se usaron páginas de artículos primarios de Nature fechadas 2-dic-2026, además de una página institucional para contrastar el trabajo de tardígrados. Los DOI enlazan a las páginas editoriales que muestran el DOI y la fecha de versión de registro. No se pudo consultar directamente Crossref REST en esta interfaz; se registra **DOI_RESUELTO_EN_EDITORIAL / CROSSREF_NO_VERIFICADO**, no una validación Crossref.

## Candidatos

### 1. Un tardígrado prepara sus células antes de perder el agua
- **Primaria:** Nogales Moral et al., Nature, publicado 2-dic-2026. https://www.nature.com/articles/s41586-026-11365-y
- **DOI:** https://doi.org/10.1038/s41586-026-11365-y — DOI visible en la ficha editorial y corroborado por la página institucional de Max Perutz Labs; Crossref REST no verificado en esta sesión.
- **Observación:** en células de almacenamiento de *Ramazzottius varieornatus*, el estudio describe un citoplasma densamente empaquetado y ribosomas mayoritariamente inactivos antes de la desecación. Durante la rehidratación se reactiva transitoriamente una fracción de la traducción; bloquear la síntesis proteica durante la recuperación perjudicó la recuperación observada.
- **Cálculo:** el trabajo cuantifica proteínas, densidad celular y actividad de traducción; no extrapolar esos valores a todos los tardígrados ni a todos los tejidos.
- **Inferencia:** parte de la resistencia puede estar preparada de antemano en la arquitectura y el estado molecular de células concretas.
- **Límite:** modelo celular ex vivo y especie estudiada; no demuestra un mecanismo universal ni que sobrevivan literalmente sin agua en cualquier condición.
- **Recomendación:** prioridad alta por el giro «no se apagan y luego se reparan: parte del sistema ya está en pausa». Evitar claims de inmortalidad o supervivencia ilimitada.

### 2. El huevo de emú resiste por fuera y cede desde dentro
- **Primaria:** Stoddard et al., Nature 660, 138–147 (2026), publicado 2-dic-2026. https://www.nature.com/articles/s41586-026-11323-8
- **DOI:** https://doi.org/10.1038/s41586-026-11323-8 — DOI y fecha visibles en la ficha editorial; Crossref REST no verificado en esta sesión.
- **Observación:** experimentos con huevos de emú describen cómo la geometría de la cáscara, los conos mamilares internos y la membrana redistribuyen tensiones. La estructura resiste fallas prematuras y facilita la fractura cuando la carga actúa desde dentro.
- **Cálculo:** las propiedades mecánicas y pruebas de carga son resultados experimentales del artículo; no convertirlas en una regla cuantitativa para todas las aves.
- **Inferencia:** la misma arquitectura puede combinar protección durante el desarrollo y fractura durante la eclosión.
- **Límite:** el emú es el modelo experimental central; no atribuir idéntico comportamiento a cada especie ni decir que el polluelo rompe el huevo por una debilidad simple.
- **Recomendación:** prioridad alta: paradoja mecánica clara y visual. La página editorial advierte que algunos ensayos comparativos de carga usaron muestras muy pequeñas; no construir el guion sobre esos subensayos.

### 3. El bosque avanza en parches que se protegen del fuego
- **Primaria:** Hockridge et al., Nature, publicado 2-dic-2026. https://www.nature.com/articles/s41586-026-11347-0
- **DOI:** https://doi.org/10.1038/s41586-026-11347-0 — DOI y fecha visibles en la ficha editorial; Crossref REST no verificado en esta sesión.
- **Observación:** en el Parque Nacional Odzala-Kokoua, República del Congo, el estudio describe matorrales o núcleos de vegetación leñosa dentro de la sabana; la facilitación entre plantas y la menor exposición al fuego favorecen crecimiento y expansión.
- **Cálculo:** los autores siguieron 327 parches de sabana y reportan que 94 desaparecieron en ocho años; esa cifra pertenece al área y periodo estudiados.
- **Inferencia:** dispersión de semillas y cooperación entre plantas pueden acelerar una transición de paisaje, no solo el avance desde el borde del bosque.
- **Límite:** un parque y un mosaico ecológico concretos; no pronostica la desaparición de todas las sabanas ni elimina el papel de factores abióticos.
- **Recomendación:** prioridad media-alta, con foco en cómo pequeños refugios vegetales alteran el régimen local de fuego. La nota de Nature News sirve solo como contexto; los claims deben salir del artículo primario.

### 4. Los enlaces de un polímero no se rompen al azar
- **Primaria:** Davis et al., Nature, publicado 2-dic-2026. https://www.nature.com/articles/s41586-026-11343-4
- **DOI:** https://doi.org/10.1038/s41586-026-11343-4 — DOI editorial corroborado por el registro informativo de MIT/Phys.org; Crossref REST no verificado en esta sesión.
- **Observación:** el artículo reporta que enlaces éster en lazos primarios de redes poliméricas se hidrolizan más rápido que enlaces químicamente equivalentes en lazos no primarios; el efecto se estudió en poliésteres lineales, hidrogeles y termoestables hidrofóbicos.
- **Cálculo:** velocidades relativas y resultados mecánicos corresponden a sistemas experimentales y simulaciones descritos por los autores; no se asignan porcentajes ausentes de la ficha consultada.
- **Inferencia:** la topología de la red modifica el acceso local a enlaces y puede desacoplar degradación química y pérdida de rigidez.
- **Límite:** no demuestra por sí solo un método industrial de reciclaje PET ni que todas las enzimas corten preferentemente cualquier lazo.
- **Recomendación:** prioridad media; buen mecanismo contraintuitivo, pero exige explicar qué es un lazo de polímero sin convertir la cápsula en una clase abstracta.

## Priorización y decisión de producción

1. Tardígrados: mejor giro biológico, con límites claros del modelo celular.
2. Huevo de emú: mejor paradoja visual y mecánica; controlar la generalización de los ensayos.
3. Bosque del Congo: mejor arco ecológico a escala de paisaje; requiere mapa regional y cautela causal.
4. Polímeros: interesante para materiales y reciclaje, pero el puente a PET debe mantenerse como posible aplicación, no resultado demostrado.

**Rotación:** el inventario visible de proyectos ya contiene cápsulas recientes sobre bosques (1-dic), y los temas de tardígrados, huevos y polímeros tienen antecedentes temáticos en el repositorio. La unicidad editorial no queda certificada sin reconstruir la rotación completa y estilos usados. No se asigna slot.

**Conflictos conocidos del día:** `2026-12-03_animal-xin-xin` ocupa 12:00 con procesamiento/publicación preexistente en main; `2026-12-03_milgram-obediencia` ocupa 18:00 con procesamiento/publicación preexistente en main. Aplicar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y no duplicar. El control del día registra además recepción Grok individual no confirmada para ambos; no inferirla de los registros de producción.

**Siguiente paso mínimo:** completar auditoría de la rotación e historial de slots, confirmar si 23:30 está libre en main y feature, y verificar Crossref para el candidato que resulte seleccionado. Solo entonces redactar storyboard en `proyectos/<project_id>/storyboard.json`. Sin promoción ni estados Grok.

## Fuentes consultadas
- Nature, tardígrados: https://www.nature.com/articles/s41586-026-11365-y
- Max Perutz Labs, contraste institucional: https://www.maxperutzlabs.ac.at/news/latest-news/l/ready-for-life-on-pause-100508
- Nature, cáscara de huevo: https://www.nature.com/articles/s41586-026-11323-8
- Nature, expansión forestal: https://www.nature.com/articles/s41586-026-11347-0
- Nature, topología de polímeros: https://www.nature.com/articles/s41586-026-11343-4
- MIT/Phys.org, contexto del estudio de polímeros: https://phys.org/news/2026-12-chemists-bond-reactions-loops.html

## Revalidación de feeds y Trends — 2026-12-03, 20:04 CDMX

- Se reintentó la lectura de ScienceDaily Science RSS (https://www.sciencedaily.com/rss/top/science.xml), Phys.org RSS (https://phys.org/rss-feed/) y Google Trends RSS México (https://trends.google.com/trending/rss?geo=MX). En los tres intentos la interfaz devolvió literalmente: `Internal Error ()` y `URL is not accessible via this tool`. Esto no prueba un error HTTP del servidor ni equivale a ejecutar `scripts/tendencias.py`; no se declara XML ingerido.
- Respaldo oficial: Google Trends Trending Now México, últimas 24 horas: https://trends.google.com/trending?geo=mx. Observación: «contingencia ambiental» figuró con 100K+ búsquedas y activa; «nueva variante covid» con 2K+ y activa; el resto de los primeros resultados fue mayoritariamente deportivo o de entretenimiento. Son señales de búsqueda, no evidencia científica ni validación de una noticia.
- Decisión: no convertir esas tendencias en storyboard ni en claim científico. Se conserva el radar de cuatro candidatos respaldados por fuentes editoriales primarias; no se selecciona ni asigna slot nuevo.
