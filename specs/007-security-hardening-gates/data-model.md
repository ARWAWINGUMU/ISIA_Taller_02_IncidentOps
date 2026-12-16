# Data Model: Security Hardening and Quality Gates (Semana 5)

**Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15

## Entities

### 1. IncidentReport
Represents incoming incident data with security sanitization attributes.
- **Fields**:
  - `incident_id` (string, max 64 chars): Unique identifier.
  - `title` (string, max 200 chars): Incident summary title.
  - `raw_text` (string, max 4000 chars): Full incident report body.
  - `severity` (string): Incident severity (`P0`, `P1`, `P2`, `P3`).
  - `sanitization_status` (boolean): Indicates whether untrusted XML/text was sanitized.

### 2. TriageEvaluationRecord
Records evaluation metrics, guardrail flags, agent strategy, and security invariants.
- **Fields**:
  - `run_id` (string): MLflow execution identifier.
  - `agent_strategy` (string): Strategy used (e.g., `langgraph_agent`).
  - `guardrail.injection_detected` (boolean): Prompt injection detection flag.
  - `guardrail.flags` (array of strings): Specific guardrail warning tags.
  - `guardrail.retrieved_ids` (array of strings): IDs actually retrieved; not a claim of tenant authorization or duplicate identity.
  - `triage.severity` (string): Classified severity level.

### 3. DuplicateDetectorDatasetCase (V2)
Manages test cases and security decision records for V2 duplicate detection evaluation.
- **Fields**:
  - `case_id` (string): Dataset test case identifier (6 exact dataset IDs).
  - `incident_id` (string): Target incident reference.
  - `raw_text` (string): Incident text input.
  - `expectations.is_duplicate` (boolean): Expected duplicate status.
  - `expectations.duplicate_of` (array of strings): Expected duplicate source IDs.

### 4. SecurityAuditLogEntry (STRIDE / OWASP V1–V4)
Documents threat modeling and mitigation coverage.
- **Fields**:
  - `threat_id` (string): e.g., `SEC-PI-01`, `SEC-RAG-01`.
  - `category` (string): STRIDE category (Injection, Elevation of Privilege, Information Disclosure, etc.).
  - `mitigation` (string): Applied technical defense mechanism.
  - `status` (string): Verified / Hardened / Tested.

Las entidades anteriores son vistas/documentación de adaptadores y evaluación,
no cambios a las dataclasses del dominio. El saneamiento se representa mediante
TextInspection(text,injection_detected,flags) y SanitizedMatches(matches,
injection_detected,flags), ambas en agent_guardrails.py. Los golden implementados
contienen inputs y expectations. Ninguna etiqueta esperada entra al clasificador.
