# Revalidación de cola CAPCOT — 2026-12-11, corte 15:26 CDMX

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**HEAD de feature:** `348e85d8519a68f06f57072460e764b7ae71c43d`  
**HEAD de main (solo lectura):** `bb2c0039d22d5fc5f9765c36487e0edd63b97f6b`  
**Alcance:** auditoría de staging, cola, backlog, handoff, dispatch, documentación, CI y cruce de ramas. No se generaron medios ni se ejecutaron workflows.

## 1. Brief y proyectos de la fecha

- El brief `docs/briefs/2026-12-11_RADAR_CAPCOT.md` existe. Presenta cuatro candidatos, no una selección editorial ni un storyboard.
- La recomendación del radar es `NO_CREAR_STORYBOARD`: las cuatro verificaciones DOI aparecen `PENDING_CROSSREF`; no se acreditó Crossref.
- En el árbol recursivo de feature hay **99** archivos `proyectos/<project_id>/storyboard.json`; **ninguno** tiene prefijo de fecha `2026-12-11`.
- En `cola/entrada/` hay una sola estructura de storyboard: `2026-11-09_dato-robot-ensambla-orbita/storyboard.json`, anidada dentro de su carpeta. No hay JSON plano en la raíz.
- En consecuencia, para feature el inventario de proyectos y entradas objetivo del 11-dic es **cero**. No se atribuye recepción, selección ni QA a Grok para el día.

## 2. Dispatch y recepción

Workflow `.github/workflows/capcot-grok-dispatch.yml`:
- El disparador `push.paths` escucha únicamente `cola/entrada/*.json`.
- En push, el selector exige rutas que coincidan con `^cola/entrada/[^/]+\.json$`.
- En `workflow_dispatch`, `find cola/entrada -maxdepth 1 -type f -name '*.json'` solo busca archivos planos.
- La ruta real `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json` no coincide con ninguna de esas rutas: **NOT_DISPATCHABLE**. La carpeta no es un JSON plano de primer nivel.
- `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json` es un marker `pending`, con `branch=main`; prueba la escritura de un marker, no lectura por Grok ni recepción individual.
- La rama feature no contiene `cola/estado/`; la lectura individual devuelve 404. Para el proyecto 9-nov: **RECEPCION_GROK_NO_CONFIRMADA**.
- No existe entrada actual del 11-dic a la que asignar DISPATCHABLE. No se ejecutó dispatch ni se envió webhook.

## 3. Cola heredada 9-nov y producción preexistente

`2026-11-09_dato-robot-ensambla-orbita` conserva un paquete anidado con storyboard, fuentes y estado documental. El estado de ejecución y los registros de continuidad identifican:
- YouTube ID `ZG4iQgmWrLI`, programado para 21-nov-2026 19:00 CDMX (UTC `2026-11-22T01:00:00Z`).
- TikTok y Facebook constan como programados, sin IDs públicos en el registro consultado.
- La documentación de continuidad posterior localiza producción/medios en `main/cola/entrada/`, no en la copia de feature. No se redispatcha.
- La carpeta de estado Grok individual no existe en feature: **RECEPCION_GROK_NO_CONFIRMADA**.
- Clasificación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. El marker pending no reemplaza el estado Grok.

## 4. Backlog revalidado

