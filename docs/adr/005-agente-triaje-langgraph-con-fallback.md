# ADR-005: Clasificador agéntico con respaldo determinista

- **Estado**: Propuesto para revisión académica
- **Fecha**: 2026-12-13
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Parcialmente la exclusividad del triaje por reglas de la constitución y ADR-003; las reglas se mantienen como respaldo.

## 1. Contexto y Problema
Las reglas léxicas pueden fallar frente a paráfrasis, señales aisladas de urgencia y reportes de fuga de datos. Se necesita recuperar antecedentes y conservar disponibilidad cuando la IA o sus credenciales no estén disponibles.

## 2. Opciones Consideradas
1. **IA acoplada al dominio**: menos intermediación; acopla reglas de negocio a proveedor, red y librerías externas.
2. **Puerto de clasificación y adaptador agéntico con respaldo por reglas**: dominio puro, proveedor reemplazable y operación degradada; requiere coordinar dos estrategias y verificar consistencia.

## 3. Decisión Arquitectónica
Se propone un puerto de clasificación en aplicación, un adaptador LangGraph que consulta el puerto semántico y un clasificador determinista de respaldo. Los adaptadores primarios comparten el mismo servicio.

```mermaid
flowchart LR
    API[REST CLI MCP] --> APP[Aplicación y puertos]
    AGENT[Adaptador agéntico] --> APP
    STORE[Almacén semántico] --> APP
    APP --> DOMAIN[Dominio determinista]
    AGENT --> DOMAIN
```

## 4. Consecuencias y Trade-offs
- **Positivas**: núcleo independiente, resiliencia y recuperación de contexto histórico.
- **Negativas**: latencia y costo de proveedores, mantenimiento de índices y pruebas de dos estrategias; una recuperación similar no garantiza equivalencia.
