#!/usr/bin/env python3
"""Run a Miyo vault semantic search and print a concise ranked result list.

Read-only wrapper around the skill's miyo-search.cmd/.sh.

Usage:
    python search_notes.py "<question>" [-n 5] [--json]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]


def wrapper() -> Path:
    name = "miyo-search.cmd" if sys.platform.startswith("win") else "miyo-search.sh"
    return SKILL_DIR / name


def run(query: str) -> dict:
    w = wrapper()
    if not w.is_file():
        raise FileNotFoundError(f"Miyo wrapper not found: {w}")
    cmd = ["cmd", "/c", str(w), query] if sys.platform.startswith("win") else ["sh", str(w), query]
    proc = subprocess.run(cmd, capture_output=True, timeout=180)
    out = proc.stdout.decode("utf-8", errors="replace").strip()
    err = proc.stderr.decode("utf-8", errors="replace").strip()
    if proc.returncode != 0:
        raise RuntimeError(err or f"miyo-search exited {proc.returncode}")
    start = out.find("{")
    if start < 0:
        raise RuntimeError(f"unexpected non-JSON output: {out[:200]}")
    return json.loads(out[start:])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query")
    ap.add_argument("-n", type=int, default=5, help="max results to show (default 5)")
    ap.add_argument("--json", action="store_true", help="print raw JSON instead of a list")
    args = ap.parse_args()
    try:
        data = run(args.query)
    except Exception as exc:  # noqa: BLE001
        print(f"Miyo search unavailable: {exc}", file=sys.stderr)
        return 1
    results = data.get("results", [])
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    print(f"count={data.get('count', len(results))}")
    for i, r in enumerate(results[: args.n], 1):
        path = r.get("path", "?")
        snippet = " ".join(str(r.get("content", "")).split())[:160]
        print(f"{i}. {path}\n   {snippet}")
    if not results:
        print("(no results)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
