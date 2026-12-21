from cryptography.fernet import Fernet, InvalidToken
from app.config import get_settings

class TokenCipher:
    def __init__(self):
        key = get_settings().oauth_token_encryption_key
        if not key:
            raise RuntimeError("OAUTH_TOKEN_ENCRYPTION_KEY must be configured before storing OAuth tokens")
        self._fernet = Fernet(key.encode())

    def encrypt(self, value: str) -> str:
        return self._fernet.encrypt(value.encode()).decode()

    def decrypt(self, value: str) -> str:
        try:
            return self._fernet.decrypt(value.encode()).decode()
        except InvalidToken as exc:
            raise ValueError("OAuth token could not be decrypted") from exc
