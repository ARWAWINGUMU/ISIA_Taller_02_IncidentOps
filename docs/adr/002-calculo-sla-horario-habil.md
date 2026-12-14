# ADR-002: Cálculo de SLA en horario hábil

- **Estado**: Propuesto
- **Fecha**: 2026-11-17
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo; preparado con apoyo de Codex; pendiente de revisión académica
- **Componentes afectados**: `src/sla_calculator.py`, `src/models.py`

## 1. Contexto y problema
P2/P3 contabilizaban fines de semana y noches; el escalamiento desaparecía tras incumplir. Se exige cálculo reproducible, biblioteca estándar y firma pública estable.

## 2. Opciones consideradas
1. **Diferencia continua**: O(1) y simple, pero incorrecta para horario hábil.
2. **Iteración por minuto**: explícita, pero O(minutos) y costosa en intervalos largos.
3. **Intersección por día**: O(D), legible y correcta para ventanas parciales; requiere política explícita de calendario.

## 3. Decisión arquitectónica
Se propone la opción 3 para P2/P3 y tiempo continuo para P0/P1. Se suman segundos y se truncan a minutos completos una sola vez. El límite exacto no es incumplimiento; se compara la duración en segundos para detectar cualquier exceso aunque los minutos informados se trunquen; se escala a partir del 75% inclusive mientras el incidente esté abierto. Los intervalos son semiabiertos, sin festivos. Las fechas ingenuas comparten hora local; las conscientes requieren desplazamiento fijo común. Se rechazan fechas inconsistentes y estado de cierre contradictorio.

```mermaid
flowchart TD
    A[Validar fechas y estado] --> B{Política 24 por 7}
    B -- Sí --> C[Restar tiempos]
    B -- No --> D[Sumar intersecciones diarias hábiles]
    C --> E[Truncar a minutos completos]
    D --> E
    E --> F[Comparar con límite y 75 por ciento]
    F --> G{No resuelto y umbral alcanzado}
    G -- Sí --> H[Escalar incluso tras incumplimiento]
    G -- No --> I[Sin escalamiento]
```

## 4. Consecuencias e impacto
- **Positivas**: determinismo, O(D), sin dependencia externa y sin escalar cierres.
- **Negativas / Trade-offs**: festivos y cambios de horario de verano quedan fuera; textos de triaje ambiguos requieren revisión humana.
- **Verificación**: pruebas automáticas con fines de semana, ventanas parciales, umbral, vencimiento y cierre; demostración con valores explícitos.

