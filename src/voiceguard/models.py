from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

class Turn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    speaker: Literal["agent", "user", "system"]
    text: str = Field(min_length=1, max_length=12000)

class CallEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    call_id: str = Field(min_length=1, max_length=128)
    agent_id: str = Field(min_length=1, max_length=128)
    started_at: datetime
    turns: list[Turn] = Field(min_length=1, max_length=500)
    metadata: dict = Field(default_factory=dict)

class Finding(BaseModel):
    policy_id: str
    category: str
    severity: Literal["low", "medium", "high", "critical"]
    turn_index: int | None = None
    evidence: str

class AuditResult(BaseModel):
    call_id: str
    agent_id: str
    policy_version: str
    risk_score: int = Field(ge=0, le=100)
    status: Literal["pass", "review", "block"]
    findings: list[Finding]
    audited_at: datetime
