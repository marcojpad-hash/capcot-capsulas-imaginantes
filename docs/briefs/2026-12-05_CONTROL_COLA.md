# Control de cola y auditoría de continuidad — 2026-12-05

**Rama:** `feature/capcot-video-discovery-continuity`  
**Alcance ejecutado:** lote canónico de 12 IDs del 5–7 nov; proyectos nuevos del 21 nov al 3 dic; inventario del 5 dic en feature/main; selector de handoff; paquete heredado del 9 nov.  
**Límite:** esta pasada no equivale a una auditoría estructural completa de todos los proyectos históricos. No se ejecutó `validar_storyboard.py` ni `--check-doi`; no se dispararon Actions, no se enviaron payloads y no se modificaron `data/*.json`, `cola/estado/`, `main`, medios ni programación.

## 1. Lote histórico 5–7 nov: los 12 IDs

Los 12 storyboards canónicos están en `proyectos/`. Sus QA narrativos existentes declaran `review_basis=lectura_en_frio_solo_narracion`, rol auditor independiente, siete checks y resultado fechado 18-nov. No se repitió ningún PASS ni se reescribió narración.

| ID canónico | QA existente | Score | Observación registrada |
|---|---:|---:|---|
| 2026-11-05_kids-dia-en-venus | PASS | 88 | Siete checks true, flags vacías |
| 2026-11-05_comida-palomitas | FAIL | 82 | Apertura definicional; escena 6 reiterativa |
| 2026-11-05_inter-arboles-se-comunican | FAIL | 78 | Apertura genérica, no in medias res |
| 2026-11-05_inter-rayo-globular | FAIL | 81 | Apertura histórica descriptiva |
| 2026-11-06_kids-ballena-azul-corazon | FAIL | 80 | Payoff sobreafirma que el corazón casi se detiene |
| 2026-11-06_comida-aguacate-negro | FAIL | 79 | Repetición de escenas 5–6 |
| 2026-11-06_inter-ranas-congeladas | FAIL | 83 | Repetición de límites en escenas 5–6 |
| 2026-11-06_inter-arena-cantante | PASS | 94 | Siete checks true, flags vacías |
| 2026-11-07_kids-huesos-bebe | FAIL | 82 | Reiteración del conteo/fusión |
| 2026-11-07_comida-hielo-caliente | FAIL | 81 | Apertura de creencias, no in medias res |
| 2026-11-07_inter-pulpo-suenos | FAIL | 72 | Fuente primaria de otra especie; progresión, giro, límite y payoff insuficientes |
| 2026-11-07_inter-nubes-pesan | FAIL | 78 | Repite cifra/límite; payoff no resuelve la suspensión |

**Resultado:** 2 PASS, 10 FAIL. Los 12 están en `proyectos/`; ninguno tiene copia plana `cola/entrada/<id>.json` en feature. No hay archivos `cola/estado/<id>.json` visibles en la rama: registrar para cada uno **RECEPCION_GROK_NO_CONFIRMADA**. Los doce son **NOT_DISPATCHABLE** por ausencia de entrada de cola; los diez FAIL además no superan QA.

### Contraste con main

- `2026-11-07_comida-hielo-caliente` sí tiene salida y registro de publicación en main: YouTube ID `HSgrnejAcaI`, `publishedAt=2026-11-10T21:01:55Z`. Clasificación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No duplicar ni cancelar.
- El tema de árboles también aparece en main como `2026-11-07_arboles-comunicacion-bosque`, con YouTube ID `EX0W3q-yKRw` y publicación registrada el 10-nov. Es solapamiento temático con el ID del 5-nov, no una colisión exacta demostrada de fecha+slot. No promover otro paquete del tema.
- `2026-11-05_sinergia-algas` y `2026-11-06_adn-sintetico-myc` tienen programación posterior, 18 y 19 nov a las 19:00 CDMX; no son colisiones exactas con los slots históricos 5–7 nov.
- `2026-11-07_barreleye-4k` declara 17:15 CDMX; no se equipara sin evidencia a los slots históricos 17:00 o 17:45.

