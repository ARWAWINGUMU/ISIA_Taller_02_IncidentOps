<!--
Sync Impact Report:
- Version change: 1.1.0 → 1.2.0
- Modified principles: Added VI. Evals y Triage Agent Evaluations (ADR-006) for Semana 4 evaluation framework, MLflow containment, Ruff blocking, and offline testability.
- Added sections: Extended Technical Guidelines and SDD Workflow for Semana 4 (ADR006 & `specs/006-triage-agent-evals`).
- Removed sections: None.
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
Los cambios de comportamiento y requisitos de negocio se especifican mediante escenarios BDD en la feature correspondiente (ej. `specs/005-langgraph-triage-agent`, `specs/006-triage-agent-evals`) y se verifican rigurosamente con pytest y Ruff. El ciclo Red-Green-Refactor se aplica a nivel de contrato y aceptación.

### V. Persistencia Intercambiable y Simplicity
La persistencia de datos soporta SQLite y PostgreSQL sin ORM, configurada mediante `DATABASE_URL` y `psycopg` (conforme a ADR-004). Se prioriza la simplicidad (YAGNI), manteniendo contratos limpios, artefactos completos y trazabilidad de decisiones en `docs/adr/`.

### VI. Evals y Triage Agent Evaluations (ADR-006)
Las evaluaciones, experimentación y seguimiento de agentes (MLflow, datasets de validación, scorers) deben residir estrictamente fuera del código fuente de producción (`src/`), ubicándose en directorios especializados (`evals/`). Se establece un bloqueo normativo en las reglas y linters de Ruff para prohibir importaciones o dependencias de `mlflow` dentro de `src/`. Los servicios de evaluación y logging (MLflow y bases de datos dedicadas `db-eval`) operan en contenedores Docker estrictamente aislados. Las pruebas de evaluación deben ser ejecutables offline mediante scorers exactos y un juez parametrizado, respaldadas por calibración humana real documentada.

## Directrices Técnicas y Tecnológicas
- **Stack tecnológico**: Python, pytest, Ruff, LangGraph, FastAPI / CLI nativo, PostgreSQL / SQLite, MLflow (exclusivo en `evals/`).
- **Calidad de código**: Todo el código debe pasar las validaciones de Ruff (incluyendo restricciones normativas contra `mlflow` en `src/`) y pytest sin advertencias críticas.
- **Seguridad y Aislamiento**: Prohibido el acceso o almacenamiento de credenciales en repositorios. Contenedores de evaluación (`db-eval`, `mlflow`) completamente aislados de la infraestructura principal.

## Flujo de Trabajo SDD y Ciclo de Vida
- Todo hito o feature (ej. `specs/005-langgraph-triage-agent`, `specs/006-triage-agent-evals`) se rige por especificaciones en `specs/`, planes de implementación, tareas verificables (`tasks.md`), y evidencias validadas por el autor (Yeiner Arwawingumu Zapata Vallejo).
- Para la Semana 4 (ADR006 y `specs/006-triage-agent-evals`), se respeta rigurosamente la secuencia causal: roadmap, ADR006, constitución, specify, clarify, plan, tasks, analyze y solo después implement (sin ejecutar pruebas, uv ni contenedores antes de implement).
- Las revisiones posteriores y entregas deben cerrar honestamente la tubería SDD preservando contratos y evidencias originales sin alterar la historia artificialmente.

## Governance
- La constitución supersede todas las demás prácticas y directrices del proyecto.
- Los cambios (amendments) a la constitución requieren documentación formal, aprobación explícita y plan de migración si aplica.
- Las revisiones de código y pull requests deben verificar el cumplimiento estricto de los principios constitucionales, incluyendo la separación estricta de evals y bloqueo de `mlflow` en `src/`.
- Autor de la revisión y mantenimiento normativo: Yeiner Arwawingumu Zapata Vallejo.

**Version**: 1.2.0 | **Ratified**: pendiente de revisión académica | **Last Amended**: 2026-12-14

Actualización incorporando ADR006 para el ciclo de la Semana 4 (`specs/006-triage-agent-evals`), manteniendo el compromiso con la arquitectura hexagonal, dominio determinista, evals aisladas fuera de `src`, y trazabilidad integral.
