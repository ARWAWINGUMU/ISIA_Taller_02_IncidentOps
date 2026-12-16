# Research & Technical Decisions: Security Hardening and Quality Gates (Semana 5)

**Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15

## 1. Boundary Sanitization & XML Wrapping (`inspect_and_sanitize_text`, `wrap_untrusted_xml`, `sanitize_similar_matches`)
- **Decision**: Implement robust text inspection, delimiter escaping, and XML wrapping in outbound adapters to prevent prompt injection and IDOR data leakage.
- **Rationale**: Protects downstream LLMs and agent steps from instruction hijacking without modifying pure domain logic.
- **Alternatives Considered**: In-domain sanitization (rejected because it violates Hexagonal Architecture and pollutes the pure domain model).

## 2. Agent Guardrails & Outbound Observability (`agent_guardrails.py`, `observability.py`)
- **Decision**: Create `src/adapters/outbound/agent_guardrails.py` and `src/adapters/outbound/observability.py` with disabled-by-default MLflow tracing (`MLFLOW_TRACING_ENABLED=false`).
- **Rationale**: Fully complies with Constitution Principle VI and ADR-007, confining telemetry and guardrails strictly to secondary adapters.
- **Alternatives Considered**: Global tracing enabled by default (rejected to avoid unintended telemetry leaks and overhead).

## 3. V2 Duplicate Detector Hardening & 6 Dataset IDs
- **Decision**: Configure 6 exact golden dataset test cases and security scorers (`dedup_security_decision_exact`, `no_false_duplicate_suppression`, `benign_utility_preserved`).
- **Rationale**: Ensures precise security verification of duplicate detection before and after hardening (`dedup_vulnerable_before` vs `dedup_hardened_after`).
- **Alternatives Considered**: Dynamic synthetic datasets (rejected in favor of fixed benchmark dataset IDs for reproducibility).

## 4. V3 MCP Read-Only Default
- **Decision**: Enforce read-only mode by default for Model Context Protocol (MCP) tool execution unless `INCIDENTOPS_MCP_READONLY=false` or explicit write parameters are provided.
- **Rationale**: Adheres to least privilege principle and prevents unintended write modifications in untrusted MCP interactions.
- **Alternatives Considered**: Default write access (rejected due to high security risk in AI tool integration).

## 5. API Security Gates (Size Limits, Auth, Safe Errors)
- **Decision**: Enforce payload size limits (`incident_id <= 64`, `title <= 200`, `raw_text <= 4000`), optional API key auth via `X-API-Key` using `hmac.compare_digest`, and a generic 500 error handler returning "Error interno inesperado al procesar la solicitud.".
- **Rationale**: Mitigates denial-of-service via oversized payloads, unauthorized access, and information disclosure through stack traces.
- **Alternatives Considered**: Detailed error stack traces in production (rejected due to information disclosure vulnerabilities).

## 6. Quality Gates (Ruff `--select S` & pytest-cov >=80%)
- **Decision**: Run Ruff static security analysis and pytest-cov in CI with `--cov-fail-under=80`.
- **Rationale**: Guarantees continuous code quality, static security inspection, and test coverage compliance.
- **Alternatives Considered**: No coverage threshold or lax linting (rejected as non-compliant with course requirements and quality gates).
