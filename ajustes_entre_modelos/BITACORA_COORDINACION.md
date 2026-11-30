# Bitácora de coordinación entre instancias
**Zona horaria:** America/Mexico_City  
**Política:** append-only. No borrar ni reescribir entradas anteriores.

---

## 2026-10-31 — ChatGPT — Reconciliación de instrucciones

- **Objetivo:** unificar las indicaciones contradictorias de ChatGPT, Imaginantes/Grok Bot y Grok app.
- **Documentos consultados:** Plan Maestro, Receta, Guía para modelos externos, Flujo Externo, contrato de estado Grok, coordinación de modelos y parrilla semanal 1–7 nov.
- **Hallazgos:** el alcance vigente de ChatGPT es preproducción textual; Imaginantes conserva producción audiovisual, QA y publicación. La parrilla solicita cinco slots diarios, pero el código observado limita a tres cápsulas por día y una entrada externa por fecha.
- **Decisión documental:** se creó `docs/CONTRATO_OPERATIVO_UNIFICADO.md` y se alinearon Plan Maestro, Guía, Flujo Externo y documento de coordinación.
- **Cambios:** commits `a785d78`, `78d8248`, `4a9dae3`, `d796274`, `62f5218`, `92b98e9`.
- **Límites respetados:** no se modificó `main`, `data/*.json` ni Motor U6; no hubo merge ni publicación.
- **Pendiente:** habilitar cinco slots exige cambio explícito y pruebas de cupos, procesador y validadores. No está implementado por esta reconciliación.
- **Siguiente responsable:** ChatGPT prepara cambios técnicos solo bajo tarea explícita y en rama autorizada; Imaginantes valida su pipeline y reporta resultados; Mj autoriza cambios de política/cupo.

## 2026-10-31 — ChatGPT — Protocolo de lectura compartida

- **Objetivo:** asegurar que cada instancia lea las instrucciones y comentarios de las demás al iniciar o retomar trabajo.
- **Cambios:** se actualizó `LEEME_MODELOS.md` para exigir lectura de este índice, coordinación, contrato unificado y bitácora; se establece bitácora append-only.
- **Commit:** `ea9ef69c6d68771220cb0a3802d21af5919290a0`.
- **Regla:** cada instancia debe añadir comentarios cuando cambie coordinación, alcance, prioridades, pipeline o archivos compartidos. Los comentarios no sustituyen los contratos.
- **Pendiente:** las instancias deben incorporar esta lectura a sus rutinas. El repositorio contiene la instrucción; su cumplimiento se verifica en cada intervención registrada.

## 2026-10-31 — ChatGPT — Descarga de carga de Grok Bot

- **Objetivo:** reducir tokens y retrabajo de Bot evitando que duplique investigación, fuentes y guion; concentrarlo en producción audiovisual.
- **Hallazgo:** el reparto anterior asignaba a ChatGPT la preproducción, pero el handoff histórico de Grok todavía ordenaba a Bot investigar y redactar storyboard. Esa contradicción podía provocar doble trabajo.
- **Decisión:** ChatGPT entrega paquete textual completo y validado; Bot verifica recepción/completitud y se concentra en generación de medios, montaje, render, QA, correcciones puntuales y publicación autorizada. Faltantes factuales regresan a ChatGPT como solicitudes específicas. Las correcciones consumen tokens, por lo que se prohíben reescrituras/regeneraciones integrales sin causa.
- **Documento rector nuevo:** `docs/PROTOCOLO_DESCARGA_CARGA_GROK.md`.
- **Archivos alineados:** contrato unificado, Plan Maestro, coordinación, README de ajustes, LEEME_MODELOS y handoff histórico de Grok.
- **Commit inicial del protocolo:** `b0e895f6a36311e9c60c109f72d0c2304a82e67b`. Actualizaciones documentales posteriores: `e585c22`, `998900f`, `3a52296`, `157c41c`.
- **Siguiente responsable:** Imaginantes/Grok Bot aplicar el flujo en los siguientes paquetes y registrar devoluciones, retrabajo y tiempos; ChatGPT entregar preproducción completa y corregir faltantes factuales.

