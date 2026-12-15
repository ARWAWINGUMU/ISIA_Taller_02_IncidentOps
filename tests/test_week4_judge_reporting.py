from types import SimpleNamespace
import pandas as pd
from evals.judge_reporting import judgments_from_result


def test_timeout_is_unmeasured_even_if_a_background_judge_later_returns():
    rows = [
        {"inputs": {"case_id":"A"}, "quality/value":1.0, "quality/error_message":None},
        {"inputs": {"case_id":"B"}, "quality/value":0.0, "quality/error_message":None},
        {"inputs": {"case_id":"C"}, "quality/value":1.0, "quality/error_message":"Scorer timed out"},
        {"inputs": {"case_id":"D"}, "quality/value":float("nan"), "quality/error_message":None},
    ]
    judgments = judgments_from_result(SimpleNamespace(result_df=pd.DataFrame(rows)), "quality")
    assert [r["judge_verdict"] for r in judgments] == ["yes", "no", None, None]
    assert sum(r["judge_verdict"] in ("yes", "no") for r in judgments) == 2
    assert judgments[2]["error"] == "Scorer timed out"
