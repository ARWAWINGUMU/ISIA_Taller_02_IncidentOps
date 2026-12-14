# Exploración previa a la implementación

Solicitud aplicada en esta sesión: analizar sin código las alternativas para P2/P3 (lunes a viernes 08:00–18:00), P0/P1 24/7, casos borde y escalamiento; comparar costo y límites y destilar una decisión.

- Restar calendario es O(1), pero cobra noches y fines de semana; se descarta para P2/P3.
- Iterar minuto a minuto es simple pero O(minutos); se descarta por costo.
- Intersectar cada día con la ventana hábil cuesta O(D) y permite verificar extremos.
- Viernes 18:30 a lunes 08:30 = 30 minutos; sábado a lunes 08:30 = 30.
- Varios fines de semana no suman; creación y evaluación fuera de ventana pueden sumar cero.
- P0/P1 usan diferencia continua; truncar solo al final evita perder fracciones por día.
- A 75% se escala; tras vencer se sigue escalando mientras no esté resuelto.
- En el vencimiento exacto quedan cero minutos y aún no se ha excedido el límite.
- Las fechas deben ser coherentes; zonas conscientes se normalizan a una misma zona local fija.

No hubo consulta independiente ni chat limpio: esta exploración ocurrió en la sesión Codex que implementó la solución. No es evidencia de Self-Consistency.
