# Bitácora de Desarrollo Guiado por Especificaciones — Semana 2

**Estudiante**: Yeiner Arwawingumu Zapata Vallejo  
**Fecha**: 2026-12-13  
**Herramienta de preparación**: Codex. No hay evidencia de ejecución de OpenCode ni de modelos seleccionados en OpenCode.

## 1. Elicitación y auditoría

### 1.1 Feature 003
Se precisaron las ventanas hábiles, exclusión de incidentes resueltos y propios de la búsqueda de duplicados, y validación de referencias anteriores a la creación. Se prepararon spec, plan y tareas con Codex; no se ejecutaron `/speckit.clarify` ni `/speckit.analyze` y no se afirma que hayan sido ejecutados.

### 1.2 Feature 004
Se establecieron selección por URL, consulta real `SELECT 1`, respuesta de fallo y persistencia de datos de PostgreSQL en volumen. La primera verificación solo validó Compose; posteriormente, con el daemon activo, se construyeron ambos contenedores y se comprobó una conexión PostgreSQL real.

## 2. Comparación crítica

| Dimensión | Manual 001 | Artefactos 002–004 |
|---|---|---|
| Qué, cómo y tareas | Contrato en una especificación única. | Documentos separados y concisos. |
| Ambigüedades | Revisadas en la preparación. | Enumeradas en la guía y recogidas en los contratos; comandos Spec Kit no ejecutados. |
| Constitución | Revisión manual. | Pendiente auditoría automatizada con Spec Kit. |
| Verbosidad | Menos archivos, decisiones menos trazables. | Más trazabilidad, con costo de mantener coherencia entre archivos. |

Según [Birgitta Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html), spec-first prepara una especificación para la tarea, spec-anchored además la mantiene para evolución y spec-as-source edita la especificación como fuente principal. Esta entrega se aproxima a spec-first, con una limitación: parte de los artefactos se elaboró o completó después del código y no hay evidencia de una práctica de mantenimiento continuo; por tanto no se acredita spec-anchored. Los escenarios concretos y las pruebas reducen el riesgo de aprobar documentos extensos sin comprobarlos, aunque no sustituyen la revisión humana. La reflexión personal sobre OpenCode queda pendiente; no se atribuye una experiencia que no consta.

## 3. Commands, Agent Skills y arquitectura

Los comandos invocan flujos explícitos; las skills contienen instrucciones especializadas. El orden propuesto es ADR, constitución y luego hito, para justificar restricciones antes de aplicarlas. Los servicios comparten casos de uso entre interfaces y los puertos permiten sustituir persistencia. Las skills fueron redactadas con Codex; no se constató su carga por OpenCode ni uso de razonamiento extendido.

## 4. Verificación determinista

- `ruff check src/`: All checks passed! con reglas jerárquicas para dominio, aplicación y adaptadores de entrada.
- `pytest -q`: 16 passed, 17 subtests passed, una advertencia de deprecación de Starlette.
- `docker compose config -q`: código 0.
- `docker compose up --build -d`: API y PostgreSQL arrancaron; `/health` devolvió connected. Se creó un incidente P2 y su consulta devolvió 120 minutos; tras recrear la API el dato persistió.

Spec Kit se inicializó en una carpeta auxiliar con integración OpenCode y sus archivos oficiales se copiaron al proyecto, preservando la constitución. No se ejecutaron los comandos de OpenCode; queda pendiente la experiencia y reflexión personal del estudiante sobre ellos. Evidencia completa de la suite y comandos en evidencia/semana2/.



## Verificación posterior en PostgreSQL

Con Docker Desktop activo se ejecutó `docker compose -p incidentops-semana2 up --build -d`: `db` alcanzó estado saludable y `api` arrancó. `GET /health` devolvió `{"status":"ok","database":"connected"}`. Se registró `CHECK-W2-01` como P2 el viernes 2026-11-06 17:00; al consultarlo con referencia lunes 2026-11-09 09:00 se obtuvieron 120 minutos y 360 restantes. Tras recrear la API el registro seguía disponible. Se corrigieron fechas con desplazamiento fijo recibido por la API y la referencia por defecto de incidentes conscientes; sus pruebas locales pasan.

Las ejecuciones detalladas se conservan en `evidencia/semana2/`. Esta prueba cubre el flujo mencionado; no constituye una prueba exhaustiva de paridad entre motores ni acredita un uso de OpenCode que no ocurrió.

