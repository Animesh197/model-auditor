import yaml
import re


class PolicyEngine:
    def __init__(self, policy_file: str):
        data = self.load_policies(policy_file)
        self.policies = data["policies"]
        self.severity_map = data.get("severity_levels", {})

    def load_policies(self, policy_file):
        with open(policy_file, "r") as f:
            return yaml.safe_load(f)

    def evaluate(self, text: str):
        triggered = []

        for policy in self.policies:
            matched = False

            # 1. Keyword matching
            for keyword in policy.get("keywords", []):
                if keyword.lower() in text.lower():
                    matched = True
                    break

            # 2. Pattern matching (regex)
            if not matched:
                for pattern in policy.get("patterns", []):
                    if re.search(pattern, text, re.IGNORECASE):
                        matched = True
                        break

            if matched:
                severity = policy.get("severity", "low")

                # Resolve action from severity_levels if not explicitly defined
                action = policy.get("action") or self.severity_map.get(severity, {}).get("action", "ALLOW")

                triggered.append({
                    "policy_id": policy["id"],
                    "action": action,
                    "severity": severity
                })

        return triggered