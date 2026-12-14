"""Clasificación determinista basada en señales de impacto y síntomas."""
import json
import unicodedata
from pathlib import Path
from src.domain.models import TriageResult

SAMPLE_DATA_PATH = Path(__file__).resolve().parents[2] / 'data' / 'sample_incidents.json'

def classify_incident_report(incident_id: str, raw_text: str) -> TriageResult:
    """Clasifica por indicios explícitos; desconocidos requieren revisión humana."""
    text = ''.join(c for c in unicodedata.normalize('NFKD', raw_text.lower()) if not unicodedata.combining(c))
    def has(*words):
        return any(w in text for w in words)
    security = has('company_id', 'otra organizacion', 'otra empresa', 'otros clientes', 'cross-tenant') and has('factura', 'visualiz', 'datos', 'acceso', 'reporte')
    if security:
        component, team, symptom, severity = 'auth-identity', 'Security-IAM', 'cross_tenant_exposure', 'P0'
    elif has('pago', 'cobro', 'tarjeta', 'pasarela'):
        component, team = 'payments-gateway', 'Backend-Core'
        symptom = 'gateway_502' if '502' in text else 'payment_failure'
        severity = 'P0' if has('502', 'ningun comercio', 'todas las transacciones', 'caida global') else 'P2'
    elif has('postgresql', 'postgres', 'pool de conexiones', 'base de datos'):
        component, team, symptom = 'database-cluster', 'Data-DBA', 'connection_saturation'
        severity = 'P1' if has('timeout', 'satur', '94%', 'agotad') else 'P2'
    elif has('certificado', 'tls'):
        component, team, symptom = 'infra-certificates', 'Platform-SRE', 'certificate_expiry'
        severity = 'P3' if has('staging', 'programad', 'vencera') else 'P1'
    elif has('cuenta', 'ingresar', 'autenticacion', 'inicio de sesion'):
        component, team, symptom = 'auth-identity', 'Security-IAM', 'account_access'
        severity = 'P0' if has('todos los usuarios', 'nadie puede', 'caida global') else 'P2'
    elif has('boton', 'color', 'estilo'):
        component, team, symptom, severity = 'frontend-ui', 'Backend-Core', 'visual_change', 'P3'
    else:
        component, team = 'reporting-api', 'Backend-Core'
        if has('excel', 'exportacion', 'exportar'):
            symptom, severity = 'export_latency', 'P2'
        elif has('lenta', 'lento', 'tarda', 'segundos', 'latencia'):
            symptom, severity = 'large_dataset_latency', 'P2'
        else:
            symptom, severity = 'unclassified', 'P3'
    return TriageResult(incident_id=incident_id, severity=severity, component=component,
        rationale=f'Señales de impacto y síntoma: {symptom}; revisar si el texto es ambiguo.',
        recommended_team=team, duplicate_group_key=f'{component}:{symptom}')

def _run_triage_audit() -> None:
    for item in json.loads(SAMPLE_DATA_PATH.read_text(encoding='utf-8')):
        result = classify_incident_report(item['id'], item['raw_text'])
        print(f'{result.incident_id} | {result.severity} | {result.component} | {result.recommended_team} | {result.duplicate_group_key}')

if __name__ == '__main__':
    _run_triage_audit()



