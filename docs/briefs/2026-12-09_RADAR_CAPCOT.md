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

## Actualización de fuentes primarias — 2026-12-09

La búsqueda posterior permitió recuperar las páginas individuales de dos artículos que el radar inicial solo había identificado en el índice editorial. Esto mejora la trazabilidad, pero **no sustituye la comprobación Crossref/resolvedor**: el endpoint Crossref y doi.org devolvieron `URL is not accessible via this tool` en esta sesión. Se conserva el estado `PENDING_CROSSREF`; no se autoriza storyboard ni handoff por esta actualización.

### Candidato 3 — tardígrados y anhidrobiosis

- **Página primaria individual:** https://www.nature.com/articles/s41586-026-11365-y
- **DOI declarado por Nature:** 10.1038/s41586-026-11365-y.
- **Corroboración bibliográfica:** PubMed, PMID 43127039, registra el mismo DOI y fecha de publicación 2026-12-02: https://pubmed.ncbi.nlm.nih.gov/43127039/
- **OBSERVADO en el artículo:** modelo ex vivo de células de almacenamiento de *Ramazzottius varieornatus*; el citoplasma ya presenta alta densidad antes de deshidratarse; la mayoría de los ribosomas permanece en estado inhibido y una pequeña fracción se reactiva transitoriamente durante la rehidratación. El trabajo relaciona ese pulso de traducción con la recuperación celular.
- **LÍMITE:** el modelo es de células aisladas/ex vivo de una especie; no equivale a demostrar que todo el organismo use exactamente el mismo mecanismo en todas las condiciones.
- **Estado:** DOI visible en editor y PubMed; Crossref/resolvedor pendiente.

### Candidato 4 — cooperación entre hongo, bacteria y planta

- **Página primaria individual:** https://www.nature.com/articles/s41586-026-11358-x
- **DOI declarado por Nature:** 10.1038/s41586-026-11358-x.
- **Corroboración bibliográfica:** PubMed, PMID 43127056, registra el mismo DOI y fecha de publicación 2026-12-02: https://pubmed.ncbi.nlm.nih.gov/43127056/
- **OBSERVADO en el artículo:** el hongo endófito *Colletotrichum tofieldiae* favorece el crecimiento vegetal bajo limitación de nitrógeno; el trazado isotópico respalda transferencia directa de nitrógeno mediada por el hongo. Las hifas sirven además como conducto para *Paraburkholderia monticola*, que degrada aminoácidos y favorece la adquisición de nitrógeno; ambos microorganismos limitan recíprocamente su colonización.
- **LÍMITE:** los resultados dependen de especies, condiciones y ensayos concretos de campo/laboratorio; no prometen que cualquier inoculante reduzca fertilizantes en cualquier cultivo o suelo. El artículo declara una solicitud de patente relacionada con el uso de Ct4 y Pam10 como inoculantes.
- **Estado:** DOI visible en editor y PubMed; Crossref/resolvedor pendiente.

### Decisión operativa

Los dos artículos ya tienen URL primaria individual y metadatos DOI concordantes entre editor y PubMed. No se marca Crossref como verificado. El candidato tardígrado ofrece un mecanismo celular visualizable y un límite experimental claro; el candidato de cooperación microbiana ofrece un arco de tres participantes y trazado isotópico. Ambos siguen siendo candidatos, no selección editorial. La creación de storyboard continúa bloqueada hasta cerrar Crossref/resolvedor y reconciliar fecha+slot, rotación, producción previa y programación.

## Ingesta de tendencias y quinto candidato — 2026-12-09

### RSS y respaldo oficial

- Se leyó `scripts/tendencias.py`: los feeds configurados incluyen ScienceDaily (ciencia/salud/espacio), Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global; Google Trends RSS usa `geo=MX`.
- No se ejecutó el script: esta sesión no tiene runtime conectado al repositorio. Al abrir directamente los endpoints `https://trends.google.com/trending/rss?geo=MX`, `https://www.sciencedaily.com/rss/top/science.xml` y `https://phys.org/rss-feed/`, la herramienta devolvió literalmente `URL is not accessible via this tool`. Esto no se presenta como un error de ejecución Python.
- **Respaldo oficial Google Trends México:** https://trends.google.com/trending?geo=MX — vista “Past 24 hours”. La mayoría de tendencias visibles fueron deportivas o locales; la señal científica identificable fue “telescopio espacial Nancy Grace Roman”, 500+ búsquedas y actividad indicada aproximadamente una hora antes de la consulta. Se registra como señal, no como selección editorial.
- **Respaldo científico oficial:** página “Top Science News” de ScienceDaily con noticias del 8-dic y archivo de NASA Science con entradas del 8-dic. Se usaron para descubrir el candidato siguiente; la fuente primaria del artículo se verificó por separado.

### 5. El viento solar recibe energía en distintas etapas

- **Estudio primario:** “Measured Energy Exchange in Coronal-hole Solar Wind from Its Solar Origins to the Heliosphere”, *The Astrophysical Journal* 1013, 87; publicado el 7-dic-2026.
- **Página del editor:** https://iopscience.iop.org/article/10.3847/1538-4357/aeb260
- **DOI declarado por el editor:** 10.3847/1538-4357/aeb260 — Crossref/resolvedor aún pendiente.
- **OBSERVADO en el resumen primario:** combina observaciones remotas coordinadas desde tierra y espacio con mediciones in situ; deriva parámetros del plasma y un presupuesto energético en el origen coronal del flujo, a 1.05 radios solares, y lo calcula de forma independiente más allá de la superficie de Alfvén.
- **Contexto de descubrimiento:** el resumen de CfA difundido por ScienceDaily atribuye un papel a ondas acústicas en la zona baja y a ondas de Alfvén en etapas posteriores. La narración no debe convertir esto en “misterio resuelto”: la propia fuente divulgativa indica que aún se estudian la velocidad de esas ondas y la rapidez con que transfieren energía.
- **LÍMITE:** es un análisis de un flujo y una campaña coordinada; no demuestra que todos los flujos solares sigan exactamente la misma secuencia.
- **Estado:** CANDIDATO; fuente primaria individual disponible; DOI visible en el editor; Crossref/resolvedor pendiente.

### Recuento del radar

Quedan cinco candidatos en el radar, dentro del rango solicitado: metilación y envejecimiento; ondas de rarefacción; anhidrobiosis de tardígrados; cooperación hongo-bacteria-planta; intercambio energético del viento solar. Google Trends se conserva como señal secundaria y no se fuerza una relación entre búsquedas y mérito científico.

**Decisión sin cambio:** no se redacta storyboard ni se reserva slot hasta completar DOI/Crossref/resolvedor y reconciliar fecha+slot con main, rotación, cola y programación.
