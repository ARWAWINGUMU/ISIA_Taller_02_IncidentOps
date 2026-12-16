"""La suite usa dobles y bases locales, incluso con claves en la terminal."""
import os


def pytest_configure(config):
    os.environ['MLFLOW_DISABLE_TELEMETRY'] = 'true'
    os.environ['MLFLOW_ENABLE_ASYNC_LOGGING'] = 'false'
    # Se aplica antes de importar los módulos de prueba y crear la API global.
    # Los scripts de integración en vivo se ejecutan fuera de pytest.
    os.environ.pop('GEMINI_API_KEY', None)
    os.environ.pop('GOOGLE_API_KEY', None)
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    os.environ['MLFLOW_TRACING_ENABLED'] = 'false'
    os.environ.pop('INCIDENTOPS_API_KEY', None)
    os.environ.pop('INCIDENTOPS_MCP_READONLY', None)
