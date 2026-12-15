# Entrega acumulada IncidentOps — Semana 3

Enlace de esta entrega: [Release Semana 3](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-3).
La [Semana 2](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-2) se conserva por separado en el mismo repositorio.

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.

Incluye las semanas anteriores, MCP stdio, pgvector, detector de duplicados y triaje LangGraph con respaldo determinista. Ver [README](./README.md), [bitácora completa con seis casos reales](./TRIAGE_AGENT_LOG.md) y [tareas verificadas](./specs/005-langgraph-triage-agent/tasks.md).

Los comandos Spec Kit se ejecutaron en OpenCode como revisión posterior a la implementación. Se conservan las respuestas reales y copias previas; esto no acredita el orden causal anterior al código exigido por la guía. El análisis técnico fue preparado con Codex para revisión del estudiante y no se atribuye a una reflexión personal no recibida.

La evidencia incluye Ruff, pytest verbose, paridad REST/CLI/MCP y seis llamadas reales de OpenCode: cinco langgraph_agent y un heuristic_fallback sin clave en MCP. Las referencias semánticas pueden ser irrelevantes y no confirman duplicidad.

La clave local, entornos, cachés, herramientas descargadas, bases locales y .git quedan excluidos del ZIP. Las mediciones históricas de context_audit conservan su fecha y alcance; no se sobrescribieron ni se presentan como mediciones actuales.

Instalación: `uv sync`; configuración pública en [.env.example](./.env.example). PostgreSQL: `docker compose up -d db`; API: `docker compose up --build -d api`. Para convivir con Semana 2, definir `INCIDENTOPS_PORT=8001`. Las credenciales de PostgreSQL en Compose son solo para desarrollo local.
