# Radar CAPCOT — 2026-12-10

**Corte:** 2026-12-10, 00:04 CDMX.  
**Estado:** INVESTIGACIÓN PRELIMINAR; no es selección editorial ni handoff.  
**Resultado operativo:** 4 candidatos primarios localizados. **NO_CREAR_STORYBOARD**: los DOI aún no quedaron verificados por Crossref/resolvedor independiente y el slot 23:30 no aparece en las ventanas vigentes de `data/horarios.json` (06:30–07:30 y 16:30–18:00). No se reserva ni se ocupa slot.

## Ingesta y límites

- No se ejecutó `scripts/tendencias.py`: el conector GitHub permite leer archivos, pero no ejecutar el script en el repositorio.
- Se intentó abrir estos feeds: `https://www.nature.com/nature.rss`, `https://phys.org/rss-feed/`, `https://www.nasa.gov/news-release/feed/` y `https://trends.google.com/trending/rss?geo=MX`. Respuesta de la herramienta en cada intento: `Internal Error ()`; el recurso se reportó como no accesible. No se afirma que se hayan parseado.
- Respaldo oficial de Google Trends: página “Tendencias actuales — México”, ventana de últimas 24 horas, consultada el 10-dic-2026: https://trends.google.com.mx/trending?geo=MX
- Entre los términos destacados aparecieron búsquedas deportivas (Palmeiras–Toluca, Arsenal–Real Madrid), “frío”, “inflación”, “estafa”, “Florence Cassez” y “contingencia ambiental mañana”. No se detectó una tendencia científica directa que respalde alguno de los cuatro candidatos. Las tendencias son contexto de demanda, no evidencia científica.
- Crossref REST por DOI y el resolvedor DOI directo no pudieron abrirse desde esta herramienta: respuesta literal `URL is not accessible via this tool`. Los DOI se copian de las páginas editoriales primarias, pero se mantienen como **PENDING_CROSSREF**. No se afirma validación Crossref.

## Candidatos recientes

### 1. El elefante que quedó junto a cientos de herramientas
- **Paper:** David R. Braun et al., “The oldest known elephant butchery event”, *Nature*, publicado 09-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11386-7
- **DOI editorial:** https://doi.org/10.1038/s41586-026-11386-7 — **PENDING_CROSSREF**.
- **OBSERVADO:** el sitio Ali Toyta 2, en Afar (Etiopía), está fechado en 2.6 millones de años y conserva restos de un solo cadáver de elefante junto con cientos de herramientas de piedra.
- **LÍMITE:** asociación espacial y tafonómica no equivale por sí sola a reconstruir cada acción de los homininos. El guion tendría que distinguir marcas, herramientas, transporte y conducta inferida.
- **CÁLCULO:** ninguno añadido; se conserva la datación reportada por el artículo.
- **INFERENCIA editorial:** buen relato visual de una escena arqueológica congelada en el tiempo; candidato fuerte si el texto completo confirma la interpretación de las marcas.
- **RECOMENDACIÓN:** prioridad alta para lectura completa y revisión de figuras/suplemento.

### 2. Polinizadores y cosechas: el valor que no se ve
- **Paper:** Diana Obregon et al., “The contribution of animal pollinators to world crops”, *Nature*, publicado 09-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11389-4
- **DOI editorial:** https://doi.org/10.1038/s41586-026-11389-4 — **PENDING_CROSSREF**.
- **OBSERVADO:** metaanálisis de 893 estudios en 80 países; evalúa 436 cultivos. El artículo informa que 89% de los cultivos aumentan su rendimiento con polinización animal y estima una contribución de 13.4% a la producción agrícola anual mundial.
- **LÍMITE:** el 13.4% es una estimación agregada; no significa que cada cultivo dependa igual ni que la ausencia de polinizadores reduzca toda cosecha en esa proporción. Casi la mitad de los cultivos regionales está representada por un solo estudio, según la discusión del artículo.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** conecta biodiversidad con alimentos cotidianos y permite desmontar la idea de que solo importan abejas melíferas.
- **RECOMENDACIÓN:** prioridad alta; antes de guion, elegir un cultivo regional con evidencia suficiente y evitar universalizar el promedio global.

