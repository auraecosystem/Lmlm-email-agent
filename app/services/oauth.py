import base64
import hashlib
import secrets
from urllib.parse import urlencode
import httpx
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from app.config import get_settings

class OAuthService:
    def __init__(self):
        self.s = get_settings()
        self.signer = URLSafeTimedSerializer(self.s.app_secret_key, salt="lmlm-email-oauth-state")

    @staticmethod
    def pkce():
        verifier = secrets.token_urlsafe(64)
        challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
        return verifier, challenge

    def authorization_url(self, provider: str, tenant_id: str):
        verifier, challenge = self.pkce()
        state = self.signer.dumps({"provider": provider, "tenant_id": tenant_id, "verifier": verifier})
        if provider == "google":
            if not self.s.google_client_id:
                raise RuntimeError("Google OAuth client is not configured")
            params = {"client_id": self.s.google_client_id, "redirect_uri": self.s.google_redirect_uri, "response_type": "code", "scope": "openid email profile https://www.googleapis.com/auth/gmail.readonly", "access_type": "offline", "prompt": "consent", "state": state, "code_challenge": challenge, "code_challenge_method": "S256"}
            return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params)
        if provider == "microsoft":
            if not self.s.microsoft_client_id:
                raise RuntimeError("Microsoft OAuth client is not configured")
            params = {"client_id": self.s.microsoft_client_id, "redirect_uri": self.s.microsoft_redirect_uri, "response_type": "code", "response_mode": "query", "scope": "openid profile email offline_access User.Read Mail.Read", "state": state, "code_challenge": challenge, "code_challenge_method": "S256"}
            return f"https://login.microsoftonline.com/{self.s.microsoft_tenant}/oauth2/v2.0/authorize?" + urlencode(params)
        raise ValueError("Unsupported provider")

    def read_state(self, state: str, provider: str):
        try:
            data = self.signer.loads(state, max_age=600)
        except (BadSignature, SignatureExpired) as exc:
            raise ValueError("Invalid or expired OAuth state") from exc
        if data.get("provider") != provider:
            raise ValueError("OAuth provider mismatch")
        return data

    async def exchange(self, provider: str, code: str, verifier: str):
        if provider == "google":
            url = "https://oauth2.googleapis.com/token"
            data = {"client_id": self.s.google_client_id, "client_secret": self.s.google_client_secret, "redirect_uri": self.s.google_redirect_uri, "grant_type": "authorization_code", "code": code, "code_verifier": verifier}
        else:
            url = f"https://login.microsoftonline.com/{self.s.microsoft_tenant}/oauth2/v2.0/token"
            data = {"client_id": self.s.microsoft_client_id, "client_secret": self.s.microsoft_client_secret, "redirect_uri": self.s.microsoft_redirect_uri, "grant_type": "authorization_code", "code": code, "code_verifier": verifier, "scope": "openid profile email offline_access User.Read Mail.Read"}
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(url, data=data)
            response.raise_for_status()
            return response.json()
