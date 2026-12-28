#!/usr/bin/env python3
"""Find notes in raw/30_WIKI with no inbound or outbound links in vault content."""

import os
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parents[3]
WIKI_ROOT = VAULT_ROOT / "raw" / "30_WIKI"
EXCLUDED_DIRS = {
    ".agent-state", ".agents", ".claude", ".claude-skills", ".copilot",
    ".git", ".obsidian", ".omo", ".opencode", ".sisyphus", ".trash",
    "copilot",
}

# 需要排除的管理类文件关键词
EXCLUDE_KEYWORDS = [
    "MOC-", "INDEX", "Onboarding", "Architecture", 
    "Changelog", "Final-Structure-Guide", "Wiki-Note-Quality-Checklist",
    "Knowledge-Explosion-Constraints", "Knowledge-Explosion-Workflow",
    "MOC-Maintenance-Guide", "Wiki-Architecture"
]

def markdown_sources(vault_root: Path):
    for current, directories, filenames in os.walk(vault_root):
        directories[:] = [
            directory for directory in directories
            if directory.casefold() not in EXCLUDED_DIRS
        ]
        for filename in filenames:
            if filename.lower().endswith(".md"):
                yield Path(current) / filename


def find_orphans(wiki_root: Path = WIKI_ROOT, vault_root: Path = VAULT_ROOT):
    if not wiki_root.is_dir():
        raise FileNotFoundError(f"Wiki directory not found: {wiki_root}")

    all_notes = list(wiki_root.rglob("*.md"))
    notes_by_path = {
        note.relative_to(wiki_root).with_suffix("").as_posix().casefold(): note
        for note in all_notes
    }
    notes_by_stem = {}
    for note in all_notes:
        notes_by_stem.setdefault(note.stem.casefold(), []).append(note)
    linked_notes = set()

    for md_file in markdown_sources(vault_root):
        content = md_file.read_text(encoding="utf-8", errors="replace")
        try:
            source_key = (
                md_file.relative_to(wiki_root)
                .with_suffix("")
                .as_posix()
                .casefold()
            )
        except ValueError:
            source_key = None
        source_note = notes_by_path.get(source_key) if source_key else None

        for raw_target in re.findall(r"\[\[([^\]]+)\]\]", content):
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip().replace("\\", "/")
            if not target:
                continue
            if target.casefold().startswith("raw/30_wiki/"):
                target = target[len("raw/30_WIKI/"):]

            target_path = Path(target)
            candidates = [md_file.parent / target_path, wiki_root / target_path]
            for candidate in candidates:
                variants = [candidate]
                if candidate.suffix.lower() != ".md":
                    variants.insert(0, candidate.with_suffix(".md"))
                for variant in variants:
                    try:
                        key = variant.relative_to(wiki_root).with_suffix("").as_posix().casefold()
                    except ValueError:
                        continue
                    match = notes_by_path.get(key)
                    if match is not None:
                        linked_notes.add(match)
                        if source_note is not None:
                            linked_notes.add(source_note)
                        break
                else:
                    continue
                break
            else:
                matches = notes_by_stem.get(target_path.stem.casefold(), [])
                linked_notes.update(matches)
                if matches and source_note is not None:
                    linked_notes.add(source_note)

    orphans = set(all_notes) - linked_notes

    # 排除管理类文件
    orphans = [
        note.relative_to(wiki_root).with_suffix("").as_posix()
        for note in orphans
        if not any(keyword in note.stem for keyword in EXCLUDE_KEYWORDS)
    ]

    return sorted(orphans)


if __name__ == "__main__":
    try:
        orphans = find_orphans()
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)

    if orphans:
        print("=== 发现孤岛笔记 ===\n")
        for orphan in orphans:
            print(f"- [[{orphan}]]")
        print(f"\n共发现 {len(orphans)} 个孤岛笔记。")
    else:
        print("未发现孤岛笔记。")