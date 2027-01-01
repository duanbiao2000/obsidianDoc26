#!/usr/bin/env python3
"""Lightweight structural lint for Obsidian Bases (.base) files, read-only.

No third-party dependency (no PyYAML). Checks:
  - tabs / unbalanced quotes / unknown top-level keys
  - views is a non-empty list; each view has a valid type and a name
  - formula references (formula.X) point to declared formulas
  - filter/warning on empty formulas values

Usage:
    python validate_base.py                 # scan <vault>/raw/**/*.base
    python validate_base.py path/to/x.base ...
Exit code 1 when errors are found (warnings do not fail).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

TOP_KEYS = {"filters", "formulas", "properties", "summaries", "views"}
VIEW_TYPES = {"table", "cards", "list", "map"}
BUILTIN_PREFIXES = ("file.", "note.", "formula.", "this.", "date(", "today(", "now(", "duration(", "link(", "if(", "list(", "number(", "string(", "html(", "image(", "icon(", "max(", "min(", "choice(", "random(", "regexreplace(", "replace(", "contains(", "lower(", "upper(", "trim(", "split(", "slice(", "length(", "sort(", "unique(", "map(", "filter(", "reduce(", "average(", "sum(")


def lint(path: Path) -> tuple[list[str], list[str]]:
    errs: list[str] = []
    warns: list[str] = []
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines:
        return ["empty file"], []
    if "\t" in text:
        errs.append("contains tab characters (YAML requires spaces)")
    if not text.lstrip().startswith(("filters:", "formulas:", "properties:", "summaries:", "views:")):
        errs.append("does not start with a known top-level key")
    top: list[tuple[int, str]] = []
    for i, line in enumerate(lines, 1):
        if line and not line[0].isspace() and not line.startswith("#") and ":" in line:
            key = line.split(":", 1)[0].strip()
            top.append((i, key))
            if key not in TOP_KEYS:
                warns.append(f"line {i}: unknown top-level key {key!r}")
        if line.count('"') % 2 or (line.count("'") - line.count("''")) % 2:
            warns.append(f"line {i}: unbalanced quote")
    keys = [k for _, k in top]
    if "views" not in keys:
        errs.append("missing required top-level `views`")
    if "formulas" not in keys:
        warns.append("no formulas block")
    # formulas keys (direct children under formulas:)
    formula_keys: set[str] = set()
    in_formulas = False
    for line in lines:
        if line and not line[0].isspace():
            in_formulas = line.split(":", 1)[0].strip() == "formulas"
            continue
        if in_formulas:
            m = re.match(r"^  ([A-Za-z_][A-Za-z0-9_]*):", line)
            if m:
                formula_keys.add(m.group(1))
    # formula refs
    for i, line in enumerate(lines, 1):
        for ref in re.findall(r"formula\.([A-Za-z_][A-Za-z0-9_]*)", line):
            if ref not in formula_keys and "formula." + ref not in ("formula.",):
                warns.append(f"line {i}: formula.{ref} not declared under formulas")
    # views blocks
    view_items: list[dict[str, object]] = []
    in_views = False
    cur: dict[str, object] | None = None
    for i, line in enumerate(lines, 1):
        if line and not line[0].isspace():
            in_views = line.split(":", 1)[0].strip() == "views"
            continue
        if not in_views:
            continue
        if re.match(r"^\s*-\s+", line) and not line.startswith("      "):
            cur = {"_line": i, "type": None, "name": None}
            view_items.append(cur)
            rest = line.split("-", 1)[1].strip()
            if ":" in rest:
                k, v = rest.split(":", 1)
                cur[k.strip()] = v.strip().strip("'\"")
        elif cur is not None:
            m = re.match(r"^\s+(type|name):\s*(.+?)\s*$", line)
            if m and cur.get(m.group(1)) is None:
                cur[m.group(1)] = m.group(2).strip("'\"")
    if not view_items:
        errs.append("`views` has no items")
    for v in view_items:
        ln = v["_line"]
        if v.get("type") not in VIEW_TYPES:
            errs.append(f"line {ln}: view missing/invalid type ({v.get('type')!r}); allowed: {sorted(VIEW_TYPES)}")
        if not v.get("name"):
            errs.append(f"line {ln}: view missing name")
    # paren balance on filter/formula expression lines
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("-") or ":" in line:
            expr = line.strip()
            if expr.count("(") != expr.count(")") and not expr.endswith("|"):
                warns.append(f"line {i}: unbalanced parentheses")
    return errs, warns


def main() -> int:
    args = [Path(a) for a in sys.argv[1:]]
    if not args:
        vault_root = Path(__file__).resolve().parents[4]
        args = sorted((vault_root / "raw").rglob("*.base"))
        if not args:
            print("no .base files found under raw/")
            return 0
    bad = 0
    for p in args:
        errs, warns = lint(p)
        if errs:
            bad += 1
            print(f"FAIL {p}")
        else:
            print(f"OK   {p}")
        for e in errs:
            print(f"  ERROR: {e}")
        for w in warns:
            print(f"  warn : {w}")
    print(f"\n{len(args) - bad}/{len(args)} base file(s) valid.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
