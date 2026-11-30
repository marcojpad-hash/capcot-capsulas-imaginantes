# Flujo externo CAPCOT — ChatGPT → GitHub → Grok

> Contrato superior de responsabilidades y capacidad: \`docs/CONTRATO_OPERATIVO_UNIFICADO.md\`. El código admite hasta cinco cápsulas por fecha (máximo dos propias y cinco externas, con tope global de cinco). Las ventanas variables activas se leen en solo lectura desde `main:data/horarios.json`; `23:30` es el slot fijo del dato del día. Las ventanas en prueba no son asignables; ver `scripts/rotacion.py`.

## Roles
- ChatGPT: investigación, verificación, brief y storyboard textual.
- Grok: selección editorial final, producción audiovisual, QA oficial y publicación.
- GitHub: contrato de handoff y registro verificable.

No suponer que Grok consulta la cola en segundo plano. La recepción solo se confirma con lectura/estado registrado.

## Entrada y staging narrativo
ChatGPT trabaja exclusivamente en feature/capcot-video-discovery-continuity y crea:
- docs/briefs/YYYY-MM-DD_RADAR_CAPCOT.md
- borrador: proyectos/YYYY-MM-DD_slug/storyboard.json

El investigador no escribe ni deja borradores en cola/entrada/. En `proyectos/<project_id>/storyboard.json` puede ejecutar `python3 scripts/validar_storyboard.py <ruta> --structural-only`; ese modo no exige ni crea `narrative_qa` y no autoriza handoff. El auditor CAPCOT, como revisor distinto y en una ejecución/conversación separada, realiza QA en frío leyendo únicamente la narración concatenada. Registra `narrative_qa` conforme a docs/QA_NARRATIVO_EN_FRIO.md. Para el handoff usa el modo completo del validador, que exige PASS (>=85, siete checks true, flags vacíos), y `--check-doi`: Crossref con fallback `doi.org`, o comprobación HTTP de la URL primaria cuando no hay DOI. Solo entonces crea/promueve la copia en cola/entrada/YYYY-MM-DD_slug.json. Si falla, no promueve; cualquier copia heredada en cola se mueve a cola/bloqueados/<project_id>/storyboard.json conservando el contenido.

El storyboard incorpora fuentes, identificadores por escena, mapa, dato/gráfico, biblia visual/tipográfica, voz prevista, ambiente y SFX. No genera medios ni directorios de frames; no altera data/*.json.

## Recepción y producción de Grok
1. Lee brief y JSON.
2. Verifica fuentes, DOI, claims, coordenadas y rotación.
3. Decide seleccionar, devolver o rechazar.
4. Si selecciona, genera assets y asigna rutas en la etapa de producción.
5. Ejecuta render y QA oficial.
6. Decide y ejecuta publicación conforme a permisos.
7. Registra estados y evidencia.

El validador acepta storyboards textuales sin rutas de assets. El pipeline de producción asigna rutas después. La entrada original se conserva si falla la ejecución de producción y se retira únicamente después de una ejecución con código de salida cero. `--dry-run` nunca la elimina. \`procesar_cola.py\` solo selecciona entradas cuya fecha coincide con \`--fecha\`; no consume automáticamente la cola histórica más antigua.

## Estados
- \`PROPUESTA_EN_COLA\`
- \`RECIBIDO_POR_GROK\`
- \`SELECCIONADO\` / \`DEVUELTO\` / \`RECHAZADO\`
- \`EN_PRODUCCION\`
- \`QA_APROBADO\` / \`QA_RECHAZADO\`
- \`PUBLICADO\`

Un estado no implica el siguiente. Un storyboard no prueba recepción; un paquete de medios no prueba QA; QA no prueba publicación.

## Límites
ChatGPT no usa \`--publicar\`, no programa, no modifica \`main\`, no hace merge, no modifica \`data/*.json\`, no toca Motor U6 ni motores canónicos, no consume créditos y no declara QA oficial. La continuidad audiovisual aplica a la etapa de Grok, no autoriza a ChatGPT a generar medios.


## 6. Confirmación machine-readable de Grok

El storyboard no confirma recepción. Para cada candidato, Grok debe crear/actualizar cola/estado/YYYY-MM-DD_slug.json siguiendo docs/GROK_STATUS_CONTRACT.md y templates/grok_status.template.json.

- Sin archivo de estado: recepción no confirmada.
- RECIBIDO_POR_GROK: leído por Grok.
- SELECCIONADO/DEVUELTO/RECHAZADO: decisión editorial.
- EN_PRODUCCION: producción iniciada.
- QA_APROBADO/QA_RECHAZADO: QA oficial con evidencia.
- PUBLICADO: URL/ID y fecha confirmados.

ChatGPT no crea ni modifica ese archivo; solo lo lee. No se declara aceptación por la mera existencia del storyboard.
