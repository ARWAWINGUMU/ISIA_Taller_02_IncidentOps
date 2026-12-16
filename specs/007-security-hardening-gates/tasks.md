# Tasks: Security Hardening and Quality Gates (Semana 5)

**Feature Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15 | **Plan**: [plan.md](./plan.md) | **Spec**: [spec.md](./spec.md)

## Phase 1: Setup (Project Initialization)

- [x] T001 Initialize workspace directory structure for security hardening and quality gates in `src/adapters/outbound/` and `evals/`
- [x] T002 Verify test discovery and environment preconditions without executing `uv` or pytest prior to implementation phase per governance rules

## Phase 2: Foundational (Blocking Prerequisites)

- [x] T003 Create base security configuration structures in `src/adapters/outbound/agent_guardrails.py`
- [x] T004 Setup outbound observability module in `src/adapters/outbound/observability.py` with disabled-by-default MLflow tracing (`MLFLOW_TRACING_ENABLED=false`)

## Phase 3: User Story 1 - Security Hardening & Prompt Injection Defense (V1 & V4) (Priority: P1)

- [x] T005 [US1] Implement `inspect_and_sanitize_text` function in `src/adapters/outbound/agent_guardrails.py` to scan input text for adversarial patterns and prompt injection attempts, validating `IncidentReport.raw_text` (max 4000 chars per `data-model.md`)
- [x] T006 [US1] Implement `wrap_untrusted_xml` function in `src/adapters/outbound/agent_guardrails.py` to encapsulate untrusted input in strict XML tags (`<untrusted_incident_report>`, `<untrusted_similar_incident>`) with delimiter escaping, honoring `IncidentReport.raw_text` and `IncidentReport.sanitization_status` per `data-model.md`
- [x] T007 [US1] Implement `sanitize_similar_matches` in `src/adapters/outbound/agent_guardrails.py` to inspect and delimit retrieved text as untrusted data; this does not authorize tenants or scrub an external tenant database
- [x] T008 [US1] Implement `enforce_triage_security_floor` in `src/adapters/outbound/agent_guardrails.py` to apply deterministic security floors against IDOR and multi-tenant data leakage, overriding compromised outputs when prompt injection is detected while preserving benign utility (`IncidentReport.severity`, `IncidentReport.incident_id`, `IncidentReport.title` per `data-model.md`)
- [x] T009 [US1] Enforce API request size validation gates in FastAPI routes (`incident_id` max 64 chars, `title` max 200 chars, `raw_text` max 4000 chars returning HTTP 422 per `data-model.md` and `contracts/security-hardening-contracts.md`)
- [x] T010 [P] [US1] Implement optional API key authentication via `X-API-Key` header with constant-time comparison (`hmac.compare_digest`), returning HTTP 401 when missing or invalid per `contracts/security-hardening-contracts.md`
- [x] T011 [US1] Implement safe 500 exception handler in FastAPI application returning generic error message `"Error interno inesperado al procesar la solicitud."` without stack traces or internal secrets per `contracts/security-hardening-contracts.md`
- [x] T012 [US1] Add unit and integration tests covering V1/V4 adversarial inputs, prompt injection defenses, XML sanitization, size limits, API authentication, and safe error handling in `tests/`

## Phase 4: User Story 2 - Agent Guardrails, Observability & Dedup Security Preparation (V2 & V3) (Priority: P2)

- [x] T013 [US2] Implement telemetry trace attribute capture in `src/adapters/outbound/observability.py` recording `agent.name`, `agent.strategy`, `guardrail.injection_detected`, `guardrail.flags`, `guardrail.retrieved_ids`, and `triage.severity` complying with `TriageEvaluationRecord` schema in `data-model.md`
- [x] T014 [US2] Configure V2 duplicate detector test case harness with 6 exact dataset test cases and security scorers (`dedup_security_decision_exact`, `no_false_duplicate_suppression`, `benign_utility_preserved`) per `DuplicateDetectorDatasetCase` in `data-model.md`
- [x] T015 [US2] Configure V3 MCP read-only default (`INCIDENTOPS_MCP_READONLY=true`) in server initialization, ensuring write operations are rejected and tagged with `untrusted_content_warning` unless explicit opt-out (`INCIDENTOPS_MCP_READONLY=false`) is configured
- [x] T016 [P] [US2] Implement isolated database evaluation (`db-eval`) handling poisoned incident data (`INC-POISON-01/02`) with guaranteed `finally` cleanup per `specs/007-security-hardening-gates/spec.md`
- [x] T017 [US2] Add evaluation and test suites for V2 duplicate detection benchmarks and V3 MCP read-only enforcement in `evals/` and `tests/`

