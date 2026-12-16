Se ha actualizado exitosamente la Constitución del Proyecto a la **versión 1.3.0** (incorporando **ADR007** para la Semana 5).

### Resumen de Cambios y Razón del Versionado (MINOR 1.2.0 → 1.3.0)
- **Incremento MINOR**: Se han añadido y ampliado directrices de seguridad estructural (ADR007), incluyendo dominio estrictamente libre de prompts/guardrails/SDK, delimitación de datos externos, principio de mínimo privilegio, autenticación API opcional, cobertura de pruebas $\ge 80\%$, y análisis estático con Ruff S en CI.
- **Principio VI aclarado**: Se mantiene la prohibición de MLflow en dominio, aplicación y adaptadores de entrada, y se especifica la excepción limitada para tracing de MLflow opcional y desactivado por defecto en `src/adapters/outbound/observability.py`.
- **Flujo SDD y Directrices**: Se actualiza el ciclo de vida para la Semana 5 (`specs/007-security-hardening-gates`) exigiendo el cumplimiento de la gobernanza causal previa a la implementación.

---

### Suggested Commit Message
```bash
docs: amend constitution to v1.3.0 (incorporate ADR007 security hardening and MLflow tracing exception)
```

---

## Next Actions (Intentos diferidos)
Los siguientes pasos no de gobernanza requeridos por el usuario deben ejecutarse siguiendo estrictamente la gobernanza causal (`roadmap007` → `ADR007` → `constitución` → `specify` → `clarify` → `plan` → `tasks` → `analyze` → `implement`):

1. **Lectura de evidencias y guías**:
   - Leer `evidencia/semana5/00_inicio.md` y `requisitos_guia.md`.
2. **Especificación de Feature (`specs/007-security-hardening-gates`)**:
   - Ejecutar `/speckit.specify` (o el flujo de especificación correspondiente) para definir la feature `specs/007-security-hardening-gates`.
3. **Fases de clarificación, planificación y tareas**:
   - Continuar con `/speckit.clarify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.analyze` y posteriormente `/speckit.implement` (sin modificar código ni ejecutar pruebas/contenedores antes de llegar a la fase de implementación).