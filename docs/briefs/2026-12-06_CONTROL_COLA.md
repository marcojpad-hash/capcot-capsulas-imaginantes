# Control CAPCOT — 2026-12-06

**Rama de trabajo:** `feature/capcot-video-discovery-continuity`  
**Main:** solo lectura para conflictos, producción y programación.  
**Corte:** 2026-12-06.  
**Resultado:** `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`.

## Inventario y conflictos del día

La vista recursiva del árbol de `main` (2,135 entradas; `truncated=false`) muestra tres proyectos del 6-dic:

- `2026-12-06_animal-koko`: storyboard, guion, créditos, licencias, QA, `render.log` y `publicacion.json`. Es producción preexistente; no redispatchar. No se encontró `programacion.json` en la ruta del proyecto.
- `2026-12-06_bennu-fosfoesteres`: storyboard, fuentes, metadata y programación. `publish_at=2026-12-06T23:15:00Z` = 17:15 CDMX; estado `programado_paquete`, privacidad `private`. Además existe copia anidada en `main/cola/entrada/2026-12-06_bennu-fosfoesteres/`.
- `2026-12-06_genovese-espectador`: storyboard, guion, créditos, metadata y programación. `publishAt=2026-12-07T00:00:00Z` = 18:00 CDMX.

Los slots de 17:15 y 18:00 están ocupados en main. No se asigna paquete adicional desde feature. No se cancela ni duplica ninguna producción.

## Estado de feature

- El inventario recursivo de feature contiene proyectos nuevos hasta `2026-12-03_bennu-fosfoesteres`; no hay proyecto del 4, 5 o 6-dic en `proyectos/`.
- Briefs disponibles hasta `2026-12-05_RADAR_CAPCOT.md`; no existe radar del 6-dic.
- `cola/entrada/` conserva el paquete heredado anidado del 9-nov; no hay JSON plano de primer nivel. El workflow `.github/workflows/capcot-grok-dispatch.yml` escucha `cola/entrada/*.json`, y su selector de push filtra `^cola/entrada/[^/]+\.json$`; por tanto, ese paquete no es seleccionable por la ruta actual.
- No hay archivos `cola/estado/` visibles en el árbol de feature ni en el árbol de main para los IDs del día. Estado de recepción: **RECEPCION_GROK_NO_CONFIRMADA**; no inferir recepción desde commits, programación ni Actions.
- No se disparó workflow ni se enviaron payloads. No se leyeron valores de secretos.

## Acciones y verificación

- **EJECUTADO:** lectura recursiva de los árboles actuales de feature y main; lectura de `2026-12-05_RADAR_CAPCOT.md`, `2026-12-05_CONTROL_COLA.md`, workflow de dispatch y artefactos principales de los proyectos del 6-dic.
- **VERIFICADO:** main contiene tres proyectos del 6-dic; Bennu tiene programación 17:15 CDMX y Genovese 18:00 CDMX; Koko ya tiene render, QA y registro de publicación. Feature no tiene proyectos del 6-dic.
- **NOT_DISPATCHABLE:** paquete heredado 9-nov en feature, por profundidad; no hay JSON plano válido en primer nivel.
- **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR:** Koko por render/QA/publicación; Bennu y Genovese por programación existente.
- **PENDIENTE:** comprobar estado individual de Grok cuando exista el archivo de estado suministrado por el sistema receptor; no crearlo ni modificarlo.
- **NO_REALIZADO:** ejecución de RSS/Google Trends desde el runtime del repositorio; Crossref para nuevos candidatos; creación de radar/storyboard 6-dic. No se asigna slot porque main ya ocupa el día.

## Actions observadas

La última ejecución visible en feature es run 30, `46526348748`, del 30-nov-2026, push, conclusión SUCCESS. No hay ejecución posterior visible en la consulta de las últimas diez Actions de esa rama. Este éxito es de CI documental y no equivale a QA editorial, recepción Grok ni producción.

## Siguiente paso mínimo

Mantener los tres proyectos de main en solo lectura y esperar una fecha/slot realmente libre; cuando se abra uno, ejecutar RSS/Trends en runtime, validar DOI con Crossref y auditar el storyboard candidato antes de crear un borrador.


## Radar científico del día

Se creó y releyó `docs/briefs/2026-12-06_RADAR_CAPCOT.md` (commit `9f8853f644e7b1468fa2239e14a3db268d473684`, blob `e518cccf1f367d88951441fd420794ead9dd9276`). Contiene cuatro candidatos de fuentes primarias de Nature Communications publicados entre el 4 y 6-dic. Los diez RSS científicos y Google Trends México respondieron `URL is not accessible via this tool`; los DOI aparecen en las páginas del editor, pero Crossref/resolvedor quedó PENDING_CROSSREF. No se creó storyboard por ocupación de slots en main.


---

## Reauditoría de integridad — 2026-12-06, corte 15:27 CDMX

