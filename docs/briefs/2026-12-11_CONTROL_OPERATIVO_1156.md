# Control operativo CAPCOT — 2026-12-11 11:56 CDMX

## Alcance de esta pasada
Revisión documental y de continuidad en `feature/capcot-video-discovery-continuity`. No se ejecutó el workflow, no se envió webhook y no se creó ni modificó estado Grok. Esta nota no equivale a una auditoría exhaustiva de todos los proyectos, colas y salidas.

## Evidencia leída
- `docs/PLAN_MAESTRO_AUTOMATICO.md`: slots autorizados 06:30–07:30, 16:30–18:00 y dato del día 23:30; 13:00–14:30 experimental y 19:00–21:00 retirado.
- `docs/FLUJO_EXTERNO.md`: staging en `proyectos/<id>/storyboard.json`; promoción solo después de QA independiente PASS y validador completo con `--check-doi`.
- `docs/QA_NARRATIVO_EN_FRIO.md`: lectura separada solo de narración; siete checks; PASS exige >=85, siete true y flags vacías.
- `docs/GROK_STATUS_CONTRACT.md`: solo Grok crea/actualiza `cola/estado/<id>.json`; ausencia significa recepción no confirmada.
- `scripts/tendencias.py`: feeds configurados ScienceDaily, Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global; Google Trends RSS México como señal secundaria.
- `.github/workflows/capcot-grok-dispatch.yml`: el disparador push solo escucha `cola/entrada/*.json` en raíz; el procesamiento selecciona archivos planos con `find -maxdepth 1`. Los paquetes anidados no disparan esta ruta.

## Radar del día
Ya existe `docs/briefs/2026-12-11_RADAR_CAPCOT.md` (blob `66cdb59b0c2283857bf9db8645534be2b751a295`). Contiene cuatro candidatos:
1. Incendio y estados de vegetación; DOI anotado `10.1038/s41598-026-01617-z`.
2. EEG de superficie y actividad intracraneal; artículo Nature Communications.
3. Predicción de resistencia a compresión de roca; DOI `10.1038/s41598-026-83929-x`.
4. Diferencias transcriptómicas y efectos de estrógeno en un modelo iPSC-NPC; DOI `10.1038/s41398-026-04602-5`.

El propio radar registra que RSS científicos y Google Trends RSS no pudieron leerse desde la herramienta de esa ejecución; se consultó respaldo oficial de Google Trends. Crossref/resolvedor devolvió el error `URL is not accessible via this tool`; los DOI siguen `PENDING_CROSSREF`. No se convierte la ficha editorial en verificación DOI.

## Decisiones de esta pasada
- No se creó storyboard: ningún candidato tiene todavía la compuerta DOI cerrada y el radar recomienda mantenerlos como investigación pendiente.
- No se escribió en `cola/entrada/`, `cola/estado/` ni `data/*.json`.
- No se atribuye QA narrativo: no existe narración de storyboard sometida a una revisión independiente en esta pasada.
- No se promueve ni se declara `DISPATCHABLE` ningún paquete.
- No se modificó `main`, secretos, permisos, programación ni publicaciones.

## Bloqueos concretos y siguiente paso mínimo
1. **CAPCOT — DOI:** repetir verificación Crossref/resolvedor en una ruta de red accesible y cotejar el texto completo del estudio antes de redactar.
2. **CAPCOT — inventario:** completar auditoría de proyectos actuales/backlog, ambas profundidades de cola, bloqueados, salidas, historial y programación; leer el estado Grok individual de cada storyboard. No inferir recepción desde GitHub.
3. **CAPCOT — workflow:** la ruta actual solo escucha archivos JSON planos en raíz. No cambiar el workflow sin autorización; mantener los paquetes en staging hasta que todas las compuertas pasen.
4. **U7:** el contrato vigente es `docs/CONTRATOS_OPERATIVOS_V7.md`; `CONTRATO_OPERATIVO_RAMA_VIGENTE.md` está archivado y no gobierna. Existe `preparar_entrada_solo.py`, pero no se ejecuta sin cohorte nueva de sujetos con fuentes primarias fechadas y destino sellado por custodio independiente. En este corte: cero corridas nuevas certificadas, cero incremento de n.
5. **Migración:** sigue INCOMPLETA hasta que exista acuse verificable de una segunda sesión/modelo que reconstruya también CAPCOT y conectores.

## Clasificación
- **EJECUTADO:** lecturas remotas de contratos, radar, script de tendencias, workflow, contrato vigente U7, tablero y ruta entry-only; consulta de cuentas e instalación GitHub.
- **VERIFICADO:** ramas activas visibles; cuenta `marcojpad-hash` con 11 repositorios y una instalación; conexión `marcosabines-hash` con cero repositorios/instalaciones devueltos sin error; contenido y blobs citados arriba.
- **INFERENCIA:** el workflow actual no procesa automáticamente storyboards anidados mediante el disparador push declarado.
- **PENDIENTE:** auditoría completa de backlog/producción, validación DOI, QA narrativo independiente, cohorte U7 independiente y handoff de segunda sesión.
