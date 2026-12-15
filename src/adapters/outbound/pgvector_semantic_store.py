"""Índice semántico PostgreSQL; nunca almacena credenciales."""
import psycopg
from pgvector.psycopg import register_vector
from pgvector import Vector


class PgVectorIncidentSemanticStore:
    def __init__(self, database_url, embeddings, dimensions=768):
        if dimensions != 768:
            raise ValueError('Dimensión no soportada')
        self.conn = psycopg.connect(database_url, autocommit=True)
        self.conn.execute('CREATE EXTENSION IF NOT EXISTS vector')
        register_vector(self.conn)
        self.conn.execute('''CREATE TABLE IF NOT EXISTS incident_embeddings (
            incident_id TEXT PRIMARY KEY, raw_text TEXT NOT NULL, embedding vector(768) NOT NULL)''')
        self.embeddings = embeddings

    def index(self, incident_id, raw_text):
        vector = Vector(self.embeddings.embed_query(raw_text, output_dimensionality=768))
        self.conn.execute('INSERT INTO incident_embeddings (incident_id, raw_text, embedding) VALUES (%s, %s, %s) ON CONFLICT(incident_id) DO UPDATE SET raw_text=excluded.raw_text, embedding=excluded.embedding', (incident_id, raw_text, vector))

    def search(self, query, *, only_open=False, limit=3, min_similarity=0.45):
        vector = Vector(self.embeddings.embed_query(query, output_dimensionality=768))
        sql = '''SELECT e.incident_id, e.raw_text, i.component, i.status, i.recommended_team, i.duplicate_group_key, 1 - (e.embedding <=> %s) AS similarity
                 FROM incident_embeddings e JOIN incidents i ON i.incident_id=e.incident_id
                 WHERE 1 - (e.embedding <=> %s) >= %s'''
        params = [vector, vector, min_similarity]
        if only_open:
            sql += " AND i.status IN ('OPEN', 'IN_PROGRESS', 'ESCALATION_REQUIRED')"
        sql += ' ORDER BY e.embedding <=> %s LIMIT %s'
        params.extend([vector, limit])
        with self.conn.cursor() as cursor:
            cursor.execute(sql, params)
            names = [d.name for d in cursor.description]
            return [dict(zip(names, row)) for row in cursor.fetchall()]