### Resultado ejecutivo
**NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD / NO_PROMOVER.** Se conserva la decisión del radar del día: main ya ocupa los slots del 6-dic con tres proyectos; la rama feature no contiene un storyboard de fecha objetivo 6-dic. No se generaron medios, no se dispararon workflows y no se enviaron payloads.

### Inventario de feature y dispatch
- `proyectos/`: no aparece ningún directorio `2026-12-06_*`. El backlog de proyectos relevantes contiene los doce IDs del lote 5–7 nov y `2026-11-18_dato-catorce-campos-hidrotermales`; no se identificó otro proyecto de 6-dic en el listado actual.
- `cola/entrada/`: solo `.gitkeep` y el directorio heredado `2026-11-09_dato-robot-ensambla-orbita/`; no hay JSON plano de primer nivel ni entradas con fecha 6-dic.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` escucha push únicamente en `cola/entrada/*.json`; el selector de push acepta solo `^cola/entrada/[^/]+\.json$`. Para workflow_dispatch/all usa `find cola/entrada -maxdepth 1 -type f -name '*.json'`. Por tanto, el paquete anidado del 9-nov es **NOT_DISPATCHABLE** por ruta/profundidad. No se infiere dispatch por existir en GitHub.
- `handoffs/grok_inbox/`: solo marker del 9-nov. El marker es pendiente y no demuestra lectura/recepción de Grok.
- `cola/estado/`: ruta no encontrada (404). Para cada uno de los doce storyboards de noviembre y el proyecto del 18-nov: **RECEPCION_GROK_NO_CONFIRMADA**. No se creó ni modificó ningún estado.

### Lote 5–7 nov: QA ya persistido en los storyboards
No se repitió la lectura narrativa: cada storyboard ya contiene una revisión en frío independiente fechada 2026-11-18 y no se verificó cambio posterior de narración que justificara repetirla. Se transcriben exactamente status, score, checks y flags del JSON actual:

| project_id | slot / cesta | narrative_qa | Checks false | critical_flags |
|---|---|---:|---|---|
| 2026-11-05_kids-dia-en-venus | 07:00 / kids | PASS / 88 | ninguno | [] |
| 2026-11-05_comida-palomitas | 13:30 / comida_familia | FAIL / 82 | apertura_in_medias_res, progresion_por_escena | APERTURA_DEFINICIONAL_NO_IN_MEDIAS_RES; ESCENA_6_REITERA_CAUSAS_DE_GRANOS_NO_REVENTADOS_SIN_INFORMACION_NUEVA |
| 2026-11-05_inter-arboles-se-comunican | 17:00 / intermedio_1 | FAIL / 78 | apertura_in_medias_res | APERTURA_GENERICA_NO_IN_MEDIAS_RES |
| 2026-11-05_inter-rayo-globular | 17:45 / intermedio_2 | FAIL / 81 | apertura_in_medias_res | APERTURA_HISTORICA_DESCRIPTIVA_NO_IN_MEDIAS_RES |
| 2026-11-06_kids-ballena-azul-corazon | 07:00 / kids | FAIL / 80 | payoff_cierre_apertura | PAYOFF_SOBREAFIRMA_CASI_SE_DETIENE |
| 2026-11-06_comida-aguacate-negro | 13:30 / comida_familia | FAIL / 79 | progresion_por_escena, transiciones_causales | REPETICION_ESCENAS_5_6_SIN_AVANCE_CAUSAL |
| 2026-11-06_inter-ranas-congeladas | 17:00 / intermedio_1 | FAIL / 83 | progresion_por_escena, transiciones_causales | REPETICION_ESCENAS_5_6_LIMITES_DE_ESPECIE_Y_CONDICIONES |
| 2026-11-06_inter-arena-cantante | 17:45 / intermedio_2 | PASS / 94 | ninguno | [] |
| 2026-11-07_kids-huesos-bebe | 07:00 / kids | FAIL / 82 | progresion_por_escena, transiciones_causales | ESCENA_6_REPITE_VARIACION_DE_CONTEO_Y_FUSION |
| 2026-11-07_comida-hielo-caliente | 13:30 / comida_familia | FAIL / 81 | apertura_in_medias_res | APERTURA_DE_CREENCIAS_NO_IN_MEDIAS_RES |
| 2026-11-07_inter-pulpo-suenos | 17:00 / intermedio_1 | FAIL / 72 | progresion_por_escena, transiciones_causales, giro_cientifico_explicado, limite_evidencia_explicito, payoff_cierre_apertura | FUENTE_PRIMARIA_CORRESPONDE_A_OCTOPUS_LAQUEUS_NO_INSULARIS; REPETICION_ESCENAS_5_6_Y_PAYOFF_VAGO |
| 2026-11-07_inter-nubes-pesan | 17:45 / intermedio_2 | FAIL / 78 | progresion_por_escena, transiciones_causales, payoff_cierre_apertura | ESCENA_7_REITERA_CIFRA_Y_LIMITE_SIN_PAYOFF_DE_SUSPENSION |

Los doce IDs corresponden al tema/slot indicado en el horario 2026-11-01..07; el canónico de árboles trata redes micorrícicas comunes y Karst et al. 2023, sin desajuste temático. La variante de respiración nocturna es artefacto distinto en bloqueados. PASS narrativo no basta para promover: falta comprobar el validador completo con DOI y no se ejecutó aquí.

### Backlog 18-nov
`2026-11-18_dato-catorce-campos-hidrotermales`: JSON actual conserva **FAIL / 68**, review_basis `lectura_en_frio_solo_narracion`, siete checks con cinco false y cuatro flags:
- `pregunta_central_reconstruible=false`
- `apertura_in_medias_res=true`
- `progresion_por_escena=false`
- `transiciones_causales=false`
- `giro_cientifico_explicado=false`
- `limite_evidencia_explicito=true`
- `payoff_cierre_apertura=false`
- Flags: `PREGUNTA_CENTRAL_NO_RECONSTRUIBLE`, `SECUENCIA_DE_HALLAZGOS_SIN_PROGRESION_CAUSAL`, `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`, `CIERRE_RESUMEN_SIN_PAYOFF`.
Su `ESTADO_EJECUCION.md` ya está correctamente en `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No se modificó.

### Estructura, medios y runtime
Los doce storyboards 5–7 nov y el del 18 nov declaran 7–8 escenas, 170–221 palabras, `approved_assets=[]`, `export.render_status=NOT_GENERATED`, voz Edge TTS `es-MX-JorgeNeural` a +7%/-2Hz y no contienen `asset_filename` ni `asset_type`. No se pudo certificar la duración total/cortinilla ni revisar exhaustivamente source_ids, DOI/Crossref, prompt_base, mapa/gráfico y ambiente/SFX en esta pasada. No se ejecutó `validar_storyboard.py`: no hay runtime del repositorio en esta sesión; revisión estática parcial únicamente. No se contaron placeholders como medios.

### Main, producción previa y conflicto de slots
El control y radar del 6-dic ya releídos documentan tres paquetes en main:
- `2026-12-06_animal-koko`: storyboard, guion, créditos, licencias, QA, render.log y publicacion.json; **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**.
- `2026-12-06_bennu-fosfoesteres`: programación `publish_at=2026-12-06T23:15:00Z` (17:15 CDMX), privacidad private; **CONFLICTO_DE_SLOT_ENTRE_RAMAS / PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**.
- `2026-12-06_genovese-espectador`: `publishAt=2026-12-07T00:00:00Z` (18:00 CDMX); mismo bloqueo.
No existe `programacion.json` en la raíz de main; los datos de programación están dentro de los paquetes. No se promueve ni se duplica nada. Las referencias a medios que no estén en el árbol se clasifican `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`; no se presume que existan.

### PR abiertos
- **PR #14** sigue reportado por el endpoint como OPEN, head `chatgpt/quasar-audit-fixes-20261115`, base `feature/capcot-video-discovery-continuity` (no main). Su cuerpo añade `asset_filename` a ocho escenas, conserva narrative_qa histórico FAIL/82 y declara que no ejecutó `validar_storyboard.py --check-doi`. Es no apto como paquete de preproducción. El objeto REST presenta además `merged_at` y `merge_commit_sha` no nulos pese a `state=open`; inconsistencia de metadatos a resolver, no tratar como integrado.
- **PR #15** OPEN, head `fix/capcot-map-coordinate-types-20261122`, base feature. Cambia validación de coordenadas/DOI y añade pruebas, pero el propio cuerpo indica pruebas unitarias pendientes; no está integrado.
No se hizo merge ni se escribió en main.

### Actions y secretos
No se obtuvo un inventario verificable de las últimas ejecuciones/logs en esta consulta. No se atribuye éxito/fallo a una ejecución nueva ni se inspeccionan valores de secretos. El workflow contempla `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; no se puede afirmar desde esta lectura que falten.

### Rotación y documentos
Los JSON de rotación/temas/estilos siguen siendo históricos y parciales; la fuente horaria de main `data/horarios.json` está actualizada al 2026-11-23, con ventana mañana 06:30–07:30 y tarde 16:30–18:00, y slot fijo 23:30. No usar el horario antiguo 07:00/13:30/17:00/19:00/23:30 como política vigente de producción. El procesador `procesar_cola.py` se describe en Flujo Externo como selector por fecha `--fecha`; no consume automáticamente la cola histórica más antigua.

### Acciones de este corte
- Solo lecturas de GitHub y revisión estática parcial.
- No se alteraron storyboards, narrative_qa, estados Grok, `data/*.json`, workflows, secretos, permisos, main ni decisiones editoriales.
- No se promovió ni se bloqueó/movió contenido en cola.
- No se dispararon Actions ni webhooks.