- `2026-11-18_dato-catorce-campos-hidrotermales`: blob actual `912fb2222ea5106d763c9e94bd95d9f9d66ebe41`; 8 escenas, 198 palabras, 78 s de escenas + 6 s de cortinilla = 84 s, objetivo 84 s. El JSON releído contiene `narrative_qa.status=FAIL`, `score=68`, `review_basis=lectura_en_frio_solo_narracion`. Checks almacenados: pregunta false; apertura true; progresión false; transiciones false; giro false; límite true; payoff false. Flags: `PREGUNTA_CENTRAL_NO_RECONSTRUIBLE`, `SECUENCIA_DE_HALLAZGOS_SIN_PROGRESION_CAUSAL`, `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`, `CIERRE_RESUMEN_SIN_PAYOFF`. Se conserva FAIL. No se reescribió narración ni QA.
- `2026-12-03_bennu-fosfoesteres`: blob `e0e31c78ca6b0b1f2a8ab9e6e7a2fe3041219dc1`; 8 escenas, 147 palabras, 78 s + 6 s = 84 s frente a objetivo 85 s. JSON: `narrative_qa.status=FAIL`, `score=43`; `narrative_contract` ausente. Flags existentes: `APERTURA_NO_IN_MEDIAS_RES`, `TRANSICIONES_CAUSALES_DEBILES`, `LIMITE_DE_EVIDENCIA_AUSENTE`, `PAYOFF_INCOMPLETO`, `NARRACION_147_PALABRAS`. No apto.
- Los 12 IDs del lote 5–7 nov tienen relectura documentada en `docs/briefs/2026-12-10_RELECTURA_FRIA_LOTE_5_7.md`: 12/12 blobs leídos; 2 PASS (Venus 88; arena cantante 94) y 10 FAIL. Los SHA allí enumerados se conservan como registro de esa relectura. No se repitió una lectura ya registrada como válida ni se cambió ningún storyboard. La validación estructural y DOI siguen sin acreditarse para ese lote.
- El inventario completo de feature conserva 99 storyboards históricos. Los prefijos cubren 24-oct a 3-dic, más respaldos/demo/lote; no hay storyboard fechado 4–11 dic en feature. Los proyectos más recientes del árbol incluyen 27-nov, 28-nov, 30-nov, 1-dic, 2-dic y 3-dic. La auditoría individual de todos los 99 no se certifica en este corte; se priorizaron el backlog explícitamente señalado, el lote con QA válido y los proyectos más recientes disponibles.

## 5. Cruce de ramas: proyecto 11-dic en main

Main contiene `proyectos/2026-12-11_adn-errores-sbs5/storyboard.json` y `programacion.json`; no está en feature. No se copia ni promueve entre ramas.
- Programación: `publish_at=2026-12-11T23:00:00Z` = 17:00 CDMX; YouTube y TikTok; privacidad `private`; estado `programado_private_hasta_hora`; nota: falta montaje MP4. No se observó video_id en ese archivo.
- Storyboard: 6 escenas, 59.5 s sumados en escenas + 6 s de cortinilla = 65.5 s, frente a objetivo 85 s; 6 escenas (requisito 7–9); incluye `asset_filename` por escena y `export.filename=capsula.mp4`; falta `export.render_status=NOT_GENERATED`, `approved_assets=[]`, `narrative_contract` y `narrative_qa`. No cumple contrato de preproducción. La narración abre con afirmación general, no con anomalía ya en curso; no explicita límite de evidencia ni paga claramente la apertura.
- El estado `cola/estado/2026-12-11_adn-errores-sbs5.json` devuelve 404: **RECEPCION_GROK_NO_CONFIRMADA**.
- Clasificación para el slot 17:00: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No hay evidencia de montaje final ni publicación efectiva en los archivos consultados. No cancelar ni duplicar programación.

## 6. Datos editoriales, estilos y catálogo

