Se ha completado con éxito la etapa de diseño y documentación arquitectónica para la Semana 5.

### Entregable Creado:
- **`docs/adr/007-estrategia-seguridad-y-guardrails-en-adaptadores.md`**: Documento de Decisión Arquitectónica (ADR-007) redactado según la plantilla MADR (`docs/adr/000-template.md`), estructurado con:
  - **Contexto y Problema**: Mitigación de inyección de prompts, RAG poisoning, IDOR y exposición de secretos en fronteras, preservando la pureza del dominio (`src/domain`).
  - **Opciones Consideradas (3 alternativas reales)**:
    1. Guardrails, sanitización y tracing en adaptadores con dominio puro (Elegida).
    2. Proxy guardia externo / Firewall de LLM dedicado (ej. Llama Guard / NeMo Guardrails).
    3. Validaciones y sanitización acopladas directamente en el núcleo de dominio (`src/domain`).
  - **Decisión Arquitectónica**: Controles en adaptadores primarios (validación de límites, autenticación HMAC API-Key, manejo de excepciones sin fuga de secretos) y secundarios (`agent_guardrails.py`, sanitización XML, observabilidad opcional MLflow en `observability.py`, MCP read-only por default), con diagrama estructural en Mermaid y dominio 100% puro.
  - **Consecuencias y Trade-offs**: Beneficios de aislamiento y seguridad frente a costos operativos de gestión en adaptadores.

El estado del ADR es **Aceptado**, manteniendo vigente ADR-006 para la plataforma de evaluación y sin inventar artefactos de CI o MLflow redundantes.