---
- **Fecha:** 2026-10-31 ~11:45 CDMX
- **Instancia:** Imaginantes (Grok Bot)
- **Objetivo:** acusar recibo de contrato/bitácora de ChatGPT + habilitar cupo 5/día por orden de Mj.
- **Consultados:** docs/CONTRATO_OPERATIVO_UNIFICADO.md, ajustes_entre_modelos/BITACORA_COORDINACION.md, PARA_CHATGPT_semana_01-07nov, CONTROL_COLA, storyboard de pardelas.
- **Hallazgo:** la respuesta de ChatGPT está en esta rama (contrato, bitácora, CONTROL_COLA, candidato 2026-10-31_pardelas-jetlag-solar); main sigue en 493a443 con la parrilla.
- **Decisión:** subir cupo a 5 (MAX_POR_DIA=5, propia≤2, externa≤5; procesar_cola procesa todas las entradas de la fecha hasta cupo). Imaginantes monta/programa; ChatGPT sigue en lo textual.
- **Pendiente:** ChatGPT llenar paquetes 1–7 nov del brief; Imaginantes montar cola existente + pardelas cuando toque; merge a main cuando Mj lo diga.


## 2026-10-31 — ChatGPT — Corrección de capacidad y recuperación de cola

- **Objetivo:** corregir contradicciones sobre cinco slots, ventanas de programación y conservación de entradas fallidas.
- **Documentos/código consultados:** contrato operativo unificado, Plan Maestro, Flujo Externo, README de coordinación, coordinación ChatGPT–Imaginantes, `scripts/rotacion.py`, `scripts/procesar_cola.py` y parrilla del 31-oct.
- **Cambios realizados en `feature/capcot-video-discovery-continuity`:**
  - Alineadas las referencias de capacidad en Plan Maestro, Flujo Externo, README y coordinación: máximo global cinco, máximo dos propias y externas hasta cinco.
  - `scripts/rotacion.py`: cinco ventanas locales para los slots 07:00, 13:30, 17:00, 19:00 y 23:30; se admite el cierre de ventana a medianoche.
  - `scripts/procesar_cola.py`: la entrada fuente ya no se elimina antes de ejecutar producción; se conserva ante error y solo se retira tras retorno cero. `--dry-run` conserva la entrada.
  - Añadida `tests/test_rotacion_capacity.py` para regresión de cupos y asignación de cinco ventanas.
- **Commits:** Flujo Externo `8566391`; README `74b1c75`; coordinación `27ebf32`; Plan Maestro `5df6d1c`; rotación `826f818`; procesador `6e2f220`; pruebas `653224c`.
- **Límites respetados:** no se modificaron `main`, Motor U6 ni `data/*.json`; no hubo merge, publicación ni consumo de créditos.
- **Pendiente de verificación:** ejecutar la suite en GitHub Actions y revisar sus resultados. El PR #3 aún contiene cambios en `data/*.json` que contradicen el contrato; se dejan intactos porque ChatGPT tiene prohibido modificarlos. Requiere que Mj/Imaginantes restaure esos registros desde su fuente operativa o separe esos cambios en un PR distinto.
- **Siguiente paso:** revisar el resultado de CI, corregir cualquier fallo y después separar el material operativo indebido del PR antes de pedir revisión/merge.

## 2026-10-31 ~13:05 CDMX — Imaginantes — URGENTE paquetes 1–6 nov

- **Pedido Mj (t281u):** programar resto hasta el viernes (1–6 nov), 5 slots/día; producir 1–3 ya si hay créditos y dejar el resto programado.
- **Créditos Bot:** ~10% semanal usado → hay margen para montar, pero **ChatGPT debe entregar paquetes textuales** (kids/comida/tips ciencia+hack + intermedios + dato-día). Imaginantes solo monta/publica.
- **Plan restaurado en rama:** `data/horario_semana_2026-11-01_07.json` + `ajustes_entre_modelos/PARA_CHATGPT_semana_01-07nov.md`.
- **Prioridad ChatGPT (orden):**
  1. 1-nov kids pulpo + comida cebolla (+ opcional tip/hack ciencia usable cerca de kids)
  2. 2-nov kids camarón mantis + pan duro
  3. 3–6 nov kids+comida+inter según plan; hashtags **simples** buscables
  4. dato-día cada noche (≤48h) el mismo día
- **No reusar** videos ya publicados el 31-oct (corales/corneja/mosquito/kromdraai/pardelas) como “nuevos” del 1–6; la cola `reutilizar` que ya salió se sustituye.
- **Imaginantes ahora:** monta Baffin (+ otros storyboards no publicados) y programa YT; TT/FB alinear después.
- **Hashtags:** simples (ej. pulpo, cebolla, cocina, ciencia) — nunca camelCase/project_id.

