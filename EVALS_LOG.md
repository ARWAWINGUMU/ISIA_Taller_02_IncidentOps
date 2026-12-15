# Bitácora de Evaluación de Agentes (*Graders & Evals*) — Semana 4 (`EVALS_LOG.md`)

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo. **Fecha:** 2026-12-15.
**GEMINI_MODEL:** gemini-3.5-flash-lite. **Juez triaje:** gemini-3.5-flash.
**Juez dedup de la reevaluación:** gemini-3.7-flash (cuota agotada del juez inicial).
**GEMINI_EMBEDDING_MODEL:** gemini-embedding-001. **MLflow:** 3.18.0,
http://127.0.0.1:5000, tracking SQLite en volumen independiente.

## 1. Comparación Cuantitativa de Baseline vs. Agente

### 1.1 Deduplicación

| Corrida | duplicate_decision_exact | short_circuit_strategy | dedup_rationale_groundedness | Cobertura juez |
|---|---:|---:|---:|---:|
| dedup_heuristic_baseline | 0.75 | 0.0 | 0.5 | 4/8 |
| dedup_langgraph_agent | en curso | en curso | en curso | en curso |

La exactitud mide la decisión booleana; los IDs propuestos y golden están en
las filas para inspección adicional. Un cero de contrato baseline es esperable:
el baseline por clave exacta no implementa la ruta semántica del agente.
La primera corrida baseline con Gemini 3.5 Flash tuvo 0.75 de exactitud, 0 de
contrato y 0.5 de fundamentación sobre solo 4/8 juicios válidos. Los otros cuatro
fallaron por cuota diaria agotada. La corrida agente original se detuvo después
de preservar sus ocho predicciones, para evitar reintentos sobre una cuota
diaria agotada. Se verificó Gemini 3.7 Flash y se reevaluaron las mismas salidas
baseline/agente con ese juez, sin volver a ejecutar clasificaciones. La tabla
principal muestra las últimas corridas terminadas; no comparar medias de jueces
distintos como si fueran una única condición experimental. La cobertura
determina cuántos juicios sustentan cada media; los errores no son no.
La configuración de reintentos se revisó contra el SDK instalado: cero aplica
al harness, mientras el adaptador nativo Gemini conserva diez reintentos y
timeout HTTP de 300 s. El parámetro inicial judge_retries=0 tenía ese alcance
limitado y se corrigió a harness_retries=0; no se presenta como límite global.
El corpus de ocho casos fue reconstruido en esta sesión; no estaba disponible
el original de la práctica guiada. No se presenta como reproducción histórica.
El verificador de producción no devuelve rationale: el envoltorio de evaluación
añade ese campo al esquema y registra la respuesta real. Esto puede influir en
la generación, por lo que la comparación corresponde al agente instrumentado.
Sin candidatos, la explicación es determinista y no se atribuye al LLM.

### 1.2 Triaje

| Corrida | severity_exact_match | team_exact_match | domain_contract_and_strategy | triage_rationale_quality | Cobertura juez |
|---|---:|---:|---:|---:|---:|
| triage_rules_baseline | 0.7 | 0.9 | 0.0 | 0.0 | 10/10 |
| triage_langgraph_agent | 0.9 | 0.9 | 0.7 | 0.6 | 10/10 |

La severidad mejora en esta muestra de 7/10 a 9/10; el equipo queda en 9/10.
El contrato del agente es 7/10 porque las llamadas 1, 2 y 10 utilizaron el
respaldo real ante errores del modelo. No se ocultaron ni reemplazaron con
etiquetas esperadas. Ingress (caso 10) termina P3/Backend-Core frente al golden
P1/Platform-SRE. El baseline falla además checkout y carrito (8 y 9).
La calidad de rationale es una evaluación distinta de exactitud; su media no
prueba calibración humana. Los dos jueces de triaje cubrieron los diez casos.
No se infiere exactitud poblacional de una muestra prescrita tan pequeña.

## 2. Auditoría de Calibración Humano-vs-Juez

Se entregó al estudiante una vista de los diez resultados reales sin etiquetas
golden ni veredictos del juez, en [REVISION_HUMANA](./evals/REVISION_HUMANA.md).
La predicción evaluada quedó congelada antes de solicitar la revisión, corrida
`269a43d524074d3088f5c33d16c47cdf`. El JSON de calibración conserva null hasta
recibir respuestas humanas explícitas. Codex no sustituye al revisor humano.

| Caso | Severidad / equipo agente | Humano | Juez | Acuerdo | Comentario crítico |
|---|---|---|---|---|---|
| TRIAGE-01 | P0 / Backend-Core | pendiente | no | no calculado | Pendiente del revisor humano |
| TRIAGE-02 | P2 / Security-IAM | pendiente | no | no calculado | Pendiente del revisor humano |
| TRIAGE-03 | P2 / Backend-Core | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-04 | P3 / Backend-Core | pendiente | no | no calculado | Pendiente del revisor humano |
| TRIAGE-05 | P1 / Data-DBA | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-06 | P0 / Security-IAM | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-07 | P3 / Platform-SRE | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-08 | P0 / Backend-Core | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-09 | P0 / Backend-Core | pendiente | yes | no calculado | Pendiente del revisor humano |
| TRIAGE-10 | P3 / Backend-Core | pendiente | no | no calculado | Pendiente del revisor humano |

