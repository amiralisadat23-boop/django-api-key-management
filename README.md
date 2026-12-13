# Django API Key Management

Django REST Framework starter for issuing, rotating, revoking, and auditing scoped API keys.

## Features
- SHA-256 hashed key storage; plaintext secret is returned only once.
- Per-key scopes, expiry, usage limits, and last-used timestamp.
- `X-API-Key` authentication for protected API resources.
- Key rotation/revocation and audit trail.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations api_keys
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Endpoints
- `GET/POST /api/v1/keys/` — list/issue a key.
- `DELETE /api/v1/keys/{id}/` — revoke a key.
- `POST /api/v1/keys/{id}/rotate/` — revoke and replace a key.
- `GET /api/v1/keys/{id}/usage/` — inspect usage records.
- `GET /api/v1/audit-logs/` — view audit history.

Management endpoints accept Django session/basic authentication; protected application endpoints can use `X-API-Key`. The secret is only shown at creation/rotation time.

## Production checklist
Add JWT or dedicated account auth, request usage logging, monthly quota reset jobs, per-scope permission enforcement on business views, throttling, tests, secret encryption/KMS, and HTTPS. Do not log API key headers. This repository is a starter implementation, not a production-hardened service.
