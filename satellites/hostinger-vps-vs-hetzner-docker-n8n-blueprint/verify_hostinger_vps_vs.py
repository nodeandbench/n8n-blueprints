#!/usr/bin/env python3
"""Configuration invariant check for: Hostinger VPS vs Hetzner Docker n8n Benchmark.

Standard library only (Python 3.11+). Validates the bundled workflow file; --dry-run only prints the plan.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

WORKFLOW = Path(__file__).with_name("hostinger_vps_vs_workflow.json")


def validate(path: Path) -> list[str]:
    problems: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    names = {n.get("name") for n in nodes}
    if not nodes:
        problems.append("workflow has no nodes")
    for src, wiring in data.get("connections", {}).items():
        if src not in names:
            problems.append(f"connection from unknown node {src}")
        for branch in wiring.get("main", []):
            for link in branch:
                if link.get("node") not in names:
                    problems.append(f"connection to unknown node {link.get('node')}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        print(f"Plan: validate nodes and connections in {WORKFLOW.name}")
        return 0
    problems = validate(WORKFLOW)
    for p in problems:
        print("FAIL", p)
    if not problems:
        print("PASS workflow structure")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
