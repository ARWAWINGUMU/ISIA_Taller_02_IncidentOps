# Plan de Implementación: Hito 005 - Triaje Agéntico con Respaldo y RAG Semántico

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.

## 1. Enfoque Arquitectónico y Diseño de Puertos y Adaptadores
- **Dominio (`src/domain`)**: Permanece puro y determinista (reglas de severidad, componentes, cálculo de SLA, reglas de duplicidad). Sin dependencias de frameworks de IA, ORM o SDKs externos.
- **Aplicación (`src/application`)**:
  - `TriageClassifierPort`: Puerto de clasificación agéntica.
  - `IncidentSemanticSearchPort`: Puerto para búsqueda de incidentes similares mediante vectores semánticos.
  - `IncidentService`: Orquestador central compartido por todos los adaptadores primarios (REST, CLI, MCP).
- **Adaptadores (`src/adapters`)**:
  - `inbound`: REST (FastAPI), CLI (Typer), MCP (servidor stdio).
  - `outbound`: Adaptador LangGraph (LangGraph/Gemini), adaptador de persistencia PostgreSQL (pgvector) y adaptadores dobles offline para pruebas aisladas.

## 2. Fases de Implementación y Tareas
1. **Fase 1 - Componentes Base y Prerrequisitos**:
   - Definir puerto de búsqueda semántica y almacenamiento con soporte vectorial (pgvector).
   - Implementar detector de duplicados basado en similitud y reglas de estado abiertos/resueltos.
   - Construir servidor MCP basado en stdio conectado a `IncidentService`.
2. **Fase 2 - Puertos y Modelo de Clasificación**:
   - Extender el resultado de triaje y definir `TriageClassifierPort`.
   - Asegurar que el dominio no dependa de SDKs de terceros.
3. **Fase 3 - Grafo, Recuperación y Fallback**:
   - Implementar el flujo LangGraph para recuperación de hasta 3 antecedentes ($\text{similitud} \ge 0.45$), clasificación estructurada validada con Pydantic.
   - Implementar el clasificador heurístico de respaldo (`heuristic_fallback`) activado ante ausencia de credenciales, timeouts (15s) o fallos de IA.
4. **Fase 4 - Integración y Validación Omnicanal**:
   - Inyectar el clasificador por factoría en las interfaces REST, CLI y MCP.
   - Ejecutar pruebas con dobles offline y verificar pruebas reales con Gemini / pgvector cuando corresponda.

## 3. Riesgos y Mitigaciones

Pruebas offline: `Search`, `FailedSearch`, `Model`, `BrokenModel` e `InvalidModel`
en tests/test_spec_005_triage_agent.py implementan los dobles de búsqueda y
clasificación. SQLite almacena incidentes para esas pruebas; no implementa
búsqueda vectorial. tests/conftest.py elimina credenciales heredadas antes de
importar los módulos y selecciona una base SQLite en memoria.
- **Riesgo**: Indisponibilidad de API de IA o credenciales faltantes.
  - **Mitigación**: Activación automática de `heuristic_fallback` garantizando respuesta operativa.
- **Riesgo**: Latencia en consultas vectoriales de antecedentes.
  - **Mitigación**: Máximo tres antecedentes y timeout de 15 segundos en el cliente de clasificación; el tiempo total incluye recuperación y otras operaciones.
