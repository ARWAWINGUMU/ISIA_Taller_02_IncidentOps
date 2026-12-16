"""Tracing opcional en la frontera secundaria; nunca registra claves ni DSN."""
from contextlib import contextmanager
import logging
import os
import sys

_ready = False
_logger = logging.getLogger(__name__)


def configure_mlflow_tracing(tracking_uri=None, experiment_name="incidentops-runtime"):
    global _ready
    if os.getenv("MLFLOW_TRACING_ENABLED", "false").lower() != "true":
        _ready = False
        return False
    try:
        os.environ.setdefault("MLFLOW_HTTP_REQUEST_TIMEOUT", "5")
        os.environ.setdefault("MLFLOW_HTTP_REQUEST_MAX_RETRIES", "0")
        os.environ.setdefault("MLFLOW_DISABLE_TELEMETRY", "true")
        import mlflow
        mlflow.set_tracking_uri(tracking_uri or os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
        mlflow.set_experiment(experiment_name)
        _ready = True
        return True
    except Exception:
        _ready = False
        _logger.warning("Tracing no disponible; la operación mantiene su contrato sin telemetría")
        return False


def record_trace_attributes(attributes):
    if not _ready or os.getenv("MLFLOW_TRACING_ENABLED", "false").lower() != "true":
        return False
    try:
        import mlflow
        span = mlflow.get_current_active_span()
        if span is None:
            return False
        allowed = {k: v for k, v in attributes.items() if k.startswith(("agent.", "guardrail.", "triage.", "dedup."))}
        span.set_attributes(allowed)
        return True
    except Exception:
        return False


def _enter_span(name):
    if not _ready or os.getenv("MLFLOW_TRACING_ENABLED", "false").lower() != "true":
        return None, None
    try:
        import mlflow
        manager = mlflow.start_span(name=name, span_type="AGENT")
        return manager, manager.__enter__()
    except Exception:
        return None, None


def _exit_span(manager, error_info):
    if manager is None:
        return False
    try:
        manager.__exit__(*error_info)
        return True
    except Exception:
        _logger.debug("No se pudo cerrar el span; se conserva el resultado de negocio")
        return False


@contextmanager
def trace_agent(name):
    manager, span = _enter_span(name)
    try:
        yield span
    finally:
        _exit_span(manager, sys.exc_info())