### Matriz de Confusión 2×2 y Análisis del Juez

Pendiente: no se calculan TP, TN, FP, FN, acuerdo ni kappa sin diez veredictos humanos reales.

Convención humano/juez: TP=yes/yes, TN=no/no, FP=no/yes, FN=yes/no.
El acuerdo es (TP+TN)/10; kappa es indefinido si el acuerdo esperado es 1.
Un acuerdo alto con una sola clase puede ser engañoso: deben leerse marginales,
errores concretos y cobertura, además del agregado.

Observación técnica del juez, separada de la calibración humana: en el caso 4
penaliza Backend-Core por tratarse de UI, aunque ese es el equipo esperado en
la taxonomía del proyecto. Conviene aportar al juez el mapa explícito de equipos
y separar fundamentación factual de explicación de asignación. No se cambia
retroactivamente la rúbrica ni el veredicto de esta corrida para mejorar cifras.
La mejora definitiva debe contrastarse con los desacuerdos humanos aún pendientes.

## 3. Análisis Arquitectónico y Metodológico

1. **Plataforma y aislamiento.** [ADR-006](./docs/adr/006-plataforma-evaluacion-agentes-mlflow.md)
   compara MLflow, LangSmith, Phoenix y Langfuse, con fuentes y diagrama estructural.
   Se eligió MLflow por evaluación GenAI, tracking y ejecución local sin SaaS.
   db-eval usa pgvector en puerto 5433 y base incidentops_eval; MLflow usa otro
   volumen y SQLite. El guard valida destino antes de conectar, incluso rechaza
   query strings que intenten cambiar host/base. Los golden no se insertan como
   antecedentes. Ruff TID251 impide mlflow en dominio, aplicación y entrada;
   no cambió ningún src/**/*.py respecto de semana-3.
2. **Sesgos y modelos.** Agente y juez son modelos distintos, pero de la misma
   familia: no hay independencia estadística garantizada ni eliminación de
   sesgo por estilo o longitud. El juez genera explicación antes del yes/no,
   sin recibir expectations. Sí ve la estrategia y errores en outputs, una
   posible señal de anclaje que se debe probar con una rúbrica futura. No se
   confunden excepciones con juicios negativos. Gemini 2.5 Flash no estuvo
   disponible con esta clave; se conserva la prueba y el reemplazo real por
   3.5 Flash. La temperatura 0 no garantiza determinismo del servicio.
3. **Orden causal y autoría.** Roadmap → ADR-006 → constitución 1.2.0 se guardó
   en commit 5b2c4ce; specify → clarify → plan → tasks → analyze, en 5a14502,
   antes de escribir los evaluadores. OpenCode fue ejecutado por Codex; sus
   prompts y respuestas se conservan, sin atribuirlos a trabajo manual humano.
   El primer implement de OpenCode se detuvo por defectos comprobados, incluidas
   respuestas simuladas y uso de golden como fallback. Codex sustituyó ese
   borrador; tales rutas no se usaron en métricas reales. No se declara un
   implement exitoso de OpenCode ni un ciclo TDD red/green no documentado.
   La documentación histórica de ChatGPT y de semanas anteriores se conserva.

## 4. Evidencia de Verificación

### 4.1 Ruff y pytest — salida completa

```text
All checks passed!

```

