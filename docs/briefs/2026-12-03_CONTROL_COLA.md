# Control de cola CAPCOT — 2026-12-03 (hallazgo parcial de ramas)

**Corte:** 2026-12-03 07:56, America/Mexico_City.  
**Rama de trabajo:** feature/capcot-video-discovery-continuity.  
**Main:** solo consulta.  
**Alcance de este registro:** dos proyectos del 3-dic localizados en main y contraste de sus rutas/slots con feature. No equivale a auditoría integral del backlog ni de los 12 IDs del lote 5–7 nov.

## Resultado verificable

Se localizaron en `main` dos proyectos con producción/publicación preexistente para el 3-dic:

| Proyecto | Slot local registrado | Evidencia en main | Estado de handoff |
|---|---:|---|---|
| `2026-12-03_animal-xin-xin` | 12:00 | `storyboard.json`, `publicacion.json`, `render.log`; render.log informa 85.90 s. `publicacion.json` registra uploadStatus=uploaded, privacyStatus=private y publishAt=2026-12-03T18:00:00Z (12:00 CDMX). | `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; `RECEPCION_GROK_NO_CONFIRMADA` |
| `2026-12-03_milgram-obediencia` | 18:00 | `storyboard.json`, `metadata.json`, `programacion.json` y `publicacion.json`. La publicación registra uploadStatus=uploaded, privacyStatus=private y publishAt=2026-12-04T00:00:00Z (18:00 CDMX). | `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; `RECEPCION_GROK_NO_CONFIRMADA` |

En feature, la lectura directa de los dos `proyectos/<id>/storyboard.json` devolvió 404 para ambos IDs. No se creó ninguna copia, no se promovió a `cola/entrada` y no se modificó main.

Los dos archivos individuales `cola/estado/<id>.json` devolvieron 404 en main y feature. Se registra exactamente `RECEPCION_GROK_NO_CONFIRMADA`; la presencia de programación, upload o archivos en main no demuestra recepción de Grok.

## Conflicto de calendario y medios

- Xin Xin declara 12:00 CDMX, fuera de las ventanas activas de main (06:30–07:30 y 16:30–18:00). El registro de publicación existente lo conserva como procesado/programado; no se cancela ni altera.
- Milgram declara 18:00 CDMX, límite final de la ventana 16:30–18:00. Ya tiene upload y programación en main; no se redispatcha ni se cancela.
- Si feature contiene o incorpora posteriormente un candidato para cualquiera de esos mismos pares fecha+slot, clasificarlo `CONFLICTO_DE_SLOT_ENTRE_RAMAS` y `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`.
- `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`: el render de Xin Xin se reporta en log y el resumen de serie lo describe como MP4 local no versionado; los archivos de publicación de ambos proyectos apuntan a rutas locales de workspace. No se comprobó el MP4 en el árbol GitHub.

## Workflow y límites de este corte

