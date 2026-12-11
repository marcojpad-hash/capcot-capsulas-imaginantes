# Radar CAPCOT — 2026-12-11

**Corte:** 2026-12-11, consulta web de esta sesión.  
**Rol:** investigación preliminar; no selección editorial ni handoff.  
**Resultado operativo:** 4 candidatos recientes identificados. **NO_CREAR_STORYBOARD**: la consulta directa a Crossref y al resolvedor DOI no está disponible en esta sesión; los DOI mostrados por los editores quedan como PENDING_CROSSREF. No se reserva ni se ocupa el slot fijo de 23:30.

## Ingesta y rotación

- No se ejecutó `scripts/tendencias.py`: el conector GitHub permite leer el script, pero no ejecutarlo en el repositorio.
- RSS científicos probados directamente:
  - `https://www.nature.com/nature.rss` → `URL https://www.nature.com/nature.rss is not accessible via this tool.`
  - `https://phys.org/rss-feed/` → `URL https://phys.org/rss-feed/ is not accessible via this tool.`
- Google Trends RSS México:
  - `https://trends.google.com/trending/rss?geo=MX` → `URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool.`
- Respaldo oficial consultado: Google Trends México, últimas 24 horas: https://trends.google.com.mx/trending?geo=MX
- **OBSERVADO en el respaldo:** las tendencias visibles estuvieron dominadas por fútbol, videojuegos, búsquedas de personas y peso mexicano; no se identificó una tendencia científica directa. La señal se usa solo como contexto de demanda, nunca como evidencia científica.
- Rotación: se revisaron los árboles recursivos de feature y main, los registros editoriales principales y las asignaciones de proyectos. Main ya contiene paquetes fechados 12, 14, 16, 18, 20, 21, 22 y 24-dic; no aparece un proyecto fechado 11-dic en el inventario consultado. El slot fijo 23:30 del 11-dic no aparece ocupado por un project_id en los registros consultados. Esto no autoriza por sí solo un storyboard: falta cerrar DOI/Crossref.
- Los temas de este radar no repiten los candidatos del radar 10-dic (elefante, polinizadores, perros, interferometría en líquidos).

## Candidatos recientes

### 1. El fuego no responde igual en todos los ecosistemas
- **Estudio:** Qingyang Liu et al., “Global fire activity shows opposing associations with vegetation state across fuel- and moisture-limited ecosystems”, *npj Climate and Atmospheric Science*, publicado 11-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41612-026-01617-z
- **DOI editorial:** 10.1038/s41612-026-01617-z — **PENDING_CROSSREF**.
- **OBSERVADO:** el resumen editorial indica asociaciones opuestas entre actividad del fuego y estado de la vegetación en ecosistemas limitados por combustible y en ecosistemas limitados por humedad.
- **LÍMITE:** el título y resumen no autorizan a afirmar causalidad universal ni a simplificar todos los incendios como efecto de sequía o exceso de vegetación. Hace falta leer métodos, escalas y definición de estados de vegetación.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** buen contraste para desmontar la idea de que más vegetación siempre significa más fuego o que menos humedad explica todos los patrones.
- **RECOMENDACIÓN:** prioridad alta para lectura completa y extracción de un ejemplo geográfico documentado; no inventar coordenadas.

### 2. Un EEG de superficie frente a señales dentro del cerebro
- **Estudio:** “Scalp EEG predicts intracranial brain activity in humans”, *Nature Communications*, publicado 10-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80628-z
- **DOI editorial:** pendiente de confirmar en la página completa y Crossref; **PENDING_CROSSREF**.
- **OBSERVADO:** el título y la ficha editorial identifican un estudio en humanos sobre la relación predictiva entre EEG de superficie y actividad intracraneal.
- **LÍMITE:** no se dispone aquí del resumen completo ni de métricas de rendimiento; no afirmar que el EEG externo sustituye mediciones intracraneales ni que permite leer pensamientos.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** contraste potente entre una señal medida en el cuero cabelludo y registros más próximos a la actividad cerebral.
- **RECOMENDACIÓN:** prioridad media; requiere lectura completa, tamaño de muestra, tarea experimental y validación fuera de muestra antes de formular cualquier claim.

### 3. La resistencia de una roca estimada sin romper cada muestra
- **Estudio:** Pouya Koureh Davoodi y Mohammad Rezaei, “Predicting rock uniaxial compressive strength using a hybrid metaheuristic-machine learning framework with SHAP interpretability”, *Scientific Reports*, publicado 11-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41598-026-83929-x
- **DOI editorial:** 10.1038/s41598-026-83929-x — **PENDING_CROSSREF**.
- **OBSERVADO:** el resumen editorial presenta un marco de estimación de resistencia a compresión uniaxial con aprendizaje automático e interpretabilidad SHAP; el artículo motiva el problema por el carácter destructivo y lento de los ensayos directos.
- **LÍMITE:** no se conocen desde la ficha consultada el conjunto de datos, el error predictivo ni la generalización entre tipos de roca. Un modelo no equivale a una prueba física universal.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** puede narrarse como la diferencia entre romper una muestra para medirla y estimar su resistencia a partir de señales indirectas.
- **RECOMENDACIÓN:** prioridad media-baja; solo avanzar si el texto completo aporta una comparación clara contra ensayos y un límite fácil de explicar.

### 4. Diferencias celulares asociadas con sexo y estrógeno en un modelo de esquizofrenia
- **Estudio:** Denis Reis de Assis et al., “Sex differences in transcriptome and estrogen effects on cellular phenotypes in an iPSC-NPC model of schizophrenia”, *Translational Psychiatry*, publicado 11-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41398-026-04602-5
- **DOI editorial:** 10.1038/s41398-026-04602-5 — **PENDING_CROSSREF**.
- **OBSERVADO:** la ficha editorial describe análisis de diferencias transcriptómicas y efectos de estrógeno en un modelo de células progenitoras neurales derivadas de iPSC.
- **LÍMITE:** un modelo celular no explica por sí solo diferencias clínicas entre personas ni permite extrapolar a diagnóstico, tratamiento o conducta.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** permite explicar qué puede y qué no puede revelar un modelo celular sobre procesos complejos.
- **RECOMENDACIÓN:** prioridad baja para audiencia general; requiere mucho contexto y lectura íntegra antes de convertirlo en cápsula.

## Verificación DOI y decisión

- Se intentó consultar Crossref REST para los cuatro DOI de los candidatos con DOI explícito; el endpoint devolvió `URL is not accessible via this tool`.
- No se etiqueta ningún DOI como VERIFICADO. Los enlaces editoriales son fuentes primarias accesibles en la búsqueda, pero no sustituyen la compuerta Crossref/resolvedor exigida por el contrato.
- No se creó storyboard. No se creó ni modificó cola, estado Grok, datos de rotación o publicación. No se generaron medios, no se disparó workflow y no se consumieron créditos.

**Estado final:** radar creado; cuatro candidatos registrados; Google Trends RSS y feeds RSS científicos inaccesibles desde esta herramienta, con respaldo oficial de Google Trends consultado; DOI/Crossref pendiente; **PENDING_SOURCE para producción/handoff hasta completar verificación formal**.
