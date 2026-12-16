# Revisión del ADR generado antes de implementar

Estudiante: Yeiner Arwawingumu Zapata Vallejo. Revisión automatizada de Codex,
2026-12-15; no se presenta como revisión humana personal del estudiante.

El ADR inicial de OpenCode se conserva en ADR007_borrador_opencode.md.
Se corrigieron errores verificables antes de especificar o implementar:

- El servidor MCP del proyecto está en src/adapters/inbound; el borrador lo
  ubicaba entre secundarios y dibujaba un cliente MCP que no existe en este flujo.
- La flecha del dominio hacia adaptadores invertía la dependencia hexagonal;
  se corrigió a adaptadores → aplicación/puertos → dominio.
- Comparar claves con compare_digest no es autenticación HMAC. No se atribuye
  autorización por tenant ni mitigación SSRF a controles que no existen.
- Se retiraron listas tácticas de límites HTTP del ADR atómico; se concretan
  en spec007. MLflow tracing queda encapsulado en observability opcional;
  evaluación y datasets siguen fuera de src, sin un ADR redundante de plataforma.

La estrategia permanece aceptada para implementar por la autorización de la
tarea, sin afirmar ratificación académica ni protección universal por regex/XML.
