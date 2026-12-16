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

- **Adaptadores primarios (API REST, CLI y servidor MCP)**: concentran los controles del protocolo, validación de entradas, autenticación opcional de la API, errores públicos seguros y autorización de escritura MCP con mínimo privilegio. Comparar claves en tiempo constante no convierte el esquema API-key en autenticación HMAC. Las capacidades y límites operativos se concretan en la feature 007.
- **Adaptadores secundarios (agentes, LLM y RAG)**: alojan el saneamiento y delimitación de contenido no confiable, validación de salida y protección determinista de invariantes críticos. El tracing opcional queda encapsulado exclusivamente en `src/adapters/outbound/observability.py`, desactivado por defecto; el resto del núcleo no importa MLflow. Los evaluadores siguen en `evals/` conforme a ADR-006.
- **Alcance y límite**: estos controles endurecen la interpretación de reportes sobre riesgos multi-tenant; no implementan autorización por tenant de un servicio externo de facturas ni garantizan inmunidad universal frente a prompt injection. Se combinan controles y pruebas adversariales con revisión humana.

```mermaid
flowchart TD
    subgraph Primary [Adaptadores primarios]
        API["FastAPI, CLI y servidor MCP"] --> CoreApp
    end

    subgraph DomainLayer [Núcleo - Dominio y Casos de Uso]
        CoreApp["Aplicación y puertos"] --> Domain["Dominio puro"]
    end

    subgraph Secondary [Adaptadores Secundarios]
        Outbound["Agentes, LLM y RAG"] --> CoreApp
        Outbound --> Guardrails["Guardrails de datos y salidas"]
        Outbound -.-> Observability["Tracing opcional encapsulado"]
    end
```

## 4. Consecuencias y Trade-offs
- **Positivas**:
  - Dominio y casos de uso 100% limpios y testeables sin acoplamiento a frameworks de seguridad o telemetría.
  - Defensa en profundidad frente a inyección directa, envenenamiento del contexto y escritura MCP no autorizada, dentro del alcance de las pruebas. No se afirma protección SSRF ni controles de tenant que la aplicación no implementa.
  - Trazabilidad y observabilidad opcionales configurables sin alterar contratos operativos.
- **Negativas**:
  - Responsabilidad explícita en los adaptadores para asegurar la correcta serialización, sanitización y control de límites antes de alcanzar el dominio.
  - Necesidad de disciplina rigurosa en pruebas negativas (`test_week5_security_edd.py`, etc.) para verificar la robustez de las fronteras.
