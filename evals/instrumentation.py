"""Observación de candidatos y razonamiento; no modifica archivos runtime."""
import os
from pydantic import create_model


class RecordingStore:
    def __init__(self, store):
        self.store = store
        self.matches = []

    def search(self, *args, **kwargs):
        self.matches = []
        self.matches = self.store.search(*args, **kwargs)
        return self.matches


class RecordingModel:
    def __init__(self, model, capture_dedup_rationale=False):
        self.model = model
        self.capture_dedup_rationale = capture_dedup_rationale
        self.reset()

    def reset(self):
        self.calls = 0
        self.rationale = ""
        self.error = None

    def with_structured_output(self, schema):
        if self.capture_dedup_rationale:
            schema = create_model("ObservedVerification", __base__=schema, rationale=(str, ...))
        delegate = self.model.with_structured_output(schema)
        owner = self

        class Invocation:
            def invoke(self, prompt):
                owner.calls += 1
                try:
                    result = delegate.invoke(prompt)
                    owner.rationale = getattr(result, "rationale", "")
                    return result
                except Exception as exc:
                    key = os.getenv("GEMINI_API_KEY", "")
                    detail = str(exc).replace(key, "[REDACTADO]") if key else str(exc)
                    owner.error = f"{type(exc).__name__}: {detail[:400]}"
                    raise
        return Invocation()
