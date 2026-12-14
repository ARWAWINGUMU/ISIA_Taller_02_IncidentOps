from fastapi.testclient import TestClient
from typer.testing import CliRunner

from src.adapters.inbound.api.app import create_app
from src.adapters.inbound.cli import app


def test_bdd_api_valid():
    response = TestClient(create_app()).post('/api/v1/incidents/triage', json={'incident_id': 'INC-1', 'raw_text': 'HTTP 502 en pasarela de pagos'})
    assert response.status_code == 200
    assert response.json()['severity'] == 'P0'


def test_bdd_api_empty():
    response = TestClient(create_app()).post('/api/v1/incidents/triage', json={'incident_id': ' ', 'raw_text': 'text'})
    assert response.status_code == 422


def test_bdd_cli_valid():
    result = CliRunner().invoke(app, ['triage', '--incident-id', 'INC-1', '--raw-text', 'HTTP 502 en pasarela de pagos'])
    assert result.exit_code == 0
    assert 'payments-gateway' in result.output


def test_bdd_cli_empty():
    result = CliRunner().invoke(app, ['triage', '--incident-id', ' ', '--raw-text', 'text'])
    assert result.exit_code == 1
