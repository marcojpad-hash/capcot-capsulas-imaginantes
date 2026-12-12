# Control de cola CAPCOT — auditoría 2026-12-12

**Corte:** 2026-12-12, sesión de auditoría.  
**Rama de trabajo:** `feature/capcot-video-discovery-continuity`.  
**Rama de contraste:** `main`, solo lectura.  
**Resultado:** NO_PROMOVER / NO_REDISPATCHAR. Se conserva el radar del día y se documenta el conflicto de fecha entre ramas; no se modifica ningún storyboard ni dato operativo.

## 1. Ingesta y estado del radar

- Se releyó `scripts/tendencias.py`: define feeds de ScienceDaily, Phys.org, NASA, ESA, Nature, EurekAlert, SINC y UNAM Global, además de Google Trends RSS México.
- El script no se ejecutó: el conector GitHub solo permitió leer el archivo, no ejecutar el repositorio.
- Pruebas directas de RSS en esta sesión:
  - `https://www.nature.com/nature.rss` → error literal de la herramienta: `URL https://www.nature.com/nature.rss is not accessible via this tool.`
  - `https://phys.org/rss-feed/` → `URL https://phys.org/rss-feed/ is not accessible via this tool.`
  - `https://trends.google.com/trending/rss?geo=MX` → `URL https://trends.google.com/trending/rss?geo=MX is not accessible via this tool.`
- Respaldo oficial de Google Trends México consultado: tendencias de las últimas 24 horas dominadas por fútbol, búsquedas de personas, Guadalupe, videojuegos y consultas generales; no se observó una tendencia científica clara. Esta señal no se usa como evidencia científica.
- El radar `docs/briefs/2026-12-12_RADAR_CAPCOT.md` ya existía y fue releído. No se creó un radar duplicado. Conserva cuatro candidatos y mantiene Crossref pendiente; no autoriza storyboard.

## 2. Inventario de fecha y cruce de ramas

Se inspeccionaron en `main/proyectos/` cuatro storyboards fechados por su `project_id` con prefijo 2026-12-12:

| project_id | Escenas | Palabras de narración | Referencias asset_filename | narrative_qa |
|---|---:|---:|---:|---|
| `2026-12-12_animal-keiko` | 6 | 207 | 6 | ausente |
| `2026-12-12_lang-mitos-sol` | 8 | 203 | 8 | ausente |
| `2026-12-12_tanda2-07_vudu_dato` | 7 | 212 | 7 | ausente |
| `2026-12-12_tanda2-08_vudu_ciencia` | 7 | 212 | 7 | ausente |

Los cuatro JSON fueron leídos y parseados. En los cuatro:
- `slot_local` y `fecha_objetivo` no están declarados en el nivel superior.
- `narrative_qa` está ausente.
- Hay referencias a archivos de escena, pero esta auditoría no verificó los bytes de cada medio.
- No se encontró `publicacion` ni `estado_ejecucion` en los JSON inspeccionados.

**Conclusión de autoridad:** la fecha 12-dic está ocupada por cuatro proyectos en `main`; por tanto no se debe crear un quinto paquete con la misma fecha en feature. Como los cuatro no exponen `slot_local`, no se declara `CONFLICTO_DE_SLOT_ENTRE_RAMAS` para una hora concreta sin evidencia. Se conserva el bloqueo conservador `NO_DUPLICAR_FECHA_ENTRE_RAMAS`.

## 3. Cola, recepción y procesamiento

Para cada uno de los cuatro IDs se consultó:
- `main/cola/estado/<project_id>.json` → 404.
- `main/cola/entrada/<project_id>.json` → 404.
- `main/cola/entrada/<project_id>/storyboard.json` → 404.
- `main/salidas/<project_id>/metadata.json` → 404.

El filtro de publicaciones de `main/data/publicaciones.json` no devolvió registros para estos cuatro IDs.

Clasificación por ID:
- `DISPATCHABLE`: ninguno demostrado.
- `NOT_DISPATCHABLE`: los cuatro; no existe copia JSON plana en la ruta de entrada consultada.
- `RECEPCION_GROK_NO_CONFIRMADA`: los cuatro; la ausencia de estado individual no prueba recepción.
- `MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO`: referencias de assets presentes, bytes no comprobados en esta pasada.
- No se declara `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` porque en las rutas de salida y el ledger de publicaciones consultados no apareció evidencia individual; la regla `NO_DUPLICAR_FECHA_ENTRE_RAMAS` basta para impedir nuevos paquetes del día.

No se ejecutó workflow, no se envió webhook, no se creó estado Grok, no se promovió a cola y no se modificó `main`.

## 4. Compuertas y siguiente paso

- Los cuatro storyboards de main no contienen `narrative_qa`; no se inventó una revisión independiente ni se escribió PASS/FAIL sobre trabajo ajeno.
- El proyecto Keiko tiene 6 escenas, por debajo del mínimo de 7 de la receta vigente. Los otros tres tienen 7–8 escenas, pero la ausencia de QA y de metadatos contractuales impide cualquier promoción.
- El radar del 12-dic mantiene los DOI en `PENDING_CROSSREF`; no se ejecutó Crossref ni el validador con `--check-doi`.
- No se corrigieron claims, narraciones, slots ni decisiones editoriales durante esta auditoría.
- Siguiente paso mínimo: el propietario/editor debe decidir qué rama y qué paquete del 12-dic conserva autoridad; después, el auditor independiente puede evaluar en frío solo la narración de los paquetes elegidos. Para un futuro slot libre, completar Crossref y validador estructural antes de considerar handoff.

## 5. Evidencia técnica

- Radar existente releído: `docs/briefs/2026-12-12_RADAR_CAPCOT.md`.
- Fuente de horario consultada solo lectura: `main/data/horarios.json`.
- JSON de rotación, temas y publicaciones consultados solo lectura: `main/data/rotacion.json`, `main/data/temas_del_dia.json`, `main/data/publicaciones.json`.
- Contratos consultados: `docs/CONTRATO_OPERATIVO_UNIFICADO.md`, `docs/PLAN_MAESTRO_AUTOMATICO.md`, `docs/RECETA_CAPSULA.md`, `docs/FLUJO_EXTERNO.md`, `docs/GROK_STATUS_CONTRACT.md`, `docs/QA_NARRATIVO_EN_FRIO.md`.
- Este informe no sustituye pruebas de runtime ni acredita recepción de Grok.
