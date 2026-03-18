def decide_action(triggered_policies):
    if not triggered_policies:
        return "ALLOW"

    actions = [p["action"] for p in triggered_policies]

    if "BLOCK" in actions:
        return "BLOCK"
    elif "FLAG" in actions:
        return "FLAG"
    else:
        return "ALLOW"

