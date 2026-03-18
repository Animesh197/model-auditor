from fastapi import FastAPI
from app.policy_engine import PolicyEngine
from app.models import AuditRequest, AuditResponse, PolicyResult
from app.utils import decide_action

app = FastAPI()

policy_engine = PolicyEngine("policies/policies.yaml")


@app.post("/audit", response_model=AuditResponse)
def audit(request: AuditRequest):
    triggered = policy_engine.evaluate(request.input_text)

    decision = decide_action(triggered)

    return {
        "triggered_policies": triggered,
        "final_decision": decision
    }