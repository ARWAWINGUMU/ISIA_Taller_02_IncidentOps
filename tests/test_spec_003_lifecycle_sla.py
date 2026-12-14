from fastapi.testclient import TestClient
from src.adapters.inbound.api.app import create_app
from src.adapters.outbound.sqlite_repository import SQLiteIncidentRepository


def test_create_duplicate_and_sla():
    client = TestClient(create_app(SQLiteIncidentRepository()))
    data = {'title': 'Pago', 'raw_text': 'mi cuenta bloqueada', 'incident_id': 'A', 'created_at': '2026-11-06T17:00:00'}
    first = client.post('/api/v1/incidents', json=data)
    assert first.status_code == 201
    assert first.json()['duplicate_of'] == []
    data['incident_id'] = 'B'
    second = client.post('/api/v1/incidents', json=data)
    assert second.status_code == 201
    assert second.json()['duplicate_of'] == ['A']
    sla = client.get('/api/v1/incidents/A/sla', params={'reference_time': '2026-11-09T09:00:00'})
    assert sla.status_code == 200
    assert sla.json()['elapsed_minutes'] == 120
    assert sla.json()['remaining_minutes'] == 360
    assert client.get('/api/v1/incidents/missing/sla').status_code == 404
    assert client.get('/api/v1/incidents/A/sla', params={'reference_time': '2026-11-06T16:00:00'}).status_code == 422
    assert client.post('/api/v1/incidents', json={'title': ' ', 'raw_text': 'x'}).status_code == 422


def test_cli_create_then_sla_and_duplicate(tmp_path, monkeypatch):
    import json
    from typer.testing import CliRunner
    from src.adapters.inbound.cli import app
    monkeypatch.setenv('DATABASE_URL', 'sqlite:///' + str(tmp_path / 'incidents.db'))
    runner = CliRunner()
    common = ['--title', 'Cuenta', '--raw-text', 'mi cuenta bloqueada', '--created-at', '2026-11-06T17:00:00']
    first = runner.invoke(app, ['create', *common, '--incident-id', 'A'])
    assert first.exit_code == 0, first.output
    second = runner.invoke(app, ['create', *common, '--incident-id', 'B'])
    assert json.loads(second.output)['duplicate_of'] == ['A']
    result = runner.invoke(app, ['sla', '--incident-id', 'A', '--reference-time', '2026-11-09T09:00:00'])
    assert result.exit_code == 0, result.output
    assert json.loads(result.output)['elapsed_minutes'] == 120


def test_upgrade_legacy_sqlite_schema(tmp_path):
    import sqlite3
    path = str(tmp_path / 'legacy.db')
    conn = sqlite3.connect(path)
    conn.execute('CREATE TABLE incidents (incident_id TEXT PRIMARY KEY, title TEXT NOT NULL, component TEXT NOT NULL, severity TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL, resolved_at TEXT)')
    conn.execute("INSERT INTO incidents VALUES ('legacy','test','api','P2','OPEN','2026-11-06T17:00:00',NULL)")
    conn.commit()
    conn.close()
    repo = SQLiteIncidentRepository(path)
    assert repo.get_incident('legacy').title == 'test'
    assert repo.get_incident('legacy').duplicate_group_key is None


def test_aware_sla_reference_and_invalid_mixed():
    client = TestClient(create_app(SQLiteIncidentRepository()))
    payload = {'title': 'Cuenta', 'raw_text': 'mi cuenta bloqueada', 'incident_id': 'Z', 'created_at': '2026-11-06T17:00:00-05:00'}
    assert client.post('/api/v1/incidents', json=payload).status_code == 201
    response = client.get('/api/v1/incidents/Z/sla', params={'reference_time': '2026-11-09T09:00:00-05:00'})
    assert response.status_code == 200
    assert response.json()['elapsed_minutes'] == 120
    assert client.get('/api/v1/incidents/Z/sla', params={'reference_time': '2026-11-09T09:00:00'}).status_code == 422
    assert client.get('/api/v1/incidents/Z/sla').status_code == 200


def test_summary_aware_default_time():
    client = TestClient(create_app(SQLiteIncidentRepository()))
    payload = {'title': 'Cuenta', 'raw_text': 'mi cuenta bloqueada', 'incident_id': 'TZ-SUM', 'created_at': '2026-11-06T17:00:00-05:00'}
    assert client.post('/api/v1/incidents', json=payload).status_code == 201
    response = client.get('/api/v1/incidents/summary')
    assert response.status_code == 200
    assert response.json()['total_active'] == 1
