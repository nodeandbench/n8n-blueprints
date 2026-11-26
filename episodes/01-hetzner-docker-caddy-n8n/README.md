# Episode 01 — Self-Host n8n on Ubuntu 24.04 With Docker Compose & Caddy Auto-HTTPS

Companion files for **Node & Bench** Episode 01 (`KW-002`, `n8n` `v1.x+` Community Self-Hosted Docker).

- **Written Guide:** https://nodeandbench.com/self-host-n8n-docker-compose-guide/

## Quick Start (Ubuntu 24.04 VPS)

```bash
cp .env.example .env
# Edit N8N_HOST, WEBHOOK_URL, ACME_EMAIL, and set N8N_ENCRYPTION_KEY=$(openssl rand -hex 24)
docker compose up -d
```

## Verify Locally Before Deploying

```bash
python3 verify_stack.py
```

## Included Files
- `docker-compose.yml` — Binds `n8n` strictly to `127.0.0.1:5678` behind `caddy:2-alpine` on `80/443`.
- `Caddyfile` — Automatic Let's Encrypt TLS + `flush_interval -1` so live `n8n` execution SSE events never stall.
- `.env.example` — Required environment variables (`N8N_HOST`, `WEBHOOK_URL`, `N8N_ENCRYPTION_KEY`, `GENERIC_TIMEZONE`, `TZ`).
- `n8n_hetzner_compose.json` — Importable Community `n8n` smoke-test workflow (`Webhook` -> `Edit Fields (Set)` -> `Respond to Webhook`).
- `verify_stack.py` — Python `3.11+` stdlib verification script.
