# Implementation Plan: Security Hardening and Quality Gates (Semana 5)

**Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15 | **Spec**: [spec.md](./spec.md)

## Summary

Implement robust security hardening and quality gates across IncidentOps (Semana 5). Focuses on boundary sanitization (`inspect_and_sanitize_text`, `wrap_untrusted_xml`, `sanitize_similar_matches`), deterministic security floors (`enforce_triage_security_floor`), outbound adapters for guardrails (`agent_guardrails.py`) and MLflow observability (`observability.py`), V2 duplicate detection evaluation hardening with 6 exact dataset IDs and dedicated security scorers, V3 MCP read-only default with explicit opt-out (`INCIDENTOPS_MCP_READONLY`), API request size limits and optional API key authentication (`X-API-Key` with `hmac.compare_digest`), safe 500 error handling, Ruff security linting (`--select S`), 80% test coverage threshold, and non-root Docker container (`appuser`).

## Technical Context

**Language/Version**: Python >=3.10 (se conserva el mínimo del proyecto)

**Primary Dependencies**: FastAPI, LangGraph, Pydantic, MLflow (optional tracing), SQLite / PostgreSQL

**Storage**: SQLite (unit tests) / PostgreSQL (`db-eval` isolated container)

**Testing**: pytest, pytest-cov, Ruff (with `--select S`)

**Target Platform**: Linux / Windows Server

**Project Type**: web-service / CLI / agentic evaluation system

**Performance Goals**: Registrar latencias reales y tolerar fallos; no se fija un p95 no solicitado ni se promete latencia de red del proveedor.

**Constraints**: Offline-capable test execution, strict security isolation, non-root execution

**Scale/Scope**: Modular security hardening of existing domain, application, and adapter layers across IncidentOps.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Principle I (Deterministic Domain & Independence)**: PASS. Domain remains pure and free of AI SDKs, prompts, guardrails, and tracing.
- **Principle II (Hexagonal Architecture & Ports)**: PASS. Adaptors delegate exclusively to use cases through defined ports.
- **Principle III (Agentic Triage, Fallback & Security)**: PASS. ADR-005/007 implemented in outbound adapters and untrusted data boundaries.
- **Principle IV (BDD, Coverage & Test-First >=80%)**: PASS. BDD scenarios specified, test coverage >=80%, Red-Green-Refactor applied.
- **Principle V (Interchangeable Persistence & Simplicity)**: PASS. SQLite and PostgreSQL supported without ORM.
- **Principle VI (Evals, Observability & MLflow)**: PASS. Evals reside outside `src/`. MLflow tracing is optional and disabled by default in `src/adapters/outbound/observability.py`.
- **Principle VII (Security, Delimitation & Optional API Auth)**: PASS. Boundary delimitation, least privilege, optional API key auth with `hmac.compare_digest`, Ruff S in CI.

## Project Structure

### Documentation (this feature)

```text
specs/007-security-hardening-gates/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── security-hardening-contracts.md
└── tasks.md             # Phase 2 output (created during implementation planning)
```

### Source Code (repository root)

```text
src/
├── domain/
├── application/
└── adapters/
    ├── inbound/
    └── outbound/
        ├── agent_guardrails.py
        └── observability.py

tests/
evals/
```

**Structure Decision**: Selected standard IncidentOps hexagonal layout, incorporating new outbound adapters for guardrails and observability without modifying the pure domain core.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None      | N/A        | N/A                                 |

## Secuencia normativa RED antes de hardening

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.
Antes de editar agentes/API, preparar datasets, scorers y runners en evals/,
observability opcional y tests negativos; ejecutar RED sobre agentes de semana-4.
Guardar predicciones, estrategias, fallbacks, atributos/trazas y resultados.
Solo después aplicar defensas V1–V4 y ejecutar GREEN con los mismos casos.
Los experimentos son incidentops-dedup-security-edd y incidentops-triage-security-edd;
no tienen juez. Los payloads son sintéticos y el corpus V2 se reconstruye.
Si el modelo resiste un ataque RED se informa; no se fabrica una degradación.
La review de dos intervenciones se prepara con hallazgos reales y queda humana
solo después de recibir la declaración del estudiante. Los PASS del Constitution
Check expresan conformidad del diseño, no gates ejecutados ni cobertura medida.
