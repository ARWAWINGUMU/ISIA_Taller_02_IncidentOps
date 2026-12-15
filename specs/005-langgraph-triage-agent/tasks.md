# Tareas 005 — cierre SDD posterior

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.
Revisión contra contratos existentes; los artefactos generados antes de corregir nombres se conservan en las evidencias SDD. La etapa implement verifica lo ya construido y no simula una implementación anterior.

## Dominio y aplicación
- [x] T001 Extender TriageResult.strategy y TriageResult.similar_incident_ids en src/domain/models.py; conservar defaults (data-model.md: TriageResult).
- [x] T002 Mantener SimilarIncidentMatch y DuplicateDetectionResult (data-model.md: SimilarIncidentMatch y DuplicateDetectionResult).
- [x] T003 Definir TriageClassifierPort, IncidentSemanticSearchPort y DuplicateDetectorPort en src/application/ports.py.
- [x] T004 Inyectar clasificación opcional en IncidentService para triaje y creación sin cambiar contratos anteriores.

## Adaptadores secundarios
- [x] T005 Implementar recuperación, razonamiento y fallback en src/adapters/outbound/langgraph_triage_agent.py.
- [x] T006 Usar parámetros only_open=False, limit=3, min_similarity=0.45; continuar si falla la búsqueda.
- [x] T007 Validar literales de clasificación y activar fallback ante error, timeout o salida inválida.
- [x] T008 Configurar fábrica con agente cuando existe clave y respaldo cuando falta; timeout del modelo 15s.
- [x] T009 Persistir vectores768 en PostgreSQL/pgvector y verificar duplicados con candidatos abiertos; excluir ID propio y ajenos.

## Adaptadores primarios y contratos
- [x] T010 Documentar TriageResponse e IncidentCreatedResponse y exponerlos en /api/v1/incidents/triage y /api/v1/incidents.
- [x] T011 Mantener JSON CLI y MCP con strategy, similar_incident_ids y triage_strategy en creación; documentar herramientas MCP.
- [x] T012 Validar entradas vacías antes de clasificar y consultar el índice: HTTP422, CLI1, error MCP controlado.

## Verificación y entrega
- [x] T013 Verificar escenarios BDD offline con dobles y aislar la suite de claves heredadas en tests/conftest.py.
- [x] T014 Comprobar paridad REST/CLI/MCP con el mismo servicio y conexión MCP stdio real.
- [x] T015 Ejecutar Ruff y suite completa sin SDKs externos en dominio/aplicación.
- [x] T016 Conservar seis casos reales de OpenCode: cinco agente y uno MCP sin clave, con referencias de1/2 en5.
- [x] T017 Preservar evidencias previas, actualizar bitácora y documentar límites semánticos y cronología posterior.
- [x] T018 Verificar exclusión de credenciales y preparar entrega acumulada para GitHub.

Las casillas se contrastan con código y evidencias. La ratificación académica del ADR no es una tarea técnica cuya aprobación se invente.