### 3. Las razas de perros tienen raíces medievales
- **Paper:** “Lineages leading to European dog breeds diverged by the high Middle Ages”, *Nature*, publicado 09-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11383-w
- **DOI editorial:** https://doi.org/10.1038/s41586-026-11383-w — **PENDING_CROSSREF**.
- **OBSERVADO:** análisis de 51 genomas antiguos de perros europeos; los autores detectan diferenciación de algunos linajes hace alrededor de mil años y proponen que preceden a grupos modernos como galgos, lebreles y dachshund.
- **LÍMITE:** no significa que las razas actuales ya existieran con su forma moderna en la Edad Media; el artículo habla de linajes precursores, mientras que muchas razas modernas se fijaron mediante selección más reciente.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA editorial:** contraste atractivo entre perros medievales y razas modernas, con una advertencia clara contra proyectar categorías actuales al pasado.
- **RECOMENDACIÓN:** prioridad media-alta; revisar árbol filogenético y muestras antes de formular el gancho.

### 4. Medir electrones en líquidos con resolución de attosegundos
- **Paper:** Angana Mondal et al., “Attosecond interferometry of electron recollision in solutions”, *Nature*, publicado 09-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11387-6
- **DOI editorial:** https://doi.org/10.1038/s41586-026-11387-6 — **PENDING_CROSSREF**.
- **OBSERVADO:** el equipo demuestra interferometría de alta generación armónica en líquidos y soluciones acuosas; reporta pendientes de 208 ± 55 as/eV en etanol y 124 ± 42 as/eV en agua. En soluciones salinas observa mínimos de interferencia dependientes del soluto y la concentración.
- **LÍMITE:** es una técnica experimental especializada; no se debe traducir como “fotografiar electrones” ni presentar el attosegundo como duración de toda la experiencia química.
- **CÁLCULO:** las cifras se transcriben con sus incertidumbres; no se recalculan.
- **INFERENCIA editorial:** candidato científicamente potente, pero exige una analogía visual muy controlada para no falsear el fenómeno.
- **RECOMENDACIÓN:** prioridad media; solo avanzar con guion tras revisar métodos y figuras.

## Control de slot y duplicación

- La búsqueda de repositorio encontró proyectos del 10-dic ya existentes: `2026-12-10_baldr-muerdago-frazer` y dos paquetes `2026-12-10_tanda2-05_estigmas_dato` / `2026-12-10_tanda2-06_estigmas_ciencia`. No se duplican.
- **Corrección de calendario:** `RESUMEN.md` conserva una fila antigua de 17:15, pero su propia actualización del 28-nov dice que fue reemplazada por la opción B. `PAQUETE_PECAS.md` y `metadata.json` confirman Baldr para **viernes 11-dic, 12:00 CDMX**, en estado `PROPUESTA — no programar / sin render`; es `publishAt_propuesta`, no una publicación confirmada. Para el 10-dic, la misma parrilla reserva Eliade a las 12:00. Los dos paquetes Tanda 2 de estigmas tienen `publish_cdmx` 00:30 y 01:30 en sus metadatos de main.
- `data/programacion.json` y `data/historial_youtube.json` no existen en la ruta consultada (GitHub 404); no se usan como prueba de hueco.
- La parrilla vigente consultada no incluye 23:30; por eso no se redacta storyboard ni se marca un slot libre.
- Estado de este radar: **4 CANDIDATOS / 0 SELECCIONADOS / 0 STORYBOARDS / 0 HANDOFFS**.

## Próxima compuerta

1. Reintentar DOI en Crossref/resolvedor cuando el endpoint sea accesible.
2. Leer fuentes completas y suplementos de los candidatos priorizados.
3. Reconstruir rotación, cola, estados Grok, salidas y programación antes de asignar fecha+slot.
4. Solo entonces redactar storyboard en `proyectos/<project_id>/storyboard.json`; no crear cola ni estados Grok desde investigación.


## Auditoría adicional de los paquetes del 10-dic (main, solo lectura)

