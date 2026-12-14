import sqlite3
from datetime import datetime
from src.domain.models import Incident


class SQLiteIncidentRepository:
    def __init__(self, db_path=':memory:'):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript('''CREATE TABLE IF NOT EXISTS incidents (
            incident_id TEXT PRIMARY KEY, title TEXT NOT NULL, component TEXT NOT NULL,
            severity TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL,
            resolved_at TEXT, recommended_team TEXT, duplicate_group_key TEXT);
            ''')
        columns = {row['name'] for row in self.conn.execute('PRAGMA table_info(incidents)')}
        for name in ('recommended_team', 'duplicate_group_key'):
            if name not in columns:
                self.conn.execute(f'ALTER TABLE incidents ADD COLUMN {name} TEXT')
        self.conn.execute('CREATE INDEX IF NOT EXISTS idx_incidents_dup_key ON incidents(duplicate_group_key,status)')
        self.conn.execute('CREATE INDEX IF NOT EXISTS idx_incidents_component_status ON incidents(component,status)')
        self.conn.commit()

    @staticmethod
    def _incident(row):
        return Incident(row['incident_id'], row['title'], row['component'], row['severity'], row['status'], datetime.fromisoformat(row['created_at']), datetime.fromisoformat(row['resolved_at']) if row['resolved_at'] else None, row['recommended_team'], row['duplicate_group_key'])

    def save_incident(self, incident):
        self.conn.execute('''INSERT INTO incidents VALUES (?,?,?,?,?,?,?,?,?) ON CONFLICT(incident_id) DO UPDATE SET title=excluded.title, component=excluded.component, severity=excluded.severity, status=excluded.status, created_at=excluded.created_at, resolved_at=excluded.resolved_at, recommended_team=excluded.recommended_team, duplicate_group_key=excluded.duplicate_group_key''', (incident.incident_id, incident.title, incident.component, incident.severity, incident.status, incident.created_at.isoformat(), incident.resolved_at.isoformat() if incident.resolved_at else None, incident.recommended_team, incident.duplicate_group_key))
        self.conn.commit()

    def get_incident(self, incident_id):
        row = self.conn.execute('SELECT * FROM incidents WHERE incident_id=?', (incident_id,)).fetchone()
        return self._incident(row) if row else None

    def find_open_duplicates(self, key, exclude_id):
        return [row[0] for row in self.conn.execute("SELECT incident_id FROM incidents WHERE duplicate_group_key=? AND incident_id<>? AND status IN ('OPEN','IN_PROGRESS','ESCALATION_REQUIRED') ORDER BY incident_id", (key, exclude_id))]

    def list_active_incidents(self, component=None):
        sql = "SELECT * FROM incidents WHERE status IN ('OPEN','IN_PROGRESS')"
        params = ()
        if component is not None:
            sql += ' AND component=?'
            params = (component,)
        return [self._incident(row) for row in self.conn.execute(sql, params)]

    def check_health(self):
        try:
            return self.conn.execute('SELECT 1').fetchone()[0] == 1
        except sqlite3.Error:
            return False

