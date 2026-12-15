"""La cobertura se deriva del resultado aceptado por MLflow, no de callbacks tardíos."""
import math


def _missing(value):
    return value is None or (isinstance(value, float) and math.isnan(value))


def judgments_from_result(result, scorer_name):
    frame = getattr(result, "result_df", None)
    if frame is None:
        return []
    records = []
    for row in frame.to_dict("records"):
        value = row.get(f"{scorer_name}/value")
        error = row.get(f"{scorer_name}/error_message")
        rationale = row.get(f"{scorer_name}/rationale")
        error = None if _missing(error) else str(error)
        valid = error is None and not _missing(value) and value in (0, 1)
        records.append(dict(case_id=row["inputs"]["case_id"],
            judge_verdict=("yes" if value == 1 else "no") if valid else None,
            judge_rationale=None if _missing(rationale) else rationale,
            error=error if error else (None if valid else "Sin valoración aceptada por MLflow")))
    return records
