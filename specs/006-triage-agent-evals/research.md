# Research & Technical Decisions: Triage Agent Evaluations (Hito 006)

**Branch**: `006-triage-agent-evals` | **Date**: 2026-12-14

## 1. MLflow 3.18 Integration for Evaluation & Tracking
- **Decision**: Use `mlflow.genai.evaluate` along with `@scorer` decorators and custom LLM judges for evaluating triage and deduplication runs.
- **Rationale**: MLflow 3.18 provides native support for GenAI evaluation, metrics logging, and artifact tracking under an open-source Apache 2.0 license.
- **Alternatives Considered**: LangSmith (commercial license, cloud dependency), Arize Phoenix (ELv2 license, complex setup), Langfuse (7-service microservice footprint).

## 2. Heuristic Baseline Wrapper without Modifying `src/`
- **Decision**: Implement a local wrapper in `evals/runners/triage_baseline_wrapper.py` that wraps `RuleBasedTriageClassifier` and injects `strategy_name="heuristic_baseline"`.
- **Rationale**: Production code (`src/`) must remain entirely unmodified (enforced by constitution and Ruff TID251 rules). Wrapping the baseline externally satisfies the contract expectation `strategy == expected_agent_strategy` without touching core classes.
- **Alternatives Considered**: Modifying `src/domain/triage_rules.py` (rejected due to production code immutability rule).

## 3. LLM Rationale Quality Judge Configuration
- **Decision**: Configure the LLM rationale judge via `make_judge` with name `triage_rationale_quality`, model `gemini:/<GEMINI_JUDGE_MODEL>` (defaulting to `gemini-2.5-flash`), binary feedback value type `Literal[yes, no]`, and `generate_rationale_first=True`.
- **Rationale**: Complies strictly with guiding requirements. Preserves categorical `yes`/`no` verdicts and explanation text while mapping to numerical `1`/`0` for aggregate comparable means. Fallbacks or judge errors are recorded as unmeasured rather than fake negative verdicts.
- **Alternatives Considered**: Boolean-only feedback or custom prompting without MLflow judge framework (rejected as non-compliant with guidelines).

## 4. Deduplication Evaluation Dataset & Scorers
- **Decision**: Reconstruct 8 golden deduplication test cases in `evals/datasets/dedup_golden.json` and implement exact-match decision scorers in `evals/scorers/`.
- **Rationale**: Validates duplicate detection accuracy, short-circuit behavior, and rationale quality against benchmark expectations without inventing absent runtime rationales.
- **Alternatives Considered**: Dynamic synthetic generation (rejected in favor of fixed golden test cases).

## 5. Isolated Evaluation Infrastructure & Database (`db-eval`)
- **Decision**: Use `db-eval` PostgreSQL container with `pgvector/pgvector:pg16` on port `127.0.0.1:5433` and volume `postgres_eval_data`, paired with MLflow container on port `5000` (`mlflow_data`, SQLite backend).
- **Rationale**: Ensures complete isolation from production database (`db`, port 5432) and operational runtime. `prepare_eval_environment` explicitly validates target connection parameters.
- **Alternatives Considered**: Reusing production database (rejected due to contamination and data mixing risks).

## 6. Human Calibration Workflow
- **Decision**: Provide a structured schema and record placeholder for 10 authentic human expert verdicts on agent rationales, calculating confusion matrix metrics (TP, TN, FP, FN) and agreement rates.
- **Rationale**: Ensures human-in-the-loop validation without synthetic AI generation of human judgments.
