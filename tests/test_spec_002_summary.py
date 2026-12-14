from fastapi.testclient import TestClient
from src.adapters.inbound.api.app import create_app
from src.adapters.outbound.sqlite_repository import SQLiteIncidentRepository
from src.domain.models import Incident
from datetime import datetime


def test_summary_active_filtered_and_empty():
    repo = SQLiteIncidentRepository()
    for name, component, status in [('a','api','OPEN'),('b','db','IN_PROGRESS'),('c','api','RESOLVED')]:
        repo.save_incident(Incident(name, name, component, 'P0', status, datetime(2026,11,9,8), datetime(2026,11,9,8,5) if status == 'RESOLVED' else None))
    client = TestClient(create_app(repo))
    base = '/api/v1/incidents/summary?reference_time=2026-11-09T09:01:00'
    data = client.get(base).json()
    assert (data['total_active'], data['breached_count']) == (2, 2)
    assert client.get(base + '&component=api').json()['total_active'] == 1
    assert client.get(base + '&component=none').json() == {'total_active': 0, 'breached_count': 0, 'incidents': []}
