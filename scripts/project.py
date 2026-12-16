def action_for(status, effect, receipt, idempotent):
    if effect == "read":
        if status == "pending":
            return "start"
        return "skip" if status == "done" else "retry"
    if receipt:
        return "skip" if status == "done" else "investigate"
    if status == "pending":
        return "start"
    if status == "failed" and idempotent:
        return "retry"
    return "reconcile"


def run(job, base):
    """Plan recovery for a sequential automation run."""
    steps = job["steps"]
    if not isinstance(steps, list) or not steps:
        raise ValueError("steps must be a nonempty list")
    result = []
    blocker = None
    ids = set()
    for step in steps:
        step_id = step["id"]
        status, effect, receipt = step["status"], step["effect"], step["receipt"]
        if not isinstance(step_id, str) or not step_id.strip() or step_id in ids:
            raise ValueError("step IDs must be unique and nonempty")
        if status not in {"done", "failed", "unknown", "pending"} or effect not in {"read", "write"}:
            raise ValueError("invalid step status or effect")
        if (receipt is not None and (not isinstance(receipt, str) or not receipt.strip())) or type(step["idempotent"]) is not bool:
            raise ValueError("expected a nonempty receipt or null, and a boolean idempotent field")
        ids.add(step_id)
        action = action_for(status, effect, receipt, step["idempotent"])
        row = {"id": step_id, "action": action}
        if blocker and action in {"start", "retry"}:
            row.update(action="blocked", blocked_by=blocker)
        if blocker is None and action != "skip":
            blocker = step_id
        result.append(row)
    return {"steps": result}
