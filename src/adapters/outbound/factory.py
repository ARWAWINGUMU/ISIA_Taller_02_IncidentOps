import os
from src.adapters.outbound.sqlite_repository import SQLiteIncidentRepository


def create_repository(database_url=None):
    url = database_url or os.getenv('DATABASE_URL') or 'sqlite:///:memory:'
    if url.startswith(('postgresql://', 'postgres://')):
        from src.adapters.outbound.postgres_repository import PostgresIncidentRepository
        return PostgresIncidentRepository(url)
    if url.startswith('sqlite:///'):
        return SQLiteIncidentRepository(url[len('sqlite:///'):])
    raise ValueError('DATABASE_URL no soportada')


def create_incident_service(database_url=None):
    from src.adapters.outbound.observability import configure_mlflow_tracing
    configure_mlflow_tracing()
    from src.adapters.outbound.langgraph_triage_agent import LangGraphTriageAgent, RuleBasedTriageClassifier
    from src.application.services import IncidentService
    repo = create_repository(database_url)
    classifier = RuleBasedTriageClassifier()
    store = None
    duplicate_detector = None
    key = os.getenv('GEMINI_API_KEY')
    url = database_url or os.getenv('DATABASE_URL') or 'sqlite:///:memory:'
    if key:
        try:
            import truststore
            truststore.inject_into_ssl()
            from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
            if url.startswith(('postgresql://', 'postgres://')):
                try:
                    from src.adapters.outbound.pgvector_semantic_store import PgVectorIncidentSemanticStore
                    embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv('GEMINI_EMBEDDING_MODEL', 'gemini-embedding-001'), google_api_key=key)
                    store = PgVectorIncidentSemanticStore(url, embeddings)
                except Exception:
                    store = None
            model = ChatGoogleGenerativeAI(model=os.getenv('GEMINI_MODEL', 'gemini-2.5-flash'), google_api_key=key, timeout=15, max_retries=0)
            classifier = LangGraphTriageAgent(store, model)
            if store is not None:
                from src.adapters.outbound.langgraph_duplicate_detector import LangGraphDuplicateDetector
                duplicate_detector = LangGraphDuplicateDetector(store, model)
        except Exception:
            classifier = RuleBasedTriageClassifier()
    return IncidentService(repo, classifier, store, duplicate_detector)
