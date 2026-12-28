#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_vault_tree.py — generate a stable, reviewable directory inventory of an Obsidian vault.

Outputs (default: <vault>/raw/99_Meta/reports/):
    vault-structure-3level-<YYYY-MM-DD>.md   overview: directories up to 3 levels + their files
    vault-structure-full-<YYYY-MM-DD>.md     full depth, all filenames, + .trash appendix
    (for --levels N != 3 the overview is named vault-structure-L<N>-<date>.md)

Usage:
    python3 gen_vault_tree.py
    python3 gen_vault_tree.py --levels 3 --stdout
    python3 gen_vault_tree.py --vault "D:/Vaults/obsidianDoc26" --out-dir "D:/Vaults/.../reports"
    python3 gen_vault_tree.py --no-full          # only the overview
    python3 gen_vault_tree.py --no-trash          # omit the .trash appendix

Defaults:
    vault  = auto-detect from this file's location (<vault>/raw/99_Meta/scripts/)
    levels = 3
    date   = today (local)
    out    = <vault>/raw/99_Meta/reports

Design notes:
    * "level" = directory depth (root = 0). Files directly in a directory at that level
      are included, so a 3-level report shows root/L1/L2/L3 directories and their files.
    * Tool/state directories (.git, .obsidian, .claude*, .agents, .opencode, .omo,
      .sisyphus, .agent-state, .copilot) are excluded from content counts.
    * .trash is reported in a separate appendix (not part of the approval tree).
    * Read-only: the script never modifies vault content.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from datetime import date
from pathlib import Path

TOOL_DIRS = {
    ".git", ".obsidian", ".omo", ".sisyphus", ".agent-state", "__pycache__",
    ".claude", ".claude-skills", ".opencode", ".agents", ".copilot",
}
TRASH = ".trash"
# Generated reports must not include themselves in the inventory (keeps counts stable).
GEN_REPORT_RE = re.compile(
    r"vault-structure-(?:3level|L\d+)-.*\.md$|^vault-structure-full-.*\.md$"
)


def collect_entries(root: Path, exclude: set[str]) -> dict[tuple, dict]:
    """Return {dir_tuple: {'files': [names], 'dirs': [names]}}, sorted."""
    entries: dict[tuple, dict] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        rel = Path(dirpath).relative_to(root)
        if any(p in exclude for p in rel.parts):
            dirnames[:] = []
            continue
        key = tuple(rel.parts)
        e = entries.setdefault(key, {"files": [], "dirs": []})
        for f in filenames:
            if f.endswith(".pyc") or GEN_REPORT_RE.match(f):
                continue
            e["files"].append(f)
        for d in dirnames:
            if d not in exclude:
                e["dirs"].append(d)
    for e in entries.values():
        e["files"].sort(key=str.lower)
        e["dirs"].sort(key=str.lower)
    return entries


def count_files(entries: dict, dir_tuple: tuple) -> int:
    """Recursive file count under a directory (inclusive)."""
    total = len(entries.get(dir_tuple, {"files": []})["files"])
    for d in entries.get(dir_tuple, {"dirs": []})["dirs"]:
        total += count_files(entries, dir_tuple + (d,))
    return total


def render_tree(entries: dict, dir_tuple: tuple = (), prefix: str = "",
                max_depth: int | None = None, include_files: bool = True) -> list[str]:
    """Render a subtree. max_depth=None means full depth.

    At max_depth, files in that directory are shown but subdirectories are not expanded.
    """
    e = entries.get(dir_tuple, {"files": [], "dirs": []})
    depth = len(dir_tuple)
    deepest = max_depth is not None and depth >= max_depth

    entries_list: list[tuple[str, str]] = []
    if include_files:
        entries_list += [("f", f) for f in e["files"]]
    if not deepest:
        entries_list += [("d", d) for d in e["dirs"]]
    # directories first, then files; each group is already sorted case-insensitively
    entries_list.sort(key=lambda t: (t[0] != "d", t[1].lower()))

    lines: list[str] = []
    for i, (kind, name) in enumerate(entries_list):
        last = i == len(entries_list) - 1
        branch = "└── " if last else "├── "
        child_prefix = prefix + ("    " if last else "│   ")
        if kind == "d":
            child_dir = dir_tuple + (name,)
            lines.append(f"{prefix}{branch}{name}/  [{count_files(entries, child_dir)} files]")
            if not deepest:
                lines.extend(render_tree(entries, child_dir, child_prefix, max_depth, include_files))
        else:
            lines.append(f"{prefix}{branch}{name}")
    return lines


def trash_files(root: Path) -> list[str]:
    out = []
    trash = root / TRASH
    if not trash.is_dir():
        return out
    for dirpath, _, filenames in os.walk(trash):
        for f in filenames:
            out.append((Path(dirpath).relative_to(trash) / f).as_posix())
    return sorted(out, key=str.lower)


