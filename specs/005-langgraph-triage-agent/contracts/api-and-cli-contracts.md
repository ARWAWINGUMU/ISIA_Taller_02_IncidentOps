# Contratos existentes — Hito 005

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex.

## REST
POST /api/v1/incidents/triage recibe {"incident_id":"X","raw_text":"Checkout sin cobros"}; devuelve HTTP 200 con incident_id, severity, component, rationale, consistency_ratio, recommended_team, duplicate_group_key, strategy y similar_incident_ids (lista, máximo3). TriageResponse documenta el esquema.

POST /api/v1/incidents recibe {"incident_id":"X","title":"Checkout","raw_text":"Checkout sin cobros"}; incident_id es opcional en creación. Retorna HTTP 201 con los campos de triaje, title, status, created_at, resolved_at, is_duplicate, duplicate_of y triage_strategy. IncidentCreatedResponse documenta el esquema. Entradas vacías se rechazan con HTTP 422; se conserva el resto de endpoints de Semana2.

## CLI
`uv run python -m src.adapters.inbound.cli triage --incident-id X --raw-text "Checkout sin cobros"`

`uv run python -m src.adapters.inbound.cli create --incident-id X --title Checkout --raw-text "Checkout sin cobros"`

Salida JSON con los mismos campos, código0 éxito o1 ante error de validación. No existe el argumento --description.

## MCP stdio
triage_incident(incident_id, raw_text) y create_incident(title, raw_text, incident_id opcional, created_at opcional ISO8601, status=OPEN). Ambas delegan en IncidentService y retornan los campos descritos. Las fechas se serializan como ISO8601. Una entrada inválida genera error controlado por el SDK. No se ofrece una herramienta query_similar_incidents; la recuperación pertenece al grafo.

## Estrategias y paridad
Sin clasificador inyectado, IncidentService conserva heuristic por compatibilidad; la fábrica usa heuristic_fallback sin clave y LangGraphTriageAgent con clave. Los tres adaptadores exponen strategy y similar_incident_ids; creación añade triage_strategy. La paridad se comprueba con el mismo servicio y dobles deterministas: Gemini puede producir respuestas distintas entre llamadas independientes.
