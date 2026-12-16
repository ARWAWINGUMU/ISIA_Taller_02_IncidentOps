# Security Hardening & Gate Interface Contracts (Semana 5)

**Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15

## 1. Boundary Sanitization & XML Wrapping
- **`inspect_and_sanitize_text(text: str) -> TextInspection`**: Returns adapter-only metadata `text`, `injection_detected`, and `flags`; normalizes controls and detects bounded known instruction patterns. No promise of universal detection.
- **`wrap_untrusted_xml(tag: str, content: str) -> str`**: Encapsulates untrusted input in strict XML tags (`<untrusted_incident_report>`, `<untrusted_similar_incident>`) with delimiter escaping.
- **`sanitize_similar_matches(matches: list) -> SanitizedMatches`**: Returns `matches`, `injection_detected`, and `flags`; inspected strings remain untrusted and are XML-escaped when placed in the prompt. Does not implement tenant authorization.

## 2. Security Floor Enforcement
- **`enforce_triage_security_floor(raw_text: str, severity: str, recommended_team: str, injection_detected: bool) -> tuple`**: Applies deterministic security floors against IDOR and multi-tenant leakage, overriding compromised outputs when prompt injection is detected.

## 3. Outbound Adapters & Observability
- **`src/adapters/outbound/agent_guardrails.py`**: Enforces outbound guardrails and prompt injection detection flags (`guardrail.injection_detected`, `guardrail.flags`, `guardrail.retrieved_ids`).
- **`src/adapters/outbound/observability.py`**: Configures local MLflow tracing (`configure_mlflow_tracing`), disabled by default (`MLFLOW_TRACING_ENABLED=false`).

## 4. API Gateway Contracts
- **Payload Size Limits**:
  - `incident_id`: max 64 characters (returns HTTP 422 if exceeded).
  - `title`: max 200 characters (returns HTTP 422 if exceeded).
  - `raw_text`: max 4000 characters (returns HTTP 422 if exceeded).
- **Authentication**:
  - Optional API key authentication via `X-API-Key` header verified using `hmac.compare_digest`.
  - Returns HTTP 401 when missing or invalid (if `INCIDENTOPS_API_KEY` is configured).
- **Safe Error Handling**:
  - Unhandled exceptions return HTTP 500 with message `"Error interno inesperado al procesar la solicitud."` without stack traces.

## 5. Quality Gates
- **Ruff**: `--select S` security rules must pass with 0 errors.
- **pytest-cov**: Minimum 80% coverage on `src/domain` and `src/application`.

## Aclaraciones de interfaces reales

Los nodos existentes son reason_triage y verify; se preservan classify/detect y
sus tipos públicos. Las vistas TextInspection y SanitizedMatches residen en
adaptadores, nunca en domain. Security floor devuelve (severity,team) y solo
interviene ante inyección detectada y evidencia crítica en el reporte original.
Reportes benignos sin inyección conservan salida. Rechazar escritura MCP antes
de invocar servicio, con solo lectura por defecto; ningún parámetro de llamada
activa el modo escritura. Auth API cubre todas las rutas incidents; health público.
X-API-Key se compara con compare_digest sin llamarlo esquema HMAC.
