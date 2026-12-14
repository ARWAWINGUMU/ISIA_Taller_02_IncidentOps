# Feature 003: ciclo de vida y SLA

Operaciones necesita registrar reportes, reconocer incidentes equivalentes abiertos y consultar su SLA.

1. Given un reporte válido sin equivalente abierto, When se registra, Then se devuelve 201, is_duplicate=false y duplicate_of=[].
2. Given un equivalente abierto, When se registra otro, Then se devuelve 201 con su ID en duplicate_of; se ignoran resueltos y el propio ID.
3. Given un P2 creado el viernes 2026-11-06 17:00, When se consulta el lunes 2026-11-09 09:00, Then transcurren 120 de 480 minutos y quedan 360, sin incumplimiento ni escalamiento.
4. Given un ID inexistente o una referencia anterior a creación, When se consulta, Then se devuelve 404 o 422 respectivamente.
5. Given los mismos datos y una base persistente configurada, When se usan create y sla por CLI, Then se obtiene el mismo resultado que por API.

Título y texto son obligatorios; ID y creación son opcionales. La clave determina equivalencia entre estados OPEN, IN_PROGRESS y ESCALATION_REQUIRED.
