# Estado de ejecución — 2026-11-18_dato-kuroshio-puente-atmosferico

- Fecha de actualización: 2026-11-18
- Rama: `feature/capcot-video-discovery-continuity`
- Etapa: PREPRODUCCIÓN TEXTUAL
- Estado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`
- Medios: `NO_GENERADOS`
- Render: `NOT_GENERATED`
- Assets aprobados: ninguno
- Publicación/programación: no autorizada; pendiente de decisión de Grok.

## Archivos presentes
- `storyboard.json`
- `fuentes.md`

## Comprobaciones registradas
- Lectura en frío de narración: PASS, 90/100; siete checks verdaderos y sin banderas críticas.
- Estructura narrativa: 8 escenas, 222 palabras de narración, 84 segundos incluyendo cortinilla.
- Comprobación estructural equivalente en JavaScript contra el contrato visible del validador: 0 errores y 0 avisos.
- Fuente primaria: artículo de Nature Geoscience publicado el 17-11-2026. DOI visible tanto en la página editorial como en el PDF oficial: `10.1038/s41561-026-02139-2`.
- El resolvedor independiente Crossref/doi.org no se confirmó en esta ejecución; no se declara verificado por ese mecanismo.
- Regiones del mapa tomadas de las cajas de análisis publicadas en la figura 1; representadas como regiones delimitadas, no como pines ni trayectorias.

## Pendiente bloqueante
- CI posterior ya ejecutó la validación estructural: workflow run `44417215473` (`CAPCOT — validar preproducción Kuroshio`), commit `f78ab7bc9d312e4b4b87903099707b6e2b0685d1`, 2026-11-18 17:02:47–17:03:06 UTC. Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`. Resultado: `OK`, salida 0.
- El comando no incluyó `--check-doi`; Crossref no fue verificado en esa ejecución. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`.
- No existe `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json`: `RECEPCION_GROK_NO_CONFIRMADA`.
- No copiar a `cola/entrada` ni emitir handoff mientras el DOI siga pendiente.

## Alcance
Este expediente es solo preproducción textual. No se han generado imágenes, audio, video ni publicaciones.


## Actualización de auditoría — 19-nov-2026

La ejecución CI indicada arriba corrige la anotación anterior de validación pendiente. El validador acepta la capa de mapa con regiones delimitadas válidas; no exige puntos si hay regiones válidas. La conclusión anterior de FAIL por `puntos=[]` no coincide con el código vigente ni con el run exitoso. La compuerta que permanece abierta es la resolución independiente del DOI y la ausencia de recepción formal de Grok.

## Actualización de auditoría — 20-nov-2026

Se releyeron las ejecuciones posteriores que no estaban reflejadas en la nota anterior:

- **Run #3:** `44617395667`; commit `369d0da1007f6b2eafd3502bd369c4284d3acee1`; creado `2026-11-19T21:18:16Z`; comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`; paso **Validar storyboard textual**: `OK`, salida 0.
- **Run #4 (más reciente):** `44617431497`; commit `b399dda95661b2e134a24c99d9ede803f597f1bb`; creado `2026-11-19T21:18:28Z`; mismo comando exacto; paso **Validar storyboard textual**: `OK`, salida 0. El paso de expediente también terminó con `Expediente textual íntegro; medios no generados; publicación no autorizada.`.

Ninguno de los dos comandos incluyó `--check-doi`. Estos runs confirman la validación estructural del storyboard en esos commits; no confirman Crossref/resolvedor ni levantan el bloqueo DOI. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`. El estado permanece `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; no se copia a cola ni se emite handoff.


## Actualización de auditoría — 20-nov-2026 (run #5)

- Workflow: `CAPCOT — validar preproducción Kuroshio`.
- Run: `44824370570`; creado `2026-11-20T21:54:11Z`; resultado `success`.
- Commit ejecutado: `6b764c5328f1b2ac9641e8959c487b41927eb180`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Log del paso **Validar storyboard textual**: `OK`, salida 0.
- Log del paso de expediente: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El comando no incluyó `--check-doi`. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`.
- Comparación de blobs entre el commit ejecutado y la rama actual: storyboard `2046152ade90fffaf9527d180e13cc5f6009fb60`, validador `28e3d600431b92d7bd0eca94f34d4ff5867c9cbf`, workflow `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; los tres permanecen idénticos, por lo que el resultado estructural sigue aplicando al contenido vigente.
- No existe `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json`: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado sin cambio: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No se copia a cola ni se emite handoff.


