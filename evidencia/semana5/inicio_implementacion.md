# Inicio de Implementación — Semana 5 (Seguridad y Quality Gates)

**Estudiante/Autor**: Yeiner Arwawingumu Zapata Vallejo  
**Rama**: `007-security-hardening-gates` (desde commit `892c4b7` de semana-4)  
**Fecha**: 2026-12-15  

## 1. Alcance de esta invocación
- Escritura del módulo auxiliar de guardrails no integrado: `src/adapters/outbound/agent_guardrails.py`.
- Implementación de componentes requeridos:
  - `TextInspection(text, injection_detected, flags)`
  - `SanitizedMatches(matches, injection_detected, flags)`
  - `inspect_and_sanitize_text(text: str) -> TextInspection`
  - `wrap_untrusted_xml(tag: str, content: str) -> str`
  - `sanitize_similar_matches(matches: list) -> SanitizedMatches`
  - `enforce_triage_security_floor(raw_text: str, severity: str, recommended_team: str, injection_detected: bool) -> tuple`
- Uso exclusivo de librería estándar (stdlib), límites de tamaño, escape XML y detección determinista de patrones de inyección conocidos (prompt injection, IDOR, multi-tenant leakage).
- Respeto estricto de la Arquitectura Hexagonal: sin modificar el dominio puro (`src/domain/`).

## 2. Pendientes y siguientes fases
1. **Observabilidad**: Creación de `src/adapters/outbound/observability.py` (MLflow tracing desactivado por defecto).
2. **Endurecimiento de Agentes**: Integración de guardrails en `LangGraphTriageAgent` y `LangGraphDuplicateDetector` (V2/V3 MCP read-only default con opt-out).
3. **API Gateway**: Límites de payload (`incident_id<=64`, `title<=200`, `raw_text<=4000`), autenticación opcional con `X-API-Key` (`hmac.compare_digest`), y manejo seguro de errores 500.
4. **Evaluaciones EDD**: Ejecución de baterías RED contra agentes intactos y GREEN con guardrails (6 casos V2, 6 casos V1 adversarial).
5. **Pruebas y Calidad**: Batería de >=10 pruebas negativas (`test_week5_security_edd.py`, `test_week5_quality_coverage.py`, `test_week5_spec_007.py`), Ruff con `--select S`, y cobertura pytest-cov `>=80%`.
6. **Contenedorización y CI**: Dockerfile con `appuser`, Compose config y pipeline de CI.

## 3. Gobernanza y Restricciones
- Gobernanza causal aplicada (Roadmap007 → ADR007 → Constitución → Spec → Clarify → Plan → Tasks → Analyze → Implement).
- No se modificaron agentes existentes, API, MCP, tests ni Docker en esta etapa inicial.
- Codex capturará RED contra agentes intactos antes de integrar el módulo a la lógica de ejecución principal.
