# Propuesta de Plan y ADR-007 (Modo Plan - Solo Lectura)

## 1. Gobernanza Causal y Roadmap (Hito 007)
Orden causal antes de implementar:
1. `roadmap007`: Definición del alcance en `specs/007-security-hardening-gates`.
2. `ADR007`: Creación del ADR atómico MADR en `docs/adr/007-estrategia-seguridad-y-guardrails-en-adaptadores.md`.
3. `constitución`: Validación de pureza del dominio y excepción controlada de tracing opcional.
4. `specify` → `clarify` → `plan` → `tasks` → `analyze` → `implement`.

---

## 2. Propuesta de ADR-007 (MADR)

```markdown
# ADR-007: Estrategia de seguridad, guardrails en adaptadores y observabilidad opcional

- **Estado**: Propuesto
- **Fecha**: 2026-12-15
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Ninguno (extiende la estrategia de seguridad de V1–V4 sobre adaptadores sin alterar el dominio puro).

## 1. Contexto y Problema
El sistema IncidentOps requiere endurecer la seguridad frente a vulnerabilidades OWASP Top 10 para LLMs (inyección de prompts, fugas multi-tenant IDOR, envenenamiento de RAG/antecedentes, ataques de denegación/degradación) y flujos V1–V4 (sanitización de texto, XML no confiable, control de modo lectura en MCP, autenticación API con HMAC y validación de payloads). Se debe decidir dónde ubicar los guardrails de seguridad y cómo gestionar la observabilidad/tracing sin violar la arquitectura hexagonal ni acoplar lógica de IA o MLflow al núcleo de dominio y aplicación.

## 2. Opciones Consideradas
1. **Validaciones de prompts acopladas al dominio**:
   - *Ventajas*: Las reglas de seguridad se aplican directamente en las entidades o servicios de dominio.
   - *Desventajas*: Viola la Arquitectura Hexagonal al acoplar el dominio a detalles de formato de prompts, heurísticas de sanitización de LLMs y librerías externas de seguridad, haciendo el dominio frágil e impuro.
2. **Proxy guardia externo (ej. Llama Guard / servicio intermediario)**:
   - *Ventajas*: Desacopla la lógica de moderación en un servicio de red dedicado.
   - *Desventajas*: Introduce latencia de red adicional, costos operativos de un servicio satélite, complejidad de despliegue en contenedores locales académicos y dependencia de red para cada inferencia.
3. **Guardrails en adaptadores (Primarios/Secundarios/Agénticos)**:
   - *Ventajas*: Mantiene el dominio (`src/domain`) y la aplicación (`src/application`) 100% puros y agnósticos de detalles de LLM o transporte. Ubica la inspección de texto, sanitización XML, control de IDOR y guardrails agénticos en `src/adapters/outbound/agent_guardrails.py` y adaptadores de entrada/salida. Permite tracing opcional y aislado exclusivamente en el adaptador secundario `observability.py`.
   - *Desventajas*: Requiere disciplina en la implementación de puertos e interfaces para canalizar los datos desinfectados hacia los casos de uso.

## 3. Decisión Arquitectónica
Se adopta la opción 3: **Guardrails en adaptadores**. 
- Se implementan `agent_guardrails.py` y `observability.py` en `src/adapters/outbound/`.
- El dominio e infraestructura de casos de uso permanecen puros.
- Se establece una **excepción estructural única** para tracing opcional exclusivamente en el adaptador secundario `observability.py` (configurando MLflow tracing antes de instanciar agentes bajo `MLFLOW_TRACING_ENABLED=true`), manteniendo los experimentos `evals/` estrictamente fuera de `src/` y manteniendo la prohibición absoluta de MLflow en dominio, aplicación y adaptadores de entrada.

## 4. Consecuencias y Trade-offs
- **Positivas**: 
  - Dominio puro y mantenible.
  - Aislamiento robusto de vulnerabilidades V1–V4 en la frontera.
  - Trazabilidad y observabilidad opcionales y desacopladas.
- **Negativas**: 
  - Mayor responsabilidad en la capa de adaptadores para asegurar que ningún dato no sanitizado llegue al dominio.
```

---

## 3. Plan de Especificación y Verificación (EDD)
1. **Fase RED**: Captura de fallos en pruebas negativas (`test_week5_security_edd.py`, `test_week5_quality_coverage.py`, `test_week5_spec_007.py`) usando código vulnerable o ausente.
2. **Fase GREEN**: Implementación de `agent_guardrails.py`, `observability.py`, endurecimiento V2 (LangGraphDuplicateDetector) y V3 (MCP solo lectura por defecto, opt-out explícito), seguridad V4 (validación de payload, API key con `hmac.compare_digest`, sanitización Ruff S608).
3. **Verificación de Calidad**:
   - Ruff lint (`ruff check src/`) limpio (incluyendo reglas `--select S`).
   - Cobertura pytest >= 80% (`--cov=src/domain --cov=src/application --cov-report=term-missing --cov-fail-under=80`).
   - Al menos 10 pruebas negativas reales V1–V4.
   - Validación de Docker Compose (`docker compose config -q`).