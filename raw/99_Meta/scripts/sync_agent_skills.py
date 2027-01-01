#!/usr/bin/env python3
"""Agent skills single-source sync / check.

Source of truth: .agents/skills/
Projections:
  - .opencode/skills/  : all source skills
  - .claude/skills/    : all source skills (non-directory files such as session-namer.md are left alone)
  - copilot/skills/    : Copilot subset only (see COPILOT_SKILLS)

Usage:
  python raw/99_Meta/scripts/sync_agent_skills.py            # read-only check (exit 1 on mismatch)
  python raw/99_Meta/scripts/sync_agent_skills.py --sync     # mirror source -> projections
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / ".agents" / "skills"

COPILOT_SKILLS = {
    "copilot-fetch-x",
    "copilot-web-fetch",
    "copilot-web-search",
    "copilot-youtube-transcript",
    "json-canvas",
    "miyo-parse",
    "miyo-search",
    "obsidian-bases",
    "obsidian-cli",
    "obsidian-markdown",
    "openartifacts-publish",
}

PROJECTIONS = {
    ".opencode/skills": None,
    ".claude/skills": None,
    "copilot/skills": COPILOT_SKILLS,
}

IGNORE_NAMES = {"LICENSE"}  # kept in sync too, listed for clarity
INDEX_PREFIX = "_Index_of_"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def skill_files(skill_dir: Path) -> dict[str, str]:
    """relative posix path -> sha256, excluding Obsidian _Index_of_* files."""
    out: dict[str, str] = {}
    for p in sorted(skill_dir.rglob("*")):
        if p.is_file():
            if p.name.startswith(INDEX_PREFIX):
                continue
            out[p.relative_to(skill_dir).as_posix()] = digest(p)
    return out


def source_skills() -> list[str]:
    return sorted(
        d.name for d in SOURCE.iterdir() if d.is_dir() and (d / "SKILL.md").is_file()
    )


def expected_for(proj: str) -> list[str]:
    src = source_skills()
    subset = PROJECTIONS[proj]
    return src if subset is None else [s for s in src if s in subset]


def check() -> int:
    problems: list[str] = []
    for proj, _ in PROJECTIONS.items():
        target = ROOT / proj
        if not target.is_dir():
            problems.append(f"[missing] {proj}")
            continue
        expected = expected_for(proj)
        for name in expected:
            td = target / name
            if not td.is_dir():
                kind = "broken link/file" if td.exists() else "missing"
                problems.append(f"[{kind}] {proj}/{name}")
                continue
            sf = skill_files(SOURCE / name)
            tf = skill_files(td)
            for rel in sorted(set(sf) | set(tf)):
                if rel not in tf:
                    problems.append(f"[missing] {proj}/{name}/{rel}")
                elif rel not in sf:
                    problems.append(f"[extra] {proj}/{name}/{rel}")
                elif sf[rel] != tf[rel]:
                    problems.append(f"[diff] {proj}/{name}/{rel}")
        for d in sorted(target.iterdir()):
            if d.is_dir() and (d / "SKILL.md").is_file() and d.name not in expected:
                problems.append(f"[stale-skill] {proj}/{d.name}")
    if problems:
        print(f"FAIL: {len(problems)} issue(s)")
        for p in problems:
            print("  " + p)
        return 1
    print(
        f"OK: .agents/skills has {len(source_skills())} skills; "
        f"projections in sync ({', '.join(f'{k}={len(expected_for(k))}' for k in PROJECTIONS)})."
    )
    return 0


def sync() -> int:
    if not SOURCE.is_dir():
        print(f"source not found: {SOURCE}")
        return 1
    for proj in PROJECTIONS:
        target = ROOT / proj
        target.mkdir(parents=True, exist_ok=True)
        expected = expected_for(proj)
        # remove stale skill dirs in projection
        for d in sorted(target.iterdir()):
            if d.is_dir() and (d / "SKILL.md").is_file() and d.name not in expected:
                shutil.rmtree(d)
                print(f"remove stale {proj}/{d.name}")
        # remove stale broken placeholder files named like a skill
        for f in sorted(target.iterdir()):
            if f.is_file() and f.suffix == "" and f.name in source_skills():
                f.unlink()
                print(f"remove stale file {proj}/{f.name}")
        for name in expected:
            src_dir = SOURCE / name
            dst_dir = target / name
            if dst_dir.exists() and not dst_dir.is_dir():
                dst_dir.unlink()
            dst_dir.mkdir(parents=True, exist_ok=True)
            sf = skill_files(src_dir)
            # delete extra files in target (keep _Index_*)
            for p in sorted(dst_dir.rglob("*")):
                if p.is_file():
                    rel = p.relative_to(dst_dir).as_posix()
                    if p.name.startswith(INDEX_PREFIX):
                        continue
                    if rel not in sf:
                        p.unlink()
                        print(f"remove extra {proj}/{name}/{rel}")
            for rel in sorted(sf):
                src = src_dir / rel
                dst = dst_dir / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.is_file() or digest(dst) != sf[rel]:
                    shutil.copyfile(src, dst)
                    print(f"copy {proj}/{name}/{rel}")
    return check()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--sync", action="store_true", help="mirror .agents/skills to projections")
    args = ap.parse_args()
    return sync() if args.sync else check()


if __name__ == "__main__":
    sys.exit(main())
