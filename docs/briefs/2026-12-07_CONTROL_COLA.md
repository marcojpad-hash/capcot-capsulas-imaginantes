# CONTROL DE COLA CAPCOT — 2026-12-07

## Dictamen ejecutivo

**Rama auditada:** `feature/capcot-video-discovery-continuity`  
**Commit auditado:** `d30814995de642e3b6100d19d968115264a3d690`  
**Fecha de corte:** 2026-12-07 (America/Mexico_City)

**Resultado:** la rama solicitada está desfasada respecto a la actividad actual del repositorio. En el árbol auditado no existe brief, storyboard ni entrada de cola con fecha objetivo 2026-12-07. El proyecto más reciente en `proyectos/` es 2026-11-23. No se promovió ningún paquete, no se escribió ningún estado Grok, no se modificó `data/*.json`, no se tocó `main`, no se hizo merge y no se generaron medios.

La rama `main` sí contiene actividad del 2026-12-07: paquete `2026-12-07_diamantes-cuanticos` en `cola/entrada/`, además de proyectos del día con evidencia de producción. Esto se registra como actividad preexistente de otra rama, no como recepción de Grok ni como trabajo atribuible a este auditor.

## 1. Briefs y borradores inventariados

En la rama feature hay briefs de control hasta 2026-11-22; no existe `docs/briefs/2026-12-07_CONTROL_COLA.md` antes de esta ejecución ni brief radar del 2026-12-07. Tampoco hay storyboard en `proyectos/` cuya fecha prefijada sea 2026-12-07.

El árbol contiene **88 rutas `proyectos/<id>/storyboard.json`**. Inventario completo:

