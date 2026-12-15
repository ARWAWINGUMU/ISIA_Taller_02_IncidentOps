import json
from contextlib import contextmanager
from types import SimpleNamespace
from typing import Literal
import pytest
from evals import common
from evals.scorers import triage_scorers as scorers
from evals.seed_corpus import validate_eval_url, prepare_eval_environment
from evals.calibrate import calibration_metrics


def test_golden_ten_cases_cover_severities_and_teams():
    rows = common.load_dataset("triage")
    assert len(rows) == 10
    assert {r["inputs"]["case_id"] for r in rows} == {f"TRIAGE-{i:02}" for i in range(1, 11)}
    assert {r["expectations"]["severity"] for r in rows} == scorers.SEVERITIES
    assert {r["expectations"]["recommended_team"] for r in rows} == scorers.TEAMS
    assert rows[5]["expectations"]["recommended_team"] == "Security-IAM"
    assert all("severity" not in r["inputs"] for r in rows)


def test_exact_scorers_positive_negative_and_strict_contract():
    expected = dict(severity="P0", recommended_team="Backend-Core", expected_agent_strategy="langgraph_agent")
    actual = dict(severity="P0", recommended_team="Backend-Core", strategy="langgraph_agent")
    assert scorers.severity_exact_match(outputs=actual, expectations=expected).value is True
    assert scorers.team_exact_match(outputs=actual, expectations=expected).value is True
    assert scorers.domain_contract_and_strategy(outputs=actual, expectations=expected).value is True
    assert scorers.severity_exact_match(outputs={**actual, "severity": " p0"}, expectations=expected).value is False
    assert scorers.team_exact_match(outputs={**actual, "recommended_team": "Security-IAM"}, expectations=expected).value is False
    for field, value in (("severity", "P7"), ("recommended_team", "Unknown"), ("strategy", "heuristic_fallback"), ("strategy", "heuristic_baseline")):
        assert scorers.domain_contract_and_strategy(outputs={**actual, field: value}, expectations=expected).value is False


def test_judge_configuration_offline_and_no_positive_fallback(monkeypatch):
    monkeypatch.setenv("GEMINI_JUDGE_MODEL", "test-judge")
    monkeypatch.setattr(scorers, "make_judge", lambda **kwargs: kwargs)
    kwargs = scorers.build_triage_rationale_judge()
    assert kwargs["model"] == "gemini:/test-judge"
    assert kwargs["name"] == "triage_rationale_quality"
    assert kwargs["feedback_value_type"] == Literal["yes", "no"]
    assert kwargs["generate_rationale_first"] is True
    assert "{{ inputs }}" in kwargs["instructions"] and "{{ outputs }}" in kwargs["instructions"]
    def broken(**kwargs):
        raise RuntimeError("juez no disponible")
    monkeypatch.setattr(scorers, "make_judge", broken)
    with pytest.raises(RuntimeError):
        scorers.build_triage_rationale_judge()


@pytest.mark.parametrize("url", [
    "postgresql://u:p@localhost:5432/incidentops", "postgresql://u:p@localhost:5433/incidentops",
    "postgresql://u:p@evil:5433/incidentops_eval", "postgresql://u:p@localhost:5433/incidentops_eval_fake",
    "postgresql://u:p@localhost:5432/incidentops?application_name=incidentops_eval", "", "sqlite:///incidentops_eval",
    "postgresql://u:p@localhost:5433/incidentops_eval?host=production&dbname=incidentops",
])
def test_destination_guard_rejects_before_connect(url, monkeypatch):
    import evals.seed_corpus as seed
    def forbidden(*args, **kwargs):
        raise AssertionError("No conectar a un destino no validado")
    monkeypatch.setattr(seed, "PostgresIncidentRepository", forbidden)
    monkeypatch.delenv("EVAL_DATABASE_URL", raising=False)
    with pytest.raises(ValueError):
        prepare_eval_environment(url, embeddings=object())


def test_destination_accepts_only_dedicated_eval_endpoint():
    uri = "postgresql://incidentops:incidentops@localhost:5433/incidentops_eval"
    assert validate_eval_url(uri) == uri


def test_comparison_has_two_real_names_and_does_not_copy_golden(tmp_path, monkeypatch):
    dataset = common.load_dataset("triage")
    evaluations, names = [], []
    @contextmanager
    def start_run(run_name):
        names.append(run_name)
        yield SimpleNamespace(info=SimpleNamespace(run_id=str(len(names))))
    monkeypatch.setattr(common.mlflow, "start_run", start_run)
    for attribute in ("set_tracking_uri", "set_experiment", "log_params", "log_artifact", "log_metric"):
        monkeypatch.setattr(common.mlflow, attribute, lambda *args, **kwargs: None)
    def evaluate(data, scorers):
        evaluations.append(data)
        return SimpleNamespace(metrics={})
    monkeypatch.setattr(common.mlflow.genai, "evaluate", evaluate)
    monkeypatch.setattr(common, "build_environment", lambda **kwargs: (None, None, None))
    monkeypatch.setattr(common, "load_dataset", lambda kind: dataset)
    monkeypatch.setattr(common, "predict_case", lambda *args: {"severity": "P3", "recommended_team": "Data-DBA", "strategy": "actual_failure"})
    monkeypatch.setattr(common, "BASE", tmp_path)
    monkeypatch.setattr(common.time, "sleep", lambda seconds: None)
    results = common.run_comparison("triage", skip_judge=True)
    assert names == ["triage_rules_baseline", "triage_langgraph_agent"]
    assert len(results) == len(evaluations) == 2
    assert evaluations[0][0]["outputs"]["severity"] == "P3"
    assert evaluations[0][0]["expectations"]["severity"] == "P0"
    assert json.loads((tmp_path / "reports/1_predictions.json").read_text())[0]["outputs"]["strategy"] == "actual_failure"


def test_calibration_requires_ten_human_and_judge_verdicts():
    rows = [{"case_id": str(i), "human_verdict": None, "judge_verdict": "yes"} for i in range(10)]
    with pytest.raises(ValueError):
        calibration_metrics(rows)
    pairs = [("yes", "yes")]*2 + [("no", "no")]*2 + [("no", "yes")]*3 + [("yes", "no")]*3
    rows = [dict(case_id=str(i), human_verdict=h, judge_verdict=j) for i, (h, j) in enumerate(pairs)]
    metrics = calibration_metrics(rows)
    assert (metrics["TP"], metrics["TN"], metrics["FP"], metrics["FN"]) == (2, 2, 3, 3)
    assert metrics["agreement"] == 0.4
    assert metrics["cohen_kappa"] == pytest.approx(-0.2)
    for row in rows:
        row.update(human_verdict="yes", judge_verdict="yes")
    assert calibration_metrics(rows)["cohen_kappa"] is None
