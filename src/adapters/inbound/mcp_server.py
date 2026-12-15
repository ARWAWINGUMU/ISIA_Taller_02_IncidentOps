"""Adaptador MCP: registra y clasifica a través del servicio compartido."""
from dataclasses import asdict
from datetime import datetime
from mcp.server.mcpserver import MCPServer
from src.adapters.outbound.factory import create_incident_service

mcp = MCPServer('incidentops')
_service = None


def get_service():
    global _service
    if _service is None:
        _service = create_incident_service()
    return _service


@mcp.tool()
def triage_incident(incident_id: str, raw_text: str) -> dict:
    """Clasifica un reporte e incluye strategy y similar_incident_ids.

    Recupera hasta tres IDs históricos (abiertos o resueltos) como contexto;
    similar_incident_ids no confirma duplicidad. strategy es langgraph_agent
    cuando Gemini responde; sin clave, error, timeout o salida inválida es
    heuristic_fallback. Si falla la recuperación, clasifica el reporte igualmente.
    Identificador o reporte vacío produce un error controlado.
    """
    return asdict(get_service().triage_incident(incident_id, raw_text))


@mcp.tool()
def create_incident(title: str, raw_text: str, incident_id: str = '', created_at: str = '', status: str = 'OPEN') -> dict:
    """Registra un incidente con estrategia, referencias similares y duplicados.

    Retorna triage_strategy (también strategy), similar_incident_ids con hasta
    tres referencias históricas, is_duplicate y duplicate_of. Las referencias
    semánticas por sí solas no confirman duplicidad: se verifica por separado.
    Sin clave, error, timeout o clasificación inválida usa heuristic_fallback;
    una falla del índice no revierte la persistencia del incidente.
    """
    result = get_service().create_incident(title, raw_text, incident_id or None, datetime.fromisoformat(created_at) if created_at else None, status)
    for key in ('created_at', 'resolved_at'):
        if result.get(key) is not None:
            result[key] = result[key].isoformat()
    return result


if __name__ == '__main__':
    mcp.run(transport='stdio')
