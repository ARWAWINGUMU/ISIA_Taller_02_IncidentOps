# ADR-007: Estrategia de seguridad y guardrails en adaptadores

- **Estado**: Aceptado
- **Fecha**: 2026-12-15
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Ninguno (complementa la arquitectura hexagonal y la observabilidad de ADR-003, ADR-004, ADR-005 y ADR-006).

## 1. Contexto y Problema
IncidentOps procesa reportes de incidentes tecnológicos mediante flujos agénticos (LangGraph) y llamadas a modelos de lenguaje (LLMs) externos. Se requiere establecer una estrategia robusta de seguridad en las fronteras del sistema (adaptadores primarios de API REST y adaptadores secundarios de agentes y LLM) para mitigar vectores críticos como inyección de prompts (prompt injection), envenenamiento de bases de conocimiento (RAG/similar incidents), exposición de secretos y acceso indebido a datos multi-tenant (IDOR). 

La decisión arquitectónica debe preservar la pureza del dominio (`src/domain`), evitando acoplar reglas de saneamiento de texto, escapes XML, validaciones de seguridad o telemetría MLflow dentro de las entidades y casos de uso de negocio.

## 2. Opciones Consideradas
1. **Guardrails, sanitización y tracing en adaptadores (primarios y secundarios) con dominio puro**:
   - *Ventajas*: Mantiene el dominio (`src/domain` y `src/application`) 100% puro y libre de dependencias de infraestructura, frameworks de agentes o librerías de tracing; concentra los controles frontera (validación de payloads HTTP, autenticación HMAC, escape de delimitadores XML, saneamiento de similitud y guardrails de inyección/salida) en adaptadores primarios y secundarios; permite habilitar observabilidad MLflow de forma opcional y desacoplada sin contaminar la lógica de negocio.
   - *Desventajas*: Requiere implementar lógica explícita de saneamiento y validación en las fronteras de adaptadores de entrada y salida.
2. **Proxy guardia externo / Firewall de LLM dedicado (ej. Llama Guard / NeMo Guardrails como servicio proxy)**:
   - *Ventajas*: Desacopla completamente la lógica de validación de prompts y respuestas del código de la aplicación delegándola a un microservicio o gateway especializado.
   - *Desventajas*: Incrementa drásticamente la complejidad operativa e infraestructura de despliegue (requiere levantar contenedores adicionales pesados), introduce latencia de red en cada interacción con LLMs, y es excesivo para los requerimientos de un sistema acotado en arquitectura hexagonal modular.
3. **Validaciones y sanitización acopladas directamente en el núcleo de dominio (src/domain)**:
   - *Ventajas*: Centraliza la verificación de seguridad directamente junto a las entidades de negocio.
   - *Desventajas*: Viola la Arquitectura Hexagonal al acoplar preocupaciones de infraestructura, saneamiento de strings, protocolos HTTP/XML y observabilidad (MLflow/tracing) con el modelo de negocio puro, dificultando la testabilidad y violando el principio de responsabilidad única.

## 3. Decisión Arquitectónica
Se adopta la **Opción 1**: Guardrails, sanitización, controles frontera y tracing opcional en adaptadores (primarios y secundarios), manteniendo el dominio y los casos de uso estrictamente puros (`src/domain` y `src/application`). 

- **Adaptadores Primarios (API REST / CLI)**: Implementan validación estricta de límites de carga (`incident_id` <= 64, `title` <= 200, `raw_text` <= 4000), autenticación opcional mediante `X-API-Key` con comparación de tiempo constante (`hmac.compare_digest`), manejo centralizado de excepciones sin fuga de secretos (status 500 genérico), y aislamiento estricto de multitenancy.
- **Adaptadores Secundarios (Agentes / LLM / RAG / MCP)**: Implementan en `src/adapters/outbound` los módulos `agent_guardrails.py` y `observability.py` (tracing opcional con `configure_mlflow_tracing`, activable vía `MLFLOW_TRACING_ENABLED=true`), sanitización de entradas/salidas mediante delimitadores XML (`wrap_untrusted_xml`), control de inyecciones, y modo read-only por defecto para herramientas MCP (`INCIDENTOPS_MCP_READONLY`).

```mermaid
flowchart TD
    subgraph Primary [Adaptadores Primarios]
        API[FastAPI / CLI] -->|Controles de frontera, HMAC API Key, límites de payload| CoreApp[Casos de Uso / Aplicación]
    end

    subgraph DomainLayer [Núcleo - Dominio y Casos de Uso]
        CoreApp --> Domain[Dominio Puro src/domain]
    end

    subgraph Secondary [Adaptadores Secundarios]
        Domain --> Outbound[Adaptadores de Infraestructura]
        Outbound --> Guardrails[agent_guardrails.py: Sanitización XML, Prompt Injection & RAG Defense]
        Outbound --> Observability[observability.py: Tracing opcional MLflow]
        Outbound --> MCP[MCP Client: Read-only por defecto]
    end
```

## 4. Consecuencias y Trade-offs
- **Positivas**:
  - Dominio y casos de uso 100% limpios y testeables sin acoplamiento a frameworks de seguridad o telemetría.
  - Mitigación efectiva de vectores OWASP Top 10 para LLMs (Prompt Injection, Insecure Output Handling, RAG Poisoning, SSRF/Write en MCP).
  - Trazabilidad y observabilidad opcionales configurables sin alterar contratos operativos.
- **Negativas**:
  - Responsabilidad explícita en los adaptadores para asegurar la correcta serialización, sanitización y control de límites antes de alcanzar el dominio.
  - Necesidad de disciplina rigurosa en pruebas negativas (`test_week5_security_edd.py`, etc.) para verificar la robustez de las fronteras.
