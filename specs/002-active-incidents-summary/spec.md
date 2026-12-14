# Especificación 002: resumen de incidentes activos

Operaciones necesita ver los incidentes OPEN e IN_PROGRESS, sus SLA y un filtro opcional por componente desde web y terminal.

- Given incidentes abiertos y resueltos, When se solicita el resumen, Then solo se cuentan y muestran abiertos y en curso.
- Given incidentes de varios componentes, When se filtra por uno, Then solo aparecen los correspondientes.
- Given ninguna coincidencia, When se solicita el resumen, Then se devuelve total_active=0, breached_count=0 e incidents=[].
- Given la misma referencia y datos, When se consulta desde CLI, Then el resultado es equivalente al de la API.

La referencia temporal es opcional; por defecto se utiliza el instante actual. La ruta es GET /api/v1/incidents/summary y el comando es summary.
