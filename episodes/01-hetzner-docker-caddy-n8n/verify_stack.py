"""Verify Episode 01 Docker Compose, Caddy SSE config, and n8n workflow JSON invariants."""
from __future__ import annotations

import hashlib
import hmac
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def verify_episode_bundle(secret: str = "bench-demo-secret", domain: str = "n8n.example.com") -> dict[str, object]:
    compose_text = (BASE_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    caddy_text = (BASE_DIR / "Caddyfile").read_text(encoding="utf-8")
    env_text = (BASE_DIR / ".env.example").read_text(encoding="utf-8")
    workflow = json.loads((BASE_DIR / "n8n_hetzner_compose.json").read_text(encoding="utf-8"))

    assert '"127.0.0.1:5678:5678"' in compose_text, "Port 5678 must bind 127.0.0.1 only"
    assert "0.0.0.0:5678" not in compose_text, "Never expose raw n8n port 5678 publicly"
    assert "flush_interval -1" in caddy_text, "Caddyfile must disable buffering for n8n SSE"
    for required_var in ("N8N_HOST=", "WEBHOOK_URL=", "N8N_ENCRYPTION_KEY=", "GENERIC_TIMEZONE=", "TZ="):
        assert required_var in env_text, f"Missing {required_var} in .env.example"

    node_names = [n["name"] for n in workflow.get("nodes", [])]
    assert node_names == ["Webhook", "Edit Fields (Set)", "Respond to Webhook"], f"Unexpected nodes: {node_names}"

    payload = json.dumps({"event": "deploy.verified", "tls": True}, sort_keys=True).encode("utf-8")
    sig = hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return {
        "localhost_bound": True,
        "sse_flush_unbuffered": True,
        "workflow_nodes": len(node_names),
        "webhook_url": f"https://{domain.rstrip('/')}/webhook/stack-verify",
        "hmac_prefix": sig[:16],
    }


if __name__ == "__main__":
    result = verify_episode_bundle()
    print(
        f"Stack check PASS | bind=127.0.0.1:5678 | nodes={result['workflow_nodes']} "
        f"| url={result['webhook_url']} | hmac={result['hmac_prefix']}"
    )
