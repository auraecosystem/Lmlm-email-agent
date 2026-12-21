from app.services.policy import assess_send

def test_dry_run_is_safe_default():
    assert assess_send("dry_run", False) == "dry_run"

def test_approval_mode_does_not_send():
    assert assess_send("approval_required", False) == "approval_required"
    assert assess_send("approval_required", True) == "blocked"

def test_unknown_mode_is_blocked():
    assert assess_send("unknown", True) == "blocked"
