# Constitución de IncidentOps

Dominio determinista independiente; aplicación con puertos; REST y CLI delegan a casos de uso. Persistencia intercambiable SQLite/PostgreSQL sin ORM mediante DATABASE_URL y psycopg, según ADR-004 propuesto. Los cambios se especifican en BDD y se verifican con pytest y Ruff. La presente constitución fue preparada manualmente con Codex; no se ejecutó /speckit.constitution.
