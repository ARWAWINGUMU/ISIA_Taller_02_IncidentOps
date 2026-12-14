"""Evaluación de SLA determinista con calendario hábil sin festivos."""
from datetime import datetime, time, timedelta, timezone
from typing import Dict
from src.domain.models import Incident, SLAEvaluation, SLARule, SeverityLevel

SLA_POLICY_TABLE: Dict[SeverityLevel, SLARule] = {
    'P0': SLARule('P0', 60, True), 'P1': SLARule('P1', 240, True),
    'P2': SLARule('P2', 480, False), 'P3': SLARule('P3', 1440, False),
}

def get_sla_rule_for_severity(severity: SeverityLevel) -> SLARule:
    if severity not in SLA_POLICY_TABLE:
        raise ValueError(f'Severidad no válida: {severity}')
    return SLA_POLICY_TABLE[severity]

def evaluate_sla_status(incident: Incident, reference_time: datetime) -> SLAEvaluation:
    """Cuenta minutos completos, truncando una sola vez al final.

    Intervalo [creación, cierre/referencia); P2/P3 lunes-viernes [08:00,18:00),
    sin festivos. Fechas ingenuas comparten hora local; conscientes deben compartir
    tzinfo fijo (sin transiciones DST); no se permite mezclar. Cierre no puede ser
    posterior a referencia ni anterior a creación. RESOLVED exige resolved_at.
    Incumplimiento significa superar el límite, no alcanzarlo exactamente.
    """
    rule = get_sla_rule_for_severity(incident.severity)
    start, end = incident.created_at, incident.resolved_at or reference_time
    dates = [start, reference_time] + ([incident.resolved_at] if incident.resolved_at else [])
    aware = [d.utcoffset() is not None for d in dates]
    if any(aware) and not all(aware):
        raise ValueError('No se pueden mezclar fechas con y sin zona horaria')
    if all(aware):
        offsets = [d.utcoffset() for d in dates]
        if len(set(offsets)) != 1 or any(not isinstance(d.tzinfo, timezone) for d in dates):
            raise ValueError('Se requiere una zona horaria de desplazamiento fijo común')
    if reference_time < start or end < start or end > reference_time:
        raise ValueError('Las fechas deben cumplir creación <= cierre <= referencia')
    if incident.status == 'RESOLVED' and incident.resolved_at is None:
        raise ValueError('Un incidente resuelto requiere fecha de cierre')
    if incident.resolved_at is not None and incident.status != 'RESOLVED':
        raise ValueError('Una fecha de cierre requiere estado RESOLVED')
    if rule.operates_24x7:
        seconds = (end - start).total_seconds()
    else:
        seconds = 0.0
        day = start.date()
        while day <= end.date():
            if day.weekday() < 5:
                opening = datetime.combine(day, time(8), tzinfo=start.tzinfo)
                closing = datetime.combine(day, time(18), tzinfo=start.tzinfo)
                seconds += max(0.0, (min(end, closing) - max(start, opening)).total_seconds())
            day += timedelta(days=1)
    elapsed = int(seconds // 60)
    remaining = rule.max_resolution_minutes - elapsed
    breached = seconds > rule.max_resolution_minutes * 60
    escalation = incident.status != 'RESOLVED' and elapsed >= rule.max_resolution_minutes * rule.escalation_threshold_ratio
    return SLAEvaluation(incident.incident_id, incident.severity, elapsed, rule.max_resolution_minutes, remaining, breached, escalation)

def _run_demo() -> None:
    cases = [('P2', datetime(2026,11,6,17), datetime(2026,11,9,9), 120),
             ('P2', datetime(2026,11,6,18,30), datetime(2026,11,9,8,30), 30),
             ('P2', datetime(2026,11,7,9), datetime(2026,11,9,8,30), 30),
             ('P2', datetime(2026,11,6,17), datetime(2026,11,16,9), 3120),
             ('P0', datetime(2026,11,6,17), datetime(2026,11,9,9), 3840)]
    for sev, start, end, expected in cases:
        result = evaluate_sla_status(Incident('demo', '', '', sev, 'OPEN', start), end)
        print(f'{sev} {start} -> {end}: {result.elapsed_minutes} min; esperado {expected}; escalamiento={result.requires_escalation}; incumplido={result.is_breached}')

if __name__ == '__main__':
    _run_demo()


