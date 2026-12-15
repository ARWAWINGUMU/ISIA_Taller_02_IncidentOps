<!--
Sync Impact Report:
- Version change: Unversioned (Manual Codex draft) → 1.1.0
- Modified principles: Structured into formal Core Principles (Domain Determinism, Hexagonal Architecture, Agentic Triage & Fallback ADR-005, BDD & Test-First, Interchangeable Persistence).
- Added sections: Core Principles, Technical Guidelines, SDD Workflow & Lifecycle, Governance, Version/Ratification/Last Amended footer.
- Removed sections: None (migrated freeform text into principled sections).
- Follow-up TODOs: None.
-->

# Constitución de IncidentOps

## Core Principles

### I. Dominio Determinista e Independencia
El dominio de IncidentOps permanece puramente determinista y libre de SDKs de IA, llamadas de red directas y dependencias de infraestructura (como MCP o clientes externos de LLM). La lógica de negocio central (`src/domain`) es autosuficiente, libre de efectos secundarios y estrictamente testeable de forma aislada.

### II. Arquitectura Hexagonal y Puertos
El sistema implementa una estricta Arquitectura Hexagonal (`src/domain`, `src/application`, `src/adapters`). Los adaptadores de entrada (REST, CLI) y de salida (persistencia, LLM/Agentes de triaje) delegan exclusivamente en casos de uso a través de puertos definidos, garantizando el desacoplamiento de la infraestructura y frameworks externos.

### III. Triaje Agéntico y Fallback (ADR-005)
La clasificación de incidentes mediante agentes (LangGraph) reside en un adaptador externo detrás de `TriageClassifierPort`. Dicho adaptador debe tolerar fallos de red, ausencia de credenciales, tiempos agotados (timeouts) y salidas inválidas mediante un mecanismo robusto de fallback determinista (`classify_incident_report`). Las pruebas deben ejecutarse sin red utilizando dobles (mocks/stubs).

### IV. Pruebas BDD y Test-First
Los cambios de comportamiento y requisitos de negocio se especifican mediante escenarios BDD en la feature correspondiente (ej. `specs/005-langgraph-triage-agent`) y se verifican rigurosamente con pytest y Ruff. El ciclo Red-Green-Refactor se aplica a nivel de contrato y aceptación.

### V. Persistencia Intercambiable y Simplicity
La persistencia de datos soporta SQLite y PostgreSQL sin ORM, configurada mediante `DATABASE_URL` y `psycopg` (conforme a ADR-004). Se prioriza la simplicidad (YAGNI), manteniendo contratos limpios, artefactos completos y trazabilidad de decisiones en `docs/adr/`.

## Directrices Técnicas y Tecnológicas
- **Stack tecnológico**: Python, pytest, Ruff, LangGraph, FastAPI / CLI nativo, PostgreSQL / SQLite.
- **Calidad de código**: Todo el código debe pasar las validaciones de Ruff y pytest sin advertencias críticas.
- **Seguridad**: Prohibido el acceso o almacenamiento de credenciales en repositorios; manejo seguro de variables de entorno sin comprometer secretos.

## Flujo de Trabajo SDD y Ciclo de Vida
- Todo hito o feature (ej. `specs/005-langgraph-triage-agent`) se rige por especificaciones en `specs/`, planes de implementación, tareas verificables (`tasks.md`), y evidencias posteriores validadas por el autor (Yeiner Arwawingumu Zapata Vallejo).
- Las revisiones posteriores deben cerrar honestamente la tubería SDD preservando contratos y evidencias originales sin alterar la historia artificialmente.

## Governance
- La constitución supersede todas las demás prácticas y directrices del proyecto.
- Los cambios (amendments) a la constitución requieren documentación formal, aprobación explícita y plan de migración si aplica.
- Las revisiones de código y pull requests deben verificar el cumplimiento estricto de los principios constitucionales.
- Autor de la revisión y mantenimiento normativo: Yeiner Arwawingumu Zapata Vallejo.

**Version**: 1.1.0 | **Ratified**: pendiente de revisión académica | **Last Amended**: 2026-12-14

Actualización generada por `/speckit.constitution` en OpenCode, supervisada por
Codex el 2026-12-14 como revisión posterior. No se dispone de una fecha de
ratificación anterior; no se atribuye aprobación personal o docente no registrada.
