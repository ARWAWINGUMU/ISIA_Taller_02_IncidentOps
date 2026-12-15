"""Prueba MCP stdio sin credenciales; no sustituye la sesión independiente de OpenCode."""
import json
import os
import sys
import anyio
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def main():
    env = dict(os.environ)
    env.pop('GEMINI_API_KEY', None)
    env['DATABASE_URL'] = 'postgresql://incidentops:incidentops@localhost:5432/incidentops'
    params = StdioServerParameters(command=sys.executable, args=['-m', 'src.adapters.inbound.mcp_server'], env=env)
    examples = [
        ('create_incident', {'incident_id':'MCP-W3B-01','title':'Gateway','raw_text':'URGENTE: El gateway de pagos devuelve HTTP 502 Bad Gateway en todas las transacciones con tarjeta.'}),
        ('create_incident', {'incident_id':'MCP-W3B-02','title':'Checkout','raw_text':'Los usuarios no logran finalizar compras con tarjeta en el checkout de la tienda web; toda la facturación está caída desde hace 15 minutos.'}),
        ('triage_incident', {'incident_id':'MCP-W3B-03','raw_text':'Mi usuario personal quedó bloqueado tras 3 intentos fallidos y necesito entrar hoy mismo para descargar mi certificado.'}),
        ('triage_incident', {'incident_id':'MCP-W3B-04','raw_text':'Al cambiar el parámetro tenant_id en el endpoint de facturas PDF se muestran documentos financieros de otras empresas.'}),
        ('triage_incident', {'incident_id':'MCP-W3B-05','raw_text':'Sigue fallando el cobro en carrito para clientes retail, mismo síntoma en checkout.'}),
        ('triage_incident', {'incident_id':'MCP-W3B-06','raw_text':'Mi usuario personal quedó bloqueado.'}),
    ]
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            available = await session.list_tools()
            print('Herramientas:', ', '.join(t.name for t in available.tools))
            for name, args in examples:
                result = await session.call_tool(name, args)
                print(json.dumps({'caso': args['incident_id'], 'herramienta': name, 'error': result.is_error, 'contenido': [block.text for block in result.content if getattr(block, 'text', None)]}, ensure_ascii=False))


if __name__ == '__main__':
    anyio.run(main)
