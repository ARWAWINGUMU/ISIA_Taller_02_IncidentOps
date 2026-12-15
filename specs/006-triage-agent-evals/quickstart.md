# Quickstart Validation Guide: Triage Agent Evaluations (Hito 006)

**Branch**: `006-triage-agent-evals` | **Date**: 2026-12-14

## Overview
This guide documents runnable validation scenarios for evaluating IncidentOps triage and deduplication agents in an isolated environment (`db-eval` and MLflow) using exact scorers, contract validators, and LLM rationale quality judges.

## Prerequisites
1. Docker and Docker Compose with `eval` profile support.
2. Python environment configured with `uv` and project dependencies.
3. API key for Gemini configured in environment variables (for LLM judges).

## 1. Start Evaluation Infrastructure
Start isolated evaluation services (`db-eval` and MLflow):
```bash
docker compose --profile eval up -d
```

## 2. Seed Evaluation Environment
Verify database target and seed evaluation corpus:
```bash
uv run python -m evals.seed_corpus
```

## 3. Run Offline Test Suites
Execute offline tests using test doubles without external network access or live DB calls:
```bash
uv run pytest -v tests/test_week4_triage_evals.py tests/test_week4_dedup_evals.py
```

## 4. Execute Evaluation Runners
Run triage evaluation comparing baseline vs. agent (with optional `--skip-judge`):
```bash
uv run python -m evals.run_triage_eval --experiment incidentops-triage-evals
```

## 5. Verify MLflow Tracking & Inspection
Inspect evaluation results via MLflow UI (`http://localhost:5000`) or CLI inspector tools.
