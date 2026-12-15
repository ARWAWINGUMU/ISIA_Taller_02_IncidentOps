# Bitácora de Agentes, RAG Semántico y MCP — Semana 3

**Estudiante:** Yeiner Arwawingumu Zapata Vallejo  
**Fecha:** 2026-12-14  
**Modelo Gemini:** sin verificar; configuración propuesta en `.env.example`. La clave no estaba disponible en el entorno examinado.

## 1. Comparación empírica

Los seis casos exigidos para la conversación independiente de OpenCode con Gemini **aún no se han ejecutado**. No se presentan resultados simulados como salidas en vivo. El caso de respaldo sin clave se probó mediante un cliente MCP stdio automatizado, no desde OpenCode.

## 2. Arquitectura y límites

MCP delega en `IncidentService`, que recibe el clasificador mediante un puerto; el dominio no importa el SDK MCP ni LangGraph. El nodo de recuperación usa pgvector como contexto y el detector de duplicados recupera candidatos abiertos y pide verificarlos. Ante errores de clasificación se utiliza la regla determinista. La inserción y la búsqueda vectorial se verificaron con embeddings falsos; esa prueba no acredita funcionamiento de Gemini ni calidad semántica.

ADR-005 y los artefactos de especificación se redactaron con Codex; no se ejecutaron `/speckit.constitution`, `/speckit.clarify` ni `/speckit.analyze` en OpenCode. La práctica guiada de Semana 3 no estaba presente en la copia de Semana 2; sus componentes se prepararon durante esta sesión, sin afirmar que se reprodujera la clase.

## 3. Evidencia de verificación

- Se ejecutaron pruebas automatizadas offline, incluida una conexión MCP stdio y un modelo simulado; registrar el resultado actualizado junto con las salidas completas en la revisión final.
- La extensión pgvector se creó en PostgreSQL y se verificó la inserción y recuperación de un vector artificial.
- La API y la clave reales de Gemini, los seis casos desde una conversación independiente de OpenCode y la comparación empírica siguen pendientes.

No se incorpora ninguna clave en el repositorio. `.env` y las bases locales están ignorados por Git.

### Avance adicional — 2026-12-14

Se ejecutaron los seis textos de la guía con un cliente MCP stdio automatizado y PostgreSQL local, **sin clave Gemini**. Las dos herramientas respondieron y todas las salidas usaron `heuristic_fallback`; no constituyen la prueba en OpenCode ni resultados agénticos. En esta ejecución el caso de checkout parafraseado fue P2 y el de fuga entre empresas fue P3, lo que evidencia limitaciones del respaldo; no se debe asumir que satisface las expectativas del agente. La salida original se conserva en `evidencia/semana3/mcp-fallback-b.txt`; algunos caracteres acentuados quedaron alterados por la codificación de la consola Windows.

La base `pgvector/pgvector:pg16` aceptó `CREATE EXTENSION vector`; se comprobó inserción y recuperación con embeddings falsos mediante `scripts/verificar_pgvector.py`. La batería offline más reciente reportó 24 pruebas y 17 subpruebas aprobadas; Ruff reportó `All checks passed!`. Tras las últimas modificaciones, la suite volvió a pasar con 24 pruebas y 17 subpruebas; las salidas completas están en evidencia/semana3/pytest.txt y ruff.txt. Siguen pendientes Gemini real y OpenCode en sesión separada. La instalación de OpenCode mediante npm falló por verificación de certificado, incluso en el reintento fuera del sandbox; no se desactivó la validación TLS.


### Integración real — 2026-12-14

La conexión con `gemini-embedding-001` se comprobó con la clave local mediante `scripts/poc_gemini_api.py`. El primer intento falló por la cadena de certificados de Python; se utilizó el almacén de certificados confiables del sistema mediante `truststore` sin desactivar TLS. La clave se mantiene en `.env`, ignorado por Git.

Se ejecutaron los casos mediante un cliente MCP stdio automatizado y PostgreSQL/pgvector real, no desde OpenCode. Gemini usó `gemini-3.5-flash-lite` y `gemini-embedding-001`. Las respuestas completas están en `evidencia/semana3/mcp-gemini.txt`:

| Caso | Resultado real | Referencias semánticas |
|---|---|---|
| 1, 502 | P0, payments-gateway, Backend-Core, langgraph_agent | ninguna |
| 2, checkout parafraseado | P0, payments-gateway, Backend-Core, langgraph_agent | caso 1 |
| 3, cuenta individual | P2, auth-identity, Security-IAM, langgraph_agent | casos 1 y 2, no relevantes |
| 4, fuga entre empresas | P0, reporting-api, Backend-Core, langgraph_agent | casos 1 y 2, no relevantes |
| 5, cobro en carrito | P0, payments-gateway, Backend-Core, langgraph_agent | casos 2 y 1 |
| 6, sin clave | heuristic_fallback, comprobado en `evidencia/semana3/mcp-fallback-b.txt` | ninguna |

La recuperación también devolvió candidatos irrelevantes en casos 3 y 4: son contexto aproximado, no una demostración de duplicidad. La salida del segundo caso reutilizó una etiqueta de 502 del antecedente, aunque el reporte no menciona 502; esto evidencia un riesgo de contaminación por contexto y requiere revisión humana.

Se instaló OpenCode 1.19.6 en el directorio local ignorado `.tools`; `opencode mcp list` mostró `incidentops connected`. Los intentos de ejecutar los casos desde una conversación independiente de OpenCode no devolvieron la batería; se interrumpieron y no se presentan como prueba exitosa. Pendiente: conseguir esas llamadas en OpenCode, revisar las respuestas y completar la bitácora con ese resultado. La última verificación local de código registró Ruff sin observaciones y 24 pruebas, con 17 subpruebas, aprobadas.

### Actualización: prueba independiente de OpenCode

Tras cambiar el arranque MCP a `uv run --no-sync`, una nueva sesión de OpenCode con `google/gemini-3.5-flash-lite` invocó realmente `incidentops_triage_incident` para `OC-101` (cuenta personal bloqueada). Devolvió P2, auth-identity, Security-IAM y `langgraph_agent`. La exportación sanitizada se conserva en `evidencia/semana3/opencode-caso-independiente.json`. La búsqueda incluyó dos antecedentes de pagos no relevantes, lo que confirma que el umbral no garantiza pertinencia. La ejecución de los cinco casos completos en una sola sesión independiente no concluyó y fue interrumpida; permanece pendiente y no debe darse por aprobada. El caso sin clave fue comprobado mediante cliente MCP automatizado en la evidencia indicada, no mediante esta sesión de OpenCode.
