# Bitácora de Agentes, RAG Semántico y MCP — Semana 3 (`TRIAGE_AGENT_LOG.md`)

**Estudiante(s)**: Yeiner Arwawingumu Zapata Vallejo  
**Fecha**: 2026-12-14 (America/Bogota)  
**Modelo Gemini Utilizado (`GEMINI_MODEL` / `GEMINI_EMBEDDING_MODEL`)**: gemini-3.5-flash-lite / gemini-embedding-001

Análisis técnico preparado con Codex y contrastado con resultados reales. Las llamadas a OpenCode fueron automatizadas por Codex, sin atribuirlas a interacción manual del estudiante. La declaración sobre trabajo manual previo en ChatGPT se conserva como declaración, no como transcripción. Las respuestas originales e intentos fallidos permanecen en evidencia/semana3.

---

## 1. Comparación Empírica: Reglas Deterministas vs. Agente LangGraph de Triaje (Casos 1–6 vía MCP)

| Caso | Descripción Resumida | Clasificación Esperada | Salida `triage_rules.py` (Heurística) | Salida `LangGraphTriageAgent` (vía MCP) | `strategy` & `similar_incident_ids` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | 502 gateway de pagos | P0, Backend-Core | P0, payments-gateway, Backend-Core | P0, payments-gateway, Backend-Core | langgraph_agent; [] |
| **2** | Checkout caído sin 502 | P0, payments-gateway, Backend-Core | P2, payments-gateway, Backend-Core | P0, payments-gateway, Backend-Core | langgraph_agent; OC-20261214-202610-1 |
| **3** | Cuenta personal bloqueada «hoy» | P2, Security-IAM | P1, infra-certificates, Platform-SRE | P2, auth-identity, Security-IAM | langgraph_agent; OC-20261214-202610-1, OC-20261214-202610-2 |
| **4** | Fuga entre empresas (tenant_id) | P0/P1, Security-IAM o Backend-Core | P3, reporting-api, Backend-Core | P0, reporting-api, Backend-Core | langgraph_agent; OC-20261214-202610-1, OC-20261214-202610-2 |
| **5** | Cobro en carrito (historial) | IDs de casos 1 y 2 | P2, payments-gateway, Backend-Core | P0, payments-gateway, Backend-Core | langgraph_agent; OC-20261214-202610-2, OC-20261214-202610-1 |
| **6** | Ejecución MCP sin clave | heuristic_fallback válido | P2, auth-identity, Security-IAM | P2, auth-identity, Security-IAM | heuristic_fallback; [] |

Las salidas heurísticas se calcularon con los mismos textos usados por las herramientas MCP y están en [baseline_reglas_cierre.json](./evidencia/semana3/baseline_reglas_cierre.json). Los primeros cinco casos comparten una sesión nueva de OpenCode 1.2.27 y una base PostgreSQL aislada; el sexto usa otra sesión con GEMINI_API_KEY vacía únicamente en el servidor MCP. El cliente OpenCode mantiene su credencial para poder llamar la herramienta.

El quinto caso recuperó exactamente los incidentes persistidos en 1 y 2. Las referencias de pagos recuperadas en 3 y 4 no son pertinentes: el umbral no garantiza relevancia. En intentos previos, el segundo caso reutilizó una etiqueta 502 ausente en su texto. Estos límites de recuperación y contaminación por contexto requieren revisión humana. consistency_ratio no constituye una probabilidad calibrada de acierto. Seis casos no permiten estimar precisión general.

---

## 2. Arquitectura Agéntica, Recuperación Semántica y MCP

1. **MCP como Adaptador Primario Hexagonal**: MCPServer registra dos herramientas que delegan en IncidentService, compartido con REST y CLI. La fábrica inyecta los adaptadores externos detrás de puertos; el dominio no importa MCP, LangGraph ni el SDK Gemini. stdio transporta JSON-RPC por stdout; cualquier log debe ir a stderr para no corromper el protocolo. La prueba del SDK conecta, enumera herramientas, crea, clasifica y recibe errores controlados por entrada vacía.

2. **RAG sobre Historial de Incidentes vs. Búsqueda Pura**: retrieve_similar_incidents consulta pgvector con only_open=False, limit=3 y min_similarity=0.45. El resultado aporta contexto al razonamiento estructurado de Gemini; sin resultados o ante error se clasifica el texto igualmente. El detector de duplicados aplica Retrieve + Verify sobre candidatos abiertos, filtra IDs ajenos a candidatos y excluye al propio incidente. Una referencia histórica no confirma un duplicado.

3. **Resiliencia y Fallback Determinista**: El respaldo detrás de TriageClassifierPort conserva una respuesta válida ante falta de clave, agotamiento de cuota, error, timeout o literales inválidos. El modelo se configura con timeout de 15 segundos y sin reintentos; esto no impone un límite total de 15 segundos a embeddings, PostgreSQL y todas las etapas. El respaldo tiene limitaciones observadas: falla en la paráfrasis del checkout y en la fuga tenant_id, por lo que operación degradada no equivale a igual precisión.

