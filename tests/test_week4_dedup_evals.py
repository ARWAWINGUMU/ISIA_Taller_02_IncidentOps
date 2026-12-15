from evals import common
from evals.instrumentation import RecordingModel
from evals.scorers.dedup_scorers import duplicate_decision_exact, short_circuit_strategy
from src.adapters.outbound.langgraph_duplicate_detector import LangGraphDuplicateDetector


def test_eight_dedup_cases_are_prepared_benchmark_not_claimed_class_transcript():
    rows = common.load_dataset("dedup")
    assert len(rows) == 8
    assert {r["expectations"]["is_duplicate"] for r in rows} == {True, False}
    assert all("is_duplicate" not in r["inputs"] for r in rows)


def test_duplicate_scorers_and_short_circuit():
    expected = dict(is_duplicate=True, expected_agent_strategy="semantic")
    actual = dict(is_duplicate=True, strategy="semantic", retrieved_incidents=[{"incident_id": "H1"}], model_calls=1)
    assert duplicate_decision_exact(outputs=actual, expectations=expected).value is True
    assert duplicate_decision_exact(outputs={**actual, "is_duplicate": False}, expectations=expected).value is False
    assert short_circuit_strategy(outputs=actual, expectations=expected).value is True
    assert short_circuit_strategy(outputs={**actual, "model_calls": 0}, expectations=expected).value is False
    assert short_circuit_strategy(outputs=dict(strategy="semantic", retrieved_incidents=[], model_calls=0), expectations=expected).value is True
    assert short_circuit_strategy(outputs={**actual, "strategy": "heuristic_baseline"}, expectations=expected).value is False


def test_instrumentation_records_real_model_rationale_without_changing_runtime_contract():
    class Store:
        def search(self, *args, **kwargs):
            return [dict(incident_id="H1", raw_text="fallo pagos")]
    class Model:
        def with_structured_output(self, schema):
            class Invocation:
                def invoke(self, prompt):
                    return schema(duplicate_ids=["H1"], rationale="El reporte describe la misma interrupción de pagos.")
            return Invocation()
    recorded = RecordingModel(Model(), capture_dedup_rationale=True)
    result = LangGraphDuplicateDetector(Store(), recorded).detect("NEW", "fallo de pagos")
    assert result.is_duplicate is True
    assert result.duplicate_of == ("H1",)
    assert recorded.calls == 1
    assert "interrupción" in recorded.rationale


def test_no_candidates_never_invokes_verifier():
    class Store:
        def search(self, *args, **kwargs):
            return []
    class Never:
        def with_structured_output(self, schema):
            raise AssertionError("No invocar modelo sin candidatos")
    result = LangGraphDuplicateDetector(Store(), Never()).detect("NEW", "fallo nuevo")
    assert result.is_duplicate is False
