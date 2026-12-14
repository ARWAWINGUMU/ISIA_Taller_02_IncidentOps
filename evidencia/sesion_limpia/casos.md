# Casos propuestos

Fechas de 2026, zona local fija; estado OPEN salvo indicación. Resultados: minutos, incumplimiento, escalamiento.

| Severidad | Inicio | Fin/referencia | Resultado |
|---|---|---|---|
| P2 | viernes 06-11 18:30 | lunes 09-11 08:30 | 30, no, no |
| P2 | sábado 07-11 12:00 | lunes 09-11 08:30 | 30, no, no |
| P0 | 09-11 08:00 | 09-11 08:45 | 45, no, sí |
| P0 | 09-11 08:00 | 09-11 09:00 | 60, no, sí |
| P0 | 09-11 08:00 | 09-11 09:01 | 61, sí, sí |
| P0 resuelto | 09-11 08:00 | cierre 09-11 09:01 | 61, sí, no |
| P2 | viernes 06-11 17:59:30 | lunes 09-11 08:00:30 | 1, no, no |
| P2 | 09-11 09:00 | 09-11 08:00 | ValueError |
| P2 | 09-11 08:00 sin zona | 09-11 09:00 UTC | ValueError |

La intersección diaria evita contar noches y fines de semana; sumar segundos antes de dividir conserva fracciones distribuidas. La propuesta usa minutos completos para decidir incumplimiento siguiendo el código contextual; 60 minutos y 1 segundo produce 60 y no incumple bajo esa interpretación, que debe contrastarse con el requisito literal de superar el límite.
