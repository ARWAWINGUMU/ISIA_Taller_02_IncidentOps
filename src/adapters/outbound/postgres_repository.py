import psycopg
from psycopg.rows import dict_row
from src.adapters.outbound.sqlite_repository import SQLiteIncidentRepository


class PostgresIncidentRepository:
    def __init__(self, url):
        self.conn = psycopg.connect(url, row_factory=dict_row)
        self.conn.execute('''CREATE TABLE IF NOT EXISTS incidents (incident_id TEXT PRIMARY KEY, title TEXT NOT NULL, component TEXT NOT NULL, severity TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL, resolved_at TEXT, recommended_team TEXT, duplicate_group_key TEXT)''')
        self.conn.execute('CREATE INDEX IF NOT EXISTS idx_incidents_dup_key ON incidents(duplicate_group_key,status)')
        self.conn.execute('CREATE INDEX IF NOT EXISTS idx_incidents_component_status ON incidents(component,status)')
        self.conn.commit()

    def save_incident(self, incident):
        self.conn.execute('''INSERT INTO incidents VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s) ON CONFLICT(incident_id) DO UPDATE SET title=excluded.title, component=excluded.component, severity=excluded.severity, status=excluded.status, created_at=excluded.created_at, resolved_at=excluded.resolved_at, recommended_team=excluded.recommended_team, duplicate_group_key=excluded.duplicate_group_key''', (incident.incident_id, incident.title, incident.component, incident.severity, incident.status, incident.created_at.isoformat(), incident.resolved_at.isoformat() if incident.resolved_at else None, incident.recommended_team, incident.duplicate_group_key))
        self.conn.commit()

    def get_incident(self, incident_id):
        row = self.conn.execute('SELECT * FROM incidents WHERE incident_id=%s', (incident_id,)).fetchone()
        return SQLiteIncidentRepository._incident(row) if row else None

    def find_open_duplicates(self, key, exclude_id):
        rows = self.conn.execute("SELECT incident_id FROM incidents WHERE duplicate_group_key=%s AND incident_id<>%s AND status IN ('OPEN','IN_PROGRESS','ESCALATION_REQUIRED') ORDER BY incident_id", (key, exclude_id)).fetchall()
        return [row['incident_id'] for row in rows]

    def list_active_incidents(self, component=None):
        sql = "SELECT * FROM incidents WHERE status IN ('OPEN','IN_PROGRESS')"
        params = ()
        if component is not None:
            sql += ' AND component=%s'
            params = (component,)
        return [SQLiteIncidentRepository._incident(row) for row in self.conn.execute(sql, params)]

    def check_health(self):
        try:
            return self.conn.execute('SELECT 1 AS result').fetchone()['result'] == 1
        except psycopg.Error:
            self.conn.rollback()
            return False
