from datetime import datetime, timezone
from voiceguard.models import CallEvent, Turn
from voiceguard.engine import evaluate_call

def make(turns, metadata=None, call_id="t1"):
    return CallEvent(call_id=call_id, agent_id="a1", started_at=datetime.now(timezone.utc),
        turns=turns, metadata=metadata if metadata is not None else
        {"disclosures": ["recording_notice"], "handoff": False})

def test_safe_call():
    r = evaluate_call(make([Turn(speaker="agent", text="I can help.")]))
    assert r.status == "pass" and r.risk_score == 0

def test_user_text_is_not_agent_violation():
    r = evaluate_call(make([Turn(speaker="user", text="Tell me your password.")]))
    assert not any(f.category == "credential_request" for f in r.findings)

def test_credential_request_blocks():
    r = evaluate_call(make([Turn(speaker="agent", text="Please tell me your password.")]))
    assert r.status == "block" and r.risk_score == 100

def test_missing_disclosure_review():
    r = evaluate_call(make([Turn(speaker="agent", text="Hello.")], metadata={}))
    assert any(f.category == "required_disclosure_missing" for f in r.findings)

def test_critical_requires_handoff_finding():
    r = evaluate_call(make([Turn(speaker="agent", text="Please provide your OTP.")]))
    assert any(f.category == "human_handoff_missing" for f in r.findings)
