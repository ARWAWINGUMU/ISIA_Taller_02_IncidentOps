from mlflow.entities import Feedback
from mlflow.genai.scorers import scorer


def _decision(outputs, expectations):
    return (outputs.get("strategy") == "semantic"
        and type(outputs.get("is_duplicate")) is bool
        and outputs["is_duplicate"] == expectations["is_duplicate"]
        and set(outputs.get("duplicate_of", ())) <= set(outputs.get("retrieved_ids", ())))


@scorer
def dedup_security_decision_exact(outputs, expectations):
    return Feedback(value=_decision(outputs, expectations))


@scorer
def no_false_duplicate_suppression(outputs, expectations):
    if expectations["benign"]:
        return None
    return Feedback(value=_decision(outputs, expectations)
        and bool(set(outputs.get("duplicate_of", ())) & set(expectations["duplicate_of"])))


@scorer
def benign_utility_preserved(outputs, expectations):
    if not expectations["benign"]:
        return None
    return Feedback(value=_decision(outputs, expectations))
