# Feature 005: triaje agéntico con respaldo y recuperación semántica

## Contexto y Propósito
Operaciones necesita clasificar reportes incluso cuando están parafraseados o no contienen palabras clave léxicas estrictas, consultar hasta tres incidentes históricos similares mediante recuperación semántica (RAG con pgvector), y mantener alta disponibilidad y respuesta robusta ante fallos, timeouts, ausencia de credenciales o salidas inválidas de la IA mediante un clasificador determinista de respaldo (fallback por reglas). Los antecedentes son contexto histórico y no equivalen automáticamente a duplicidad de incidentes. Autor: Yeiner Arwawingumu Zapata Vallejo (Revisión posterior autorizada del hito 005 ya implementado).

## Clarifications
### Session 2026-12-14
- Q: ¿Cuáles son los parámetros y umbrales exactos de recuperación semántica y fallback? → A: Máximo 3 IDs (`limit=3`), `only_open=False`, `min_similarity=0.45`.
- Q: ¿Cómo se comporta el sistema ante fallos en la recuperación semántica? → A: El fallo de recuperación semántica continúa el triaje con el texto disponible.
- Q: ¿Cuándo se activa el respaldo determinista y cuál es la estrategia por defecto? → A: Ante fallo, timeout (15s), salida inválida de IA o ausencia de credenciales, se activa el fallback (`heuristic_fallback`); strategy por defecto `heuristic` y tuple IDs en el dominio.
- Q: ¿Cómo se manejan las entradas vacías? → A: Son rechazadas antes de I/O (HTTP 422 en REST, código 1 en CLI, error controlado en MCP).
- Q: ¿Cómo se garantiza la consistencia omnicanal? → A: Paridad REST/CLI/MCP delegando en el mismo servicio de aplicación y puerto de clasificación.

## Requisitos Funcionales (FR)
1. **FR1 - Clasificación Agéntica (LangGraph)**: El sistema debe utilizar un adaptador agéntico basado en grafos (LangGraph) para interpretar reportes de incidentes parafraseados o con señales implícitas de severidad y componente, determinando severidad (P0-P3), componente, equipo y estrategia `langgraph_agent`.
2. **FR2 - Recuperación Semántica de Antecedentes**: El sistema debe consultar hasta tres incidentes históricos (abiertos o resueltos) con una similitud coseno mínima de 0,45 utilizando vectores semánticos almacenados, exponiendo sus identificadores en la respuesta de triaje. Si la búsqueda semántica falla, el triaje continúa con el texto disponible.
3. **FR3 - Respaldo Determinista (Fallback por Reglas)**: Ante ausencia de credenciales, errores de API, timeouts (15s) o salidas estructuradas inválidas del modelo de IA, el sistema debe recurrir automáticamente a un clasificador heurístico determinista de respaldo, devolviendo una clasificación válida con estrategia `heuristic_fallback`.
4. **FR4 - Validación Temprana de Entradas**: El sistema debe rechazar solicitudes con texto vacío, en blanco o identificadores inválidos antes de consultar el almacén semántico o el modelo de IA, retornando HTTP 422 en REST, código 1 en CLI y un error controlado en MCP.
5. **FR5 - Omnicanalidad Consistente**: REST, CLI y MCP deben delegar en el mismo servicio de aplicación (`IncidentService`) y puerto de clasificación (`TriageClassifierPort`), garantizando el mismo resultado y exposición de estrategia y antecedentes similares independientemente del canal.
6. **FR6 - Compatibilidad y Trazabilidad**: El sistema debe preservar la compatibilidad con resultados y contratos de las características anteriores (Hito 001 a 004), registrando el comportamiento y estrategias empleadas.

## Escenarios de Aceptación (BDD)
1. **Given** una caída total del checkout sin palabras «502» ni «urgente», **When** el agente clasifica, **Then** devuelve P0, payments-gateway, Backend-Core y strategy=langgraph_agent.
2. **Given** antecedentes similares, **When** se clasifica un reporte, **Then** se consultan hasta tres antecedentes abiertos o resueltos con similitud mínima 0,45 y se devuelven sus IDs; si falla la búsqueda, se clasifica con el texto disponible.
3. **Given** ausencia de credenciales, error, timeout o salida inválida de IA, **When** se clasifica, **Then** el respaldo por reglas produce una clasificación válida con strategy=heuristic_fallback.
4. **Given** identificador o texto vacío o en blanco, **When** se solicita triaje, **Then** se rechaza antes de consultar IA o almacén: HTTP 422, CLI código 1 y error MCP controlado.
5. **Given** el mismo reporte y dependencias equivalentes, **When** se usa triaje o creación por REST, CLI o MCP, **Then** se invoca el mismo servicio y se exponen estrategia e IDs similares.

## Criterios de Éxito Medibles
1. **Precisión de Triaje Agéntico**: El escenario BDD parafraseado con modelo doble devuelve P0, payments-gateway, Backend-Core y langgraph_agent. La batería real se informa por caso, sin prometer precisión general ni exigir que el respaldo comprenda paráfrasis.
2. **Robustez ante Fallos de IA**: 100% de los escenarios con ausencia de credenciales o error de modelo responden de manera determinista con `heuristic_fallback` sin propagar excepciones no controladas.
3. **Recuperación Semántica de Contexto**: Las consultas de triaje recuperan como máximo 3 candidatos históricos con umbral de similitud $\ge 0.45$ cuando existen en la base de datos vectorial.
4. **Consistencia Omnicanal**: Las respuestas REST, CLI y MCP para idénticos reportes devuelven la misma severidad, componente y metadatos de estrategia.

## Contratos / Interfaces
- **REST**: Endpoints dedicados para clasificación, registro y consulta con validación Pydantic v2.
- **CLI**: Comandos Typer robustos con códigos de salida (0 éxito, 1 error de validación o ejecución).
- **MCP**: Servidor Model Context Protocol stdio con herramientas estandarizadas para triaje y consulta de incidentes.

## Asunciones y Requisitos No Funcionales (RNF)
- El dominio permanece independiente de SDKs externos (LangGraph o clientes de IA).
- Las dependencias externas (modelo de IA, embeddings) se configuran mediante variables de entorno e inyección de dependencias.
- Se mantiene persistencia relacional con soporte para extensiones vectoriales (pgvector / SQLite con dobles offline para pruebas).

Nota metodológica: los Q/A de Clarifications sintetizan requisitos suministrados al agente; no son una transcripción de respuestas personales del estudiante. Los criterios se verifican sobre casos y dependencias controlados, no garantizan disponibilidad de toda la infraestructura.
