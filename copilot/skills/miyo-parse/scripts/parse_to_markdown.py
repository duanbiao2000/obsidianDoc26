#!/usr/bin/env python3
"""Parse a local PDF/EPUB with the Miyo CLI wrapper and optionally save to the vault.

Usage:
    python parse_to_markdown.py <document.pdf|epub> [--out PATH] [--title TITLE]

Without --out the parsed text is printed to stdout. With --out it is written as
Markdown with minimal vault frontmatter (type/status/created/updated/tags/source).
"""
from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]


def wrapper() -> Path:
    name = "miyo-parse.cmd" if sys.platform.startswith("win") else "miyo-parse.sh"
    p = SKILL_DIR / name
    if not p.is_file():
        raise FileNotFoundError(f"Miyo wrapper not found: {p}")
    return p


def run_wrapper(doc: Path) -> str:
    w = wrapper()
    cmd = ["cmd", "/c", str(w), str(doc)] if sys.platform.startswith("win") else ["sh", str(w), str(doc)]
    proc = subprocess.run(cmd, capture_output=True, timeout=900)
    out = proc.stdout.decode("utf-8", errors="replace")
    err = proc.stderr.decode("utf-8", errors="replace").strip()
    if proc.returncode != 0:
        raise RuntimeError(err or f"miyo-parse exited {proc.returncode}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("document", help="path to a PDF or EPUB file")
    ap.add_argument("--out", help="optional output .md path (relative to cwd)")
    ap.add_argument("--title", help="title for frontmatter/heading (default: file stem)")
    args = ap.parse_args()
    doc = Path(args.document).expanduser().resolve()
    if not doc.is_file():
        print(f"file not found: {doc}", file=sys.stderr)
        return 1
    try:
        text = run_wrapper(doc)
    except Exception as exc:  # noqa: BLE001
        print(f"Miyo parse failed: {exc}", file=sys.stderr)
        return 1
    if not args.out:
        print(text)
        return 0
    title = args.title or doc.stem
    today = dt.date.today().isoformat()
    fm = (
        "---\n"
        "type: note\n"
        "status: active\n"
        f"created: {today}\n"
        f"updated: {today}\n"
        "tags: [source, parsed]\n"
        f'source: "{doc.as_posix()}"\n'
        "---\n\n"
        f"# {title}\n\n"
    )
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(fm + text.rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
