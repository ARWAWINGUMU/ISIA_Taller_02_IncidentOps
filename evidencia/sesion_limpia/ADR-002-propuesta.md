# ADR-002: Cálculo del SLA en horario hábil

- **Estado**: Propuesto
- **Fecha**: 2026-11-17
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Componentes Afectados**: `src/sla_calculator.py`

## 1. Contexto y Problema
P0 y P1 cuentan tiempo continuo; P2 y P3 cuentan solo de lunes a viernes de 08:00 a 18:00. Se mantienen las firmas públicas y las reglas conocidas. Los tiempos deben compartir una misma referencia horaria local, sin festivos ni cambios de horario; se rechazan fechas sin orden o mezclas de marcas con y sin zona horaria.

## 2. Opciones Consideradas
1. **A — Tiempo continuo para todas las prioridades**: simple; incorrecto fuera de jornada.
2. **B — Iterar minuto a minuto**: fácil de entender; coste proporcional a minutos.
3. **C — Intersección diaria**: O(D), precisión de segundos; requiere gestionar límites diarios.

## 3. Decisión Arquitectónica
Elegir C. Intersectar cada día hábil con el intervalo y sumar segundos antes de truncar una vez. El límite exacto no incumple. Escalar desde 75 % inclusive mientras el incidente siga abierto, incluso después de incumplir.

```mermaid
flowchart TD
    A[Incidente y referencia] --> B[Validar fechas]
    B --> C{Regla continua}
    C -- Sí --> D[Calcular duración continua]
    C -- No --> E[Sumar intersecciones diarias hábiles]
    D --> F[Truncar segundos a minutos]
    E --> F
    F --> G[Evaluar límite y escalamiento]
```

## 4. Consecuencias e Impacto
- **Positivas**: cálculo determinista, O(D), sin dependencias adicionales y sin pérdidas por truncamientos intermedios.
- **Negativas / Trade-offs**: no contempla festivos ni DST; las marcas con zona deben usar la misma zona fija.
- **Verificación**: casos de fines de semana, bordes, segundos, fechas inválidas y estado resuelto; comparar con una implementación de referencia.