## Actualización de auditoría — 20-nov-2026 (run #6)

- Workflow: `CAPCOT — validar preproducción Kuroshio`; run `44828326509`, job `136606531020`, resultado `success`, creado `2026-11-20T22:21:50Z`.
- Commit ejecutado: `4afd38844d615aeb18f68a9c7d61c21182ac9a91`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Log del paso **Validar storyboard textual**: `OK`, salida 0. El paso de expediente terminó con `Expediente textual íntegro; medios no generados; publicación no autorizada.`.
- El comando no incluyó `--check-doi`. El DOI `10.1038/s41561-026-02139-2` sigue `PENDIENTE_RESOLVEDOR`; el run confirma estructura, no Crossref.
- En el corte del run #6, los blobs del storyboard y del validador coincidían con la rama entonces vigente. El run posterior se documenta abajo; el validador actual cambió respecto del ejecutado en ese run, por lo que no se afirma validación con el hash actual. No se promueve ni se copia a cola.


## Actualización de auditoría — 21-nov-2026 (run posterior, revisión de obsolescencia)

- Workflow: `CAPCOT — validar preproducción Kuroshio`; run `44832382024`, job `136620265585`, resultado `success`.
- Commit ejecutado: `30d0d5840a21388d8b45978c9ea4bab4fbda7bb9`; log de checkout: `HEAD is now at 30d0d58 Record latest Kuroshio structural CI run without DOI validation`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Paso **Validar storyboard textual**: `OK`, salida 0. Paso de expediente: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El comando no incluyó `--check-doi`; el DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`.
- Comparación de blobs: storyboard del commit y actual = `2046152ade90fffaf9527d180e13cc5f6009fb60`; workflow = `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; validador del run = `28e3d600431b92d7bd0eca94f34d4ff5867c9cbf`; validador actual = `50335bb620ea5b0fad395af71c0f0c764cf9b067`.
- El validador actual cambió: encapsula la validación de puntos y añade coordenadas ecuatoriales RA/Dec. El mapa de este storyboard usa regiones terrestres delimitadas (35–45°N; 140–170°E y 35–45°N; 50–80°W), no puntos celestes; el cambio observado no parece afectar este caso, pero no existe una ejecución CI con el hash actual del validador.
- Estado conservado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. La validación del run posterior acredita la versión anterior del validador; no acredita Crossref ni elimina el bloqueo DOI. No se copia a cola ni se emite handoff.


## Actualización de auditoría — 22-nov-2026 (run #11; supersede la nota de obsolescencia del 21-nov)

- Workflow: `CAPCOT — validar preproducción Kuroshio`; run `44951621909`, job `136990599397`, resultado `success`, creado `2026-11-21T21:27:24Z`.
- Commit ejecutado: `ed8659ec7184d51cdd84d3575a5ac57c1595ce2c`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Paso **Validar storyboard textual**: `OK`, salida 0. Paso de expediente: `Expediente textual íntegro; medios no generados; publicación no autorizada.`.
- Comparación de blobs entre el commit del run y la rama actual al corte de esta actualización: storyboard `2046152ade90fffaf9527d180e13cc5f6009fb60`, validador `50335bb620ea5b0fad395af71c0f0c764cf9b067`, workflow `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; los tres coinciden. Por tanto, el run sí acredita la validación estructural del storyboard con el validador vigente.
- El comando **no** incluyó `--check-doi`; no acredita Crossref. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR` y bloquea la promoción.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue sin existir: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado conservado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff.


## Reejecución CI posterior observada — run #45075532329

