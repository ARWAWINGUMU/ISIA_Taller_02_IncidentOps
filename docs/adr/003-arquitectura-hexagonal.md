# ADR-003: Arquitectura hexagonal

- **Estado**: Propuesto para revisión académica
- **Fecha**: 2026-11-24
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Ninguno

## 1. Contexto y Problema
IncidentOps necesita compartir reglas entre interfaces y permitir evolución de persistencia sin acoplar el negocio a los mecanismos de entrada o almacenamiento.

## 2. Opciones Consideradas
1. **Capas tradicionales acopladas a API y SQLite**: menos abstracciones y despliegue sencillo; intercambio de interfaces o motor implica cambios transversales.
2. **Puertos y adaptadores**: núcleo independiente y adaptadores intercambiables; mayor número de interfaces y necesidad de controlar dependencias.

## 3. Decisión Arquitectónica
Se propone separar dominio, aplicación y adaptadores. Los puertos de aplicación describen la persistencia; REST y CLI usan los mismos casos de uso. Las dependencias apuntan hacia el núcleo.

```mermaid
flowchart LR
    REST[REST] --> APP[Aplicación y puertos]
    CLI[CLI] --> APP
    DB[Adaptador de persistencia] --> APP
    APP --> DOM[Dominio]
```

## 4. Consecuencias y Trade-offs
- **Positivas**: reglas compartidas, pruebas aisladas y posibilidad de incorporar adaptadores.
- **Negativas / Trade-offs**: más componentes y disciplina de fronteras; no elimina el costo de integrar motores.
