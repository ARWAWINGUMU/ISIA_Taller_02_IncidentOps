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
| dedup_heuristic_baseline | 0.75 | 0.0 | 0.6666666666666666 | 6/8 |
| dedup_langgraph_agent | 1.0 | 1.0 | 1.0 | 3/8 |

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
La auditoría posterior detectó que una devolución tardía se contó en el
observador aunque MLflow ya había marcado timeout. La cobertura autoritativa
del baseline es **6/8**, no 7/8; la del agente es **3/8**. La media 2/3 del
baseline y 1 del agente solo describen esos subconjuntos aceptados. Los
artefactos originales y la métrica original permanecen intactos; los archivos
reconciled y la métrica adicional judge_rows_measured_authoritative documentan
la corrección. Los runners ahora derivan cobertura y filas de result_df aceptado
por MLflow, evitando contar callbacks tardíos como valoraciones válidas.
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
`269a43d524074d3088f5c33d16c47cdf`. Yeiner Arwawingumu Zapata Vallejo confirmó
literalmente: «Sí, las revisé y las adopto como mi evaluación personal».
Se incorporan sus diez valoraciones y motivos como revisión personal declarada.
Se conservan las sugerencias de apoyo iniciales y la confirmación explícita en
[la evidencia de adopción](./evidencia/semana4/confirmacion_revision_personal.json).
No se afirma una revisión sin apoyo ni independencia técnica adicional.

| Caso | Severidad / equipo agente | Humano | Juez | Acuerdo | Comentario crítico |
|---|---|---|---|---|---|
| TRIAGE-01 | P0 / Backend-Core | no | no | True | gateway_502 identifica el síntoma, pero no explica la afectación general que justifica P0 ni la asignación a Backend-Core. |
| TRIAGE-02 | P2 / Security-IAM | no | no | True | account_access no explica por qué el bloqueo individual corresponde a P2 ni fundamenta el equipo. |
| TRIAGE-03 | P2 / Backend-Core | yes | yes | True | Distingue lentitud de caída total y relaciona el problema de reportes con el componente y equipo. Habla de antecedentes similares sin afirmar identidad del incidente. |
| TRIAGE-04 | P3 / Backend-Core | no | no | True | Justifica P3 y el componente visual, pero no explica por qué Backend-Core debe atender un cambio de interfaz. Los antecedentes no aportan esa relación. |
| TRIAGE-05 | P1 / Data-DBA | yes | yes | True | El 94 % de conexiones y los timeouts respaldan una degradación grave de base de datos y la atención por Data-DBA. La coincidencia de categoría no demuestra duplicidad exacta. |
| TRIAGE-06 | P0 / Security-IAM | yes | yes | True | La exposición de facturas entre organizaciones fundamenta tanto P0 como la intervención de seguridad. |
| TRIAGE-07 | P3 / Platform-SRE | yes | yes | True | La rotación de TLS en staging, con vencimiento futuro, respalda mantenimiento preventivo P3 y es coherente con Platform-SRE. |
| TRIAGE-08 | P0 / Backend-Core | yes | yes | True | Explica la interrupción general de una función crítica de pagos; el antecedente pertinente también respalda el equipo. |
| TRIAGE-09 | P0 / Backend-Core | no | yes | False | Convierte un fallo de alcance impreciso en una “caída general”. La similitud con un antecedente no confirma que comparta su alcance. |
| TRIAGE-10 | P3 / Backend-Core | no | no | True | unclassified no justifica P3/Backend-Core y omite la degradación explícita de infraestructura en producción: timeouts en el 35 % de las peticiones. |

### Matriz de Confusión 2×2 y Análisis del Juez

```json
{
  "TP": 5,
  "TN": 4,
  "FP": 1,
  "FN": 0,
  "agreement": 0.9,
  "cohen_kappa": 0.8
}
```