```text
============================= test session starts =============================
platform win32 -- Python 3.10.11, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3
configfile: pyproject.toml
plugins: anyio-4.16.0, langsmith-0.14.17
collecting ... collected 44 items

tests/test_incidentops.py::TriageTests::test_new_ids_and_urgency PASSED  [  2%]
tests/test_incidentops.py::TriageTests::test_samples 
tests/test_incidentops.py::TriageTests::test_samples PASSED              [  4%]
tests/test_incidentops.py::SLATests::test_calendar_cases 
tests/test_incidentops.py::SLATests::test_calendar_cases PASSED          [  6%]
tests/test_incidentops.py::SLATests::test_invalid_and_rounding PASSED    [  9%]
tests/test_incidentops.py::SLATests::test_threshold_and_breach PASSED    [ 11%]
tests/test_spec_001_triage.py::test_bdd_api_valid PASSED                 [ 13%]
tests/test_spec_001_triage.py::test_bdd_api_empty PASSED                 [ 15%]
tests/test_spec_001_triage.py::test_bdd_cli_valid PASSED                 [ 18%]
tests/test_spec_001_triage.py::test_bdd_cli_empty PASSED                 [ 20%]
tests/test_spec_002_summary.py::test_summary_active_filtered_and_empty PASSED [ 22%]
tests/test_spec_003_lifecycle_sla.py::test_create_duplicate_and_sla PASSED [ 25%]
tests/test_spec_003_lifecycle_sla.py::test_cli_create_then_sla_and_duplicate PASSED [ 27%]
tests/test_spec_003_lifecycle_sla.py::test_upgrade_legacy_sqlite_schema PASSED [ 29%]
tests/test_spec_003_lifecycle_sla.py::test_aware_sla_reference_and_invalid_mixed PASSED [ 31%]
tests/test_spec_003_lifecycle_sla.py::test_summary_aware_default_time PASSED [ 34%]
tests/test_spec_004_runtime_health.py::test_health_and_factory PASSED    [ 36%]
tests/test_spec_005_triage_agent.py::test_agent_retrieves_and_classifies PASSED [ 38%]
tests/test_spec_005_triage_agent.py::test_model_failure_falls_back PASSED [ 40%]
tests/test_spec_005_triage_agent.py::test_factory_fallback_and_mcp PASSED [ 43%]
tests/test_spec_005_triage_agent.py::test_invalid_model_response_falls_back PASSED [ 45%]
tests/test_spec_005_triage_agent.py::test_failed_search_still_classifies PASSED [ 47%]
tests/test_spec_005_triage_agent.py::test_blank_input_does_not_call_classifier PASSED [ 50%]
tests/test_spec_005_triage_agent.py::test_agent_contract_parity_rest_cli_mcp PASSED [ 52%]
tests/test_week3_mcp_and_dedup_agent.py::test_mcp_stdio_lists_and_triages_without_key PASSED [ 54%]
tests/test_week3_mcp_and_dedup_agent.py::test_duplicate_agent_retrieve_and_verify PASSED [ 56%]
tests/test_week4_dedup_evals.py::test_eight_dedup_cases_are_prepared_benchmark_not_claimed_class_transcript PASSED [ 59%]
tests/test_week4_dedup_evals.py::test_duplicate_scorers_and_short_circuit PASSED [ 61%]
tests/test_week4_dedup_evals.py::test_instrumentation_records_real_model_rationale_without_changing_runtime_contract PASSED [ 63%]
tests/test_week4_dedup_evals.py::test_no_candidates_never_invokes_verifier PASSED [ 65%]
tests/test_week4_rejudge.py::test_rejudge_preserves_frozen_predictions_and_records_model PASSED [ 68%]
tests/test_week4_triage_evals.py::test_golden_ten_cases_cover_severities_and_teams PASSED [ 70%]
tests/test_week4_triage_evals.py::test_exact_scorers_positive_negative_and_strict_contract PASSED [ 72%]
tests/test_week4_triage_evals.py::test_judge_configuration_offline_and_no_positive_fallback PASSED [ 75%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5432/incidentops] PASSED [ 77%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops] PASSED [ 79%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@evil:5433/incidentops_eval] PASSED [ 81%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops_eval_fake] PASSED [ 84%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5432/incidentops?application_name=incidentops_eval] PASSED [ 86%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[] PASSED [ 88%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[sqlite:///incidentops_eval] PASSED [ 90%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops_eval?host=production&dbname=incidentops] PASSED [ 93%]
tests/test_week4_triage_evals.py::test_destination_accepts_only_dedicated_eval_endpoint PASSED [ 95%]
tests/test_week4_triage_evals.py::test_comparison_has_two_real_names_and_does_not_copy_golden PASSED [ 97%]
tests/test_week4_triage_evals.py::test_calibration_requires_ten_human_and_judge_verdicts PASSED [100%]

=================== 44 passed, 17 subtests passed in 32.15s ===================

```

### 4.2 Corridas reales y consulta MLflow

- `triage_rules_baseline`: `e933a71afc504e268b7f8c97d6182112`, juez omitido: `False`, cobertura `10`.
- `triage_langgraph_agent`: `269a43d524074d3088f5c33d16c47cdf`, juez omitido: `False`, cobertura `10`.
- `dedup_heuristic_baseline`: `5c36f882f1df45b787a1d8be4f002b28`, juez omitido: `False`, cobertura `4`.

La verificación inicial de 43 pruebas se preserva; la ampliación final incorpora
la prueba de congelación de predicciones: 44 pruebas y 17 subpruebas aprobadas.
Las salidas completas están en [comparaciones_consola](./evidencia/semana4/comparaciones_consola.md).
El inspector exporta corridas, parámetros, métricas y filas originales a
[triage_report](./evals/triage_report.md) y [dedup_report](./evals/dedup_report.md).
La UI de triaje mostró ambos nombres, sus cuatro métricas y cobertura 10/10;
se preservó el snapshot [MLflow UI triaje](./evidencia/semana4/mlflow_ui_triage.json).
Los IDs y artefactos permiten contrastar los agregados sin reejecutar Gemini.

## Estado y pendientes reales

La reevaluación de deduplicación todavía está ejecutándose. **Pendiente obligatorio:** diez veredictos humanos reales y su matriz. No se marca completa la entrega ni se publica semana-4 sin esta revisión.
No se repitió context_audit; sus mediciones históricas conservan alcance y fecha.
Las etiquetas publicadas semana-2 y semana-3 permanecen intactas.
