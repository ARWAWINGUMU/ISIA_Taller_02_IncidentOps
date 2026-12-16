# IncidentOps — Semana 5: seguridad y calidad

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
La [entrega completa de Semana 4](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4) conserva su etiqueta y ZIP.
La semana 5 se trabaja en `007-security-hardening-gates`: [bitácora de seguridad](./QA_SECURITY_LOG.md), [estado y reproducción](./LEEME_ENTREGA.md), [ADR-007](./docs/adr/007-estrategia-seguridad-y-guardrails-en-adaptadores.md) y [evidencias](./evidencia/semana5/INDICE.md).
La revisión personal de dos hallazgos fue confirmada expresamente por el estudiante el 16 de diciembre de 2026. [Entrega Semana 5 y ZIP](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-5).

## Historial de entregas

# IncidentOps — Semana 4

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
El hito 006 incorpora evaluación aislada de triaje y deduplicación con MLflow.
Ver [bitácora de Semana 4](./EVALS_LOG.md), [instrucciones de evaluación](./evals/README.md)
y [ADR-006](./docs/adr/006-plataforma-evaluacion-agentes-mlflow.md).
La [revisión personal confirmada](./evals/REVISION_HUMANA.md) contiene diez
valoraciones del estudiante: acuerdo humano–juez 90 %, kappa 0,8.
Se conservan el apoyo previo y su adopción personal explícita. Ver
[Release Semana 4](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4).
Las versiones de Semana 2 y 3 conservan sus etiquetas.

## Entregas por semana

| Entrega | Código conservado | Versión y descarga |
|---|---|---|
| Semana 2 — SDD y arquitectura hexagonal | [Etiqueta semana-2](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/tree/semana-2) | [Release Semana 2](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-2) |
| Semana 3 — MCP, LangGraph y recuperación semántica | [Etiqueta semana-3](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/tree/semana-3) | [Release Semana 3 y ZIP](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-3) |
| Semana 4 — Evaluaciones, MLflow y calibración personal | [Etiqueta semana-4](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/tree/semana-4) | [Release Semana 4 y ZIP](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4) |

Cada etiqueta identifica un commit distinto de la entrega acumulada. Para evaluar
una semana, usar su enlace de versión; `main` contiene el estado más reciente.

Proyecto del taller de Ingeniería de Software Asistida por IA. Estudiante: Yeiner Arwawingumu Zapata Vallejo. El dominio se comparte entre API y CLI; SQLite es el almacenamiento local predeterminado y PostgreSQL se selecciona mediante DATABASE_URL.

## Ejecutar

Desde esta carpeta, `uv sync`, `uv run pytest -v` y `uv run ruff check src/`. Para levantar PostgreSQL y API: `docker compose up --build -d`; consultar `http://localhost:8000/health`. El archivo Compose contiene credenciales de demostración para ejecución local, no de producción.

La CLI ofrece `triage`, `summary`, `create`, `sla` y `health`. Para persistir datos entre invocaciones CLI, definir DATABASE_URL como `sqlite:///ruta.db` o una URL PostgreSQL; el predeterminado `:memory:` se pierde al cerrar cada proceso.

La documentación de decisiones está en `docs/adr`, las especificaciones en `specs` y la metodología y limitaciones reales en `SDD_LOG.md`. Los registros de Semana 1 se conservan en `evidencia`.

## Triaje agéntico y MCP — Semana 3

El hito 005 incorpora un clasificador LangGraph con recuperación de hasta tres
incidentes similares y respaldo determinista si falta la clave, el modelo falla o
su salida es inválida. Los antecedentes son referencias, no una prueba de que dos
reportes sean el mismo incidente. El dominio conserva sus reglas sin dependencias
de los SDK de IA.

Copiar `.env.example` a `.env` y configurar la clave local de Gemini. No publicar
`.env`. Verificar la conexión con `uv run --env-file .env scripts/poc_gemini_api.py`.
Para MCP desde OpenCode, iniciar OpenCode con las variables del archivo cargadas;
`opencode.json` utiliza referencias `{env:...}` y arranca el servidor con
`uv run --no-sync python -m src.adapters.inbound.mcp_server`.

`docker compose up -d db` levanta pgvector y expone PostgreSQL solo en la interfaz
local, en el puerto 5432 por defecto. Si otro servicio ocupa ese puerto, configurar
`INCIDENTOPS_DB_PORT` y ajustar `DATABASE_URL`. Para ejecutar simultáneamente la API
de Semana 2 y la de Semana 3, configurar `INCIDENTOPS_PORT=8001` para esta última.

La prueba reproducible `scripts/verificar_opencode.py` ejecuta los casos de la guía
en sesiones nuevas de OpenCode y guarda prompts y respuestas de herramientas.
Requiere OpenCode en PATH o indicado por OPENCODE_EXE (también admite la instalación
local en `.tools`), Gemini configurado y la base
de datos disponible. Las evidencias y el alcance real de lo ejecutado se documentan
en [TRIAGE_AGENT_LOG.md](./TRIAGE_AGENT_LOG.md).

La revisión posterior ejecutó la tubería completa Spec Kit en OpenCode. Las seis
pruebas MCP y las salidas completas de pytest y Ruff están en la bitácora; se
conserva la limitación de que el cierre SDD ocurrió después de implementar.
La entrega es acumulada sobre el repositorio de Semana 2, según la guía.
