from datetime import datetime
from src.adapters.outbound.pgvector_semantic_store import PgVectorIncidentSemanticStore
from src.adapters.outbound.postgres_repository import PostgresIncidentRepository
from src.domain.models import Incident

class EmbeddingsFalsos:
    def embed_query(self, text, **kwargs):
        return [1.0] + [0.0] * 767

url = 'postgresql://incidentops:incidentops@db:5432/incidentops'
repo = PostgresIncidentRepository(url)
repo.save_incident(Incident('VECTOR-TEST', 'prueba', 'api', 'P2', 'OPEN', datetime(2026, 11, 9)))
store = PgVectorIncidentSemanticStore(url, EmbeddingsFalsos())
store.index('VECTOR-TEST', 'prueba')
assert store.search('prueba', only_open=False, limit=3, min_similarity=0.45)[0]['incident_id'] == 'VECTOR-TEST'
print('pgvector: inserción y consulta con embeddings falsos correctas')
