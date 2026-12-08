# Hostinger VPS vs Hetzner Docker n8n Benchmark: Runnable Blueprint and Preflight Script

Part of the Node & Bench satellite network.

- Live page: https://lab.nodeandbench.com/hostinger-vps-vs-hetzner-docker-n8n-blueprint/
- Deep dive: https://nodeandbench.com/hetzner-cloud-n8n-vps-review/

## Run

```bash
python3 verify_hostinger_vps_vs.py --dry-run
python3 verify_hostinger_vps_vs.py
```

Import `hostinger_vps_vs_workflow.json` into n8n, then POST a JSON body to the webhook path `hostinger_vps_vs`.
