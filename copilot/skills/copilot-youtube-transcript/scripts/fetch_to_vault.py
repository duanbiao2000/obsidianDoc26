#!/usr/bin/env python3
"""Fetch a YouTube transcript via Copilot Plus and optionally save it as a vault note.

Usage:
    python fetch_to_vault.py <youtube-url> [--out PATH] [--title TITLE]

Without --out prints the transcript; with --out writes Markdown with minimal
frontmatter (type/status/created/updated/tags/source).
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]


def wrapper() -> Path:
    name = "youtube-transcript.cmd" if sys.platform.startswith("win") else "youtube-transcript.sh"
    p = SKILL_DIR / name
    if not p.is_file():
        raise FileNotFoundError(f"wrapper not found: {p}")
    return p


def run_wrapper(url: str) -> str:
    w = wrapper()
    cmd = ["cmd", "/c", str(w), url] if sys.platform.startswith("win") else ["sh", str(w), url]
    proc = subprocess.run(cmd, capture_output=True, timeout=300)
    out = proc.stdout.decode("utf-8", errors="replace")
    err = proc.stderr.decode("utf-8", errors="replace").strip()
    if proc.returncode != 0:
        raise RuntimeError(err or f"youtube-transcript exited {proc.returncode}")
    return out


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", text, flags=re.UNICODE).strip("-")
    return s[:60] or "youtube-transcript"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("url")
    ap.add_argument("--out", help="optional output .md path (relative to cwd)")
    ap.add_argument("--title", help="title for frontmatter/heading")
    args = ap.parse_args()
    try:
        text = run_wrapper(args.url)
    except Exception as exc:  # noqa: BLE001
        print(f"transcript fetch failed: {exc}", file=sys.stderr)
        return 1
    if not args.out:
        print(text)
        return 0
    title = args.title or args.url.rsplit("=", 1)[-1]
    today = dt.date.today().isoformat()
    out_path = Path(args.out)
    if not out_path.suffix:
        out_path = Path("01_Inbox") / f"{today}-{slugify(title)}.md"
    fm = (
        "---\n"
        "type: note\n"
        "status: active\n"
        f"created: {today}\n"
        f"updated: {today}\n"
        "tags: [youtube, transcript]\n"
        f'source: "{args.url}"\n'
        "---\n\n"
        f"# {title}\n\n"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(fm + text.rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
