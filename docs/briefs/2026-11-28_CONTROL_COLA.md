# Control de cola CAPCOT — 2026-11-28

**Corte:** 2026-11-28.  
**Rama auditada:** `feature/capcot-video-discovery-continuity`.  
**Alcance:** borradores recientes y backlog interdiario 27–30 nov, inventario de colas, programación en `main`, 12 IDs canónicos del lote 5–7 nov, workflow Grok y últimas Actions.

## Resultado ejecutivo

- Se completó una pasada narrativa independiente en frío para `2026-11-28_llantas-hielo-albedo`: **PASS 90/100**, siete checks true y flags vacías. El registro quedó en `storyboard.json`; no se modificó narración ni claims.
- El storyboard vigente registra SRC-001 `VERIFICADO_CROSSREF` y SRC-002 `VERIFICADO_RESOLVEDOR` (ver commits de verificación del propio storyboard). El validador estructural real y su ejecución `--check-doi` no se ejecutaron en este corte.
- Ningún proyecto se promovió a `cola/entrada`. No hay entrada JSON plana, no hay recepción Grok confirmada y las compuertas estructural y DOI del borrador del día siguen sin verificación real.
- No se generaron medios, no se ejecutaron workflows, no se enviaron payloads, no se publicaron ni programaron videos y no se modificó `main` ni `data/*.json`.

## Proyectos recientes y backlog interdiario

| Proyecto | Fecha / slot | QA narrativo vigente | Estructura textual observada | Estado de handoff |
|---|---|---|---|---|
| `2026-11-27_dato-pav1-bacteriofago` | 27-nov / 07:00 | PASS 90 | 187 palabras, 8 escenas, 84 s | NOT_DISPATCHABLE: conflicto de slot con Microondas en main; DOI solo marcado VERIFICADO_URL |
| `2026-11-27_dato-registros-intermareales-1950s` | 27-nov / 23:30 | PASS 90 | 174 palabras, 8 escenas, 84 s | NOT_DISPATCHABLE: conflicto con Stubbs en main y procesamiento preexistente |
| `2026-11-28_llantas-hielo-albedo` | 28-nov / 23:30 | **PASS 90 vigente** | 229 palabras, 7 escenas, 78 s + 6 s de cortinilla = 84 s | NOT_DISPATCHABLE: conflicto con `2026-11-23_animal-tama` en main; producción previa y medios no verificables; sin entrada plana; estado Grok 404; validador real no ejecutado |
| `2026-11-30_liquen-gen-cereales` | 30-nov / 17:00 | PASS 93 existente | 200 palabras, 8 escenas, 84 s | NOT_DISPATCHABLE: DOI PENDING_CROSSREF; lunes fuera de días preferentes |
| `2026-11-30_rapaces-clima-reino-unido` | 30-nov / 07:00 | FAIL 82 existente | 184 palabras, 8 escenas, 84 s | NOT_DISPATCHABLE: `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`; DOI PENDING_CROSSREF; lunes fuera de días preferentes |

No se repitió QA en los proyectos con revisión vigente y narración sin cambios. Los estilos de estos cinco proyectos son distintos entre sí.

### Conflictos y producción preexistente en main