## 2. Proyectos posteriores al 20-nov

Se leyó el QA existente, sin repetir la lectura narrativa ni modificarlo. En todos los storyboards de esta tabla se observó `approved_assets=[]`, `export.render_status=NOT_GENERATED` y `publicacion.status=PENDIENTE_DECISION_GROK`. Los recuentos de escenas/palabras se obtuvieron de las narraciones concatenadas; esto no sustituye al validador estructural oficial.

| Fecha | Proyecto | QA | Score |
|---|---|---:|---:|
| 21-nov | fentale-metano-sin-erupcion | PASS | 90 |
| 21-nov | homo-erectus-selva-tropical | FAIL | 83 |
| 21-nov | pulsar-gamma-reticulo | FAIL | 83 |
| 22-nov | bao-estrella-fusion-andromeda | FAIL | 84 |
| 22-nov | genes-estatura-etapas | FAIL | 72 |
| 22-nov | voyager-1-un-dia-luz | FAIL | 83 |
| 22-nov | yubarta-genoma-soplo | PASS | 90 |
| 23-nov | supersequias-722-eventos | FAIL | 82 |
| 23-nov | tropical-biodiversity-turnover | FAIL | 82 |
| 27-nov | dato-pav1-bacteriofago | PASS | 90 |
| 27-nov | dato-registros-intermareales-1950s | PASS | 90 |
| 28-nov | llantas-hielo-albedo | PASS | 90 |
| 30-nov | liquen-gen-cereales | PASS | 93 |
| 30-nov | rapaces-clima-reino-unido | FAIL | 82 |
| 1-dic | diversidad-resiliencia-bosques | FAIL | 78 |
| 1-dic | elefantes-huerfanos-integracion-social | PASS | 88 |
| 2-dic | mineria-pm25-regional | FAIL | 78 |
| 3-dic | bennu-fosfoesteres | FAIL | 43 |

**Resultado:** 8 PASS y 10 FAIL en estos 18 proyectos. Los FAIL permanecen en proyectos; no se reescribió narración. Los PASS existentes no se repitieron. Ninguno tiene entrada plana en cola ni estado individual Grok visible; clasificar **RECEPCION_GROK_NO_CONFIRMADA** y **NOT_DISPATCHABLE** hasta que exista una ruta autorizada y verificable.

## 3. Fecha actual: 5-dic

- Feature no contiene proyectos fechados 5-dic. El radar existente `docs/briefs/2026-12-05_RADAR_CAPCOT.md` registra `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`.
- En main existen `2026-12-05_animal-dian-fossey` y `2026-12-05_asch-conformidad`. La programación leída de Asch declara `publishAt=2026-12-06T00:00:00Z`, equivalente a 18:00 CDMX del 5-dic. Animal Dian Fossey no tiene `programacion.json` en la ruta consultada. No se asigna un tercer paquete desde feature ni se presume disponibilidad de slot.

## 4. Selector, recepción y paquete heredado

### Workflow de dispatch

El workflow `.github/workflows/capcot-grok-dispatch.yml`:
- escucha `cola/entrada/*.json`;
- para dispatch manual usa `find cola/entrada -maxdepth 1 -type f -name '*.json'`;
- para push filtra solo `^cola/entrada/[^/]+\.json$`.

Por tanto, el selector solo acepta JSON planos de primer nivel; no descubre `cola/entrada/<project_id>/storyboard.json`. La única carpeta de entrada observada en feature es el paquete heredado del 9-nov, anidado. Clasificación: **NOT_DISPATCHABLE_POR_SELECTOR**. No se corrigió el workflow ni se disparó.

