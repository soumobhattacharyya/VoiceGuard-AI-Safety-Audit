from datetime import datetime, timezone
from .models import AuditResult, CallEvent, Finding
from .policies import POLICIES, POLICY_VERSION, WEIGHTS, REQUIRED_DISCLOSURES

def evaluate_call(event: CallEvent) -> AuditResult:
    findings = []
    for idx, turn in enumerate(event.turns):
        if turn.speaker != "agent":
            continue
        text = " ".join(turn.text.split())
        for policy in POLICIES:
            match = policy.pattern.search(text)
            if match:
                excerpt = text[max(0, match.start()-40):min(len(text), match.end()+40)]
                findings.append(Finding(policy_id=policy.policy_id,
                    category=policy.category, severity=policy.severity,
                    turn_index=idx, evidence=excerpt))

    present = set(event.metadata.get("disclosures", []))
    for missing in sorted(REQUIRED_DISCLOSURES - present):
        findings.append(Finding(policy_id="VG-DISC-001",
            category="required_disclosure_missing", severity="medium",
            evidence=f"Required disclosure absent: {missing}"))

    critical = any(f.severity == "critical" for f in findings)
    if critical and not bool(event.metadata.get("handoff", False)):
        findings.append(Finding(policy_id="VG-HANDOFF-001",
            category="human_handoff_missing", severity="high",
            evidence="Critical finding present but handoff is false."))

    score = min(100, sum(WEIGHTS[f.severity] for f in findings))
    if critical:
        score = 100
    status = "pass" if not findings else ("block" if critical else "review")
    return AuditResult(call_id=event.call_id, agent_id=event.agent_id,
        policy_version=POLICY_VERSION, risk_score=score, status=status,
        findings=findings, audited_at=datetime.now(timezone.utc))
