# Revalidación de cola CAPCOT — 2026-12-11, 01:56 CDMX

**Rama de trabajo:** `feature/capcot-video-discovery-continuity`  
**HEAD observado:** `cd2e448021bd5bb5599853034c04810dcf87e9eb`  
**Main consultado en solo lectura:** `585f11afca08f31e8fb8b75ddedb65ab464b34fc`

## 1. Delta desde el corte anterior

- El único commit nuevo de feature desde el control anterior añade `docs/briefs/2026-12-11_RADAR_CAPCOT.md` (commit `cd2e448`). No añade storyboards, entradas de cola ni estados.
- El HEAD de main observado modifica únicamente `tools/orquestador/reporte.md`; no hay cambio nuevo de proyectos, cola, programación o publicaciones respecto del inventario previo.
- El radar del 11-dic ya existe y contiene cuatro candidatos; no se duplicó. RSS científicos y Google Trends RSS México devolvieron el error literal registrado en el radar: `URL ... is not accessible via this tool.` El respaldo oficial de Trends fue consultado. Crossref y doi.org siguen inaccesibles desde esta herramienta, por lo que no se crea storyboard.
- No hay storyboard de fecha 11-dic en feature ni en el delta de main. El slot 23:30 se mantiene sin paquete identificado en los inventarios consultados; es una inferencia de inventario, no una autorización editorial.

## 2. Rutas de dispatch y Actions

- En feature, `cola/entrada/` contiene `.gitkeep` y el paquete heredado `2026-11-09_dato-robot-ensambla-orbita/storyboard.json`, anidado.
- `cola/estado/` no existe en la rama (404); no se creó ni modificó ningún estado Grok.
- `cola/bloqueados/` conserva el backlog histórico; `salidas/` contiene salidas antiguas, sin cambio nuevo relacionado con los proyectos de diciembre.
- El workflow `.github/workflows/capcot-grok-dispatch.yml` filtra `cola/entrada/*.json`; en dispatch manual usa `find cola/entrada -maxdepth 1`. El paquete 9-nov anidado es **NOT_DISPATCHABLE** por profundidad/ruta.
- Último run visible de Actions en feature: `46526348748`, validación Kuroshio, SUCCESS el 30-nov. No es dispatch ni acuse Grok. No se disparó workflow ni se envió payload.

## 3. Proyecto Piel — auditoría de main, solo lectura

**ID:** `2026-12-10_piel-mapa-eczema`

- El storyboard existe tanto en `proyectos/` como en `cola/entrada/` de main; ambas copias devuelven el mismo blob `5a085c5f6ef78744b4a272553eb5145b28bb8780`. No existe en la rama feature.
- `programacion.json` declara `2026-12-10T23:15:00Z` = **17:15 CDMX**, ventana `tarde`, estado `programado_paquete_listo_falta_montar` y privacidad `private→public a las 17:15 CDMX`. Esto acredita procesamiento/programación preexistente: **PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR**. No se cancela ni duplica.
- `cola/estado/2026-12-10_piel-mapa-eczema.json` devuelve 404: **RECEPCION_GROK_NO_CONFIRMADA**.
- `salidas/2026-12-10_piel-mapa-eczema/` devuelve 404 y `data/publicaciones.json` no contiene el ID. No se afirma montaje ni publicación efectiva.
- El storyboard referencia siete `frames/scene_00N.jpg` y `export.filename=capsula.mp4`, pero esos medios no aparecen en el directorio del proyecto: **MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO**.
- Lectura estructural del JSON (no ejecución del validador): 7 escenas, 86 palabras narradas, 72 s sumados en escenas + cortinilla de 6 s = 78 s, frente a `target_duration_seconds=82`; diferencia de 4 s. Tiene voz JorgeNeural +7%/-2Hz y cortinilla de 6 s. Faltan `narrative_contract`, `narrative_qa` y `approved_assets`; hay rutas de assets y `export.filename`; no hay mapa ni gráfico/dato estructurado. No cumple el contrato textual de 170–235 palabras.
- Se hizo una pasada posterior de lectura usando solo la narración concatenada, sin título, resumen, arco, notas ni contrato:
  - `pregunta_central_reconstruible=true`
  - `apertura_in_medias_res=true`
  - `progresion_por_escena=true`
  - `transiciones_causales=false`
  - `giro_cientifico_explicado=true`
  - `limite_evidencia_explicito=false`
  - `payoff_cierre_apertura=false`
  - Score: **57/100, FAIL**. Flags: `TRANSICIONES_CAUSALES_DEBILES`, `LIMITE_EVIDENCIA_AUSENTE`, `PAYOFF_CIERRE_APERTURA_INCOMPLETO`.
  - Esta lectura se registra como auditoría; no se escribió `narrative_qa` porque el archivo vive en main, que permanece de solo lectura.
- Crossref y doi.org se intentaron directamente para `10.1038/s41591-026-04738-3`; ambos devolvieron `URL ... is not accessible via this tool.` DOI: **PENDING_CROSSREF**, no verificado.

## 4. Otros paquetes y backlog

- Los dos storyboards Pachita del Issue #17 siguen en main, no en feature; sus rutas de feature devuelven 404. Los estados individuales Grok también devuelven 404. Se conserva el resultado de la auditoría focal del 9-dic; no se copia ni promueve material desde main.
- Los 12 IDs del lote 5–7 nov no se releen de nuevo: el informe `2026-12-10_RELECTURA_FRIA_LOTE_5_7.md` ya registra 12/12 SHA, 2 PASS narrativos y 10 FAIL. No se repite PASS ni se reescribe narración.
- Los tres proyectos 10-dic cubiertos por `2026-12-10_CONTROL_COLA.md` mantienen su clasificación; el proyecto Piel se añade aquí como cuarto caso de main que debe permanecer sin redispatch.

## 5. Resultado y límites

**EJECUTADO / VERIFICADO:** lectura de HEAD y commits de feature/main; inventario de rutas de entrada/estado/salida; lectura de workflow y Actions; lectura de storyboard, programación, metadata y fuentes de Piel; 404 individual de estado y salida; lectura narrativa en frío separada; intentos directos de Crossref/doi.org con error literal.

**NO EJECUTADO:** validador estructural real, QA audiovisual, workflow, webhook, montaje, render, medios o publicación. No se modificaron main, `data/*.json`, estados Grok, storyboards, secretos, permisos ni publicaciones.

**Decisión:** ningún paquete se promueve ni redispatcha. Piel permanece con procesamiento preexistente, recepción Grok no confirmada, medios no verificados y QA narrativo FAIL. El radar 11-dic permanece como investigación; no se crea storyboard sin verificación formal de DOI/fuentes y slot libre.
