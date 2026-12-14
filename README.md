# IncidentOps — Semana 2

Proyecto del taller de Ingeniería de Software Asistida por IA. Estudiante: Yeiner Arwawingumu Zapata Vallejo. El dominio se comparte entre API y CLI; SQLite es el almacenamiento local predeterminado y PostgreSQL se selecciona mediante DATABASE_URL.

## Ejecutar

Desde esta carpeta, `uv sync`, `uv run pytest -v` y `uv run ruff check src/`. Para levantar PostgreSQL y API: `docker compose up --build -d`; consultar `http://localhost:8000/health`. El archivo Compose contiene credenciales de demostración para ejecución local, no de producción.

La CLI ofrece `triage`, `summary`, `create`, `sla` y `health`. Para persistir datos entre invocaciones CLI, definir DATABASE_URL como `sqlite:///ruta.db` o una URL PostgreSQL; el predeterminado `:memory:` se pierde al cerrar cada proceso.

La documentación de decisiones está en `docs/adr`, las especificaciones en `specs` y la metodología y limitaciones reales en `SDD_LOG.md`. Los registros de Semana 1 se conservan en `evidencia`.