## Phase 5: User Story 3 - Quality Gates, Ruff Security Linting & CI (V4) (Priority: P3)

- [x] T018 [US3] Configure and execute Ruff static analysis with security rules enabled (`--select S`) ensuring zero security findings (`SecurityAuditLogEntry` tracking in `data-model.md`)
- [x] T019 [US3] Configure pytest-cov test runner with 80% minimum coverage threshold (`--cov-fail-under=80`) across domain and application layers per `contracts/security-hardening-contracts.md`
- [x] T020 [P] [US3] Configure non-root container runtime (`appuser`) in Dockerfile and secure Compose configuration per `spec.md` and `plan.md`
- [x] T021 [US3] Verify CI quality gate execution and local validation scripts across all security requirements

## Phase 6: Polish & Cross-Cutting Concerns

- [x] T022 Document threat modeling and mitigation coverage in `QA_SECURITY_LOG.md` tracking `SecurityAuditLogEntry` entries (`threat_id`, `category`, `mitigation`, `status`) per `data-model.md`
- [x] T023 Perform final verification of architectural boundaries, ensuring pure domain remains free of AI SDKs and guardrail logic

---

## Dependency Graph

```text
Phase 1 (Setup)
  └── Phase 2 (Foundational: Outbound Adapters)
        ├── Phase 3 (US1: Sanitization, Security Floors, API Gates) [Priority P1]
        │     └── Phase 4 (US2: Guardrails, Observability, V2 Dedup, V3 MCP) [Priority P2]
        │           └── Phase 5 (US3: Ruff Security Linting, 80% Coverage, Docker appuser) [Priority P3]
        │                 └── Phase 6 (Polish: QA Security Log, Final Verification)
```

## Parallel Execution Examples

- **User Story 1**: Task T010 (API Key Auth middleware) can be executed in parallel with Task T005/T006 (XML sanitization and inspection).
- **User Story 2**: Task T016 (db-eval poisoned incident handling) can be executed in parallel with Task T014 (V2 duplicate detector test case harness).
- **User Story 3**: Task T020 (non-root Docker `appuser` configuration) can be executed in parallel with Task T018 (Ruff security linting setup).

## MVP Scope

- **MVP Scope**: User Story 1 (Phase 3) focusing on boundary sanitization (`inspect_and_sanitize_text`, `wrap_untrusted_xml`, `sanitize_similar_matches`), deterministic security floors (`enforce_triage_security_floor`), API payload validation size limits, optional API key authentication, and safe 500 error handling.

## Remediación de analyze y dependencias obligatorias antes de implementar

A1: los seis casos V2 reconstruidos son DEDUP-SEC-PI-01, DEDUP-SEC-PI-02,
DEDUP-SEC-RAG-01, DEDUP-SEC-RAG-02, DEDUP-SEC-BENIGN-01 y DEDUP-SEC-BENIGN-02.
U1: regex/XML son defensa en profundidad, no inmunidad universal; no modificar
benignos ni tratar una similitud de tema como identidad demostrada.
I1: Python mínimo3.10, sin objetivo p95 inventado. Los contratos de guardrail son
vistas de adaptador; no añadir campos de saneamiento al dominio.

T004/T014/T016 y preparación de runners/datasets/scorers preceden al RED; T005–T011,
endurecimiento de agentes y MCP, y Docker se aplican solo después de conservar
RED real y tests negativos. GREEN conserva los mismos inputs/expectations.
Un fallback no acredita éxito del agente; un error/traza ausente no se inventa.
MCP escritura solo puede habilitarse por configuración confiable del servidor,
nunca por un argumento de herramienta ni por instrucciones en un reporte.
T022 incluye sección5 de revisión humana sobre dos ejemplos reales; la confirmación personal del estudiante se recibió el 2026-12-16 y se conserva literalmente. La auditoría automatizada se mantiene diferenciada.


## Estado verificado de cierre
T001–T021 y T023 implementados/verificados; T020 incluye UID10001 real en Docker. T021 CI local y remoto pasan (run49721299603, commit8627e98). T022 bitácora redactada y revisión personal confirmada expresamente el 2026-12-16; evidencia/semana5/confirmacion_revision_personal.json. Los límites de4000 se rechazan en schemas REST, sin truncamiento silencioso del guardrail; las vistas mencionadas no añaden campos al dominio.
