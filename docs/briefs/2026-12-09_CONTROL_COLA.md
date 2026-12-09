

---

## Addendum de auditoría — 2026-12-09, corte 15:08 CDMX

### Alcance y fuente

Relectura desde GitHub de la rama `feature/capcot-video-discovery-continuity`. Se consultaron de nuevo el contrato operativo, Plan Maestro, Receta, Guía, Flujo Externo, contrato Grok, QA narrativo, workflow de dispatch, validador, registro editorial, plantilla/catálogo y registros `data/` disponibles. No se ejecutó producción, publicación, programación ni consumo de créditos. No se modificó `data/*.json`, `main`, estados Grok ni decisiones editoriales.

### Briefs, proyectos y cola

- El brief del día existe: `docs/briefs/2026-12-09_RADAR_CAPCOT.md`, blob `6883fd765444fb11cb028a0ce429d7e254a93e8d`. Su decisión explícita sigue siendo `NO_CREAR_STORYBOARD`: DOI/Crossref y slot no están cerrados.
- El control del día ya existía; este addendum se incorpora al mismo documento, no se crea un segundo reporte.
- La carpeta `proyectos/` devuelve 112 entradas de directorio en el árbol actual. Los IDs fechados más recientes siguen siendo los cuatro del 1–3 dic enumerados en el corte anterior; no aparece un proyecto fechado 9-dic ni un storyboard posterior a `2026-12-03_bennu-fosfoesteres`. El número de directorios no se presenta como número de storyboards: hay respaldos, demos y lotes auxiliares.
- `cola/entrada/` contiene una sola carpeta de paquete: `2026-11-09_dato-robot-ensambla-orbita/`; no hay JSON plano `cola/entrada/*.json`. Dentro se releyó `storyboard.json` (blob `fac47f592abdb6f6ea129bd242095da287a53595`), además de `ESTADO_EJECUCION.md`, `PARA_GROK.md`, `fuentes.md` y `frames/`.
- `frames/` contiene únicamente `.gitkeep` (blob vacío); no es un medio. El storyboard está anidado un nivel bajo `cola/entrada/<project_id>/storyboard.json`.
- No existe `cola/estado/` en esta rama. Para los proyectos vigentes revisados y el paquete heredado: **RECEPCION_GROK_NO_CONFIRMADA**. El marker en `handoffs/grok_inbox/` tiene `status=pending`; solo acredita la escritura del marker, no lectura ni aceptación de Grok.
- El estado de ejecución del paquete 9-nov conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, YouTube ID `ZG4iQgmWrLI`, programación histórica 21-nov 19:00 CDMX y discrepancias ya documentadas. El árbol feature solo conserva storyboard/documentos y `.gitkeep`; los medios binarios no están en esta rama. No redispatchar.

### Dispatchabilidad

