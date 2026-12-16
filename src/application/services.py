from dataclasses import asdict
from datetime import datetime
from uuid import uuid4
import logging
from src.domain.models import Incident
from src.domain.sla_calculator import evaluate_sla_status
from src.domain.triage_rules import classify_incident_report


class IncidentNotFoundError(Exception):
    pass


class IncidentService:
    def __init__(self, repository=None, triage_classifier=None, semantic_store=None, duplicate_detector=None):
        self.repository = repository
        self.triage_classifier = triage_classifier
        self.semantic_store = semantic_store
        self.duplicate_detector = duplicate_detector

    def triage_incident(self, incident_id, raw_text):
        if not incident_id.strip() or not raw_text.strip():
            raise ValueError('El identificador y el texto son obligatorios')
        if self.triage_classifier is not None:
            return self.triage_classifier.classify(incident_id.strip(), raw_text.strip())
        return classify_incident_report(incident_id.strip(), raw_text.strip())

    def create_incident(self, title, raw_text, incident_id=None, created_at=None, status='OPEN'):
        if not title.strip() or not raw_text.strip() or status not in ('OPEN', 'IN_PROGRESS', 'ESCALATION_REQUIRED'):
            raise ValueError('Datos inválidos')
        incident_id = incident_id or 'INC-' + uuid4().hex[:8].upper()
        if not incident_id.strip() or self.repository.get_incident(incident_id):
            raise ValueError('Identificador inválido o duplicado')
        triage = self.triage_incident(incident_id, raw_text)
        matches = self.repository.find_open_duplicates(triage.duplicate_group_key, incident_id)
        if self.duplicate_detector is not None:
            try:
                semantic = self.duplicate_detector.detect(incident_id, raw_text)
                matches = sorted(set(matches).union(semantic.duplicate_of))
            except Exception:
                logging.getLogger(__name__).warning('Verificación semántica no disponible; se conservan coincidencias exactas')
        incident = Incident(incident_id, title.strip(), triage.component, triage.severity, status, created_at or datetime.now(), None, triage.recommended_team, triage.duplicate_group_key)
        self.repository.save_incident(incident)
        if self.semantic_store is not None:
            try:
                self.semantic_store.index(incident_id, raw_text)
            except Exception:
                logging.getLogger(__name__).warning('Índice semántico no disponible; el incidente permanece guardado')
        return {**asdict(incident), **asdict(triage), 'is_duplicate': bool(matches), 'duplicate_of': matches, 'triage_strategy': triage.strategy}

    def evaluate_incident_sla(self, incident_id, reference_time=None):
        incident = self.repository.get_incident(incident_id)
        if incident is None:
            raise IncidentNotFoundError(incident_id)
        return asdict(evaluate_sla_status(incident, reference_time or datetime.now(incident.created_at.tzinfo)))

    def get_active_incidents_summary(self, component_filter=None, reference_time=None):

        items = []
        for incident in self.repository.list_active_incidents(component_filter):
            sla = asdict(evaluate_sla_status(incident, reference_time or datetime.now(incident.created_at.tzinfo)))
            items.append({**asdict(incident), **sla})
        return {'total_active': len(items), 'breached_count': sum(item['is_breached'] for item in items), 'incidents': items}

    def check_health(self):
        return self.repository.check_health()
