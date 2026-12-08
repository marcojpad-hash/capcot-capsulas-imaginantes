# Radar CAPCOT — 2026-12-08

**Corte:** 2026-12-08, 13:56 CDMX.  
**Rol:** investigación y documentación; no selección editorial ni handoff.  
**Decisión:** radar de cuatro candidatos recientes; **NO_CREAR_STORYBOARD** en este run porque Crossref/resolvedor no quedó verificado y la comprobación completa de fecha+slot contra main/programación no se cerró.

## Ingesta RSS: errores observados

Se intentó abrir directamente:
- Nature RSS: https://www.nature.com/nature.rss
- Google Trends RSS México: https://trends.google.com/trending/rss?geo=MX
- ScienceDaily ciencia: https://www.sciencedaily.com/rss/top/science.xml
- Phys.org: https://phys.org/rss-feed/

Respuesta literal de la herramienta en los cuatro casos: `URL is not accessible via this tool`. Esto acredita inaccesibilidad desde esta interfaz, no caída de los servicios en origen. No se afirma que se ejecutó `scripts/tendencias.py`; esta sesión no dispone de runtime del repositorio. Respaldo usado: páginas de artículos primarios del editor Nature Communications, publicados el 6-dic-2026.

## Candidatos recientes

### 1. Una proteína puente transporta lípidos entre membranas bacterianas
- **Estudio:** “Mechanism of phospholipid transport to the bacterial outer membrane by TAM”, Eisenhuth et al., *Nature Communications*, 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79979-4
- **DOI mostrado por el editor:** 10.1038/s41467-026-79979-4
- **OBSERVADO:** cryo-EM, ensayos in vivo y lipidómica identifican la función de TAM; TamA ancla TamB y una región DUF490 forma una estructura tipo barril híbrido. El trabajo relaciona una hélice anfipática de TamB y la lipofilia del canal con el mantenimiento de cardiolipina en la membrana externa.
- **LÍMITE:** el mecanismo propuesto corresponde al sistema estudiado en bacterias gramnegativas; no generalizarlo a todas las bacterias ni a transporte en células humanas.
- **DOI/Crossref:** PENDING_CROSSREF. La página editorial muestra DOI y fecha; el endpoint Crossref/resolvedor no pudo abrirse desde esta interfaz.

### 2. Las puntuaciones de similitud entre proteínas pueden engañar
- **Estudio:** “Statistical significance of protein structure alignments”, Edgar y Sahakyan, *Nature Communications*, 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79924-5
- **DOI mostrado por el editor:** 10.1038/s41467-026-79924-5
- **OBSERVADO:** los autores encuentran que las puntuaciones de alineamiento de estructuras proteicas no siguen adecuadamente una distribución de valores extremos; la composición secundaria influye en los falsos positivos. Presentan p-valores calibrados para DALI, Foldseek, TM-align y Reseek.
- **LÍMITE:** no significa que AlphaFold o las herramientas de alineamiento sean inútiles; el hallazgo trata de cómo evaluar la significancia estadística de coincidencias estructurales.
- **DOI/Crossref:** PENDING_CROSSREF.

### 3. Las neuronas de la cuadrícula pueden seguir la distancia recorrida
- **Estudio:** “Grid cells encode distance along goal-directed trajectories during path integration in cue-rich environments”, Kuroki y Royer, *Nature Communications*, 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-80436-5
- **DOI mostrado por el editor:** 10.1038/s41467-026-80436-5
- **OBSERVADO:** en ratones que realizan una tarea de integración de trayectoria sobre una cinta con señales, la actividad de las células de cuadrícula se desacopla de los puntos de referencia y codifica distancia a lo largo de trayectorias hacia una meta; al completar el recorrido de recompensa, la actividad se reinicia. Cambiar a navegación guiada por señales estabiliza parcialmente los campos.
- **LÍMITE:** tarea experimental en ratones; no presentar como demostración directa de navegación humana ni como mapa GPS cerebral literal.
- **DOI/Crossref:** PENDING_CROSSREF.

### 4. La luz puede excitar ondas de espín sin excitar resonantemente los electrones
- **Estudio:** “Nonresonant nonlinear magnonics in an antiferromagnet”, Zhang et al., *Nature Communications*, 2026-12-06.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79759-0
- **DOI mostrado por el editor:** 10.1038/s41467-026-79759-0
- **OBSERVADO:** en Sr₂IrO₄, pulsos circulares de 9 μm por debajo de la brecha electrónica generan un modo magnónico coherente de 0.5 THz. La respuesta depende de la helicidad y su eficiencia de generación es al menos dos órdenes de magnitud mayor que con excitación de 1.3 μm por encima de la brecha. Los autores consideran consistente el resultado con un acoplamiento de un fotón a dos magnones.
- **LÍMITE:** resultado en un antiferromagneto y condiciones experimentales concretas; no equivale a un dispositivo de memoria o computación ya demostrado.
- **DOI/Crossref:** PENDING_CROSSREF.

## Separación de evidencia

- **Observado:** fechas, títulos, resúmenes y DOI aparecen en las páginas primarias del editor consultadas el 8-dic-2026.
- **Cálculo:** no se hicieron cálculos derivados ni conversiones de unidades en este radar.
- **Inferencia editorial:** los cuatro temas ofrecen una historia posible de mecanismo oculto (transporte de lípidos, estadística de similitud, navegación neuronal y acoplamiento luz-espín); esta valoración no es un resultado de los estudios.
- **Recomendación:** priorizar una revisión adicional del candidato 3 (células de cuadrícula) o 1 (transporte bacteriano), por su posibilidad de explicar un mecanismo mediante una secuencia visual clara. No equivale a selección de Grok.

## Rotación, slot y estado

- El último radar de esta rama es 2026-12-07; ese documento ya registró cuatro temas distintos y dejó el slot 23:30 sin asignar por DOI pendiente.
- El último inventario de proyectos de esta rama llega a 2026-12-03; la auditoría del 7-dic reportó 88 storyboards y ausencia de paquete del 7-dic en feature, mientras main contenía producción/cola independiente. No se deduce de ello disponibilidad del 8-dic.
- La fuente de horarios en main conserva 06:30–07:30 y 16:30–18:00; 23:30 es el slot fijo del dato del día. Las ventanas experimentales no se asignan.
- No se confirmó exhaustivamente la ocupación 2026-12-08 + 23:30 en main, programación y salidas. Por tanto, no se asigna slot ni se crea storyboard.
- No se modificó `data/*.json`, main, cola, estados Grok, workflows, secretos ni permisos. No se crearon medios ni se consumieron créditos.

## Estado del run

- **EJECUTADO:** consultas web a cuatro RSS representativos; búsqueda y lectura de cuatro páginas editoriales primarias.
- **VERIFICADO:** cuatro artículos y DOI identificados en las páginas editoriales; fechas de publicación 6-dic-2026.
- **PENDIENTE:** verificación independiente de los cuatro DOI mediante Crossref/resolvedor; ejecución real de `scripts/tendencias.py` en runtime; deduplicación exhaustiva y comprobación de ocupación de fecha+slot contra todos los registros de main.
- **NO_CREAR_STORYBOARD:** no se satisficieron todas las compuertas.
