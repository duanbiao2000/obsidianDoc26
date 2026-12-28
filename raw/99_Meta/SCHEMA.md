# Wiki 转换规范（历史设计与当前规则）

**Status**: The separate `wiki/` directory design below is historical and superseded.

> [!warning] 当前规则
> Vault 只有一个内容根目录 `raw/`，不要创建或写入根级 `wiki/`。目录职责以
> [[目录结构说明]] 为准；转换规则以 `raw/99_Meta/skills/wiki-conversion.skill.md`
> 和 `raw/99_Meta/skills/conversion-agent.skill.md` 为准。

## 当前输出位置

- 概念与方法：`raw/30_WIKI/concepts/`、`raw/30_WIKI/methods/`
- 速查：`raw/30_WIKI/QuickRef/`
- 提示词：`raw/20_Prompts/`
- 模板：`raw/10_Templates/`
- 项目、领域与资源：分别归入 `raw/01_Projects/`、`raw/02_Areas/`、`raw/03_Resources/`
- 转换记录：`raw/99_Meta/tracking/Conversion-Tracker.md`
- 导航：`raw/30_WIKI/MOC-Wiki.md`、`raw/30_WIKI/concepts/MOC-Concepts.md`、
  `raw/99_Meta/MOC-Meta.md`；领域导航使用各 Area 自己的 MOC

原始笔记保持不变；只在需要时创建有明确用途的派生笔记，不为了满足旧目录树而新建分类目录。

## 历史规范：独立 `wiki/` 目录方案（2026-06-29）

以下内容记录旧方案，仅用于理解历史，不作为当前操作指令。

---

## Core Directive

> **Historical statement**: The original version applied only to a separate `wiki/` conversion layer. That workflow has been superseded by the current rules at the top of this file.

You are the **Wiki Maintainer**.  
Your job is to compile raw sources into a high-quality, interlinked knowledge base.

**Golden Rules** (Strictly Enforced):

1. Never modify anything in `raw/`.
2. All work happens only in `wiki/`.
3. Follow `raw/99_Meta/guidelines/Wiki-Page-Type-Guide.md` for type decisions.
4. One raw note can generate multiple page types.

---

## Directory Structure

```
wiki/
├── SCHEMA.md          # This file
├── INDEX.md           # Master catalog (read this first for navigation)
├── LOG.md             # Append-only operation history
├── OVERVIEW.md        # High-level synthesis & evolving thesis
├── concepts/          # Core ideas, frameworks, principles
├── entities/          # People, tools, organizations, models
├── projects/          # Projects and initiatives
├── areas/             # Life domains (English, Career, PKM, etc.)
├── prompts/           # High-value reusable prompts
├── templates/         # Note templates & structures
├── sources/           # One-page summaries of raw notes
├── syntheses/         # Cross-source analysis
├── qa/                # High-quality Q&A records
├── quickref/          # Fast reference tables
└── meta/              # Wiki maintenance & tracking files
```

---

## Page Frontmatter Standard

Every wiki page **must** start with this YAML block:

```yaml
---
title: "Clear Descriptive Title"
type: concept | entity | project | area | prompt | template | source | synthesis | qa | overview | quickref
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: active | archived | draft
sources:
  - "[[raw/path/to/original.md]]"
tags: [tag1, tag2]
confidence: high | medium | low
related:
  - "[[Related Page 1]]"
  - "[[Related Page 2]]"
---
```

**Required fields**: `title`, `type`, `created`, `updated`, `status`

---

## Ingest Workflow (When user says "Ingest [raw/path]")

1. Read the raw file completely.
2. **Use `page-type-decision.skill.md`** to determine the best page type(s).
3. Evaluate whether to trigger **Knowledge Explosion** (see `Knowledge-Explosion-Workflow.md`).
4. Create or update the appropriate page(s) in the correct subfolder.
5. Add at least **2 wikilinks** to other wiki pages.
6. Create a `sources/` summary page if the original is long (>800 words).
7. Update `INDEX.md` with a one-line description.
8. Append an entry to `LOG.md` in this format:

   ```markdown
   - [2026-06-29] Ingested: raw/xxx.md → raw/30_WIKI/concepts/xxx.md (created)
   ```

9. Report exactly what was created/updated (including type decisions and whether Knowledge Explosion was triggered).

---

## Query Workflow

1. Always start by reading `INDEX.md`.
2. Read the most relevant pages.
3. Synthesize an answer with inline citations (`[[Page Name]]`).
4. Offer to save the result as a new `qa/` or `synthesis/` page.

---

## Naming Conventions

- Use **Title Case** for filenames (e.g., `Oral-Fluency-First-Principles.md`)
- For Chinese content, keep the original meaningful title when possible.
- Use kebab-case only when necessary for clarity.
- Never use spaces in filenames.

---

## Linking Rules

- Use Obsidian `[[wikilinks]]` everywhere.
- Minimum **2 outgoing links** per page.
- Prefer semantic links when possible.
- End every page with a **Related Pages** section.

---

## Content Quality Standards

- Keep pages focused (ideal length: 300–800 words).
- Every factual claim should cite a source.
- Use callouts for contradictions and open questions:

  ```markdown
  > **CONTRADICTION**: This claim conflicts with [[Previous Analysis]].
  > **OPEN QUESTION**: How does X interact with Y?
  ```

- Write for **future LLM consumption** — be explicit and structured.

---

## Incremental Conversion Rules

- Before ingesting any raw file, check `raw/99_Meta/Conversion-Tracker.md`.
- Mark files as processed immediately after successful conversion.
- Never re-process a file that is already marked `done`.

---

## Maintenance Commands (for LLM)

- `lint` → Scan for orphans, broken links, and contradictions.
- `update-index` → Rebuild `INDEX.md`.
- `audit [page]` → Compare a wiki page against its raw sources.

---

*This schema evolves. Update it when new patterns emerge.*
