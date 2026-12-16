<!--
Sync Impact Report:
- Version change: 1.2.0 → 1.3.0
- Modified principles: Updated principles to incorporate ADR007 (Security Hardening, domain without prompts/guardrails/SDK, external data delimitation, least privilege, optional API auth, >=80% coverage, Ruff S in CI) and clarified Principle VI regarding MLflow tracing exception (optional/disabled by default in src/adapters/outbound/observability.py).
- Added sections: Updated Technical Guidelines and SDD Workflow for Semana 5 (roadmap007 → ADR007 → specs/007-security-hardening-gates).
- Removed sections: None.
- Follow-up TODOs: None.
-->

# Constitución de IncidentOps

## Core Principles

### I. Dominio Determinista e Independencia
El dominio de IncidentOps permanece puramente determinista y libre de SDKs de IA, prompts, guardrails, llamadas de red directas y dependencias de infraestructura. La lógica de negocio central (`src/domain`) es autosuficiente, libre de efectos secundarios y estrictamente testeable de forma aislada.

### II. Arquitectura Hexagonal y Puertos
El sistema implementa una estricta Arquitectura Hexagonal (`src/domain`, `src/application`, `src/adapters`). Los adaptadores de entrada (REST, CLI) y de salida (persistencia, agentes de triaje, observabilidad) delegan exclusivamente en casos de uso a través de puertos definidos, garantizando el desacoplamiento de la infraestructura y frameworks externos.

### III. Triaje Agéntico, Fallback y Seguridad (ADR-005, ADR-007)
La clasificación de incidentes mediante agentes reside en un adaptador externo detrás de `TriageClassifierPort`. Dicho adaptador tolera fallos de red, ausencia de credenciales, timeouts y salidas inválidas mediante fallback determinista. Se aplican políticas de mínimo privilegio y delimitación estricta de datos externos en fronteras (V1–V4).

### IV. Pruebas BDD, Cobertura y Test-First (>=80%)
Los cambios de comportamiento se especifican mediante escenarios BDD (`specs/007-security-hardening-gates`) y se verifican con pytest (cobertura combinada >=80% sobre `src/domain` y `src/application`) y Ruff. El ciclo Red-Green-Refactor se aplica a nivel de contrato y aceptación, precedido por la gobernanza causal obligatoria. La cobertura de líneas no equivale a seguridad.

### V. Persistencia Intercambiable y Simplicity (ADR-004)
La persistencia mantiene SQLite y PostgreSQL sin ORM, configurada mediante DATABASE_URL y puertos de repositorio. Se conserva el principio previo de simplicidad, contratos intercambiables y trazabilidad de decisiones; el hardening no lo reemplaza.

### VI. Evals, Observability y MLflow (ADR-006, ADR-007)
Las evaluaciones y datasets de validación residen estrictamente fuera de `src/` (`evals/`). Se prohíbe MLflow en dominio, aplicación y adaptadores de entrada. Se contempla una excepción limitada y estrictamente controlada para tracing de MLflow opcional y desactivado por defecto en `src/adapters/outbound/observability.py`.

### VII. Seguridad, Delimitación y Autenticación API Opcional (ADR-007)
Se aplican delimitación de datos externos, mínimo privilegio en adaptadores,
autenticación API opcional y análisis estático Ruff S en CI. El servidor MCP es
un adaptador primario; los agentes, guardrails y observabilidad son secundarios.
La comparación de API keys es constante en tiempo, sin afirmar autenticación
HMAC, autorización por tenant ni inmunidad universal frente a prompt injection.

## Directrices Técnicas y Tecnológicas
- **Stack tecnológico**: Python, pytest, Ruff (con reglas de seguridad Ruff S activas), LangGraph, FastAPI / CLI nativo, PostgreSQL / SQLite, MLflow (exclusivo en `evals/`, con excepción limitada de tracing opcional en `src/adapters/outbound/observability.py`).
- **Calidad de código**: Todo el código debe pasar las validaciones de Ruff (incluyendo Ruff S), pytest (cobertura >=80%) y pruebas BDD sin advertencias críticas.
- **Seguridad y Aislamiento**: Delimitación de datos externos, mínimo privilegio, auth API opcional, prohibido almacenamiento de credenciales en repositorios. Contenedores de evaluación completamente aislados.

## Flujo de Trabajo SDD y Ciclo de Vida
- Todo hito o feature (ej. `specs/007-security-hardening-gates`) se rige por especificaciones en `specs/`, planes de implementación, tareas verificables (`tasks.md`), y evidencias validadas por el autor (Yeiner Arwawingumu Zapata Vallejo).
- Para la Semana 5 (ADR007 y `specs/007-security-hardening-gates`), se respeta rigurosamente la secuencia causal ANTES de implementar: roadmap007 → ADR007 → constitución → specify → clarify → plan → tasks → analyze → implement (sin editar src, tests, evals, Dockerfile, pyproject/lock ni ejecutar uv/pruebas/contenedores antes de implementar).
- Las revisiones posteriores y entregas deben cerrar honestamente la tubería SDD preservando contratos y evidencias originales sin alterar la historia artificialmente.

## Governance
- La constitución supersede todas las demás prácticas y directrices del proyecto.
- Los cambios (amendments) a la constitución requieren documentación formal, aprobación explícita y plan de migración si aplica.
- Las revisiones de código y pull requests deben verificar el cumplimiento estricto de los principios constitucionales, incluyendo seguridad (Ruff S, mínimo privilegio, delimitación de datos) y contención de MLflow.
- Autor de la revisión y mantenimiento normativo: Yeiner Arwawingumu Zapata Vallejo.

**Version**: 1.3.0 | **Ratified**: pendiente de revisión académica | **Last Amended**: 2026-12-15

Actualización incorporando ADR007 para el ciclo de la Semana 5 (`specs/007-security-hardening-gates`), estableciendo dominio sin prompts/guardrails/SDK, delimitación de datos externos, mínimo privilegio, autenticación API opcional, cobertura >=80%, Ruff S en CI, y aclarando la excepción limitada de MLflow tracing en `src/adapters/outbound/observability.py`, manteniendo el compromiso con la arquitectura hexagonal y trazabilidad integral.
