"""Propuesta independiente; supone una zona local fija y ausencia de festivos."""
from datetime import datetime, time, timedelta
from typing import Dict
from .models import Incident, SLAEvaluation, SLARule, SeverityLevel

SLA_POLICY_TABLE: Dict[SeverityLevel, SLARule] = {
    "P0": SLARule(severity="P0", max_resolution_minutes=60, operates_24x7=True),
    "P1": SLARule(severity="P1", max_resolution_minutes=240, operates_24x7=True),
    "P2": SLARule(severity="P2", max_resolution_minutes=480, operates_24x7=False),
    "P3": SLARule(severity="P3", max_resolution_minutes=1440, operates_24x7=False),
}

def get_sla_rule_for_severity(severity: SeverityLevel) -> SLARule:
    if severity not in SLA_POLICY_TABLE:
        raise ValueError(f"Severidad no válida: {severity}")
    return SLA_POLICY_TABLE[severity]

def _seconds(start: datetime, end: datetime, continuous: bool) -> float:
    if (start.utcoffset() is None) != (end.utcoffset() is None):
        raise ValueError("Las fechas deben compartir una referencia horaria")
    if start.tzinfo != end.tzinfo:
        raise ValueError("Las fechas deben compartir una zona horaria fija")
    if end < start:
        raise ValueError("El tiempo de referencia no puede ser anterior a la creación.")
    if continuous:
        return (end - start).total_seconds()
    total = 0.0
    day = start.date()
    while day <= end.date():
        if day.weekday() < 5:
            opening = datetime.combine(day, time(8), tzinfo=start.tzinfo)
            closing = datetime.combine(day, time(18), tzinfo=start.tzinfo)
            left, right = max(start, opening), min(end, closing)
            if right > left:
                total += (right - left).total_seconds()
        day += timedelta(days=1)
    return total

def evaluate_sla_status(incident: Incident, reference_time: datetime) -> SLAEvaluation:
    rule = get_sla_rule_for_severity(incident.severity)
    end = incident.resolved_at or reference_time
    elapsed = int(_seconds(incident.created_at, end, rule.operates_24x7) // 60)
    return SLAEvaluation(
        incident_id=incident.incident_id, severity=incident.severity,
        elapsed_minutes=elapsed, allowed_minutes=rule.max_resolution_minutes,
        remaining_minutes=rule.max_resolution_minutes - elapsed,
        is_breached=elapsed > rule.max_resolution_minutes,
        requires_escalation=(incident.status != "RESOLVED" and
                             elapsed >= rule.max_resolution_minutes * rule.escalation_threshold_ratio),
    )