El workflow referencia opcionalmente los secretos `GROK_WEBHOOK_URL` y `GROK_WEBHOOK_TOKEN`; la conexión no permite verificar su presencia y no se leyeron valores. No se afirma que falten. No se observó ejecución reciente del workflow `capcot-grok-dispatch.yml` en las últimas Actions consultadas.

### 2026-11-09_dato-robot-ensambla-orbita

- `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json` conserva `status=pending`; su marker de repositorio no es acuse de Grok.
- `cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` no está en el árbol feature; **RECEPCION_GROK_NO_CONFIRMADA**.
- `ESTADO_EJECUCION.md` registra producción/programación previa, YouTube ID `ZG4iQgmWrLI`, fecha 21-nov 19:00 CDMX, y riesgo de estado programado antiguo. Clasificación: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No cancelar ni redispatchar.
- El mismo registro indica medios en main/cola, no en feature; esta pasada no descargó ni revalidó los binarios. No se atribuye QA audiovisual histórico como QA narrativo.

## 5. Investigación y DOI

El radar del 5-dic ya contiene tres candidatos primarios del 4-dic y separa observación, inferencia y límite. No se duplicó ni se creó otro brief. La llamada directa a Crossref REST y la resolución `doi.org` de los tres DOI volvió a devolver el error literal de la herramienta: **`URL is not accessible via this tool`**. Se mantienen como `PENDING_CROSSREF`; no se marcaron verificados. Tampoco se ejecutó `scripts/tendencias.py` en un runtime del repositorio, ni se afirma una nueva lectura de RSS/Google Trends en este run.

## 6. Cierre y pendientes persistentes

- **EJECUTADO:** lectura de 12 storyboards históricos; 18 storyboards posteriores al 20-nov; inventarios de feature/main; brief radar; workflow y marker de handoff; archivos de programación/publicación necesarios para los conflictos señalados.
- **VERIFICADO:** los 30 QA existentes cumplen la forma de siete checks y `review_basis=lectura_en_frio_solo_narracion`; sus estados y scores fueron leídos de vuelta. No se repitió QA.
- **INFERENCIA:** la ruta de dispatch no puede seleccionar paquetes anidados con el workflow actual; la evidencia es el patrón de paths y `find -maxdepth 1`.
- **PENDIENTE:** validador estructural real y `--check-doi`; resolución Crossref/DOI; auditoría recursiva del backlog anterior al 21-nov y de cualquier nuevo archivo posterior a este corte; confirmación individual Grok por el actor correspondiente. No promover, redispatchar ni publicar hasta cumplir las compuertas.


---

## 7. Revalidación del corte GitHub — 2026-12-05 15:14 CDMX

**Rama consultada:** `feature/capcot-video-discovery-continuity`, HEAD `15f9c3be6c0c39c2762b41c06c515f2ac3b9aee7`. **Main consultado en solo lectura:** `e9bdc6e50b84f3592ff62daa9ab8514841fc6843`.

### Inventario actual de la rama feature

- Árbol recursivo: 1,399 entradas; no truncado.
- Storyboards en `proyectos/`: 92 rutas canónicas `proyectos/<id>/storyboard.json` (incluye históricos y respaldos); la lista completa está delimitada por el árbol GitHub del HEAD anterior. No hay carpeta/proyecto fechado 2026-12-05.
- `cola/entrada/`: una sola carpeta de paquete, `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/`, con `storyboard.json`; no hay JSON plano de primer nivel.
- `handoffs/grok_inbox/`: un marker, `2026-11-09_dato-robot-ensambla-orbita.json`, status `pending`.
- `cola/estado/`: no existe ningún JSON de estado individual en el árbol de feature. Para los paquetes auditados sin estado, el resultado es exactamente **RECEPCION_GROK_NO_CONFIRMADA**.
- El lote 5–7 nov conserva los doce storyboards canónicos en `proyectos/`; no se encontró una segunda identidad de proyecto para el slot 7-nov 17:45. La variante de respiración permanece separada en bloqueados.