- **2026-10-24:** `2026-10-24_abejas-bullying`, `2026-10-24_ideonella-pet`, `2026-10-24_osedax-comehuesos`, `2026-10-24_serpientes-que-ruedan`.
- **2026-10-25:** `2026-10-25_ave-jurasica-sin-vuelo`, `2026-10-25_corales-contacto`, `2026-10-25_reina-olor`, `2026-10-25_sueno-electricidad-qom`.
- **2026-10-26:** `2026-10-26_baffin-bay-ice-shelf`, `2026-10-26_catrina-posada-monerismo`, `2026-10-26_hongo-gente-diminuta`, `2026-10-26_papel-picado-dia-muertos`, `2026-10-26_papel-picado-dia-muertos_parte2`, `2026-10-26_pimiento-verde-rojo`.
- **2026-10-27:** `2026-10-27_cempasuchil-ciencia`, `2026-10-27_corneja-decision-rapida`, `2026-10-27_ddm-parte3-pomuch`, `2026-10-27_familia-ajolote`, `2026-10-27_kids-serpiente-voladora`, `2026-10-27_noct-anfibio-marino`.
- **2026-10-28:** `2026-10-28_ddm-parte4-templo-mayor`, `2026-10-28_familia-voyager-disco-oro`, `2026-10-28_kids-titanoboa`, `2026-10-28_monarca-almas`, `2026-10-28_mosquito-fruitless-audicion`, `2026-10-28_noct-lince-milanos`, `2026-10-28_pan-de-muerto-huesos`.
- **2026-10-29:** `2026-10-29_juno-choque-proa`, `2026-10-29_muralismo-cu`.
- **2026-10-30:** `2026-10-30_arqueas-origen-eucariotas`, `2026-10-30_kromdraai-primera-fecha`.
- **2026-10-31:** `2026-10-31_murcielagos-viroma-global`, `2026-10-31_pardelas-jetlag-solar`, `2026-10-31_sequias-energia-renovable`, `2026-10-31_smartpe-edicion-plantas`.
- **2026-11-01:** `2026-11-01_dato-cambio-horario-corazon`, `2026-11-01_llorar-cebolla-quimica`, `2026-11-01_pulpo-tres-corazones`, `2026-11-01_red-electrica-pulso-minuto`.
- **2026-11-02:** `2026-11-02_camaron-mantis`, `2026-11-02_comida-pan-duro`.
- **2026-11-03:** `2026-11-03_dato-polvo-africano-microbios`, `2026-11-03_kids-leche-enchilado`.
- **2026-11-04:** `2026-11-04_cielo-azul-atardecer-rojo`, `2026-11-04_dato-polvo-atrapa-oro`.
- **2026-11-05:** `2026-11-05_comida-palomitas`, `2026-11-05_inter-arboles-se-comunican`, `2026-11-05_inter-rayo-globular`, `2026-11-05_kids-dia-en-venus`.
- **2026-11-06:** `2026-11-06_comida-aguacate-negro`, `2026-11-06_inter-arena-cantante`, `2026-11-06_inter-ranas-congeladas`, `2026-11-06_kids-ballena-azul-corazon`.
- **2026-11-07:** `2026-11-07_comida-hielo-caliente`, `2026-11-07_inter-nubes-pesan`, `2026-11-07_inter-pulpo-suenos`, `2026-11-07_kids-huesos-bebe`.
- **2026-11-09:** `2026-11-09_dato-robot-ensambla-orbita`.
- **2026-11-10:** `2026-11-10_comida-aprendizaje-sabor-nutriente`, `2026-11-10_dato-adn-sincroniza-flujo`.
- **2026-11-12:** `2026-11-12_dato-pedorreta-chimpances`.
- **2026-11-13:** `2026-11-13_dato-caracol-16-embriones`.
- **2026-11-14:** `2026-11-14_dato-microplasticos-pantanal`.
- **2026-11-15:** `2026-11-15_dato-dia-diapausa-lestes-sponsa`, `2026-11-15_dato-quasar-pareja-cosmic-dawn`.
- **2026-11-16:** `2026-11-16_dato-polen-desenreda-nanotubos`.
- **2026-11-17:** `2026-11-17_dato-suelo-dos-relojes`.
- **2026-11-18:** `2026-11-18_dato-catorce-campos-hidrotermales`, `2026-11-18_dato-kuroshio-puente-atmosferico`.
- **2026-11-19:** `2026-11-19_dato-dia-luz-dos-manos-oro-poroso`, `2026-11-19_dato-estrella-dentro-de-estrella`.
- **2026-11-20:** `2026-11-20_dato-dia-atlantico-humedad-sapropeles`, `2026-11-20_dato-marea-cerebral-en-sueno`.
- **2026-11-21:** `2026-11-21_fentale-metano-sin-erupcion`, `2026-11-21_homo-erectus-selva-tropical`, `2026-11-21_pulsar-gamma-reticulo`.
- **2026-11-22:** `2026-11-22_bao-estrella-fusion-andromeda`, `2026-11-22_voyager-1-un-dia-luz`, `2026-11-22_yubarta-genoma-soplo`.
- **2026-11-23:** `2026-11-23_tropical-biodiversity-turnover`.
- **Sin fecha operativa:** `2026-11-xx_kids-flamencos-rosas_RESPALDO`, `demo-001`, `guiones_lote_01`, `lote01-01-el-nino`, `lote01-02-petroleo`, `lote01-03-balon-curva`, `lote01-04-tardigrado`, `lote01-05-chicxulub`.

## 2. Entradas de cola, rutas y dispatch