El workflow `.github/workflows/capcot-grok-dispatch.yml` se leyó en feature (blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`). Su selector por push solo detecta JSON planos en `cola/entrada/*.json`; el buzón de handoff y el webhook no sustituyen el estado individual Grok. No se disparó Actions ni se envió payload. No se inspeccionaron aquí los logs de las últimas Actions ni se completó la auditoría de todos los proyectos y del lote de 12; no se afirma que esos controles hayan pasado.

## Evidencia de lectura

- Main Xin Xin storyboard: blob `d7b43eddcc06e934ba86cdff0816994e38e3fcfd`.
- Main Xin Xin publicación: blob `de9755a511a72127df020c48ddeb2134058f50cf`.
- Main Xin Xin render log: blob `e2b182f348aa4968b2d2a6985a39e8cc5968e3dc`.
- Main Milgram storyboard: blob `732bc150637e8f8ba2f5a1f69c8ac200c6eeda83`.
- Main Milgram programación: blob `326aaef462faf00d2009cbce7db5ad785fe8ef08`.
- Main Milgram publicación: blob `e50f277fd64b1dad7497a5b6ba2d852c9caf961a`.
- Feature workflow: blob `47bbd228cfce5a1d402dc952e283e8d0f8e37030`.

## Clasificación

- **EJECUTADO:** lecturas de rutas de ambos proyectos en main y feature, de sus registros de publicación/programación/render y de los dos estados Grok individuales.
- **VERIFICADO:** los archivos de producción/programación existen en main; los storyboards equivalentes y estados Grok no existen en las rutas consultadas de feature; los estados individuales responden 404.
- **INFERENCIA:** cualquier candidato de feature que comparta esos pares fecha+slot colisiona con el procesamiento preexistente de main.
- **PENDIENTE:** auditoría integral de proyectos/backlog, lote 5–7 nov, inventario completo de cola/salidas/historial y últimas Actions/logs; requiere acceso a inventario de árbol/runs que no quedó disponible mediante las lecturas de archivo efectuadas en este corte.

No se modificaron `data/*.json`, main, estados Grok, secretos, permisos, medios ni workflows.


## Actualización de ejecución — 2026-12-03, revisión posterior al corte 07:56

- Radar de investigación creado en `docs/briefs/2026-12-03_RADAR_CAPCOT.md`, commit `7b84f5a221c80d970b1c53c03cecc57273203a1e`; lectura de vuelta confirmada (blob `6c56890fc95d73fa59ac1ae18877e2963ac12780`). Incluye cuatro artículos primarios recientes; DOI visibles/resueltos por ficha editorial, Crossref REST no verificado. No se creó storyboard ni se asignó slot.
- Relectura de inventario feature: `cola/entrada/` contiene solo `.gitkeep` y un directorio heredado `2026-11-09_dato-robot-ensambla-orbita`; `cola/bloqueados/` conserva backlog antiguo; `salidas/` contiene numerosas carpetas históricas. No se afirma auditoría integral de cada carpeta ni de los 12 IDs del lote 5–7 nov.
- GitHub Actions de main, run `47154703181` (Semgrep, 2026-12-03 16:47:07Z): **FAIL**. Log de job `144425414526`: escaneó 1,602 archivos con 361 reglas; 40 hallazgos bloqueantes; 37 archivos de más de 1 MB omitidos; exit code 1. No se descargó SARIF ni se atribuyeron hallazgos a archivos concretos. Gitleaks run `47154703386`: SUCCESS; push run `47154702481`: SUCCESS. Estos runs corresponden a main, no validan el storyboard del radar ni el validador CAPCOT.
- El inventario de ramas/producción conserva los conflictos Xin Xin 12:00 y Milgram 18:00 descritos arriba. El slot 23:30 no se asigna hasta reconciliar historial y rotación; los JSON de `data/` permanecen solo lectura.
- La ruta U7 `casos/fabrica/preparar_entrada_solo.py` existe en `alterno/cameo-pesos`; su código separa entrada y destino y la prueba correspondiente exige que solo se escriban `entrada.json` y `entrada.sha256`. No se ejecutó la prueba ni se preparó lote: F007 sigue sin ser cohorte independiente y no hay entrega verificable de custodia independiente.


## Hallazgo adicional — Bennu, 2026-12-03 (revisión posterior de main)

Se localizó el proyecto `2026-12-03_bennu-fosfoesteres` en `main`, commit `4bc4f20c78627db0a7897ac8b9f39aaa1997a451` (16:47:03Z). No existe storyboard equivalente en la rama feature ni estado individual Grok en main o feature (lecturas 404); registrar exactamente `RECEPCION_GROK_NO_CONFIRMADA`.

- **Conflicto/producción preexistente:** `main/proyectos/2026-12-03_bennu-fosfoesteres/programacion.json` (blob `d8f8260724dca01cb0b0b16fd87ec13bb7b222fd`) fija publicación privada para YouTube/TikTok a 2026-12-03 17:15 CDMX (`2026-12-03T23:15:00Z`), estado `programado_para_publicar`. Clasificación: `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR`; cualquier candidato feature para ese mismo par fecha+slot sería `CONFLICTO_DE_SLOT_ENTRE_RAMAS`. No cancelar ni duplicar.
- El storyboard de main (blob `bc93b433e5cfe9af736c59c9d7ff7121477fe983`) tiene 8 escenas y 147 palabras de narración concatenada, por debajo del mínimo contractual de 170; contiene `asset_filename` en las ocho escenas y `export.filename=capsula.mp4`, aunque no se verificó el medio en el árbol. No aparece `narrative_qa`; no hay base para PASS ni promoción.
- El commit creó además `cola/entrada/2026-12-03_bennu-fosfoesteres/storyboard.json` (directorio anidado), mientras el workflow solo selecciona JSON planos `cola/entrada/*.json`. Por ruta, el paquete anidado no satisface el selector automático; no se ejecutó workflow ni se envió payload. La programación en main se mantiene intacta.
- En feature, tanto `cola/entrada/<id>.json`, `cola/entrada/<id>/storyboard.json`, como `cola/estado/<id>.json` devolvieron 404. No hay copia heredada que mover a bloqueados.

**Clasificación:** EJECUTADO = lecturas de commit, storyboard, programación, rutas de cola y estados individuales; VERIFICADO = programación futura y defectos estructurales del storyboard en main, ausencia de copia/acuse en feature; INFERENCIA = no-dispatch por incompatibilidad entre ruta anidada y selector plano; PENDIENTE = auditoría de inventario completo, logs Actions recientes, historial/rotación y lote de 12 IDs. No se modificó main ni el paquete existente.
