# Guía de Validación Rápida (Quickstart): Hito 005

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.

## 1. Prerrequisitos
- Python 3.10+ y `uv` instalado.
- Entorno virtual configurado en `.venv`.

## 2. Ejecución de Pruebas Automatizadas
Para verificar el funcionamiento completo del sistema incluyendo el agente LangGraph, respaldo heurístico, recuperación semántica y pruebas omnicanal:

```sh
uv run pytest -v
```

Para verificar calidad de código con linter:
```sh
uv run ruff check src/
```

## 3. Escenarios de Validación End-to-End
1. **Triaje Agéntico (LangGraph)**: Reportes parafraseados son clasificados con severidad correcta y `strategy=langgraph_agent`.
2. **Respaldo Determinista (Fallback)**: Ante ausencia de credenciales o timeouts, el sistema responde con `strategy=heuristic_fallback`.
3. **Recuperación Semántica**: Consulta hasta 3 antecedentes con similitud $\ge 0.45$.
4. **Omnicanalidad**: REST, CLI y MCP invocan el mismo servicio de aplicación garantizando paridad de resultados.
