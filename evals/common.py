import json
import os
from pathlib import Path
import time
from dataclasses import asdict
import truststore
truststore.inject_into_ssl()
import mlflow  # noqa: E402
from mlflow.entities import Feedback  # noqa: E402
from mlflow.genai.scorers import scorer  # noqa: E402
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings  # noqa: E402
from src.adapters.outbound.langgraph_triage_agent import LangGraphTriageAgent  # noqa: E402
from src.adapters.outbound.langgraph_duplicate_detector import LangGraphDuplicateDetector  # noqa: E402
from evals.baselines import RuleBasedTriageClassifier, dedup_baseline  # noqa: E402
from evals.instrumentation import RecordingModel, RecordingStore  # noqa: E402
from evals.seed_corpus import prepare_eval_environment  # noqa: E402
from evals.judge_reporting import judgments_from_result  # noqa: E402

BASE = Path(__file__).resolve().parent


def load_dataset(kind):
    data = json.loads((BASE / "datasets" / f"{kind}_golden.json").read_text(encoding="utf-8"))
    expected = 10 if kind == "triage" else 8
    if len(data) != expected or len({r["inputs"]["case_id"] for r in data}) != expected:
        raise ValueError("Golden incompleto o con identificadores duplicados")
    return data


def numeric_judge(judge, observations=None):
    @scorer(name=judge.name)
    def quality(inputs, outputs):
        try:
            answer = judge(inputs=inputs, outputs=outputs)
        except Exception as exc:
            if observations is not None:
                key = os.getenv("GEMINI_API_KEY", "")
                detail = str(exc).replace(key, "[REDACTADO]") if key else str(exc)
                observations.append(dict(case_id=inputs["case_id"], judge_verdict=None, judge_rationale=None, error=detail[:500]))
            raise
        verdict = str(answer.value).lower()
        if verdict not in {"yes", "no"}:
            raise ValueError("El juez no devolvió un veredicto yes/no válido")
        if observations is not None:
            observations.append(dict(case_id=inputs["case_id"], judge_verdict=verdict, judge_rationale=answer.rationale, error=None))
        time.sleep(float(os.getenv("EVAL_JUDGE_INTERVAL", "3")))
        return Feedback(value=1.0 if verdict == "yes" else 0.0, rationale=answer.rationale,
                        metadata={"verdict": verdict})
    return quality


def build_environment(dedup=False):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Las corridas en vivo requieren GEMINI_API_KEY; los tests usan dobles")
    embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv("GEMINI_EMBEDDING_MODEL", "gemini-embedding-001"), google_api_key=key)
    repo, store = prepare_eval_environment(embeddings=embeddings)
    model = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"), google_api_key=key, timeout=15, max_retries=0)
    return repo, RecordingStore(store), RecordingModel(model, capture_dedup_rationale=dedup)


def predict_case(kind, row, mode, repo, store, model):
    inputs = row["inputs"]
    identifier, text = inputs["incident_id"], inputs["raw_text"]
    model.reset()
    store.matches = []
    started = time.monotonic()
    if kind == "triage":
        classifier = RuleBasedTriageClassifier() if mode == "baseline" else LangGraphTriageAgent(store, model)
        output = asdict(classifier.classify(identifier, text))
    elif mode == "baseline":
        output = dedup_baseline(repo, identifier, text)
    else:
        output = asdict(LangGraphDuplicateDetector(store, model).detect(identifier, text))
        effective_matches = [m for m in store.matches if m.get("incident_id") != identifier]
        output["rationale"] = model.rationale or ("No hay candidatos abiertos; no se invocó al verificador." if not effective_matches else "")
        output["rationale_origin"] = "instrumented_verifier" if model.calls else "short_circuit"
    effective_matches = [m for m in store.matches if m.get("incident_id") != identifier] if kind == "dedup" else store.matches
    output.update(retrieved_incidents=effective_matches, model_calls=model.calls,
                  model_error=model.error, duration_seconds=time.monotonic() - started)
    return json.loads(json.dumps(output, default=str))


def run_comparison(kind, skip_judge=False):
    from evals.scorers.triage_scorers import severity_exact_match, team_exact_match, domain_contract_and_strategy, build_triage_rationale_judge
    from evals.scorers.dedup_scorers import duplicate_decision_exact, short_circuit_strategy, build_dedup_rationale_judge
    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
    mlflow.set_experiment(f"incidentops-{kind}-evals")
    os.environ.setdefault("MLFLOW_GENAI_EVAL_MAX_WORKERS", "1")
    data = load_dataset(kind)
    repo, store, model = build_environment(dedup=kind == "dedup")
    scorers = ([severity_exact_match, team_exact_match, domain_contract_and_strategy] if kind == "triage"
               else [duplicate_decision_exact, short_circuit_strategy])
    if not skip_judge:
        judge = build_triage_rationale_judge() if kind == "triage" else build_dedup_rationale_judge()
        scorers.append(numeric_judge(judge))
    runs = []
    destination = BASE / "reports"
    destination.mkdir(exist_ok=True)
    for mode in ("baseline", "agent"):
        name = ("triage_rules_baseline" if kind == "triage" else "dedup_heuristic_baseline") if mode == "baseline" else f"{kind}_langgraph_agent"
        rows = []
        with mlflow.start_run(run_name=name) as run:
            mlflow.log_params({"dataset_size": len(data), "skip_judge": skip_judge,
                "agent_model": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
                "judge_model": os.getenv("GEMINI_JUDGE_MODEL", "gemini-2.5-flash"),
                "eval_db": "incidentops_eval", "dedup_instrumented_rationale": kind == "dedup"})
            for i, row in enumerate(data):
                output = predict_case(kind, row, mode, repo, store, model)
                rows.append({**row, "outputs": output})
                print(f"{name} {i+1}/{len(data)}: {output.get('strategy')}", flush=True)
                # Evita ráfagas en la cuota gratuita del proveedor.
                if mode == "agent":
                    time.sleep(float(os.getenv("EVAL_CALL_INTERVAL", "4")))
            snapshot = destination / f"{run.info.run_id}_predictions.json"
            snapshot.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
            mlflow.log_artifact(str(snapshot))
            result = mlflow.genai.evaluate(data=rows, scorers=scorers)
            observations = [] if skip_judge else judgments_from_result(result, judge.name)
            mlflow.log_metric("rows_total", len(rows))
            mlflow.log_metric("judge_rows_measured", sum(o["judge_verdict"] in {"yes", "no"} for o in observations))
            by_case = {o["case_id"]: o for o in observations}
            full_rows = [{**row, "judge": by_case.get(row["inputs"]["case_id"])} for row in rows]
            full_path = destination / f"{run.info.run_id}_results.json"
            full_path.write_text(json.dumps(full_rows, ensure_ascii=False, indent=2), encoding="utf-8")
            mlflow.log_artifact(str(full_path))
            record = {"run_id": run.info.run_id, "run_name": name, "metrics": result.metrics,
                      "predictions": str(snapshot.relative_to(BASE)), "results": str(full_path.relative_to(BASE)),
                      "judge_measured": sum(o["judge_verdict"] in {"yes", "no"} for o in observations), "judge_skipped": skip_judge}
            (destination / f"{run.info.run_id}_summary.json").write_text(json.dumps(record, default=str, indent=2), encoding="utf-8")
            print(json.dumps(record, default=str), flush=True)
            runs.append(record)
    return runs
