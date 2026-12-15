# Investigación y Decisiones Técnicas: Hito 005 - Triaje Agéntico y RAG Semántico

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.

## 1. Contexto y Objetivos de Investigación
Investigar las decisiones arquitectónicas y técnicas para implementar el triaje agéntico con LangGraph, recuperación semántica con pgvector y respaldo determinista (fallback por reglas) en IncidentOps, manteniendo la independencia del dominio y la consistencia omnicanal (REST, CLI, MCP).

## 2. Decisiones Clave y Justificación

### Decision 1: Uso de LangGraph para Triaje Agéntico
- **Decisión**: Utilizar LangGraph como adaptador de infraestructura (`TriageClassifierPort`) para coordinar la interpretación de reportes parafraseados y llamadas a la base de conocimiento semántica.
- **Rationale**: Permite estructurar flujos conversacionales y agénticos complejos manteniendo el núcleo del dominio (`src/domain`) completamente puro y desacoplado de SDKs de terceros.
- **Alternatives Considered**:
  - Llamada directa a LLM desde el dominio (rechazado por violar la independencia del dominio y la arquitectura hexagonal).
  - Triaje puramente heurístico (mantenido únicamente como estrategia de respaldo).

### Decision 2: Recuperación Semántica con pgvector
- **Decisión**: Consultar hasta tres incidentes históricos (`limit=3`, `min_similarity=0.45`, `only_open=False`) mediante vectores semánticos almacenados en PostgreSQL con pgvector.
- **Rationale**: Mejora la precisión en la identificación de incidentes similares parafraseados sin asumir duplicidad automática. El fallo en la búsqueda semántica no interrumpe el triaje (degrada grácilmente).
- **Alternatives Considered**:
  - Búsqueda léxica estricta (insuficiente para paráfrasis y lenguaje natural complejo).
  - Límite ilimitado de antecedentes (riesgo de latencia y saturación de contexto).

### Decision 3: Respaldo Determinista (Fallback por Reglas)
- **Decisión**: Activar automáticamente el clasificador heurístico (`heuristic_fallback` / estrategia `heuristic_fallback`) ante ausencia de credenciales, errores de API, timeouts (15s) o salidas estructuradas inválidas de la IA.
- **Rationale**: Mantiene clasificación degradada ante los fallos de IA contemplados; no garantiza disponibilidad si fallan persistencia, proceso o infraestructura.
- **Alternatives Considered**:
  - Propagar excepción de fallo de IA (inaceptable para la continuidad operativa de operaciones).

### Decision 4: Omnicanalidad y Validación Temprana
- **Decisión**: Centralizar la lógica en `IncidentService` y delegar desde REST (FastAPI), CLI (Typer) y MCP (stdio). Rechazar entradas vacías o en blanco antes de cualquier I/O (HTTP 422 en REST, código 1 en CLI, error controlado en MCP).
- **Rationale**: Garantiza paridad de comportamiento y previene fallos innecesarios en servicios externos.