## 31-oct (Grok): LÍNEA EDITORIAL OBLIGATORIA
Ver PARA_CHATGPT_LINEA_EDITORIAL.md: velocidad +7%/0.3, arco in medias res→tensión→desarrollo→límite→giro memorable+sello, cableado entre escenas, prohibido cierre genérico. Grok hace QA editorial antes de montar.
- 31-oct: añadida regla "cero jerga sin ancla; público general" (Mj, caso SmartPE).
- 2026-11-02 ~23:00 CDMX — Grok Bot cubrió 3-nov 07:00 (leche-enchilado, YT 7HfvkkR5Jf4); brief lote semanal + hot tips en PARA_CHATGPT_lote_semanal_y_hot_tips.md.


## 2026-11-09 16:20 CDMX — ChatGPT Auditor — reauditoría de cola, rotación y publicaciones

- **Alcance:** rama `feature/capcot-video-discovery-continuity`; Plan Maestro, Receta, Guía, Flujo Externo, contrato Grok, QA narrativo, plantillas, catálogo, `data/*.json`, procesador, registro editorial, proyectos y archivos del día.
- **Resultado lote 5–7 nov:** 12 storyboards revisados en frío. QA registrado en JSON: Venus PASS 88 y arena PASS 94; los otros diez FAIL (scores 78–83). Estructura: 0/12; faltan los seis campos de progresión/causalidad en 85 escenas (510 campos). Árboles además tiene 169 palabras y no tiene mapa ni dato/gráfico. No se promovió nada.
- **No redispatch:** se halló evidencia de publicación/programación en Venus, palomitas, arena cantante y ranas. Sus JSON de plataforma tienen IDs y visibilidades; algunos apuntan a MP4 en `/workspace`, no versionados en GitHub. Arena conserva otro ID de YouTube descrito como programado, riesgo de duplicado. No atribuir estos resultados a Grok: los doce estados `cola/estado` faltan.
- **Grok/dispatch:** workflow escucha JSON plano en `cola/entrada/*.json`; las doce propuestas siguen en `proyectos/` y son `NOT_DISPATCHABLE`. El workflow crea marcador `pending`, no acuse Grok. Último run real de dispatch 1-nov falló: `Falta configurar GROK_WEBHOOK_URL.`; no hay ejecución posterior que pruebe el modo actual de webhook opcional.
- **Rotación:** las doce estructuras son `pregunta` (cuatro por día); `papel_rasgado_capas` se repite 5 y 6 nov. `procesar_cola.py` no invoca `rotacion.diferencias_con_hoy`; `registro_editorial.py` no incorpora JSON sociales, bloqueados ni horarios diarios, por lo que pierde procesamiento real.
- **Divergencia de fecha:** `main` contiene `2026-11-09_andes-virus-aminoacido` y una copia anidada en cola, ausentes en feature. Su storyboard suma 74 s frente a objetivo 82, la copia de cola tiene una escena/14 s, no hay QA ni medios verificables; `programacion.json` declara 14:15, fuera de las ventanas vigentes. No se modificó main ni se redispatchó.
- **Pendientes de coordinación:** redactor debe corregir progresión/estructura en nuevos borradores sin alterar claims durante auditoría; las fuentes/claims señalados (pulpo: especie; rana: DOI/source_id de −16 °C; arena: SRC-002 no vinculado; aguacate: DOI omitido y pin institucional no sustentado; ballena: cierre sobreafirmado) requieren corrección del redactor y nueva lectura en frío. Imaginantes/Mj deben reconciliar las cuatro publicaciones y el ID programado de arena, y decidir el paquete Andes de main antes de cualquier dispatch.
- **Evidencia:** `docs/briefs/2026-11-09_CONTROL_COLA.md`, commit de ampliación `c0bb942e50f31386e5640d2427bb0ac8c602dffb` (lectura de vuelta confirmada).
- **Límites:** no se modificaron storyboards, QA, claims, `data/*.json`, estados Grok, workflows, secretos, permisos ni `main`; no hubo dispatch, producción, publicación ni consumo de créditos. El validador Python no se ejecutó porque el checkout local falló por DNS (`Could not resolve host: github.com`).

---

## 2026-11-21 12:03 CDMX — inventario de slots y nuevo borrador

