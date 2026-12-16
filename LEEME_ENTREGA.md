# Entrega acumulada IncidentOps — Semana 5

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.

La [Semana 4 está publicada y completa](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4).
La semana 5 implementa seguridad V1–V4, ADR-007, trazas opcionales, EDD real antes/después, autenticación REST opcional, MCP de solo lectura y gates de CI. Consultar [QA_SECURITY_LOG](./QA_SECURITY_LOG.md) y [evidencias](./evidencia/semana5/INDICE.md).

Verificación local: 73 pruebas y 17 subpruebas, cobertura conjunta 81,95 %, Ruff normal/S sin hallazgos y Compose válido. En ambos agentes GREEN obtuvo 6/6 resultados esperados, cuatro ataques y dos benignos; cero llamadas a juez. Los registros poison temporales se limpiaron; se verifican tablas de incidentes y embeddings. Estos resultados de corpus pequeño no acreditan seguridad universal.

Enlace de entrega: [Release Semana 5 y ZIP](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-5). Código y evidencias: [Pull request Semana 5](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/pull/1). La Semana 4 conserva su versión independiente.

Revisión personal completada: el estudiante adoptó expresamente los dos hallazgos y sus correcciones el 16 de diciembre de 2026; [confirmación](./evidencia/semana5/confirmacion_revision_personal.json). No quedan actividades académicas pendientes identificadas; se conserva la limitación de una traza ausente descrita abajo. GitHub Actions remoto aprobó todos los gates en [la corrida del commit 8627e98](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/actions/runs/49721299603). La revisión personal confirmada de Semana 4 permanece válida solo para esa semana. La bitácora distingue revisión automatizada y humana; no se atribuyen al estudiante conclusiones aún no adoptadas.

Docker final construido y ejecutado: appuser, UID10001. Trazas GREEN: dedup12/12 y triage11/12 esperadas; falta un span de ejecución de triage por fallo de exportación, sin pérdida de las seis predicciones ni sus métricas. Esta limitación queda documentada y no se presenta como cobertura completa de tracing.

Reproducir: `uv sync --frozen`; `uv run pytest -v --cov=src/domain --cov=src/application --cov-report=term-missing --cov-fail-under=80`; `uv run ruff check src tests evals`; `uv run ruff check --select S src/`.
EDD: `uv run --env-file .env python -m evals.run_triage_security_eval --phase before` y `--phase after`; análogo para `evals.run_dedup_security_eval`. Solo db-eval (`incidentops_eval`), Gemini real y MLflow local. Las claves nunca se incluyen en la entrega.

Configuración: `INCIDENTOPS_MCP_READONLY=true` por defecto; solo `false` en el entorno confiable del servidor habilita escritura. `INCIDENTOPS_API_KEY` vacío conserva acceso REST abierto; configurado requiere `X-API-Key` en todas las rutas de incidentes. `/health` permanece público. `MLFLOW_TRACING_ENABLED=false` por defecto. Docker ejecuta appuser UID10001; redes con CA propia pueden pasar `docker build --secret id=build_ca,src=ruta/ca.pem .`, sin desactivar TLS.

## Registro conservado de Semana 4

# Entrega acumulada IncidentOps — Semana 4

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.

Enlace de entrega: [Release Semana 4 y ZIP](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4).

El trabajo de Semana 4 está en la rama `006-triage-agent-evals`. Se incorporan
MLflow 3.18, PostgreSQL/pgvector aislado para evaluación, diez casos de triaje,
ocho de deduplicación, scorers exactos, jueces reales y pruebas offline.
Consultar [EVALS_LOG](./EVALS_LOG.md), [reproducción](./evals/README.md) y
[evidencias](./evidencia/semana4/INDICE.md).

Las comparaciones de triaje y deduplicación están exportadas con sus
coberturas y las limitaciones del proveedor. Se conservan también los intentos
interrumpidos por cuota y el cambio de juez en deduplicación.
La [evaluación personal del estudiante](./evals/REVISION_HUMANA.md) fue revisada
y adoptada explícitamente por él en chat. Diez pares válidos: TP=5, TN=4, FP=1,
FN=0, acuerdo 90 % y kappa 0,8. Se conserva la procedencia del apoyo previo.

Verificación final: 45 pruebas y 17 subpruebas aprobadas, Ruff sin errores.
La decisión de duplicidad acertó 6/8 con reglas y 8/8 con el agente. La calidad
del juez dedup se midió solo en 6/8 y 3/8 respectivamente por cuotas/timeouts;
no se presenta su media como evaluación completa de las ocho justificaciones.
La exactitud de severidad de triaje pasó de 7/10 a 9/10; equipo 9/10 en ambos.

La gobernanza de Semana 4 y la especificación se guardaron antes del código.
Codex automatizó OpenCode y corrigió su primer borrador de implementación por
defectos comprobados, preservando las salidas originales. Los ocho casos dedup
son una reconstrucción declarada, no evidencia de una práctica guiada anterior.
El código Python runtime de Semana 3 permanece intacto; las modificaciones de
src/ son reglas Ruff para impedir dependencias del evaluador.

## Versiones anteriores conservadas

Enlace de la entrega anterior: [Release Semana 3](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-3).
La [Semana 2](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-2) se conserva por separado en el mismo repositorio.

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.

Incluye las semanas anteriores, MCP stdio, pgvector, detector de duplicados y triaje LangGraph con respaldo determinista. Ver [README](./README.md), [bitácora completa con seis casos reales](./TRIAGE_AGENT_LOG.md) y [tareas verificadas](./specs/005-langgraph-triage-agent/tasks.md).

Los comandos Spec Kit se ejecutaron en OpenCode como revisión posterior a la implementación. Se conservan las respuestas reales y copias previas; esto no acredita el orden causal anterior al código exigido por la guía. El análisis técnico fue preparado con Codex para revisión del estudiante y no se atribuye a una reflexión personal no recibida.

La evidencia incluye Ruff, pytest verbose, paridad REST/CLI/MCP y seis llamadas reales de OpenCode: cinco langgraph_agent y un heuristic_fallback sin clave en MCP. Las referencias semánticas pueden ser irrelevantes y no confirman duplicidad.

La clave local, entornos, cachés, herramientas descargadas, bases locales y .git quedan excluidos del ZIP. Las mediciones históricas de context_audit conservan su fecha y alcance; no se sobrescribieron ni se presentan como mediciones actuales.

Instalación: `uv sync`; configuración pública en [.env.example](./.env.example). PostgreSQL: `docker compose up -d db`; API: `docker compose up --build -d api`. Para convivir con Semana 2, definir `INCIDENTOPS_PORT=8001`. Las credenciales de PostgreSQL en Compose son solo para desarrollo local.
