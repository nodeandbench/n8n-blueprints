# Triage: Self Host n8n Docker Compose Hetzner

| What you see | Likely cause | Fix |
|---|---|---|
| Webhook URL shows localhost in the editor | WEBHOOK_URL is missing or lacks the trailing slash | Set WEBHOOK_URL to the public https origin with a trailing slash and restart the container |
| Credentials vanish after a container rebuild | N8N_ENCRYPTION_KEY was generated per run instead of stored | Generate the key once, keep it in .env, and back the file up beside the database |
| Port 5678 reachable from the open internet | The compose file publishes 0.0.0.0:5678 | Bind 127.0.0.1:5678 and let the reverse proxy terminate TLS |
| Executions pile up and the disk fills | Execution history pruning is off | Enable EXECUTIONS_DATA_PRUNE and set a max age in hours |
| Cron triggers fire at the wrong hour | GENERIC_TIMEZONE and TZ differ from the host | Set both variables to the same IANA zone |
