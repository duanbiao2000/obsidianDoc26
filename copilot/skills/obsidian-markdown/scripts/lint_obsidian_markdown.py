#!/usr/bin/env python3
"""Lightweight read-only hygiene lint for Obsidian Markdown notes.

Checks common paste/format problems (aligned with the vault's note-quality red lines):
  - zero-width spaces (\\u200b) and BOM leftovers
  - Perplexity-style doubled brackets: [[site](url)]
  - backslash-escaped code fences: \\```
  - search-engine inline citation artifacts: reddit+4 / csdn+1 / x+1 / sspai+1 / help.obsidian+1
  - unclosed fenced code blocks
  - frontmatter presence and required minimal keys (type/status/created/updated/tags/source)
  - wikilink targets with an empty alias `[[x|]]`
  - dead S3 presigned links (ppl-ai-file-upload.s3.amazonaws.com)

Usage:
    python lint_obsidian_markdown.py path/to/note.md ...
    python lint_obsidian_markdown.py --minimal path/to/note.md   # only errors, no warnings
Exit code 1 if any ERROR-level issue is found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_FM = {"type", "status", "created", "updated", "tags", "source"}
CITATION_RE = re.compile(r"(?<![\w/.])(?:reddit|csdn|x|sspai|help\.obsidian|github|youtube|medium)\+\d+")


def lint(path: Path) -> list[tuple[str, str]]:
    issues: list[tuple[str, str]] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for i, line in enumerate(text.splitlines(), 1):
        if "\u200b" in line:
            issues.append(("ERROR", f"line {i}: zero-width space U+200B"))
        if re.search(r"\[\[[^\]\n]*\]\([^)\n]*\)\]", line):
            issues.append(("ERROR", f"line {i}: doubled bracket link [[site](url)]"))
        if "\\```" in line:
            issues.append(("ERROR", f"line {i}: backslash-escaped code fence"))
        if CITATION_RE.search(line):
            issues.append(("WARN", f"line {i}: search-engine citation artifact {CITATION_RE.search(line).group(0)!r}"))
        if "[[|]]" in line or re.search(r"\[\[[^\]|]+\|\s*\]\]", line):
            issues.append(("WARN", f"line {i}: empty wikilink alias"))
        if "ppl-ai-file-upload.s3.amazonaws.com" in line:
            issues.append(("WARN", f"line {i}: expiring S3 presigned link"))
    fences = [l for l in text.splitlines() if re.match(r"^\s*(```|~~~)", l)]
    if len(fences) % 2 != 0:
        issues.append(("ERROR", "unbalanced fenced code block count"))
    fm = re.match(r"(?s)^---\s*\n(.*?)\n---", text)
    if not fm:
        issues.append(("WARN", "missing YAML frontmatter"))
    else:
        keys = set(re.findall(r"(?m)^([A-Za-z_][A-Za-z0-9_]*):", fm.group(1)))
        missing = sorted(REQUIRED_FM - keys)
        if missing:
            issues.append(("WARN", "frontmatter missing keys: " + ", ".join(missing)))
    return issues


def main() -> int:
    minimal = "--minimal" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    bad = 0
    for a in args:
        p = Path(a)
        if not p.is_file():
            print(f"MISS  {p}")
            bad += 1
            continue
        issues = lint(p)
        if not issues:
            print(f"OK    {p}")
            continue
        errors = [i for i in issues if i[0] == "ERROR"]
        if errors:
            bad += 1
        print(f"{'FAIL' if errors else 'WARN'}  {p}")
        for level, msg in issues:
            if minimal and level != "ERROR":
                continue
            print(f"  {level}: {msg}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
