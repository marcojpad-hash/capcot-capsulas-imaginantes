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