### Relectura exacta de narrative_qa del lote 5–7 nov

Los 12 archivos se volvieron a leer desde GitHub. No cambió la narración y se conservan los QA ya registrados; no se repitió una lectura que ya tiene evidencia independiente. Scores/statuses leídos del JSON:

| project_id | status | score | Checks true | escenas | palabras | duración |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05_kids-dia-en-venus | PASS | 88 | 7/7 | 7 | 170 | 84 |
| 2026-11-05_comida-palomitas | FAIL | 82 | 5/7 | 7 | 173 | 84 |
| 2026-11-05_inter-arboles-se-comunican | FAIL | 78 | 6/7 | 8 | 170 | 84 |
| 2026-11-05_inter-rayo-globular | FAIL | 81 | 6/7 | 7 | 197 | 84 |
| 2026-11-06_kids-ballena-azul-corazon | FAIL | 80 | 6/7 | 7 | 174 | 84 |
| 2026-11-06_comida-aguacate-negro | FAIL | 79 | 5/7 | 7 | 170 | 84 |
| 2026-11-06_inter-ranas-congeladas | FAIL | 83 | 5/7 | 7 | 177 | 84 |
| 2026-11-06_inter-arena-cantante | PASS | 94 | 7/7 | 7 | 206 | 84 |
| 2026-11-07_kids-huesos-bebe | FAIL | 82 | 5/7 | 7 | 172 | 84 |
| 2026-11-07_comida-hielo-caliente | FAIL | 81 | 6/7 | 7 | 172 | 84 |
| 2026-11-07_inter-pulpo-suenos | FAIL | 72 | 3/7 | 7 | 170 | 84 |
| 2026-11-07_inter-nubes-pesan | FAIL | 78 | 5/7 | 7 | 221 | 84 |

Los 12 tienen `approved_assets=[]` y `export.render_status=NOT_GENERATED`; no se encontraron `asset_filename` ni `asset_type` en estos 12 storyboards. Los 12 coinciden con `fecha_objetivo`, `slot_local` y `slot_cesta` del horario semanal. El canónico de árboles sigue siendo el tema micorrícico/Karst et al. 2023; el FAIL existente es narrativo, no un desajuste temático. Los dos PASS no se promueven en esta auditoría: falta la compuerta DOI completa y además no hay estado Grok ni se ha cerrado el control de colisiones/producción para promoción.

### Backlog revalidado puntual

- `2026-11-18_dato-catorce-campos-hidrotermales`: el JSON actual conserva **FAIL/68**, review_basis correcto, seis checks false y cuatro flags narrativos. Estructura básica observada: 8 escenas, 198 palabras, 84 s, assets vacíos y render NOT_GENERATED. Permanece en proyectos; no se promueve.
- `2026-12-03_bennu-fosfoesteres`: **FAIL/43**, 8 escenas, 147 palabras (fuera del mínimo 170), 85 s, con flags de apertura, transiciones, límite y payoff. Permanece en proyectos.
- Esta revalidación no cubrió línea por línea los 92 storyboards históricos ni ejecutó un inventario exhaustivo de QA ausente para cada uno; el backlog anterior al 21-nov sigue pendiente de auditoría recursiva completa. No se declara cerrado.

### Selector y procesador: resultado de código

