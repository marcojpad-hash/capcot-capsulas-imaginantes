# Radar CAPCOT — 2026-12-09

**Corte:** 2026-12-09, consulta web de esta sesión.  
**Rol:** investigación preliminar; no selección editorial ni handoff.  
**Decisión:** **NO_CREAR_STORYBOARD**. No se verificó Crossref/resolvedor y no se cerró la comprobación de fecha+slot contra `main`, rotación, cola y programación. Este radar no reserva un slot.

## Ingesta y límites de verificación

- No se ejecutó `scripts/tendencias.py`: esta sesión no dispone de un runtime conectado al repositorio. Por tanto, no se afirma que se hayan consultado ni parseado los RSS definidos por ese script.
- Se intentó abrir directamente el endpoint Crossref para los cuatro DOI listados abajo. Respuesta literal de la herramienta en los cuatro intentos: `URL is not accessible via this tool`. Los DOI que aparecen en las páginas editoriales quedan como **PENDING_CROSSREF**, no como verificados por Crossref.
- La búsqueda web sí devolvió páginas editoriales y registros bibliográficos recientes. Se separa lo que esas páginas describen de cualquier interpretación editorial.

## Candidatos recientes (publicación 2–8 dic 2026)

### 1. El envejecimiento deja dos patrones de metilación que se acoplan
- **Estudio:** “Neuronal coupling of CG and non-CG DNA methylation is an evolutionarily conserved mechanism linking aging, development, and synaptic function”, *Nature Communications*, publicado en línea el 5-dic-2026.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79948-x
- **DOI mostrado por el editor:** 10.1038/s41467-026-79948-x — **PENDING_CROSSREF**.
- **OBSERVADO en el resumen editorial:** se describe un acoplamiento de metilación CG y no-CG que aumenta con la edad en humanos, chimpancés y ratones; el artículo distingue procesos programáticos y estocásticos asociados con dominios cromatínicos distintos.
- **LÍMITE:** el resumen no demuestra que exista un reloj individual preciso ni que el mecanismo permita predecir la edad o el estado de salud de una persona.
- **Oportunidad editorial:** mostrar que “envejecer” no equivale a un único interruptor molecular; requiere lectura completa del paper antes de escribir guion.

### 2. El vapor puede formar una onda de choque que se expande
- **Estudio:** “Generation and measurement of rarefaction shock waves in dense vapours”, *Nature*, listado entre los artículos del 2-dic-2026.
- **Fuente primaria:** https://www.nature.com/nature/research-articles
- **DOI:** no recuperado en esta pasada — **PENDING_SOURCE_METADATA**.
- **OBSERVADO en el resumen editorial:** experimentos con vapor denso de siloxano reportan evidencia directa de ondas de rarefacción, un comportamiento no clásico de la dinámica de gases.
- **LÍMITE:** no convertir el hallazgo en “el vapor rompe las leyes de la física”; es un régimen específico de un fluido y condiciones experimentales concretas.
- **Oportunidad editorial:** contraste visual entre la intuición de una expansión suave y una onda de choque; requiere localizar el artículo individual y revisar condiciones y mediciones.

### 3. El tardígrado no empieza de cero al secarse
- **Estudio:** “Pre-adapted translation-inert cytoplasm underlies tardigrade anhydrobiosis”, *Nature*, artículo Open Access listado el 2-dic-2026.
- **Fuente primaria:** https://www.nature.com/nature/research-articles
- **DOI:** no recuperado en esta pasada — **PENDING_SOURCE_METADATA**.
- **OBSERVADO en el resumen editorial:** el estudio describe una ultraestructura preexistente en células de almacenamiento, con ribosomas en estado inactivo, gotas lipídicas y gránulos.
- **LÍMITE:** no afirmar que el tardígrado “se congela” ni que cualquier organismo pueda copiar esta estrategia; anhidrobiosis y congelación no son equivalentes.
- **Oportunidad editorial:** desmontar la idea de que la supervivencia a la desecación depende de una transformación improvisada al perder agua.

### 4. Una bacteria del suelo ayuda a una planta cuando falta nitrógeno
- **Estudio:** “Fungal–bacterial cooperation secures plant growth under nitrogen limitation”, *Nature*, listado el 2-dic-2026.
- **Fuente primaria:** https://www.nature.com/nature/research-articles
- **DOI:** no recuperado en esta pasada — **PENDING_SOURCE_METADATA**.
- **OBSERVADO en el resumen editorial:** observaciones de campo y estudios mecanísticos in vitro y en macetas describen una estrategia de simbiosis coordinada por el hongo endófito *Colletotrichum tofieldiae* junto con bacterias.
- **LÍMITE:** no extrapolar directamente a rendimientos agrícolas en campo ni prometer fertilización sin nitrógeno; el resumen no establece esa conclusión.
- **Oportunidad editorial:** contar una cooperación de tres participantes —planta, hongo y bacterias— frente a una limitación concreta de nutrientes.

## Separación de estados

| Candidato | Observación disponible | DOI/Crossref | Estado |
|---|---|---|---|
| Metilación y envejecimiento | Resumen editorial | PENDING_CROSSREF | CANDIDATO |
| Ondas de rarefacción | Resumen editorial | PENDING_SOURCE_METADATA | CANDIDATO |
| Tardígrados y desecación | Resumen editorial | PENDING_SOURCE_METADATA | CANDIDATO |
| Cooperación hongo-bacteria | Resumen editorial | PENDING_SOURCE_METADATA | CANDIDATO |

**Cálculo:** ninguno realizado; no se agregan cifras no presentes en las fuentes consultadas.  
**Inferencia:** las cuatro piezas ofrecen mecanismos visualizables, pero todavía no hay base para elegir una como paquete listo.  
**Recomendación:** priorizar la lectura completa de tardígrados o de cooperación hongo-bacteria; no redactar storyboard hasta recuperar DOI/metadatos individuales y comprobar slot, rotación y duplicidad.

## Compuertas pendientes

1. Ejecutar `scripts/tendencias.py` en un runtime autorizado y registrar salidas/errores exactos; consultar Google Trends RSS México o el respaldo oficial Trending Now.
2. Recuperar los cuatro artículos individuales, metadatos y DOI; validar con Crossref/resolvedor.
3. Leer `data/temas_del_dia.json`, `data/rotacion.json`, `data/publicaciones.json` y registros históricos; son solo lectura.
4. Comparar `fecha_objetivo + slot_local` contra `main`, cola, salidas e historial/programación.
5. Solo después seleccionar candidato y redactar en `proyectos/<project_id>/storyboard.json`; la auditoría narrativa independiente seguirá siendo una compuerta separada.

**Estado final del radar:** EJECUTADO como búsqueda preliminar; contenido del brief sujeto a verificación primaria completa. No se creó storyboard, no se promovió a cola, no se generaron medios y no se publicó ni programó.
