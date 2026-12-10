# Auditoría CAPCOT — díptico Pachita
Fecha de consulta: 2026-12-09 (America/Mexico_City)
Rama auditada para trabajo: `feature/capcot-video-discovery-continuity`
Alcance de esta entrada: comprobación focal del Issue #17 y sus dos storyboards; no representa auditoría integral del backlog.

## Evidencia observada

- Issue [#17](https://github.com/marcojpad-hash/capcot-capsulas-imaginantes/issues/17) está OPEN. Su encargo solicita montaje de dos Shorts de la serie Noctámbulos y prohíbe publicar/programar sin autorización.
- En `main` existen:
  - `cola/entrada/2026-12-08_noctambulos-pachita-01/storyboard.json`, blob `8df3b44d51b411e38491de91b4a6da5f56d7ba59`.
  - `cola/entrada/2026-12-08_noctambulos-pachita-02/storyboard.json`, blob `0df2d1f4eff05dfa7bcecad260196da287f2e9a2`.
- Los mismos dos paths devuelven HTTP 404 al consultarlos en `feature/capcot-video-discovery-continuity`. Por tanto, el paquete de Issue #17 no está verificado en la rama de trabajo autorizada; no se copió ni promovió.
- `cola/estado/2026-12-08_noctambulos-pachita-01.json` y `...-02.json` devuelven HTTP 404 en `main`. Clasificación de ambos: `RECEPCION_GROK_NO_CONFIRMADA`. No se crearon ni modificaron estados.
- En `main:data/horarios.json` la autoridad de slots productivos es mañana 06:30–07:30, tarde 16:30–18:00 y dato del día 23:30; las ventanas experimentales no autorizan producción automática.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` de la rama de trabajo solo observa pushes a `cola/entrada/*.json` en primer nivel y tiene dispatch manual. No se disparó workflow ni se envió payload.
- El catálogo/receta general no sustituye el lock editorial del Issue #17: voz Arroyo, dos cápsulas separadas y no publicación.

## Clasificación y compuertas

| Elemento | Resultado |
|---|---|
| Presencia de storyboards en main | VERIFICADO |
| Presencia de storyboards en rama de trabajo | NO VERIFICADO; 404 en ambos paths |
| Recepción Grok de cápsula 01/02 | `RECEPCION_GROK_NO_CONFIRMADA` |
| Dispatchable desde rama autorizada | `NOT_DISPATCHABLE`: no hay paquete en los paths de cola de esa rama |
| QA narrativo independiente | PENDIENTE; esta inspección documental no es una pasada separada de lectura en frío |
| DOI/Crossref y validador estructural completo | PENDIENTE; no se ejecutó el validador ni `--check-doi` |
| Producción previa / programación / publicación | NO CONCLUYENTE; no se verificaron aún salidas, historial completo ni plataformas |
| Conflicto de slot entre ramas | NO CONCLUYENTE; no se comprobó el inventario completo de slots del día |

## Límites de esta auditoría

No se editaron storyboards, `data/*.json`, estados Grok, main, secretos ni permisos. No se generaron medios, no se publicó ni programó. No se asignó PASS/FAIL narrativo: la revisión exigida debe ser posterior y verdaderamente independiente, leyendo solo la narración concatenada. Tampoco se afirma que el material de main esté libre de producción previa.

## Siguiente paso mínimo

El responsable de montaje debe trabajar desde el paquete existente en `main` o entregar una copia autorizada en la rama operativa. Después, un auditor distinto del redactor debe ejecutar QA en frío y el validador completo con `--check-doi`; antes de cualquier handoff hay que comprobar salidas, bloqueados, historial y programación. Mantener el bloqueo de dispatch hasta que la ruta autorizada y las compuertas estén demostradas.
