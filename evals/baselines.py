from dataclasses import replace
from src.adapters.outbound.langgraph_triage_agent import RuleBasedTriageClassifier as RuntimeRules
from src.domain.triage_rules import classify_incident_report


class RuleBasedTriageClassifier(RuntimeRules):
    def __init__(self, strategy_name="heuristic_baseline"):
        self.strategy_name = strategy_name

    def classify(self, incident_id, raw_text):
        return replace(super().classify(incident_id, raw_text), strategy=self.strategy_name)


def dedup_baseline(repository, incident_id, raw_text):
    triage = classify_incident_report(incident_id, raw_text)
    ids = repository.find_open_duplicates(triage.duplicate_group_key, incident_id)
    return dict(is_duplicate=bool(ids), duplicate_of=ids, strategy="heuristic_baseline",
                rationale=f"Comparación exacta de la clave {triage.duplicate_group_key}; coincidencias abiertas: {ids}.",
                retrieved_incidents=[], model_calls=0, rationale_origin="deterministic_rule")