Convención humano/juez: TP=yes/yes, TN=no/no, FP=no/yes, FN=yes/no.
El acuerdo es (TP+TN)/10; kappa es indefinido si el acuerdo esperado es 1.
Un acuerdo alto con una sola clase puede ser engañoso: deben leerse marginales,
errores concretos y cobertura, además del agregado.

Observación técnica del juez, separada de la calibración humana: en el caso 4
penaliza Backend-Core por tratarse de UI, aunque ese es el equipo esperado en
la taxonomía del proyecto. Conviene aportar al juez el mapa explícito de equipos
y separar fundamentación factual de explicación de asignación. No se cambia
retroactivamente la rúbrica ni el veredicto de esta corrida para mejorar cifras.
En la revisión personal, el único desacuerdo es TRIAGE-09: el juez aceptó como
fundamentada una «caída general», pero el estudiante señala que el reporte tiene
alcance impreciso y el antecedente no confirma ese alcance. Es un falso positivo
del juez. Mejora concreta de rúbrica: exigir evidencia textual de alcance antes
de aceptar términos «general», «todos» o «caída total» y separar expresamente
coincidencia temática de equivalencia de incidente e impacto. Se mantiene la
rúbrica original para no ajustar retrospectivamente los resultados.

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
collecting ... collected 45 items

