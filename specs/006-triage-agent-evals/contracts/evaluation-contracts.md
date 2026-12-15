# Evaluation Interface Contracts (Hito 006)

**Branch**: `006-triage-agent-evals` | **Date**: 2026-12-14

## Scorers Interface
- **`severity_exact_match`**: Compares predicted severity (`P0`..`P3`) against golden `expected_severity`. Returns binary feedback (`1.0` / `0.0`).
- **`team_exact_match`**: Compares predicted team against golden `expected_team`. Returns binary feedback (`1.0` / `0.0`).
- **`domain_contract_and_strategy`**: Validates literal severities (`P0`, `P1`, `P2`, `P3`), valid teams (`Backend-Core`, `Security-IAM`, `Data-DBA`, `Platform-SRE`), and strategy matching (`strategy == expected_agent_strategy`). Baselines/fallbacks fail agent strategy validation.
- **`build_triage_rationale_judge`**: Constructs an LLM judge using `make_judge` with name `triage_rationale_quality`, model `gemini:/<GEMINI_JUDGE_MODEL>`, `feedback_value_type=Literal[yes, no]`, and `generate_rationale_first=True`. Stores categorical `yes`/`no` and numerical `1`/`0`.

## Runners Interface
- **`triage_rules_baseline`**: Rule-based baseline wrapped via `evals/runners/triage_baseline_wrapper.py` with `strategy_name="heuristic_baseline"`.
- **`triage_langgraph_agent`**: LangGraph agent runner executing against triage golden dataset.
- **`dedup_heuristic_baseline`**: Heuristic duplicate detector evaluation runner.
- **`dedup_langgraph_agent`**: LangGraph duplicate detector evaluation runner.

## MLflow Experiments
- **`incidentops-triage-evals`**: Tracks triage baseline and agent evaluation runs.
- **`incidentops-dedup-evals`**: Tracks deduplication baseline and agent evaluation runs.
