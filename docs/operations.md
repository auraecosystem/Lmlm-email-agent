# Operations

## Local setup

```bash
cp .env.example .env
# Set APP_SECRET_KEY and LMLM settings; use a dedicated Fernet key for token encryption.
docker compose up -d db
python -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
alembic upgrade head
uvicorn app.main:app --reload
```

Generate an encryption key with:

```bash
python -c 'from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())'
```

Never commit `.env`, OAuth client secrets, access tokens, refresh tokens or encryption keys. `EMAIL_SEND_MODE=dry_run` is the default; the application does not implement outbound sending.

## Checks

```bash
ruff check app tests migrations
pytest
```

A successful local test run does not replace live provider consent, OAuth callback, database migration, security and end-to-end testing.