- **27-nov 07:00 — Microondas:** el plan semanal de main contiene un video ID `nd0rs6iVy8E` y `publishAt=2026-11-27T13:00:00Z`. Ocupa el mismo fecha+slot que PAV1. Clasificación para PAV1: `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `NOT_DISPATCHABLE`. El plan referencia un MP4 fuera del árbol GitHub: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- **27-nov 23:30 — Animal Stubbs:** `proyectos/2026-11-23_animal-stubbs/metadata.json` reserva ese hueco y referencia MP4/portada; `render.log` registra 86.13 s. Los medios no aparecen en el árbol del repositorio. Para el proyecto intermareal: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- **27-nov 17:00 — Bacterias:** existe programación en main, pero no colisiona con los slots 07:00 ni 23:30 auditados.
- **28-nov 17:00 — Mareo:** el plan semanal contiene video ID `fcSNbU809ao` y `publishAt=2026-11-28T23:00:00Z`. Además, la relectura de `main/proyectos/2026-11-23_animal-tama/metadata.json` encontró `hueco=2026-11-28 23:30`; el slot de Llantas **no está libre en main** y queda `CONFLICTO_DE_SLOT_ENTRE_RAMAS`.
- No se encontró paquete de main para 30-nov. Los slots 07:00 y 17:00 de ese lunes están dentro de ventanas activas, pero el lunes no figura entre los días preferentes de esas ventanas.

## Revalidación de los 12 IDs canónicos del lote 5–7 nov

Los 12 storyboards se volvieron a leer y sus últimos commits siguen fechados el 18-nov; no hay cambios narrativos posteriores, por lo que no se repitió su QA.

- QA vigente: **2 PASS / 10 FAIL**. PASS: `2026-11-05_kids-dia-en-venus` (88) y `2026-11-06_inter-arena-cantante` (94).
- Los 12 contienen 85 escenas en total. Se confirmaron **510 campos narrativos obligatorios ausentes** (seis por escena: `dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue`, `new_information`) y **75 escenas sin SFX**.
- `slot_cesta` coincide con el calendario para los 12. Hay dos discrepancias reales de `slot_local`: `2026-11-05_inter-rayo-globular` y `2026-11-06_inter-arena-cantante` usan 17:45 mientras `data/horario_semana_2026-11-01_07.json` registra 19:00. El caso `2026-11-07_inter-nubes-pesan` conserva 17:45 por la instrucción explícita del addendum; el JSON de horario también muestra 19:00, discrepancia que no se corrigió porque `data/*.json` es solo lectura.
- Los 12 siguen en proyectos; no se creó ni promovió cola. Sus estados individuales Grok devuelven 404.

## Inventario de cola, publicación e historial

- `main:data/publicaciones.json`: 62 registros; último fecha observado 24-nov; ninguno para 27–30 nov.
- `main:data/rotacion.json`: 39 registros; último fecha 21-nov; ninguno para 27–30 nov.
- `main:data/cola.json`: vacío.
- `main:data/vistas_historico.json`: 110 registros; sin coincidencias para 27–30 nov.
- `historial_youtube/` y `publicaciones/` como directorios devuelven 404; no existe un archivo independiente `historial_youtube` verificable en el árbol.
- `feature/cola/entrada/`: solo `.gitkeep` y el directorio anidado de 9-nov para el robot orbital; **cero JSON planos de primer nivel**. El workflow Grok solo escucha `cola/entrada/*.json` y su selector manual usa profundidad máxima 1.
- `feature/cola/bloqueados/`: 47 entradas; no contiene ninguno de los cinco project_id recientes como copia plana. Hay variantes heredadas con nombres distintos; no se renombraron ni movieron.
- `feature/cola/estado/`: directorio ausente. Se consultaron los 5 proyectos recientes y los 12 IDs canónicos: los 17 paths individuales devuelven HTTP 404. Estado exacto: `RECEPCION_GROK_NO_CONFIRMADA`.
- `feature/handoffs/grok_inbox/`: un único marcador pendiente de 9-nov para el robot orbital; no constituye acuse Grok ni prueba recepción de los proyectos actuales.
- `feature/salidas/`: sin salida para los cinco proyectos recientes. No se detectó montaje, video ID, publishAt o publicación de esos cinco en la rama feature.

## Workflow y Actions

- `.github/workflows/capcot-grok-dispatch.yml` filtra JSON planos de primer nivel. No se disparó workflow ni se envió payload.
- En las últimas 100 Actions consultadas no aparece una ejecución reciente del dispatcher. La última evidencia anterior registraba `GROK_WEBHOOK_URL` ausente en la ejecución observada del 1-nov; el estado actual del secreto no se puede confirmar desde este run. No se leyó ningún valor de secreto.
- `Trabajador de cola`, run 46119729030 (28-nov 07:07Z), terminó SUCCESS; el log dice literalmente `[trabajador] sin trabajo en cola.`
- `CAPCOT — validar preproducción Kuroshio`, run 46078959750, terminó SUCCESS, pero valida exclusivamente el proyecto Kuroshio. Su comando no incluye `--check-doi` y no valida Llantas.
- CodeQL run 46115595793 terminó SUCCESS; CodeQL no sustituye validador estructural, DOI/Crossref ni QA narrativo.

## Radar, fuentes y errores de herramientas

- Se conservan cinco candidatos en el radar 28-nov; Llantas fue el único desarrollado para el slot 23:30. Google Trends HTML oficial (México, últimas 24 h) mostró 254 tendencias y «agujero de la capa de ozono» con 2K+ búsquedas; no se seleccionó porque la tendencia no aporta por sí sola una fuente científica primaria publicada dentro de la ventana de 48 h.
- El lector web no pudo renderizar RSS XML: ScienceDaily science/health/space devolvió HTTP 400 `Unsupported content-type: application/xml`; Phys.org HTTP 400 `text/xml`; NASA, Nature y UNAM Global HTTP 400 `application/rss+xml`; ESA HTTP 404; Google Trends RSS, EurekAlert y SINC devolvieron «URL ... is not accessible via this tool». Estos errores describen al lector web y no prueban por sí solos que urllib falle.
- No se ejecutó localmente `scripts/tendencias.py`: el intento de descargar el script desde raw GitHub terminó con `Could not resolve host: raw.githubusercontent.com`. Se utilizó el respaldo HTML oficial de Google Trends.
- El artículo primario de Nature Climate Change aparece indexado con DOI `10.1038/s41558-026-02800-z` y fecha 27-nov-2026. La apertura directa de Crossref API y doi.org devolvió «URL ... is not accessible via this tool»; por eso `SRC-001` queda `PENDING_CROSSREF`. El registro Zenodo 23299235 sí está accesible; el DOI `10.5281/zenodo.23299235` quedó agregado a `SRC-002` con estado `VERIFICADO_URL`.

## Estado final del borrador 28-nov

- Narrativa: PASS 90/100, siete checks true, flags vacías.
- Inspección estática recontada desde el JSON: 229 palabras, 7 escenas, 78 s de escenas + 6 s de cortinilla = 84 s, voz es-MX-JorgeNeural +7% pitch -2Hz, prompt_base del catálogo, mapa global con bounds y fuente, capa de dato, fuentes por escena, ambiente/SFX por escena, approved_assets=[], render NOT_GENERATED y ausencia de rutas/asset_filename/asset_type.
- **Validador estructural real: PENDIENTE.** No se pudo ejecutar localmente por el error DNS; la inspección estática no se declara como PASS del validador.
- **DOI/Crossref: PENDIENTE** para SRC-001.
- **Handoff: NOT_DISPATCHABLE** y `RECEPCION_GROK_NO_CONFIRMADA`.
- No se promovió a cola, no se creó/alteró estado Grok, no se generaron medios y no se publicó.

## Commits verificados en esta actualización

- QA narrativo independiente: `aff34611b30506f0d933348127aa4447f44f5858`.
- Corrección de metadatos DOI/estado de fuentes: `c21c7ce5e8c69d7546179a57b532df8b61383f33`.
- Actualización del radar: `650bf264052e2ad8111bed72689805b4ad41dfd2`.

## Revisión adicional de IDs históricos y copias bloqueadas — 28-nov

Se buscó cada uno de los 12 project_id canónicos en `data/publicaciones.json`, `data/vistas_historico.json` y `cola/bloqueados/`:

- Solo dos IDs tienen registro en `data/publicaciones.json`:
  - `2026-11-07_comida-hielo-caliente`: video ID `HSgrnejAcaI`, `publishAt` 11-nov 13:30 CDMX. La nota del registro dice que el Short ya no aparecía en el canal el 12-nov; TikTok y Facebook sí quedaron publicados. No hay programación futura registrada.
  - `2026-11-07_inter-nubes-pesan`: video ID `4Qpl17Ts_vI`, publicación 12-nov 07:00 CDMX; TikTok y Facebook también publicados. No hay programación futura registrada.
- Ambos se clasifican `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. No se canceló ni alteró ninguna publicación.
- Ninguno de los 12 project_id aparece en `data/vistas_historico.json`; no existe el directorio independiente `historial_youtube/`. La comprobación histórica disponible procede de `data/publicaciones.json`.
- `cola/bloqueados/` conserva copias para `2026-11-05_inter-rayo-globular`, `2026-11-06_comida-aguacate-negro`, `2026-11-06_inter-ranas-congeladas`, `2026-11-06_inter-arena-cantante`, `2026-11-07_kids-huesos-bebe` y `2026-11-07_inter-nubes-pesan`, además de una variante `2026-11-05_comida-palomitas-explotan` (no es el project_id canónico). Las copias permanecen intactas; no se movieron ni renombraron.
- No hay entradas planas de esos IDs en `cola/entrada/`. Los dos IDs con publicación histórica no deben volver a procesarse; las demás copias heredadas permanecen bloqueadas.



## Reconciliación posterior — 2026-11-28 04:11 CDMX

- **DOI del proyecto de llantas:** SRC-001 queda `VERIFICADO_CROSSREF` (Crossref REST devolvió el DOI, título y fecha de publicación 27-nov-2026); SRC-002 queda `VERIFICADO_RESOLVEDOR` (el DOI resuelve al registro Zenodo 23299235). Se actualizaron los dos estados de fuente en `storyboard.json`; no se tocaron claims ni narración.
- **Estructura:** espejo estático de las reglas del validador: cero errores, 225 palabras, 7 escenas, 78 s + cortinilla de 6 s = 84 s, voz y prompt_base coincidentes, mapa con bounds globales válidos, dato/gráfico con fuente, 7 checks narrativos true, approved_assets vacío y render NOT_GENERATED. El script Python real no se ejecutó; el intento local de acceso a raw.githubusercontent.com falló con `Temporary failure in name resolution`. El espejo no autoriza handoff.
- **Main / slot:** la parrilla semanal de main conserva Mareo en 2026-11-28 17:00 CDMX (video ID `fcSNbU809ao`, `publishAt=2026-11-28T23:00:00Z`). No ocupa el slot fijo de dato 23:30. No aparece una publicación de main para 23:30; el slot sigue libre para este borrador.
- **Worker:** Actions run `46119729030`, job `140901360903`, terminó SUCCESS, pero el log dice literalmente `[trabajador] sin trabajo en cola.`. No acredita recepción Grok ni producción.
- **Handoff:** `cola/entrada` no contiene una entrada plana del proyecto y `cola/estado/2026-11-28_llantas-hielo-albedo.json` no existe (404): `RECEPCION_GROK_NO_CONFIRMADA`. El workflow de dispatch escucha únicamente `cola/entrada/*.json`; el buzón de repo escribe un marker `pending`, que no equivale a acuse de Grok. No se disparó workflow ni webhook.
- **Estado:** `NOT_DISPATCHABLE` por falta de validador estructural ejecutado y recepción Grok confirmada. No se promovió, no se generaron medios y no se publicó.


## Revalidación de backlog, slots y publicaciones — 2026-11-28 04:11 CDMX

- **12 IDs canónicos del lote 5–7 nov:** se releen los 12 storyboards actuales. Persisten exactamente 2 PASS (Venus 88 y arena 94) y 10 FAIL; no se repitió QA PASS ni se reescribió narración. Los 12 `cola/estado/<id>.json` devuelven HTTP 404: `RECEPCION_GROK_NO_CONFIRMADA` para cada uno.
- **Publicación histórica de esos 12:** `data/publicaciones.json` contiene dos registros: `2026-11-07_comida-hielo-caliente` (YT `HSgrnejAcaI`, 11-nov; el registro dice que ya no aparece en el canal, aunque TikTok/FB siguen publicados) y `2026-11-07_inter-nubes-pesan` (YT `4Qpl17Ts_vI`, 12-nov; publicado en las tres plataformas). Ninguno de los 12 aparece en `data/vistas_historico.json` (110 registros); no existe directorio independiente `historial_youtube/`. Las copias heredadas en `cola/bloqueados/` permanecen intactas.
- **27-nov:** PAV1 conserva PASS90, pero main tiene Microondas con `nd0rs6iVy8E` a las 07:00; Intermareales conserva PASS90, pero main tiene Stubbs a las 23:30 y hay procesamiento/medios preexistentes. Ambos siguen `NOT_DISPATCHABLE` por conflicto entre ramas; no se duplican ni cancelan.
- **28-nov:** llantas mantiene PASS90, DOI SRC-001 Crossref y SRC-002 resolvedor verificados; estructura estática sin errores, pero validador Python real pendiente. Main tiene Mareo `fcSNbU809ao` a las 17:00 y no ocupa 23:30. El proyecto de llantas sigue en `proyectos/`, sin estado Grok ni entrada plana.
- **29-nov:** main reserva 07:00 (`Jw_PpIT7JsI`), 13:30 (`2ugUwsX4k6g`), 17:00 (`jNMThVLPXvc`) y 19:00 (`gr3DmwXZLsY`) en `data/miniaturas_auditoria_2026-11-21.json`. Además `proyectos/2026-11-23_animal-billy/metadata.json` reserva 23:30 aunque `publishAt_utc=null`. No hay slot libre para un storyboard nuevo ese día; se marca `CONFLICTO_DE_SLOT_ENTRE_RAMAS` para cualquier propuesta de 29-nov en esos horarios.
- **30-nov:** lichen 17:00 conserva QA PASS93; su DOI `10.1038/s41586-026-11151-w` ya está `VERIFICADO_CROSSREF` (Crossref: publicado 25-nov). Rapaces 07:00 conserva FAIL82 por `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`; su DOI `10.3389/fevo.2026.1922294` ya está `VERIFICADO_CROSSREF` (Crossref: publicado 26-nov). No se reescribió narración. Ambos slots son lunes, fuera de los días preferentes; no se promueven.
- Main reserva 30-nov 23:30 para Cher Ami (`publishAt_utc=2026-12-01T05:30:00Z`). No hay storyboard nuevo para ese slot; se conserva la reserva de main.
- No hay archivos `ESTADO_EJECUCION.md` en las carpetas de los cinco proyectos recientes; tampoco hay entradas planas actuales en `cola/entrada/`, ni salidas/publicaciones del proyecto de llantas. `publicaciones/` y `historial_youtube/` no existen como directorios independientes.
- Los 12 IDs y los cuatro proyectos recientes con storyboard mantienen `RECEPCION_GROK_NO_CONFIRMADA` por ausencia de sus estados individuales. No se creó ni editó ningún `cola/estado/`.


## Verificación DOI adicional de backlog — 2026-11-28 04:11 CDMX

- PAV1 `10.3389/fpls.2026.2008228`: Crossref REST devolvió `status=ok`, tipo `journal-article`, título coincidente, publisher Frontiers Media SA y registro creado/publicado el 26-nov-2026. Se actualizó únicamente `sources[0].verification_status=VERIFICADO_CROSSREF`; QA PASS90 y narración permanecen sin cambios. El conflicto de slot con main y el procesamiento previo siguen impidiendo promoción.
- Intermareales mantiene SRC-001 `VERIFICADO_CROSSREF` y SRC-002/SRC-004 `VERIFICADO_RESOLVEDOR`; no se modificaron.


## Corrección de fuente de programación y estado vigente — 2026-11-28 04:11 CDMX

Esta sección **supersede las líneas anteriores de este control** cuando difieran; conserva el historial de observaciones previas.

### Estado vigente de los cinco proyectos

- **PAV1 (27-nov 07:00):** DOI `10.3389/fpls.2026.2008228` verificado por Crossref; QA PASS90 sin cambios. Main mantiene dos registros para el mismo `publishAt=2026-11-27T13:00:00Z`: Microondas `nd0rs6iVy8E` en el plan semanal y `jiX6RdwJ1gg` en `data/miniaturas_auditoria_2026-11-21.json`. La duplicidad interna de main no libera el slot; PAV1 sigue `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `NOT_DISPATCHABLE`.
- **Intermareales (27-nov 23:30):** main reserva ese hueco con `2026-11-23_animal-stubbs`. Su metadata indica `hueco=2026-11-27 23:30`, hay `render.log` y `render_en.log`, pero los MP4 referenciados no aparecen en la carpeta del proyecto ni en `salidas/`: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` + `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. Para Intermareales: `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `NOT_DISPATCHABLE`.
- **Llantas (28-nov 23:30):** PASS90; SRC-001 `VERIFICADO_CROSSREF`, SRC-002 `VERIFICADO_RESOLVEDOR`; 225 palabras, 7 escenas y 84 s totales en inspección estática. El validador Python real sigue sin ejecutarse; no promover.
- **Líquenes (30-nov 17:00):** PASS93 conservado; DOI `10.1038/s41586-026-11151-w` `VERIFICADO_CROSSREF` (publicación 25-nov). Lunes fuera de días preferentes; no promover.
- **Rapaces (30-nov 07:00):** FAIL82 conservado; DOI `10.3389/fevo.2026.1922294` `VERIFICADO_CROSSREF` (publicación 26-nov). No reescribir narración; lunes fuera de días preferentes; no promover.

### Main: horarios, reservas y producción preexistente

- **27-nov 17:00 — Bacterias:** la carpeta `main/cola/entrada/2026-11-27_bacterias-vuelta-oxigeno/` contiene literalmente `PLACEHOLDER` en `storyboard.json` y `fuentes.md`; no es JSON válido ni paquete dispatchable. No se cuenta como producción ni como reserva confirmada de slot.
- **28-nov:** Mareo `fcSNbU809ao` ocupa 17:00; el slot 23:30 de Llantas no tiene conflicto en main. La auditoría de miniaturas también registra Big Ben a 19:00; no colisiona con 23:30.
- **29-nov:** main tiene `Jw_PpIT7JsI` a 07:00, `m1FeS0mhfZ4` a 10:00 (archivo `data/rehechos_2026-11-22.json`), `2ugUwsX4k6g` a 13:30, `jNMThVLPXvc` a 17:00 y `gr3DmwXZLsY` a 19:00. Además, `2026-11-23_animal-billy` reserva 23:30 con render logs y MP4 referenciado fuera del árbol GitHub. No hay slot libre para un storyboard nuevo ese día.
- **30-nov 23:30:** Cher Ami está programado con `publishAt_utc=2026-12-01T05:30:00Z`; hay render logs y referencia a MP4, pero el archivo no aparece en el directorio del proyecto: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` + `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. Los slots 07:00/17:00 de ese lunes no tienen reserva main observada, pero lunes no es día preferente.
- Los proyectos main Stubbs, Billy y Cher Ami tienen `render.log`/ `render_en.log` y referencias `mp4_es`/ `mp4_en`; no hay MP4 en sus carpetas GitHub. No inferir que el medio existe por el path de workspace.
- La auditoría de miniaturas de main contiene 36 registros con MP4 no presente en esa caja ni miniatura vertical: 32 `programado`, 3 `público` y 1 `privado sin publishAt`. No regenerar ni cancelar; clasificar los medios como `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.

### Inventario heredado y selector

- `main/cola/entrada` tiene paquetes anidados; el subdirectorio `2026-11-27_bacterias-vuelta-oxigeno` es el placeholder anterior. `feature/cola/entrada` solo conserva el paquete anidado del 09-nov; no hay JSON plano actual en primer nivel.
- El paquete 09-nov `2026-11-09_dato-robot-ensambla-orbita` tiene producción real en `main/cola/entrada/<id>/` (MP4, portada y nueve frames); su YouTube ID `ZG4iQgmWrLI` tiene programación histórica para 21-nov 19:00, ya pasada. `metadata.json` conserva `privacyStatus=private` mientras `programacion.json` dice `programado`; el estado público no está verificado. En feature, la carpeta `frames/` solo tiene `.gitkeep`; el estado individual Grok sigue 404. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `NOT_DISPATCHABLE_POR_SELECTOR`, y no inferir recepción.
- `feature/cola/bloqueados` tiene 47 entradas y 9 pares de copias JSON/directorio con nombres heredados; varias variantes no coinciden con los 12 IDs canónicos. No se movió ni borró nada.
- `main/data/publicaciones.json` conserva 62 registros (última fecha observada 24-nov); dos de los 12 IDs canónicos tienen publicación histórica. `data/vistas_historico.json` tiene 110 registros y ninguno de los 12 IDs. No existen directorios separados `publicaciones/` ni `historial_youtube/`.
- El worker de cola `46119729030` terminó SUCCESS, pero su log dice `[trabajador] sin trabajo en cola.`; no prueba recepción ni dispatch. El workflow Grok selecciona JSON planos de primer nivel; no se disparó workflow ni webhook.


## Corrección adicional: colisiones internas de main — 2026-11-28 04:11 CDMX

La comparación entre el plan semanal y `data/miniaturas_auditoria_2026-11-21.json` muestra tres discrepancias internas en main; no se debe tratar un único registro como calendario definitivo:

- **27-nov 07:00:** plan semanal registra Microondas `nd0rs6iVy8E`; la auditoría de miniaturas registra `jiX6RdwJ1gg` (“¿Los caballeros necesitaban una grúa?”) con `hora_cdmx=2026-11-27 07:00 CST`.
- **27-nov 17:00:** el plan semanal refiere Bacterias, pero `main/cola/entrada/2026-11-27_bacterias-vuelta-oxigeno/` contiene solo placeholders; la auditoría de miniaturas registra `_slEv21gbpM` (“¿Todos los artistas odiaban la Torre Eiffel?”) a 17:00.
- **28-nov 17:00:** plan semanal registra Mareo `fcSNbU809ao`; la auditoría de miniaturas registra `gN6svdqe62Q` (“El Cinco de Mayo NO es la Independencia”) a 17:00.

Los registros no se editaron. Las tres horas se consideran ocupadas/conflictivas para CAPCOT; la discrepancia interna de main debe resolverse por el operador del calendario, no por este investigador. La reserva de Llantas para 28-nov 23:30 sigue libre de conflicto en main.


## Conteo exacto de cola por rama — 2026-11-28 04:11 CDMX

- `main/cola/entrada/`: 36 entradas: un `.gitkeep` y 35 directorios anidados; **cero JSON planos** en el primer nivel.
- `feature/capcot-video-discovery-continuity/cola/entrada/`: 2 entradas: un `.gitkeep` y el directorio anidado del 09-nov; **cero JSON planos**.
- `main/cola/estado/2026-11-09_dato-robot-ensambla-orbita.json` y `main/cola/estado/2026-11-27_bacterias-vuelta-oxigeno.json` devuelven HTTP 404. No crear ni corregir estados.
- El selector del workflow escucha `cola/entrada/*.json` de primer nivel. Por tanto, los 35 paquetes anidados de main y el paquete anidado de feature no disparan el dispatch actual; el SUCCESS del worker con `sin trabajo en cola` es coherente con ese selector.


## CI y límites de automatización — 2026-11-28 04:11 CDMX

- PR #3 permanece OPEN/DRAFT, base main, head `512004c2e2a04094533d927baa17c6adaf29aad3`, `mergeable=false`. Los dos CodeQL runs del head anterior terminaron SUCCESS; el CodeQL del head actual `46135841079` seguía IN_PROGRESS al último chequeo.
- Esos checks son CodeQL, no el validador estructural de storyboards. `validar-kuroshio.yml` solo cubre el expediente Kuroshio del 18-nov y ejecuta `validar_storyboard.py` sin `--check-doi`; no valida el storyboard de llantas ni acredita DOI.
- `capcot-descubrimiento.yml` tiene `schedule: 30 14 * * 1`, `permissions.contents: write` y un paso que hace commit/push a `GITHUB_REF_NAME`. En una ejecución `schedule`, la rama de referencia predeterminada es main; por tanto, el workflow puede escribir el catálogo en main aunque la política operativa declare main de solo consulta. No se disparó ni modificó ese workflow.
- `capcot-grok-dispatch.yml` sigue limitado a JSON planos de primer nivel en push; no se ejecutó manualmente y no se envió webhook.


## Reconciliación de cola y programación — 2026-11-28 04:40 CDMX

### Slots de main revalidados con evidencia histórica
El snapshot `data/miniaturas_auditoria_2026-11-21.json` no es una consulta en vivo de YouTube; se registra como último estado histórico disponible. En ese snapshot, el 28-nov contiene además de los elementos ya recogidos en este control:
- 07:00 CDMX — `LSbmUp1J5VY`, `publishAt=2026-11-28T13:00:00Z`.
- 13:30 CDMX — `CcZ_jacsDXM`, `publishAt=2026-11-28T19:30:00Z` (fuera de la ventana activa actual, pero programado en el snapshot).
- 17:00 CDMX — `fcSNbU809ao` y `gN6svdqe62Q` aparecen en el mismo horario; se conserva el conflicto interno de main, sin cancelar ni duplicar.
- 19:00 CDMX — `U2p-lzkavbE`, `publishAt=2026-11-29T01:00:00Z`; pertenece a una ventana retirada y queda como riesgo de ID antiguo todavía programado en el último snapshot.
No se modificó ni canceló ningún video. La ausencia de una entrada en el snapshot no prueba que YouTube no tenga una programación posterior.

### Slot nuevo y borrador de 1-dic
- `data/horarios.json` en main mantiene la ventana 06:30–07:30 y martes como día preferente. El 1-dic-2026 es martes.
- La búsqueda de main, `proyectos/`, `cola/entrada/`, `cola/bloqueados/`, `salidas/`, `data/publicaciones.json`, `data/rotacion.json` y el snapshot de miniaturas no encontró una ocupación de GitHub para 1-dic 07:00. La única programación con fecha UTC 1-dic hallada es Cher Ami de 30-nov 23:30 (`publishAt=2026-12-01T05:30:00Z`), que no coincide con 07:00 CDMX.
- Se creó `proyectos/2026-12-01_elefantes-huerfanos-integracion-social/storyboard.json` como BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION: 8 escenas, 189 palabras, 78 s de escenas + 6 s de cortinilla = 84 s, gancho de 6 palabras, mapa con bounds publicados y capa de dato. DOI SRC-001/SRC-002 contrastados con Crossref REST. No se creó `narrative_qa`, `ESTADO_EJECUCION`, cola, estado Grok, medios ni programación. El snapshot de YouTube es histórico; no se afirma que el slot esté confirmado libre en vivo.
- Rotación: main conserva 39 registros y no contiene elefantes/Sera/Kenia; el catálogo de estilos usados contiene 32 registros y no incluye `amigurumi`. La rama feature mantiene snapshots más antiguos (27 rotación/21 estilos); no se modificó ningún `data/*.json`.

### Reconciliación de llantas/albedo
- El storyboard ya contiene `narrative_qa` PASS/90 y las dos fuentes muestran verificación DOI (SRC-001 Crossref; SRC-002 resolver). Se realizó una lectura en frío separada de la narración concatenada y se confirmó que el QA existente sigue sustentado; no se alteró la narración ni se repitió el objeto PASS.
- El validador estructural Python real no se ejecutó; el proyecto continúa sin promoción. Se corrigieron únicamente las notas de validación/riesgo que decían erróneamente que faltaba narrative_qa y que el DOI seguía pendiente.

### Workflows y Actions
- `.github/workflows/capcot-grok-dispatch.yml` existe en feature, no en main; no se disparó ni se envió payload. La cola continúa vacía y el estado Grok individual no se crea desde este rol.
- `.github/workflows/capcot-descubrimiento.yml` existe en feature y PR #3 sigue OPEN/DRAFT. Su run más reciente `46135943670` terminó SUCCESS solo en dos jobs CodeQL (Python y Actions); no ejecutó el validador de storyboard ni `--check-doi`.
- El workflow de descubrimiento contiene permisos `contents: write` y una ruta de push basada en `GITHUB_REF_NAME`. Si se integra, el evento schedule corre sobre la rama por defecto; eso podría escribir en main, que permanece SOLO_CONSULTA. No se fusionó ni se disparó el workflow. PR #3 conserva además modificaciones a `data/*.json`, contrarias a la regla de solo lectura; no debe integrarse hasta separar/restaurar esos cambios.
- El estado actual de secretos no es observable. El último reporte histórico registró `GROK_WEBHOOK_URL` ausente y no confirmó `GROK_WEBHOOK_TOKEN`; no se atribuye ese estado al presente.

### Clasificación
- Nuevo borrador 1-dic: NOT_DISPATCHABLE; permanece solo en `proyectos/`, sin QA independiente, validador estructural, JSON plano, receipt Grok ni promoción.
- Llantas/albedo: NOT_DISPATCHABLE; solo en `proyectos/`, sin entrada plana ni receipt Grok. `RECEPCION_GROK_NO_CONFIRMADA` permanece.


## Lectura de vuelta posterior a los commits — 2026-11-28 04:56 CDMX

- Storyboard `proyectos/2026-12-01_elefantes-huerfanos-integracion-social/storyboard.json` releído desde GitHub: 8 escenas, 189 palabras, 78 s + 6 s = 84 s, gancho de 6 palabras, voz es-MX-JorgeNeural +7%/-2Hz, mapa con bounds SRC-002, capa de dato SRC-001, `approved_assets=[]`, `render_status=NOT_GENERATED`, `publicacion=PENDIENTE_DECISION_GROK`, sin `narrative_qa` ni rutas de assets.
- Consulta individual de `cola/estado/2026-12-01_elefantes-huerfanos-integracion-social.json` devolvió literalmente `HTTP 404: Not Found`; estado registrado: `RECEPCION_GROK_NO_CONFIRMADA`. `cola/entrada` plano/anidado y `cola/bloqueados` también devolvieron 404; el árbol de la rama no contiene salida. Clasificación: NOT_DISPATCHABLE. No se creó ni editó ningún estado Grok.
- GitHub Actions automáticas de CodeQL asociadas a los cuatro commits del cambio terminaron SUCCESS: `46137479201`, `46137482402`, `46137484046`, `46137486217`. Cada ejecución solo muestra jobs `Analyze (python)` y `Analyze (actions)`; no ejecutó `scripts/validar_storyboard.py`, `--check-doi` ni QA narrativo.
- HEAD de feature después de la lectura de vuelta: `f84854b95b0fab6d7cf6f5b7646194bf801641cf`. El proyecto permanece exclusivamente en `proyectos/`; no hay promoción, webhook, render ni publicación.


## Auditoría posterior — 2026-11-28 06:03 CDMX

### 1-dic — QA y lectura estructural manual

- Se registró en el storyboard `narrative_qa=FAIL/0`, `review_basis=lectura_en_frio_solo_narracion`, los siete checks false y `critical_flags=["REVISION_INDEPENDIENTE_AUSENTE"]`. No se acreditó una revisión en conversación separada; el cero es fail-closed y no una valoración de calidad del guion. No se emitió PASS.
- Lectura de vuelta: 8 escenas, 189 palabras, 78 s + 6 s = 84 s, título de 6 palabras, voz `es-MX-JorgeNeural` +7%/-2Hz, resolución 1080x1920, arco completo, seis campos narrativos por escena presentes, cierre exacto, estilo coincidente con catálogo, mapa en escena 2 (bounds regionales publicados SRC-002) y capa de dato cualitativa en escena 5 (SRC-001). `approved_assets=[]`, `render_status=NOT_GENERATED`, publicación pendiente.
- El mapa usa [1.04, 37.75, 1.66, 37.92] como límites publicados del santuario; no son coordenadas GPS del estudio de 2026. El gráfico declara concentraciones comparables para fGCM y fT3, sin valores numéricos añadidos.
- `cola/estado/2026-12-01_elefantes-huerfanos-integracion-social.json` sigue 404 → `RECEPCION_GROK_NO_CONFIRMADA`; no hay entrada plana, salida ni promoción. `NOT_DISPATCHABLE`.
- El validador Python real no se ejecutó. `web.open` de GitHub Raw devolvió `DisabledError`; la descarga local devolvió `URLError: <urlopen error [Errno -3] Temporary failure in name resolution>`. La inspección manual del código y campos no se presenta como ejecución de `--structural-only` ni `--check-doi`.

### Backlog y lote canónico

- 27-nov PAV1 e intermareal: ambos siguen en `proyectos/`; sus estados Grok individuales devolvieron 404. Intermareal conserva conflicto de slot 23:30 con producción preexistente de main; no redispatchar.
- 28-nov llantas/albedo: PASS/90 y DOI verificados en el registro previo; no se repitió QA porque la narración no cambió. Sigue sin entrada plana ni acuse Grok.
- 30-nov liquen: PASS/93 existente, DOI/Crossref pendiente; no promover. 30-nov rapaces: FAIL/82 existente; no reescribir narración ni repetir QA.
- Lote canónico 5–7 nov: se releyeron los 12 storyboards y sus 12 estados. Los blobs narrativos/QA siguen fechados el 18-nov: 2 PASS (88, 94) y 10 FAIL; no se repitió QA. Los doce estados devolvieron 404 → `RECEPCION_GROK_NO_CONFIRMADA`.
- Dos IDs del lote tienen procesamiento histórico en `main:data/publicaciones.json`: nubes (`4Qpl17Ts_vI`, 12-nov 13:00Z) y hielo caliente (`HSgrnejAcaI`, 11-nov 19:30Z; la nota posterior indica que ya no aparece en el canal, mientras TikTok/Facebook constan publicados). Ambos: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- `historial_youtube/` y `publicaciones/` no existen en el árbol (404). `data/publicaciones.json` tiene 62 registros y llega hasta 24-nov; no hay conexión de YouTube Studio verificada. El snapshot histórico del 21-nov conserva IDs de slots del 28-nov, pero su vigencia externa no está confirmada.

### Actions y PR

- Worker `46119729030`: SUCCESS, salida literal `[trabajador] sin trabajo en cola.`; no fue dispatch Grok.
- CodeQL PR #3 `46137567879`: SUCCESS en `Analyze (python)` y `Analyze (actions)`; no ejecutó el validador ni Crossref.
- PR #3 sigue abierto, en borrador y con `mergeable_state=dirty`; no se integró. No se disparó `capcot-grok-dispatch.yml`.
- PR #15 de coordenadas booleanas sigue abierto. La rama activa ya contiene validación de booleanos y bounds; no se fusionó ni cerró el PR.
- Para el 28-nov no se creó otro storyboard: los registros históricos ocupan 07:00, 13:30, 17:00 y 19:00; 23:30 ya está asignado a llantas/albedo en esta rama.
- No se modificaron `data/*.json`, `main`, estados Grok, colas, salidas, secretos ni permisos. No se generaron medios, no se enviaron webhooks y no se consumieron créditos.


### Issues abiertas revisadas en este run

- **#11 — auditoría narrativa independiente de cuásares:** sigue OPEN. El storyboard fue corregido por ChatGPT y su QA previo fue FAIL/82; la auditoría solicitada debe realizarla otro modelo. No se emitió una segunda revisión de ChatGPT ni se marcó PASS.
- **#16 — handoff Imaginantes:** sigue OPEN. Solicita enlaces externos, reenvío de 17 MP4 y 10 resubidas a TikTok. No se generaron ni enviaron medios, no se publicaron/resubieron piezas y no se enviaron mensajes externos.
- Commits de este run, ambos leídos de vuelta: storyboard `b018aa1f0c7d72078ad36fb783b792d237a7747c`; control de cola `de910f0ad073c1b594a992b89fef15b5fca00032`.


### Reintento de fuentes — 2026-11-28 06:03 CDMX

- RSS ScienceDaily ciencia y Google Trends RSS México devolvieron `URLError(gaierror(-3, 'Temporary failure in name resolution'))`. No se interpreta como caída global de los servicios.
- Respaldo Exa en fuentes oficiales: Crossref REST y resolvedor DOI verificaron cuatro artículos de Nature/Nature Physics/Nature Cell Biology/Nature Astronomy/Nature Plants. Se añadieron al radar tres alternativas no seleccionadas (agregados bacterianos, VEXAS y materia oscura); el candidato de materia oscura supera 48 h y el de PM2.5/greening se marcó `NO_DUPLICAR` por solapamiento con la rotación.
- No se creó storyboard adicional: el slot 28-nov 23:30 ya está asignado a llantas/albedo y no se abrió otro slot. Radar actualizado y leído de vuelta en commit `06fc5b0ebcec0a4a035fd5fa2a2038e321af5605`.


### Precisión de producción preexistente — main / Bacterias 27-nov 17:00

- `main/proyectos/2026-11-27_bacterias-vuelta-oxigeno/programacion.json` confirma `publish_at=2026-11-27T23:00:00Z` (17:00 CDMX) y `estado=programado_sin_montar`. Por existir programación, clasificar `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, aunque no se verificó un video_id ni un montaje terminado.
- El storyboard de main referencia `asset_filename` y `export.filename`; la carpeta `salidas/2026-11-27_bacterias-vuelta-oxigeno/` no existe y los medios no aparecen en el árbol: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- La copia anidada de `cola/entrada/` contiene `PLACEHOLDER` en `storyboard.json` y `fuentes.md`; no es un paquete JSON dispatchable. `cola/estado` devuelve 404.
- El snapshot de miniaturas registra además `_slEv21gbpM` a 17:00; se conserva como posible colisión interna del plan de main, sin cancelar ni redispatchar. No hay un proyecto de feature a las 17:00, por lo que no se declara `CONFLICTO_DE_SLOT_ENTRE_RAMAS` para Bacterias.


- Corrección final de encabezado del radar: se sustituyó el estado inicial obsoleto (“borrador sin DOI/QA”) por el estado verificado de llantas/albedo: 7 escenas, 229 palabras, 84 s, PASS/90 y DOI/resolvedor verificados; siguen pendientes el validador estructural real y el estado Grok. Lectura de vuelta en commit `33b44c7b5c084036a4cfc6bcea0fe7335afb032c`.


## Corrección de auditoría — 2026-11-28 08:03 CDMX (supersede las conclusiones previas sobre el slot 23:30)

- **Conflicto de slot confirmado en main:** `proyectos/2026-11-23_animal-tama/metadata.json` (blob `091b10c0e51cf19dcc0f69073cfdcdd2a495e4d3`) reserva explícitamente `2026-11-28 23:30 (America/Mexico_City)`; `guion.md` (blob `455e98fbe46a9ba03d468374a9e08ffe770d5da1`) repite el mismo hueco. Esto corrige y deja sin efecto las notas anteriores que decían que main estaba libre a las 23:30.
- **Producción preexistente en main:** `render.log` (blob `604813b1c4b623d47d2bc1bf8cb134d9779aa0ba`) registra `OK ... capsula.mp4 duración 85.11s`; `qa_es.json` (blob `ba1eab3d853e14d1aea0969693539f81c40e8051`) registra los checks audiovisuales en true. La metadata declara `mp4_es=/workspace/capcot_main/proyectos/2026-11-23_animal-tama/capsula.mp4` y duración 85.11 s, pero el árbol GitHub actual contiene logs/QA y **no** el MP4: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- **Clasificación para Llantas/albedo:** `CONFLICTO_DE_SLOT_ENTRE_RAMAS` + `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` + `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` + `NOT_DISPATCHABLE`. `publishAt_utc=null` en Tama: no se afirma que esté programado o publicado; el conflicto se funda en la reserva explícita del hueco y el render preexistente.
- **Lectura de vuelta del storyboard feature:** blob `aa85beae3b0c3517ceb742bafe9c6187728c98c1`; 229 palabras, 7 escenas, 78 s + 6 s = 84 s, título de 5 palabras, overlay inicial de 5 palabras, prompt_base literal del catálogo, mapa global y capa de dato con fuente, siete checks narrativos true, PASS/90, SRC-001 `VERIFICADO_CROSSREF`, SRC-002 `VERIFICADO_RESOLVEDOR`, `approved_assets=[]`, `render_status=NOT_GENERATED`, estado `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. Es una inspección estática; no sustituye el validador Python.
- **Handoff:** `cola/entrada/2026-11-28_llantas-hielo-albedo.json` y `cola/estado/2026-11-28_llantas-hielo-albedo.json` devolvieron 404. No se creó entrada ni estado. El workflow acepta únicamente JSON plano en `cola/entrada/*.json`; no se disparó.
- **Feeds de este corte:** ScienceDaily y Phys.org rechazaron la lectura RSS por tipo XML (`400 Unsupported content-type`); NASA devolvió `400 Unsupported content-type: application/rss+xml`; Google Trends RSS México no fue accesible por este lector. Se usó búsqueda de respaldo; no se eligió candidato adicional ni se abrió otro storyboard.
- No se modificaron main, `data/*.json`, cola, estados Grok, workflow, secretos, permisos ni medios. No se publicó, programó ni redispatchó nada.


## Relectura de backlog y estados Grok — 2026-11-28 08:03 CDMX

### Lote canónico 5–7 nov (12 IDs)

Se releyeron los 12 storyboards actuales. No se recalculó narrative_qa ni se repitieron PASS; se conservaron los dictámenes ya registrados.

| project_id | Blob SHA | QA vigente | Palabras / escenas / s |
|---|---|---:|---:|
| 2026-11-05_comida-palomitas | `8c913dc8ad16b005735da9ebe882206d285c96bf` | FAIL 82 | 173 / 7 / 84 |
| 2026-11-05_inter-arboles-se-comunican | `05618f1d5d2cd8f713ee43ac802bcfb04bb9bb1d` | FAIL 78 | 170 / 8 / 84 |
| 2026-11-05_inter-rayo-globular | `5cd02d9a5d21ecdbd416a2858e433395cb9acc63` | FAIL 81 | 197 / 7 / 84 |
| 2026-11-05_kids-dia-en-venus | `3660c16f866d6ec74471e6ad88e640ea7df7df1d` | PASS 88 | 170 / 7 / 84 |
| 2026-11-06_comida-aguacate-negro | `d63b2afcbf22a579b7d5d8ced11265aca8b3dc2a` | FAIL 79 | 170 / 7 / 84 |
| 2026-11-06_inter-arena-cantante | `386ad015311e277782a09f82a72b7e1118b72e69` | PASS 94 | 206 / 7 / 84 |
| 2026-11-06_inter-ranas-congeladas | `84585c042be07fa1ea52f1c9de310e83a1105f16` | FAIL 83 | 177 / 7 / 84 |
| 2026-11-06_kids-ballena-azul-corazon | `37eda55883011c0f7a2ec022c43e880d33b58313` | FAIL 80 | 174 / 7 / 84 |
| 2026-11-07_comida-hielo-caliente | `fe8baf47a0e97f4c3607a187f6bac5524546e875` | FAIL 81 | 172 / 7 / 84 |
| 2026-11-07_inter-nubes-pesan | `190090e434d16acb4126e83d86fea17ad6e8f4e6` | FAIL 78 | 221 / 7 / 84 |
| 2026-11-07_inter-pulpo-suenos | `89080ebda22783403d5d8033d52c93dd00bc5fde` | FAIL 72 | 170 / 7 / 84 |
| 2026-11-07_kids-huesos-bebe | `981f384d44db08469ef8290b988b96fd26bc4cd0` | FAIL 82 | 172 / 7 / 84 |

Resultado: 2 PASS y 10 FAIL. Los 12 `cola/estado/<project_id>.json` devolvieron 404 → `RECEPCION_GROK_NO_CONFIRMADA`. Ninguno tiene entrada plana en `cola/entrada/`. Las copias bloqueadas siguen intactas; no se movió ni borró ninguna. `data/publicaciones.json` en main conserva dos registros históricos: hielo caliente (`HSgrnejAcaI`) y nubes (`4Qpl17Ts_vI`); ambos siguen protegidos contra redispatch.

### Proyectos recientes y próximos

| project_id | QA / estado | Hallazgo de handoff |
|---|---|---|
| 2026-11-27_dato-pav1-bacteriofago | PASS 90; 187 palabras; 8 escenas; 84 s | Grok 404; main tiene Microondas con videoId + publishAt a 07:00 y snapshot de colisión con otro ID → `CONFLICTO_DE_SLOT_ENTRE_RAMAS` + `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` + `COLISION_HORARIA_NO_RESUELTA` |
| 2026-11-27_dato-registros-intermareales-1950s | PASS 90; 173 palabras; 8 escenas; 84 s | Grok 404; main reserva 23:30 para Stubbs y tiene render preexistente; MP4 no está en árbol → `CONFLICTO_DE_SLOT_ENTRE_RAMAS` + `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` + `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` |
| 2026-11-30_liquen-gen-cereales | PASS 93; 199 palabras; 8 escenas; 84 s | Grok 404; lunes fuera de días preferentes; no promover |
| 2026-11-30_rapaces-clima-reino-unido | FAIL 82; 182 palabras; 8 escenas; 84 s | Giro científico no explicado; Grok 404; no reescribir durante auditoría |
| 2026-12-01_elefantes-huerfanos-integracion-social | FAIL 0 por `REVISION_INDEPENDIENTE_AUSENTE`; 189 palabras; 8 escenas; 84 s | Grok 404; main no contiene reserva 1-dic 07:00 en el árbol consultado; no promover por ausencia de revisión independiente |

No se repitieron auditorías narrativas. Los 5 estados Grok anteriores devolvieron 404. No se creó cola ni se cambió el estado de ningún proyecto.


## Revisión de programación e IDs de YouTube — 2026-11-28 08:03 CDMX

- No existe archivo `historial_youtube` en el árbol actual de CAPCOT. La fuente disponible más reciente para IDs programados es `docs/briefs/produccion_2026-11-23_28/plan_semana.json` (blob `ed4467d1dc91a176de8da0c681ed3cf3467ae0bd`, generado 21-nov) y el snapshot `data/miniaturas_auditoria_2026-11-21.json` (blob `afc0a587025534eb5a338169383171bb0f38254c`).
- El plan registra seis IDs con `publishAt` y `publishAt_leido`: `tmOji99zGPE` (23-nov 07:00), `_YzBY4OfUeo` (24-nov 17:00), `W9g2tPZTpD4` (25-nov 07:00), `-1DRh_qj7Bg` (26-nov 17:00), `nd0rs6iVy8E` (27-nov 07:00) y `fcSNbU809ao` (28-nov 17:00). El snapshot del 21-nov los registra privados/programados. `data/publicaciones.json` solo contiene un registro de esos seis: `_YzBY4OfUeo`; los otros cinco no tienen confirmación en ese ledger.
- El snapshot de miniaturas registra seis colisiones de `publishAt`. La del 28-nov 17:00 CDMX enfrenta `gN6svdqe62Q` y `fcSNbU809ao`, ambos anotados como `programado`; la del 27-nov 07:00 enfrenta `jiX6RdwJ1gg` y `nd0rs6iVy8E`. Son hallazgos de un snapshot del 21-nov, no lectura actual de YouTube Studio: registrar `RIESGO_IDS_ANTIGUOS_AUN_PROGRAMADOS` y `COLISION_HORARIA_NO_RESUELTA`, sin afirmar que hoy siguen activos.
- El paquete de Microondas en main conserva `videoId=nd0rs6iVy8E` y `publishAt=2026-11-27T13:00:00Z`; por eso PAV1 no se redispatcha. Stubbs conserva `render.log` y `qa_es.json` con 86.13 s, pero su MP4 referido no aparece en el árbol; no se redispatcha.
- El ID `fcSNbU809ao` tiene reserva del 28-nov 17:00 en el plan, pero el snapshot registra otra cápsula a la misma hora. No se cambió horario, privacidad, miniatura, video ni publicación. Requiere comprobación del propietario en YouTube Studio para resolver la colisión y reconciliar los cinco IDs sin registro de publicación.


## Issue #11 — cuásares: revisión de independencia — 2026-11-28 08:03 CDMX

- Issue #11 sigue abierto aunque conserva la etiqueta `hecho`; su cuerpo exige auditor Groq/Gemini distinto de ChatGPT y lectura independiente.
- PR #12 está cerrado sin merge. PR #13 sigue abierto sin merge; ambos contienen `AUDITORIA.md` en sus ramas de trabajador, no en el árbol actual de feature.
- El informe de PR #13 fue generado por Groq `gpt-oss-120b`, pero revisa título, estructura, líneas y metadatos del storyboard. No acredita lectura ciega de la narración concatenada con título, resumen, arco, notas y `narrative_contract` ocultos.
- El storyboard actual (blob `91a366af5993f934722227026566ae2034880263`) conserva `narrative_qa=FAIL`, score 0, `review_basis=lectura_en_frio_solo_narracion`, flags `REVISION_INDEPENDIENTE_AUSENTE` y `REVISION_EN_FRIO_NO_ACREDITADA`. No se repitió PASS ni se alteró el guion.
- No se cerró el Issue, no se fusionó PR #13 ni se cambió la etiqueta. La única acción que puede levantar la compuerta es una revisión verdaderamente ciega por un modelo/revisor distinto, usando solo la narración concatenada.


## Relectura de cola, ramas y rotación — 2026-11-28 10:00 CDMX

### Precisión sobre las copias bloqueadas

La relectura de los 12 JSON planos de la raíz de `cola/bloqueados/` confirma que sus `project_id` no coinciden todos con los 12 IDs canónicos de la tabla del lote 5–7 nov. Coincidencia exacta: rayo globular, aguacate negro, arena cantante, ranas congeladas, nubes pesan y huesos de bebé (6/12). Los otros seis son IDs históricos distintos: palomitas-explotan, árboles-mito-respiran, venus-dia-largo, corazón-ballena-azul, mpemba-mito y sueños-pulpo. No se puede afirmar que esos seis sean copias de los seis storyboards canónicos con nombres distintos sin reconciliar contenido/hashes. Se conservan todos; no se movió, borró ni renombró nada.

### Cola y acuse

- En feature, `cola/entrada/` contiene `.gitkeep` y una única carpeta anidada, `2026-11-09_dato-robot-ensambla-orbita/`; no hay JSON plano de primer nivel.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` (blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`) solo selecciona `cola/entrada/*.json` a profundidad 1. La carpeta anidada es `NOT_DISPATCHABLE_POR_SELECTOR`.
- El marcador `handoffs/grok_inbox/2026-11-09_dato-robot-ensambla-orbita.json` (blob `6d8923d662ca2ba3642a1ef03a2f1ea01e4b9b1e`) conserva `status=pending`; `handoffs/grok_done/` solo contiene `.gitkeep`. Es un marcador de handoff, no un acuse de Grok.
- `cola/estado/` no existe en feature; los cinco estados consultados individualmente (llantas/albedo, liquen, rapaces, PAV1 e intermareales) devolvieron 404 → `RECEPCION_GROK_NO_CONFIRMADA`.
- El workflow valida sintaxis JSON con `python -m json.tool`, crea un marcador pending y solo llama al webhook si existen ambas variables secretas. No ejecuta el validador estructural, DOI/Crossref, QA narrativo ni comprobación de conflictos. No se disparó; no se enviaron payloads. La visibilidad de secretos no está disponible en esta lectura, por lo que no se declara que falten.

### Diferencia de inventario entre feature y main

Los archivos `data/*.json` se mantuvieron en solo lectura. El snapshot de feature está atrasado respecto de main:
- `publicaciones.json`: feature 22 registros, último 31-oct (blob `a17dbe541d35b7e3d8a835756a06f0588039049a`); main 62 registros, último 24-nov (blob `a822459849571a443196e6a5b5d4ee73d109b1cd`).
- `rotacion.json`: feature 27 registros, último 31-oct (blob `01677e27569826e49736501a0c22c166f8015a45`); main 39 registros, último 21-nov (blob `1cb16c1cfad8b968e24221793047df27d83eb5e0`).
- `estilos_usados.json`: feature 21 registros, último 28-oct; main 32 registros, último 9-nov (blob main `d5532a357e6b2c3b13e3a0b57701ce74513d900b`).
- `horarios.json` difiere por blob entre ramas (feature `550599906c26e747de71b6b962080b6bd469f23f`; main `2261993d542de445df23e0abbe63bca9b54c2ff1`); ambos declaran corte 9-nov. La programación semanal de main, de 21-nov, se consultó en solo lectura para detectar colisiones. No se sincronizó ni modificó ningún `data/*.json`.

### Producción preexistente confirmada

- Para 27-nov 17:00, `main/proyectos/2026-11-27_bacterias-vuelta-oxigeno/programacion.json` (blob `e2947181dccbb247d68630d1bdce3a04d51485df`; `estado=programado_sin_montar`, `publish_at=2026-11-27T23:00:00Z`). El paquete anidado de main contiene `PLACEHOLDER` tanto en `storyboard.json` como en `fuentes.md`; `salidas/2026-11-27_bacterias-vuelta-oxigeno/` y `cola/estado/` devuelven 404. El snapshot de miniaturas del 21-nov también registra `_slEv21gbpM` a las 17:00. Se conserva `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no se atribuye conflicto entre ramas porque no hay storyboard feature para ese slot.
- Para 28-nov 17:00, el plan semanal de main registra `fcSNbU809ao` (Mareo) y el snapshot del 21-nov registra además `gN6svdqe62Q` en el mismo `publishAt`. Es una colisión histórica no resuelta; no se afirma que ambos sigan activos hoy sin YouTube Studio.
- Para 28-nov 23:30, Tama reserva el mismo hueco en main y tiene `render.log` con 85.11 s; `publishAt_utc=null` y el MP4 no está en el árbol. Se mantiene para Llantas/albedo `CONFLICTO_DE_SLOT_ENTRE_RAMAS`, `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`, `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO` y `NOT_DISPATCHABLE`.
- Llantas/albedo: lectura estática actual conserva 229 palabras, 7 escenas, 84 s, QA registrado PASS/90, siete checks true, fuentes con estados Crossref/resolvedor, `approved_assets=[]` y `render_status=NOT_GENERATED`. Esta relectura no volvió a ejecutar el validador Python ni re-certificó la independencia del reviewer; no se promovió.
- Liquen (30-nov 17:00) conserva PASS/93; Rapaces (30-nov 07:00), FAIL/82 por giro científico no explicado. Ambos caen en lunes, fuera de los días preferentes de la ventana actual; no se promovieron ni reescribieron.

No se modificaron main, `data/*.json`, estados Grok, bloqueados, workflow, medios, secretos ni permisos. No hubo redispatch, publicación ni programación.


## Revisión estática de PR #15 — 2026-11-28 10:00 CDMX

- PR #15 sigue OPEN, 12 commits, 2 archivos, HEAD `947df50e1ee895e7744e54cc43f3865c78eedf13`; no se ejecutaron sus pruebas y no se fusionó.
- El diff rechaza booleanos en coordenadas terrestres/celestes y bounds, y fija la consulta a `https://api.crossref.org` mediante HTTPS con verificación TLS.
- Hallazgo de revisión: `check_doi()` devuelve PASS únicamente por `HTTP 200`; no parsea el JSON de Crossref ni compara `message.DOI` con el DOI solicitado. La prueba añadida simula solo `status=200`. Para que `--check-doi` pruebe el registro correcto, falta validar el cuerpo JSON y la coincidencia del DOI devuelto, además de probar respuesta 200 sin registro o con DOI distinto. Este hallazgo es estático; no se atribuye una prueba ejecutada.
- PR #3 sigue DRAFT contra main, 728 archivos cambiados y su propio cuerpo reconoce cambios a `data/*.json` incompatibles con el contrato. No se fusionó.


## Trazabilidad de esta ejecución — 2026-11-28

Commits creados en la rama de trabajo y leídos de vuelta:
- `0fa99d80daa5aae84308bbe9a0dea8aa4ebed038` — precisión de cola, bloqueados y diferencia entre ramas.
- `dcf42c6f3643f3d713d6b4b95849147c2f5d8b51` — errores exactos de RSS y respaldo HTML de Trends.
- `0a510bfc66c8173321b6ad27c6897481a7f4f97d` — corrección de la referencia al blob de programación de Bacterias.
- `ca66e3238246a075c55764e1adb9206720838fcc` — revisión estática del control Crossref en PR #15.

Secuencia de cierre: `84f97ab13561cf8f77aa55da0a54ed379d142aa1` añadió esta trazabilidad; `14d41335d4113016aa30b09822e532bb38dff24b` corrigió la referencia de HEAD. Ambos commits constan en la historia de la rama. No se modificó `main`, `data/*.json`, cola operativa, estados Grok ni medios.

## Relectura adicional de main y corrección del validador — 2026-11-28 12:02 CDMX

### Paquetes y slots en main

- Se encontró un paquete adicional que no figuraba en el corte anterior: `proyectos/2026-11-28_magnetismo-p-wave-eusi/`. Su `programacion.json` declara `publish_at=2026-11-28T23:15:00Z` (= 17:15 CDMX), ventana `tarde`, plataformas YouTube/TikTok, privacidad `private` y estado `programado_paquete`. El storyboard declara `export.filename=capsula.mp4`, 1080×1920, 30 fps y -14 LUFS; el árbol de ese proyecto contiene solo `fuentes.md`, `programacion.json` y `storyboard.json`, sin MP4, `render.log`, `metadata.json` ni `qa_es.json`. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. Es una reserva 17:15 en main, no el slot 23:30 de Llantas.
- El plan semanal de main mantiene Mareo `fcSNbU809ao` a 17:00; el snapshot de miniaturas registra además `gN6svdqe62Q` a la misma hora. Sigue siendo una colisión histórica no resuelta, no una lectura actual de YouTube Studio.
- Para `2026-11-23_animal-tama`, main conserva `hueco=2026-11-28 23:30`, `render.log` con duración 85.11 s y `qa_es.json` con los checks audiovisuales en true. El MP4 referido en `/workspace/capcot_main/...` no está en el árbol GitHub; `publishAt_utc=null` y no existe `programacion.json`. Se acredita procesamiento previo, no publicación ni programación confirmadas. Para Llantas/albedo se mantienen `CONFLICTO_DE_SLOT_ENTRE_RAMAS`, `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`.
- No hay paquete del 29-nov en main. El domingo no es día preferente de la ventana; no se creó un storyboard anticipado para un slot futuro.

### Estado de Llantas/albedo y Grok

- La lectura de vuelta del storyboard de feature conserva 229 palabras, 7 escenas, 78 s de escenas + 6 s de cortinilla = 84 s, narrativa `PASS/90`, siete checks true, `approved_assets=[]` y `export.render_status=NOT_GENERATED`.
- `ESTADO_EJECUCION.md`, `cola/estado/<project_id>.json`, `cola/entrada/<project_id>.json` y `salidas/<project_id>/` devolvieron 404. Se mantiene `RECEPCION_GROK_NO_CONFIRMADA` y `NOT_DISPATCHABLE`; no se creó estado, cola ni handoff.
- No se repitió el PASS narrativo porque la narración no cambió. El validador estructural y `--check-doi` no se ejecutaron sobre Llantas; no promover.
- El último commit previo a esta corrección de código, `c0d53a78cbfdf7362944ee3b8d7214adea0f499f`, cambió solo `data/endscreens_rotacion.json`; no añadió ni modificó storyboards/backlog después del corte de las 10:00.

### Corrección mecánica de DOI en el validador activo

- **EJECUTADO:** `scripts/validar_storyboard.py` ya no acepta un HTTP 200 de Crossref por sí solo. Lee el JSON, exige `message.DOI` y compara el identificador devuelto con el solicitado sin distinguir mayúsculas/minúsculas. Respuesta malformada o DOI distinto devuelve FAIL. La ruta de fallback `doi.org` conserva la comprobación HTTPS.
- **EJECUTADO:** se añadieron tres regresiones en `tests/test_validar_storyboard_textual.py`: DOI distinto rechazado, coincidencia exacta aceptada sin distinguir mayúsculas y JSON malformado rechazado.
- Commits: `aee512b2fe920c556569ad1610a331414f3f1a0b` (validador) y `9c3398aa6aaf90e87711dcc3142ceef05cd8e4cd` (pruebas). Lectura de vuelta confirma el cambio y las tres pruebas en la rama feature.
- **Prueba aislada local:** 5 casos del contrato DOI pasaron (coincidencia, mismatch, JSON inválido, fallback del resolvedor e ID inválido). No equivale a ejecutar la suite completa del repositorio.
- **CI automático observado:** run [#46173968948](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46173968948) SUCCESS. Su job valida estructuralmente el storyboard Kuroshio; no usa `--check-doi` ni ejecuta la suite de pruebas nueva. No se disparó manualmente.
- PR #15 permanece OPEN y sin merge; su rama de trabajo es anterior a la corrección aplicada directamente en la rama feature. No se abrió, cerró ni fusionó ningún PR.

### Corrección adicional de duración de cortinilla — 2026-11-28 12:16 CDMX

- **EJECUTADO / VERIFICADO:** el renderer `scripts/montar_capsula.py` tenía fallback de 5 s cuando faltaba `cortinilla_fuentes.duration_seconds`; se cambió a 6 s. Lectura de vuelta confirma la línea 284 con el valor 6.
- La compuerta de `scripts/validar_storyboard.py` ya exige exactamente 6 s (línea 365); el cambio alinea el fallback del renderer con la validación.
- Se aclaró `docs/ESTRUCTURA_VISUAL_TRENDS.md`: la referencia histórica de 5 s queda obsoleta y el contrato vigente es 6 s. Lectura de vuelta confirma la aclaración.
- Commits: `717008b671ee8b5d15a87b817ffb5bc6cd5aeb45` (renderer) y `292e633fbe3f38513c8adad31972bd0e2baf1b8a` (documentación).
- No se generó medio ni se ejecutó el renderer. El workflow de validación Kuroshio no incluye `scripts/montar_capsula.py` en sus paths; no se atribuye un CI inexistente a este cambio.
- HEAD de feature antes de este registro de cierre: `292e633fbe3f38513c8adad31972bd0e2baf1b8a`; el commit de esta bitácora es posterior. Los commits de radar, control, validador DOI y pruebas permanecen en el historial de la misma rama.


## Revisión incremental — 2026-11-28 14:02 CDMX

- **Snapshot de main:** HEAD observado `dad6e98fdb86b38d71066b87a96cbdcbfffd4980` (20:01 UTC) modificó únicamente `data/endscreens_rotacion.json`. El JSON actual se parsea correctamente; el objeto tiene 127 claves frente a 125 en el padre `21faf58973da2325319d3915cb50dc8366ff17ff`. No hay evidencia de truncamiento destructivo. No cambió `publicaciones.json`, `horarios.json`, `rotacion.json` ni los proyectos; los datos permanecen en solo lectura.

- **CI de main:** run `46184213172` terminó con fallo en Semgrep: 361 reglas sobre 1,310 archivos y 37 hallazgos bloqueantes. El paso `Upload SARIF` quedó `skipped` porque `hashFiles('semgrep.sarif')` no encontró el archivo; el endpoint de artefactos no devolvió SARIF. Gitleaks y el paso de snapshot/push terminaron correctamente. No se dispone del detalle individual de los 37 hallazgos desde este run y no se reejecutó ni modificó main.

- **CI de feature:** run `46173968948` terminó SUCCESS, pero su validación corresponde exclusivamente a Kuroshio. No acredita DOI de Llantas ni ejecuta `--check-doi`. La consulta de las últimas 100 Actions no encontró una ejecución reciente de `capcot-grok-dispatch`; los últimos runs coincidentes son del 1-nov. No se disparó ningún workflow ni se envió payload.

- **Cierre de esta pasada:** no hubo cambio de slot ni de publicación que habilitara promoción. Se conserva el bloqueo ya documentado de Llantas: sin entrada plana, sin estado Grok individual y con conflicto de slot en main. No se duplicó ni se redispatchó.


## Relectura incremental — 2026-11-28 15:29 CDMX

### Snapshot y cambios desde el último corte

- HEAD de feature auditado antes de las escrituras documentales: `6f25ed1c10742f1971202a76ca01c771f34360df`. HEAD de main al corte: `fa3c184d1d062d1af3afc7ee47a4c74aed07cc08`.
- El árbol de feature contiene **96** `proyectos/<id>/storyboard.json`. Frente al commit de cierre anterior `22dbaea61d3bb870dbd5a3ff93a8ea67ccdb5499`, se añadieron dos storyboards: Llantas/albedo (28-nov) y Elefantes huérfanos (1-dic); se modificaron PAV1, Liquen y Rapaces. La comparación de las tres narraciones modificadas confirma texto concatenado idéntico: no se repitió su QA narrativo. Cambiaron estados de fuentes:
  - PAV1: `VERIFICADO_URL` → `VERIFICADO_CROSSREF`; QA permanece PASS/90.
  - Liquen: DOI pendiente → `VERIFICADO_CROSSREF`; QA permanece PASS/93.
  - Rapaces: DOI pendiente → `VERIFICADO_CROSSREF`; QA permanece FAIL/82.
- El avance de main desde el snapshot de las 14:02 consta de dos commits: `428cfda0dd529105b60bd103c86de8a7b6bfbb2f` modificó solo `data/endscreens_rotacion.json`; `fa3c184d1d062d1af3afc7ee47a4c74aed07cc08` modificó solo `tools/orquestador/reporte.md`. No cambiaron `data/horarios.json`, `data/publicaciones.json`, `data/rotacion.json`, proyectos ni colas de main en ese avance.

### Paquetes y proyectos del 28-nov

| Paquete | Creación observada | Fecha objetivo / slot | Estado y dispatch |
|---|---|---|---|
| `2026-11-28_llantas-hielo-albedo` en feature | Commit inicial `c21c7ce5e8c69d7546179a57b532df8b61383f33`, 2026-11-28 08:15:37Z (02:15:37 CDMX); última edición del storyboard `a864743fa733abb27175a2064095279e103e2320`, 10:56:02Z | 28-nov / 23:30; **falta `slot_cesta`** | Está solo en `proyectos/`, no en cola: **NOT_DISPATCHABLE**. |
| `2026-11-28_magnetismo-p-wave-eusi` en main | Commit `2a71927ac73f1ba2244ee004ef1947b71d83a6b0`, 2026-11-28 16:37:51Z (10:37:51 CDMX) | Prefijo de ID 28-nov; `programacion.json` fija 17:15 CDMX, YouTube/TikTok, privacidad `private`; falta `fecha_objetivo` y `slot_cesta` explícitos en el storyboard | Está en `cola/entrada/2026-11-28_magnetismo-p-wave-eusi/storyboard.json`, carpeta anidada: **NOT_DISPATCHABLE**. Ya tiene programación privada: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`. |
| `2026-11-23_animal-tama` en main | Metadata creada en commit `a0cfd2c7875a12f0c9b4fe1dc2c122156e9f5cd3`, 23-nov 15:01:53Z (09:01:53 CDMX) | Reserva documental `hueco=2026-11-28 23:30`; `publishAt_utc=null`, sin `programacion.json` ni video ID | Tiene `render.log`, `render_en.log`, `qa_es.json` y `qa_en.json`: procesamiento/QA audiovisual preexistente, no publicación confirmada. Colisiona con Llantas a 23:30. |

**Llantas/albedo — lectura estática del JSON vigente:**

- El JSON actual tiene **225 palabras** (no 229 como se anotó en el corte anterior), 7 escenas, 78 s de escenas + cortinilla de 6 s = 84 s; gancho de 5 palabras.
- `narrative_qa` sigue exactamente **PASS/90**, siete checks true, `review_basis=lectura_en_frio_solo_narracion`, `critical_flags=[]`. No se repitió la lectura narrativa.
- SRC-001 `10.1038/s41558-026-02800-z` = `VERIFICADO_CROSSREF`; SRC-002 `10.5281/zenodo.23299235` = `VERIFICADO_RESOLVEDOR`.
- Voz `es-MX-JorgeNeural`, rate +7%, pitch -2 Hz; source_ids presentes; prompt_base de `stencil_banksy` coincide en las siete escenas; hay capa mapa y capa dato; ambiente y SFX presentes en todas las escenas.
- No hay `asset_filename`, `asset_type`, rutas de assets ni nombre de exportación; `approved_assets=[]`; `export.render_status=NOT_GENERATED`.
- No se ejecutó `scripts/validar_storyboard.py` sobre Llantas ni `--check-doi` para este proyecto en CI. La validación estructural no está acreditada por el run Kuroshio. La falta de `slot_cesta` y el conflicto 23:30 con Tama impiden promoción aunque el QA narrativo sea PASS.
- `main/proyectos/2026-11-23_animal-tama/qa_es.json` mide 85.11 s y `qa_en.json` 89.57 s; ambas duraciones están dentro de 75–90 s, aunque sus checks locales usan el rango amplio 60–120. Los dos QA contienen sus checks audiovisuales en true. Los MP4 referidos en metadata están fuera del árbol GitHub: `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`. No hay evidencia de publicación: `publishAt_utc=null`, sin ID de YouTube.

**Magnetismo p-wave — paquete anidado de main:**

- `storyboard.json`: 6 escenas, 102 palabras, 67 s de escenas + 6 s de cortinilla = 73 s; sin `narrative_contract` ni `narrative_qa`.
- Introduce `asset_filename` en las seis escenas y `export.filename=capsula.mp4`; los archivos referidos no aparecen en el árbol. No es apto como storyboard de preproducción.
- `programacion.json`: `publish_at=2026-11-28T23:15:00Z` (=17:15 CDMX), `estado=programado_paquete`, privacidad `private`. El estado individual Grok devuelve 404: `RECEPCION_GROK_NO_CONFIRMADA`.
- No colisiona con el slot fijo 23:30 de Llantas, pero sí ocupa la ventana de tarde. No se reenvía ni se modifica.

### Cola, dispatch y recepción

- Feature: **cero entradas de cola del 28-nov**; el único paquete histórico de entrada sigue siendo el robot orbital del 9-nov, bajo `cola/entrada/2026-11-09_dato-robot-ensambla-orbita/storyboard.json` (ruta anidada).
- Main: una entrada del 28-nov, Magnetismo, bajo `cola/entrada/2026-11-28_magnetismo-p-wave-eusi/storyboard.json` (ruta anidada). No hay JSON plano de primer nivel del 28-nov.
- `.github/workflows/capcot-grok-dispatch.yml` existe en feature/PR #3, no en main (main devuelve 404). El workflow de feature escucha `cola/entrada/*.json` y su selector manual busca a profundidad máxima 1. Ambas carpetas anidadas son **NOT_DISPATCHABLE** por ruta. El procesador `scripts/procesar_cola.py` sí escanea JSON planos y `*/storyboard.json`, pero por defecto filtra la fecha CDMX actual; `--fecha` permite solicitar una fecha histórica manualmente. No hay protección absoluta frente a una invocación histórica explícita.
- `scripts/registro_editorial.py` sí recorre recursivamente `proyectos/`, `cola/`, `salidas/` y `handoffs/grok_inbox/`; mantiene separados los markers de handoff y los acuses de estado.
- Estados consultados: `cola/estado/2026-11-28_llantas-hielo-albedo.json` en feature, `cola/estado/2026-11-28_magnetismo-p-wave-eusi.json` en main y `cola/estado/2026-11-18_dato-catorce-campos-hidrotermales.json` en feature devuelven 404. Para los doce IDs canónicos, los doce estados individuales también devuelven 404. Estado literal: `RECEPCION_GROK_NO_CONFIRMADA`.
- `handoffs/grok_inbox/` conserva solo el marker del robot orbital del 9-nov, `status=pending`; no hay marker del 28-nov. Ese marker no demuestra lectura por Grok.
- Última ejecución observada del dispatcher: run #147 `41306776689`, 2026-11-01 12:29:58Z, failure. El job falla en “Verificar configuración del receptor”; log literal: `Falta configurar GROK_WEBHOOK_URL.` El paso de entrega/acuses quedó skipped. No hay ejecución posterior del dispatcher entre las últimas 100 Actions consultadas. El chequeo de `GROK_WEBHOOK_TOKEN` no llegó a ejecutarse; no se consultaron ni registraron valores de secretos.

### Revalidación del lote canónico 5–7 nov

Los doce storyboards no cambiaron desde el último corte; se conservaron sus narrative_qa existentes sin repetir la lectura concatenada. Los doce project_id, fecha_objetivo, slot_local y slot_cesta coinciden con `data/horario_semana_2026-11-01_07.json`:

- Venus 5-nov 07:00 kids — PASS/88.
- Palomitas 5-nov 13:30 comida_familia — FAIL/82.
- Árboles 5-nov 17:00 intermedio_1 — FAIL/78.
- Rayo globular 5-nov 17:45 intermedio_2 — FAIL/81.
- Ballena 6-nov 07:00 kids — FAIL/80.
- Aguacate 6-nov 13:30 comida_familia — FAIL/79.
- Ranas 6-nov 17:00 intermedio_1 — FAIL/83.
- Arena cantante 6-nov 17:45 intermedio_2 — PASS/94.
- Huesos bebé 7-nov 07:00 kids — FAIL/82.
- Hielo caliente 7-nov 13:30 comida_familia — FAIL/81.
- Pulpo sueños 7-nov 17:00 intermedio_1 — FAIL/72.
- Nubes pesan 7-nov 17:45 intermedio_2 — FAIL/78.

**Corrección del informe anterior:** Rayo globular y Arena cantante no tienen discrepancia de slot. El campo activo `hora` del horario es 17:45; `hora_original=19:00` conserva la hora histórica retirada. Nubes pesan también es 17:45. No se altera el JSON de horario.

- Total: 85 escenas; faltan 510 campos narrativos (seis por escena: `dramatic_beat`, `scene_function`, `causal_bridge_from_previous`, `question_state`, `reason_to_continue`, `new_information`); 75 escenas tienen SFX vacío.
- Ambiente está presente en 85/85 escenas y los prompts coinciden con el prompt_base en 85/85. Once proyectos tienen capa mapa y capa dato; Árboles no tiene ninguna y su narración mide 169 palabras (mínimo 170).
- Los doce tienen `approved_assets=[]`, `render_status=NOT_GENERATED` y no introducen rutas de assets. Todos tienen cortinilla de 6 s y duración total declarada de 84 s; los ganchos tienen máximo 5 palabras.
- El storyboard canónico de Árboles sigue tratando redes micorrícicas comunes y Karst et al. 2023; no hay desajuste temático. La variante `2026-11-05_inter-arboles-mito-respiran` en bloqueados es otro artefacto, no el storyboard canónico.
- Pulpo sueños mantiene el flag de fuente primaria discordante: `Octopus laqueus` frente a `Octopus insularis`.
- Copias bloqueadas con ID exacto: Rayo, Aguacate, Ranas, Arena, Huesos y Nubes. La copia `2026-11-05_comida-palomitas-explotan` es variante de nombre distinto; no se presume idéntica al canónico. No hay entradas de cola para los doce.
- Los snapshots de 8–11 nov registran procesamiento/publicación posterior para cuatro IDs: Palomitas (YT `zTP5akrGA9M`, TT/FB publicados); Ranas (YT `UBFuKBU3cx0`, TT publicado, FB programado); Aguacate (YT `nSS_q2tj2P0`, TT publicado, FB programado); Ballena (YT `wbFrlM2e_YE`, TT publicado, FB programado). Se clasifican `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; no se borran ni cancelan IDs. No hay `salidas/<project_id>/` exacto para los doce en el árbol actual.

