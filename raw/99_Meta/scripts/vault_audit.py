#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vault_audit.py — Obsidian vault health check (read-only).

Usage:
    python3 vault_audit.py                     # vault = parent of raw/99_Meta/scripts/
    python3 vault_audit.py --vault "D:/Vaults/obsidianDoc26"
    python3 vault_audit.py --report audit.md
    python3 vault_audit.py --json
    python3 vault_audit.py --strict            # exit 1 if P0-class issues found

Checks: inventory, frontmatter coverage, link resolution (notes vs attachments),
ambiguous/missing targets, orphans/floating notes, duplicate basenames & content,
tiny/empty notes, unreferenced attachments, stub MOCs with broad Dataview queries,
config hygiene (.gitignore markers, CRLF, stale paths, empty backups, git trash),
and root-page link health.

Method notes:
  * Link resolution follows Obsidian's order: relative to the source note, then
    vault root, then a unique bare filename. >1 match = ambiguous, not broken.
  * [[Note|Alias]], [[Note#Heading]] and [[#Heading]] are normalized first.
  * Fenced code blocks and inline code are ignored by default (examples/prompts
    contain link syntax that is not a real navigation link). Use --no-code-strip
    to include them.
  * Attachments/PDF anchors are counted separately from broken notes.
  * This is a text scan, not Obsidian's resolver: treat counts as a triage tool,
    then confirm in Obsidian (Graph / Broken links / Unlinked mentions).
"""

from __future__ import annotations

import argparse
import errno
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

TOOL_DIRS = {
    ".git", ".omo", ".sisyphus", ".agent-state", ".claude", "copilot",
    ".claude-skills", ".opencode", ".agents", ".copilot", ".obsidian",
    ".workbuddy-ai",
}
# Outgoing links from templates/prompts/skills are placeholders, and links in
# archived material are historical; skip them when computing the clean baseline.
LINK_NOISE_PREFIXES = (
    ("raw", "10_Templates"),
    ("raw", "20_Prompts"),
    ("raw", "99_Meta", "skills"),
    ("raw", "04_Archive"),
    ("raw", "99_Meta", "archive"),
    ("raw", "01_Projects", "Decision-Profile", "Templates"),
)
STRUCTURAL_DUP_STEMS = {"readme", "skill", "00-总索引-moc"}
IELTS_MATERIALS_PREFIX = ("raw", "01_Projects", "IELTS-Prep", "IELTS-7.5", "materials")
LEGACY_CLEANUP_PATHS = (
    "raw/03_Resources/Tools/Prompts技巧",
    "raw/99_Meta/quickref",
    "raw/99_Meta/Specs",
    "raw/02_Areas/transcript",
    "raw/10_Templates/copilot",
    "raw/99_Meta/pathtree.txt",
)
LEGACY_SCAN_EXCLUDE = (
    ("raw", "04_Archive"),
    ("raw", "99_Meta", "archive"),
    ("raw", "99_Meta", "reports"),
    ("raw", "05_Journals", "Daily"),
)
DATAVIEW_GUIDE_PREFIX = ("raw", "30_WIKI", "Dataview")
NOTE_EXTS = {".md", ".canvas"}
ATT_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf", ".epub", ".zip",
    ".mp3", ".mp4", ".base", ".docx", ".pptx", ".xlsx", ".txt", ".json",
}
CODE_BLOCK_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"(?<!`)`[^`\n]+`(?!`)")
WIKILINK_RE = re.compile(r"\[\[([^\]]*)\]\]")
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


def human(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if abs(n) < 1024 or unit == "GB":
            return f"{n:,.1f}{unit}" if unit != "B" else f"{int(n)}B"
        n /= 1024
    return f"{n:.1f}GB"


def io_path(path: Path) -> str:
    value = os.path.abspath(os.fspath(path))
    if os.name != "nt" or len(value) < 248 or value.startswith("\\\\?\\"):
        return value
    if value.startswith("\\\\"):
        return "\\\\?\\UNC\\" + value[2:]
    return "\\\\?\\" + value


def absolute_path(path: Path) -> Path:
    return Path(os.path.abspath(os.fspath(path)))


def note_stem(name: str) -> str:
    """Strip a trailing .md/.canvas extension only.

    Path.stem would cut at the last dot of names such as
    ``权衡一：准确性 vs. 流利度.md`` and break their link resolution.
    """
    lower = name.lower()
    for ext in NOTE_EXTS:
        if lower.endswith(ext):
            return name[: -len(ext)]
    return name


def path_exists(path: Path) -> bool:
    try:
        os.stat(io_path(path))
        return True
    except FileNotFoundError:
        return False
    except OSError as exc:
        if getattr(exc, "winerror", None) in {123, 161, 267} or exc.errno in {
            errno.EINVAL,
            errno.ENOTDIR,
        }:
            return False
        raise OSError(f"Cannot access vault path {path}: {exc}") from exc


def stat_path(path: Path):
    try:
        return os.stat(io_path(path))
    except OSError as exc:
        raise OSError(f"Cannot stat vault path {path}: {exc}") from exc


def read_bytes(path: Path) -> bytes:
    try:
        with open(io_path(path), "rb") as f:
            return f.read()
    except OSError as exc:
        raise OSError(f"Cannot read vault path {path}: {exc}") from exc


def strip_code(text: str) -> str:
    # Strip CommonMark fenced blocks first (respecting fence length >= 3 so
    # inner ``` blocks inside ```` blocks do not close the outer fence early).
    out_lines = []
    fence_char = ""
    fence_len = 0
    for line in text.splitlines(keepends=True):
        m = re.match(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$", line)
        if not fence_char:
            if m:
                ch = m.group(1)[0]
                if ch == "`" and "`" in m.group(2):
                    out_lines.append(line)
                else:
                    fence_char = ch
                    fence_len = len(m.group(1))
            else:
                out_lines.append(line)
        else:
            if m and m.group(1)[0] == fence_char and len(m.group(1)) >= fence_len and not m.group(2).strip():
                fence_char = ""
                fence_len = 0
    return INLINE_CODE_RE.sub("", "".join(out_lines))


def read_text(path: Path) -> str:
    try:
        with open(io_path(path), encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError as exc:
        raise OSError(f"Cannot read vault path {path}: {exc}") from exc


def walk_files(root: Path, exclude: set[str]):
    for dirpath, dirnames, filenames in os.walk(root):
        rel = Path(dirpath).relative_to(root)
        if any(p in exclude for p in rel.parts):
            dirnames[:] = []
            continue
        dirnames.sort()
        for fn in sorted(filenames):
            yield Path(dirpath) / fn


def split_link(raw: str):
    """Return (target, anchor, alias, is_heading_only)."""
    raw = raw.strip()
    # Obsidian escapes the alias pipe inside Markdown tables: [[target\|alias]]
    if "\\|" in raw:
        raw = raw.replace("\\|", "|")
    if "|" in raw:
        raw = raw.split("|", 1)[0]
    if "#" in raw:
        target, anchor = raw.split("#", 1)
        return target.strip(), anchor.strip(), "", False
    return raw, "", "", False


def is_noise_link_source(rel: Path) -> bool:
    parts = rel.parts
    return any(parts[:len(prefix)] == prefix for prefix in LINK_NOISE_PREFIXES)


class Vault:
    def __init__(self, root: Path, include_code: bool = False, include_noise_links: bool = False):
        self.root = root
        self.include_code = include_code
        self.include_noise_links = include_noise_links
        self.files = list(walk_files(root, TOOL_DIRS))
        self.notes = [p for p in self.files if p.suffix.lower() == ".md"]
        self.canvases = [p for p in self.files if p.suffix.lower() == ".canvas"]
        self.attachments = [p for p in self.files if p.suffix.lower() in ATT_EXTS]
        self.rel = {p: str(p.relative_to(root)) for p in self.files}
        self.by_stem = defaultdict(list)
        self.by_rel = {}
        for p in self.notes:
            self.by_stem[note_stem(p.name).lower()].append(p)
            self.by_rel[str(p.relative_to(root)).lower()] = p
        self.att_by_name = defaultdict(list)
        for p in self.attachments:
            self.att_by_name[p.name.lower()].append(p)
        # .trash is user data, not tool state: count it separately, exclude from content metrics
        self.content_files = [p for p in self.files if ".trash" not in p.relative_to(root).parts]
        self.content_notes = [p for p in self.notes if ".trash" not in p.relative_to(root).parts]
        self.content_attachments = [p for p in self.attachments if ".trash" not in p.relative_to(root).parts]

    # ---- resolution -------------------------------------------------
    def resolve_note(self, src: Path, target: str):
        t = target.strip()
        if not t or t.lower().startswith(("http://", "https://", "mailto:")):
            return None, "external"
        # strip anchor/alias already handled by caller for links; here be safe
        if "|" in t:
            t = t.split("|", 1)[0].strip()
        if "#" in t:
            t = t.split("#", 1)[0].strip()
        if not t:
            return None, "heading-only"
        cands = [src.parent / t, self.root / t]
        for cand in cands:
            if path_exists(cand) and cand.suffix.lower() in NOTE_EXTS:
                resolved = absolute_path(cand)
                if resolved in self.rel:
                    return resolved, "ok"
                return None, "out-of-scope"
        # no extension -> try .md / .canvas
        b = Path(t)
        has_note_ext = t.lower().endswith((".md", ".canvas"))
        if not has_note_ext:
            for ext in (".md", ".canvas"):
                for base in (src.parent, self.root):
                    c = base / (t + ext)
                    if path_exists(c) and c.suffix.lower() in NOTE_EXTS:
                        resolved = absolute_path(c)
                        if resolved in self.rel:
                            return resolved, "ok"
                        return None, "out-of-scope"
        stem = note_stem(t).lower()
        hits = self.by_stem.get(stem, [])
        if len(hits) == 1:
            return hits[0].resolve(), "ok"
        if len(hits) > 1:
            return None, f"ambiguous:{len(hits)}"
        return None, "missing"

    def resolve_attachment(self, src: Path, target: str):
        t = target.split("#", 1)[0].split("|", 1)[0].strip()
        if t.startswith("<") and t.endswith(">"):
            t = t[1:-1].strip()
        if not t:
            return None, "heading-only"
        if t.lower().startswith(("http://", "https://", "data:")):
            return None, "external"
        for base in (src.parent, self.root):
            cand = base / t
            if path_exists(cand):
                return absolute_path(cand), "ok"
        hits = self.att_by_name.get(Path(t).name.lower(), [])
        if len(hits) == 1:
            return hits[0].resolve(), "ok"
        if hits:
            return hits[0].resolve(), "ok"
        return None, "missing"

    # ---- link scan --------------------------------------------------
    def scan_links(self):
        total = ok = missing = ambiguous = heading_only = external = out_of_scope = 0
        att_refs = att_missing = 0
        missing_by_target = Counter()
        missing_examples = {}
        missing_by_folder = Counter()
        ambiguous_list = []
        unresolved_attachments = []
        outgoing = defaultdict(set)   # src rel -> set(dst rel)
        inbound = Counter()           # dst rel -> count
        noise_notes_skipped = 0

        for n in self.content_notes:
            if not self.include_noise_links and is_noise_link_source(n.relative_to(self.root)):
                noise_notes_skipped += 1
                continue
            text = read_text(n)
            if not self.include_code:
                text = strip_code(text)
            src_rel = self.rel[n]
            for m in WIKILINK_RE.finditer(text):
                total += 1
                target, anchor, _, _ = split_link(m.group(1))
                if not target:
                    heading_only += 1
                    continue
                if target.lower().startswith(("http://", "https://", "mailto:")):
                    external += 1
                    continue
                if Path(target).suffix.lower() in ATT_EXTS:
                    att_refs += 1
                    resolved, why = self.resolve_attachment(n, target)
                    if why in ("ok", "external"):
                        pass
                    else:
                        att_missing += 1
                        unresolved_attachments.append((src_rel, m.group(1)))
                    continue
                resolved, why = self.resolve_note(n, target)
                if why == "ok":
                    ok += 1
                    dst = self.rel[resolved]
                    outgoing[src_rel].add(dst)
                    inbound[dst] += 1
                elif why == "out-of-scope":
                    out_of_scope += 1
                elif why.startswith("ambiguous"):
                    ambiguous += 1
                    ambiguous_list.append((src_rel, m.group(1), why))
                else:
                    missing += 1
                    missing_by_folder[str(Path(src_rel).parent)] += 1
                    key = re.sub(r"\.(md|canvas)$", "", target, flags=re.I).lower()
                    missing_by_target[key] += 1
                    missing_examples.setdefault(key, (src_rel, m.group(1)))
            for m in MD_IMAGE_RE.finditer(text):
                att_refs += 1
                resolved, why = self.resolve_attachment(n, m.group(1))
                if why not in ("ok", "external"):
                    att_missing += 1
                    unresolved_attachments.append((src_rel, m.group(1)))

        return {
            "total": total, "ok": ok, "missing": missing, "ambiguous": ambiguous,
            "heading_only": heading_only, "external": external, "out_of_scope": out_of_scope,
            "attachments_refs": att_refs, "attachments_missing": att_missing,
            "missing_by_target": missing_by_target,
            "missing_examples": missing_examples,
            "missing_by_folder": missing_by_folder,
            "ambiguous_list": ambiguous_list,
            "unresolved_attachments": unresolved_attachments,
            "noise_notes_skipped": noise_notes_skipped,
            "outgoing": outgoing, "inbound": inbound,
        }

    # ---- structure --------------------------------------------------
    def inventory(self):
        by_top = Counter()
        size_by_top = Counter()
        for p in self.files:
            top = p.relative_to(self.root).parts[0] if len(p.relative_to(self.root).parts) > 1 else "(root)"
            by_top[top] += 1
            size_by_top[top] += stat_path(p).st_size
        return by_top, size_by_top

    def frontmatter(self):
        with_fm = without = 0
        keys = Counter()
        for n in self.content_notes:
            text = read_text(n)
            if text.startswith("---"):
                end = text.find("\n---", 3)
                if end != -1:
                    with_fm += 1
                    for line in text[3:end].splitlines():
                        if ":" in line and not line.strip().startswith("#"):
                            k = line.split(":", 1)[0].strip()
                            if re.match(r"^[A-Za-z0-9_\-]+$", k):
                                keys[k] += 1
                    continue
            without += 1
        return with_fm, without, keys

    def duplicates(self):
        hashes = defaultdict(list)
        for n in self.content_notes:
            h = hashlib.sha1(read_bytes(n)).hexdigest()
            hashes[h].append(n)
        exact = {h: v for h, v in hashes.items() if len(v) > 1}
        stems = defaultdict(list)
        for n in self.content_notes:
            stems[n.stem.lower()].append(n)
        dup_names = {k: v for k, v in stems.items() if len(v) > 1}
        semantic_dup_names = {}
        for k, group in dup_names.items():
            if k in STRUCTURAL_DUP_STEMS:
                continue
            non_ielts = [p for p in group if p.relative_to(self.root).parts[:len(IELTS_MATERIALS_PREFIX)] != IELTS_MATERIALS_PREFIX]
            if len(non_ielts) <= 1 and len(non_ielts) < len(group):
                continue
            semantic_dup_names[k] = group
        return exact, dup_names, semantic_dup_names

    def topology(self, links):
        inbound, outgoing = links["inbound"], links["outgoing"]
        orphans, floating = [], []
        for n in self.content_notes:
            r = self.rel[n]
            has_in = inbound.get(r, 0) > 0
            has_out = bool(outgoing.get(r))
            if not has_in and not has_out:
                orphans.append(n)
            elif not has_in and has_out:
                floating.append(n)
        return orphans, floating

    def tiny_and_orphan_attachments(self):
        tiny = [n for n in self.content_notes if stat_path(n).st_size < 200]
        referenced = set()
        for n in self.content_notes:
            text = strip_code(read_text(n)) if not self.include_code else read_text(n)
            for m in WIKILINK_RE.finditer(text):
                t = m.group(1)
                if Path(t.split("#")[0].split("|")[0].strip()).suffix.lower() in ATT_EXTS:
                    referenced.add(Path(t.split("#")[0].split("|")[0].strip()).name.lower())
            for m in MD_IMAGE_RE.finditer(text):
                referenced.add(Path(m.group(1).split("|")[0]).name.lower())
        orphans = [p for p in self.content_attachments if p.name.lower() not in referenced]
        return tiny, orphans

    def stub_mocs(self):
        stubs = []
        broad_dv = []
        for n in self.content_notes:
            rel_parts = n.relative_to(self.root).parts
            text = read_text(n)
            has_from_empty = bool(re.search(r'FROM\s+["\']\s*["\']', text))
            if has_from_empty:
                qs = [ln.strip() for ln in text.splitlines() if "FROM" in ln][:2]
                if rel_parts[:len(DATAVIEW_GUIDE_PREFIX)] != DATAVIEW_GUIDE_PREFIX and rel_parts[:2] != ("raw", "99_Meta") and rel_parts[:2] != ("raw", "04_Archive"):
                    broad_dv.append((n, qs))
            if not re.search(r"(^|[_-])MOC([_-]|$)|MOC-", n.name):
                continue
            if stat_path(n).st_size > 8192:
                continue
            if has_from_empty:
                stubs.append((n, [ln.strip() for ln in text.splitlines() if "FROM" in ln][:2]))
        return stubs, broad_dv

    def p2_hygiene(self):
        legacy_hits = []
        for n in self.content_notes:
            rel_parts = n.relative_to(self.root).parts
            if any(rel_parts[:len(pref)] == pref for pref in LEGACY_SCAN_EXCLUDE):
                continue
            if n.name.startswith("P2-04-"):
                continue
            text = read_text(n)
            matched = [lp for lp in LEGACY_CLEANUP_PATHS if lp in text]
            if matched:
                legacy_hits.append((self.rel[n], matched))
        books_dir = self.root / "raw" / "03_Resources" / "Research" / "books"
        ebook_leaks = []
        if books_dir.is_dir():
            for p in books_dir.iterdir():
                if p.is_file() and p.suffix.lower() in (".pdf", ".epub"):
                    ebook_leaks.append(self.rel.get(p, str(p.relative_to(self.root))))
        return legacy_hits, ebook_leaks

    def config_hygiene(self):
        issues = []
        gi = self.root / ".gitignore"
        if gi.exists():
            t = read_text(gi)
            if re.search(r"^<<<<<<< |^=======$|^>>>>>>> ", t, re.M):
                issues.append(".gitignore contains unresolved merge conflict markers")
        crlf = []
        for p in self.files:
            if p.suffix.lower() in (".sh",) and stat_path(p).st_size < 2_000_000:
                if b"\r\n" in read_bytes(p):
                    crlf.append(self.rel[p])
        if crlf:
            issues.append(f"{len(crlf)} shell script(s) use CRLF (may fail under bash/zsh)")
        stale = []
        stale_hist = 0
        path_re = re.compile(r"/mnt/d/[^\s'\")\]]+|D:\\MyDocs")
        hist_prefixes = (("raw", "04_Archive"), ("raw", "99_Meta", "archive"), ("raw", "99_Meta", "reports"))
        for p in self.files:
            if p.suffix.lower() in (".md", ".sh", ".ps1", ".cmd", ".txt"):
                t = read_text(p)
                if path_re.search(t):
                    rel_parts = p.relative_to(self.root).parts
                    if any(rel_parts[:len(hp)] == hp for hp in hist_prefixes):
                        stale_hist += 1
                    else:
                        stale.append(self.rel[p])
        if stale:
            issues.append(f"{len(stale)} active file(s) contain stale absolute paths (/mnt/d/ or D:\\MyDocs); {stale_hist} historical/archive file(s) ignored")
        backups = [p for p in self.content_files
                   if stat_path(p).st_size < 4096
                   and "backup" in p.name.lower()
                   and p.suffix.lower() in (".gz", ".zip", ".tar", ".bak", ".backup", ".rar")]
        if backups:
            issues.append(f"{len(backups)} suspiciously small backup file(s): " +
                          ", ".join(self.rel[p] for p in backups[:3]))
        # git facts
        git = shutil.which("git")
        if git:
            def git_out(*args):
                try:
                    return subprocess.run([git, "-c", "core.fsmonitor=false", *args],
                                          cwd=self.root, capture_output=True,
                                          text=True, timeout=20).stdout.strip()
                except Exception:
                    return ""
            tracked_trash = git_out("ls-files", ".trash")
            if tracked_trash:
                issues.append(f"{len(tracked_trash.splitlines())} .trash files are tracked by git")
            if git_out("status", "--porcelain"):
                issues.append("working tree is not clean (uncommitted changes)")
        return issues, crlf, stale

    def root_page_health(self, links):
        rows = []
        for n in self.content_notes:
            if len(n.relative_to(self.root).parts) != 1:
                continue
            text = strip_code(read_text(n)) if not self.include_code else read_text(n)
            bad = 0
            for m in WIKILINK_RE.finditer(text):
                target, _, _, _ = split_link(m.group(1))
                if not target or target.lower().startswith(("http://", "https://")):
                    continue
                if Path(target).suffix.lower() in ATT_EXTS:
                    continue
                resolved, why = self.resolve_note(n, target)
                if why not in ("ok",):
                    bad += 1
            if bad:
                rows.append((self.rel[n], bad))
        return rows


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")

    ap = argparse.ArgumentParser(description="Obsidian vault health audit (read-only).")
    ap.add_argument("--vault", default=None, help="vault root (default: vault containing this script's repo root)")
    ap.add_argument("--report", default=None, help="write a markdown report to this path")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of markdown")
    ap.add_argument("--strict", action="store_true", help="exit 1 on P0-class issues")
    ap.add_argument("--no-code-strip", action="store_true", help="include links inside code blocks/inline code")
    ap.add_argument("--include-noise-links", action="store_true",
                    help="include outgoing links from templates, prompts, skills, and archives")
    args = ap.parse_args()

    # script lives at <vault>/raw/99_Meta/scripts/vault_audit.py -> vault root is 3 levels up
    root = Path(args.vault) if args.vault else Path(__file__).resolve().parents[3]
    if not root.is_dir():
        print(f"vault not found: {root}", file=sys.stderr)
        return 2

    v = Vault(root, include_code=args.no_code_strip,
              include_noise_links=args.include_noise_links)
    links = v.scan_links()
    exact, dup_names, semantic_dup_names = v.duplicates()
    orphans, floating = v.topology(links)
    tiny, orphan_atts = v.tiny_and_orphan_attachments()
    stubs, broad_dv = v.stub_mocs()
    legacy_hits, ebook_leaks = v.p2_hygiene()
    issues, crlf, stale = v.config_hygiene()
    root_bad = v.root_page_health(links)
    with_fm, without_fm, fm_keys = v.frontmatter()
    by_top, size_by_top = v.inventory()

    p0 = []
    if links["missing"]:
        p0.append(f"{links['missing']} broken note link(s)")
    if links["ambiguous"]:
        p0.append(f"{links['ambiguous']} ambiguous link(s)")
    if any("merge conflict" in i for i in issues):
        p0.append(".gitignore merge conflict")
    if any("tracked by git" in i for i in issues):
        p0.append(".trash tracked in git")

    if args.json:
        out = {
            "vault": str(root), "files": len(v.files), "notes": len(v.notes),
            "canvases": len(v.canvases), "attachments": len(v.attachments),
            "frontmatter": {"with": with_fm, "without": without_fm},
            "links": {k: links[k] for k in ("total", "ok", "missing", "ambiguous",
                                             "heading_only", "external", "out_of_scope", "attachments_refs",
                                             "attachments_missing", "noise_notes_skipped")},
            "top_missing": links["missing_by_target"].most_common(30),
            "ambiguous": links["ambiguous_list"][:50],
            "orphans": len(orphans), "floating": len(floating),
            "tiny": len(tiny), "orphan_attachments": len(orphan_atts),
            "orphan_attachment_bytes": sum(stat_path(p).st_size for p in orphan_atts),
            "stub_mocs": [[str(p.relative_to(root)), q] for p, q in stubs],
            "config_issues": issues,
            "root_pages_with_broken_links": root_bad,
        }
        print(json.dumps(out, ensure_ascii=False, indent=2, default=str))
        if not args.report:
            return 0

    L = []
    A = L.append
    A(f"# Vault audit — `{root}`")
    A("")
    A(f"Generated: __DATE__  •  files: **{len(v.files)}**  •  notes: **{len(v.notes)}**  •  "
      f"canvases: {len(v.canvases)}  •  attachments: {len(v.attachments)} ({human(sum(stat_path(p).st_size for p in v.attachments))})")
    A("")
    A("## Verdict")
    A("")
    if p0:
        A("**Not clean.** " + "; ".join(p0) + ". See P0 below.")
    else:
        A("**No P0-class issues detected** by this scan (heuristic text scan, not Obsidian's resolver).")
    A("")
    A("## Inventory")
    A("")
    A("| Scope | Notes | Canvases | Attachments | Size |")
    A("|---|---:|---:|---:|---:|")
    def is_tool(p):
        return any(x in TOOL_DIRS for x in p.relative_to(root).parts)

    def row(label, pred):
        ns = [p for p in v.notes if pred(p)]
        cs = [p for p in v.canvases if pred(p)]
        at = [p for p in v.attachments if pred(p)]
        sz = sum(stat_path(p).st_size for p in v.files if pred(p))
        return f"| {label} | {len(ns)} | {len(cs)} | {len(at)} | {human(sz)} |"
    A(row("Content (excludes tool/state + .trash)", lambda p: not is_tool(p) and ".trash" not in p.relative_to(root).parts))
    A(row(".trash (deleted/backup, counted separately)", lambda p: p.relative_to(root).parts[0] == ".trash"))
    A("")
    A("Top-level folders:")
    A("")
    A("| Folder | Files | Size |")
    A("|---|---:|---:|")
    for k, c in by_top.most_common(20):
        A(f"| `{k}` | {c} | {human(size_by_top[k])} |")
    A("")
    A("## Links")
    A("")
    A(f"- total wikilinks: **{links['total']}** — ok: **{links['ok']}**, missing: **{links['missing']}**, "
      f"ambiguous: **{links['ambiguous']}**, heading-only: {links['heading_only']}, external: {links['external']}, "
      f"out-of-scope: {links['out_of_scope']}")
    A(f"- attachment refs: {links['attachments_refs']} (missing: {links['attachments_missing']})")
    if links["noise_notes_skipped"]:
        A(f"- template/prompt/skill/archive link sources skipped: {links['noise_notes_skipped']} note(s) "
          "(use `--include-noise-links` to include)")
    if links["missing_by_target"]:
        A("")
        A("Top missing targets (one target often explains many links):")
        A("")
        A("| Target | Refs | Example source |")
        A("|---|---:|---|")
        for target, cnt in links["missing_by_target"].most_common(20):
            ex = links["missing_examples"].get(target, ("", ""))[0]
            A(f"| `{target}` | {cnt} | `{ex}` |")
    if links.get("missing_by_folder"):
        A("")
        A("Missing links by source folder (top 10):")
        A("")
        A("| Folder | Refs |")
        A("|---|---:|")
        for folder, cnt in links["missing_by_folder"].most_common(10):
            A(f"| `{folder}` | {cnt} |")
    if links["ambiguous_list"]:
        A("")
        A("Ambiguous targets (same basename in 2+ places):")
        A("")
        for src, tgt, why in links["ambiguous_list"][:20]:
            A(f"- `{src}` → `{tgt}` ({why})")
    A("")
    A("## Topology")
    A("")
    A(f"- orphans (no links in or out): **{len(orphans)}**")
    A(f"- floating (outgoing only, no inbound): **{len(floating)}**")
    if tiny:
        A(f"- notes < 200 bytes: **{len(tiny)}**")
    if orphan_atts:
        A(f"- unreferenced attachments: **{len(orphan_atts)}** ({human(sum(stat_path(p).st_size for p in orphan_atts))})")
    A("")
    A("## Duplicates")
    A("")
    A(f"- exact content duplicate groups: **{len(exact)}**")
    for h, group in list(exact.items())[:10]:
        A(f"  - x{len(group)}: " + " | ".join(self_rel(v.root, p) for p in group[:4]))
    A(f"- duplicate note basenames (semantic collisions): **{len(semantic_dup_names)}**  •  all basenames (incl. README/SKILL/templates): {len(dup_names)}")
    for k, group in sorted(semantic_dup_names.items(), key=lambda kv: -len(kv[1]))[:15]:
        A(f"  - ⚠️ `{k}` (x{len(group)}): " + "; ".join(self_rel(v.root, p) for p in group[:4]))
    A("")
    A("## P2 Hygiene Checks")
    A("")
    A(f"- legacy P0/P1 path references in active notes: **{len(legacy_hits)}**")
    for rel, matched in legacy_hits[:10]:
        A(f"  - ⚠️ `{rel}` → " + ", ".join(f"`{m}`" for m in matched))
    A(f"- ebook leaks under `books/` (.pdf/.epub): **{len(ebook_leaks)}**")
    for rel in ebook_leaks[:10]:
        A(f"  - ⚠️ `{rel}`")
    A(f"- non-guide `FROM \"\"` views (excluding `30_WIKI/Dataview/` docs & archives): **{len(broad_dv)}**")
    for p, qs in broad_dv[:10]:
        A(f"  - ⚠️ `{v.rel[p]}`: " + " ; ".join(f"`{q}`" for q in qs))
    A("")
    A("## Stub MOCs / broad Dataview queries")
    A("")
    if stubs:
        for p, qs in stubs:
            A(f"- `{v.rel[p]}` — {stat_path(p).st_size}B: " + " ; ".join(f"`{q}`" for q in qs))
    else:
        A("- none found")
    A("")
    A("## Config & tooling")
    A("")
    if issues:
        for i in issues:
            A(f"- ⚠️ {i}")
    else:
        A("- no config/tooling issues detected")
    if crlf:
        A(f"- CRLF files (first 5): " + ", ".join(f"`{c}`" for c in crlf[:5]))
    if stale:
        A(f"- stale-path files (first 5): " + ", ".join(f"`{s}`" for s in stale[:5]))
    A("")
    A("## Root pages with broken links")
    A("")
    if root_bad:
        for path, bad in root_bad:
            A(f"- `{path}` — {bad} broken link(s)")
    else:
        A("- none")
    A("")
    A("---")
    A("")
    A("*Method: text scan with Obsidian-style resolution (source-relative → vault root → unique stem). "
      "Code fences/inline code stripped by default; templates/prompts/skills/archives are skipped as link sources "
      "unless `--include-noise-links`; attachments and PDF anchors counted separately. "
      "Confirm in Obsidian before mass edits.*")
    text = "\n".join(L).replace("__DATE__", date.today().isoformat())
    if args.report:
        Path(args.report).write_text(text, encoding="utf-8")
        print(f"report written to {args.report}", file=sys.stderr if args.json else sys.stdout)
    else:
        print(text)
    if args.strict and p0:
        return 1
    return 0


def self_rel(root: Path, p: Path) -> str:
    try:
        return str(p.relative_to(root))
    except ValueError:
        return str(p)


if __name__ == "__main__":
    sys.exit(main())