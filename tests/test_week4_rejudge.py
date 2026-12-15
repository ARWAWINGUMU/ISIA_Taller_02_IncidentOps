"""La reevaluación conserva errores originales y nunca reclasifica con el golden."""
from contextlib import contextmanager
import json
from types import SimpleNamespace
from evals import rejudge_dedup


def test_rejudge_preserves_frozen_predictions_and_records_model(monkeypatch, tmp_path):
    rows = [{"inputs": {"case_id": str(i)}, "expectations": {"is_duplicate": True},
             "outputs": {"is_duplicate": False, "model_error": "original error"}} for i in range(8)]
    for source in ("baseline-source", "agent-source"):
        (tmp_path / f"{source}_predictions.json").write_text(json.dumps(rows))
    monkeypatch.setattr(rejudge_dedup, "REPORTS", tmp_path)
    runs, params, evaluated = [], [], []
    @contextmanager
    def start_run(run_name):
        runs.append(run_name)
        yield SimpleNamespace(info=SimpleNamespace(run_id=f"new-{len(runs)}"))
    monkeypatch.setattr(rejudge_dedup.mlflow, "start_run", start_run)
    monkeypatch.setattr(rejudge_dedup.mlflow, "log_params", params.append)
    for method in ("set_tracking_uri", "set_experiment", "log_artifact", "log_metrics"):
        monkeypatch.setattr(rejudge_dedup.mlflow, method, lambda *args, **kwargs: None)
    def evaluate(data, scorers):
        evaluated.append(data)
        return SimpleNamespace(metrics={})
    monkeypatch.setattr(rejudge_dedup.mlflow.genai, "evaluate", evaluate)
    judge = SimpleNamespace(inference_params={}, name="dedup_rationale_groundedness")
    monkeypatch.setattr(rejudge_dedup, "build_dedup_rationale_judge", lambda model: judge)
    monkeypatch.setattr(rejudge_dedup, "numeric_judge", lambda *args: None)
    result = rejudge_dedup.rejudge_comparison("baseline-source", "agent-source", "alternate-model")
    assert runs == ["dedup_heuristic_baseline", "dedup_langgraph_agent"]
    assert evaluated == [rows, rows]
    assert all(p["classification_reexecuted"] is False for p in params)
    assert all(p["judge_model"] == "alternate-model" for p in params)
    assert result[0]["judge_measured"] == 0  # no se inventan juicios si no se invocó al juez
    assert json.loads((tmp_path / "new-2_predictions.json").read_text()) == rows
