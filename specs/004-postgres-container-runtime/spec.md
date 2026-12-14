# Feature 004: persistencia y salud

- Given SQLite disponible, When se consulta GET /health o CLI health, Then SELECT 1 devuelve status=ok y database=connected.
- Given fallo del repositorio, When se consulta /health, Then responde 503 con status=error y database=unavailable.
- Given DATABASE_URL PostgreSQL o SQLite, When arranca el servicio, Then se selecciona el adaptador correspondiente; por defecto SQLite en memoria.
- Given Compose configurado, When se inicia, Then PostgreSQL y API usan dos servicios con volumen y chequeos de salud.

RNF: consultas parametrizadas, sin ORM, trazabilidad de fechas y pruebas locales sin requerir Docker.
