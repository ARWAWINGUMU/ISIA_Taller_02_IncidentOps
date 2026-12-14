# ADR-004: Persistencia dual y runtime en contenedores

- **Estado**: Propuesto para revisión académica
- **Fecha**: 2026-12-13
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Parcialmente la restricción de SQLite sin dependencias externas atribuida a ADR-001 en la guía; ese ADR no está presente en los archivos heredados.

## 1. Contexto y Problema
Se requiere persistencia relacional dedicada en operación y una opción ligera para desarrollo, sin acoplar el núcleo al motor.

## 2. Opciones Consideradas
1. **SQLite único**: despliegue sencillo y bajo costo; limita concurrencia y separación operacional.
2. **PostgreSQL en producción y SQLite local**: persistencia dedicada y pruebas locales rápidas; dos adaptadores requieren pruebas de paridad y operación de infraestructura.

## 3. Decisión Arquitectónica
Se propone persistencia dual sin ORM: PostgreSQL mediante psycopg y SQLite mediante biblioteca estándar; `DATABASE_URL` selecciona adaptador. Las marcas se guardan como texto ISO 8601 para paridad. El runtime usa contenedores API y PostgreSQL coordinados con Compose.

## 4. Consecuencias y Trade-offs
- **Positivas**: núcleo independiente del motor; desarrollo local liviano y base dedicada en despliegue.
- **Negativas**: mantenimiento y pruebas de dos adaptadores, migraciones de esquema y credenciales operativas.