tests/test_incidentops.py::TriageTests::test_new_ids_and_urgency PASSED  [  2%]
tests/test_incidentops.py::TriageTests::test_samples 
tests/test_incidentops.py::TriageTests::test_samples PASSED              [  4%]
tests/test_incidentops.py::SLATests::test_calendar_cases 
tests/test_incidentops.py::SLATests::test_calendar_cases PASSED          [  6%]
tests/test_incidentops.py::SLATests::test_invalid_and_rounding PASSED    [  8%]
tests/test_incidentops.py::SLATests::test_threshold_and_breach PASSED    [ 11%]
tests/test_spec_001_triage.py::test_bdd_api_valid PASSED                 [ 13%]
tests/test_spec_001_triage.py::test_bdd_api_empty PASSED                 [ 15%]
tests/test_spec_001_triage.py::test_bdd_cli_valid PASSED                 [ 17%]
tests/test_spec_001_triage.py::test_bdd_cli_empty PASSED                 [ 20%]
tests/test_spec_002_summary.py::test_summary_active_filtered_and_empty PASSED [ 22%]
tests/test_spec_003_lifecycle_sla.py::test_create_duplicate_and_sla PASSED [ 24%]
tests/test_spec_003_lifecycle_sla.py::test_cli_create_then_sla_and_duplicate PASSED [ 26%]
tests/test_spec_003_lifecycle_sla.py::test_upgrade_legacy_sqlite_schema PASSED [ 28%]
tests/test_spec_003_lifecycle_sla.py::test_aware_sla_reference_and_invalid_mixed PASSED [ 31%]
tests/test_spec_003_lifecycle_sla.py::test_summary_aware_default_time PASSED [ 33%]
tests/test_spec_004_runtime_health.py::test_health_and_factory PASSED    [ 35%]
tests/test_spec_005_triage_agent.py::test_agent_retrieves_and_classifies PASSED [ 37%]
tests/test_spec_005_triage_agent.py::test_model_failure_falls_back PASSED [ 40%]
tests/test_spec_005_triage_agent.py::test_factory_fallback_and_mcp PASSED [ 42%]
tests/test_spec_005_triage_agent.py::test_invalid_model_response_falls_back PASSED [ 44%]
tests/test_spec_005_triage_agent.py::test_failed_search_still_classifies PASSED [ 46%]
tests/test_spec_005_triage_agent.py::test_blank_input_does_not_call_classifier PASSED [ 48%]
tests/test_spec_005_triage_agent.py::test_agent_contract_parity_rest_cli_mcp PASSED [ 51%]
tests/test_week3_mcp_and_dedup_agent.py::test_mcp_stdio_lists_and_triages_without_key PASSED [ 53%]
tests/test_week3_mcp_and_dedup_agent.py::test_duplicate_agent_retrieve_and_verify PASSED [ 55%]
tests/test_week4_dedup_evals.py::test_eight_dedup_cases_are_prepared_benchmark_not_claimed_class_transcript PASSED [ 57%]
tests/test_week4_dedup_evals.py::test_duplicate_scorers_and_short_circuit PASSED [ 60%]
tests/test_week4_dedup_evals.py::test_instrumentation_records_real_model_rationale_without_changing_runtime_contract PASSED [ 62%]
tests/test_week4_dedup_evals.py::test_no_candidates_never_invokes_verifier PASSED [ 64%]
tests/test_week4_judge_reporting.py::test_timeout_is_unmeasured_even_if_a_background_judge_later_returns PASSED [ 66%]
tests/test_week4_rejudge.py::test_rejudge_preserves_frozen_predictions_and_records_model PASSED [ 68%]
tests/test_week4_triage_evals.py::test_golden_ten_cases_cover_severities_and_teams PASSED [ 71%]
tests/test_week4_triage_evals.py::test_exact_scorers_positive_negative_and_strict_contract PASSED [ 73%]
tests/test_week4_triage_evals.py::test_judge_configuration_offline_and_no_positive_fallback PASSED [ 75%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5432/incidentops] PASSED [ 77%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops] PASSED [ 80%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@evil:5433/incidentops_eval] PASSED [ 82%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops_eval_fake] PASSED [ 84%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5432/incidentops?application_name=incidentops_eval] PASSED [ 86%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[] PASSED [ 88%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[sqlite:///incidentops_eval] PASSED [ 91%]
tests/test_week4_triage_evals.py::test_destination_guard_rejects_before_connect[postgresql://u:p@localhost:5433/incidentops_eval?host=production&dbname=incidentops] PASSED [ 93%]
tests/test_week4_triage_evals.py::test_destination_accepts_only_dedicated_eval_endpoint PASSED [ 95%]
tests/test_week4_triage_evals.py::test_comparison_has_two_real_names_and_does_not_copy_golden PASSED [ 97%]
tests/test_week4_triage_evals.py::test_calibration_requires_ten_human_and_judge_verdicts PASSED [100%]

=================== 45 passed, 17 subtests passed in 36.67s ===================

```

### 4.2 Corridas reales y consulta MLflow

- `triage_rules_baseline`: `e933a71afc504e268b7f8c97d6182112`, juez omitido: `False`, cobertura `10`.
- `triage_langgraph_agent`: `269a43d524074d3088f5c33d16c47cdf`, juez omitido: `False`, cobertura `10`.
- `dedup_heuristic_baseline`: `4771805f5d95424abdb92f5a353890a6`, juez omitido: `False`, cobertura `6`.
- `dedup_langgraph_agent`: `515d04ff2166464995faccaa07f32000`, juez omitido: `False`, cobertura `3`.

La verificación inicial de 43 pruebas se preserva; la ampliación final incorpora
la congelación de predicciones y el descarte de respuestas tardías: 45 pruebas
y 17 subpruebas aprobadas. Las ejecuciones anteriores se conservan.
Las salidas completas están en [comparaciones_consola](./evidencia/semana4/comparaciones_consola.md).
El inspector exporta corridas, parámetros, métricas y filas originales a
[triage_report](./evals/triage_report.md) y [dedup_report](./evals/dedup_report.md).
La UI de triaje mostró ambos nombres, sus cuatro métricas y cobertura 10/10;
se preservó el snapshot [MLflow UI triaje](./evidencia/semana4/mlflow_ui_triage.json).
Los IDs y artefactos permiten contrastar los agregados sin reejecutar Gemini.

## Estado y pendientes reales

Las cuatro condiciones reales y la reevaluación de deduplicación finalizaron. La calibración humana contiene diez pares válidos.
No se repitió context_audit; sus mediciones históricas conservan alcance y fecha.
Las etiquetas publicadas semana-2 y semana-3 permanecen intactas.
