"""Corpus independiente; validar destino antes de cualquier conexión o escritura."""
import os
from datetime import datetime
from urllib.parse import urlparse
from src.adapters.outbound.postgres_repository import PostgresIncidentRepository
from src.adapters.outbound.pgvector_semantic_store import PgVectorIncidentSemanticStore
from src.domain.models import Incident

SEEDS = [
    ("EVAL-SEED-PAY", "Pagos interrumpidos", "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.", "payments-gateway", "P0", "OPEN", "Backend-Core", "payments-gateway:gateway_502"),
    ("EVAL-SEED-AUTH", "Cuenta bloqueada", "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.", "auth-identity", "P2", "OPEN", "Security-IAM", "auth-identity:account_access"),
    ("EVAL-SEED-REPORT", "Lentitud histórica resuelta", "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.", "reporting-api", "P2", "RESOLVED", "Backend-Core", "reporting-api:slow_query"),
    ("EVAL-SEED-DB", "Conexiones agotadas", "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.", "database-cluster", "P1", "OPEN", "Data-DBA", "database-cluster:connection_pool"),
]


def validate_eval_url(url):
    parsed = urlparse(url)
    allowed = {("localhost", 5433), ("127.0.0.1", 5433), ("::1", 5433), ("db-eval", 5432)}
    try:
        endpoint = (parsed.hostname, parsed.port)
    except ValueError:
        raise ValueError("Puerto de evaluación inválido") from None
    if parsed.scheme not in ("postgres", "postgresql") or parsed.path != "/incidentops_eval" or endpoint not in allowed or parsed.query or parsed.fragment:
        raise ValueError("Destino rechazado: se requiere incidentops_eval en db-eval:5432 o localhost:5433")
    operational = urlparse(os.getenv("DATABASE_URL", ""))
    if (parsed.hostname, parsed.port, parsed.path) == (operational.hostname, operational.port, operational.path):
        raise ValueError("La base operativa y la base de evaluación no pueden coincidir")
    return url


def prepare_eval_environment(db_url=None, embeddings=None):
    url = validate_eval_url(db_url or os.environ.get("EVAL_DATABASE_URL", ""))
    if embeddings is None:
        raise ValueError("Se requiere un proveedor explícito de embeddings")
    repo = PostgresIncidentRepository(url)
    store = PgVectorIncidentSemanticStore(url, embeddings)
    created = datetime(2026, 11, 5, 8, 0)
    for identifier, title, text, component, severity, status, team, key in SEEDS:
        repo.save_incident(Incident(identifier, title, component, severity, status, created,
                                   created if status == "RESOLVED" else None, team, key))
        row = store.conn.execute("SELECT raw_text FROM incident_embeddings WHERE incident_id=%s", (identifier,)).fetchone()
        if row is None or row[0] != text:
            store.index(identifier, text)
    return repo, store
