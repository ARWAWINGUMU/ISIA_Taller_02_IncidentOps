from fastapi.testclient import TestClient
from typer.testing import CliRunner
from src.adapters.inbound.api.app import create_app
from src.adapters.inbound.cli import app
from src.adapters.outbound.factory import create_repository
from src.application.ports import IncidentRepositoryPort


def test_health_and_factory():
    repo = create_repository('sqlite:///:memory:')
    assert isinstance(repo, IncidentRepositoryPort)
    assert TestClient(create_app(repo)).get('/health').json() == {'status': 'ok', 'database': 'connected'}
    repo.check_health = lambda: False
    response = TestClient(create_app(repo)).get('/health')
    assert response.status_code == 503
    assert response.json() == {'status': 'error', 'database': 'unavailable'}
    result = CliRunner().invoke(app, ['health'])
    assert result.exit_code == 0
    assert 'connected' in result.output
