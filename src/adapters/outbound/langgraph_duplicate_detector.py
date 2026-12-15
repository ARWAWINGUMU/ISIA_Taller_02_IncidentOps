"""Detección conservadora: recuperación semántica seguida de verificación."""
from typing import TypedDict
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel
from src.domain.models import DuplicateDetectionResult


class Verification(BaseModel):
    duplicate_ids: list[str]


class DuplicateState(TypedDict, total=False):
    incident_id: str
    raw_text: str
    matches: list
    result: DuplicateDetectionResult


class LangGraphDuplicateDetector:
    def __init__(self, semantic_store, model):
        self.semantic_store = semantic_store
        self.model = model
        graph = StateGraph(DuplicateState)
        graph.add_node('retrieve', self.retrieve)
        graph.add_node('verify', self.verify)
        graph.add_edge(START, 'retrieve')
        graph.add_edge('retrieve', 'verify')
        graph.add_edge('verify', END)
        self.graph = graph.compile()

    def retrieve(self, state):
        try:
            matches = self.semantic_store.search(state['raw_text'], only_open=True, limit=3, min_similarity=0.45)
            return {'matches': [m for m in matches if m.get('incident_id') != state['incident_id']]}
        except Exception:
            return {'matches': []}

    def verify(self, state):
        try:
            matches = state.get('matches', [])
            if not matches:
                return {'result': DuplicateDetectionResult(False)}
            prompt = f'Identifica IDs que representan el mismo incidente, no solo tema parecido. Texto: {state["raw_text"]}; candidatos: {matches}'
            result = Verification.model_validate(self.model.with_structured_output(Verification).invoke(prompt))
            valid = {m['incident_id'] for m in matches}
            ids = tuple(dict.fromkeys(i for i in result.duplicate_ids if i in valid))
            return {'result': DuplicateDetectionResult(bool(ids), ids)}
        except Exception:
            return {'result': DuplicateDetectionResult(False, (), 'verification_unavailable')}

    def detect(self, incident_id, raw_text):
        if not incident_id.strip() or not raw_text.strip():
            raise ValueError('El identificador y el texto son obligatorios')
        return self.graph.invoke({'incident_id': incident_id, 'raw_text': raw_text})['result']
