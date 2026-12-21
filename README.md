# LMLM Email Agent

An LMLM-powered email assistant foundation for Gmail and Microsoft Outlook.

## Included
- Provider-neutral LMLM inference adapter using an OpenAI-compatible endpoint.
- FastAPI service with health, readiness and email-draft endpoints.
- Policy gate that defaults to dry-run and blocks unattended sending.
- PostgreSQL service configuration, Docker Compose and CI workflow.
- Environment-based secrets; no credentials are committed.

## Quick start
1. Copy .env.example to .env and set APP_SECRET_KEY.
2. Start PostgreSQL with docker compose up -d db.
3. Create a Python 3.11+ virtual environment and run pip install -e '.[dev]'.
4. Start the API with uvicorn app.main:app --reload.
5. POST an email body to /v1/drafts.

## Status and security
This is a foundation scaffold, not a production-ready autonomous mail agent. Gmail and Microsoft OAuth flows, token encryption/storage, tenant isolation, provider sync/webhooks, durable follow-up scheduling, database models/migrations, UI and live integration tests remain to be implemented. Sending is not implemented. EMAIL_SEND_MODE defaults to dry_run. Treat email content as untrusted input.
