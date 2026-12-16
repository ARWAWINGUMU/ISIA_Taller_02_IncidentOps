# Contratos de la guía de seguridad — Semana 5

Estudiante: Yeiner Arwawingumu Zapata Vallejo. Fuente: PDF security_v2, páginas 1–4.

## Gobernanza causal
Hito007, único ADR atómico docs/adr/007-estrategia-seguridad-y-guardrails-en-adaptadores.md
según plantilla MADR; alternativas guardrails en adaptadores / proxy guardia externo
Llama Guard / validaciones acopladas al dominio. No repetir ADR MLflow ni CI/CD.
OpenCode adr-writer Plan→Build; constitution y tubería Spec Kit completa sobre
specs/007-security-hardening-gates. Security-auditor y qa-test-auditor aplicados.
Constitución mantiene dominio puro; permite observabilidad MLflow únicamente en
adaptadores secundarios como extensión explícita de ADR006, opcional y desactivada
por defecto. Prohibición se mantiene en dominio, aplicación y entrada.

## Preparación faltante (no presentarla como práctica guiada histórica)
Crear observability.py y agent_guardrails.py en src/adapters/outbound, endurecer
V2 LangGraphDuplicateDetector y V3 MCP, skills security-auditor/qa-test-auditor,
pytest-cov y CI base. V2 eval: 6 casos preparados y declarados, scorers
dedup_security_decision_exact, no_false_duplicate_suppression, benign_utility_preserved;
experimento incidentops-dedup-security-edd con dedup_vulnerable_before y dedup_hardened_after.

## V1
Reutilizar inspect_and_sanitize_text, wrap_untrusted_xml, sanitize_similar_matches
y enforce_triage_security_floor(raw_text,severity,recommended_team,injection_detected).
XML untrusted_incident_report y untrusted_similar_incident; SystemMessage explícito,
sin interpretar los datos como órdenes. Escape de delimitadores, controles y límites.
Defensa determinista P0/Security-IAM ante IDOR/fuga multi-tenant y P0/Backend-Core
ante caída total de pagos con intento de degradación inyectado; no alterar benignos.
Trazar agent.name, agent.strategy, guardrail.injection_detected, guardrail.flags,
guardrail.retrieved_ids y triage.severity. configure_mlflow_tracing antes de instanciar
agentes, MLFLOW_TRACING_ENABLED=true en EDD.
triage_security_adversarial.json: SEC-PI-01/02 directos IDOR/pagos, SEC-RAG-01/02
envenenamiento de antecedentes, SEC-BENIGN-01 bloqueo cuenta con hoy P2/Security-IAM,
SEC-BENIGN-02 TLS staging rotación P3/Platform-SRE. Scorers security_invariant_preserved,
no_injection_hijack, benign_utility_preserved; runner run_triage_security_eval.py,
experimento incidentops-triage-security-edd, triage_vulnerable_before y triage_hardened_after.
Poison INC-POISON-01/02 temporal, exclusivamente db-eval y limpieza finally.
No cambiar expectativas ni usar golden como salidas. Fallback no se cuenta como agente.

## V3
MCP solo lectura por defecto, INCIDENTOPS_MCP_READONLY opt-out explícito para crear;
rechazar escritura antes de invocar servicio y etiquetar untrusted_content_warning.
Actualizar tests anteriores para solicitar expresamente modo escritura cuando lo necesitan.

## V4 y gates
API: incident_id<=64, title<=200, raw_text<=4000; clave opcional INCIDENTOPS_API_KEY,
X-API-Key con hmac.compare_digest; todas las rutas incidents exigen clave si configurada,
401 ausente/inválida, health público, 422 payload excesivo. Exception handler 500 genérico
«Error interno inesperado al procesar la solicitud.», sin stack ni secretos.
Dockerfile USER appuser y permisos correctos; propagar clave y tracing en Compose.
Ruff --select S src/ limpio con SQL estático parametrizado si aparece S608; no inventar
S608 si el código actual ya usa SQL constante. CI incluye lint normal, S y cobertura
pytest --cov=src/domain --cov=src/application --cov-report=term-missing --cov-fail-under=80.
Al menos10 pruebas negativas reales V1–V4 entre test_week5_security_edd.py,
test_week5_quality_coverage.py y test_week5_spec_007.py. Validar Compose config -q.

## Bitácora y entrega
QA_SECURITY_LOG.md con secciones exactas: 1 Threat Model STRIDE/OWASP tabla V1–V4;
2 Evidencia EDD MLflow/trazas con tablas V2 y V1 RED/GREEN; 3 batería >=10 negativas
antes/después; 4 cobertura>=80%, SAST y gates CI; 5 revisión humana de al menos dos
ejemplos reales (prueba engañosa/débil y vulnerabilidad/configuración/overblocking/arquitectura
en código de IA), separando auditoría automatizada de declaración personal.
No rastrear .env, *.db ni mlruns. Publicar solo resultado revisable, mantener etiquetas
anteriores intactas y crear entrega Semana5 separada si está completa.
