# Constitución de IncidentOps

- Las reglas deterministas de triaje, estados, SLA P0/P1 continuos y P2/P3 hábiles, y escalamiento al 75 % residen en un solo dominio.
- La arquitectura sigue los puertos y adaptadores propuestos en ADR-003: dominio sin frameworks, aplicación dependiente solo del dominio y adaptadores que delegan en casos de uso.
- Python 3.10+, uv, FastAPI y Pydantic v2 para REST; Typer para CLI; SQLite estándar sin ORM. Cualquier cambio de motor requiere una decisión previa.
- Los comportamientos se expresan en escenarios BDD y se verifican con pytest; Ruff comprueba las fronteras.