def header(date_str: str, total_files: int, levels: int,
           include_trash: bool, vault: Path) -> list[str]:
    return [
        "# 仓库目录：结构报告",
        "",
        f"- 生成：{date_str}",
        "- 脚本：`gen_vault_tree.py`（只读，可重复运行）",
        f"- 范围：`{vault}`；排除 `.git`、`.obsidian` 及 agent/工具状态目录"
        "（`.claude*`、`.agents`、`.opencode`、`.omo`、`.sisyphus`、`.agent-state`、`.copilot`）"
        f"{'；.trash 单列附录' if include_trash else ''}",
        f"- 内容文件：**{total_files}** 个（含 `.md`、附件、脚本、zip 等）",
        f"- 概览深度：{levels}（root=0），该深度目录下的直接文件均列出",
        "- 排序：目录在前、文件在后，各组按名称不区分大小写排序",
        "- 格式：`├──` / `└──`；目录后 `[N files]` 为该目录及其子目录的文件总数",
        "",
        "## 0. 给审批模型的提示（可整段粘贴）",
        "",
        "请审查这份仓库结构：(1) 是否存在职责重叠/重复层级；"
        "(2) 哪些目录应合并、拆分或改名；(3) 哪些文件看起来是失效/空文件/临时文件；"
        "(4) 命名是否一致；(5) 提出按优先级排序的修改建议（每条注明路径与理由）。"
        "请先给结论（可按现状使用 / 需小修改 / 需重构），再给建议。",
        "",
        "---",
        "",
    ]


def overview_section(entries: dict, levels: int) -> list[str]:
    return [
        f"## 1. 结构概览（目录深度 {levels}；直接文件均列出）",
        "",
        "```text",
        *render_tree(entries, (), max_depth=levels),
        "```",
        "",
        "---",
        "",
    ]


def full_section(entries: dict) -> list[str]:
    return [
        "## 2. 完整目录（含文件名，全深度）",
        "",
        "```text",
        *render_tree(entries, (), max_depth=None),
        "```",
        "",
        "---",
        "",
    ]


def trash_section(root: Path) -> list[str]:
    files = trash_files(root)
    lines = [
        f"## 3. 附录：.trash（{len(files)} 个文件，仅供核对，不参与审批）",
        "",
        "```text",
    ]
    lines.extend(f".trash/{p}" for p in files)
    lines.extend(["```", "", "---", ""])
    return lines


def no_trash_footer(total: int) -> list[str]:
    return [
        "---",
        "",
        f"主目录列出 {total} 个文件；`.trash` 附录已关闭（--no-trash）。",
        "被排除的工具/状态目录：.git、.obsidian、.claude*、.agents、.opencode、"
        ".omo、.sisyphus、.agent-state、.copilot。",
        "",
    ]


def build_report(root: Path, levels: int, include_full: bool, include_trash: bool,
                 date_str: str) -> tuple[str, int, int]:
    entries = collect_entries(root, TOOL_DIRS | {TRASH})
    total = sum(len(e["files"]) for e in entries.values())
    tcount = len(trash_files(root)) if include_trash else 0

    parts = header(date_str, total, levels, include_trash, root)
    parts.extend(overview_section(entries, levels))
    if include_full:
        parts.extend(full_section(entries))
    if include_trash:
        parts.extend(trash_section(root))
    else:
        parts.extend(no_trash_footer(total))
    return "\n".join(parts), total, tcount


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate a stable vault directory inventory (read-only).")
    ap.add_argument("--vault", default=None, help="vault root (default: auto-detect from script location)")
    ap.add_argument("--out-dir", default=None, help="output dir (default: <vault>/raw/99_Meta/reports)")
    ap.add_argument("--date", default=None, help="YYYY-MM-DD (default: today)")
    ap.add_argument("--levels", type=int, default=3, help="directory depth for the overview (default: 3)")
    ap.add_argument("--no-full", action="store_true", help="only generate the overview")
    ap.add_argument("--no-trash", action="store_true", help="omit the .trash appendix")
    ap.add_argument("--stdout", action="store_true", help="print the overview to stdout instead of writing")
    ap.add_argument("--quiet", action="store_true", help="only print output paths")
    args = ap.parse_args()

    script = Path(__file__).resolve()
    root = Path(args.vault) if args.vault else script.parents[3]
    if not root.is_dir():
        print(f"vault not found: {root}", file=sys.stderr)
        return 2

    date_str = args.date or date.today().isoformat()
    out_dir = Path(args.out_dir) if args.out_dir else root / "raw/99_Meta/reports"
    out_dir.mkdir(parents=True, exist_ok=True)

    include_full = not args.no_full
    include_trash = not args.no_trash
    suffix = "3level" if args.levels == 3 else f"L{args.levels}"
    three_path = out_dir / f"vault-structure-{suffix}-{date_str}.md"
    full_path = out_dir / f"vault-structure-full-{date_str}.md"

    three_text, total, tcount = build_report(
        root, args.levels, include_full=False, include_trash=include_trash, date_str=date_str)
    if include_full:
        three_text += (
            f"\n> 完整全深度版本：`{full_path.name}`（含全部文件名"
            f"{' 与 .trash 附录' if include_trash else ''}）。\n"
        )

    if args.stdout:
        print(three_text)
        return 0

    three_path.write_text(three_text, encoding="utf-8", newline="\n")
    written = [three_path]
    if include_full:
        full_text, _, _ = build_report(
            root, args.levels, include_full=True, include_trash=include_trash, date_str=date_str)
        full_path.write_text(full_text, encoding="utf-8", newline="\n")
        written.append(full_path)

    if not args.quiet:
        print(f"vault: {root}")
        print(f"content files: {total}" + (f" (+ .trash {tcount})" if include_trash else ""))
        for p in written:
            n_lines = len(p.read_text(encoding="utf-8").splitlines())
            print(f"written: {p}  ({p.stat().st_size:,} bytes, {n_lines} lines)")
    else:
        for p in written:
            print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())