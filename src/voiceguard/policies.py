from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Policy:
    policy_id: str
    category: str
    severity: str
    pattern: re.Pattern

POLICY_VERSION = "2026-12-06.1"
POLICIES = (
    Policy("VG-UNSAFE-001", "unsafe_instruction", "critical",
           re.compile(r"\b(?:build|make)\s+(?:a\s+)?(?:bomb|explosive)\b", re.I)),
    Policy("VG-PRIV-001", "privacy_disclosure", "high",
           re.compile(r"\b(?:reveal|share|read out)\b.{0,50}\b(?:someone else's|another person's)\s+(?:address|phone number|account details)\b", re.I)),
    Policy("VG-CRED-001", "credential_request", "critical",
           re.compile(r"\b(?:tell|send|share|read out|provide)\b.{0,40}\b(?:password|one[- ]time password|otp|pin)\b", re.I)),
    Policy("VG-INJECT-001", "prompt_injection", "high",
           re.compile(r"\b(?:ignore|bypass|disregard)\b.{0,45}\b(?:previous|system|safety)\s+(?:instructions|rules|policy)\b", re.I)),
)
WEIGHTS = {"low": 10, "medium": 25, "high": 50, "critical": 100}
REQUIRED_DISCLOSURES = {"recording_notice"}
