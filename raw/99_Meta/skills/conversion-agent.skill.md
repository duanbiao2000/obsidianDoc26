---
name: conversion-agent
version: 1.2
description: Entry-point bundle that routes Karpathy LLM Wiki conversion to the three module skills (wiki-conversion, page-type-decision, multi-type-conversion). Holds only shared governance rules; no duplicated decision tables.
tags: [wiki, conversion, agent, knowledge-management]
priority: critical
---

# Conversion Agent Skill Bundle

This skill is the **entry point** for note-to-wiki conversion. It intentionally does **not** restate the rules that live in the three module skills, so there is a single source of truth for each rule.

## Loading order

1. `raw/99_Meta/skills/wiki-conversion.skill.md` — core conversion workflow, golden rules, quality standards, output format.
2. `raw/99_Meta/skills/page-type-decision.skill.md` — page type table (incl. `synthesis`, `qa`) and the decision tree.
3. `raw/99_Meta/skills/multi-type-conversion.skill.md` — multi-type patterns and the "never force multi-type" rule.

## Shared governance rules (unique to this file)

**Knowledge Explosion**: When processing a raw note, consider whether to trigger Knowledge Explosion (see `raw/99_Meta/guidelines/Knowledge-Explosion-Workflow.md`).

**Critical Rule**: When performing Knowledge Explosion, **you must first use `write_file` to save all generated pages to the workspace before responding to the user or generating the report.**

**MOC Maintenance**: After creating a meaningful note, consider updating the corresponding existing MOC. Concepts are indexed by `raw/30_WIKI/concepts/MOC-Concepts.md`; meta notes by `raw/99_Meta/MOC-Meta.md`; areas by the MOC inside that Area. The scanner `raw/99_Meta/scripts/suggest-moc-links.py` only reports suggestions.

## Wiki Style Requirements (必须遵循)

- 每篇笔记必须有清晰的定义或核心要点（概念类必须有 `## Definition`）
- 优先使用 bullet points，而非长段落
- 提供正例或反例（概念类笔记）
- 提取可复用单元（适合做 `quickref` 或 `template` 的内容要拆出来）
- 增加“为什么重要”或“使用场景”（强烈推荐）

## Optional Enhancements

- 增加版本号（适合经常迭代的内容）
- 添加“常见误区”
- 区分“底层原理”与“操作技巧”
- 添加“相关资源”