### Backlog y estado documental

- `2026-11-18_dato-catorce-campos-hidrotermales` ya no está pendiente de QA: el JSON vigente contiene **FAIL/68**, siete checks con cuatro false y cuatro critical_flags. `ESTADO_EJECUCION.md` conserva correctamente `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; no se ejecutó validador estructural y su estado Grok devuelve 404.
- `2026-12-01_elefantes-huerfanos-integracion-social` fue añadido el 28-nov 10:56:08Z (04:56:08 CDMX) y actualizado con QA el 12:15:20Z (06:15:20 CDMX). El JSON conserva **FAIL/0**, flag `REVISION_INDEPENDIENTE_AUSENTE`; 8 escenas, 189 palabras, 78 s + 6 s = 84 s; slot 1-dic 07:00, sin `slot_cesta`. No se promovió.
- PAV1, Liquen y Rapaces conservan sus scores/statuses narrativos; las narraciones no cambiaron. Sus fuentes ahora muestran Crossref verificado. Los bloqueos de slot/QA que permanecen no se consideran resueltos por el cambio de fuente.
- Inventario de feature: 96 storyboards. No se repitieron QA PASS vigentes de narraciones sin cambios.

### Datos, plantillas y catálogo

- Fuente horaria actual en main: `data/horarios.json` actualizado 23-nov; ventanas 06:30–07:30 y 16:30–18:00; slot fijo 23:30 dato; 19:00 y 20–23 h se evitan. `feature/data/horarios.json` sigue en corte 9-nov.
- Los registros de feature están más atrasados: `temas_del_dia.json` hasta 28-oct, `rotacion.json` hasta 31-oct, `estilos_usados.json` hasta 28-oct, `publicaciones.json` hasta 31-oct. En main: temas hasta 28-oct, rotación hasta 21-nov, estilos hasta 21-nov y publicaciones (62 registros) hasta 24-nov; no hay publicación del 28-nov en ese ledger. `main/data/cola.json` está vacío pese a la carpeta anidada de Magnetismo. El snapshot de miniaturas del 21-nov registra una colisión histórica de 28-nov 17:00 (`gN6svdqe62Q` y `fcSNbU809ao`); no es lectura actual de Studio.
- El catálogo `scripts/estilos.json` contiene `stencil_banksy`; el prompt_base del storyboard de Llantas coincide literalmente con el catálogo. La rotación reciente no puede certificarse con `estilos_usados.json` por su antigüedad.
- `templates/storyboard_vertical.template.json` contiene el contrato 9:16/84 s, narrative_contract, campos dramáticos, mapa/dato y voz vigentes. `templates/storyboard.template.json` sigue siendo una plantilla heredada incompatible: 16:9, 120 s, `asset_filename`, `asset_type`, rutas de audio y `export.filename`, sin narrative_contract. `templates/grok_status.template.json` define el acuse individual `RECIBIDO_POR_GROK`.
- `investigacion/generadores_video/catalogo_actual.json` se generó el 31-oct y clasifica candidatos, no integraciones ni certificaciones. No se detectó evidencia de cambios oficiales nuevos de APIs que justificara una revisión externa en este corte.

### Pull requests y Actions

- PR #3 sigue OPEN/DRAFT, base main, head feature; su diff contiene **729 archivos**, incluidos 13 `data/*.json`, además de scripts, contratos y el workflow Grok. No está integrado; main no contiene el workflow de dispatch.
- PR #15 sigue OPEN contra feature; dos archivos. Su propuesta de `check_doi()` acepta HTTP 200 sin comprobar que `message.DOI` coincida con el solicitado, a diferencia del validador activo. No se fusionó.
- PR #14 sigue OPEN contra main; introduce `asset_filename` en ocho escenas y conserva QA histórico FAIL/82. PR #13 es un informe de auditoría, no un QA narrativo independiente. PR #4, #6 y #7–#9 siguen abiertos; #7–#9 son actualizaciones de dependencias de Actions, no cambios de selección editorial. No hubo merge.
- Kuroshio: run #26 `46173968948`, job `141068385310`, commit `aee512b2fe920c556569ad1610a331414f3f1a0b`, SUCCESS. Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`; salida `OK`; comprobación adicional `Expediente textual íntegro; medios no generados; publicación no autorizada.` No incluyó `--check-doi` ni ejecutó la suite de pruebas. Los blobs de storyboard, validador y workflow son idénticos entre el commit del run y HEAD de feature. Se actualizó `ESTADO_EJECUCION.md` para registrar run #26; su estado de promoción no cambia.
- Semgrep main: run #385 `46184971903`, commit `428cfda0dd529105b60bd103c86de8a7b6bfbb2f`, FAILURE. Log: `Findings: 37 (37 blocking)`; `Ran 361 rules on 1310 files: 37 findings.`; `##[error]Process completed with exit code 1.` Upload SARIF quedó skipped.
- CodeQL de PR #3 run `46185084571` terminó SUCCESS; no sustituye validador estructural, DOI ni QA narrativo.
- No hay ejecución reciente del dispatcher después del 1-nov. No se disparó workflow ni se enviaron payloads.

### Escrituras de esta pasada

- Actualizado y releído `proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/ESTADO_EJECUCION.md` con run #26; commit final del estado: `589b00a1446cf148e117d9e2481a2e3603e3f088`. El JSON fuente marca `VERIFICADO_FUENTE_PRIMARIA`; esto no equivale a Crossref/resolvedor y el run no ejecutó `--check-doi`.
- Este control se actualiza para corregir el conteo de Llantas (225, no 229) y las falsas discrepancias de horario de Rayo/Arena/Nubes (los slots activos son 17:45).
- No se modificaron `data/*.json`, storyboards, narraciones, claims, cola, bloqueados, estados Grok, workflow, secretos, permisos ni main. No se promovió, redispatchó, produjo ni publicó ningún paquete; no se generaron medios ni se consumieron créditos.


### Aclaraciones de validación estática

- En el storyboard canónico de Árboles, los `source_ids` están presentes y `narrative_contract` existe; sus dos fuentes DOI figuran como `VERIFICADO`, valor que no pertenece al conjunto canónico de estados `PENDIENTE` / `VERIFICADO_CROSSREF` / `VERIFICADO_RESOLVEDOR`. No se presume por ello verificación Crossref.
- El JSON vigente de `2026-11-18_dato-catorce-campos-hidrotermales` confirma FAIL/68: checks false en pregunta central, progresión, transiciones, giro y payoff; flags `PREGUNTA_CENTRAL_NO_RECONSTRUIBLE`, `SECUENCIA_DE_HALLAZGOS_SIN_PROGRESION_CAUSAL`, `GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO`, `CIERRE_RESUMEN_SIN_PAYOFF`. El estado anterior “pendiente” queda supersedido por el JSON actual.
- En Elefantes huérfanos, el JSON conserva FAIL/0 y `REVISION_INDEPENDIENTE_AUSENTE`; `reviewer_role=auditor_capcot_independiente` contradice la nota que dice que no se acreditó revisor independiente. No se cambió ese campo ni el QA; prevalece FAIL/0 y no se promueve.
- No hubo runtime local del repositorio. Las comprobaciones de Llantas y del lote 5–7 nov fueron estáticas; el run CI #26 solo validó Kuroshio y no se usa como sustituto para otros storyboards.


### Operador único — verificación incremental 2026-11-28 15:58 CDMX

- Radar incremental actualizado en `docs/briefs/2026-11-28_RADAR_CAPCOT.md`: cuatro candidatos primarios adicionales (ARN, electrolito de batería, cardiovesículas y agua superficial) y snapshot oficial Google Trends México de 229 tendencias. Seleccionados: 0; no se creó storyboard adicional porque 17:00 está ocupado por Mareo y 23:30 reservado por Animal-Tama.
- RSS científicos reintentados desde el lector: ScienceDaily ciencia/salud/espacio 400 `Unsupported content-type: application/xml`; Phys.org 400 `text/xml`; NASA 400 `application/rss+xml`; ESA 404; Nature 400 `application/rss+xml`; EurekAlert y SINC no accesibles; UNAM Global 400 `application/rss+xml`. Google Trends RSS: URL no accesible. El HTML oficial mostró 229 tendencias; las primeras 25 están dominadas por deportes, clima y entretenimiento, sin señal científica clara.
- DOI/Crossref: intento local `curl -fsS https://api.crossref.org/works/10.1038%2Fs42256-026-01321-w` terminó exactamente en `curl: (6) Could not resolve host: api.crossref.org`. Los cuatro candidatos nuevos conservan `PENDING_RESOLVEDOR`; no se marcaron como verificados.
- Validador estructural de Llantas: se intentó recuperar el repo para ejecución local mediante `git clone --depth 1 --branch feature/capcot-video-discovery-continuity`; error literal: `fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com`. Alternativa ejecutada: lectura de vuelta de código, storyboard, plantilla, workflow, inventario, cola y programación mediante GitHub Connector. Esto no ejecuta el validador real.
- CI existente #26 (`46173968948`) solo ejecutó `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`; no incluyó Llantas ni `--check-doi`. No se disparó workflow.
- Llantas permanece `NOT_DISPATCHABLE`: QA narrativo independiente PASS/90 y estructura estática completa; validador Python real pendiente, estado Grok 404, sin entrada plana. Main reserva el mismo slot 23:30 para Animal-Tama, con render.log 85.11 s y QA audiovisual PASS; el MP4 local referenciado no existe en el árbol GitHub. No se promovió ni redispatchó.
- Relectura de programación: Mareo conserva `fcSNbU809ao` en el plan del 28-nov 17:00 con `publishAt=2026-11-28T23:00:00Z`; `data/publicaciones.json` no contiene ese ID y no existe `data/historial_youtube.json` ni `data/programacion.json` en main. No se afirma lectura actual de YouTube Studio; no se canceló ni alteró la programación.
- No se modificaron `data/*.json`, storyboards, narraciones, claims, cola, estados Grok, workflow, secretos, permisos ni main. No se generaron medios ni se consumieron créditos.

## Corte incremental — 2026-11-28 17:56 CDMX
Esta sección supersede las conclusiones anteriores que describían el slot 23:30 como libre.

### Llantas — estado de preproducción
- proyectos/2026-11-28_llantas-hielo-albedo/storyboard.json permanece en proyectos; no existe copia plana en cola/entrada ni estado individual en cola/estado (404). Clasificación: NOT_DISPATCHABLE y RECEPCION_GROK_NO_CONFIRMADA.
- narrative_qa: PASS/90, review_basis=lectura_en_frio_solo_narracion, siete checks verdaderos y critical_flags=[]; no se repitió la auditoría narrativa porque la narración no cambió.
- Recuento con la expresión de palabras del validador: 234; siete escenas; 78 s de escenas + cortinilla de 6 s = 84 s. Voz es-MX-JorgeNeural, +7 %, pitch -2 Hz. Prompt base coincide con el catálogo; ambiente y SFX presentes por escena.
- Hallazgo estructural independiente: arco.hook_medias_res tiene ocho palabras, por encima del máximo de seis. La capa de mapa usa el bounding box global [-90, -180, 90, 180] con fuente; la escena de dato contiene 0.19 ± 0.14 mm w.e./día. No se reescribió narración ni se inventaron coordenadas.
- approved_assets=[]; export.render_status=NOT_GENERATED; sin rutas ni nombres de medios; publicacion.status=PENDIENTE_DECISION_GROK. El validador estructural real no se ejecutó en este run; el recuento manual no lo sustituye. Los estados de DOI guardados en el JSON no se trataron como una nueva verificación Crossref.

### Ocupación de main — 28 de noviembre
- 17:00: el plan semanal de main registra Mareo con video_id fcSNbU809ao y publishAt=2026-11-28T23:00:00Z (17:00 CDMX).
- 17:15: proyectos/2026-11-28_magnetismo-p-wave-eusi/programacion.json registra estado=programado_paquete y publish_at=2026-11-28T23:15:00Z. El storyboard referencia capsula.mp4 y frames que no aparecen en el árbol GitHub: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO. Ambos registros caen en la ventana 16:30–18:00; no se agregó un tercer contenido ni se canceló ninguno.
- 23:30: proyectos/2026-11-23_animal-tama/metadata.json conserva hueco=2026-11-28 23:30. render.log registra RENDER_OK de 85.11 s y qa_es.json registra 89.57 s. publishAt_utc y video_id están vacíos, pero el render preexistente basta para impedir redispatch. capsula.mp4 se referencia fuera del árbol GitHub: MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO.
- Por tanto, Llantas y Tama ocupan el mismo fecha_objetivo + slot_local 23:30 entre ramas: CONFLICTO_DE_SLOT_ENTRE_RAMAS y PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR. No promover ni duplicar.

### Backlog y lote histórico
- PAV1 (27 nov, 07:00): narrative_qa PASS/90; main ya tiene Microondas a las 07:00 con video_id nd0rs6iVy8E. Conflicto de slot entre ramas; fecha pasada; no promover.
- Registros intermareales (27 nov, 23:30): narrative_qa PASS/90; fecha pasada y sin entrada Grok confirmada; no promover.
- Líquen/cereales (30 nov, 17:00): narrative_qa PASS/93; lunes no preferido y sin validación estructural/DOI ejecutada en este run; NOT_DISPATCHABLE.
- Rapaces/clima (30 nov, 07:00): FAIL/82, critical flag GIRO_CIENTIFICO_NOMBRADO_PERO_NO_EXPLICADO; no promover.
- Elefantes huérfanos (1 dic, 07:00): FAIL/0, critical flag REVISION_INDEPENDIENTE_AUSENTE; no promover.
- Los doce IDs del lote 5–7 nov mantienen sus storyboards históricos; los doce estados individuales consultados devuelven 404. El último QA independiente registrado fue 2 PASS / 10 FAIL; no se repitió PASS ni se promovieron copias. No se encontraron entradas nuevas para esos IDs.
- cola/entrada conserva solo .gitkeep y la entrada anidada histórica del 9 nov; cola/bloqueados tiene 47 entradas y salidas 59. Ningún proyecto de este corte aparece en una salida nueva.

### Workflows, registros y límites de ejecución
- Trabajador de cola, run 46201806951: SUCCESS; log: “Cola vacía: sin trabajo”. No procesó proyectos.
- Runs de validación Kuroshio 46192743138 y 46192756148: SUCCESS, pero el log no contiene --check-doi; solo comprueba archivos, modo storyboard-only, approved_assets=[] y render_status=NOT_GENERATED. No acreditan DOI ni validan Llantas.
- capcot-grok-dispatch.yml sigue escuchando pushes a cola/entrada/*.json (profundidad plana) y workflow_dispatch; no se disparó. La lista de nombres de secretos no pudo consultarse; no se declara que GROK_WEBHOOK_URL o GROK_WEBHOOK_TOKEN falten y no se leyeron valores.
- data/horarios.json de main es la referencia vigente (actualizado 23 nov: ventanas activas 06:30–07:30 y 16:30–18:00, prueba 13:00–14:30 y slot fijo 23:30). La copia de feature está fechada 9 nov. En feature, publicaciones/rotación llegan a 31 oct y temas_del_dia a 28 oct; en main, publicaciones llega a 24 nov y rotación a 21 nov. No se modificó ningún data/*.json. El reconciliador registro_editorial.py se inspeccionó, pero no se ejecutó localmente por la limitación de DNS del entorno.
- El head de main avanzó a 289bf3677fce; contiene 22 propuestas futuras de parapsicología para 7–24 dic (00:30/01:30). Se mantienen como propuestas de main, no seleccionadas ni producidas por este operador; no afectan los slots del 28 nov.
- Issue CAPCOT #16 sigue abierto para 17 MP4, diez resubidas TikTok y Pancho EN. No se generaron medios ni se hicieron publicaciones, reenvíos o mensajes externos.


## Ejecución incremental — 28-nov-2026 19:56 CDMX

- **CAPCOT feature:** cabeza observada `a6617ae87dc4853ce06ec75920a6a743f8589d85`; el único commit posterior al corte anterior cambió `data/endscreens_rotacion.json` (lectura solamente; este run no modificó `data/*.json`). Main observado en `1ea484a22588fb148e0a90c3bcabf7096fe255db`.
- **Slot nuevo:** se verificó que `2026-12-02 07:00` no está ocupado por proyecto, cola, salida, publicación ni programación en main o feature. La ventana `manana` 06:30–07:30 marca miércoles como día preferente. El tema minería/PM2.5 no aparece en los 39 registros de rotación; `atlas_antiguo` no aparece en esa rotación. `data/estilos_usados.json` en main tiene solo 15 registros y termina el 10-nov, por lo que es menos reciente que `data/rotacion.json`.
- **EJECUTADO Y VERIFICADO:** creado `proyectos/2026-12-02_mineria-pm25-regional/storyboard.json`, commit `6d39e5ab756fe4608bba295c76c1d4cae05d8a00`. Lectura de vuelta confirma 8 escenas, 188 palabras, 78 s + 6 s = 84 s, voz `es-MX-JorgeNeural` +7%/-2Hz, prompt base `atlas_antiguo`, mapa global sin pines, capa de dato, `approved_assets=[]`, `render_status=NOT_GENERATED`, `publicacion.status=PENDIENTE_DECISION_GROK`, ausencia de `narrative_qa` y ausencia de nombres/rutas de assets.
- **Fuente:** Nature/Scientific Reports, DOI `10.1038/s41598-026-81164-y`, publicación 28-nov-2026. La ficha editorial primaria presenta el DOI y el resumen; la apertura directa redirigió a autenticación. Crossref/resolvedor no se recuperó directamente; el estado permanece `PENDING_CROSSREF`.
- **No promoción:** el validador estructural real no se ejecutó. Se intentó clonar el repo para ejecutar el script, pero el entorno devolvió literalmente `fatal: unable to access 'https://github.com/marcojpad-hash/capcot-capsulas-imaginantes.git/': Could not resolve host: github.com`. No se disparó workflow como alternativa. QA narrativo independiente no realizado. No se creó cola ni estado Grok.
- **Recepción:** `cola/estado/2026-12-02_mineria-pm25-regional.json` no existe (404); registrar `RECEPCION_GROK_NO_CONFIRMADA`. Estado `NOT_DISPATCHABLE`: faltan QA PASS, validador estructural, DOI/Crossref y recibo individual; el workflow actual selecciona entradas planas de `cola/entrada/*.json`, no este borrador bajo `proyectos/`.
- **Tendencias:** los errores de RSS se detallan en el radar actualizado. Google Trends RSS no fue accesible; el HTML oficial de últimas 24 h no mostró una señal científica/natural admisible entre los primeros resultados visibles.
- **No duplicar:** Llantas sigue en conflicto con la producción preexistente de Tama en main para 28-nov 23:30; no se redispatchó. Liquen conserva QA PASS/93, pero `sources[0].verification_status=VERIFICADO_CROSSREF` y `trend_source.status=PENDING_CROSSREF` son campos inconsistentes que requieren reconciliación documental; no se promovió. Rapaces sigue FAIL/82 y Elefantes FAIL/0.
- **Límites:** no se modificaron `data/*.json`, main, cola, estados Grok, secretos, permisos, publicaciones ni medios.



## Semgrep — verificación de CI posterior al corte

- Run `46211844205`, job `141187089840`, sobre main `1ea484a22588fb148e0a90c3bcabf7096fe255db`: **FAIL por findings**, no por indisponibilidad del runner.
- Comando: `semgrep scan --config p/default --config p/python --sarif --output semgrep.sarif --error`.
- Resultado del log: 1,539 archivos rastreados, 361 reglas, 37 archivos mayores de 1 MB omitidos y **39 findings bloqueantes**; el proceso terminó con código 1.
- El paso de carga SARIF quedó `skipped`; no se obtuvo artefacto SARIF de ese run. No se modificó main ni se intentó eludir los findings.
- PR #3 continúa `open`, draft=true, mergeable=false; no se fusionó.
- Cabeza de feature antes de esta corrección: `69bbd8b314bf0b51859033e4bc31fb144a361ddb`. Borrador `2026-12-02_mineria-pm25-regional` creado en commit `6d39e5ab756fe4608bba295c76c1d4cae05d8a00`. Esta corrección de bitácora se lee de vuelta en el commit actual. El registro de control y radar también fueron actualizados en feature y leídos de vuelta.



## Resolución DOI — error literal conservado

Para `10.1038/s41598-026-81164-y` se intentaron el resolvedor DOI y el endpoint de Crossref:

- `https://doi.org/10.1038/s41598-026-81164-y` → `URL ... is not accessible via this tool.`
- `https://api.crossref.org/works/10.1038%2Fs41598-026-81164-y` → `URL ... is not accessible via this tool.`
- La apertura directa de la ficha de Nature devolvió HTTP 500 al redirigir a autenticación.

La ficha primaria indexada sí muestra título, fecha y DOI; eso no sustituye la verificación del resolvedor. Se conserva `PENDING_CROSSREF`; no se promueve el storyboard.

## Corte operativo adicional — 28-nov-2026, 21:57 CDMX

### Cambios y fuentes de verdad
- HEAD de feature al iniciar este corte: `4397f2a86692ade1a9c1e9f8767c610fd52f35f1`; el cambio posterior al último control fue solo `data/endscreens_rotacion.json`, leído sin modificar.
- HEAD de main consultado: `789e677d8843f7bda8b5ed8cd2c55bcaee109d8e`. Incluye diez paquetes de montaje bilingües de «Tiempo cíclico» para 7–12 dic; se inspeccionaron como contenido de main y no se tocaron.
- La parrilla de main `planes/2026-11-29_semana.md` contiene reservas exactas que no figuraban en el corte anterior: 30-nov 07:00 Tiresias; 1-dic 07:00 Odiseo; 2-dic 07:00 Odín. Por tanto, los borradores de feature Rapaces, Elefantes y Minería en esos mismos fecha+slot quedan con **CONFLICTO_DE_SLOT_ENTRE_RAMAS**.
- Lichen 30-nov 17:00 no tiene colisión exacta con main (main lista 18:00 ese día); no se confunde coincidencia de ventana con coincidencia de `slot_local`.
- En main, `2026-11-28_magnetismo-p-wave-eusi` existe en `proyectos/` y en `cola/entrada/`, con `programacion` 17:15 y estado `programado_paquete`: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se duplicó.
- Tama reitera la reserva `hueco=2026-11-28 23:30`; Llantas/albedo mantiene **CONFLICTO_DE_SLOT_ENTRE_RAMAS**. No se afirma publicación confirmada: `publishAt_utc=null` en su metadata.

### Estado de los proyectos recientes
| Proyecto | QA existente | Compuerta / slot | Clasificación |
|---|---|---|---|
| `2026-11-28_llantas-hielo-albedo` | PASS/90, sin cambio narrativo | 23:30 reservado por Tama en main; estado Grok 404 | NOT_DISPATCHABLE; conflicto de slot |
| `2026-11-30_liquen-gen-cereales` | PASS/93, sin cambio narrativo | 17:00 sin colisión exacta; revisión estructural manual detecta ausencia de capa dato/gráfico y al menos una escena sin SFX no vacío; validador real no ejecutado para este ID; estado Grok 404 | NOT_DISPATCHABLE; corregir estructura sin reescribir claims |
| `2026-11-30_rapaces-clima-reino-unido` | FAIL/82 | 07:00 ocupado por Tiresias en main; estado Grok 404 | NOT_DISPATCHABLE; FAIL + conflicto |
| `2026-12-01_elefantes-huerfanos-integracion-social` | FAIL/0, `REVISION_INDEPENDIENTE_AUSENTE` | 07:00 ocupado por Odiseo en main; estado Grok 404 | NOT_DISPATCHABLE; FAIL + conflicto |
| `2026-12-02_mineria-pm25-regional` | Sin narrative_qa | 07:00 ocupado por Odín en main; DOI continúa PENDING_CROSSREF; estado Grok 404 | NOT_DISPATCHABLE; QA y DOI pendientes + conflicto |
| `2026-12-01_diversidad-resiliencia-bosques` | Sin narrative_qa; el investigador no la crea | 17:00 libre en la parrilla exacta de main; storyboard leído de vuelta, 196 palabras, 8 escenas, 84 s | Borrador nuevo; NOT_DISPATCHABLE hasta QA independiente y validador |

### Lote canónico 5–7 nov
- Se mantiene el alcance de **12 IDs canónicos** definido en la tabla de este control (Venus PASS/88 y Arena cantante PASS/94; diez FAIL). No se confunden con las 19 referencias/variantes que aparecen en el archivo histórico de coordinación.
- El árbol actual sigue sin `cola/estado/`; los doce estados individuales permanecen en **RECEPCION_GROK_NO_CONFIRMADA**. No se repitió QA, no se reescribió narración y no se creó ninguna entrada de cola.

### CI, workflow y handoff
- Feature run `46192756148`, job `141127085460`: éxito solo para Kuroshio; ejecutó `validar_storyboard.py` sin `--check-doi`. No valida Llantas, Lichen ni los demás proyectos.
- Main worker run `46201806951`, job `141155503966`: éxito; log `sin trabajo en cola`.
- El validador actual separa `--structural-only` de `--check-doi`; el primero no autoriza handoff. No se ejecutó workflow ni se promovió ningún storyboard. Un push a `cola/entrada/*.json` activaría el dispatcher; por eso no se escribió allí ni se envió payload.
- La consulta de metadatos de secretos no estuvo disponible mediante el conector. No se leyeron ni modificaron valores o permisos.

### Resultado del corte
- Un storyboard textual nuevo creado y verificado; radar y control actualizados.
- Cero medios, renders, programación o publicaciones creados por este run. No se alteraron `data/*.json`, main, estados Grok, secretos ni permisos.

### Precisión de compuerta — borrador 1-dic 17:00
- La lectura de vuelta del storyboard está verificada; **el validador estructural real no se ejecutó**. El prechequeo manual confirmó 196 palabras, 8 escenas, 78 s de escenas + 6 s de cortinilla, bounds globales válidos, capa de dato y cierre exacto.
- Intento de recuperación local del script: `container.download` devolvió literalmente `ERROR: download failed because url not viewed in conversation before.`; el acceso raw desde el contenedor tampoco estuvo disponible. No se disparó CI ni workflow porque el contrato prohíbe activarlos en este corte.
- El storyboard conserva `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; QA narrativo independiente y validador estructural siguen pendientes. La verificación DOI se mantiene separada y respaldada por el radar anterior.
