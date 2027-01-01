#!/usr/bin/env python3
"""Validate JSON Canvas 1.0 files (.canvas) read-only.

Usage:
    python validate_canvas.py                 # scan <vault>/raw/**/*.canvas
    python validate_canvas.py path/to/canvas ...
Exit code 1 when any error is found.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

NODE_TYPES = {"text", "file", "link", "group"}
SIDES = {"top", "right", "bottom", "left"}
ENDS = {"none", "arrow"}
COLOR_PRESETS = {"1", "2", "3", "4", "5", "6"}


def valid_color(c: object) -> bool:
    if c is None:
        return True
    if not isinstance(c, str):
        return False
    if c in COLOR_PRESETS:
        return True
    h = c.lstrip("#")
    return 1 <= len(h) <= 6 and all(ch in "0123456789abcdefABCDEF" for ch in h)


def check(path: Path) -> list[str]:
    errs: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"invalid JSON: {exc}"]
    if not isinstance(data, dict):
        return ["top-level must be an object"]
    nodes = data.get("nodes", [])
    edges = data.get("edges", [])
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return ["nodes/edges must be arrays"]
    ids: set[str] = set()
    for i, n in enumerate(nodes):
        tag = f"node[{i}]"
        if not isinstance(n, dict):
            errs.append(f"{tag} is not an object")
            continue
        nid = n.get("id")
        if not isinstance(nid, str) or not nid:
            errs.append(f"{tag} missing string id")
        elif nid in ids:
            errs.append(f"{tag} duplicate id {nid}")
        else:
            ids.add(nid)
        t = n.get("type")
        if t not in NODE_TYPES:
            errs.append(f"{tag} invalid type {t!r}")
        for k in ("x", "y", "width", "height"):
            if not isinstance(n.get(k), (int, float)) or isinstance(n.get(k), bool):
                errs.append(f"{tag} missing numeric {k}")
        if isinstance(n.get("width"), (int, float)) and n["width"] < 0:
            errs.append(f"{tag} negative width")
        if isinstance(n.get("height"), (int, float)) and n["height"] < 0:
            errs.append(f"{tag} negative height")
        if t == "text" and not isinstance(n.get("text"), str):
            errs.append(f"{tag} text node missing text")
        if t == "file" and not isinstance(n.get("file"), str):
            errs.append(f"{tag} file node missing file")
        if t == "link" and not isinstance(n.get("url"), str):
            errs.append(f"{tag} link node missing url")
        if not valid_color(n.get("color")):
            errs.append(f"{tag} invalid color {n.get('color')!r}")
    edge_ids: set[str] = set()
    for i, e in enumerate(edges):
        tag = f"edge[{i}]"
        if not isinstance(e, dict):
            errs.append(f"{tag} is not an object")
            continue
        eid = e.get("id")
        if not isinstance(eid, str) or not eid:
            errs.append(f"{tag} missing string id")
        elif eid in edge_ids or eid in ids:
            errs.append(f"{tag} duplicate id {eid}")
        else:
            edge_ids.add(eid)
        for k in ("fromNode", "toNode"):
            v = e.get(k)
            if v not in ids:
                errs.append(f"{tag} {k} references unknown node {v!r}")
        for k in ("fromSide", "toSide"):
            if k in e and e[k] not in SIDES:
                errs.append(f"{tag} invalid {k} {e[k]!r}")
        for k in ("fromEnd", "toEnd"):
            if k in e and e[k] not in ENDS:
                errs.append(f"{tag} invalid {k} {e[k]!r}")
        if not valid_color(e.get("color")):
            errs.append(f"{tag} invalid color {e.get('color')!r}")
    return errs


def main() -> int:
    args = [Path(a) for a in sys.argv[1:]]
    if not args:
        vault_root = Path(__file__).resolve().parents[4]
        args = sorted((vault_root / "raw").rglob("*.canvas"))
        if not args:
            print("no .canvas files found under raw/")
            return 0
    bad = 0
    for p in args:
        errs = check(p)
        if errs:
            bad += 1
            print(f"FAIL {p}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"OK   {p}")
    print(f"\n{len(args) - bad}/{len(args)} canvas file(s) valid.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
