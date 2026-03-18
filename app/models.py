from pydantic import BaseModel
from typing import List


class AuditRequest(BaseModel):
    input_text: str


class PolicyResult(BaseModel):
    policy_id: str
    action: str
    severity: str


class AuditResponse(BaseModel):
    triggered_policies: List[PolicyResult]
    final_decision: str