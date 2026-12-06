import pytest
from fastapi.testclient import TestClient
import voiceguard.api as api
from voiceguard.store import AuditStore

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(api, "store", AuditStore(str(tmp_path / "test-audits.sqlite")))
    return TestClient(api.app)

def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}

def test_duplicate_call_id_is_idempotent(client):
    payload = {
        "call_id": "test-api-idempotent-123",
        "agent_id": "a1",
        "started_at": "2026-12-06T10:00:00Z",
        "turns": [{"speaker": "agent", "text": "I can help."}],
        "metadata": {"disclosures": ["recording_notice"], "handoff": False},
    }
    assert client.post("/audit", json=payload).json()["duplicate"] is False
    assert client.post("/audit", json=payload).json()["duplicate"] is True
