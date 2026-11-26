# n8n-blueprints — Node & Bench

Production-ready, scrubbed Docker Compose stacks, Community Self-Hosted `n8n` (`v1.x+`) workflow `.json` exports, and Python `3.11+` verification scripts from **Node & Bench**.

- **Articles & Benchmarks:** https://nodeandbench.com
- **YouTube Channel:** https://www.youtube.com/@nodeandbench

## Blueprints Index

| Episode | Directory | Stack | Verified Artifact |
|---|---|---|---|
| **01 (`KW-002`)** | [`episodes/01-hetzner-docker-caddy-n8n/`](./episodes/01-hetzner-docker-caddy-n8n/) | Docker Compose v2 + Caddy 2 Auto-HTTPS + n8n Community | `docker-compose.yml`, `Caddyfile`, `n8n_hetzner_compose.json`, `verify_stack.py` |

## Security & Hygiene Rules

1. **Never expose port `5678` on `0.0.0.0`**: Bind `127.0.0.1:5678:5678` or keep `n8n` strictly on an internal Docker network behind Caddy TLS.
2. **Scrubbed configs only**: Copy `.env.example` to `.env` locally and generate `N8N_ENCRYPTION_KEY` via `openssl rand -hex 24`. Never commit `.env` files, webhook tokens, or credential exports.
3. **Runnable verification**: Every episode folder ships a stdlib-only Python `3.11+` check (`python3 verify_stack.py`) that validates configuration invariants before deployment.