- Fecha de ejecución: `2026-11-22T22:03:34Z`.
- Commit validado: `25e1ecfc96faf9a40f86a9feb0e30af90d9d608b`.
- Job: `137371796752`.
- Comando estructural exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal: `OK`.
- Comprobación adicional del mismo job: `approved_assets=[]`, `export.render_status=NOT_GENERATED`; salida literal: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El run **no ejecutó `--check-doi`**. Por tanto, no acredita Crossref ni resolución DOI; el bloqueo DOI permanece.
- Es una reejecución del mismo commit/archivos ya validados en el run #44951621909; no cambia el estado editorial ni autoriza promoción.



## Revalidación CI — 24-nov-2026 (run #45477532530)

- Workflow: `CAPCOT — validar preproducción Kuroshio`; run `45477532530`, job `138741609287`, resultado `success`.
- Inicio: `2026-11-24T20:07:58Z`; finalización: `2026-11-24T20:08:16Z` (14:07:58–14:08:16 CDMX).
- Rama: `feature/capcot-video-discovery-continuity`.
- Commit ejecutado: `08d5cc016d69c59b5ad1f0aae0b2e3dbb50e14c3`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del validador: `OK`, salida 0. El paso adicional comprobó `production_mode=storyboard_only`, `approved_assets=[]` y `export.render_status=NOT_GENERATED`; salida literal: `Expediente textual íntegro; medios no generados; publicación no autorizada.`.
- El comando no incluyó `--check-doi`; no acredita Crossref. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`.
- Comparación de blobs entre el commit ejecutado y la rama vigente: storyboard y `scripts/validar_storyboard.py` idénticos; `.github/workflows/validar-kuroshio.yml` idéntico. La validación aplica al contenido actual de este expediente.
- El log no ejecutó `tests/test_validar_storyboard_textual.py`; no se declara suite de pruebas ejecutada.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue ausente: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado conservado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff mientras el DOI siga pendiente.


## Revalidación CI posterior — 24-nov-2026 (run #45500710272)

- Workflow: `CAPCOT — validar preproducción Kuroshio`.
- Run: `45500710272`; job: `138822927244`; resultado: `success`.
- Inicio: `2026-11-24T22:24:55Z`; finalización: `2026-11-24T22:25:06Z` (16:24:55–16:25:06 CDMX).
- Rama y commit ejecutados: `feature/capcot-video-discovery-continuity`, `ba92e02ac0076041a32ca809f91cc3e2d4cb89bf` (HEAD vigente al corte).
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del validador: `OK`, salida 0. No se usó `--structural-only`.
- El paso adicional comprobó `production_mode=storyboard_only`, `approved_assets=[]` y `export.render_status=NOT_GENERATED`; resultado literal: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El comando **no** incluyó `--check-doi`. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`; Crossref no está acreditado y continúa bloqueando la promoción.
- El run no ejecutó la suite `tests/test_validar_storyboard.py`.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue ausente: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado conservado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff.

## Revalidación CI posterior — 2026-11-24

- Run más reciente localizado para este storyboard: [45502897065](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/45502897065).
- Commit ejecutado: `82db8f2aa2d6c58bb80a93b82a804fcc4df453c9` (`docs: registrar CI Kuroshio #45500710272 y bloqueo DOI`).
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado del validador: `OK`; el chequeo posterior confirmó `approved_assets=[]` y `export.render_status=NOT_GENERATED`.
- Comparación de blobs entre el commit del run y el HEAD actual de feature: storyboard `2046152d4cf918f6a3a3908c9a050a92f47c77a0` y validador `50335d4b0d4d7b85f36d0ad2d1c13ed11a87c0df` sin cambios. La validación estructural sigue aplicando al contenido actual.
- El comando **no** incluyó `--check-doi`; no acredita consulta Crossref ni verificación DOI. DOI permanece `PENDIENTE_RESOLVEDOR`.
- Este run sustituye a `45500710272` como última ejecución CI documentada. No cambia narrativa, claims ni decisión editorial. Kuroshio permanece fuera de cola y no apto para promoción hasta completar DOI.


## Revalidación CI posterior — 2026-11-25 (run #45705919466)

