from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_env: str = "development"
    app_secret_key: str = "development-only-change-me"
    database_url: str = "postgresql+asyncpg://lmlm:lmlm@localhost:5432/lmlm_email"
    lmlm_base_url: str = "http://localhost:8001/v1"
    lmlm_api_key: str = ""
    lmlm_model: str = "lmlm"
    email_send_mode: str = "dry_run"
    google_client_id: str = ""
    google_client_secret: str = ""
    google_redirect_uri: str = "http://localhost:8000/oauth/google/callback"
    microsoft_client_id: str = ""
    microsoft_client_secret: str = ""
    microsoft_tenant: str = "common"
    microsoft_redirect_uri: str = "http://localhost:8000/oauth/microsoft/callback"
    oauth_token_encryption_key: str = ""

@lru_cache
def get_settings() -> Settings:
    return Settings()
