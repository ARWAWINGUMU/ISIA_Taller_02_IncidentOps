# Implementation Plan: Triage Agent Evaluations and Quality Assurance (Hito 006)

**Branch**: `006-triage-agent-evals` | **Date**: 2026-12-14 | **Spec**: [spec.md](./spec.md)

## Summary

Implement a robust evaluation and quality assurance platform for IncidentOps triage and deduplication agents (Semana 4 / ADR-006). This includes 10 triage golden cases (`evals/datasets/triage_golden.json`), 8 deduplication golden cases (`evals/datasets/dedup_golden.json`), exact-match scorers (`severity_exact_match`, `team_exact_match`), domain contract and strategy validators, an LLM rationale quality judge (`triage_rationale_quality`), isolated MLflow experiment tracking (`incidentops-triage-evals`, `incidentops-dedup-evals`), containerized eval database (`db-eval` on port 5433) and MLflow server, a heuristic baseline wrapper in `evals/` (leaving `src/` unmodified), and human calibration records.

## Technical Context

**Language/Version**: Python 3.10+

**Primary Dependencies**: MLflow 3.18.0, LangChain / LangGraph, Pydantic, pytest, Ruff, Psycopg / SQLite

**Storage**: SQLite (MLflow tracking and artifacts), PostgreSQL with pgvector (`db-eval`, port 5433, isolated evaluation corpus)

**Testing**: `pytest`, offline test suites with test doubles (no live LLM or DB required for unit/offline tests)

**Target Platform**: Containerized Linux / local Windows runtime with Docker Compose (`[eval]` profile)

**Project Type**: ML evaluation framework, benchmark datasets, scorers, and CI/CLI evaluation runners

**Performance Goals**: Pruebas offline reproducibles; registrar duración real de las corridas sin prometer límites de latencia del proveedor

**Constraints**: Zero `mlflow` imports in production code (`src/`), enforced by Ruff TID251 rules; `db-eval` exclusive isolation; no modification of operational `src/` or `db`.

**Scale/Scope**: 10 triage golden incidents, 8 deduplication golden cases, 10 human calibration records

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **Dominio Determinista e Independencia**: PASS. Core domain (`src/domain`) remains pure and independent of MLflow, evaluation scripts, and SDKs.
2. **Arquitectura Hexagonal y Puertos**: PASS. Evaluation code resides entirely in `evals/`, interacting only through established application ports and contracts without modifying inbound/outbound domain ports or production adapters.
3. **Triaje Agéntico y Fallback (ADR-005)**: PASS. Evaluation runners test both fallback rule-based baselines and LangGraph agents against identical golden datasets.
4. **Pruebas BDD y Test-First**: PASS. Feature 006 specifies golden datasets, acceptance scenarios, and offline tests.
5. **Persistencia Intercambiable y Simplicity**: PASS. Isolated eval persistence (`db-eval` port 5433 and SQLite MLflow tracking) keeps operational production DB pristine.
6. **Evals y Triage Agent Evaluations (ADR-006)**: PASS. Strict separation of evals into `evals/`, Ruff rule blocking `mlflow` in `src/`, containerized `db-eval` and MLflow, and offline testability.

## Project Structure

### Documentation (this feature)

```text
specs/006-triage-agent-evals/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── evaluation-contracts.md
└── tasks.md             # Phase 2 output (created later)
```

### Source Code (repository root)

```text
evals/
├── datasets/
│   ├── triage_golden.json
│   └── dedup_golden.json
├── scorers/
│   ├── triage_scorers.py
│   └── dedup_scorers.py
├── baselines.py
├── common.py
├── instrumentation.py
├── run_triage_eval.py
├── run_dedup_eval.py
├── inspect_eval.py
├── calibrate.py
└── seed_corpus.py

tests/
├── test_week4_triage_evals.py
└── test_week4_dedup_evals.py
```

**Structure Decision**: Evaluation assets, datasets, scorers, runners, and offline tests are housed in `evals/` and `tests/`, ensuring complete isolation from production code in `src/`.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*No violations. All principles and constraints are fully satisfied.*

## Ajuste del diseño a la implementación — 2026-12-15

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
La estructura anterior refleja los nombres públicos exigidos por la guía y
la aclaración previa a implementar. Se agruparon helpers sin crear subcarpetas
runners/judges. Ruff prohíbe MLflow en dominio, aplicación y adaptadores de
entrada; la verificación adicional comprueba cero imports MLflow en todo src/.
No se modificaron archivos Python de producción respecto de semana-3.

Los casos y tests de aceptación se especificaron antes de implementar; los
archivos ejecutables de tests se escribieron durante la implementación. No se
afirma un ciclo red/green TDD que no quedó registrado. El corpus dedup de ocho
casos se reconstruyó porque no estaba disponible el corpus de la práctica
guiada. El verificador de dedup recibe un campo rationale adicional mediante
instrumentación de evaluación; esa influencia sobre la generación se declara.