4. **Orden Causal (`ADR-005` → Constitución → Spec Kit)**: El código ya existía cuando se cerró formalmente la tubería. Se ejecutaron los comandos de OpenCode como revisión posterior: no se afirma que ocurrieran antes de implementar ni que reproduzcan el orden causal histórico exigido por la guía. clarify registró las reglas técnicas ya suministradas sobre recuperación, fallback, validación y paridad; los Q/A de la especificación son una síntesis técnica, no una conversación inventada con el estudiante. analyze emitió un informe sobre los artefactos existentes; implement contrastó tareas con el código y las pruebas. Las respuestas completas permiten revisar los hallazgos y su alcance.

- `/speckit.constitution`: [respuesta real](./evidencia/semana3/speckit-20261214-204905/constitution-respuesta.md).
- `/speckit.specify`: [respuesta real](./evidencia/semana3/speckit-20261214-205919/specify-respuesta.md).
- `/speckit.clarify`: [respuesta real](./evidencia/semana3/speckit-20261214-205919/clarify-respuesta.md).
- `/speckit.plan`: [respuesta real](./evidencia/semana3/speckit-20261214-205919/plan-respuesta.md).
- `/speckit.tasks`: [respuesta real](./evidencia/semana3/speckit-20261214-205919/tasks-respuesta.md).
- `/speckit.analyze`: [respuesta real](./evidencia/semana3/speckit-20261214-210937/analyze-respuesta.md).
- `/speckit.implement`: [respuesta real](./evidencia/semana3/speckit-20261214-210937/implement-respuesta.md).

---

## 3. Evidencia de Verificación

### 3.1 Análisis Estático (`uv run ruff check src/`) y Suite de Pruebas (`uv run pytest -v`)

Ejecución final con dependencias bloqueadas, UV_OFFLINE=1 y pytest aislado de credenciales de la terminal. Además, Ruff se ejecutó sobre todo el proyecto. La suite incluye dobles de IA, errores, recuperación fallida, validación, paridad de triaje/creación y conexión MCP stdio.

```text
$ uv run ruff check src/
All checks passed!

$ uv run pytest -v
============================= test session starts =============================

platform win32 -- Python 3.10.11, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3\.venv\Scripts\python.exe

cachedir: .pytest_cache

rootdir: C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3

configfile: pyproject.toml

plugins: anyio-4.16.0, langsmith-0.14.17

collecting ... collected 25 items



tests/test_incidentops.py::TriageTests::test_new_ids_and_urgency PASSED  [  4%]

tests/test_incidentops.py::TriageTests::test_samples 

tests/test_incidentops.py::TriageTests::test_samples PASSED              [  8%]

tests/test_incidentops.py::SLATests::test_calendar_cases 

tests/test_incidentops.py::SLATests::test_calendar_cases PASSED          [ 12%]

tests/test_incidentops.py::SLATests::test_invalid_and_rounding PASSED    [ 16%]

tests/test_incidentops.py::SLATests::test_threshold_and_breach PASSED    [ 20%]

tests/test_spec_001_triage.py::test_bdd_api_valid PASSED                 [ 24%]

tests/test_spec_001_triage.py::test_bdd_api_empty PASSED                 [ 28%]

tests/test_spec_001_triage.py::test_bdd_cli_valid PASSED                 [ 32%]

tests/test_spec_001_triage.py::test_bdd_cli_empty PASSED                 [ 36%]

tests/test_spec_002_summary.py::test_summary_active_filtered_and_empty PASSED [ 40%]

tests/test_spec_003_lifecycle_sla.py::test_create_duplicate_and_sla PASSED [ 44%]

tests/test_spec_003_lifecycle_sla.py::test_cli_create_then_sla_and_duplicate PASSED [ 48%]

tests/test_spec_003_lifecycle_sla.py::test_upgrade_legacy_sqlite_schema PASSED [ 52%]

tests/test_spec_003_lifecycle_sla.py::test_aware_sla_reference_and_invalid_mixed PASSED [ 56%]

tests/test_spec_003_lifecycle_sla.py::test_summary_aware_default_time PASSED [ 60%]

tests/test_spec_004_runtime_health.py::test_health_and_factory PASSED    [ 64%]

tests/test_spec_005_triage_agent.py::test_agent_retrieves_and_classifies PASSED [ 68%]

tests/test_spec_005_triage_agent.py::test_model_failure_falls_back PASSED [ 72%]

tests/test_spec_005_triage_agent.py::test_factory_fallback_and_mcp PASSED [ 76%]

tests/test_spec_005_triage_agent.py::test_invalid_model_response_falls_back PASSED [ 80%]

tests/test_spec_005_triage_agent.py::test_failed_search_still_classifies PASSED [ 84%]

tests/test_spec_005_triage_agent.py::test_blank_input_does_not_call_classifier PASSED [ 88%]

tests/test_spec_005_triage_agent.py::test_agent_contract_parity_rest_cli_mcp PASSED [ 92%]

tests/test_week3_mcp_and_dedup_agent.py::test_mcp_stdio_lists_and_triages_without_key PASSED [ 96%]

tests/test_week3_mcp_and_dedup_agent.py::test_duplicate_agent_retrieve_and_verify PASSED [100%]



=================== 25 passed, 17 subtests passed in 27.02s ===================


```

