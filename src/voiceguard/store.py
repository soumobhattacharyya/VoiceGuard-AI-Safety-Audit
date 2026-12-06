import json
import sqlite3
from threading import Lock
from .models import AuditResult

class AuditStore:
    def __init__(self, path="voiceguard_audit.db"):
        self.path = path
        self.lock = Lock()
        with self.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS audits (call_id TEXT PRIMARY KEY, result_json TEXT NOT NULL)")

    def connect(self):
        return sqlite3.connect(self.path, timeout=10)

    def save(self, result: AuditResult) -> bool:
        with self.lock, self.connect() as db:
            cur = db.execute("INSERT OR IGNORE INTO audits(call_id,result_json) VALUES(?,?)",
                             (result.call_id, result.model_dump_json()))
            return cur.rowcount == 1

    def get(self, call_id):
        with self.connect() as db:
            row = db.execute("SELECT result_json FROM audits WHERE call_id=?", (call_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def metrics(self):
        with self.connect() as db:
            rows = db.execute("SELECT result_json FROM audits").fetchall()
        statuses = [json.loads(row[0])["status"] for row in rows]
        return {"calls_audited": len(statuses), "blocked": statuses.count("block"),
                "review": statuses.count("review"), "passed": statuses.count("pass")}
