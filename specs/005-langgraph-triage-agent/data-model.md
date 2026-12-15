# Modelo de datos — Hito 005

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex. Revisión posterior contra src/domain/models.py.

## Incident
- incident_id: str, identificador persistido, no vacío.
- title: str, no vacío; component: str; severity: P0/P1/P2/P3.
- status: OPEN, IN_PROGRESS, ESCALATION_REQUIRED o RESOLVED.
- created_at: datetime; resolved_at: datetime opcional.
- recommended_team y duplicate_group_key: str opcionales.
El reporte raw_text es entrada del servicio; se indexa junto al vector cuando está disponible el almacén semántico. No es un campo description en Incident.

## TriageResult
- incident_id, severity, component, rationale: campos de la clasificación.
- consistency_ratio: float = 1.0; no es una probabilidad calibrada del LLM.
- recommended_team: str = Backend-Core; duplicate_group_key: str = cadena vacía.
- strategy: str = heuristic por compatibilidad; adaptadores devuelven langgraph_agent o heuristic_fallback.
- similar_incident_ids: tuple[str, ...] = (); máximo tres referencias en el agente; se serializan como lista JSON.

## SimilarIncidentMatch y DuplicateDetectionResult
SimilarIncidentMatch contiene incident_id, similarity y raw_text opcional. El adaptador actual de búsqueda entrega registros dict con estos datos y metadatos persistidos; no se presupone que instancie esta dataclass.
DuplicateDetectionResult contiene is_duplicate, duplicate_of (tupla) y strategy (semantic por defecto). El verificador filtra IDs no recuperados y excluye al propio incidente.

## Parámetros de búsqueda, sin DTO adicional
IncidentSemanticSearchPort.search(query, *, only_open=False, limit=3, min_similarity=0.45) recibe parámetros, no una clase SemanticSearchCriteria. El triaje incluye abiertos y resueltos; el detector de duplicados restringe a abiertos. Los embeddings del índice usan 768 dimensiones. PostgreSQL/pgvector ejecuta la búsqueda real; las pruebas offline usan dobles, no búsqueda vectorial nativa en SQLite.
