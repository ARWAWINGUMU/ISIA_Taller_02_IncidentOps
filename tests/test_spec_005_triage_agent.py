from src.adapters.outbound.langgraph_triage_agent import LangGraphTriageAgent
from src.application.services import IncidentService


class Search:
    def search(self, query, **kwargs):
        assert kwargs == {'only_open': False, 'limit': 3, 'min_similarity': 0.45}
        return [{'incident_id': 'H1'}]


class Model:
    def with_structured_output(self, schema):
        self.schema = schema
        return self

    def invoke(self, prompt):
        return self.schema(severity='P0', component='payments-gateway', recommended_team='Backend-Core', duplicate_group_key='payments-gateway:checkout', rationale='Caída general')


class BrokenModel(Model):
    def invoke(self, prompt):
        raise TimeoutError('timeout')


def test_agent_retrieves_and_classifies():
    result = IncidentService(triage_classifier=LangGraphTriageAgent(Search(), Model())).triage_incident('X', 'No hay cobros en checkout')
    assert (result.severity, result.strategy, result.similar_incident_ids) == ('P0', 'langgraph_agent', ('H1',))


def test_model_failure_falls_back():
    result = LangGraphTriageAgent(Search(), BrokenModel()).classify('X', 'Mi cuenta está bloqueada')
    assert result.strategy == 'heuristic_fallback'
    assert result.severity == 'P2'


def test_factory_fallback_and_mcp(monkeypatch):
    monkeypatch.setenv('INCIDENTOPS_MCP_READONLY', 'false')
    from src.adapters.inbound import mcp_server
    from src.adapters.outbound.factory import create_incident_service
    monkeypatch.delenv('GEMINI_API_KEY', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    service = create_incident_service()
    monkeypatch.setattr(mcp_server, '_service', service)
    result = mcp_server.triage_incident('M1', 'Mi cuenta está bloqueada')
    assert result['strategy'] == 'heuristic_fallback'
    created = mcp_server.create_incident('Cuenta', 'Mi cuenta está bloqueada', 'M2')
    assert created['triage_strategy'] == 'heuristic_fallback'
    assert created['similar_incident_ids'] == ()


class InvalidModel(Model):
    def invoke(self, prompt):
        return {'severity': 'P7', 'component': 'x', 'recommended_team': 'inventado', 'duplicate_group_key': 'x', 'rationale': 'x'}


class FailedSearch:
    def search(self, query, **kwargs):
        raise OSError('fallo del índice')


def test_invalid_model_response_falls_back():
    assert LangGraphTriageAgent(Search(), InvalidModel()).classify('X', 'Mi cuenta bloqueada').strategy == 'heuristic_fallback'


def test_failed_search_still_classifies():
    result = LangGraphTriageAgent(FailedSearch(), Model()).classify('X', 'Checkout sin cobros')
    assert result.strategy == 'langgraph_agent'
    assert result.similar_incident_ids == ()


def test_blank_input_does_not_call_classifier():
    import pytest
    class Never:
        def classify(self, *_):
            raise AssertionError('No debe invocarse')
    with pytest.raises(ValueError):
        IncidentService(triage_classifier=Never()).triage_incident(' ', 'contenido')


def test_agent_contract_parity_rest_cli_mcp(monkeypatch):
    monkeypatch.setenv('INCIDENTOPS_MCP_READONLY', 'false')
    import importlib
    import json
    from fastapi.testclient import TestClient
    from typer.testing import CliRunner
    from src.adapters.inbound import cli, mcp_server
    from src.adapters.outbound.sqlite_repository import SQLiteIncidentRepository

    api = importlib.import_module('src.adapters.inbound.api.app')
    service = IncidentService(SQLiteIncidentRepository(':memory:'), LangGraphTriageAgent(Search(), Model()))
    monkeypatch.setattr(api, 'create_incident_service', lambda: service)
    monkeypatch.setattr(cli, 'service', lambda: service)
    monkeypatch.setattr(mcp_server, '_service', service)
    client = TestClient(api.create_app())
    text = 'Toda la tienda está sin cobros en checkout'
    response = client.post('/api/v1/incidents/triage', json={'incident_id': 'PARITY', 'raw_text': text})
    assert response.status_code == 200
    command = CliRunner().invoke(cli.app, ['triage', '--incident-id', 'PARITY', '--raw-text', text])
    assert command.exit_code == 0
    mcp = json.loads(json.dumps(mcp_server.triage_incident('PARITY', text)))
    assert mcp.pop('untrusted_content_warning')
    assert response.json() == json.loads(command.output) == mcp
    assert mcp['strategy'] == 'langgraph_agent'
    assert mcp['similar_incident_ids'] == ['H1']

    created = client.post('/api/v1/incidents', json={'incident_id': 'REST-C', 'title': 'Checkout', 'raw_text': text})
    assert created.status_code == 201
    command = CliRunner().invoke(cli.app, ['create', '--incident-id', 'CLI-C', '--title', 'Checkout', '--raw-text', text])
    assert command.exit_code == 0
    for result in (created.json(), json.loads(command.output), mcp_server.create_incident('Checkout', text, 'MCP-C')):
        assert result['triage_strategy'] == 'langgraph_agent'
        assert list(result['similar_incident_ids']) == ['H1']

    assert client.post('/api/v1/incidents/triage', json={'incident_id': ' ', 'raw_text': text}).status_code == 422
    assert CliRunner().invoke(cli.app, ['triage', '--incident-id', ' ', '--raw-text', text]).exit_code == 1
    import pytest
    with pytest.raises(ValueError):
        mcp_server.triage_incident(' ', text)
    schemas = client.get('/openapi.json').json()['components']['schemas']
    assert 'TriageResponse' in schemas and 'IncidentCreatedResponse' in schemas
