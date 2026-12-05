# Radar CAPCOT — 2026-12-05

**Corte:** 2026-12-05, 05:58 CDMX.  
**Rol:** investigación y documentación; no selección editorial ni handoff.  
**Decisión:** `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`. La rama feature no contiene proyectos del 5-dic, pero `main` ya contiene dos proyectos de esa fecha (`2026-12-05_animal-dian-fossey` y `2026-12-05_asch-conformidad`). No se crea un tercer paquete ni se presume que exista un slot libre. Los archivos de main se consultaron solo para conflicto de fecha/slot.

## Ingesta y límites de verificación

- Se leyó `scripts/tendencias.py`: los feeds científicos previstos son ScienceDaily (ciencia, salud y espacio), NASA, ESA, Nature, UNAM Global y otros respaldos configurados; Google Trends RSS se consulta con `geo=MX`.
- **EJECUCIÓN NO REALIZADA:** esta sesión no dispone de un runtime de repositorio para ejecutar el script. No se afirma que los RSS hayan sido consultados ni que Google Trends RSS haya respondido.
- La consulta directa a Crossref API (`api.crossref.org/works/{DOI}`) no fue accesible desde la herramienta web: respuesta literal `Internal Error: URL is not accessible via this tool`. Los DOI quedan `PENDING_CROSSREF`; la página primaria del editor sí muestra DOI, título y fecha.
- La rama feature tiene brief hasta 4-dic y un único proyecto nuevo de 3-dic; main ya contiene dos proyectos de 5-dic. Por ello no se declara disponibilidad de slot ni se crea storyboard.

## Candidatos recientes (publicación 4-dic-2026)

### 1. Los editores de bases pueden causar daño genómico fuera del objetivo
- **Estudio:** “Genome-wide analysis reveals deaminase-specific genotoxicity of base editors”, *Nature Communications*, publicado 2026-12-04.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-79558-7
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-79558-7
- **OBSERVADO:** el estudio perfiló editores de adenina y citosina en tipos celulares humanos y reporta mutagénesis fuera del objetivo y translocaciones cromosómicas dependientes de editor y tipo celular; los editores CBE con dominios deaminasa atenuados redujeron esos efectos manteniendo la edición en el objetivo.
- **INFERENCIA editorial:** “editar una letra” puede tener consecuencias estructurales más amplias que el sitio buscado.
- **LÍMITE:** resultados experimentales celulares; no traducirlos a una tasa clínica ni afirmar que toda edición CRISPR produce esos daños.
- **DOI:** PENDING_CROSSREF.

### 2. Colecciones de museo ayudan a localizar virus de murciélagos
- **Estudio:** “Model-guided discovery of bat coronaviruses and paramyxoviruses in contemporary natural history collections”, *Nature Communications* 17, artículo 12112 (2026), publicado 2026-12-04.
- **Fuente primaria:** https://www.nature.com/articles/s41467-026-78789-y
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41467-026-78789-y
- **OBSERVADO:** el equipo combinó modelos de idoneidad de hospedadores con tejidos de colecciones de historia natural; reporta 16 detecciones de coronavirus en 1,330 tejidos y 3 de paramixovirus en 491 tejidos. Los tejidos abarcan tres continentes y expediciones de 1986–2023.
- **INFERENCIA editorial:** especímenes conservados durante décadas pueden servir como archivo para buscar diversidad viral que no estaba caracterizada.
- **LÍMITE:** detección en muestras no equivale a transmisión humana ni demuestra riesgo de brote; las asociaciones de hospedador son específicas del análisis.
- **DOI:** PENDING_CROSSREF.

### 3. Una reacción química reorganiza nanofibras peptídicas mientras se forman
- **Estudio:** “Reaction-encoded structural plasticity in peptide nanofibrils for adaptive supramolecular catalysis”, *Nature Nanotechnology*, publicado 2026-12-04.
- **Fuente primaria:** https://www.nature.com/articles/s41565-026-02322-x
- **DOI mostrado por el editor:** https://doi.org/10.1038/s41565-026-02322-x
- **OBSERVADO:** el estudio describe una reacción de ligación química que modifica los bloques peptídicos durante el ensamblaje; el progreso de reacción cambia composición y organización de nanofibras, con estados estructurales y actividad catalítica distintos según la estequiometría.
- **INFERENCIA editorial:** el material no solo se ensambla: su propia reacción puede cambiar la arquitectura que está construyendo.
- **LÍMITE:** sistema sintético de laboratorio; no presentarlo como enzima viva ni como aplicación industrial ya demostrada.
- **DOI:** PENDING_CROSSREF.

## Conflicto de fecha y decisión de producción

- **OBSERVADO:** en `main` existen `proyectos/2026-12-05_animal-dian-fossey/` y `proyectos/2026-12-05_asch-conformidad/`. El segundo incluye `programacion.json`; ambos tienen storyboard/guion y evidencia de producción en el árbol.
- **OBSERVADO:** en la rama feature no existe proyecto fechado 5-dic y el inventario visible de briefs termina en 4-dic.
- **INFERENCIA:** no es seguro asignar otro slot el 5-dic desde feature sin reconciliar los slots exactos, producción y programación de main; la regla es no duplicar.
- **RECOMENDACIÓN:** conservar los tres candidatos como radar; el primero ofrece el ángulo más claro para una cápsula de “riesgo invisible”, el segundo tiene valor documental y el tercero permite una visualización molecular original. No seleccionar ni producir todavía.

## Estado

- **EJECUTADO:** lectura de Plan Maestro, Receta, Guía, Flujo Externo, contrato operativo, contrato Grok, catálogo visual, `scripts/tendencias.py`, brief anterior y storyboards relevantes.
- **VERIFICADO:** tres artículos primarios del 4-dic muestran título, DOI y fecha de publicación; inventario main confirma dos proyectos del 5-dic; feature no contiene proyecto de esa fecha.
- **PENDIENTE:** consulta real de RSS científicos y Google Trends RSS México mediante runtime; Crossref/resolvedor para los tres DOI; reconciliación completa de slots, cola profunda, salidas y programación; decisión editorial y autorización de slot.
- **NO CREADO:** storyboard, cola, estado Grok, medios, renders o programación.