Workflow releído: `.github/workflows/capcot-grok-dispatch.yml`, blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`.

- Trigger push: path exacto `cola/entrada/*.json`.
- Selector de workflow_dispatch: `find cola/entrada -maxdepth 1 -type f -name '*.json'`.
- Selector por ID: construye `cola/entrada/<project_id>.json`.
- No recorre `cola/entrada/<project_id>/storyboard.json`.

Resultado para el único paquete encontrado: **NOT_DISPATCHABLE**, evidencia de ruta anidada y ausencia de JSON plano. No se ejecutó ni disparó el workflow. El listado de Actions/logs no pudo recuperarse con el conector en este corte; por tanto no se inventa un error de ejecución ni se afirma que faltan secretos. Nombres de secretos no inspeccionados.

### Revisión narrativa y estructural

- Los 12 IDs del lote 5–7 nov conservan los resultados del control releído de las 06:03–06:20: **2 PASS / 10 FAIL**. PASS: `2026-11-05_kids-dia-en-venus` 88 y `2026-11-06_inter-arena-cantante` 94. FAIL: palomitas 82; árboles 78; rayo globular 81; ballena azul 80; aguacate 79; ranas 83; huesos bebé 82; hielo caliente 81; pulpo 72; nubes 78. No se repitió lectura narrativa ya registrada; ninguno se promueve porque faltan compuertas estructurales/DOI y hay guardias de producción preexistente para parte del lote.
- `2026-11-18_dato-catorce-campos-hidrotermales` fue releído. Blob `912fb2222ea5106d763c9e94bd95d9f9d66ebe41`; narrative_qa exacto: **FAIL / 68**, cuatro flags. La narración enumera hallazgos sin una pregunta central sostenida ni progresión causal suficiente. Permanece en `proyectos/`; no se reescribe ni se promueve.
- `2026-12-03_bennu-fosfoesteres` fue releído. Blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`; narrative_qa exacto: **FAIL / 43**. Ocho escenas, 147 palabras; duración declarada 85 s y cortinilla de 6 s; `approved_assets=[]`; `export.render_status=NOT_GENERATED`. Bloqueos: narración por debajo de 170 palabras, apertura no in medias res, transiciones débiles, límite de evidencia ausente y payoff incompleto. No contiene `narrative_contract`; por tanto tampoco satisface el contrato estructural vigente. No se reescribe ni se promueve.
- Los cuatro proyectos 1–3 dic evaluados en el corte anterior conservan sus QA/statuses de archivo; no se recalculan ni se alteran en este addendum. Para Bennu 3-dic hay además programación/entrada preexistente en main, por lo que aplica **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. La programación en main no confirma recepción formal de Grok.

### Procesador, datos y registro editorial

- `docs/FLUJO_EXTERNO.md` confirma que `procesar_cola.py` selecciona solo entradas cuya fecha coincide con `--fecha`; no consume automáticamente la cola histórica más antigua.
- `scripts/registro_editorial.py` no es inventario completo: el código enumera proyectos/cola/salidas y tiene un lector específico de handoffs, pero no convierte marker pending en recepción. Se mantiene la inspección directa de `handoffs/grok_inbox/` y profundidades anidadas.
- Los JSON de `data/` siguen siendo históricos/incompletos para certificar rotación del 9-dic. Se mantienen solo lectura. No se declara unicidad ni slot libre por ausencia de registros.
- El brief del 9-dic continúa siendo propuesta de investigación, no selección, recepción, producción, QA ni publicación.

### Pull requests

- PR #15, `fix/capcot-map-coordinate-types-20261122` → base `feature/capcot-video-discovery-continuity`, sigue OPEN/NOT MERGED (actualizado 24-nov según metadata releída). Toca solo `scripts/validar_storyboard.py` y `tests/test_validar_storyboard_textual.py`; endurece tipos de coordenadas/bounds y conexión HTTPS Crossref. La descripción declara pruebas unitarias pendientes. No modifica storyboards, cola, ledger, workflow ni contratos.
- PR #14 no apareció en la lista viva de PR abiertos consultada; no se presume integrado ni se declara su estado actual sin respuesta específica de GitHub. El corte histórico de 20-nov no sustituye una comprobación de merge/estado concluyente.

### Ejecución técnica y decisión

- Se hizo revisión estática de código/JSON desde GitHub. **No hubo runtime conectado al repositorio**: no se ejecutó `registro_editorial.py`, `validar_storyboard.py`, tests ni `--check-doi`. La lectura de campos no equivale a validación ejecutada ni a Crossref.
- No se obtuvo listado de ejecuciones/logs de Actions en este corte; queda como limitación explícita.
- No se hizo revisión de cambios de APIs porque no se aportó evidencia oficial nueva que exigiera actualización.
- Resultado: **NO PROMOVER / NO REDISPATCHAR**. No existe storyboard del 9-dic en feature, el paquete 9-nov es NOT_DISPATCHABLE y de procesamiento preexistente, y los borradores relevantes conservan bloqueos QA/estructura/DOI. Recepción Grok no confirmada donde falta el estado individual.
