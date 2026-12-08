# Control de cola CAPCOT — 2026-12-08

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**HEAD:** `c2f97686e74b9e3ec25932795cd3cf54537863f5`  
**Corte:** 2026-12-08, 15:54 CDMX  
**Alcance:** auditoría documental y de handoff. No se produjeron cápsulas ni medios.

## 1. Brief y fecha actual

- Existe `docs/briefs/2026-12-08_RADAR_CAPCOT.md`. Es un radar, no un brief de producción ni un storyboard.
- El radar declara cuatro candidatos, DOI Crossref pendientes y decisión `NO_CREAR_STORYBOARD` por no cerrar DOI ni ocupación fecha+slot contra main.
- No existe `docs/briefs/2026-12-08_CONTROL_COLA.md` antes de esta auditoría.
- Inventario del árbol feature: **0** `proyectos/*/storyboard.json` con ID prefijado 2026-12-08; **0** entradas JSON de `cola/entrada/` con fecha 2026-12-08. No hay paquete del día que pueda considerarse recibido, seleccionado o listo.
- No se atribuye la autoría de ningún paquete actual a investigador alguno sin commit/evidencia.

## 2. Entrada, dispatch y recepción

Inventario completo de `cola/entrada/` en feature:
- Ningún JSON plano `cola/entrada/*.json`.
- Un único storyboard: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json` (paquete anidado).

**2026-11-09_dato-robot-ensambla-orbita — NOT_DISPATCHABLE.** La ubicación real es anidada y el archivo se llama `storyboard.json`; el contrato de dispatch documentado en auditorías anteriores usa `cola/entrada/*.json`, selector plano y búsqueda a profundidad 1. No se debe inferir dispatch por existencia en GitHub. Hay marker de handoff para este paquete, pero un marker solo acredita payload/marker pendiente, no lectura por Grok.

**RECEPCION_GROK_NO_CONFIRMADA** para `2026-11-09_dato-robot-ensambla-orbita`: lectura de `cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` devolvió HTTP 404. No se creó ni modificó estado.

No se encontraron entradas de cola de la fecha actual. No se promovió ningún proyecto.

## 3. Lote obligatorio 5–7 noviembre

Se releeyeron desde GitHub los 12 storyboard vigentes. Los valores de QA que siguen son exactamente los contenidos en sus JSON actuales; la narración no se modificó, por lo que se conserva la lectura independiente registrada el 18-nov-2026. Identidad de fecha/slot/cesta coincide con el horario semanal en los 12 casos. El proyecto de árboles trata redes micorrícicas comunes y Karst et al. 2023; no se marca desajuste temático.

| Project ID | Slot / cesta | narrative_qa | Score | Bloqueo |
|---|---|---:|---:|---|
| 2026-11-05_kids-dia-en-venus | 07:00 / kids | PASS | 88 | Estructura/DOI/producción/slot main no acreditados para handoff |
| 2026-11-05_comida-palomitas | 13:30 / comida_familia | FAIL | 82 | Apertura definicional; escena 6 reiterativa |
| 2026-11-05_inter-arboles-se-comunican | 17:00 / intermedio_1 | FAIL | 78 | Apertura genérica, no in medias res |
| 2026-11-05_inter-rayo-globular | 17:45 / intermedio_2 | FAIL | 81 | Apertura histórica descriptiva |
| 2026-11-06_kids-ballena-azul-corazon | 07:00 / kids | FAIL | 80 | Payoff sobreafirma |
| 2026-11-06_comida-aguacate-negro | 13:30 / comida_familia | FAIL | 79 | Escenas 5–6 sin avance causal |
| 2026-11-06_inter-ranas-congeladas | 17:00 / intermedio_1 | FAIL | 83 | Repetición de límites/condiciones |
| 2026-11-06_inter-arena-cantante | 17:45 / intermedio_2 | PASS | 94 | Estructura/DOI/producción/slot main no acreditados para handoff |
| 2026-11-07_kids-huesos-bebe | 07:00 / kids | FAIL | 82 | Escena 6 repite conteo/fusión |
| 2026-11-07_comida-hielo-caliente | 13:30 / comida_familia | FAIL | 81 | Apertura de creencias, no in medias res |
| 2026-11-07_inter-pulpo-suenos | 17:00 / intermedio_1 | FAIL | 72 | Fuente primaria es Octopus laqueus, no insularis; giro, límite y payoff fallan |
| 2026-11-07_inter-nubes-pesan | 17:45 / intermedio_2 | FAIL | 78 | Progresión/transiciones/payoff fallan |

Balance: 2 PASS, 10 FAIL. Los dos PASS no se promueven: falta evidencia de validador completo y `--check-doi`, además de guardia de producción y conflicto de slot en main. Los FAIL permanecen fuera de cola. La variante extra de respiración nocturna sigue siendo artefacto separado en bloqueados; no se confundió con el storyboard canónico de árboles.

En los 12 se observa `approved_assets=[]` y `export.render_status=NOT_GENERATED`. No se detectó `asset_filename` en la estructura raíz/campos reportados de estos JSON; una auditoría completa de cada escena y referencias físicas requiere ejecutar el validador/runtime. Ninguno se promueve.

## 4. Backlog y proyectos anteriores

- `2026-11-18_dato-catorce-campos-hidrotermales`: storyboard releído. QA **FAIL/68**; checks falsos: pregunta central, progresión, transiciones, giro científico y payoff. Flags: `PREGUNTA_CENTRAL_NO_RECONSTRUIBLE`, `SECUENCIA_DE_HALLAZGOS_SIN_PROGRESION_CAUSAL`, `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`, `CIERRE_RESUMEN_SIN_PAYOFF`. Estado documental ya dice `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; no requiere corrección. No ejecutar validador real en esta sesión.
- `2026-11-18_dato-kuroshio-puente-atmosferico` también sigue en proyectos y requiere revisar QA/estructura antes de cualquier promoción.
- Inventario feature contiene 99 storyboards en proyectos, con borradores históricos desde octubre hasta noviembre. El último radar del 8-dic reporta que el inventario de proyectos llega al 3-dic. No se declara cerrado el backlog completo: quedan por recorrer los proyectos anteriores sin QA o con estado contradictorio, priorizando los más recientes. La ausencia de proyecto 8-dic no significa ausencia de backlog.

## 5. Contratos y procesador

Leídos Plan Maestro, Receta, Guía de Modelo Externo, Flujo Externo, registro editorial y procesador. El Plan/Receta/Guía establecen 7–9 escenas, 170–235 palabras, 75–90 s con cortinilla de 6 s, gancho ≤6 palabras, voz edge-tts `es-MX-JorgeNeural` rate `+7%` pitch `-2Hz`, fuentes por escena, mapa y dato/gráfico, ambiente/SFX, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, sin rutas ni nombres de assets y QA narrativo independiente PASS más DOI verificado.

La implementación visible de `scripts/procesar_cola.py`:
- combina JSON planos `cola/entrada/*.json` y paquetes `cola/entrada/*/storyboard.json`;
- filtra por prefijo de fecha derivado del nombre y `--fecha` (por defecto fecha CDMX);
- solo procesa candidatas de esa fecha y, si no hay, termina sin consumir cola histórica;
- valida con `--check-doi` antes de producir.
La lógica de fecha se ve en código; no se ejecutó en runtime.

`scripts/registro_editorial.py` recorre recursivamente storyboards bajo proyectos, entrada, bloqueados, cola y salidas, y mantiene inventario separado de `handoffs/grok_inbox/`. Aun así, markers no confirman recepción Grok; no sustituye lectura de `cola/estado/<id>.json`.

Los JSON de rotación/temas/estilos siguen atrasados respecto de proyectos y salidas. No se certifica unicidad global con `data/*.json` solos. No se modificó ningún dato editorial.

## 6. Producción preexistente y cruce de ramas

La auditoría anterior del 7-dic registró en main el paquete `2026-12-07_diamantes-cuanticos` en cola y proyecto con programación a las 17:15 CDMX, y `2026-12-07_animal-tsavo` con render.log, QA y publicación. También documentó otros paquetes del mismo día. Esta ejecución no completó una relectura exhaustiva del árbol main ni de `programacion.json` por proyecto; por ello no se autoriza promoción de ningún candidato PASS. La presencia de programación en main no acredita recepción Grok en feature.

Si metadatos/publicaciones mencionan medios que no aparecen como blobs del árbol, usar `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`; no afirmar existencia externa.

## 7. GitHub Actions y PR

- HEAD feature: `c2f97686e74b9e3ec25932795cd3cf54537863f5`.
- Último run visible en la consulta global: **48162567881**, workflow `Push on main`, branch `main`, commit `20dd5066e15dd4d0baf8794f838ab2e41aa9e97d`, conclusión `success`. No es run de validación de storyboards en feature ni prueba el dispatch.
- No se obtuvo en esta ejecución el log de un run específico de `capcot-grok-dispatch.yml`; no se atribuye error ni éxito del webhook. No se exponen valores secretos.
- **PR #14** sigue OPEN/NOT MERGED hacia `main`; su descripción confirma que añade `asset_filename` a ocho escenas, conserva QA histórico FAIL/82 y no ejecutó `--check-doi`. No apto; no integrado.
- **PR #15** sigue OPEN/NOT MERGED desde `fix/capcot-map-coordinate-types-20261122` hacia feature. Cambia validación de coordenadas/bounds y DOI/TLS; su descripción declara pruebas unitarias pendientes. No toca cola/workflow; no se fusiona.

## 8. Ejecución y límites

Tipo de auditoría: lectura estática de GitHub. No hubo runtime local del repositorio; no se ejecutaron `validar_storyboard.py`, `--check-doi`, helpers ni `registro_editorial.py`. Por tanto, no se certifican palabras/duración/campos de todos los 99 borradores ni existencia física de assets referenciados. No se revisaron APIs: no hubo evidencia oficial nueva que exigiera cambiar la documentación.

No se modificaron `data/*.json`, storyboards, narraciones, claims, estados Grok, cola, workflows, secretos, permisos ni main. No hubo promoción, movimiento de archivos, dispatch, payload externo, producción, QA audiovisual ni publicación.
