# Control CAPCOT — 2026-12-06

**Rama de trabajo:** `feature/capcot-video-discovery-continuity`  
**Main:** solo lectura para conflictos, producción y programación.  
**Corte:** 2026-12-06.  
**Resultado:** `NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD`.

## Inventario y conflictos del día

La vista recursiva del árbol de `main` (2,135 entradas; `truncated=false`) muestra tres proyectos del 6-dic:

- `2026-12-06_animal-koko`: storyboard, guion, créditos, licencias, QA, `render.log` y `publicacion.json`. Es producción preexistente; no redispatchar. No se encontró `programacion.json` en la ruta del proyecto.
- `2026-12-06_bennu-fosfoesteres`: storyboard, fuentes, metadata y programación. `publish_at=2026-12-06T23:15:00Z` = 17:15 CDMX; estado `programado_paquete`, privacidad `private`. Además existe copia anidada en `main/cola/entrada/2026-12-06_bennu-fosfoesteres/`.
- `2026-12-06_genovese-espectador`: storyboard, guion, créditos, metadata y programación. `publishAt=2026-12-07T00:00:00Z` = 18:00 CDMX.

Los slots de 17:15 y 18:00 están ocupados en main. No se asigna paquete adicional desde feature. No se cancela ni duplica ninguna producción.

## Estado de feature

- El inventario recursivo de feature contiene proyectos nuevos hasta `2026-12-03_bennu-fosfoesteres`; no hay proyecto del 4, 5 o 6-dic en `proyectos/`.
- Briefs disponibles hasta `2026-12-05_RADAR_CAPCOT.md`; no existe radar del 6-dic.
- `cola/entrada/` conserva el paquete heredado anidado del 9-nov; no hay JSON plano de primer nivel. El workflow `.github/workflows/capcot-grok-dispatch.yml` escucha `cola/entrada/*.json`, y su selector de push filtra `^cola/entrada/[^/]+\.json$`; por tanto, ese paquete no es seleccionable por la ruta actual.
- No hay archivos `cola/estado/` visibles en el árbol de feature ni en el árbol de main para los IDs del día. Estado de recepción: **RECEPCION_GROK_NO_CONFIRMADA**; no inferir recepción desde commits, programación ni Actions.
- No se disparó workflow ni se enviaron payloads. No se leyeron valores de secretos.

## Acciones y verificación

- **EJECUTADO:** lectura recursiva de los árboles actuales de feature y main; lectura de `2026-12-05_RADAR_CAPCOT.md`, `2026-12-05_CONTROL_COLA.md`, workflow de dispatch y artefactos principales de los proyectos del 6-dic.
- **VERIFICADO:** main contiene tres proyectos del 6-dic; Bennu tiene programación 17:15 CDMX y Genovese 18:00 CDMX; Koko ya tiene render, QA y registro de publicación. Feature no tiene proyectos del 6-dic.
- **NOT_DISPATCHABLE:** paquete heredado 9-nov en feature, por profundidad; no hay JSON plano válido en primer nivel.
- **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR:** Koko por render/QA/publicación; Bennu y Genovese por programación existente.
- **PENDIENTE:** comprobar estado individual de Grok cuando exista el archivo de estado suministrado por el sistema receptor; no crearlo ni modificarlo.
- **NO_REALIZADO:** ejecución de RSS/Google Trends desde el runtime del repositorio; Crossref para nuevos candidatos; creación de radar/storyboard 6-dic. No se asigna slot porque main ya ocupa el día.

## Actions observadas

La última ejecución visible en feature es run 30, `46526348748`, del 30-nov-2026, push, conclusión SUCCESS. No hay ejecución posterior visible en la consulta de las últimas diez Actions de esa rama. Este éxito es de CI documental y no equivale a QA editorial, recepción Grok ni producción.

## Siguiente paso mínimo

Mantener los tres proyectos de main en solo lectura y esperar una fecha/slot realmente libre; cuando se abra uno, ejecutar RSS/Trends en runtime, validar DOI con Crossref y auditar el storyboard candidato antes de crear un borrador.


## Radar científico del día

Se creó y releyó `docs/briefs/2026-12-06_RADAR_CAPCOT.md` (commit `9f8853f644e7b1468fa2239e14a3db268d473684`, blob `e518cccf1f367d88951441fd420794ead9dd9276`). Contiene cuatro candidatos de fuentes primarias de Nature Communications publicados entre el 4 y 6-dic. Los diez RSS científicos y Google Trends México respondieron `URL is not accessible via this tool`; los DOI aparecen en las páginas del editor, pero Crossref/resolvedor quedó PENDING_CROSSREF. No se creó storyboard por ocupación de slots en main.
