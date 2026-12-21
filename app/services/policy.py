from typing import Literal

SendDecision = Literal["dry_run", "approval_required", "blocked"]

def assess_send(mode: str, approved: bool) -> SendDecision:
    if mode == "dry_run":
        return "dry_run"
    if mode == "approval_required":
        return "approval_required" if not approved else "blocked"
    return "blocked"
