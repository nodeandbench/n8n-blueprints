#!/usr/bin/env python3
"""Environment doctor for: Self Host n8n Docker Compose Hetzner.

Standard library only (Python 3.11+). Run with --dry-run to see the plan without touching anything.
"""
from __future__ import annotations

import argparse
import shutil
import sys

REQUIRED_TOOLS = ['docker', 'curl', 'openssl']
MIN_PYTHON = (3, 11)
MIN_FREE_GB = 5.0


def check_python() -> tuple[bool, str]:
    ok = sys.version_info >= MIN_PYTHON
    return ok, f"python {sys.version_info.major}.{sys.version_info.minor} (need {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+)"


def check_tools() -> list[tuple[bool, str]]:
    return [(shutil.which(t) is not None, f"tool on PATH: {t}") for t in REQUIRED_TOOLS]


def check_disk() -> tuple[bool, str]:
    free_gb = shutil.disk_usage(".").free / 1e9
    return free_gb >= MIN_FREE_GB, f"free disk {free_gb:.1f} GB (need {MIN_FREE_GB} GB)"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="print the checks without running them")
    args = parser.parse_args()
    if args.dry_run:
        print("Plan: python version, tools " + ", ".join(REQUIRED_TOOLS) + ", free disk space")
        return 0
    results = [check_python(), *check_tools(), check_disk()]
    for ok, label in results:
        print(("PASS " if ok else "FAIL ") + label)
    return 0 if all(ok for ok, _ in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