Inventario exacto de `cola/entrada/` en feature:
- No hay JSON plano `cola/entrada/*.json`.
- Existe un paquete anidado: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json` (con archivos auxiliares y carpeta `frames/.gitkeep`).

**2026-11-09_dato-robot-ensambla-orbita: NOT_DISPATCHABLE.** Evidencia: el workflow escucha únicamente `cola/entrada/*.json`; su selector en push usa la expresión `^cola/entrada/[^/]+\.json$`; el selector manual usa `find cola/entrada -maxdepth 1 -type f -name '*.json'`. El storyboard real está un nivel más profundo y se llama `storyboard.json`, no `<project_id>.json`. La ruta no coincide con trigger ni selector.

El workflow sí crea markers en `handoffs/grok_inbox/`, pero el marker solo prueba que el workflow escribió un registro pendiente. Hay un marker para el paquete del 2026-11-09, no hay marker individual para los 12 proyectos del lote 5–7 nov. No hay ningún archivo `cola/estado/<project_id>.json` en el árbol feature. Para los 12 proyectos y para el paquete anidado del 9-nov aplica:

**RECEPCION_GROK_NO_CONFIRMADA**

No se atribuye lectura, aceptación, selección, producción, QA ni publicación a Grok.

## 3. Lote obligatorio 5–7 noviembre: QA narrativo leído del JSON vigente

Los siguientes valores son los del campo `narrative_qa` releído de cada storyboard actual en GitHub. No se alteraron narraciones ni se reescribieron esos objetos. La comparación de identidad con `data/horario_semana_2026-11-01_07.json` coincide en los 12 casos: project_id, fecha, slot y cesta.

| Project ID | Slot / cesta | JSON narrative_qa | Score | Checks false / critical_flags |
|---|---|---:|---:|---|
| 2026-11-05_kids-dia-en-venus | 07:00 / kids | PASS | 88 | Ninguno |
| 2026-11-05_comida-palomitas | 13:30 / comida_familia | FAIL | 82 | apertura_in_medias_res=false; progresion_por_escena=false; APERTURA_DEFINICIONAL_NO_IN_MEDIAS_RES; ESCENA_6_REITERA_CAUSAS_DE_GRANOS_NO_REVENTADOS_SIN_INFORMACION_NUEVA |
| 2026-11-05_inter-arboles-se-comunican | 17:00 / intermedio_1 | FAIL | 78 | apertura_in_medias_res=false; APERTURA_GENERICA_NO_IN_MEDIAS_RES. El storyboard canónico trata redes micorrícicas comunes y Karst et al. 2023; no hay desajuste temático |
| 2026-11-05_inter-rayo-globular | 17:45 / intermedio_2 | FAIL | 81 | apertura_in_medias_res=false; APERTURA_HISTORICA_DESCRIPTIVA_NO_IN_MEDIAS_RES |
| 2026-11-06_kids-ballena-azul-corazon | 07:00 / kids | FAIL | 80 | payoff_cierre_apertura=false; PAYOFF_SOBREAFIRMA_CASI_SE_DETIENE |
| 2026-11-06_comida-aguacate-negro | 13:30 / comida_familia | FAIL | 79 | progresion_por_escena=false; transiciones_causales=false; REPETICION_ESCENAS_5_6_SIN_AVANCE_CAUSAL |
| 2026-11-06_inter-ranas-congeladas | 17:00 / intermedio_1 | FAIL | 83 | progresion_por_escena=false; transiciones_causales=false; REPETICION_ESCENAS_5_6_LIMITES_DE_ESPECIE_Y_CONDICIONES |
| 2026-11-06_inter-arena-cantante | 17:45 / intermedio_2 | PASS | 94 | Ninguno |
| 2026-11-07_kids-huesos-bebe | 07:00 / kids | FAIL | 82 | progresion_por_escena=false; transiciones_causales=false; ESCENA_6_REPITE_VARIACION_DE_CONTEO_Y_FUSION |
| 2026-11-07_comida-hielo-caliente | 13:30 / comida_familia | FAIL | 81 | apertura_in_medias_res=false; APERTURA_DE_CREENCIAS_NO_IN_MEDIAS_RES |
| 2026-11-07_inter-pulpo-suenos | 17:00 / intermedio_1 | FAIL | 72 | giro_cientifico_explicado=false; limite_evidencia_explicito=false; payoff_cierre_apertura=false; FUENTE_PRIMARIA_CORRESPONDE_A_OCTOPUS_LAQUEUS_NO_INSULARIS; REPETICION_ESCENAS_5_6_Y_PAYOFF_VAGO |
| 2026-11-07_inter-nubes-pesan | 17:45 / intermedio_2 | FAIL | 78 | progresion_por_escena=false; transiciones_causales=false; payoff_cierre_apertura=false; ESCENA_7_REITERA_CIFRA_Y_LIMITE_SIN_PAYOFF_DE_SUSPENSION |

**Balance:** 2 PASS, 10 FAIL. Los dos PASS no se promovieron porque esta ejecución no pudo acreditar validador estructural real ni `--check-doi`, y no existe estado Grok. Los diez FAIL permanecen fuera de cola. La variante de respiración nocturna permanece como artefacto separado en bloqueados; no se confundió con el storyboard canónico de árboles.

## 4. Backlog posterior al 18-nov

QA existente en los JSON actuales, sin reescritura:
- 2026-11-19_dato-dia-luz-dos-manos-oro-poroso: PASS/91.
- 2026-11-19_dato-estrella-dentro-de-estrella: PASS/90.
- 2026-11-20_dato-dia-atlantico-humedad-sapropeles: PASS/91.
- 2026-11-20_dato-marea-cerebral-en-sueno: PASS/92.
- 2026-11-21_fentale-metano-sin-erupcion: PASS/90.
- 2026-11-21_homo-erectus-selva-tropical: FAIL/83; giro científico nombrado pero no explicado.
- 2026-11-21_pulsar-gamma-reticulo: FAIL/83; mecanismo geométrico de periodicidad insuficientemente explicado.
- 2026-11-22_bao-estrella-fusion-andromeda: FAIL/84; stakes no explicitados.
- 2026-11-22_voyager-1-un-dia-luz: FAIL/83; fecha de hito y confirmación confundidas.
- 2026-11-22_yubarta-genoma-soplo: PASS/90.
- 2026-11-23_tropical-biodiversity-turnover: FAIL/82; stakes no explicitados.

Caso 2026-11-18_dato-catorce-campos-hidrotermales: `ESTADO_EJECUCION.md` ya indica `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`, QA FAIL/68 y no ejecución del validador. No requería corrección documental. El storyboard 2026-11-18_dato-kuroshio-puente-atmosferico también está en proyectos; requiere continuar la revisión de su QA y validación antes de cualquier promoción.

No se promovió ninguno de los PASS del backlog: siguen pendientes de verificar estructura, DOI con Crossref y guardia de producción/slot en main.

## 5. Producción preexistente y cruce con main

La rama main, en el commit `2ba0b65cfde14067114889324f8769b5fed82f30`, contiene:
- `cola/entrada/2026-12-07_diamantes-cuanticos/storyboard.json` y carpeta de paquete.
- `proyectos/2026-12-07_diamantes-cuanticos/` con storyboard, metadata, programación y fuentes.
- `proyectos/2026-12-07_animal-tsavo/` con `render.log`, `qa.json`, `publicacion.json`, metadata y storyboard: evidencia de procesamiento audiovisual preexistente.
- `proyectos/2026-12-07_pagano-aldeano/` con guion, metadata y storyboard.
- `proyectos/2026-12-07_tanda2-01_exorcismo_dato/` y `2026-12-07_tanda2-02_exorcismo_ciencia/` con guion, metadata y storyboard.

El último push visible en main corresponde al paquete `2026-12-07_diamantes-cuanticos`, con mensaje de programación a las 17:15 CDMX. Los proyectos de main no se atribuyen a esta rama ni al investigador de esta auditoría. Para cualquier proyecto/slot coincidente, clasificar **CONFLICTO_DE_SLOT_ENTRE_RAMAS / PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No crear segunda entrada ni duplicar dispatch. Los archivos de medios referenciados por metadatos/publicaciones no se consideran verificados si no están en el árbol; no se afirma existencia externa.

## 6. Procesador, rotación y memoria editorial

`docs/FLUJO_EXTERNO.md` y el docstring de `scripts/procesar_cola.py` indican que el procesador trabaja con `--fecha` y no consume automáticamente cola histórica de otras fechas. La implementación debe seguir contrastándose en ejecución; en esta auditoría no hubo runtime del repositorio para ejecutar el procesador.

Los JSON de memoria editorial están atrasados respecto al contenido del repositorio: `data/temas_del_dia.json`, `data/rotacion.json` y `data/estilos_usados.json` no cubren de forma fiable los proyectos recientes; `data/horarios.json` declara actualización 2026-11-09. Se reconciliaron los 12 IDs del lote con el horario semanal y los storyboards, pero no se declara unicidad editorial global con esos registros incompletos.

`scripts/registro_editorial.py` recorre storyboards de proyectos, entrada, bloqueados, cola y salidas, incluso anidados, y ofrece inventario separado de markers de handoff. No sustituye la inspección de estados Grok ni de estructuras fuera de su alcance.

## 7. Estructura, medios y runtime

**Tipo de revisión:** estática desde archivos GitHub. No se ejecutó `scripts/validar_storyboard.py`, ni `--check-doi`, ni helpers Python: no hay runtime del repositorio montado en esta ejecución.

Se comprobaron las reglas contractuales contra Plan Maestro, Receta, Guía, Flujo Externo, contrato Grok, plantilla, catálogo y código disponibles. Para promoción siguen sin acreditarse por ejecución:
- 7–9 escenas, 170–235 palabras y 75–90 s totales incluyendo cortinilla de 6 s.
- cierre hablado exacto, voz edge-tts es-MX-JorgeNeural +7%/-2Hz.
- fuente por claim, DOI resuelto por Crossref, mapa y dato/gráfico trazables.
- `approved_assets=[]`, `export.render_status=NOT_GENERATED`, ausencia de `asset_filename`, `asset_type`, rutas de medios y `export.filename`.
- existencia real de cualquier archivo referenciado.

La presencia de `frames/.gitkeep` en el paquete anidado de 2026-11-09 es solo placeholder, no medio.

## 8. GitHub Actions y PR

Últimos runs visibles en main para el commit 2ba0b65:
- Run 47868664291, gitleaks: success.
- Run 47868663646, semgrep: failure. Log literal: `Findings: 40 (40 blocking)`; comando `semgrep scan --config p/default --config p/python --sarif --output semgrep.sarif --error`; error final `##[error]Process completed with exit code 1.`
Estos runs pertenecen a main, no prueban validación de storyboards en feature. No se atribuye el error al workflow de dispatch.

PRs abiertos revisados:
- **PR #14**, `chatgpt/quasar-audit-fixes-20261115` → `main`, OPEN/NOT MERGED. El diff añade `asset_filename` a las escenas del storyboard y cambia el ledger; incumple la prohibición de assets en preproducción. El PR no acredita `validar_storyboard.py --check-doi` ni QA narrativo PASS nuevo; el QA histórico sigue FAIL/82. No apto; no tratar como integrado.
- **PR #15**, `fix/capcot-map-coordinate-types-20261122` → `feature/capcot-video-discovery-continuity`, OPEN/NOT MERGED. Modifica validador y pruebas para rechazar booleanos en coordenadas/bounds y fija HTTPS/TLS para Crossref. El cuerpo del PR declara pruebas unitarias pendientes; no se declara PASS. No toca cola ni workflow. No se hizo merge.

El workflow de dispatch usa webhook opcional; cuando no está configurado, el propio log del workflow documenta fallback al buzón. No se exponen ni se consultan valores secretos. La existencia de marker pending no equivale a recepción.

## 9. Acciones de esta auditoría

- Se creó únicamente este reporte en `docs/briefs/2026-12-07_CONTROL_COLA.md`.
- No se modificaron storyboards, narrativa, claims, `data/*.json`, cola, estados Grok, workflows, secretos, permisos ni `main`.
- No se promovió ningún paquete, no se movió ningún archivo, no se disparó workflow, no se envió payload y no se generaron cápsulas ni medios.
- No se revisaron ni alteraron los slots excluidos por la instrucción.
