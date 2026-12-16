import os
import sys

import anyio
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


def test_mcp_stdio_lists_and_triages_without_key():
    async def run():
        env = dict(os.environ)
        env['INCIDENTOPS_MCP_READONLY'] = 'false'
        env.pop('GEMINI_API_KEY', None)
        env.pop('DATABASE_URL', None)
        params = StdioServerParameters(command=sys.executable, args=['-m', 'src.adapters.inbound.mcp_server'], env=env)
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                assert {'triage_incident', 'create_incident'} <= {tool.name for tool in tools.tools}
                response = await session.call_tool('triage_incident', {'incident_id': 'MCP-1', 'raw_text': 'Mi cuenta está bloqueada'})
                assert not response.is_error
                assert 'heuristic_fallback' in str(response)
                invalid = await session.call_tool('triage_incident', {'incident_id': ' ', 'raw_text': 'texto'})
                assert invalid.is_error
                created = await session.call_tool('create_incident', {'incident_id': 'MCP-C', 'title': 'Cuenta', 'raw_text': 'Mi cuenta está bloqueada'})
                assert not created.is_error
                assert 'triage_strategy' in str(created)
    anyio.run(run)



def test_duplicate_agent_retrieve_and_verify():
    from src.adapters.outbound.langgraph_duplicate_detector import LangGraphDuplicateDetector

    class Store:
        def search(self, query, **kwargs):
            assert kwargs['only_open'] is True
            return [{'incident_id': 'OLD'}, {'incident_id': 'NEW'}]

    class Verifier:
        def with_structured_output(self, schema):
            self.schema = schema
            return self

        def invoke(self, prompt):
            return self.schema(duplicate_ids=['OLD', 'NEW', 'NOT-A-CANDIDATE'])

    result = LangGraphDuplicateDetector(Store(), Verifier()).detect('NEW', 'fallo de pago')
    assert result.is_duplicate
    assert result.duplicate_of == ('OLD',)