- Se leyeron `data/cola.json`, `data/horarios.json`, `data/temas_del_dia.json`, `data/rotacion.json`, `data/estilos_usados.json`, `data/publicaciones.json` y `data/horario_semana_2026-11-01_07.json`.
- Los registros locales `temas_del_dia.json`, `rotacion.json` y `estilos_usados.json` siguen siendo históricos y no cubren la rotación de diciembre; `horarios.json` local tiene fecha de actualización 9-nov. No se usan como prueba de hueco libre ni se modifican.
- El Plan Maestro declara como autoridad horaria vigente `main:data/horarios.json` con actualización 23-nov: ventanas 06:30–07:30 y 16:30–18:00; 23:30 fijo para dato del día; 13:00–14:30 experimental y 19:00–21:00 retirado. Se conserva esta precedencia documental frente a la copia local atrasada.
- `data/horario_semana_2026-11-01_07.json` se mantuvo solo lectura. Los 12 resultados narrativos de ese lote se resumen en la sección 4; el slot 7-nov 17:45 corresponde a `2026-11-07_inter-nubes-pesan`, sin confundir la variante extra con otro proyecto.
- Se leyeron la plantilla `templates/storyboard_vertical.template.json`, plantilla de estado Grok `templates/grok_status.template.json`, catálogo canónico `scripts/estilos.json` (50 estilos según vista documental) y `docs/ESTILOS_VISUALES.md`. El JSON del catálogo prevalece sobre Markdown.
- `scripts/registro_editorial.py` recorre storyboards recursivos en proyectos/cola/bloqueados/salidas, pero no inventaría por sí solo markers en `handoffs/grok_inbox/`; se inspeccionó ese directorio aparte. El registro combinado no se ejecutó localmente.

## 7. Actions, CI y PR abiertos

- Último run visible de Actions en feature: **46526348748**, workflow `CAPCOT — validar preproducción Kuroshio`, commit `c4542dd74621a40a99f31a9e04a906bc81674219`, evento push, resultado SUCCESS, creado 30-nov-2026 22:22:02Z. Job `validar` y pasos de validación textual/expediente terminaron SUCCESS. No es el workflow de dispatch ni valida los storyboards del 11-dic.
- No se encontró en las últimas 20 ejecuciones de feature una ejecución reciente de `capcot-grok-dispatch.yml`. No hay log de error de dispatch disponible para este corte.
- PR #14: OPEN, rama `chatgpt/quasar-audit-fixes-20261115` → `main`. Cambia storyboard y ledger; añade `asset_filename` a ocho escenas; conserva QA histórico FAIL/82; no ejecuta `--check-doi`. Contrato incompatible para preproducción. No integrado.
- PR #15: OPEN, rama `fix/capcot-map-coordinate-types-20261122` → `feature/capcot-video-discovery-continuity`. Cambia validador y pruebas unitarias para rechazar booleanos en coordenadas/bounds y endurecer Crossref TLS. No toca storyboards, cola, ledger ni workflow. El propio PR declara pruebas unitarias pendientes; no se declara PASS. No integrado.
- No se modificaron workflows, secretos ni permisos. El YAML contempla ambos nombres `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; este corte no acredita su presencia ni ausencia y no revela valores.

## 8. Ejecución, límites y decisión

**Ejecutado:** lectura GitHub de ramas/árboles; lectura de contratos principales, receta, guía, flujo, contrato Grok, QA narrativo, plantilla, catálogo, datos editoriales, workflow, registro y validador; inventario recursivo de 99 storyboards; lectura focal de 18-nov y 3-dic; lectura del paquete anidado 9-nov, marker y estado documental; lectura de 12 resultados del lote por el informe de relectura; lectura del paquete/programación/estado 11-dic en main; consulta de Actions y PR abiertos.

**No ejecutado:** validador Python local ni `--check-doi`; no había runtime de repositorio disponible en esta sesión. El CI SUCCESS de Kuroshio no se presenta como validación de los otros proyectos ni como verificación DOI universal. No se ejecutó `registro_editorial.py`.

**No realizado por prohibición:** no se generaron cápsulas, imágenes, frames, voz, audio, video o renders; no se publicaron ni programaron; no se consumieron créditos; no se disparó workflow ni webhook; no se escribieron estados Grok; no se modificaron `data/*.json`, storyboards, `main`, secretos, permisos ni decisiones editoriales.

**Dictamen:** no existe paquete del 11-dic en feature y no hay handoff dispatchable actual. El proyecto ADN de main ocupa ya el slot 17:00 con programación privada, pero no cumple la estructura de preproducción y no tiene recepción Grok confirmada. Los proyectos 18-nov y 3-dic permanecen FAIL; el lote 5–7 nov conserva 2 PASS narrativos y 10 FAIL, pendientes de compuertas estructural/DOI. No promover ni redispatchar ningún paquete en este corte.
