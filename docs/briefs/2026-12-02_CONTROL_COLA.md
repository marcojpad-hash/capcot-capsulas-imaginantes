# Control de cola CAPCOT — 2026-12-02
**Corte:** 00:00 America/Mexico_City  
**Rama auditada:** feature/capcot-video-discovery-continuity  
**HEAD observado antes de este corte:** 454fb01f018fe195b7be3526159b80a2f2f107a5  
**Main:** solo consulta.

## Resultado ejecutivo

- El único proyecto con fecha 2-dic en feature es 2026-12-02_mineria-pm25-regional. Tiene narrative_qa FAIL/78 y comparte 07:00 con el plan semanal de main (Odín). No es dispatchable.
- No existe slot nuevo confirmado: el límite del script de rotación es MAX_POR_DIA=5; el plan main aporta cuatro registros y el proyecto feature ocupa el quinto. No se creó storyboard adicional.
- Se releyeron los 12 storyboards canónicos del lote 5–7 nov, sus metadatos de QA, los estados Grok individuales y los registros de producción de main.
- Se corrigió un conteo erróneo de SFX del control del 1-dic: PAV1 y Líquenes sí tienen SFX en todas sus escenas. El addendum de corrección quedó agregado al control del 1-dic.
- No se modificó main, data/*.json, storyboards, cola, estados Grok, secretos, permisos ni medios.

## Proyecto del 2 de diciembre

**ID:** 2026-12-02_mineria-pm25-regional  
**Fecha/slot:** 2026-12-02, 07:00, cesta mañana  
**Estilo declarado:** atlas_antiguo

- QA narrativo existente: FAIL/78, review_basis=lectura_en_frio_solo_narracion. Seis de siete checks son true; giro_cientifico_explicado=false. Flag: GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO. No se repitió la lectura ni se reescribió la narración.
- Estructura leída: 8 escenas, 188 palabras, 84 s totales. Voz edge-tts es-MX-JorgeNeural, rate +7%, pitch -2Hz. SFX y ambiente presentes en 8/8 escenas.
- approved_assets=[]; export.render_status=NOT_GENERATED; export solo contiene resolución, fps y estado. publicacion.status=PENDIENTE_DECISION_GROK.
- cola/estado/2026-12-02_mineria-pm25-regional.json devolvió 404: RECEPCION_GROK_NO_CONFIRMADA.
- No existe copia en cola/bloqueados/<id>/storyboard.json ni metadata en salidas/<id> en feature. No hay entrada plana en cola/entrada.
- El plan semanal de main asigna 07:00 a Odín. Se clasifica CONFLICTO_DE_SLOT_ENTRE_RAMAS y NOT_DISPATCHABLE. El plan es evidencia de ocupación planificada, no prueba de publicación. No se redispatcha ni se cancela nada.

## Backlog reciente re-leído

| Proyecto | QA existente | Escenas | Palabras | Duración total | SFX | Ambiente |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27_dato-pav1-bacteriofago | PASS/90 | 8 | 187 | 84 s | 8/8 | 8/8 |
| 2026-11-27_dato-registros-intermareales-1950s | PASS/90 | 8 | 174 | 84 s | 8/8 | 8/8 |
| 2026-11-28_llantas-hielo-albedo | PASS/90 | 7 | 225 | 84 s | 7/7 | 7/7 |
| 2026-11-30_liquen-gen-cereales | PASS/93 | 8 | 200 | 84 s | 8/8 | 8/8 |
| 2026-11-30_rapaces-clima-reino-unido | FAIL/82 | 8 | 184 | 84 s | 8/8 | 8/8 |
| 2026-12-01_diversidad-resiliencia-bosques | FAIL/78 | 8 | 196 | 84 s | 8/8 | 8/8 |
| 2026-12-01_elefantes-huerfanos-integracion-social | PASS/88 | 8 | 189 | 84 s | 8/8 | 8/8 |
| 2026-12-02_mineria-pm25-regional | FAIL/78 | 8 | 188 | 84 s | 8/8 | 8/8 |

Los ocho conservan approved_assets=[] y NOT_GENERATED. Los PASS no se repitieron porque las narraciones no cambiaron; su metadato no acredita por sí solo independencia intermodelo del redactor.

## Lote obligatorio 5–7 de noviembre: 12 IDs

| ID | QA existente |
|---|---:|
| 2026-11-05_comida-palomitas | FAIL/82 |
| 2026-11-05_inter-arboles-se-comunican | FAIL/78 |
| 2026-11-05_inter-rayo-globular | FAIL/81 |
| 2026-11-05_kids-dia-en-venus | PASS/88 |
| 2026-11-06_comida-aguacate-negro | FAIL/79 |
| 2026-11-06_inter-arena-cantante | PASS/94 |
| 2026-11-06_inter-ranas-congeladas | FAIL/83 |
| 2026-11-06_kids-ballena-azul-corazon | FAIL/80 |
| 2026-11-07_comida-hielo-caliente | FAIL/81 |
| 2026-11-07_inter-nubes-pesan | FAIL/78 |
| 2026-11-07_inter-pulpo-suenos | FAIL/72 |
| 2026-11-07_kids-huesos-bebe | FAIL/82 |

Los 12 storyboards no han cambiado desde los commits de refresco de QA del 18-nov. Sus 85 escenas carecen de los seis campos de progresión por escena (dramatic_beat, scene_function, causal_bridge_from_previous, question_state, reason_to_continue, new_information): 510 ausencias. SFX presente en 10/85 escenas; ambiente presente en 85/85. Los dos PASS existentes tampoco pasan la compuerta estructural; 0/12 aptos para promoción.

Los 12 estados individuales cola/estado/<id>.json devolvieron 404: RECEPCION_GROK_NO_CONFIRMADA. No existe JSON plano de ninguno de esos 12 en la raíz cola/entrada. En cola/bloqueados hay copias exactas de Rayo globular, Aguacate negro, Arena cantante, Ranas congeladas, Nubes pesan y Huesos bebé; se conservaron intactas. Otros elementos bloqueados con nombres parecidos (Palomitas, Árboles, Venus, Ballena y Pulpo) tienen IDs distintos y no se trataron como equivalentes sin cotejo.

## Producción previa en main

main/data/publicaciones.json contiene dos coincidencias exactas del lote:

- Hielo caliente: YouTube HSgrnejAcaI, publishAt 2026-11-11 13:30 CDMX; TikTok y Facebook figuran publicados. main/salidas contiene su directorio.
- Nubes pesan: YouTube 4Qpl17Ts_vI, publishAt 2026-11-12 07:00 CDMX; TikTok y Facebook figuran publicados.

No se redispatchan. Los medios MP4/portadas referenciados no están verificados en el árbol GitHub. El historial_youtube.json no existe en el árbol consultado (404); no se infiere historial adicional.

## Capacidad, rotación y horario

- scripts/rotacion.py declara MAX_POR_DIA=5.
- planes/2026-11-29_semana.md contiene cuatro entradas main para el 2-dic: 00:30, 07:00 (Odín), 12:00 y 18:00. El proyecto feature 07:00 produce conflicto entre ramas y eleva el recuento observado a 5/5.
- data/rotacion.json en main contiene 39 registros, último 21-nov. data/temas_del_dia.json llega al 28-oct; data/estilos_usados.json llega al 21-nov. La copia de data en feature no sustituye a main y todos los data/*.json siguen en solo lectura.
- No se asignó candidato nuevo, estructura ni estilo. La verificación Crossref de los cinco candidatos del radar sigue pendiente.

## Workflow, Actions, Issues y PRs

- Workflow capcot-grok-dispatch.yml: el selector escucha cola/entrada/*.json a profundidad 1. La cola de feature no contiene entradas planas; conserva una carpeta anidada histórica del robot orbital, que no satisface el selector.
- Último validador Kuroshio observado: run 46526348748, SUCCESS. Ejecutó validar_storyboard.py sin --check-doi; no acredita Crossref ni valida el backlog completo.
- CodeQL dinámico de PR #3 en commits recientes: SUCCESS. No equivale a QA narrativo, validador estructural general, DOI ni dispatch.
- Gitleaks run 46756422505: FAILURE, tres detecciones generic-api-key en tres rutas históricas. El comando usó --redact; no se copiaron valores ni se tocaron secretos.
- Semgrep run 46693684565: FAILURE, 40 hallazgos bloqueantes en 1,593 archivos con 361 reglas. El log disponible no expone el detalle y no se encontró SARIF cargado; no se inventa una lista de findings.
- En los 20 runs recientes visibles no aparece ejecución del workflow Grok ni envío de payload.
- PR #3 OPEN/DRAFT y no mergeable; PR #15 OPEN y no mergeable; PR #14 OPEN/mergeable; PR #13 OPEN. Issue #11 e Issue #16 siguen OPEN. No se hizo merge, cierre, dispatch ni webhook.

## Cambios de este corte

- Se creó el radar 2026-12-02 con cinco candidatos científicos y estado PENDING_CROSSREF.
- Se corrigió por addendum el conteo SFX erróneo del control 2026-12-01.
- Se creó este control de cola.
- No se crearon ni editaron storyboards, no se promovió contenido, no se movió ningún bloqueado, no se alteró cola/estado, no se modificó data/*.json ni main, no se generaron medios y no se consumieron créditos.


## Discrepancia entre capacidad diaria y ventanas horarias

La lectura conjunta de scripts/rotacion.py y data/horarios.json (main, solo lectura) descubre una discrepancia de implementación:

- MAX_POR_DIA=5 y exigir_cupo cuentan todos los registros del calendario principal, sin filtrar si su hora cae dentro de una ventana activa.
- hora_publicacion, en cambio, solo asigna horas dentro de las ventanas activas: mañana 06:30–07:30 y tarde 16:30–18:00, con límite superior excluido.
- El plan main del 2-dic contiene 00:30, 07:00, 12:00 y 18:00. De esas cuatro horas, solo 07:00 cae dentro de una ventana; 00:30 y 12:00 quedan fuera, y 18:00 coincide con el extremo excluido. La ventana 16:30–18:00 tendría 17:00 libre, pero el conteo bruto suma esos cuatro registros main más el registro feature y alcanza 5/5.
- El comentario del script que llama 23:30 “slot fijo” no corresponde a una ventana activa en el data/horarios.json consultado ni a una hora devuelta por hora_publicacion.

Se clasifica DISCREPANCIA_POLITICA_CODIGO. No se eludió MAX_POR_DIA ni se asignó 17:00 manualmente. Requiere decisión del responsable sobre si el límite cuenta todos los registros históricos o solo slots válidos de las ventanas activas.

## Commits verificados del corte

- Corrección SFX del control 1-dic: 1d3d28b7249d3ff9b4b47f5d8f4a3514521a6044.
- Radar 2-dic: 195626ccaf7a4979ee7360a6c69838e15e1ad962.
- Primer commit del control 2-dic: 339270d25dedb369a4661dfddb88c478e0c8cbf2.
- HEAD observado al registrar este addendum: 339270d25dedb369a4661dfddb88c478e0c8cbf2.

## Trazabilidad final del corte

- Addendum de discrepancia de capacidad en este control: commit 71beb54f1ec8479a37b13ae7ee7b7d5213b978f8.
- Nota complementaria en el radar: commit c99e8bd6c054bd1aaea212fa6f4c5fbb7185cc24.
- El HEAD de feature después de ambos addenda es c99e8bd6c054bd1aaea212fa6f4c5fbb7185cc24. Ambos archivos se leyeron de vuelta.


## Addendum de revalidación de medios preexistentes — 2026-12-02 00:27 CDMX

Se releen las referencias de publicación y se comprueban las rutas en main, sin modificar main, cola, estados ni data:

- **Hielo caliente** (2026-11-07_comida-hielo-caliente): main/salidas/2026-11-07_comida-hielo-caliente/ existe y contiene publicacion.json, metadata.json, qa.json, storyboard y captions. La publicación registra YouTube HSgrnejAcaI, publishAt=2026-11-11T19:30:00Z (13:30 CDMX), TikTok y Facebook publicados. La propia nota de YouTube indica que el ID ya no aparecía en el canal el 12-nov; esto no autoriza redispatch porque hay procesamiento/publicación previa en los otros canales y el registro de programación sigue existiendo. Se conserva PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
  - La ruta salidas/.../frames es un symlink a /workspace/capcot_main/cola/entrada/2026-11-07_comida-hielo-caliente/frames. El destino no existe en el árbol de GitHub: la carpeta de entrada contiene únicamente ESTADO_EJECUCION.md, RELEVO_V2_APROBADO.md, capas_dato_mapa_borrador.json, fuentes.md y storyboard.json; no contiene frames/ ni MP4. capsula.mp4 está referenciado en publicaciones, pero no se verificó en el repositorio. Clasificación adicional: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.

- **Nubes pesan** (2026-11-07_inter-nubes-pesan): main/data/publicaciones.json registra YouTube 4Qpl17Ts_vI, publishAt=2026-11-12T13:00:00Z (07:00 CDMX), TikTok y Facebook publicados. main/salidas/2026-11-07_inter-nubes-pesan/ devuelve 404; capsula_v2.mp4 está referenciado en el registro, pero no está verificado en el árbol. Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR y MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.

- historial_youtube.json y data/historial_youtube.json devuelven 404 tanto en main como en la rama feature. La revisión de IDs antiguos queda limitada a data/publicaciones.json y los artefactos presentes; no se infiere que un ID ausente del historial esté libre para reutilización.

No se subieron medios, no se reconstruyeron symlinks, no se crearon estados Grok y no se reabrió ninguna cola.


## Revalidación adicional — 2026-12-02 04:03 CDMX

### Proyecto 2026-12-02_mineria-pm25-regional
- Lectura de vuelta del storyboard: blob `27edff820b39d9356863505cee0c7d3e68d0cc41`. Estado `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; 8 escenas, 188 palabras según el expediente, 78 s de escenas + 6 s de cortinilla = 84 s; 9:16; voz es-MX-JorgeNeural +7% / -2Hz; `approved_assets=[]`; `export.render_status=NOT_GENERATED`; cierre hablado exacto presente. Los ocho ambientes y los ocho bloques SFX están presentes. El estilo `atlas_antiguo` existe en catálogo, el `prompt_base` coincide literalmente y los ocho prompts empiezan con él. Hay una capa de mapa global con bounds válidos [-90,-180,90,180] y una capa de dato con fuente; no se inventan ubicaciones de minas.
- El QA narrativo existente es `FAIL/78`: seis checks true, `giro_cientifico_explicado=false`, flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`. La revisión quedó en un commit posterior al borrador: draft `07edb894b7b70bb1fc453e019299128643e98444` y QA `08c8a1df534dddb7dfb97aa9c5dbae825d046612`. No se repitió ni se reescribió la narración.
- Se corrigió únicamente metadato contradictorio: los campos que afirmaban `VERIFICADO_CROSSREF` ahora indican `PENDING_CROSSREF; URL_PRIMARIA_VERIFICADA`; la nota que decía que no existía QA se actualizó con el commit real; se retiró el flag obsoleto `REVISION_INDEPENDIENTE_AUSENTE` y se añadieron `PENDING_CROSSREF` y `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No se modificaron claims, narración ni el objeto `narrative_qa`.
- La fuente primaria es [Nature, Tai (2026)](https://www.nature.com/articles/s41598-026-81164-y), DOI `10.1038/s41598-026-81164-y`. La página editorial confirma el DOI y la fecha 28-nov-2026; Crossref/resolvedor directo no se pudo consultar en esta sesión. No se declara la compuerta DOI cerrada.
- `cola/estado/2026-12-02_mineria-pm25-regional.json`, `cola/entrada/2026-12-02_mineria-pm25-regional.json`, `cola/bloqueados/2026-12-02_mineria-pm25-regional.json` y `salidas/2026-12-02_mineria-pm25-regional/` devolvieron 404. Clasificación: `RECEPCION_GROK_NO_CONFIRMADA`, `NOT_DISPATCHABLE`; el selector solo acepta JSON plano en `cola/entrada/*.json`.
- `main/planes/2026-11-29_semana.md` mantiene Odín a las 07:00 del 2-dic con ID `Cgh3iGoZp4M`. `main/data/publicaciones.json` no contiene ese ID ni una entrada 2-dic; aun así el calendario main ocupa el mismo `fecha_objetivo + slot_local`. Clasificación: `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No se duplicó, canceló ni redispatchó nada.
- El validador estructural no se ejecutó sobre este storyboard. La inspección manual de campos no equivale a una ejecución de `validar_storyboard.py`; la compuerta estructural permanece pendiente. El último run Kuroshio `46526348748` fue SUCCESS sobre otro proyecto y ejecutó `python scripts/validar_storyboard.py ...` sin `--check-doi`; no verifica DOI ni este borrador.

### Relectura del backlog reciente y lote 5–7 nov
- Los ocho proyectos recientes (27-nov a 2-dic) se releen; los ocho `cola/estado/<id>.json` devuelven 404 y no hay entrada plana para ellos. No se infiere recepción por commits ni por Actions.
- Los 12 storyboards del lote 5–7 nov se releen: 85 escenas; los seis campos de progresión faltan en las 85 escenas (510 ausencias); los dos QA PASS existentes siguen sin superar estructura. Los 12 estados individuales devuelven 404: `RECEPCION_GROK_NO_CONFIRMADA`.
- Corrección de precisión sobre bloqueados: las seis copias planas de Rayo, Aguacate, Arena, Ranas, Nubes y Huesos **no son byte-identical** respecto de los storyboards actuales. La narración concatenada coincide en Rayo y Arena; difiere en Aguacate, Ranas, Nubes y Huesos. La afirmación anterior de “copias exactas” no queda sustentada y se rectifica aquí. No se modificó ni movió ninguna copia.
- Hielo caliente y Nubes pesan conservan procesamiento/publicación previa en main y siguen `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; los medios referenciados continúan sin verificación en el árbol. `historial_youtube.json` y `data/historial_youtube.json` siguen 404 en main.
- Issues #11 y #16 continúan OPEN. #11 corresponde a una auditoría independiente de un proyecto del 15-nov; #16 solicita envíos/resubidas externas de medios. No se enviaron mensajes, no se subieron ni republicaron medios y no se activó ningún workflow.


## Revalidación de cola, QA y CI — 2026-12-02 05:00 CDMX

### Lote 5–7 nov (12 IDs)
- Se releen los 12 `proyectos/<id>/storyboard.json` y sus 12 `cola/estado/<id>.json`; los 12 estados devuelven 404. Se conserva `RECEPCION_GROK_NO_CONFIRMADA` para cada ID.
- Los 12 storyboards suman 85 escenas. En las 85 faltan los seis campos de progresión exigidos (`dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue`, `new_information`): 510 ausencias. Los dos `narrative_qa` PASS heredados no superan esta compuerta estructural; los otros diez QA siguen FAIL. No se repitió QA ni se cambió narración.
- El inventario muestra seis copias bloqueadas con ID exacto (Rayo, Aguacate, Ranas, Arena, Huesos y Nubes) y una variante `2026-11-05_comida-palomitas-explotan`, que no se equipara automáticamente a `2026-11-05_comida-palomitas`. Se conserva la corrección previa: las copias exactas no son byte-identical; no se movió ni retiró ninguna.

### Backlog reciente (27 nov–2 dic, 8 IDs)
- Relectura de los ocho storyboards: QA existente PASS en PAV1 (90), registros intermareales (90), llantas/hielo/albedo (90), líquenes/gen de cereales (93) y elefantes huérfanos (88). QA existente FAIL en rapaces/clima (82), bosques/resiliencia (78) y minería/PM2.5 (78).
- Los ocho `cola/estado/<id>.json` devuelven 404 y no existe entrada plana ni carpeta anidada de esos IDs en `cola/entrada/`. Ninguno es DISPATCHABLE. No se infiere recepción por commits ni por Actions.
- Minería/PM2.5 conserva `estado=BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`, QA FAIL/78 y flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`. No necesitó corrección mecánica de estado. El slot 07:00 sigue en conflicto con Odín en main.
- El validador estructural no se ejecutó sobre estos 20 storyboards. El run Kuroshio #46526348748 fue SUCCESS sobre otro proyecto (18-nov) y ejecutó `validar_storyboard.py` sin `--check-doi`; no acredita estructura ni DOI de estos expedientes.

### Actions, Issues y PR
- Run #46861719029, `Trabajador de cola` en main: SUCCESS; log literal `sin trabajo en cola`. No fue un dispatch de Grok ni produjo recepción.
- PR #3 sigue OPEN/DRAFT y `mergeable_state=dirty`; sus checks CodeQL y Analyze (Python) están SUCCESS. No se fusionó.
- PR #15 sigue OPEN y dirty; `Semgrep OSS` SUCCESS con una alerta, pero el job `semgrep` termina con `Process completed with exit code 1`. No se modificó el PR.
- Issues #11 y #16 siguen OPEN. #11 conserva etiqueta `hecho` pero continúa abierto; #16 contiene acciones externas de medios. No se enviaron mensajes ni se subieron/republicaron medios.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` no se disparó. No se enviaron payloads, no se crearon estados Grok y no se inspeccionaron valores de secretos.

### Lectura de datos y límites
- `data/rotacion.json`: 39 registros, último 21-nov; `data/temas_del_dia.json`: última fecha 28-oct; `data/estilos_usados.json`: 32 registros, último proyecto 09-nov. Todos se mantuvieron en solo lectura.
- `main/planes/2026-11-29_semana.md` conserva Odín a las 07:00 del 02-dic; `main/data/publicaciones.json` no contiene una publicación del 02-dic ni el ID `Cgh3iGoZp4M`. La reserva del plan basta para mantener el conflicto de slot; no se duplica ni cancela.
- No se modificaron storyboards, narrative_qa, cola, bloqueados, estados, salidas, publicaciones, historial ni `data/*.json`. No se generaron medios ni se consumieron créditos.


## Trazabilidad de actualización — 2026-12-02 05:00 CDMX
- Radar actualizado y leído de vuelta: commit `ddd65b5dfd76706c5ae70b29bef26af80488d466`; blob `7ccbe9fd867e325bc528e5525dc4ef8b29dfa5b9`.
- Control actualizado y leído de vuelta: commit `1784b1f49a11570e0d6542cc78f9637d9e6f6556`; blob `24c519ee8be49378af9bb2d5fa4913772b2ff1ec`.
- Esta nota de trazabilidad se agrega al control; no cambia storyboards, QA, cola, datos ni decisiones editoriales.


## Revalidación y corrección de rotación — 2026-12-02 06:04 CDMX

### Inventario de ramas y datos

- Se releyeron los snapshots de rotación/publicación/estilos en ambas ramas. En `main`: `data/rotacion.json` = 39 registros (blob `1cb16c1cfad8b968e24221793047df27d83eb5e0`), `data/publicaciones.json` = 62 registros (blob `a822459849571a443196e6a5b5d4ee73d109b1cd`) y `data/estilos_usados.json` = 32 registros (blob `d5532a357e6b2c3b13e3a0b57701ce74513d900b`). En feature, los snapshots locales están atrasados: rotación = 27 registros (último 31-oct) y publicaciones = 22 registros (último 31-oct); estilos usados = 21 registros. `data/temas_del_dia.json` sigue con última fecha 28-oct.
- La cifra 39/32 del radar anterior corresponde a **main**, no a los snapshots locales de feature. No se modificó ningún `data/*.json`.
- Diagnóstico de código: `registro_editorial.registros()` leía solo los snapshots locales y los storyboards; `rotacion.historial()` y `rotar_estilo.usados()` consumían ese historial, por lo que podían omitir publicaciones/rotaciones/estilos de main y repetir una estructura, cama o estilo ya usado.
- Corrección en feature, sin escribir en main ni en datos: el registro incorpora en solo lectura `main:data/rotacion.json` y `main:data/publicaciones.json`, deduplica por `project_id` y conserva blob SHA de origen. El log `main:data/estilos_usados.json` se carga por separado y solo alimenta `rotar_estilo.usados()`; no se convierte en ocupación ni publicación. `rotacion.historial()` falla cerrada si faltan las dos fuentes de main; `rotar_estilo.usados()` falla cerrada si faltan esas fuentes o el log principal de estilos.
- Se añadieron pruebas para fusión de snapshots, precedencia de main, deduplicación, no escritura de JSON local y cierre seguro ante error de red. **Las pruebas se añadieron, pero no se ejecutó pytest en este run.** Actions #1494–#1497 de PR #3 terminaron SUCCESS en CodeQL; esos checks no equivalen a ejecutar la suite unitaria.
- Commits leídos de vuelta: `6eae7fe640cc4d61e5ae6a44627fdbb4a933f124` (registro), `8ba48a203f8b3da70591cd5e8facdd6f2fd0bddb` (rotación), `1c22b0b9db98c875993ffa0ced8d3ba2c3646b6b` (estilos), `b2f9e4540b4abcb0f15d3b189c01d642c0390935` (pruebas).
- El intento de actualización por árbol/commit devolvió `GithubGraphQLAPIError: Something went wrong while executing your query on 2026-12-02T12:17:53Z. Please include EAEF:2CC986:E62F8:2D7FB2:6B100C70 when reporting this issue.`; la referencia permaneció en `6fff7201082f14227224f85569be6bd5f06a0d57`. Se cambió a la API Contents `update_file`; los cuatro archivos se leyeron de vuelta con los blobs nuevos y commits anteriores. No se usó force ni se alteró main.

### Revalidación de fecha, horario y proyecto

- Nuevo commit de main `44972d7bbf60` (run 1493 SUCCESS) solo añade `pendientes/REPORTE_ORQUESTADOR.md`; no modifica el plan semanal, publicaciones ni el inventario del 02-dic. La fila `Mié 2` de `main:planes/2026-11-29_semana.md` conserva 00:30 Houdini, 07:00 Odín (`Cgh3iGoZp4M`), 12:00 vida imita cuántico y 18:00 Silencio corderos. `main:data/publicaciones.json` no contiene publicación del 02-dic ni ese ID.
- La política autoritativa de `main:data/horarios.json` fue actualizada el 23-nov: ventanas activas 06:30–07:30 y 16:30–18:00, con slot fijo 23:30. El selector trata el fin de ventana como exclusivo. La fila del plan incluye 00:30 y 12:00 fuera de esas ventanas y 18:00 justo en el límite excluido; se registra `DISCREPANCIA_PLAN_VS_POLITICA_HORARIA` sin corregir main ni reinterpretar esas reservas. Odín a las 07:00 sí cae en la ventana activa y mantiene `CONFLICTO_DE_SLOT_ENTRE_RAMAS` con minería/PM2.5 a las 07:00.
- Lectura de vuelta del storyboard de minería: 8 escenas, 188 palabras, 78 s de escenas + 6 s de cortinilla = 84 s; 9:16; `es-MX-JorgeNeural`, +7%, -2Hz; `approved_assets=[]`; `export.render_status=NOT_GENERATED`; `publicacion.status=PENDIENTE_DECISION_GROK`. El QA narrativo sigue FAIL/78, con `giro_cientifico_explicado=false` y flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`.
- `cola/entrada/` solo conserva `.gitkeep` y una carpeta heredada ajena al ID; `cola/estado/2026-12-02_mineria-pm25-regional.json` devuelve 404; no hay salida ni bloqueo de ese ID. Clasificación: `NOT_DISPATCHABLE` y `RECEPCION_GROK_NO_CONFIRMADA`. No se creó entrada ni estado Grok, no se movió el storyboard y no se disparó el workflow de Grok.

### Radar de respaldo y trazabilidad

- El radar complementario se actualizó con cuatro candidatos de Nature del 25-nov y sus páginas primarias/registros PubMed. El DOI coincide entre editor y PubMed, pero Crossref/resolvedor no se pudo consultar por DNS; quedan `PENDING_CROSSREF`, separados de los cinco candidatos principales cuya verificación Crossref previa sigue vigente.
- Los 11 endpoints efectivos (10 RSS científicos + Google Trends RSS México) fallaron en este entorno con `URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. Se usó búsqueda de respaldo en páginas editoriales y PubMed; no se fabricaron resultados de RSS.
- Radar actualizado y leído de vuelta: commit `bda32c33093cce037b849b3f40952ec58460a8e7`; blob `7efc74209718614dfd9f7c1efa6692c1ac24d72e`.
- No hay slot libre verificable: el 07:00 está en conflicto y las reservas de main se conservan para el cómputo diario. Los candidatos siguen sin selección; no se creó storyboard adicional ni se modificaron `data/*.json`, cola, estados, publicaciones, medios o programación.


### Corrección de separación entre historial y ocupación — 2026-12-02

Durante la revisión de las pruebas se detectó que incorporar `estilos_usados.json` al registro general también podría hacer que una mera selección de estilo contara como cápsula ocupada para el límite diario. Se separó antes del cierre:

- `registro_editorial.registros()` incorpora únicamente `main:data/rotacion.json` y `main:data/publicaciones.json` al historial usado por rotación/ocupación.
- `main:data/estilos_usados.json` se obtiene mediante `estilos_usados_principal()` y solo se mezcla dentro de `rotar_estilo.usados()`; no se convierte en una ocupación de slot ni en una publicación.
- `rotacion.historial()` falla cerrada si falta rotación/publicaciones de main. `rotar_estilo.usados()` falla cerrada si falta cualquiera de esas fuentes o el log principal de estilos.
- La prueba de integración comprueba que el registro de ocupación excluya un proyecto que solo aparece en el log de estilos, que el selector visual sí lo recuerde y que los tres JSON locales permanezcan intactos.
- Commits de esta corrección: `0f498abb0afec9777e3d09ddbe91fa5c5f8c5f49` (separación del log), `35f70ebd15508641c5bf188106281b30406312f2` (selector visual) y `c42ad7c08cc051f4fa0bde31085cee718725210b` (pruebas).
- La suite unitaria sigue **añadida pero no ejecutada**; no se atribuye PASS por CodeQL.


### Cierre de CI — 2026-12-02

- Actions de PR #3: CodeQL #1494–#1504 concluyeron SUCCESS, incluidos los commits de registro, selectores, pruebas y documentación. No se observó job de pytest; los tests unitarios añadidos siguen sin ejecución acreditada.
- No se ejecutó `scripts/validar_storyboard.py --check-doi`; CodeQL no acredita validación estructural del storyboard ni DOI/Crossref.
- No hubo ejecución del workflow `capcot-grok-dispatch.yml`, `workflow_dispatch`, cambio de `cola/entrada/` ni envío de payload. La actualización de scripts/documentos no cumple ni intenta cumplir la compuerta de promoción.
- La rama de trabajo conserva los cambios en feature; main no fue escrito por este operador.



## Revalidación incremental — 2026-12-02 08:03 CDMX

### Inventario de proyectos, QA y recepción

- Se releen los 12 IDs del lote 5–7-nov y los ocho storyboards del backlog 27-nov–2-dic. Los 20 archivos individuales cola/estado/<id>.json devuelven 404; se conserva para cada uno el estado exacto RECEPCION_GROK_NO_CONFIRMADA. No se infiere recepción por commits ni Actions.
- **Ocho recientes:** cinco narrative_qa PASS (PAV1 90, registros intermareales 90, llantas/hielo/albedo 90, líquenes 93 y elefantes 88) y tres FAIL (rapaces 82, bosques 78 y minería 78). Los 63/63 pares de escena tienen los seis campos de progresión; ambiente 63/63. SFX está presente en 47/63 escenas: faltan ocho escenas en PAV1 y ocho en líquenes. Los ocho conservan approved_assets vacío, render_status NOT_GENERATED y publicacion.status PENDIENTE_DECISION_GROK.
- **Lote histórico de 12 IDs:** dos narrative_qa PASS heredados y diez FAIL. En 85 escenas faltan los seis campos de progresión: 510 ausencias; SFX aparece en 10/85 escenas y falta en 75; ambiente está en 85/85. Los dos PASS no habilitan promoción porque la estructura por escena sigue incompleta. No se repitió QA ni se reescribieron narraciones o claims.
- Las seis copias bloqueadas exactas y la variante de nombre ya registradas permanecen intactas; no se movió, retiró ni equiparó ninguna copia. Ninguno de los 20 storyboards tiene una entrada nueva plana en cola/entrada ni un estado Grok confirmado. Clasificación: NOT_DISPATCHABLE.

### Revisión de profundidad, selector y producción preexistente en main

- scripts/procesar_cola.py admite tanto cola/entrada/<id>.json como cola/entrada/<id>/storyboard.json; procesa únicamente la fecha indicada y no consume automáticamente colas históricas.
- .github/workflows/capcot-grok-dispatch.yml tiene un selector distinto: el trigger push escucha cola/entrada/*.json y el selector de workflow_dispatch usa find -maxdepth 1. Por tanto, una carpeta anidada no es DISPATCHABLE para ese workflow, aunque procesar_cola.py pueda reconocerla.
- En main, el proyecto 2026-12-01_biopykrete-super-hielo conserva programacion.json con publish_at=2026-12-01T23:15:00Z y estado programado_paquete_listo_falta_montar. La copia en cola/entrada/<id>/ contiene fuentes.md y storyboard.json; no es una entrada plana.
- El storyboard referencia frames/scene_001.jpg a frames/scene_007.jpg, pero proyectos/<id>/frames/ devuelve 404. Se registra MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. salidas/<id>/ y cola/bloqueados/<id>/ también devuelven 404; historial_youtube.json y data/historial_youtube.json devuelven 404. No se encontró video_id/publicación del 01-dic en el snapshot de publicaciones.
- La presencia de publish_at y del registro de programación obliga a marcar PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. No se duplica, cancela, monta ni reprograma.
- Run main #46861719029, Trabajador de cola: SUCCESS; su log informa literalmente “sin trabajo en cola”. La fecha de la carpeta anidada es 01-dic y el trabajador no consume automáticamente fechas anteriores. No hubo recepción Grok ni salida acreditada.
- La fila Mié 2 de main/planes/2026-11-29_semana.md conserva 00:30 Houdini, 07:00 Odín, 12:00 vida imita cuántico y 18:00 Silencio corderos. main/data/horarios.json mantiene ventanas 06:30–07:30 y 16:30–18:00 con fin exclusivo, más el slot fijo 23:30. Se conserva DISCREPANCIA_PLAN_VS_POLITICA_HORARIA para las reservas fuera de ventana y CONFLICTO_DE_SLOT_ENTRE_RAMAS para minería/PM2.5 a las 07:00.
- El límite diario queda en 5/5 según las reservas existentes: cuatro entradas del plan main y el borrador de minería en feature. No se asigna otro slot el 02-dic.

### Actions, CI y límites de validación

- Run main #46872987018, Orquestador: SUCCESS. El commit posterior main 44972d7bbf60 modifica únicamente tools/orquestador/reporte.md; no cambia horarios, publicaciones, proyectos ni cola.
- PR #3 sigue OPEN/DRAFT y dirty. CodeQL y Analyze (Python) están SUCCESS; no se observó ejecución de pytest. No hubo run nuevo de capcot-grok-dispatch.yml ni workflow_dispatch.
- El validador real scripts/validar_storyboard.py --check-doi **no se ejecutó**. El intento de clonación local terminó con el error literal: fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com. La lectura manual de los 20 JSON no se presenta como PASS del validador ni como verificación estructural automatizada.
- El radar de respaldo recibió una actualización de fuentes y tres candidatos adicionales no seleccionados. Radar: actualización inicial 6c5cd6d00ee58ad1e08d3849d7b25eabdcf849d9; corrección de cifras y alcance de TIR/músculos  afc98e261b77645a011131c9d7cddf99708aea3d; blob leído de vuelta 905c2c958fb662936be058d274095717414920ba.
- No se leyeron valores de secretos; no se crearon estados Grok, no se enviaron payloads, no se dispararon workflows, no se modificó main, ningún data/*.json, storyboard, narrative_qa, cola, bloqueados, salida, publicación, historial ni programación. No se generaron medios ni se consumieron créditos.



## Verificación posterior de CI — 2026-12-02 08:26 CDMX

- HEAD de feature/capcot-video-discovery-continuity: fbbdf16fc65547a08a651a175c03dbe7dd290602.
- Check runs de ese SHA exacto: CodeQL, Analyze (actions) y Analyze (python) concluyeron SUCCESS entre 14:25:52Z y 14:26:38Z. No hay check run de pytest; el estado combinado permanece pending sin status contexts.
- PR #3 continúa OPEN/DRAFT y mergeable=false. La última ejecución de la validación Kuroshio en la rama sigue siendo #46526348748 (30-nov); no hay ejecución nueva de capcot-grok-dispatch.yml ni workflow_dispatch.
- Estos checks no ejecutan scripts/validar_storyboard.py --check-doi ni acreditan QA narrativo o audiovisual. La limitación de validación documentada arriba permanece.


## Revalidación adicional del operador — 2026-12-02 08:31 CDMX

### Recuento y bloqueados

- Se releyeron los ocho storyboards recientes y los doce del lote 5–7 nov. El backlog reciente conserva 5 PASS y 3 FAIL; sus 63 escenas tienen SFX no vacío en 63/63, ambiente en 63/63 y los seis campos de progresión presentes en 378/378. No hubo cambios narrativos ni se repitió ningún PASS.
- El lote 5–7 nov conserva 2 PASS y 10 FAIL; 85 escenas, SFX no vacío en 10/85, ambiente en 85/85 y 0/510 campos de progresión. No se modifica narrative_qa ni se reescribe narración.
- Los seis bloqueados que comparten ID con proyectos actuales no son copias idénticas por contenido: se comparó el blob SHA de cada par y los seis difieren. Tres son storyboard.json anidados (Aguacate, Ranas, Huesos) y tres son JSON planos (Rayo, Arena, Nubes). Se conservan intactos; no se sustituyen ni se eliminan.
- Los 20 estados individuales consultados continúan devolviendo 404: RECEPCION_GROK_NO_CONFIRMADA. El árbol de feature no contiene archivos bajo cola/estado/.

### Entrada histórica del robot orbital: producción preexistente

- La única entrada de cola en feature sigue anidada: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`. El selector del workflow escucha solo `cola/entrada/*.json` a profundidad 1; esta carpeta no es DISPATCHABLE.
- La misma identidad de proyecto existe en main con un paquete completo en cola/entrada: `capsula.mp4`, nueve frames, storyboard, QA, programación y metadatos. `programacion.json` fija 2026-11-21 19:00 CDMX / 2026-11-22T01:00:00Z, con YouTube ID ZG4iQgmWrLI y TikTok/Facebook programados. La publicación de main conserva el mismo publishAt.
- `ESTADO_EJECUCION.md` de main afirma que no había medios ni programación; contradice los archivos actuales del paquete y se considera registro obsoleto, no autoridad sobre el contenido del árbol.
- El marcador de `handoffs/grok_inbox` en main tiene `status=pending`; no acredita recepción de Grok. El estado individual `cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` devuelve 404. La copia de storyboard en feature y la de main tienen blob SHA distintos.
- Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR y RECEPCION_GROK_NO_CONFIRMADA. No se afirma CONFLICTO_DE_SLOT_ENTRE_RAMAS porque la copia feature no expone fecha_objetivo/slot_local en la raíz; sí se evita cualquier redispatch por la programación y producción ya registradas.

### Radar, CI y límites de verificación

- El radar vigente se leyó de vuelta en blob `905c2c958fb662936be058d274095717414920ba`: los cinco candidatos priorizados tienen Crossref `status=ok`; tres candidatos adicionales también tienen verificación Crossref; cuatro candidatos complementarios siguen PENDING_CROSSREF. Ninguno está seleccionado ni asignado a slot. Esto corrige la frase anterior del control que dejaba pendientes los cinco DOI priorizados.
- El lector web no pudo abrir los endpoints RSS, Google Trends RSS ni Crossref API: error literal `URL ... is not accessible via this tool`. Es una limitación de esta vía de lectura, no evidencia de caída de los feeds. No se añadió candidato a partir de ese error; se conserva el radar y sus respaldos oficiales.
- HEAD de feature observado: `b291ef8cff932f21d7fb01115e8c0b8b20f44e15`. PR #3 continúa OPEN/DRAFT y mergeable=false. CodeQL, Analyze (actions) y Analyze (python) del SHA actual concluyeron SUCCESS. No hubo pytest ni ejecución de `validar_storyboard.py --check-doi`; esos checks no acreditan DOI, QA narrativo ni dispatch.
- Se releen los logs de main: Gitleaks sigue FAILURE con tres hallazgos `generic-api-key` redactados en rutas históricas; Semgrep sigue FAILURE con 40 hallazgos bloqueantes sobre 1,593 archivos y 361 reglas. No se copiaron valores, no se modificó main y no se intentó remediar fuera de rama.
- Issue #18 de `agente-cero-costo` permanece OPEN y documenta que el marcador del robot era `pending`; es un bus adicional de solo lectura. Su mención de GROK_WEBHOOK_URL ausente corresponde a noviembre y no se toma como estado actual. El conector GitHub no expone el listado de Actions secrets, por lo que no se afirma que GROK_WEBHOOK_URL ni GROK_WEBHOOK_TOKEN falten; no se leyeron valores.
- No se disparó capcot-grok-dispatch ni workflow_dispatch, no se envió payload, no se modificó main, data/*.json, cola, bloqueados, estados Grok, storyboards, publicaciones, programación ni medios.


## Revisión de producción heredada y riesgo de IDs — 2026-12-02 08:44 CDMX

Se releyeron los ocho `ESTADO_EJECUCION.md` existentes en el árbol (30-oct; 1, 2, 10 y 18-nov). No se encontró un estado literal `PREPARADO` que deba corregirse en esos expedientes. Los ocho proyectos recientes y los doce del lote 5–7 nov no tienen `ESTADO_EJECUCION.md` propio. Los FAIL y los estados `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION` se conservan; no se alteraron.

- `2026-10-30_arqueas-origen-eucariotas`, `2026-11-01_llorar-cebolla-quimica`, `2026-11-01_pulpo-tres-corazones`, `2026-11-02_camaron-mantis` y `2026-11-02_comida-pan-duro` tienen `salidas/<id>/publicacion.json` con YouTube IDs y publishAt históricos, además de estados TikTok/Facebook programados. Clasificación: PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR.
- Los arrays `historial_youtube` están embebidos en esos `publicacion.json`; no existe un archivo independiente `historial_youtube.json` en feature ni en main. Los snapshots conservan diez IDs anteriores como `SIGUE PROGRAMADO`: `i2l4BkMvHp0`, `9XflXdWDM0A`, `Fh4KkcZr3e8`, `0WAcVgODwd8`, `3B1ckNUahS8`, `pxX0eGK3r98`, `tmxMkxA6nOw`, `d-tYvAM8hGE`, `TbZRvpiDjdk` y `sHjf4QF9QiM`. Son estados registrados al 31-oct/2-nov, no una consulta actual de YouTube Studio. Riesgo de duplicado no resuelto; no se afirma que sigan activos hoy ni que hayan sido cancelados. No se borró ni canceló nada.
- Los cinco directorios `salidas/` contienen metadatos, QA y registros de publicación, pero no contienen los MP4/frames referenciados por `capsula_v4.mp4`. Clasificación para esos medios: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. Los `qa.json` son QA audiovisual y no sustituyen narrative_qa.
- En arqueas, el estado de ejecución dice que no hubo MP4/QA oficial/publicación, pero `publicacion.json` registra un YouTube upload privado con ID `bICGA3kIBcU`, publishAt 2026-11-02T01:00:00Z y dos IDs previos aún marcados como programados; la discrepancia se conserva sin inferir estado actual.
- Cebolla y pulpo mantienen narrative_qa FAIL (79 y 72); camarón tiene PASS narrativo pero estructura FAIL y producción previa; pan duro tiene FAIL 84 con bandera crítica y estructura FAIL. Ninguno se promueve ni redispatcha.
- ADN sincroniza flujo (10-nov) mantiene PASS narrativo 91, pero el resolvedor DOI sigue pendiente y no hay cola/estado. Campos hidrotermales (18-nov) mantiene FAIL 68. Kuroshio (18-nov) mantiene PASS 90 y CI estructural histórico exitoso sin `--check-doi`, pero DOI/Crossref sigue pendiente y no hay recepción Grok. No se promueve ninguno.
- No se encontró una fuente actual de YouTube Studio ni un historial canónico independiente para resolver los diez IDs anteriores. La acción mínima segura sigue siendo verificación humana en Studio; no se desprograma, elimina ni reemplaza desde este operador.


## Compuerta narrativa adicional — 2026-12-02 08:49 CDMX

- Se verificó `2026-11-15_dato-quasar-pareja-cosmic-dawn`: `narrative_qa.status=FAIL`, score 0, `reviewer_role=auditor_no_independiente`, siete checks false y flags `REVISION_INDEPENDIENTE_AUSENTE` + `REVISION_EN_FRIO_NO_ACREDITADA`. No se repitió la revisión ni se cambió narración.
- Issue #11 conserva etiqueta `hecho`, pero el storyboard sigue FAIL. PR #12 está CLOSED sin merge; PR #13 sigue OPEN y solo añade `AUDITORIA.md`. El informe de esa rama no demuestra lectura ciega de la narración concatenada con título, resumen, arco, notas y narrative_contract ocultos. La etiqueta y el informe no sustituyen un PASS válido.
- No existe un revisor independiente conectado en este run. El proyecto no se promueve; se conserva FAIL hasta una pasada independiente que cumpla el contrato.

## Revalidación de inventario y fuente PM2.5 — 2026-12-02 09:01 CDMX

- Se relevaron tres elementos bloqueados adicionales, distintos de los doce IDs obligatorios: `2026-11-07_extra-nubes-pesan` (`MATERIAL_DE_ORIGEN_NO_ES_PROYECTO`), `2026-11-07_inter-mpemba-mito` (`BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`) y `2026-11-07_dato-clavo-te-cocina` (`BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`, con publicación histórica). No se equiparan con otros proyectos por similitud de título ni se mueven. Clavo conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- El borrador `2026-12-02_mineria-pm25-regional` tiene `sources[0].verification_status=VERIFIED_DOI_RESOLVER; CROSSREF_API_NOT_CHECKED; URL_PRIMARIA_VERIFICADA`. El endpoint directo de Crossref REST devolvió exactamente `URL https://api.crossref.org/works/10.1038/s41598-026-81164-y is not accessible via this tool`; en cambio, `https://doi.org/10.1038/s41598-026-81164-y` resolvió a la versión PDF de Scientific Reports y confirmó título, autor, aceptación 13-nov-2026, publicación 28-nov-2026 y DOI. La actualización mecánica del campo se guardó en `proyectos/2026-12-02_mineria-pm25-regional/storyboard.json`, commit `db0d259289b1cb668bc0e44e2175274bd42f0ce6`, y se releyó. Se verifica el resolvedor, no se afirma consulta Crossref exitosa. Esta fuente no debe confundirse con los cinco DOI verificados del radar.
- Evidencia científica para una futura revisión del redactor, sin reescritura durante esta auditoría: el artículo usa pérdida de bosque como proxy del inicio minero y un diseño de diferencias-en-diferencias escalonado; el descenso de PM₂.₅ se acompaña de caídas en luz nocturna y población. El 4.4% corresponde al anillo de 50–100 km tras diez años; los autores reconocen que las emisiones locales pueden aumentar PM₂.₅ cerca de la mina, pero otros canales regionales dominan el efecto estimado. Esta distinción da contexto al flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`.
- Revisión de estilo en los borradores de feature: `2026-11-27_dato-registros-intermareales-1950s` y `2026-12-02_mineria-pm25-regional` usan `atlas_antiguo`, con cinco días de separación. Se registra `DUPLICADO_ESTILO_EN_BORRADOR`; no se reescribe el storyboard ni se altera la rotación. La reserva de main a las 07:00 y el QA FAIL/78 ya impiden promoción.
- El mapa de minería es global y declara bounds válidos `[-90,-180,90,180]`; el artículo no publica coordenadas individuales de minas y el storyboard prohíbe inventarlas. No se añaden pines ni ubicaciones no respaldadas.
- No se modificaron `data/*.json`, storyboards, narrative_qa, cola, estados Grok, bloqueados, salidas, publicaciones, programación, main ni medios.


## Revalidación adicional del backlog interdiario — 2026-12-02 10:03 CDMX

### Once proyectos de 20–23 nov que no estaban en el recuento anterior

Se leyeron de nuevo sus `storyboard.json` y estados individuales. Los once continúan en `proyectos/`, fuera de la cola raíz:

| Proyecto | Slot | QA existente |
|---|---:|---:|
| `2026-11-20_dato-dia-atlantico-humedad-sapropeles` | 23:30 | PASS 91 |
| `2026-11-20_dato-marea-cerebral-en-sueno` | 17:00 | FAIL 82 |
| `2026-11-21_fentale-metano-sin-erupcion` | 23:30 | PASS 90 |
| `2026-11-21_homo-erectus-selva-tropical` | 07:00 | FAIL 83 |
| `2026-11-21_pulsar-gamma-reticulo` | 17:00 | FAIL 83 |
| `2026-11-22_bao-estrella-fusion-andromeda` | 13:30 | FAIL 84 |
| `2026-11-22_genes-estatura-etapas` | 23:30 | FAIL 72 |
| `2026-11-22_voyager-1-un-dia-luz` | 07:00 | FAIL 83 |
| `2026-11-22_yubarta-genoma-soplo` | 17:00 | PASS 90 |
| `2026-11-23_supersequias-722-eventos` | 23:30 | FAIL 82 |
| `2026-11-23_tropical-biodiversity-turnover` | 13:30 | FAIL 82 |

Los once tienen ocho escenas, 171–229 palabras, SFX y ambiente no vacíos en 8/8 y los seis campos de progresión presentes en 48/48. No se repitió QA ni se cambió narración. Los slots de noviembre ya vencieron; no se reasignaron fechas ni horas.

### Conflictos y disponibilidad de slots

Se verificó main en solo lectura contra `programacion.json`, `data/publicaciones.json` y el plan semanal:

- `2026-11-21_fentale-metano-sin-erupcion` 23:30 ↔ `2026-11-21_colon-no-llamo-america` 23:30.
- `2026-11-21_homo-erectus-selva-tropical` 07:00 ↔ `2026-11-21_tejon-se-burlo-zoologico` 07:00.
- `2026-11-22_voyager-1-un-dia-luz` 07:00 ↔ `2026-11-22_salem-no-quemaron-brujas` 07:00.
- `2026-11-22_bao-estrella-fusion-andromeda` 13:30 ↔ `2026-11-22_pulsar-criptografia` 13:30. El registro de main reserva ese slot, aunque no acredita medios listos; además 13:30 está fuera de las ventanas activas actuales.
- `2026-11-23_supersequias-722-eventos` 23:30 ↔ `2026-11-23_oso-wojtek` 23:30.
- `2026-12-01_elefantes-huerfanos-integracion-social` 07:00 ↔ Odiseo 07:00 en el plan de main.
- `2026-12-02_mineria-pm25-regional` 07:00 ↔ Odín 07:00 en el plan de main.

También hay ocupación de la misma ventana, pero no del mismo `slot_local`: Liquen 17:00 frente a Silicio 17:15 (30-nov), y Bosques 17:00 frente a BioPykrete 17:15 (01-dic). No se etiquetan como conflicto exacto; la ventana 16:30–18:00 no queda libre para promoverlos. Tropical biodiversity y BAO usan 13:30, fuera de las ventanas activas actuales.

### Consolidado de auditoría de proyectos

- Total auditado: **31 storyboards** — 11 del 20–23 nov, 8 del 27-nov al 02-dic y los 12 IDs del lote 5–7 nov.
- QA ya existente: **10 PASS / 21 FAIL** (3/8 en el grupo 20–23 nov; 5/3 en el grupo reciente; 2/10 en el lote 5–7 nov). No se repitió ningún PASS válido ni se creó un QA nuevo.
- En los doce IDs del 5–7 nov: 85 escenas, SFX no vacío en 10/85 y los seis campos de progresión ausentes en 85/85. Sus dos PASS narrativos no superan la compuerta estructural.
- Los 31 archivos `cola/estado/<project_id>.json` devolvieron 404: **RECEPCION_GROK_NO_CONFIRMADA** en todos. Los 31 siguen en `proyectos/`, no en `cola/entrada/<id>.json`: **NOT_DISPATCHABLE**.
- La cola raíz no tiene JSON dispatchable. La única carpeta anidada sigue siendo el robot orbital del 09-nov; su copia feature no contiene `capsula.mp4` ni `portada.jpg`, pero ambos binarios sí están verificados en `main/cola/entrada/<id>/`, por lo que la clasificación correcta es **MEDIOS_VERIFICADOS_EN_MAIN_COLA_ENTRADA; NO_PRESENTES_EN_FEATURE**. En main existe programación y YouTube ID `ZG4iQgmWrLI` con `publishAt` pasado. `data/vistas_historico.json` registra 11, 25, 31 y 32 vistas en snapshots del 22, 23, 24 y 28-nov, respectivamente: la publicación histórica sí tuvo alcance público. El estado público actual sigue sin verificar (`DisabledError` en el fetch directo; `metadata.json` aún indica `private` y `programacion.json` sigue `programado`). Se conserva **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. Su estado Grok individual sigue 404.
- `cola/bloqueados/` conserva 47 entradas históricas; no se movió ni eliminó ninguna. `salidas/` no contiene salidas para estos 31 proyectos. Doce carpetas de estacionamiento sin `fecha_objetivo`/`slot_local` permanecen sin asignación y no son elegibles para promoción.

### Revisión de código, fuentes y registros

- **Rectificación:** una nota anterior afirmaba que `scripts/registro_editorial.py` no recorría `cola/bloqueados/` ni `handoffs/grok_inbox/`. La lectura del código actual contradice esa afirmación: `_storyboard_paths()` recorre `proyectos/`, `cola/entrada/`, `cola/bloqueados/`, `cola/` y `salidas/`; `handoffs_grok_inbox()` lee los marcadores por separado y no los trata como recibos. La nota anterior queda supersedida.
- `scripts/rotacion.py` usa el calendario de main y el límite diario; los JSON de datos siguen en solo lectura. En feature, `rotacion.json` llega hasta 31-oct y `temas_del_dia.json` hasta 28-oct; `horarios.json` conserva actualización 09-nov. No se modificaron.
- El validador estructural real no se pudo ejecutar localmente: `git clone` falló por resolución de `github.com` (`Could not resolve host`). La revisión manual de los 31 archivos no se presenta como ejecución de `scripts/validar_storyboard.py`. Ese validador tampoco exige SFX/ambiente no vacíos ni comprueba por sí solo el conflicto de slot contra main; la selección de slot queda en `rotacion.py`. No se promueve ningún proyecto.
- El árbol no contiene un archivo independiente `historial_youtube.json`; el cierre diario más reciente disponible es 28-nov. En `data/publicaciones.json` hay 62 registros, 53 con `publishAt_utc`; 21 conservan marcas de programación/private→public pese a tener `publishAt` pasado. Cinco aperturas de Shorts de muestra devolvieron `Internal Error ()`; no se pudo comprobar el estado actual en YouTube Studio. Se conserva el riesgo como **PENDIENTE_VERIFICACION_PLATAFORMA**; no se cancela ni modifica nada.
- Los runs de Kuroshio y CodeQL ya leídos permanecen SUCCESS. No se disparó `capcot-grok-dispatch` ni `workflow_dispatch`, no se enviaron payloads y no se leyeron valores de secretos.

No se modificaron `data/*.json`, storyboards, `narrative_qa`, cola, estados Grok, bloqueados, salidas, publicaciones, programación, main ni medios. No hubo promoción ni producción.


## Revalidación estructural complementaria — 2026-12-02, 10:30 CDMX

Lectura estática de los ocho storyboards recientes (27-nov a 02-dic), sin repetir narrative_qa: se mantienen 5 PASS y 3 FAIL. Los ocho conservan 7–9 escenas, 170–235 palabras, 84 s totales con cortinilla de 6 s, voz es-MX-JorgeNeural +7% / -2Hz, 9:16, capas mapa y dato/gráfico, prompt_base del catálogo, approved_assets=[] y export NOT_GENERATED; no se encontraron rutas ni nombres de medios declarados.

Hallazgo nuevo: `2026-11-27_dato-pav1-bacteriofago` y `2026-11-30_liquen-gen-cereales` tienen `sfx=[]` en sus ocho escenas cada uno. El contrato exige ambiente y SFX por escena. El validador actual solo comprueba que exista la clave `sfx`, no que la lista contenga un efecto; por tanto, su salida estructural no detectaría esta omisión. Sus narrative_qa PASS permanecen registrados, pero no se consideran estructuralmente aptos para promoción hasta completar la decisión editorial de SFX. No se inventaron ni añadieron efectos.

Los otros seis storyboards no presentan esa omisión; tres de ellos conservan narrative_qa FAIL (rapaces, bosques y minería/PM2.5), por lo que tampoco son promovibles. Los ocho archivos `cola/estado/<project_id>.json` consultados devolvieron 404: `RECEPCION_GROK_NO_CONFIRMADA`. No se creó cola, no se modificaron storyboards ni `data/*.json`, no se disparó ningún workflow y no se generaron medios.


## Revalidación del operador — 2026-12-02 12:27 CDMX

### Estado remoto, CI e inventario

- HEAD de `feature/capcot-video-discovery-continuity`: `bc4107fd30b4a1916742430026011ac601a3e7e1`, commit de documentación del 2-dic 10:48 CDMX. En ese SHA, `Analyze (python)` y `Analyze (actions)` terminaron SUCCESS; `CodeQL` seguía QUEUED al consultar. No se disparó workflow.
- `proyectos/` contiene 111 carpetas; el tramo reciente conserva los ocho IDs 27-nov a 2-dic y el backlog 20–23 nov conserva once. Los doce IDs del lote 5–7 nov siguen en el inventario de auditoría. No apareció un storyboard posterior a `2026-12-02_mineria-pm25-regional`.
- `cola/entrada/` conserva solo `.gitkeep` en raíz y el paquete anidado `2026-11-09_dato-robot-ensambla-orbita/`; no hay JSON plano de los 31 proyectos auditados. `cola/bloqueados/` conserva 47 entradas. `salidas/` lista 59 carpetas históricas; no aparece salida para los 31 IDs recientes/backlog.
- `cola/estado/` devuelve HTTP 404. Para los 31 storyboards auditados la recepción queda exactamente `RECEPCION_GROK_NO_CONFIRMADA`; no se creó ni modificó ningún estado.

### Comprobación estructural manual de los ocho storyboards recientes

Se leyeron de nuevo los ocho JSON sin alterar narraciones ni QA. Todos conservan 9:16, voz `es-MX-JorgeNeural` a `+7%` y `-2Hz`, 7–8 escenas, 84 s totales (78 s de escenas + 6 s de cortinilla), 173–229 palabras, `prompt_base` coincidente literalmente con el catálogo de 50 estilos, ambiente y SFX en todas las escenas, `approved_assets=[]`, `export.render_status=NOT_GENERATED` y ningún campo de ruta/nombre de medio.

- PASS ya registrado: PAV1 (90), registros intermareales (90), llantas/albedo (90), líquenes/cereales (93), elefantes (88).
- FAIL ya registrado: rapaces/clima (82), diversidad/resiliencia de bosques (78), minería/PM2.5 (78). No se repitió QA PASS ni se modificó `narrative_qa`.
- `2026-12-02_mineria-pm25-regional`: FAIL/78, flag `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`; el storyboard declara `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. Su fuente tiene `VERIFIED_DOI_RESOLVER; CROSSREF_API_NOT_CHECKED; URL_PRIMARIA_VERIFICADA`. No pasa la compuerta DOI/Crossref.

Esta comprobación fue manual sobre los JSON; **no equivale a ejecutar el validador estructural real**. Se intentó obtener el script desde `raw.githubusercontent.com` para ejecutarlo localmente; el intento alternativo devolvió literalmente `curl: (6) Could not resolve host: raw.githubusercontent.com`. El lector web también devolvió `Internal Error ()` y URL no accesible. CI de Python/Actions no acredita `--check-doi`.

### Slot, producción previa y dispatch

- `scripts/rotacion.py` fija `MAX_POR_DIA=5`. El control de la parrilla de main para 2-dic ya marca 5/5. El storyboard de minería ocupa 07:00 en feature, mientras main reserva 07:00 para Odín: `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No se promovió ni se creó una entrada.
- El paquete heredado del 9-nov está anidado, no es JSON plano para el selector actual: `NOT_DISPATCHABLE_POR_SELECTOR`. En main se releyeron el MP4, portada, nueve frames, `programacion.json` y `data/publicaciones.json`; siguen documentados YouTube ID `ZG4iQgmWrLI`, `publishAt=2026-11-22T01:00:00Z` y programación TikTok/Facebook. Es producción preexistente: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No se canceló ni redispatchó.
- Los proyectos que siguen solo en `proyectos/` son `NOT_DISPATCHABLE` por ruta: no tienen copia en `cola/entrada/`. La ausencia de estado Grok no se interpreta como recepción.

### Issues y acciones pendientes

- Issue #11 (auditoría narrativa independiente de cuásares) continúa abierto; Issue #16 (paquete de publicaciones y resubidas) continúa abierto. No se enviaron mensajes externos ni se ejecutaron tareas de publicación/resubida.
- No se creó storyboard adicional, no se modificó `data/*.json`, no se tocó main, no se generaron medios y no se consumieron créditos.


## Corrección de evidencia — SFX por escena — 2026-12-02 12:37 CDMX

La nota de las 10:30 que clasificó `sfx=[]` para PAV1 y líquenes no se sostiene frente a la lectura de vuelta de los blobs actuales. En los ocho storyboards recientes, todas las escenas tienen `sfx` no vacío; en PAV1 y líquenes el valor es una cadena descriptiva, no una lista vacía. También todas las escenas conservan `ambiente` no vacío.

- PAV1: storyboard blob `987cffe804c63e2fd7143cfb91478a80c31a8ed1`; ocho escenas con SFX no vacío.
- Líquenes/cereales: storyboard blob `ad6d34a1aab42a32b5c8c476b1c0b9130e5d0562`; ocho escenas con SFX no vacío.
- La consulta de historial por ruta muestra que las últimas modificaciones de esos dos storyboards fueron 28-nov 10:26Z y 29-nov 06:17Z, respectivamente; no hay commit de storyboard posterior que explique un cambio después de la nota de 10:30.

Por tanto, el hallazgo `SFX_VACIO` añadido a las 10:30 queda **SUPERSEDIDO_POR_LECTURA_DE_VUELTA**. No se modificó ningún storyboard. La limitación del validador se conserva: comprobar la presencia de la clave `sfx` no equivale a comprobar que su valor sea no vacío; esta pasada manual sí comprobó el valor.


## Aclaración de CI — 2026-12-02 12:39 CDMX

Los jobs `Analyze (python)` y `Analyze (actions)` del run 46928920898 son los dos jobs de CodeQL: sus pasos fueron checkout, inicialización de CodeQL y análisis estático. Los logs no muestran ejecución de pytest ni de `validar_storyboard.py` con `--check-doi`. Su SUCCESS no equivale a pruebas de contrato, validación estructural ni verificación DOI.

Tras los commits documentales de esta pasada, el HEAD es `0aef80ec875d2818de402c030d19bc1b3b5e931a`; sus dos jobs Analyze estaban QUEUED al consultar. No se disparó ningún workflow manual ni de dispatch.


## Revisión de historial YouTube y programación heredada — 2026-12-02 12:43 CDMX

- La búsqueda de código exacta `historial_youtube` devolvió 0 resultados en el repositorio. La búsqueda de `historial` + `youtube` encontró solo `data/horarios.json` y el handoff histórico de `salidas/_ops`; `horarios.json` contiene `historial_ajustes`, no un historial de publicaciones por video.
- La entrada de `main/data/publicaciones.json` para `2026-11-09_dato-robot-ensambla-orbita` conserva YouTube ID `ZG4iQgmWrLI`, fecha/slot 21-nov 19:00 CDMX y `publishAt_utc=2026-11-22T01:00:00Z`. TikTok y Facebook siguen rotulados `programado`, con hora 21-nov 19:00 CDMX, pero sin IDs públicos de esas plataformas.
- La fecha de programación ya pasó; el registro confirma ID de YouTube y programación histórica, pero no prueba por sí solo la visibilidad actual. La URL pública de Shorts se intentó abrir y devolvió literalmente `Internal Error ()`; mensaje: `URL https://www.youtube.com/shorts/ZG4iQgmWrLI is not accessible via this tool`.
- Clasificación conservadora: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; riesgo residual de estado TikTok/Facebook heredado no confirmado. No se canceló, reprogramó ni duplicó nada. Se requiere una lectura autorizada de Studio/Analytics para confirmar el estado actual.

 
## Revisión complementaria — 2026-12-02, 15:24 CDMX

Corte de solo lectura de GitHub sobre `feature/capcot-video-discovery-continuity`. HEAD de entrada: `427874c9bae5dd83a2cff37c4d746753b8a196b6`; HEAD después de las restauraciones de exclusiones y antes de actualizar este control: `70c18e10963c56a9750348e3112a305e289fc7f0`. `main` observado: `fea6a16723f9427deb932644d7e6a6da3ce712f7`. El radar del día existe en `docs/briefs/2026-12-02_RADAR_CAPCOT.md`; este control ya existía y se amplía aquí.

### Inventario completo de proyectos y cola

- `proyectos/`: **111 carpetas**, **98 archivos directos `<project_id>/storyboard.json`**, **13 carpetas sin ese storyboard**. No se asumió un solo borrador del día.
- Storyboards anidados por debajo de `proyectos/<id>/storyboard.json`: **0**.
- `salidas/`: **59 carpetas**.
- `cola/bloqueados/`: **47 IDs**.
- `cola/entrada/`: **1 archivos JSON**; no hay JSON plano en la raíz. Única entrada: `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json`. No existe entrada de `2026-12-02`, ni plana ni anidada.
- `handoffs/grok_inbox/`: **1 marker(s)**: `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json`.
- No existe un archivo `historial_youtube.json` en el árbol. Sí existen múltiples `programacion.json` individuales; sus estados históricos se conservan y no se borran.

Inventario íntegro de los 98 archivos de storyboard (el listado es de rutas, no atribuye autoría ni recepción):
- **2026-10-24** (4)
  - `2026-10-24_abejas-bullying`
  - `2026-10-24_ideonella-pet`
  - `2026-10-24_osedax-comehuesos`
  - `2026-10-24_serpientes-que-ruedan`
- **2026-10-25** (4)
  - `2026-10-25_ave-jurasica-sin-vuelo`
  - `2026-10-25_corales-contacto`
  - `2026-10-25_reina-olor`
  - `2026-10-25_sueno-electricidad-qom`
- **2026-10-26** (6)
  - `2026-10-26_baffin-bay-ice-shelf`
  - `2026-10-26_catrina-posada-monerismo`
  - `2026-10-26_hongo-gente-diminuta`
  - `2026-10-26_papel-picado-dia-muertos`
  - `2026-10-26_papel-picado-dia-muertos_parte2`
  - `2026-10-26_pimiento-verde-rojo`
- **2026-10-27** (6)
  - `2026-10-27_cempasuchil-ciencia`
  - `2026-10-27_corneja-decision-rapida`
  - `2026-10-27_ddm-parte3-pomuch`
  - `2026-10-27_familia-ajolote`
  - `2026-10-27_kids-serpiente-voladora`
  - `2026-10-27_noct-anfibio-marino`
- **2026-10-28** (7)
  - `2026-10-28_ddm-parte4-templo-mayor`
  - `2026-10-28_familia-voyager-disco-oro`
  - `2026-10-28_kids-titanoboa`
  - `2026-10-28_monarca-almas`
  - `2026-10-28_mosquito-fruitless-audicion`
  - `2026-10-28_noct-lince-milanos`
  - `2026-10-28_pan-de-muerto-huesos`
- **2026-10-29** (2)
  - `2026-10-29_juno-choque-proa`
  - `2026-10-29_muralismo-cu`
- **2026-10-30** (2)
  - `2026-10-30_arqueas-origen-eucariotas`
  - `2026-10-30_kromdraai-primera-fecha`
- **2026-10-31** (4)
  - `2026-10-31_murcielagos-viroma-global`
  - `2026-10-31_pardelas-jetlag-solar`
  - `2026-10-31_sequias-energia-renovable`
  - `2026-10-31_smartpe-edicion-plantas`
- **2026-11-01** (4)
  - `2026-11-01_dato-cambio-horario-corazon`
  - `2026-11-01_llorar-cebolla-quimica`
  - `2026-11-01_pulpo-tres-corazones`
  - `2026-11-01_red-electrica-pulso-minuto`
- **2026-11-02** (2)
  - `2026-11-02_camaron-mantis`
  - `2026-11-02_comida-pan-duro`
- **2026-11-03** (2)
  - `2026-11-03_dato-polvo-africano-microbios` — EXCLUIDO: slot 23:30 dato del día; sin revisión ni QA
  - `2026-11-03_kids-leche-enchilado` — EXCLUIDO: kids 03-nov 07:00; sin revisión ni QA
- **2026-11-04** (2)
  - `2026-11-04_cielo-azul-atardecer-rojo`
  - `2026-11-04_dato-polvo-atrapa-oro` — EXCLUIDO: slot 23:30 dato del día; sin revisión ni QA
- **2026-11-05** (4)
  - `2026-11-05_comida-palomitas`
  - `2026-11-05_inter-arboles-se-comunican`
  - `2026-11-05_inter-rayo-globular`
  - `2026-11-05_kids-dia-en-venus`
- **2026-11-06** (4)
  - `2026-11-06_comida-aguacate-negro`
  - `2026-11-06_inter-arena-cantante`
  - `2026-11-06_inter-ranas-congeladas`
  - `2026-11-06_kids-ballena-azul-corazon`
- **2026-11-07** (4)
  - `2026-11-07_comida-hielo-caliente`
  - `2026-11-07_inter-nubes-pesan`
  - `2026-11-07_inter-pulpo-suenos`
  - `2026-11-07_kids-huesos-bebe`
- **2026-11-09** (1)
  - `2026-11-09_dato-robot-ensambla-orbita`
- **2026-11-10** (2)
  - `2026-11-10_comida-aprendizaje-sabor-nutriente`
  - `2026-11-10_dato-adn-sincroniza-flujo`
- **2026-11-12** (1)
  - `2026-11-12_dato-pedorreta-chimpances`
- **2026-11-13** (1)
  - `2026-11-13_dato-caracol-16-embriones`
- **2026-11-14** (1)
  - `2026-11-14_dato-microplasticos-pantanal`
- **2026-11-15** (2)
  - `2026-11-15_dato-dia-diapausa-lestes-sponsa`
  - `2026-11-15_dato-quasar-pareja-cosmic-dawn`
- **2026-11-16** (1)
  - `2026-11-16_dato-polen-desenreda-nanotubos`
- **2026-11-17** (1)
  - `2026-11-17_dato-suelo-dos-relojes`
- **2026-11-18** (2)
  - `2026-11-18_dato-catorce-campos-hidrotermales`
  - `2026-11-18_dato-kuroshio-puente-atmosferico`
- **2026-11-19** (2)
  - `2026-11-19_dato-dia-luz-dos-manos-oro-poroso`
  - `2026-11-19_dato-estrella-dentro-de-estrella`
- **2026-11-20** (2)
  - `2026-11-20_dato-dia-atlantico-humedad-sapropeles`
  - `2026-11-20_dato-marea-cerebral-en-sueno`
- **2026-11-21** (3)
  - `2026-11-21_fentale-metano-sin-erupcion`
  - `2026-11-21_homo-erectus-selva-tropical`
  - `2026-11-21_pulsar-gamma-reticulo`
- **2026-11-22** (4)
  - `2026-11-22_bao-estrella-fusion-andromeda`
  - `2026-11-22_genes-estatura-etapas`
  - `2026-11-22_voyager-1-un-dia-luz`
  - `2026-11-22_yubarta-genoma-soplo`
- **2026-11-23** (2)
  - `2026-11-23_supersequias-722-eventos`
  - `2026-11-23_tropical-biodiversity-turnover`
- **2026-11-27** (2)
  - `2026-11-27_dato-pav1-bacteriofago`
  - `2026-11-27_dato-registros-intermareales-1950s`
- **2026-11-28** (1)
  - `2026-11-28_llantas-hielo-albedo`
- **2026-11-30** (2)
  - `2026-11-30_liquen-gen-cereales`
  - `2026-11-30_rapaces-clima-reino-unido`
- **2026-12-01** (2)
  - `2026-12-01_diversidad-resiliencia-bosques`
  - `2026-12-01_elefantes-huerfanos-integracion-social`
- **2026-12-02** (1)
  - `2026-12-02_mineria-pm25-regional`
- **LEGACY_SIN_FECHA** (8)
  - `2026-11-xx_kids-flamencos-rosas_RESPALDO`
  - `demo-001`
  - `guiones_lote_01`
  - `lote01-01-el-nino`
  - `lote01-02-petroleo`
  - `lote01-03-balon-curva`
  - `lote01-04-tardigrado`
  - `lote01-05-chicxulub`

Carpetas de `proyectos/` sin `<id>/storyboard.json`:
- `2026-10-29_machu-picchu-fallas-pisa` — EXCLUIDO: Machu Picchu 04-nov 19:00; no inspeccionado
- `2026-xx_kids_camaron-mantis-punetazo`
- `2026-xx_kids_pulpo-tres-corazones`
- `2026-xx_kids_tiburon-groenlandia-400-anos`
- `2026-xx_parking_curitiba-urbanismo`
- `2026-xx_parking_herculano-papiros`
- `2026-xx_parking_londres-gran-hedor`
- `2026-xx_parking_quipus-incas`
- `2026-xx_parking_te-chai-palabra`
- `2026-xx_parking_tecuanillo-mar-devolvio`
- `2026-xx_parking_teteles-observatorio-solar`
- `2026-xx_parking_tren-mx-qro-arqueologia`
- `2026-xx_parking_voyager-disco-oro`

Cuatro carpetas del 27-oct tienen `project_id` interno sin el prefijo de fecha que sí aparece en la ruta: `2026-10-27_cempasuchil-ciencia` → `cempasuchil-ciencia`; `2026-10-27_familia-ajolote` → `familia-ajolote`; `2026-10-27_kids-serpiente-voladora` → `kids-serpiente-voladora`; `2026-10-27_noct-anfibio-marino` → `noct-anfibio-marino`. Es una discrepancia de identidad/ledger; no se corrigió porque podría cambiar IDs y referencias.

### Día actual — 2026-12-02

Único borrador con prefijo de hoy: `2026-12-02_mineria-pm25-regional`. Su archivo actual conserva:
- fecha objetivo 2026-12-02, slot 07:00, cesta de mañana; carpeta creada el 29-nov según el historial previo.
- 8 escenas, 188 palabras de narración, 78 s de escenas + cortinilla de 6 s = **84 s**; gancho de 6 palabras.
- Voz `edge-tts / es-MX-JorgeNeural`, velocidad y tono definidos; `source_ids` resolubles; `prompt_base` del catálogo `atlas_antiguo` coincide con los prompts; capa de mapa y capa de datos presentes; ambiente y SFX no vacíos.
- `approved_assets=[]`, `export.render_status=NOT_GENERATED`; no se encontró `asset_filename`, `asset_type`, nombre de exportación ni ruta de medios.
- El DOI mantiene `CROSSREF_API_NOT_CHECKED`; no equivale a verificación Crossref.
- El `narrative_qa` vigente releído del JSON es **FAIL/78**, `review_basis=lectura_en_frio_solo_narracion`; el giro científico no queda explicado con suficiente mecanismo. No se repitió la lectura porque la narración no cambió desde el blob previo.
- No hay `cola/entrada`, `salidas`, `cola/bloqueados`, marker ni `ESTADO_EJECUCION.md` del proyecto. `cola/estado/2026-12-02_mineria-pm25-regional.json` devuelve 404: **RECEPCION_GROK_NO_CONFIRMADA**.
- En consulta de solo lectura a `main`, `planes/2026-11-29_semana.md` asigna el mismo 2026-12-02 07:00 a **Odín**, con video ID `Cgh3iGoZp4M`. Ese ID no aparece en `main:data/publicaciones.json` ni `main:data/rotacion.json`, y no se encontró paquete con fecha 2026-12-02 en `proyectos/`, `cola/entrada/` o `salidas/`. Aun así, la presencia del video ID en el plan basta para **CONFLICTO_DE_SLOT_ENTRE_RAMAS / PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se promovió el borrador.
- `atlas_antiguo` existe en el catálogo y fue usado también el 27-nov en el storyboard intermareal; no es el estilo de la cápsula inmediatamente anterior ni una repetición del mismo día, pero el ledger de estilos de la rama está obsoleto y no permite certificar toda la rotación.

### Lote obligatorio 5–7 noviembre — revalidación de los 12 IDs

Los 12 `project_id`, `fecha_objetivo`, `slot_local` y `slot_cesta` coinciden con `data/horario_semana_2026-11-01_07.json`. No se detectó desajuste de tema-slot. El storyboard canónico `2026-11-05_inter-arboles-se-comunican` sí trata redes micorrícicas comunes y Karst et al. 2023; no se marcó como tema equivocado. El ID de 17:45 del 7-nov sigue siendo exactamente `2026-11-07_inter-nubes-pesan`; `2026-11-07_extra-nubes-pesan` es material de origen y no otro proyecto.

| project_id | narrative_qa releído |
|---|---:|
| `2026-11-05_kids-dia-en-venus` | PASS/88 |
| `2026-11-05_comida-palomitas` | FAIL/82 |
| `2026-11-05_inter-arboles-se-comunican` | FAIL/78 |
| `2026-11-05_inter-rayo-globular` | FAIL/81 |
| `2026-11-06_kids-ballena-azul-corazon` | FAIL/80 |
| `2026-11-06_comida-aguacate-negro` | FAIL/79 |
| `2026-11-06_inter-ranas-congeladas` | FAIL/83 |
| `2026-11-06_inter-arena-cantante` | PASS/94 |
| `2026-11-07_kids-huesos-bebe` | FAIL/82 |
| `2026-11-07_comida-hielo-caliente` | FAIL/81 |
| `2026-11-07_inter-pulpo-suenos` | FAIL/72 |
| `2026-11-07_inter-nubes-pesan` | FAIL/78 |

Los 12 conservan 7 escenas, 176–211 palabras y 84 s totales con cortinilla; `approved_assets=[]`, `export.render_status=NOT_GENERATED` y sin rutas de medios. Los 85 bloques de escena carecen de seis campos de progresión por escena (510 ausencias en total); 75/85 escenas tienen SFX vacío, aunque el validador actual solo comprueba la presencia de la clave y no que el arreglo tenga contenido. Los ambientes sí están presentes. Por ello, incluso los dos PASS narrativos no satisfacen la estructura completa y **ninguno se promueve**. No hay copia de ninguno en `cola/entrada`; las copias heredadas que ya están en `cola/bloqueados` se conservaron. Los 12 archivos `cola/estado/<id>.json` devuelven 404: **RECEPCION_GROK_NO_CONFIRMADA** para cada uno.

Los temas, títulos y fuentes se cotejaron con el horario. La fuente de pulpo se refiere específicamente a `Octopus laqueus`; la narración generaliza a pulpos y su QA ya conserva el flag de discrepancia de especie. No se confundió esa observación con un desajuste de slot. Hielo caliente y nubes pesan tienen procesamiento/publicación previa; se conserva **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. Para ambos, los medios citados no están verificados en el árbol y se conserva **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.

### Backlog interdiario y discrepancias de QA

- `2026-11-18_dato-catorce-campos-hidrotermales` ya no está pendiente en el JSON actual: ahora registra **FAIL/68**, con revisión en frío. No se releyó la narración porque no cambió; no entra en cola.
- `2026-11-18_dato-kuroshio-puente-atmosferico` conserva **PASS/90**. CI run **46526348748**, commit `c4542dd74621a40a99f31a9e04a906bc81674219`, ejecutó exactamente `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json` y terminó `OK`. No incluyó `--check-doi`: acredita validación estructural en ese commit, no Crossref. `ESTADO_EJECUCION.md` ya registra el run y conserva el bloqueo DOI; no se cambió.
- `2026-11-10_dato-adn-sincroniza-flujo` conserva PASS/91, pero las ocho escenas contienen `asset_filename`; el proyecto no es preproducción compatible aunque `approved_assets=[]` y el render esté en NOT_GENERATED. No se promueve.
- `2026-10-30_kromdraai-primera-fecha` conserva QA FAIL/0, referencias `asset_filename`/export y ocho placeholders en `approved_assets`; los placeholders no son medios ni assets aprobados. No se promueve.
- El grupo legado 24–30-oct contiene varios QA FAIL/0 con `REVISION_INDEPENDIENTE_AUSENTE`, `narrative_contract` ausente y estructuras/longitudes fuera de contrato. `demo-001`, `guiones_lote_01`, `lote01-01` a `lote01-05` y `2026-11-xx_kids-flamencos-rosas_RESPALDO` carecen de contrato/QA válido o de fecha/slot y permanecen fuera de cola.
- Estados documentales contradictorios que se conservan como bloqueos: 10-nov comida PASS/92 con estado de borrador pendiente; 10-nov ADN PASS/91 pero validación estructural real pendiente y campos de asset prohibidos; 12-nov chimpancé PASS/91 con estado pendiente de auditor; 13-nov caracol PASS/91 pendiente de revisión Grok; 14-nov microplásticos PASS/88 pendiente de decisión; 15-nov diapausa PASS/90 pendiente de decisión; 16-nov polen PASS/91 pendiente de validación estructural. PASS narrativo no significa seleccionado, recibido ni preparado.
- Los proyectos 19–23-nov conservan sus QA actuales; no se repitió lectura porque los storyboards no cambiaron desde el corte anterior. Los 19-nov luz entre dos manos y estrella dentro de estrella son PASS/91 y PASS/90; 20-nov Atlántico PASS/91 y marea cerebral FAIL/82; 21-nov Fentale PASS/90, Homo erectus FAIL/83 y púlsar FAIL/83; 22-nov BAO FAIL/84, genes FAIL/72, Voyager FAIL/83 y yubarta PASS/90; 23-nov supersequías FAIL/82 y biodiversidad tropical FAIL/82.
- Ocho proyectos recientes se releyeron por sus JSON actuales. Los scores/statuses siguientes prevalecen sobre cualquier resumen anterior: PAV1 PASS/90 (187 palabras, 84 s); registros intermareales PASS/90 (173, 84 s); llantas PASS/90 (229, 84 s); liquen PASS/93 (199, 84 s); rapaces FAIL/82 (182, 84 s); bosques FAIL/78 (196, 84 s); elefantes PASS/88 (189, 84 s); minería PM2.5 FAIL/78 (188, 84 s). Los scores/statuses coinciden con el JSON; cuatro conteos de palabras de la tabla anterior eran discrepantes y se sustituyen por estos conteos actuales. No se repitió QA narrativo de los siete primeros porque sus narraciones no cambiaron; el de minería conserva FAIL/78.
- Exclusiones: los slots 23:30 de dato del día, `2026-11-03_kids-leche-enchilado` (kids 03-nov 07:00) y Machu Picchu 04-nov 19:00 no se consideran candidatos ni se promueven. Los storyboards de los dos slots 23:30 y el artefacto kids se dejaron exactamente en sus blobs originales; las modificaciones transitorias de QA de esta corrida se revirtieron y no queda QA añadido ni cambio narrativo en esos tres archivos. La carpeta Machu Picchu no contiene `storyboard.json` y no fue inspeccionada.

### Guardia de producción, programación y medios

- `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json` es la única entrada actual del árbol de feature y está anidada. Su carpeta/marker data de 09-nov; la copia de cola no incluye `fecha_objetivo` ni `slot_local`; el estado de proyecto registra el objetivo original 09-nov 23:30. En `main`, `programacion.json` lo reubica a 21-nov 19:00 CDMX (`publishAt=2026-11-22T01:00:00Z`), YouTube `ZG4iQgmWrLI`, privacidad `private` con transición prevista a público, TikTok/Facebook programados. El `qa.json` de main es audiovisual: 21/21 y duración medida 87.57 s; no es narrative_qa. El histórico registra 32 vistas al 28-nov. `cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` devuelve 404: **RECEPCION_GROK_NO_CONFIRMADA**.
- La entrada robot es **NOT_DISPATCHABLE**: el workflow escucha `cola/entrada/*.json` y su selector manual usa `find -maxdepth 1`; ninguno alcanza `cola/entrada/<id>/storyboard.json`. Además, la copia de feature contiene campos de asset heredados. La presencia del marker `handoffs/grok_inbox` con `status=pending` solo prueba que se escribió un marker, no que Grok lo leyera.
- En contraste con el texto de PR #4 que afirma ausencia de medios en main, el árbol actual de main sí contiene `capsula.mp4` (25,795,339 bytes), nueve JPG de frames, portada JPG y subtítulos SRT/ASS. Por eso no se marca MEDIOS_NO_VERIFICADOS para el paquete robot; sí se mantiene no-redispatch por producción/programación previa.
- `salidas/2026-10-31_murcielagos-viroma-global`, `salidas/2026-10-31_sequias-energia-renovable` y `salidas/2026-10-31_smartpe-edicion-plantas` existen con YouTube IDs `c-7pMF3-B-g`, `OwfxfQ4RPSo` y `-WBW0X9KpLM`, respectivamente; sus registros muestran privacidad privada y publishAt pasados (02, 03 y 04-nov UTC). Los medios v4 referenciados no están en el árbol: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**. Sus `qa.json` son audiovisuales y no sustituyen narrative_qa. No se reenvían.
- `salidas/` y publicaciones anteriores conservan sus IDs y horarios; cualquier estado `programado` con publishAt pasado se marca como riesgo de duplicado, sin borrar ni cancelar. No existe ledger `historial_youtube.json`; no se intentó borrar IDs en Studio.

### Procesador, workflow, registro y CI

- `scripts/procesar_cola.py` toma por defecto la fecha CDMX actual y filtra entradas cuyo prefijo de archivo/carpeta coincide exactamente con esa fecha. El parámetro explícito `--fecha` permite ejecutar una fecha histórica si un operador lo pasa; por tanto el filtro es por fecha solicitada, no una prohibición absoluta de fechas antiguas. La ejecución por defecto no selecciona el paquete robot ni otros históricos.
- `.github/workflows/capcot-grok-dispatch.yml` solo reacciona a JSON planos en `cola/entrada/*.json`; el selector manual busca profundidad 1. La entrada anidada robot es NOT_DISPATCHABLE. El último dispatch observado en la rama fue run **41306776689**, fallido con el error literal `Falta configurar GROK_WEBHOOK_URL.`; no hay dispatch más reciente en el historial de Actions de la rama. El workflow actual tiene fallback de marker cuando el webhook no está disponible. No hay evidencia para afirmar el estado de `GROK_WEBHOOK_TOKEN`.
- `scripts/registro_editorial.py` actual usa `rglob("storyboard.json")` sobre proyectos, cola y salidas, por lo que sí recorre profundidades superiores a un nivel; también tiene una función separada para leer markers de `handoffs/grok_inbox`. El addendum anterior que limitaba el recorrido a `*/storyboard.json` quedó obsoleto frente al script actual. El marker sigue sin ser recibo Grok.
- CI: Semgrep run **46936599250** falló con `Findings: 40 (40 blocking)` y `Process completed with exit code 1.`; Gitleaks run **46936599412** terminó success. El run estructural Kuroshio **46526348748** terminó success, pero no hizo DOI. No se ejecutó localmente `validar_storyboard.py` ni helpers: no hay runtime/check-out del repositorio en este entorno; revisión estática solamente.
- El validador actual solo comprueba que la clave `sfx` exista, no que contenga SFX; así permite pasar arreglos vacíos que incumplen el contrato narrativo. `--check-doi` es necesario para Crossref. El modo `storyboard_only` rechaza asset fields, pero los modos heredados pueden exigir `asset_filename`; esto contradice el contrato de preproducción si se usa la plantilla vieja.
- `templates/storyboard_vertical.template.json` es la plantilla compatible; `templates/storyboard.template.json` es legado y contiene `asset_filename`, `asset_type`, nombres de exportación y duración objetivo antigua. No usarla para preproducción.
- Catálogo de vídeo/API `investigacion/generadores_video/catalogo_actual.md` sigue fechado 31-oct. No se encontró evidencia de cambio oficial nuevo que justifique revisar APIs en esta corrida.

### Datos, rotación y briefs

- Rama feature: `data/temas_del_dia.json` sigue hasta 28-oct; `data/rotacion.json` hasta 31-oct; `data/estilos_usados.json` hasta 28-oct; `data/horarios.json` hasta 09-nov. No son fuente actual suficiente.
- main: `data/rotacion.json` tiene 39 registros, `data/estilos_usados.json` 32, `data/publicaciones.json` 62 y `data/horarios.json` actualizado 23-nov. No hay entrada de publicación ni rotación para el video ID Odín `Cgh3iGoZp4M`, pese a aparecer en el plan semanal; se conserva la discrepancia.
- No se modificó ningún `data/*.json`. No se modificó main, no se hizo merge, no se tocaron workflows, secretos, permisos, cola, bloqueados, salidas ni estados Grok.
- Los briefs del día están confirmados: radar y control. El control se actualiza con esta auditoría y debe releerse desde GitHub.

### Pull requests abiertos — estado vivo consultado

- **PR #3**: `feature/capcot-video-discovery-continuity → main`, OPEN/DRAFT, 762 archivos; toca storyboards, cola, ledger, workflow, contratos y `data/*.json`. No integrado. Sus cambios de datos no se incorporaron a main.
- **PR #4**: `chatgpt/robot-frame-location-20261113 → feature/capcot-video-discovery-continuity`, OPEN; cambia documentación de ejecución del robot. Su afirmación de que main carece de frames contradice el árbol actual de main.
- **PR #6**: `codex/supervisor-guard → feature/capcot-video-discovery-continuity`, OPEN; añade workflow supervisor. No se ejecutó ni integró.
- **PR #14**: `chatgpt/quasar-audit-fixes-20261115 → main`, OPEN/NOT MERGED; agrega `asset_filename` a ocho escenas, no ejecuta `--check-doi` y conserva QA histórico FAIL/82. No apto.
- **PR #15**: `codex/validator-map-bounds-20261122 → feature/capcot-video-discovery-continuity`, OPEN; modifica validador/pruebas para coordenadas booleanas, bounds y DOI por HTTPS fijo. No integrado ni probado en CI; no se atribuye ese comportamiento al validador vigente.

### Cambios persistentes de esta corrida

- No se promovió ningún proyecto, no se creó entrada de cola, no se movió ningún bloqueado, no se creó ni modificó estado Grok.
- Se detectaron tres storyboards dentro de exclusiones absolutas durante un intento transitorio de registrar QA; los tres se restauraron al blob original exacto. No queda modificación de contenido ni QA en esos tres artefactos. No se conservaron sus narraciones ni se les atribuye resultado.
- El único cambio persistente previsto en este cierre es este control documental. No se generaron imágenes, frames, voz, audio, video, renders ni publicaciones; no se consumieron créditos.
