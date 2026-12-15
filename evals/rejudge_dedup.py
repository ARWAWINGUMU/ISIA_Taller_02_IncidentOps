"""Reevalúa salidas congeladas con otro juez, sin volver a ejecutar agentes."""
import argparse
import json
import os
from pathlib import Path
from evals.common import numeric_judge
import mlflow
from evals.scorers.dedup_scorers import (
    duplicate_decision_exact, short_circuit_strategy, build_dedup_rationale_judge,
)

REPORTS = Path(__file__).resolve().parent / "reports"


def rejudge_comparison(baseline_run, agent_run, judge_model):
    os.environ["MLFLOW_GENAI_EVAL_MAX_RETRIES"] = "0"
    os.environ["MLFLOW_GENAI_EVAL_MAX_WORKERS"] = "1"
    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
    mlflow.set_experiment("incidentops-dedup-evals")
    records = []
    for source, name in ((baseline_run, "dedup_heuristic_baseline"), (agent_run, "dedup_langgraph_agent")):
        rows = json.loads((REPORTS / f"{source}_predictions.json").read_text(encoding="utf-8"))
        if len(rows) != 8 or len({r["inputs"]["case_id"] for r in rows}) != 8:
            raise ValueError("Se requieren ocho predicciones originales distintas")
        judge = build_dedup_rationale_judge(judge_model)
        # Evitar reintentos exponenciales contra una cuota diaria agotada.
        judge.inference_params["retry_policy"] = {
            "DefaultRetries": 0, "TimeoutErrorRetries": 0, "RateLimitErrorRetries": 0,
            "InternalServerErrorRetries": 0, "ContentPolicyViolationErrorRetries": 0,
        }
        observed = []
        with mlflow.start_run(run_name=name) as run:
            mlflow.log_params({"dataset_size": 8, "skip_judge": False,
                "agent_model": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
                "judge_model": judge_model, "predictions_source_run": source,
                "classification_reexecuted": False, "judge_retries": 0,
                "eval_db": "incidentops_eval", "dedup_instrumented_rationale": True})
            snapshot = REPORTS / f"{run.info.run_id}_predictions.json"
            snapshot.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
            mlflow.log_artifact(str(snapshot))
            result = mlflow.genai.evaluate(data=rows, scorers=[duplicate_decision_exact,
                short_circuit_strategy, numeric_judge(judge, observed)])
            coverage = sum(r["judge_verdict"] in {"yes", "no"} for r in observed)
            mlflow.log_metrics({"rows_total": 8, "judge_rows_measured": coverage})
            judgments = {r["case_id"]: r for r in observed}
            full = [{**r, "judge": judgments.get(r["inputs"]["case_id"])} for r in rows]
            path = REPORTS / f"{run.info.run_id}_results.json"
            path.write_text(json.dumps(full, ensure_ascii=False, indent=2), encoding="utf-8")
            mlflow.log_artifact(str(path))
            record = dict(run_id=run.info.run_id, run_name=name, metrics=result.metrics,
                judge_model=judge_model, predictions_source_run=source,
                predictions=f"reports/{snapshot.name}", results=f"reports/{path.name}",
                judge_measured=coverage, judge_skipped=False)
            (REPORTS / f"{run.info.run_id}_summary.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
            print(json.dumps(record), flush=True)
            records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-run", required=True)
    parser.add_argument("--agent-run", required=True)
    parser.add_argument("--judge-model", required=True)
    args = parser.parse_args()
    rejudge_comparison(args.baseline_run, args.agent_run, args.judge_model)


if __name__ == "__main__":
    main()