- Se leyeron los metadatos de `2026-12-10_tanda2-05_estigmas_dato` y `2026-12-10_tanda2-06_estigmas_ciencia`: ambos indican `privacyStatus=private`, `contenido_sintetico=true` y horas `publish_cdmx` 00:30 y 01:30, respectivamente. Se tratan como procesamiento/agenda preexistente: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se copian ni se vuelven a enviar.
- Para los tres proyectos del 10-dic consultados (`tanda2-05`, `tanda2-06`, `baldr-muerdago-frazer`), `cola/estado/<project_id>.json` devolvió GitHub 404. Registro de auditoría: **RECEPCION_GROK_NO_CONFIRMADA** para cada uno; no se creó ni editó estado Grok.
- `cola/entrada/<project_id>/storyboard.json` también devolvió 404 en main para esos tres IDs; clasificación de dispatch en esa rama: **NOT_DISPATCHABLE** (no hay paquete en la ruta de entrada consultada). No se infiere recepción desde la presencia de proyectos.
- La lectura de `salidas/<project_id>/` falló con el error literal `UNKNOWN: Action failed` en los tres intentos. Por tanto, **SALIDAS_NO_VERIFICADAS_EN_REPOSITORIO**; no se afirma que no existan salidas.
- Baldr tiene `publishAt_propuesta` 2026-12-11 12:00 CDMX y el metadata dice expresamente `no programar / sin render`. Es una reserva editorial propuesta para el 11-dic, no una publicación confirmada. La fila 17:15 del resumen es obsoleta; no usarla para asignar slots.
- No se realizó QA narrativo en frío: no hubo auditor independiente separado. No se escribió `narrative_qa`, no se promovió cola y no se disparó el workflow.


## Ampliación documental — 2026-12-10, verificación de fuente primaria

### Candidato 1: elefante de Ali Toyta 2

Se amplió la lectura del artículo completo de Nature y su suplemento; esto mejora la trazabilidad del candidato, pero **no levanta PENDING_CROSSREF** ni autoriza storyboard/slot.

- **OBSERVADO en el artículo primario:** la excavación reporta 513 herramientas líticas talladas mayores de 20 mm, dos percutores, 788 fragmentos de hueso/diente mayores de 10 mm y 26 coprolitos. El conjunto incluye un esqueleto de proboscídeo adulto identificado como *Elephas shungurensis*.
- **OBSERVADO:** los autores describen 17 secuencias de remontaje de artefactos y nueve remontajes fósiles. Más del 90% de los remontajes líticos presentan menos de 25 cm de desplazamiento vertical. Estos datos respaldan la integridad espacial/temporal del horizonte; no identifican por sí solos la especie de hominino responsable.
- **OBSERVADO:** las marcas de corte y la distribución de restos/herramientas apoyan acceso a tejidos del cadáver. El artículo interpreta visitas de múltiples individuos o grupos durante el periodo de valor nutricional del cadáver; esa coordinación es interpretación de los autores, no observación directa de identidades ni de una escena concreta.
- **LÍMITE reforzado:** no afirmar que los homininos mataron al elefante, que fueran necesariamente *Homo*, ni que el conjunto demuestre una cacería. El paper no identifica de forma concluyente al taxón responsable.
- **Fuente primaria ampliada:** https://www.nature.com/articles/s41586-026-11386-7
- **DOI editorial confirmado por la página del editor:** 10.1038/s41586-026-11386-7. **Crossref REST/resolvedor independiente:** sigue PENDING; el endpoint consultado no fue accesible en esta sesión. No marcar DOI como verificado por Crossref.
- **Tendencias:** la consulta actual de Google Trends México (últimas 24 h) muestra principalmente búsquedas deportivas y actualidad general; “virus misterioso” aparece como término emergente, pero no aporta evidencia científica ni un paper primario asociado en esta pasada. No cambia la prioridad científica ni se usa como claim.

**Decisión:** conservar el candidato como PRIORIDAD_ALTA_PARA_INVESTIGACIÓN; no crear storyboard mientras Crossref/resolvedor siga pendiente y no exista slot libre confirmado contra ambas ramas, rotación, cola, estados, salidas y programación.