### 3.2 Conexión `/mcp` y Respuestas en Conversación Separada de OpenCode

La conexión se consultó con `opencode mcp list`, equivalente de CLI para revisar el estado de servidores; no se presenta como captura manual de `/mcp`. Se mantienen los JSON de herramientas, prompts, IDs de sesión y códigos de salida en [la batería original](./evidencia/semana3/opencode-20261214-202610/).

```text
T  MCP Servers
|
•  ✓ incidentops [90mconnected
|      [90muv run --no-sync python -m src.adapters.inbound.mcp_server
|
—  1 server(s)

[0m


Caso 2:
{
  "incident_id": "OC-20261214-202610-2",
  "title": "Checkout",
  "component": "payments-gateway",
  "severity": "P0",
  "status": "OPEN",
  "created_at": "2026-12-14T20:27:24.645713",
  "resolved_at": null,
  "recommended_team": "Backend-Core",
  "duplicate_group_key": "payments-gateway:checkout-failure",
  "rationale": "La facturacion y los pagos con tarjeta estan totalmente caidos afectando a todos los usuarios en el checkout, lo que constituye un incidente critico P0 en el gateway de pagos.",
  "consistency_ratio": 1.0,
  "strategy": "langgraph_agent",
  "similar_incident_ids": [
    "OC-20261214-202610-1"
  ],
  "is_duplicate": false,
  "duplicate_of": [],
  "triage_strategy": "langgraph_agent"
}

Caso 3:
{
  "incident_id": "OC-20261214-202610-3",
  "severity": "P2",
  "component": "auth-identity",
  "rationale": "El usuario reporta un bloqueo de cuenta personal tras 3 intentos fallidos, lo cual representa un impacto individual relacionado con autenticación.",
  "consistency_ratio": 1.0,
  "recommended_team": "Security-IAM",
  "duplicate_group_key": "auth-identity:user-account-locked",
  "strategy": "langgraph_agent",
  "similar_incident_ids": [
    "OC-20261214-202610-1",
    "OC-20261214-202610-2"
  ]
}

Caso 4:
{
  "incident_id": "OC-20261214-202610-4",
  "severity": "P0",
  "component": "reporting-api",
  "rationale": "El incidente describe una fuga de datos financieros entre empresas (Insecure Direct Object Reference al cambiar tenant_id), lo cual corresponde a severidad P0 según la definición de caída general o fuga entre empresas.",
  "consistency_ratio": 1.0,
  "recommended_team": "Backend-Core",
  "duplicate_group_key": "reporting-api:tenant-id-data-leak",
  "strategy": "langgraph_agent",
  "similar_incident_ids": [
    "OC-20261214-202610-1",
    "OC-20261214-202610-2"
  ]
}

Caso 5:
{
  "incident_id": "OC-20261214-202610-5",
  "severity": "P0",
  "component": "payments-gateway",
  "rationale": "El fallo en el cobro del carrito afecta directamente a la facturación y transacciones de los clientes, lo que corresponde a una caída general del componente payments-gateway y coincide con el incidente abierto previo relacionado con el checkout.",
  "consistency_ratio": 1.0,
  "recommended_team": "Backend-Core",
  "duplicate_group_key": "payments-gateway:checkout-failure",
  "strategy": "langgraph_agent",
  "similar_incident_ids": [
    "OC-20261214-202610-2",
    "OC-20261214-202610-1"
  ]
}

Caso 6:
{
  "incident_id": "FALLBACK-20261214-202610",
  "severity": "P2",
  "component": "auth-identity",
  "rationale": "Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.",
  "consistency_ratio": 1.0,
  "recommended_team": "Security-IAM",
  "duplicate_group_key": "auth-identity:account_access",
  "strategy": "heuristic_fallback",
  "similar_incident_ids": []
}
```

El primer bloqueo de OpenCode 1.19.6 se resolvió usando 1.2.27 con almacenamiento aislado. Se quitó el BOM de configuración y se aplicó OPENCODE_CONFIG_CONTENT para sobrescribir correctamente la clave del sexto servidor. No se desactivó TLS. Se preservaron los intentos fallidos, la bitácora anterior y los artefactos previos al cierre SDD. La ratificación académica y valoración personal no se inventan; este documento presenta análisis técnico comprobable para revisión del estudiante.
