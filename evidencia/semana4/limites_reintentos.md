# Alcance real de la configuración de reintentos

Fecha: 2026-12-15. Estudiante: Yeiner Arwawingumu Zapata Vallejo.

Al investigar la lentitud se inspeccionó el código instalado de MLflow 3.18:
`genai/judges/adapters/utils.py`, `gateway_adapter.py`, `litellm_adapter.py`
y `environment_variables.py`. Gemini utiliza el adaptador nativo Gateway antes
de LiteLLM. Esa ruta tiene num_retries=10 y timeout HTTP de 300 segundos por
defecto. `MLFLOW_GENAI_EVAL_MAX_RETRIES=0` controla el harness de evaluación,
no todos los reintentos internos del proveedor. El retry_policy de LiteLLM
no limita la ruta nativa; se retiró del runner y se corrigió la descripción.

La primera reevaluación se inició con un parámetro llamado judge_retries=0.
Su significado correcto era harness_retries=0; no se afirma un límite global
inexistente. Se conserva este intento y su configuración en los registros,
sin alterar resultados para aparentar mejor disponibilidad. La comprobación
simple de disponibilidad de un modelo no garantiza cuota suficiente para
dieciséis juicios con contexto completo.
