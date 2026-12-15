# Actualización de la Constitución completada

Se ha actualizado exitosamente el archivo `.specify/memory/constitution.md` incorporando los lineamientos de **ADR-006** para la **Semana 4** (`specs/006-triage-agent-evals`).

## Resumen de Cambios
- **Versión anterior**: 1.1.0
- **Nueva versión**: 1.2.0 (Bump MINOR por la adición del principio normativo VI y directrices técnicas/workflow de evaluación).
- **Principio añadido**: *VI. Evals y Triage Agent Evaluations (ADR-006)* (Evals estrictamente fuera de `src/`, bloqueo normativo en Ruff contra `mlflow` en `src/`, contenedores aislados `db-eval`/`mlflow`, scorers exactos + juez parametrizado, pruebas offline y calibración humana real).
- **Directrices técnicas y de flujo de vida (SDD)**: Actualizadas para alinear la secuencia causal de la Semana 4 (`specs/006-triage-agent-evals`).

---

## Sugerencia de Commit
```bash
git add .specify/memory/constitution.md
git commit -m "docs: amend constitution to v1.2.0 (add ADR-006 evaluation principles and isolated evals guidance)"
```

---

## Next Actions (Intenciones Diferidas)

Las solicitudes de implementación de código, ejecución de pruebas, contenedores o herramientas previas a la fase de implementación se han clasificado como intents separados y no gubernamentales para respetar estrictamente la secuencia causal y el alcance de este comando.

- **Intento original**: Implementar la feature de evaluaciones del agente de triaje (`specs/006-triage-agent-evals`) siguiendo la secuencia causal requerida (roadmap, ADR006, constitución, specify, clarify, plan, tasks, analyze y solo después implement), manteniendo evals fuera de `src`, bloqueo Ruff de `mlflow`, contenedores aislados (`db-eval`/`mlflow`), scorers exactos y juez parametrizado, sin ejecutar pruebas ni contenedores antes de `implement`.
- **Sugerencia de comando Spec Kit de seguimiento**: `/speckit.specify` (para iniciar o verificar la especificación en `specs/006-triage-agent-evals`).