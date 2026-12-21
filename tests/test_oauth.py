import pytest
from app.services.oauth import OAuthService

def test_pkce_challenge_is_url_safe_and_distinct():
    verifier, challenge = OAuthService.pkce()
    assert len(verifier) >= 43
    assert "+" not in challenge and "/" not in challenge
    assert "=" not in challenge

def test_signed_oauth_state_binds_provider_and_tenant(monkeypatch):
    from app.config import get_settings
    settings = get_settings()
    service = OAuthService()
    state = service.signer.dumps({"provider": "google", "tenant_id": "tenant-test", "verifier": "v"})
    assert service.read_state(state, "google")["tenant_id"] == "tenant-test"
    with pytest.raises(ValueError):
        service.read_state(state, "microsoft")
