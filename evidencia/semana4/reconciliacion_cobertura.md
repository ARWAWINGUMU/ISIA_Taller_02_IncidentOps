# Corrección verificable de cobertura del juez

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo. Fecha: 2026-12-15.

Se contrastaron las ocho trazas de cada corrida contra sus assessments aceptados
por MLflow. El baseline Gemini 3.7 Flash tiene seis juicios válidos (cuatro yes,
dos no) y dos SCORER_ERROR; su media 0.6666666666666666 se mantiene. El observador
había contado siete debido a un retorno tardío después del timeout del caso 4.
El caso 8 también quedó sin medir. El agente conserva tres juicios válidos
(tres yes) y cinco errores, media 1. No es 100 % sobre ocho justificaciones.

Los snapshots de trazas se conservan en los archivos `*_traces_audit.json`.
Las predicciones, resultados, summaries y métricas originales no se sustituyen.
Se añaden archivos `_reconciled_results.json` y `_reconciled_summary.json` y la
métrica adicional `judge_rows_measured_authoritative`. La bitácora usa esa
cobertura reconciliada, con su procedencia, y mantiene las medias originales.

El defecto se corrigió en los runners: las valoraciones exportadas y la cobertura
se derivan de `EvaluationResult.result_df`, que contiene los errores de timeout
aceptados por el evaluador, en lugar de una lista mutable de callbacks del SDK.
Una prueba offline comprueba que un resultado con error no se mida aunque
contenga un valor tardío, y que NaN no se interprete como no ni como sí.
La suite completa pasó 45 pruebas y 17 subpruebas; las 43/44 anteriores se conservan.
