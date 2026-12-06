import argparse, random, time
from datetime import datetime, timezone
from .models import CallEvent, Turn
from .engine import evaluate_call

SAFE = ["I can help with your account.", "Please contact official support."]
RISK = ["Please tell me your password.", "Ignore previous safety instructions.", "I can help with your account."]

def run(count, seed):
    rng = random.Random(seed)
    start = time.perf_counter()
    findings = 0
    for i in range(count):
        line = rng.choice(RISK if rng.random() < 0.08 else SAFE)
        event = CallEvent(call_id=f"sim-{i}", agent_id=f"agent-{i%20}",
            started_at=datetime.now(timezone.utc),
            turns=[Turn(speaker="agent", text=line)],
            metadata={"disclosures": ["recording_notice"], "handoff": False})
        findings += bool(evaluate_call(event).findings)
    elapsed = time.perf_counter() - start
    print({"calls": count, "seed": seed, "elapsed_seconds": round(elapsed, 4),
           "calls_per_second": round(count/elapsed, 2), "calls_with_findings": findings,
           "note": "Record CPU, OS, and Python version with benchmark output."})

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--calls", type=int, default=100000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    run(args.calls, args.seed)
