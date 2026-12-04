# Radar CAPCOT — 2026-12-04

**Corte:** 2026-12-04, consulta de fuentes web disponible.  
**Rol:** investigación/preproducción; no selección editorial ni handoff.  
**Decisión de producción:** NO_ASIGNAR_SLOT / NO_CREAR_STORYBOARD en este run. La lista completa de proyectos, colas profundas, salidas y bloqueados de la rama feature no pudo reconstruirse con el conector de contenidos; no certifico que 06:30–07:30, 16:30–18:00 o 23:30 estén libres. Además, Crossref/resolvedor no respondió mediante la herramienta web, por lo que los DOI quedan pendientes de esa compuerta independiente.

## Fuentes y señal de tendencia

- Los RSS definidos en `scripts/tendencias.py` y Google Trends RSS México no pudieron recuperarse desde la herramienta disponible: las aperturas directas devolvieron `Internal Error: URL is not accessible via this tool`. No se afirma que el script local se haya ejecutado.
- Respaldo oficial consultado: Google Trends México, Trending Now, últimas 24 h: https://trends.google.com/trending?geo=MX&hl=es-mx
- La señal científica visible en Trends fue débil/no específica; “evento de El Niño de 2026–2027” apareció entre búsquedas relacionadas con volumen bajo. No se usa como evidencia científica ni como justificación de un guion.

## Candidatos recientes (publicación 2-dic-2026)

### 1. El tardígrado ya prepara sus células antes de secarse
- **Estudio:** “Pre-adapted translation-inert cytoplasm underlies tardigrade anhydrobiosis”, Nature, publicado 2026-12-02.
- **Fuente primaria del editor:** https://www.nature.com/articles/s41586-026-11365-y
- **DOI declarado por Nature:** https://doi.org/10.1038/s41586-026-11365-y
- **Observación publicada:** el estudio establece un modelo ex vivo de células de almacenamiento de *Ramazzottius varieornatus* y describe un estado citoplasmático denso y con traducción inactiva que aparece antes de la desecación.
- **Inferencia editorial posible:** la resistencia no comenzaría únicamente cuando el animal pierde agua; parte de la preparación celular antecede al secado.
- **Límite:** no convertirlo en “se congela” ni afirmar que todos los tardígrados usan idéntico mecanismo.
- **Estado DOI:** PENDING_CROSSREF; página primaria y DOI visible en Nature, resolvedor/Crossref no confirmado en esta ejecución.

### 2. La melatonina activa un ritmo cerebral sin producir necesariamente sueño
- **Estudio:** “Activation of sleep’s ultradian oscillator by melatonin”, Nature, publicado 2026-12-02.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11363-0
- **DOI declarado:** https://doi.org/10.1038/s41586-026-11363-0
- **Observación publicada:** en el lagarto *Pogona vitticeps*, la extirpación pineal eliminó el ritmo electrofisiológico ultradiano observado durante el sueño; administrar melatonina pudo reactivarlo incluso cuando el animal estaba conductualmente despierto.
- **Inferencia editorial posible:** el ritmo cerebral asociado al sueño y la conducta de dormir son procesos relacionados, pero separables.
- **Límite:** experimento en lagartos; no extrapolar directamente a humanos ni presentarlo como tratamiento.
- **Estado DOI:** PENDING_CROSSREF.

### 3. La “refugio glacial” europeo no estuvo aislado
- **Estudio:** “The dynamic genomic prehistory of glacial western Europe”, Nature, publicado 2026-12-02.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11193-0
- **DOI declarado:** https://doi.org/10.1038/s41586-026-11193-0
- **Observación publicada:** un transecto genómico de 23.000–13.000 años antes del presente muestra persistencia local, pero también pulsos de ascendencia no local, incluyendo señales de origen siberiano, italiano y balcánico.
- **Inferencia editorial posible:** un refugio climático puede conservar continuidad y, a la vez, recibir migraciones.
- **Límite:** no resumirlo como sustitución total de población ni convertir afinidad genética en identidad cultural directa.
- **Estado DOI:** PENDING_CROSSREF.

### 4. Mejorar la reparación genética de células somáticas con CRISPR
- **Estudio:** “Enabling CRISPR-mediated homology-directed repair in somatic cells in vivo”, Nature, publicado 2026-12-02.
- **Fuente primaria:** https://www.nature.com/articles/s41586-026-11360-3
- **DOI declarado:** https://doi.org/10.1038/s41586-026-11360-3
- **Observación publicada:** el artículo presenta un sistema transitorio que recluta CtIP a los sitios de corte CRISPR y reduce la acción antagonista de 53BP1; el resumen disponible reporta una mejora aproximada de 20 veces en knock-ins bialélicos sin marcador en células madre pluripotentes inducidas humanas in vitro.
- **Inferencia editorial posible:** el problema no es solo cortar el ADN, sino favorecer la ruta de reparación que permite insertar la secuencia deseada.
- **Límite:** el título menciona células somáticas in vivo, pero el resultado de 20× citado aquí corresponde a un ensayo in vitro; no presentarlo como eficacia clínica ni terapia lista.
- **Estado DOI:** PENDING_CROSSREF.

## Separación de estados y siguiente paso

- **OBSERVADO:** cuatro páginas de artículos primarios de Nature con fecha de publicación 2026-12-02 y DOI visibles.
- **CÁLCULO:** ninguno añadido.
- **INFERENCIA:** ángulos narrativos propuestos arriba; no son conclusiones adicionales de los autores.
- **RECOMENDACIÓN:** el candidato 2 (melatonina y ritmo ultradiano) ofrece la distinción más clara y contraintuitiva; el candidato 1 (tardígrados) ofrece una imagen mental más inmediata.
- **PENDIENTE:** confirmar cada DOI con Crossref o resolvedor; reconciliar la rotación y los slots con el inventario completo de feature y main; solo entonces elegir un tema/estilo y preparar storyboard. No se ha creado storyboard, cola ni estado Grok.



## Revisión posterior de DOI — 2026-12-04 04:02 CDMX

Se repitió la verificación por dos rutas independientes:

- **Página primaria Nature:** las cuatro páginas del artículo resuelven y muestran el mismo DOI declarado en el radar, título y fecha de publicación 2026-12-02:
  - https://www.nature.com/articles/s41586-026-11365-y
  - https://www.nature.com/articles/s41586-026-11363-0
  - https://www.nature.com/articles/s41586-026-11193-0
  - https://www.nature.com/articles/s41586-026-11360-3
- **Crossref API y resolvedor DOI:** las cuatro aperturas directas devolvieron literalmente `URL is not accessible via this tool`; no se obtuvo respuesta de Crossref ni redirección HTTP del resolvedor en esta sesión.

**Clasificación corregida:** DOI_VISIBLE_EN_FUENTE_PRIMARIA para los cuatro; PENDING_CROSSREF para los cuatro. No convertir la coincidencia visible en Nature en una consulta Crossref exitosa. La compuerta editorial que exige Crossref/resolvedor sigue abierta.

La inspección del artículo CRISPR confirma que el aumento aproximado de 20 veces se informa para inserción bialélica sin marcador en células iPS humanas *in vitro*. El artículo también describe experimentos en hepatocitos de ratón *in vivo*, con resultados y magnitudes distintos. Se conserva la limitación del radar: no atribuir el 20× al experimento in vivo ni a eficacia clínica.

No se asignó slot ni se creó storyboard. Esta nota no cambia la decisión editorial del radar.
