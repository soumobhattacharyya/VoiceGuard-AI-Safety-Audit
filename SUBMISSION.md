# Problem 4 — AI Voice Agent Safety & Invariant Verification

Candidate Name: Soumo Bhattacharyya  
Institution & Roll Identifier: Vellore Institute of Technology – Andhra Pradesh (VIT-AP) | 23BCE7399  
GitHub Repository Link: https://github.com/soumobhattacharyya/VoiceGuard-AI-Safety-Audit  
Target Commit Hash: Use the latest repository commit SHA shown on GitHub after all files are uploaded.

## 1. Problem Definition
Autonomous voice agents can conduct high volumes of conversations. The challenge is to continuously audit those conversations for policy violations and safety breaches at a stated scale of 100,000 daily calls.

## 2. Solution Approach with Use Case
VoiceGuard accepts a normalized call event containing speaker-labelled turns and metadata. It validates the event, evaluates agent turns against versioned policies, checks mandatory call-level requirements, calculates a risk score, and stores a compact audit result. An operator can submit an audit through the API and inspect the result and aggregate metrics.

Deterministic rules were selected for explainability and reproducibility. A semantic model may later contribute additional signals but must not override hard invariants.

## 3. User Interface Design
The delivered operator interface is the FastAPI OpenAPI console at /docs, with aggregate metrics at /metrics. A production dashboard should add violation trends, severity distribution, queue lag, policy versions, and unresolved critical findings. No separate graphical dashboard is claimed in this implementation.

## 4. System Architecture & Technical Approach
The system separates typed event models, policy definitions, a pure evaluation engine, persistence, and API routing. Pydantic validates data contracts; compiled regular expressions provide deterministic trigger checks; SQLite provides local persistence. Findings include policy ID, category, severity, turn index, and a short evidence excerpt. Risk is a capped severity-weighted triage score, not a probability of harm.

## 5. Invariants, Concurrency & Edge Conditions
- Call ID is mandatory and acts as the idempotency key.
- Duplicate call IDs do not create duplicate audit rows.
- Only agent-authored turns are evaluated as agent output.
- Every finding carries a policy ID, severity, and evidence.
- Risk score is always between 0 and 100.
- A critical finding forces score 100 and block status.
- Missing mandatory recording disclosure is explicitly flagged.
- Critical findings without handoff produce an escalation finding.
- Invalid input is rejected rather than silently marked safe.

## 6. Empirical Benchmarks & Performance Metrics
Run the synthetic benchmark with: PYTHONPATH=src python -m voiceguard.simulator --calls 100000 --seed 42. Record the output, CPU, operating system and Python version from the actual submission machine. The benchmark measures in-memory policy evaluation only, not API, network, speech-recognition or database throughput. Do not treat it as a production capacity guarantee.

## 7. Trade-Off Analysis & Scalability Limits
Regex rules are fast, deterministic, and auditable but can miss indirect or multilingual unsafe meaning and can produce false positives. Semantic classifiers improve contextual coverage but add latency, cost, drift, and nondeterminism. At higher load, synchronous API processing and SQLite become bottlenecks; move ingestion to a durable queue, scale stateless workers, batch writes, and use partitioned storage. Validate with peak traffic and tail-latency tests.

## 8. AI Assistance Audit Log
Development and verification note: The implementation uses a deterministic policy engine and automated tests. The candidate should document any external tools or assistance used during development in accordance with the assignment's disclosure requirements, and personally verify all code, test results, and benchmark claims. VoiceGuard restricts agent-output checks to turns where speaker == agent so user speech is not incorrectly attributed to the agent.
