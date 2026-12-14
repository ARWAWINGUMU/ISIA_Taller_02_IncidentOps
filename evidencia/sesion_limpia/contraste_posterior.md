# Contraste posterior de la sesión limpia

Fecha: 2026-11-17. La propuesta fue guardada antes de consultar la implementación existente.

- Acuerdos: P0/P1 continuos; P2/P3 por intersección de jornadas, O(D); acumulación de segundos; escalamiento inclusivo desde 75 % y posterior al incumplimiento para incidentes abiertos; sin festivos ni DST.
- Diferencias: la implementación existente valida coherencia entre creación, cierre y referencia, estado de cierre y zona de desplazamiento fijo de manera más estricta que la propuesta independiente. La propuesta no cubre todas esas validaciones y no debe sustituir directamente al código.
- Defecto comprobado: ambas comparaban minutos truncados para incumplimiento. Con P0, inicio 08:00 y referencia 09:00:01, se obtenían 60 minutos y falso incumplimiento pese a superar el límite. Se corrigió la implementación para comparar segundos y se conserva el reporte de minutos truncados. La propuesta se conserva sin alterar.
- Verificación posterior: `python -m unittest discover -s tests -v` mediante el intérprete del entorno del proyecto: 5 pruebas, todas aprobadas, incluida la regresión de 60 minutos y un segundo. No se hicieron nuevas mediciones de tokens.
