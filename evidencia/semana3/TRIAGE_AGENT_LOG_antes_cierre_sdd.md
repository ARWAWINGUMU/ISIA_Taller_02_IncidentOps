# Bitácora de Agentes, RAG Semántico y MCP — Semana 3

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo.  
**Fecha:** 2026-12-14, America/Bogota (los registros UTC posteriores a medianoche corresponden al 15 de diciembre).  
**Modelos reales:** gemini-3.5-flash-lite y gemini-embedding-001.  
**Cliente de la batería final:** OpenCode 1.2.27, invocado y supervisado por Codex; no es una sesión manual declarada del estudiante.

## 1. Comparación empírica

Los seis casos se ejecutaron realmente en OpenCode. Los primeros cinco comparten una sesión nueva; el sexto inicia otra con GEMINI_API_KEY vacía exclusivamente en el servidor MCP. El proveedor del cliente OpenCode conserva su credencial para poder invocar la herramienta. Prompts y respuestas originales: [batería final](./evidencia/semana3/opencode-20261214-202610/). Resumen extraído y comprobado automáticamente: [JSON](./evidencia/semana3/opencode-20261214-202610/resumen_verificado.json).

| Caso | Severidad | Componente | Equipo | Estrategia | IDs similares |
|---|---|---|---|---|---|
| 1 | P0 | payments-gateway | Backend-Core | langgraph_agent | ninguna |
| 2 | P0 | payments-gateway | Backend-Core | langgraph_agent | OC-20261214-202610-1 |
| 3 | P2 | auth-identity | Security-IAM | langgraph_agent | OC-20261214-202610-1, OC-20261214-202610-2 |
| 4 | P0 | reporting-api | Backend-Core | langgraph_agent | OC-20261214-202610-1, OC-20261214-202610-2 |
| 5 | P0 | payments-gateway | Backend-Core | langgraph_agent | OC-20261214-202610-2, OC-20261214-202610-1 |
| 6 | P2 | auth-identity | Security-IAM | heuristic_fallback | ninguna |

1. Caída general de pagos con HTTP 502: P0.
2. Checkout parafraseado sin 502 ni «urgente»: P0, payments-gateway, Backend-Core.
3. Cuenta individual bloqueada con urgencia «hoy»: P2, Security-IAM.
4. Fuga de facturas entre empresas mediante tenant_id: P0, Backend-Core.
5. Cobro en carrito: recupera exactamente los dos incidentes creados en esta batería.
6. Servidor sin clave: P2 válido mediante heuristic_fallback, sin referencias.

El cliente MCP automatizado anterior, sin Gemini, clasificó el checkout como P2 y la fuga entre empresas como P3; [salidas originales](./evidencia/semana3/mcp-fallback-b.txt). Gemini corrigió esos dos casos en la batería final. Son muestras puntuales, no una estimación estadística de precisión.

## 2. Arquitectura, RAG y causalidad

REST, CLI y MCP delegan en IncidentService. TriageClassifierPort desacopla la aplicación de LangGraph y Gemini; el dominio conserva reglas deterministas. El grafo recupera hasta tres antecedentes, abiertos o resueltos, con similitud mínima 0,45; clasifica el texto aunque falle la recuperación y usa respaldo ante falta de clave, error, timeout o respuesta estructurada inválida. La fábrica configura timeout de 15 segundos y cero reintentos del modelo.

El caso 2 muestra comprensión de la paráfrasis y el 3 distingue urgencia verbal de impacto individual. El caso 5 demuestra recuperación de IDs persistidos, no memoria de la conversación del cliente: el servidor consulta pgvector. La base local de validación fue creada aparte para evitar mezclar registros de intentos anteriores. El detector de duplicados usa candidatos abiertos y verificación separada; similitud no equivale a duplicidad.

Las referencias de los casos 3 y 4 pueden incluir pagos irrelevantes. En ejecuciones previas, el grupo del checkout reutilizó una etiqueta 502 ausente en el texto; se conserva como limitación empírica de contaminación por contexto. Las respuestas requieren criterio humano y no prueban causalidad real entre incidentes.

## 3. Verificación y evidencia

- [pytest final](./evidencia/semana3/pytest_final_20261214.txt): 24 pruebas y 17 subpruebas aprobadas.
- [Ruff final](./evidencia/semana3/ruff_final_20261214.txt): All checks passed!, alcance completo del proyecto.
- La suite incluye conexión MCP stdio real y dobles offline para agente y duplicados; las pruebas offline no acreditan calidad del modelo.
- Gemini Embeddings y PostgreSQL con extensión vector se verificaron con llamadas reales; se mantienen las pruebas artificiales y sus alcances originales.
- Los JSON de cada caso conservan herramienta, argumentos, resultado, estado y sesión. Ningún caso final terminó con error del proceso.

## 4. Incidencias resueltas y reproducibilidad

OpenCode 1.19.6 inició MCP pero las consultas posteriores se bloquearon antes del proveedor. La versión alternativa 1.2.27 funcionó con almacenamiento aislado, sin tocar las sesiones anteriores. Se quitó el BOM de opencode.json y se usó OPENCODE_CONFIG_CONTENT para que el caso sin clave sobrescribiera efectivamente la configuración del proyecto. Los intentos previos permanecen en evidencia/semana3/opencode-*.

La confianza TLS usa certificados del sistema, sin desactivar validación. La clave permanece en .env, ignorado por Git. [Script reproducible](./scripts/verificar_opencode.py): requiere uv, dependencias sincronizadas, OpenCode local y base disponible. Su ubicación alternativa y certificados locales están en .tools, excluido de la entrega. OPENCODE_VALIDATION_DATABASE_URL permite elegir una base aislada.

## 5. Autoría, gobernanza y pendientes reales

El estudiante declaró que las actividades manuales de semanas anteriores con el asistente conversacional se hicieron en ChatGPT. Esta declaración no constituye transcripción. Codex preparó los componentes de Semana 3 y automatizó las verificaciones y estas conversaciones de OpenCode; se conserva esa autoría instrumental.

Los artefactos ADR-005, constitución y spec/plan/tasks fueron redactados con Codex. No se ejecutó el flujo completo de comandos /speckit.constitution, /speckit.clarify, /speckit.analyze y demás etapas en OpenCode. Su reproducción y la reflexión personal del estudiante siguen pendientes si se exige evidencia de ese procedimiento; las seis pruebas MCP sí están completas. La aceptación académica del ADR corresponde a su revisión. No se publicó ni se hizo push de Semana 3 en esta sesión.

La [bitácora previa](./evidencia/semana3/TRIAGE_AGENT_LOG_previo_20261214.md) conserva los estados pendientes históricos; este documento los actualiza únicamente donde existen resultados posteriores.
