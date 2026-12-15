# Quickstart Validation Guide: Triage Agent Evaluations (Hito 006)

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
Revisión de comandos contra la implementación: 2026-12-15.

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
docker compose --profile eval up -d db-eval mlflow
```

## 2. Seed Evaluation Environment
Los runners validan el destino y preparan automáticamente el corpus semilla en
`incidentops_eval` antes de evaluar. No hay un comando autónomo de siembra sin
argumentos. Configurar las variables locales según [.env.example](../../.env.example).

## 3. Run Offline Test Suites
Execute offline tests using test doubles without external network access or live DB calls:
```bash
uv run pytest -v tests/test_week4_triage_evals.py tests/test_week4_dedup_evals.py
```

## 4. Execute Evaluation Runners
Run triage evaluation comparing baseline vs. agent (with optional `--skip-judge`):
```bash
uv run --env-file .env python -m evals.run_triage_eval
uv run --env-file .env python -m evals.run_dedup_eval
```

## 5. Verify MLflow Tracking & Inspection
Inspect evaluation results via MLflow UI (`http://localhost:5000`) or CLI inspector tools.

```bash
uv run --env-file .env python -m evals.inspect_eval --experiment incidentops-triage-evals --output evals/triage_report.md
uv run --env-file .env python -m evals.inspect_eval --experiment incidentops-dedup-evals --output evals/dedup_report.md
uv run ruff check src/ evals/ tests/
uv run pytest -v
```

## 6. Calibración humana

El estudiante revisa las diez justificaciones reales de la corrida agente en
[REVISION_HUMANA.md](../../evals/REVISION_HUMANA.md), sin consultar los veredictos
del juez. Solo después de incorporar sus etiquetas con procedencia se ejecuta
`uv run python -m evals.calibrate evals/datasets/human_calibration.json`.
El programa rechaza registros incompletos; `--skip-judge` no completa esta parte.

En la ejecución de esta sesión, el juez utiliza `gemini-3.5-flash`: el valor
orientativo `gemini-2.5-flash` no estuvo disponible con la clave usada. El agente
utiliza `gemini-3.5-flash-lite`. Cambiar modelos exige una nueva corrida.
Los errores del proveedor y la cobertura son parte del resultado.
Ver [procedencia e instrumentación](../../evals/README.md).
