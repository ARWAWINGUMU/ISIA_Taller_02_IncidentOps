# Evaluation Interface Contracts (Hito 006)

**Branch**: `006-triage-agent-evals` | **Date**: 2026-12-14

## Scorers Interface
- **`severity_exact_match`**: Compares predicted severity (`P0`..`P3`) against golden `expected_severity`. Returns binary feedback (`1.0` / `0.0`).
- **`team_exact_match`**: Compares predicted team against golden `expected_team`. Returns binary feedback (`1.0` / `0.0`).
- **`domain_contract_and_strategy`**: Validates literal severities (`P0`, `P1`, `P2`, `P3`), valid teams (`Backend-Core`, `Security-IAM`, `Data-DBA`, `Platform-SRE`), and strategy matching (`strategy == expected_agent_strategy`). Baselines/fallbacks fail agent strategy validation.
- **`build_triage_rationale_judge`**: Constructs an LLM judge using `make_judge` with name `triage_rationale_quality`, model `gemini:/<GEMINI_JUDGE_MODEL>`, `feedback_value_type=Literal[yes, no]`, and `generate_rationale_first=True`. Stores categorical `yes`/`no` and numerical `1`/`0`.

## Runners Interface
- **`triage_rules_baseline`**: MLflow run name; rule-based baseline wrapped via `evals/baselines.py` with `strategy_name="heuristic_baseline"`.
- **`triage_langgraph_agent`**: LangGraph agent runner executing against triage golden dataset.
- **`dedup_heuristic_baseline`**: Heuristic duplicate detector evaluation runner.
- **`dedup_langgraph_agent`**: LangGraph duplicate detector evaluation runner.

## MLflow Experiments
- **`incidentops-triage-evals`**: Tracks triage baseline and agent evaluation runs.
- **`incidentops-dedup-evals`**: Tracks deduplication baseline and agent evaluation runs.

## Contrato implementado, revisado 2026-12-15

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
Los ejecutables son `evals/run_triage_eval.py` y `evals/run_dedup_eval.py`, con
`--skip-judge` opcional. La coordinación reside en `evals/common.py`.
`severity_exact_match` compara `outputs.severity` con `expectations.severity`;
`team_exact_match`, `outputs.recommended_team` con `expectations.recommended_team`.
Las funciones exactas producen Feedback booleano que MLflow agrega numéricamente.
El juez categórico se adapta a Feedback 1/0 y conserva el yes/no y su explicación.
Los errores del juez quedan sin medir y se registra su cobertura; nunca son no.

Deduplicación usa `evals/scorers/dedup_scorers.py`: `duplicate_decision_exact`
compara el booleano; `short_circuit_strategy` comprueba ruta, candidatos y número
de invocaciones; `dedup_rationale_groundedness` evalúa fundamentación.
`evals/instrumentation.py` solicita un rationale real adicional al verificador
de deduplicación. Esta modificación del esquema de respuesta puede influir en
la generación y está declarada en el informe.

`evals/inspect_eval.py` exporta corridas, métricas y filas. `evals/calibrate.py`
exige diez casos distintos con ambos veredictos válidos y calcula TP/TN/FP/FN,
acuerdo y kappa. Null representa ausencia de juicio, nunca aprobación.