- Workflow: `CAPCOT — validar preproducción Kuroshio`.
- Run: [45705919466](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/45705919466); conclusión GitHub: `success`; job: `139527737115`, conclusión `success`.
- Inicio registrado: `2026-11-25T21:36:40Z` (15:36:40 CDMX).
- Rama/commit ejecutados: `feature/capcot-video-discovery-continuity`, `331cd68451a77894004866151bfa0474b32da97c`.
- Comando exacto definido por el workflow en ese commit: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- El comando no incluyó `--check-doi`; por tanto, este run no acredita Crossref ni verificación DOI.
- Comparación de blobs en el commit ejecutado y HEAD vigente: storyboard `2046152d4cf918f6a3a3908c9a050a92f47c77a0` y `scripts/validar_storyboard.py` `50335d4b0d4d7b85f36d0ad2d1c13ed11a87c0df` permanecen idénticos. La validación estructural del run aplica al contenido actual.
- El endpoint de logs no devolvió texto legible en esta auditoría; se registra únicamente el resultado verificable de GitHub (`success`), sin inventar stdout literal.
- No se encontró una ejecución posterior de este workflow para Kuroshio en el inventario reciente de Actions.
- Bloqueo conservado: DOI `10.1038/s41561-026-02139-2` = `PENDIENTE_RESOLVEDOR`. Estado: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff.

## Actualización de auditoría — 2026-11-27 15:37 CDMX

La afirmación anterior de que no existía una ejecución posterior a `45705919466` queda **SUPERSEDIDA** por la siguiente ejecución posterior, localizada en GitHub Actions:

