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
