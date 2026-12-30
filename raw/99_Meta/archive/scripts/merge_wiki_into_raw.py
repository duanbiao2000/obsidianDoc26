#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
merge_wiki_into_raw.py — merge wiki/ into raw/ (option A).

Mapping:
  wiki/concepts/**        -> raw/30_WIKI/concepts/**
  wiki/areas/**           -> raw/02_Areas/** (Area-*.md for the top-level overviews)
  wiki/methods/**         -> raw/30_WIKI/methods/**
  wiki/prompts/**         -> raw/20_Prompts/**
  wiki/meta/guidelines/   -> raw/99_Meta/guidelines/
  wiki/meta/skills/       -> raw/99_Meta/skills/
  wiki/meta/templates/    -> raw/10_Templates/
  wiki/meta/tracking/     -> raw/99_Meta/tracking/
  wiki/meta/quickref/     -> raw/99_Meta/quickref/
  wiki/meta/reports/      -> raw/99_Meta/reports/
  wiki/meta/scripts/      -> raw/99_Meta/scripts/
  wiki/meta/archive/      -> raw/99_Meta/archive/
  wiki/meta/*.md          -> raw/99_Meta/
  wiki/SCHEMA.md          -> raw/99_Meta/SCHEMA.md
  wiki/Architecture.md    -> raw/99_Meta/Architecture.md
  wiki/MOC-Wiki.md        -> raw/30_WIKI/MOC-Wiki.md
  wiki/auckland-voyage.zip-> raw/90_Attachments/auckland-voyage.zip

Collision policy:
  * identical content  -> drop source (git rm), keep target
  * stub target (<2KB, MOC name) -> replace with the incoming file
  * otherwise          -> move to `<name>--legacy.md` (or `<name>--legacy2`, ...) and report

Default is dry-run. Use --apply to execute (git mv, history-preserving).
"""

from __future__ import annotations

import argparse
import filecmp
import subprocess
import sys
from pathlib import Path

ROOT = Path("D:/Vaults/obsidianDoc26")
WIKI = ROOT / "wiki"


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def plan_moves():
    plan = []

    def add(src: Path, dst: Path):
        if src.exists():
            plan.append((src, dst))

    # concepts (all, incl. 90-series folders)
    for p in sorted((WIKI / "concepts").rglob("*")):
        if p.is_file():
            add(p, ROOT / "raw/30_WIKI/concepts" / p.relative_to(WIKI / "concepts"))

    # areas
    add(WIKI / "areas/Career.md", ROOT / "raw/02_Areas/Career/Area-Career.md")
    add(WIKI / "areas/English.md", ROOT / "raw/02_Areas/English/Area-English.md")
    for p in sorted((WIKI / "areas/English").rglob("*")):
        if p.is_file():
            add(p, ROOT / "raw/02_Areas/English" / p.relative_to(WIKI / "areas/English"))

    # methods / prompts
    for p in sorted((WIKI / "methods").rglob("*")):
        if p.is_file():
            add(p, ROOT / "raw/30_WIKI/methods" / p.relative_to(WIKI / "methods"))
    for p in sorted((WIKI / "prompts").rglob("*")):
        if p.is_file():
            add(p, ROOT / "raw/20_Prompts" / p.relative_to(WIKI / "prompts"))

    # meta subdirs
    meta_map = {
        "guidelines": "raw/99_Meta/guidelines",
        "skills": "raw/99_Meta/skills",
        "templates": "raw/10_Templates",
        "tracking": "raw/99_Meta/tracking",
        "quickref": "raw/99_Meta/quickref",
        "reports": "raw/99_Meta/reports",
        "scripts": "raw/99_Meta/scripts",
        "archive": "raw/99_Meta/archive",
    }
    for sub, dest in meta_map.items():
        d = WIKI / "meta" / sub
        if not d.exists():
            continue
        for p in sorted(d.rglob("*")):
            if p.is_file():
                add(p, ROOT / dest / p.relative_to(d))

    # meta root files (MOC-PKM is handled by the stub-replacement rule above)
    for p in sorted((WIKI / "meta").glob("*.md")):
        if p.name == "MOC-PKM.md":
            continue
        add(p, ROOT / "raw/99_Meta" / p.name)

    # special: newer SOP wins; old draft archived
    add(WIKI / "meta/guidelines/Karpathy-LLM-Wiki-Conversion-SOP.md",
        ROOT / "raw/99_Meta/guidelines/Karpathy-LLM-Wiki-Conversion-SOP.md")
    old = ROOT / "raw/99_Meta/Karpathy-LLM-Wiki-Conversion-SOP.md"
    if old.exists():
        plan.append((old, ROOT / "raw/99_Meta/archive/Karpathy-LLM-Wiki-Conversion-SOP-draft-v1.0.md"))

    # real MOC replaces the empty stub
    add(WIKI / "meta/MOC-PKM.md", ROOT / "raw/02_Areas/PKM/MOC-PKM.md")

    # root wiki docs
    add(WIKI / "SCHEMA.md", ROOT / "raw/99_Meta/SCHEMA.md")
    add(WIKI / "Architecture.md", ROOT / "raw/99_Meta/Architecture.md")
    add(WIKI / "MOC-Wiki.md", ROOT / "raw/30_WIKI/MOC-Wiki.md")
    add(WIKI / "auckland-voyage.zip", ROOT / "raw/90_Attachments/auckland-voyage.zip")

    # dedupe plan entries
    seen = set()
    out = []
    for s, d in plan:
        k = (str(s), str(d))
        if k not in seen:
            seen.add(k)
            out.append((s, d))
    return out


def unique_dst(dst: Path) -> Path:
    if not dst.exists():
        return dst
    stem, suffix = dst.stem, dst.suffix
    i = 2
    while True:
        cand = dst.with_name(f"{stem}--legacy{i}{suffix}")
        if not cand.exists():
            return cand
        i += 1


def git(*args: str) -> tuple[bool, str]:
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return p.returncode == 0, (p.stdout + p.stderr).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="execute the merge (git mv)")
    args = ap.parse_args()

    plan = plan_moves()
    print(f"planned moves: {len(plan)}")
    collisions, identical, replaced, moved, missing = [], [], [], [], []

    for src, dst in plan:
        if not src.exists():
            missing.append(rel(src))
            continue
        if dst.exists():
            if filecmp.cmp(src, dst, shallow=False):
                identical.append((rel(src), rel(dst)))
                continue
            if "MOC" in dst.name and dst.stat().st_size < 2000:
                replaced.append((rel(src), rel(dst)))
                if args.apply:
                    ok, msg = git("mv", "-f", str(src), str(dst))
                    if not ok:
                        print("GIT MV FAILED:", rel(src), msg)
                    else:
                        moved.append(rel(src))
                continue
            dst2 = unique_dst(dst)
            collisions.append((rel(src), rel(dst2)))
            if args.apply:
                dst2.parent.mkdir(parents=True, exist_ok=True)
                ok, msg = git("mv", str(src), str(dst2))
                if not ok:
                    print("GIT MV FAILED:", rel(src), msg)
                else:
                    moved.append(rel(src))
            continue
        if args.apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            ok, msg = git("mv", str(src), str(dst))
            if not ok:
                print("GIT MV FAILED:", rel(src), msg)
            else:
                moved.append(rel(src))
        else:
            moved.append(rel(src))

    print("\n-- summary " + "--" * 30)
    print(f"moved/planned: {len(moved)}")
    print(f"identical duplicates (source removed): {len(identical)}")
    for s, d in identical[:20]:
        print(f"  = {s}  ->  {d}")
    print(f"replaced stubs: {len(replaced)}")
    for s, d in replaced:
        print(f"  ^ {s}  ->  {d}")
    print(f"renamed on collision: {len(collisions)}")
    for s, d in collisions[:40]:
        print(f"  > {s}  ->  {d}")
    if missing:
        print(f"missing sources: {len(missing)}")
        for s in missing[:20]:
            print(f"  ? {s}")

    if not args.apply:
        print("\nDRY RUN. Re-run with --apply to execute.")
        return 0

    # remove wiki/ and any now-empty subdirectories
    if WIKI.exists():
        dirs = sorted([p for p in WIKI.rglob("*") if p.is_dir()], key=lambda p: len(p.parts), reverse=True)
        for d in dirs:
            try:
                if not any(d.iterdir()):
                    d.rmdir()
            except OSError:
                pass
        try:
            if not any(WIKI.iterdir()):
                WIKI.rmdir()
                print("removed empty wiki/")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())