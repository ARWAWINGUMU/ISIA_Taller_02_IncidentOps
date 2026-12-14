# Entrega IncidentOps

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.

Proyecto original conservado en `evidencia/proyecto_original.zip`. La evidencia de salida inicial usa el estimador local porque tiktoken aún no estaba disponible; los archivos finales identifican el tokenizador real. El código usa Python 3.10 o posterior.

Desde esta carpeta, instalar dependencias y verificar:

```sh
python -m pip install "tiktoken>=0.8.0"
python -m unittest discover -s tests -v
python -m src.triage_rules
python -m src.sla_calculator
python -m src.context_audit --symbol classify_incident_report
python -m src.context_audit --symbol evaluate_sla_status
python -m src.context_audit --compare-formats
```

También puede utilizarse `uv sync` y `uv run python ...`. La primera ejecución de tiktoken requiere acceso a los datos públicos de o200k_base. El calendario excluye festivos y zonas con cambios de horario; revisar el ADR antes de producción. El triaje heurístico no comprende todo el lenguaje natural y las claves agrupan candidatos, no confirman duplicidad.

El estudiante declara que el trabajo manual con el asistente conversacional se realizó en ChatGPT; no se dispone de transcripciones que permitan detallarlo. Los registros disponibles documentan preparación y automatización con Codex. La revisión posterior en contexto limpio de Codex está en evidencia/sesion_limpia y no equivale al flujo manual completo ni a tres consultas independientes. Pendientes: revisión y aprobación docente, consultas independientes, comparación de respuestas y de modelos o modos si la guía las exige. La rúbrica 03 no fue suministrada.



Evidencias: las salidas originales y mediciones históricas se conservan en evidencia/; evidencia/sesion_limpia/ contiene contexto, plantilla, resumen, propuesta, casos, metodología y contraste posterior. Las mediciones anteriores tienen el alcance y fecha indicados en CONTEXT_LOG.md y no describen necesariamente el código actual.

