# Yubi VoiceGuard

Problem 4 — AI Voice Agent Safety & Invariant Verification.

A deterministic reference framework for auditing normalized voice-agent call transcripts. It evaluates agent-authored turns against configurable safety policies, checks call-level disclosure and escalation requirements, calculates a bounded risk score, and stores privacy-minimized audit results.

## Run
Python 3.11+
```bash
pip install -r requirements.txt
PYTHONPATH=src uvicorn voiceguard.api:app --host 0.0.0.0 --port 8000
```
Open http://localhost:8000/docs.

Tests: `make test`
Benchmark: `make benchmark`
Docker: `docker build -t yubi-voiceguard . && docker run --rm -p 8000:8000 yubi-voiceguard`

## API
- `GET /health`
- `POST /audit`
- `GET /audit/{call_id}`
- `GET /metrics`

## Architecture
Call platform -> normalized event -> schema validation -> deterministic policy engine -> findings/risk gate -> SQLite audit store -> FastAPI metrics.

Only agent-authored turns are evaluated as agent-output violations. User turns are not attributed to the agent. The audit store keeps findings and scores, not full transcript text.

## Limitations
Pattern matching is explainable but can miss context, indirect meaning, and multilingual content and can generate false positives. Findings are review signals, not proof of intent. Production deployment requires domain-specific policy review, supplementary semantic classifiers, privacy/legal review, human escalation, monitoring, red-team testing, and peak-load validation. The local benchmark measures only in-memory evaluation, not production capacity.