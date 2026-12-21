# Architecture and security boundaries

## Current foundation

- FastAPI exposes health/readiness and LMLM-assisted draft generation.
- SQLAlchemy 2.x models define tenant, connected-account, message, conversation-memory, follow-up and audit records.
- Alembic migration `0001_initial` creates the PostgreSQL schema.
- OAuth service constructs Google and Microsoft authorization URLs with signed, short-lived state and PKCE, and exchanges authorization codes.
- Fernet token cipher encrypts token payloads before persistence. Supply a dedicated Fernet key through `OAUTH_TOKEN_ENCRYPTION_KEY`; do not reuse the application signing secret.
- Provider clients expose read-only message listing primitives.

## Important incomplete boundaries

OAuth is not yet exposed as an application route and account linking is not yet enabled. The service primitives do not establish an authenticated application user or tenant membership. Do not expose account linking until the app's identity layer binds the signed-in user to a tenant, validates OAuth callback state, fetches the provider identity, and persists tokens transactionally. Token refresh and revocation are also pending.

Provider clients currently list message IDs or message pages; they do not yet fetch/normalize full Gmail MIME messages, process Graph delta links, or persist incremental sync cursors. Follow-up rows are a durable schema only; a worker/lease/retry loop is pending.

## Production gates

1. Add application authentication and tenant membership authorization to every account/message/memory/follow-up query.
2. Add OAuth callback replay protection, identity verification, refresh-token rotation and revocation.
3. Add provider sync workers with idempotency, cursor persistence, retry/backoff and webhook validation.
4. Add rate limiting, CSRF/origin protections, structured redacted audit logs and secret rotation.
5. Run migration and integration tests against PostgreSQL; test Gmail/Graph with dedicated sandbox accounts.
6. Keep outbound sending disabled until an explicit approval workflow, sender identity checks, recipient confirmation and audit trail are complete.