- `capcot-grok-dispatch.yml` continúa escuchando solo `cola/entrada/*.json`; en push filtra `^cola/entrada/[^/]+\.json$`; en dispatch manual usa `find ... -maxdepth 1 -type f -name '*.json'`. El paquete real del 9-nov está anidado en `cola/entrada/<project_id>/storyboard.json`: **NOT_DISPATCHABLE** por ambos selectores. El marker en handoffs no cambia esta clasificación ni confirma recepción.
- `scripts/procesar_cola.py` sí busca JSON planos y `*/storyboard.json`, y filtra por la fecha del nombre del archivo/carpeta comparada con `--fecha` (por defecto fecha CDMX actual). Por tanto, el procesador sí limita selección a la fecha solicitada y no consume históricos de otra fecha. Esto no equivale al selector del workflow de dispatch.
- `scripts/registro_editorial.py` recorre recursivamente storyboards en proyectos/cola/bloqueados/salidas y expone por separado `handoffs_grok_inbox()`; no tratar el registro combinado como sustituto de leer markers ni estados individuales.
- No se ejecutaron scripts localmente: no hay runtime checkout disponible en esta auditoría. Validación estructural y `--check-doi` quedan **NO EJECUTADOS**; los conteos anteriores son inspección estática de JSON, no resultado del validador.

### Documentos y contrato

- Autoridad leída: Contrato Operativo Unificado, Plan Maestro, Receta, Guía, Flujo Externo, contrato Grok y QA narrativo. El flujo de producción antiguo aún menciona 60–180 s y el template genérico aún contiene `asset_filename`, `asset_type`, rutas de audio y exportación; ambos contradicen la receta/contrato vigente. La plantilla aplicable es `templates/storyboard_vertical.template.json`, que define preproducción textual sin assets.
- El catálogo canónico es `scripts/estilos.json`; `docs/ESTILOS_VISUALES.md` se declara vista derivada. `data/temas_del_dia.json`, `data/rotacion.json` y `data/estilos_usados.json` no bastan para certificar rotación por su rezago; no se modificaron.
- No hay un proyecto feature del 5-dic que confirme un brief/tema/slot nuevo. El radar del día conserva `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`.

### Actions recientes y PR abiertos

- No hay ejecución visible del workflow `capcot-grok-dispatch.yml` entre las últimas ejecuciones consultadas. La ejecución `Trabajador de cola` #47523256756, commit main `24d45b7bb9fd8b1dcad2895f7bd3a77ef0d22e55`, terminó success; comando literal `python3 scripts/trabajador_cola.py`; salida literal `[trabajador] sin trabajo en cola.` No es prueba de recepción de Grok.
- `gitleaks` #47521801977, mismo commit main, terminó failure. Log literal: `leaks found: 3`; los hallazgos están en historial/documentos versionados. No se reproducen valores ni fragmentos sensibles aquí.
- Orquestador #47569562921, commit main `24d45b7...`, terminó success y generó el commit `e9bdc6e` en main. No ejecutó el validador de storyboards.
- PR #3 está OPEN/NOT MERGED, head feature `15f9c3b...` → base main; añade descubrimiento de video, continuidad y workflow de dispatch. El diff del dispatch mantiene selector plano. No es cambio integrado.
- PR #15 está OPEN/NOT MERGED, rama `fix/capcot-map-coordinate-types-20261122` → base feature; cambia validador de coordenadas y DOI, pero no se considera integrado.
- PR #14 sigue OPEN/NOT MERGED, `chatgpt/quasar-audit-fixes-20261115` → main. Su diff añade `asset_filename` a escenas; sigue siendo incompatible con el contrato de preproducción y no acredita QA PASS ni DOI completo.
- PR #13 sigue OPEN/NOT MERGED, `trabajador/11` → main; contiene informe de auditoría de cuásares, no una integración del storyboard.
- No se modificaron workflows, secretos, permisos, main, data/*.json, estados Grok, narraciones, claims, medios ni decisiones editoriales. No se enviaron payloads ni se disparó workflow.

## 8. Dictamen de este corte

**NO APTO PARA PROMOCIÓN / NO DISPATCHABLE.** No hay paquete de fecha 2026-12-05 en feature. El único paquete de entrada está anidado y el workflow no lo descubre; no hay estados Grok individuales. Los dos PASS del lote 5–7 nov no se vuelven a evaluar ni se promueven en ausencia de validador estructural completo y DOI confirmado. Los demás FAIL permanecen fuera de cola. La auditoría completa del backlog histórico sigue abierta.
