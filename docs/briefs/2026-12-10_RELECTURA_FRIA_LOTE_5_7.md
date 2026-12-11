# Relectura narrativa en frío — lote 5–7 nov — 2026-12-10, 19:56 CDMX

## Alcance y método

Se recuperaron los 12 `proyectos/<project_id>/storyboard.json` desde `feature/capcot-video-discovery-continuity`. Para la lectura narrativa se extrajo únicamente la narración concatenada por escenas; no se usaron título, resumen, arco, notas ni `narrative_contract` como criterios.

El control CAPCOT de las 15:23 del 10-dic indicó que los 12 SHA se mantenían respecto al corte anterior. Los QA narrativos ya estaban registrados con fecha 18-nov-2026. Para no repetir ni sobrescribir un PASS válido sin cambio de narración, se conservaron los registros existentes. Esta pasada deja constancia de la relectura del texto y del estado almacenado, no crea un segundo `narrative_qa`.

## Resultado leído de GitHub

| project_id | SHA actual de storyboard | QA existente | Score | Checks true | Critical flags existentes |
|---|---|---:|---:|---:|---|
| 2026-11-05_kids-dia-en-venus | `3660c16f866d6ec74471e6ad88e640ea7df7df1d` | PASS | 88 | 7/7 | — |
| 2026-11-05_comida-palomitas | `8c913dc8ad16b005735da9ebe882206d285c96bf` | FAIL | 82 | 5/7 | APERTURA_DEFINICIONAL_NO_IN_MEDIAS_RES; ESCENA_6_REITERA_CAUSAS_DE_GRANOS_NO_REVENTADOS_SIN_INFORMACION_NUEVA |
| 2026-11-05_inter-arboles-se-comunican | `05618f1d5d2cd8f713ee43ac802bcfb04bb9bb1d` | FAIL | 78 | 6/7 | APERTURA_GENERICA_NO_IN_MEDIAS_RES |
| 2026-11-05_inter-rayo-globular | `5cd02d9a5d21ecdbd416a2858e433395cb9acc63` | FAIL | 81 | 6/7 | APERTURA_HISTORICA_DESCRIPTIVA_NO_IN_MEDIAS_RES |
| 2026-11-06_kids-ballena-azul-corazon | `37eda55883011c0f7a2ec022c43e880d33b58313` | FAIL | 80 | 6/7 | PAYOFF_SOBREAFIRMA_CASI_SE_DETIENE |
| 2026-11-06_comida-aguacate-negro | `d63b2afcbf22a579b7d5d8ced11265aca8b3dc2a` | FAIL | 79 | 5/7 | REPETICION_ESCENAS_5_6_SIN_AVANCE_CAUSAL |
| 2026-11-06_inter-ranas-congeladas | `84585c042be07fa1ea52f1c9de310e83a1105f16` | FAIL | 83 | 5/7 | REPETICION_ESCENAS_5_6_LIMITES_DE_ESPECIE_Y_CONDICIONES |
| 2026-11-06_inter-arena-cantante | `386ad015311e277782a09f82a72b7e1118b72e69` | PASS | 94 | 7/7 | — |
| 2026-11-07_kids-huesos-bebe | `981f384d44db08469ef8290b988b96fd26bc4cd0` | FAIL | 82 | 5/7 | ESCENA_6_REPITE_VARIACION_DE_CONTEO_Y_FUSION |
| 2026-11-07_comida-hielo-caliente | `fe8baf47a0e97f4c3607a187f6bac5524546e875` | FAIL | 81 | 6/7 | APERTURA_DE_CREENCIAS_NO_IN_MEDIAS_RES |
| 2026-11-07_inter-pulpo-suenos | `89080ebda22783403d5d8033d52c93dd00bc5fde` | FAIL | 72 | 3/7 | FUENTE_PRIMARIA_CORRESPONDE_A_OCTOPUS_LAQUEUS_NO_INSULARIS; REPETICION_ESCENAS_5_6_Y_PAYOFF_VAGO |
| 2026-11-07_inter-nubes-pesan | `190090e434d16acb4126e83d86fea17ad6e8f4e6` | FAIL | 78 | 5/7 | ESCENA_7_REITERA_CIFRA_Y_LIMITE_SIN_PAYOFF_DE_SUSPENSION |

## Dictamen de esta pasada

- 12/12 archivos recuperados y JSON parseado.
- 2 PASS existentes: Venus (88) y arena cantante (94).
- 10 FAIL existentes; no se reescribieron narraciones ni claims.
- Los dos PASS se conservan sin duplicar el registro de QA.
- No se promovió ningún paquete: el PASS narrativo no sustituye estructura, DOI/Crossref, slot, cruce con `main`, producción previa ni estado individual Grok.
- No se ejecutó el validador Python ni `--check-doi`; por tanto, estructura y DOI quedan **NO VERIFICADOS en esta pasada**.
- No se modificaron `data/*.json`, cola, estados Grok, `main`, medios, publicaciones ni workflows.

**Estado:** EJECUTADO y VERIFICADO — relectura de los 12 storyboards y lectura de vuelta de sus QA existentes.  
**Pendiente:** validación estructural real y DOI/Crossref por paquete antes de considerar cualquier handoff.