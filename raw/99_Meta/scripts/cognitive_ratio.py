#!/usr/bin/env python3
"""Read-only cognitive activity ratio analyzer for obsidianDoc26.

Classifies Vault activity inside a configurable date window (default: last 7 days)
into BUILDING / OUTPUT / INPUT / AREA_OTHER / ARCHIVE, aligned with
`raw/02_Areas/PKM/认知熵增管理系统.md` and `输出基础设施过剩与内容生产缺失.md`.

Uses Python standard library only. Read-only: never modifies Vault files.
Note: Measures Vault file churn (files & git line churn), NOT offline audio
recording, paper reading, or Notion / E-drive work time.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

BUCKETS = ("OUTPUT", "INPUT", "BUILDING", "AREA_OTHER", "ARCHIVE")
BUCKET_LABELS = {
    "OUTPUT": "OUTPUT（产出 / 决策 / 反思 / 原子）",
    "INPUT": "INPUT（阅读 / 收藏 / 资源 / 捕获）",
    "BUILDING": "BUILDING（系统 / 工具 / 模板 / 规则 / WIKI）",
    "AREA_OTHER": "AREA_OTHER（长期领域整理）",
    "ARCHIVE": "ARCHIVE（归档）",
}


def is_generated_snapshot(rel_posix: str) -> bool:
    """Return True for regenerable report snapshots excluded by --exclude-generated."""
    p = rel_posix.replace("\\", "/")
    while p.startswith("./"):
        p = p[2:]
    return (
        p.startswith("raw/99_Meta/reports/vault-structure-")
        or p.startswith("raw/99_Meta/reports/vault-audit-")
    ) and p.endswith(".md")


def find_vault_root(explicit: str | None) -> Path:
    if explicit:
        root = Path(explicit).resolve()
    else:
        root = Path(__file__).resolve().parents[3]
    if not (root / "raw").is_dir():
        print(f"error: vault root does not contain 'raw/': {root}", file=sys.stderr)
        sys.exit(2)
    return root


def classify_path(rel_posix: str) -> str | None:
    """Return bucket name for a vault-relative POSIX path, or None to ignore."""
    p = rel_posix.replace("\\", "/")
    while p.startswith("./"):
        p = p[2:]
    if not p or p.startswith("."):
        return None
    top = p.split("/", 1)[0]
    if top in {"copilot", "node_modules"}:
        return None

    name = p.rsplit("/", 1)[-1]
    lower_name = name.lower()

    # Check meta/tooling/MOCs first so maintenance inside project dirs stays BUILDING
    if top in {"AGENTS.md", "CLAUDE.md", "HOME.md", "Dashboard++.md"}:
        return "BUILDING"
    if p.startswith(("raw/99_Meta/", "raw/10_Templates/", "raw/20_Prompts/", "raw/30_WIKI/")):
        return "BUILDING"
    if lower_name.startswith("moc-") or lower_name in {"readme.md", "_index_of_01_inbox.md"}:
        return "BUILDING"

    if p.startswith("raw/04_Archive/"):
        return "ARCHIVE"
    if p.startswith(("01_Inbox/", "raw/03_Resources/")):
        return "INPUT"
    if p.startswith((
        "raw/01_Projects/",
        "raw/05_Journals/Daily/",
        "raw/05_Journals/Reflection/",
        "raw/02_Areas/Atomic/",
    )) or p == "ME.md":
        return "OUTPUT"
    if p.startswith("raw/02_Areas/"):
        return "AREA_OTHER"
    return None


def parse_window(days: int, since_s: str | None, until_s: str | None) -> tuple[dt.date, dt.date]:
    today = dt.date.today()
    if since_s or until_s:
        try:
            since = dt.date.fromisoformat(since_s) if since_s else today - dt.timedelta(days=days - 1)
            until = dt.date.fromisoformat(until_s) if until_s else today
        except ValueError as exc:
            print(f"error: invalid date format (use YYYY-MM-DD): {exc}", file=sys.stderr)
            sys.exit(2)
        if since > until:
            print(f"error: --since ({since}) must be <= --until ({until})", file=sys.stderr)
            sys.exit(2)
        return since, until
    if days < 1:
        print("error: --days must be >= 1", file=sys.stderr)
        sys.exit(2)
    return today - dt.timedelta(days=days - 1), today


def collect_from_git(
    vault: Path, since: dt.date, until: dt.date, exclude_generated: bool = False
) -> tuple[dict[str, dict], int, int]:
    since_arg = f"{since.isoformat()} 00:00:00"
    until_arg = f"{until.isoformat()} 23:59:59"
    cmd = [
        "git",
        "-c", "core.fsmonitor=false",
        "-c", "core.quotepath=false",
        "-C", str(vault),
        "log",
        f"--since={since_arg}",
        f"--until={until_arg}",
        "--numstat",
        "--pretty=format:",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0:
        print(f"error: git log failed: {res.stderr.strip()}", file=sys.stderr)
        sys.exit(2)

    file_churn: dict[str, int] = defaultdict(int)
    file_commits: dict[str, int] = defaultdict(int)
    excluded_files: set[str] = set()
    excluded_weight = 0
    for raw_line in res.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) < 3:
            continue
        added_s, deleted_s, path = parts[0], parts[1], parts[2]
        # Skip rename shorthand paths containing "=>" conservatively via target extraction
        if "=>" in path:
            if "{" in path and "}" in path:
                prefix, rest = path.split("{", 1)
                mid, suffix = rest.split("}", 1)
                path = f"{prefix}{mid.split('=>', 1)[1].strip()}{suffix}".replace("//", "/")
            else:
                path = path.split("=>", 1)[1].strip()
        if classify_path(path) is None:
            continue
        added = 0 if added_s == "-" else int(added_s)
        deleted = 0 if deleted_s == "-" else int(deleted_s)
        if exclude_generated and is_generated_snapshot(path):
            excluded_files.add(path)
            excluded_weight += added + deleted
            continue
        file_churn[path] += added + deleted
        file_commits[path] += 1

    return _aggregate(file_churn, file_commits), len(excluded_files), excluded_weight


def collect_from_mtime(
    vault: Path, since: dt.date, until: dt.date, exclude_generated: bool = False
) -> tuple[dict[str, dict], int, int]:
    start_ts = dt.datetime.combine(since, dt.time.min).timestamp()
    end_ts = dt.datetime.combine(until, dt.time.max).timestamp()
    file_churn: dict[str, int] = {}
    file_touches: dict[str, int] = {}
    excluded_files = 0
    excluded_weight = 0

    for path in vault.rglob("*"):
        if not path.is_file():
            continue
        try:
            rel = path.relative_to(vault).as_posix()
        except ValueError:
            continue
        if classify_path(rel) is None:
            continue
        try:
            st = path.stat()
        except OSError:
            continue
        if start_ts <= st.st_mtime <= end_ts:
            if exclude_generated and is_generated_snapshot(rel):
                excluded_files += 1
                excluded_weight += st.st_size
                continue
            file_churn[rel] = st.st_size
            file_touches[rel] = 1

    return _aggregate(file_churn, file_touches), excluded_files, excluded_weight


def _aggregate(file_weight: dict[str, int], file_hits: dict[str, int]) -> dict[str, dict]:
    buckets: dict[str, dict] = {
        b: {"files": 0, "weight": 0, "hits": 0, "top_files": []}
        for b in BUCKETS
    }
    grouped: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for rel, weight in file_weight.items():
        b = classify_path(rel)
        if b is None:
            continue
        buckets[b]["files"] += 1
        buckets[b]["weight"] += weight
        buckets[b]["hits"] += file_hits.get(rel, 1)
        grouped[b].append((rel, weight))

    for b in BUCKETS:
        items = sorted(grouped[b], key=lambda x: (-x[1], x[0]))
        buckets[b]["top_files"] = [{"path": p, "weight": w} for p, w in items[:5]]
    return buckets


def build_verdict(pct_by_weight: dict[str, float], total_files: int) -> str:
    if total_files == 0:
        return "ℹ️ 当前时间范围内没有 Vault 文件变动。"
    building = pct_by_weight.get("BUILDING", 0.0)
    inp = pct_by_weight.get("INPUT", 0.0)
    out = pct_by_weight.get("OUTPUT", 0.0)
    if building >= 45.0:
        return "⚠️ 警告：BUILDING 占比偏高（疑似“造系统回避执行”），建议冻结结构修改、切回 30 分钟最小闭环产出。"
    if inp >= 50.0 and out < 25.0:
        return "⚠️ 提醒：INPUT 偏重、OUTPUT 偏轻，触发「收藏不等于学习」闸门：每条输入绑定 3 分钟输出。"
    if out >= 40.0:
        return "✅ 状态健康：OUTPUT 占主导，保持当前节奏。"
    return "ℹ️ 分布较均衡，建议结合线下真实产出（录音 / 阅读 / Notion 行动）综合判断。"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analyze Vault cognitive activity ratios (default: last 7 days)."
    )
    parser.add_argument("--days", type=int, default=7, help="Rolling window in days (default: 7)")
    parser.add_argument("--since", type=str, default=None, help="Start date YYYY-MM-DD (inclusive)")
    parser.add_argument("--until", type=str, default=None, help="End date YYYY-MM-DD (inclusive)")
    parser.add_argument(
        "--source",
        choices=("git", "mtime"),
        default="git",
        help="Data source: 'git' line churn (default) or filesystem 'mtime' bytes",
    )
    parser.add_argument("--vault", type=str, default=None, help="Override Vault root path")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of Markdown table")
    parser.add_argument("--show-files", action="store_true", help="List top 5 files per bucket")
    parser.add_argument(
        "--exclude-generated",
        action="store_true",
        help="Exclude regenerable report snapshots (vault-structure-*.md / vault-audit-*.md)",
    )
    args = parser.parse_args()

    vault = find_vault_root(args.vault)
    since, until = parse_window(args.days, args.since, args.until)
    if args.source == "git":
        data, excluded_files, excluded_weight = collect_from_git(
            vault, since, until, exclude_generated=args.exclude_generated
        )
    else:
        data, excluded_files, excluded_weight = collect_from_mtime(
            vault, since, until, exclude_generated=args.exclude_generated
        )

    total_files = sum(data[b]["files"] for b in BUCKETS)
    total_weight = sum(data[b]["weight"] for b in BUCKETS)
    pct_files = {b: (data[b]["files"] * 100.0 / total_files if total_files else 0.0) for b in BUCKETS}
    pct_weight = {b: (data[b]["weight"] * 100.0 / total_weight if total_weight else 0.0) for b in BUCKETS}
    verdict = build_verdict(pct_weight, total_files)
    weight_unit = "改动行数" if args.source == "git" else "文件字节"

    if args.json:
        payload = {
            "vault": str(vault),
            "since": since.isoformat(),
            "until": until.isoformat(),
            "days": (until - since).days + 1,
            "source": args.source,
            "weight_unit": weight_unit,
            "exclude_generated": args.exclude_generated,
            "excluded_files": excluded_files,
            "excluded_weight": excluded_weight,
            "total_files": total_files,
            "total_weight": total_weight,
            "buckets": {
                b: {
                    **data[b],
                    "pct_files": round(pct_files[b], 1),
                    "pct_weight": round(pct_weight[b], 1),
                }
                for b in BUCKETS
            },
            "verdict": verdict,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    span_days = (until - since).days + 1
    print(f"# 认知投入占比快照（{since.isoformat()} ~ {until.isoformat()}，共 {span_days} 天）")
    filter_note = (
        f" | 过滤：已排除生成快照 {excluded_files} 文件 / {excluded_weight:,} {weight_unit}"
        if args.exclude_generated
        else ""
    )
    print(f"数据源：`{args.source}`（权重口径：{weight_unit}） | 变动文件总数：**{total_files}**{filter_note}\n")
    print(f"| 分类 | 文件数 | 文件占比 | {weight_unit} | 权重占比 |")
    print("| :--- | :---: | :---: | :---: | :---: |")
    for b in BUCKETS:
        d = data[b]
        print(
            f"| {BUCKET_LABELS[b]} | {d['files']} | {pct_files[b]:.1f}% | {d['weight']:,} | {pct_weight[b]:.1f}% |"
        )
    print(f"\n**诊断**：{verdict}")

    if args.show_files:
        print("\n## 各分类改动最多的文件（Top 5）")
        for b in BUCKETS:
            tops = data[b]["top_files"]
            if not tops:
                continue
            print(f"\n### {BUCKET_LABELS[b]}")
            for item in tops:
                print(f"- `{item['path']}` ({item['weight']:,})")

    print(
        "\n> 注：仅统计 Vault 文件变动（不能代表线下录音、纸书阅读或 Notion/E 盘工作耗时），用作客观校准镜而非唯一 KPI。"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
