import os
from fastapi import FastAPI, HTTPException
from .models import CallEvent
from .engine import evaluate_call
from .store import AuditStore

app = FastAPI(title="Yubi VoiceGuard", version="1.0.0")
store = AuditStore(os.getenv("VOICEGUARD_DB", "voiceguard_audit.db"))

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/audit")
def audit(event: CallEvent):
    result = evaluate_call(event)
    inserted = store.save(result)
    if not inserted:
        return {"duplicate": True, "result": store.get(event.call_id)}
    return {"duplicate": False, "result": result.model_dump(mode="json")}

@app.get("/audit/{call_id}")
def get_audit(call_id: str):
    result = store.get(call_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Audit not found")
    return result

@app.get("/metrics")
def metrics():
    return store.metrics()