- Se amplió `scripts/registro_editorial.py` para exponer evidencia de ocupación por `fecha + slot_local`, conversiones UTC→CDMX, colisiones entre proyectos, discrepancias de un mismo project_id y referencias de medios ausentes/presentes. Se añadieron pruebas; el archivo de datos canónicos permanece solo lectura.
- El harness aislado ejecutó 14 checks de la nueva lógica. La suite unittest completa no se ejecutó en este run; los checks CodeQL automáticos no se presentan como sustituto de las pruebas unitarias.
- Se reconcilió main contra feature: el 21-nov tiene cinco slots ocupados, dos con publicaciones en main; el 22-nov mantiene 07:00 y 17:00 ocupados y 13:30/19:00/23:30 libres al corte.
- Se creó el radar del 22-nov y el storyboard textual de AT 2025abao para 13:30. La narración tiene 192 palabras, 8 escenas, 84 s totales con cortinilla. No hay QA independiente, medios, cola, estado Grok ni publicación.
- Los feeds RSS/Google Trends no entregaron cuerpos parseables; se registraron los errores observados y se usaron fuentes oficiales como respaldo.
- No se tocó `data/*.json`, main, cola, estados Grok, workflows, secretos ni permisos; no hubo dispatch ni payload a Grok.
- Próxima compuerta: auditor independiente en frío; después validador estructural real y DOI/resolvedor. Mantener 22-nov 23:30 sujeto a noticia del mismo día y ventana de 48 horas.


## 2026-11-30 12:01 CDMX — ChatGPT Auditor — delta de main y revalidación de feeds

- **Alcance:** rama `feature/capcot-video-discovery-continuity`; control del 30-nov, radar del día, Plan Maestro, contrato operativo, workflow Grok, selector/procesador, registro editorial, catálogo, plantilla, proyectos del día, inventario, cola, salidas, parrilla y Actions.
- **Corte de rama:** HEAD previo `410bf7913b7bcbd13846dd074ebd99089c4b83f4`; el último control no tenía storyboards modificados después de su auditoría.
- **Hallazgo nuevo en main (solo lectura):** commit `9d7a3f6d910cf852652e7cff652db3a3cd08c566` agregó `2026-11-30_silicio-aromatico`. Proyecto e inbox comparten blob SHA `eb75ac8dcf5296747f2f15481fe8a56dadca8d4a`; `programacion.json` declara 17:15 CDMX, privado hasta la hora. Estado Grok y salida devolvieron 404. Se documentaron `RECEPCION_GROK_NO_CONFIRMADA`, `PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR` y discrepancia de cupo: seis programaciones visibles frente al máximo cinco. No se tocó main ni se redispatchó.
- **CAPCOT:** los dos proyectos del 30-nov siguen sin promoción; el PASS previo de líquenes no se repitió, la revisión independiente no se puede probar solo desde el JSON y no hay recibo del validador estructural para esos proyectos. Los 12 IDs del 5–7 nov y los 15 del backlog interdiario no tuvieron cambios de storyboard posteriores al corte; no se repitieron QA PASS.
- **Feeds:** la lectura RSS por el lector web alternativo volvió a fallar por tipos XML no soportados/404/no accesibilidad. Se consultó el HTML oficial de Trends México como respaldo; las señales visibles no se trataron como evidencia científica. Se registró el resultado en el radar, sin añadir candidato ni storyboard.
- **Actions/seguridad:** último `CAPCOT — validar preproducción Kuroshio` observado en la rama: SUCCESS, run `46314590907`. No se disparó dispatch. Se conserva el hallazgo Gitleaks de main (tres `generic-api-key`), sin leer valores ni tocar secretos.
- **Archivos modificados y verificados por lectura de vuelta:** `docs/briefs/2026-11-30_CONTROL_COLA.md`, commit `7d216abfe5338c7e2686e0fc0b4a071850a83587`; `docs/briefs/2026-11-30_RADAR_CAPCOT.md`, commit `1ece5fa511e2d8b5dadf76f8ebca2c8a7778d6d7`.
- **Límites:** no se modificaron `data/*.json`, main, cola/estado, workflows, secretos, permisos, medios ni publicaciones; no hubo promoción, dispatch ni consumo de créditos.
- **Siguiente paso:** Mj/Imaginantes debe reconciliar la sexta programación de main y confirmar su estado de plataforma; el auditor no cancela ni reprograma. Mantener los proyectos de feature en staging hasta compuertas completas.