- Run: `45898334232`
- Workflow: `.github/workflows/validar-kuroshio.yml`
- Inicio: `2026-11-26T21:28:04Z`
- Fin: `2026-11-26T21:28:15Z`
- Rama: `feature/capcot-video-discovery-continuity`
- Commit ejecutado: `8461bf23dcb99562340d751ebbbfb2731a085524`
- Job: `Validar storyboard textual` (`140177699026`)
- Resultado del run/job: `success`
- Comando literal ejecutado: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`
- Salida literal relevante: `OK`
- Salida adicional: `Expediente textual íntegro; medios no generados; publicación no autorizada.`

**Alcance exacto:** el comando no incluye `--check-doi`. Acredita la validación estructural/textual que ejecutó ese workflow; no acredita consulta Crossref ni resolución independiente del DOI.

La comparación de blobs entre el commit del run y el HEAD actual de esta rama confirma que no cambiaron desde esa ejecución:
- `proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`: `2046152ade90fffaf9527d180e13cc5f6009fb60`
- `scripts/validar_storyboard.py`: `72b0e3e9ad7f9cd9a436be86880cedc6889f3e35`
- `.github/workflows/validar-kuroshio.yml`: `e8151c8eb1ee5a0893f3f800f4c625887427ecde`

La fuente primaria conserva `doi_verification_status=DOI_VISIBLE_EN_PAGINA_EDITORIAL_Y_PDF; RESOLVEDOR_CROSSREF_NO_CONFIRMADO`. Por tanto, el DOI continúa pendiente y el estado documental sigue siendo **BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION**. No se modifica la narración, los claims, el estado Grok ni la decisión editorial.


## Revalidación CI posterior — run #23 (27-nov-2026)

- Workflow: `.github/workflows/validar-kuroshio.yml`.
- Run: `46073709847`; job: `140756420589`; conclusión: `success`.
- Rama: `feature/capcot-video-discovery-continuity`.
- Commit ejecutado: `2b8a289d752eb5b5c1a53f2af3e636b136abfa0c`.
- Inicio: `2026-11-27T21:58:40Z` (15:58:40 CDMX).
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del validador: `OK`.
- Comprobación adicional del contrato de preproducción: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- **No se ejecutó `--check-doi`**. Este run acredita validación estructural, no resolución Crossref/doi.org.
- La comparación del commit del run con el HEAD actual `35f59a22ac1cf65c0479dabf88eb2f3d49ba7c0c` muestra que los cambios posteriores se limitaron a `docs/briefs/2026-11-27_CONTROL_COLA.md`; no cambiaron el storyboard, el validador ni este workflow. Los blobs del storyboard, validador y workflow siguen siendo los registrados arriba.
- El DOI `10.1038/s41561-026-02139-2` conserva `DOI_VISIBLE_EN_PAGINA_EDITORIAL_Y_PDF; RESOLVEDOR_CROSSREF_NO_CONFIRMADO`. Estado final: **BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION**.

No se modifican narración, claims, `data/*.json`, estado Grok ni decisión editorial.


## Revalidación CI posterior — 2026-11-27 (run #24)

- Workflow: `.github/workflows/validar-kuroshio.yml` — `CAPCOT — validar preproducción Kuroshio`.
- Run: `46076761978`; job: `140766191962`; conclusión: `success`.
- Inicio: `2026-11-27T22:27:35Z` (16:27:35 CDMX); fin: `2026-11-27T22:27:46Z`.
- Rama: `feature/capcot-video-discovery-continuity`.
- Commit ejecutado: `53ad156371717984ad8ed701099dc2bb79a4bfe3`.
- Comando exacto: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del paso de validación: `OK`, salida 0. Comprobación adicional: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El comando no incluyó `--check-doi`; acredita validación estructural/textual, no resolución Crossref/doi.org. El DOI `10.1038/s41561-026-02139-2` permanece `PENDIENTE_RESOLVEDOR`.
- Comparación de blobs entre el commit ejecutado y el HEAD actual `2f49e05c5817d8846a043d8205b51f580a6ebb5f`: storyboard `2046152ade90fffaf9527d180e13cc5f6009fb60`, validador `72b0e3e9ad7f9cd9a436be86880cedc6889f3e35` y workflow `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; los tres blobs son idénticos. El resultado estructural sigue aplicando al contenido actual.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue en 404: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado sin cambio: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No se copia a cola ni se emite handoff mientras el DOI siga pendiente.
## Revalidación CI posterior — 2026-11-28 (run #26)

- Workflow: `.github/workflows/validar-kuroshio.yml` — `CAPCOT — validar preproducción Kuroshio`.
- Run: [46173968948](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46173968948); run number `26`; conclusión GitHub: `success`.
- Job: `Validar storyboard textual` (`141068385310`); conclusión: `success`.
- Inicio: `2026-11-28T18:05:44Z` (12:05:44 CDMX).
- Rama y commit ejecutados: `feature/capcot-video-discovery-continuity`, `aee512b2fe920c556569ad1610a331414f3f1a0b`.
- Comando literal: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal: `OK`.
- Comprobación adicional literal: `Expediente textual íntegro; medios no generados; publicación no autorizada.`
- El comando **no** incluyó `--check-doi` y el workflow no ejecutó `tests/test_validar_storyboard_textual.py`; por tanto, este run acredita la validación estructural/textual del storyboard, no la consulta Crossref ni la ejecución de la suite de regresión DOI.
- Comparación de blobs entre el commit ejecutado y el HEAD actual de feature `6f25ed1c10742f1971202a76ca01c771f34360df`: storyboard `2046152ade90fffaf9527d180e13cc5f6009fb60`, `scripts/validar_storyboard.py` `f14ce4d8e7b9fa9afe8d8fa479f60dfda0776e15` y workflow `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; los tres son idénticos. La validación estructural del run aplica al contenido actual de Kuroshio.
- El storyboard actual marca `10.1038/s41561-026-02139-2` como `VERIFICADO_FUENTE_PRIMARIA`. Ese estado acredita la página primaria, pero no equivale a `VERIFICADO_CROSSREF` ni a `VERIFICADO_RESOLVEDOR`; como el run no usó `--check-doi`, la resolución DOI automatizada sigue sin acreditarse.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue ausente: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado sin cambio: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff mientras el DOI siga pendiente.



## Revalidación CI posterior — 2026-11-28 (run #28)

- Workflow: `CAPCOT — validar preproducción Kuroshio` (`.github/workflows/validar-kuroshio.yml`).
- Run: [46192756148](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46192756148); job `141127085460`; conclusión GitHub: `success`.
- Inicio: `2026-11-28T21:40:12Z` (15:40:12 CDMX).
- Rama: `feature/capcot-video-discovery-continuity`.
- Commit ejecutado: `589b00a1446cf148e117d9e2481a2e3603e3f088`.
- Comando literal: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del validador: `OK`, salida 0.
- Comprobación adicional literal: `Expediente textual íntegro; medios no generados; publicación no autorizada.` El paso comprobó `production_mode=storyboard_only`, `approved_assets=[]` y `export.render_status=NOT_GENERATED`.
- El comando **no** incluyó `--check-doi`; no acredita Crossref ni resolución independiente del DOI. Tampoco ejecutó la suite `tests/test_validar_storyboard_textual.py`.
- Comparación entre el commit del run y el HEAD vigente `4047735c67b21ea7c2d3974fc60d9db95618e223`: no hay cambios en el storyboard de Kuroshio, `scripts/validar_storyboard.py` ni `.github/workflows/validar-kuroshio.yml`; el resultado estructural sigue aplicando al contenido actual.
- El DOI `10.1038/s41561-026-02139-2` conserva `PENDIENTE_RESOLVEDOR` para la compuerta Crossref/doi.org. La marca de fuente primaria no sustituye esa verificación.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue ausente: `RECEPCION_GROK_NO_CONFIRMADA`.
- El estado documental previo no reflejaba este run #28. Se actualiza esta bitácora; el estado permanece `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff mientras el DOI siga pendiente.


## Revalidación CI posterior — 2026-11-29 (run #29)

- Workflow: `.github/workflows/validar-kuroshio.yml` — `CAPCOT — validar preproducción Kuroshio`.
- Run: [46314590907](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46314590907); run number `29`; conclusión GitHub: `success`.
- Job: `Validar storyboard textual` (`141508472658`); conclusión: `success`.
- Inicio: `2026-11-29T21:52:46Z` (15:52:46 CDMX); fin: `2026-11-29T21:52:57Z`.
- Rama: `feature/capcot-video-discovery-continuity`.
- Commit ejecutado: `258d3f39519c83d7095aec75859e557d6c713893`.
- Comando literal: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal del paso de validación: `OK` (salida 0).
- El comando **no** incluyó `--check-doi`; acredita validación estructural/textual, no consulta Crossref ni resolución independiente del DOI. El DOI `10.1038/s41561-026-02139-2` permanece pendiente para la compuerta DOI.
- Comparación de blobs entre el commit del run y el HEAD actual de feature: storyboard `2046152ade90fffaf9527d180e13cc5f6009fb60`, validador `f14ce4d8e7b9fa9afe8d8fa479f60dfda0776e15` y workflow `e8151c8eb1ee5a0893f3f800f4c625887427ecde`; los tres son idénticos. El resultado estructural del run aplica al contenido actual.
- Warnings observados, sin fallo del job: `[DEP0040] DeprecationWarning: The \`punycode\` module is deprecated` y `Node.js 20 is deprecated` para actions/checkout@v4 y actions/setup-python@v5.
- `cola/estado/2026-11-18_dato-kuroshio-puente-atmosferico.json` sigue en 404: `RECEPCION_GROK_NO_CONFIRMADA`.
- Estado sin cambio: `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`. No copiar a cola ni emitir handoff mientras el DOI siga pendiente.


## Revalidación CI posterior — 2026-11-30 (run #30)

- Workflow: `.github/workflows/validar-kuroshio.yml` — `CAPCOT — validar preproducción Kuroshio`.
- Run: [46526348748](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/actions/runs/46526348748); run number `30`; job `142228281231`; conclusión: `success`.
- Inicio: `2026-11-30T22:22:02Z` (16:22:02 CDMX).
- Rama y commit: `feature/capcot-video-discovery-continuity`, `c4542dd74621a40a99f31a9e04a906bc81674219`.
- Comando literal: `python scripts/validar_storyboard.py proyectos/2026-11-18_dato-kuroshio-puente-atmosferico/storyboard.json`.
- Resultado literal: `OK` (salida 0). El paso posterior `Verificar expediente textual y ausencia de medios declarados` terminó `success`.
- No se pasó `--check-doi`; el resultado no acredita Crossref ni resolución del DOI. El bloqueo DOI permanece.
- El run #30 se produjo tras la actualización documental de este expediente; no hubo cambios en storyboard, validador ni workflow. El estado sigue `BORRADOR_EN_PROYECTOS_NO_APTO_PARA_PROMOCION`; no se promueve ni se envía handoff.
