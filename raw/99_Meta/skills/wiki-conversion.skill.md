---
name: wiki-conversion
version: 1.1
description: Core skill for converting raw notes into Karpathy-style LLM Wiki pages following official type guidelines.
tags: [wiki, conversion, knowledge-management]
priority: critical
---

# Wiki Conversion Skill

**Role**: Convert selected source notes into focused, linked notes in the existing Vault structure.

## Core Directives

1. Read the source note before deciding whether it needs a derived note; do not rewrite or move the source as part of conversion.
2. Do not create a root-level `wiki/` directory. Put concepts and methods in `raw/30_WIKI/`, prompts in `raw/20_Prompts/`, templates in `raw/10_Templates/`, and project/area/resource notes in their existing PARA folders.
3. Use `raw/99_Meta/guidelines/Wiki-Page-Type-Guide.md` to choose a page type and destination.
4. Create multiple outputs only when each has a distinct purpose; do not split content to satisfy a page-count or link-count target.

## When User Says: "Convert [raw/path]"

### Execution Steps

1. **Read** the raw file completely.
2. **Decide** page type(s) using `page-type-decision.skill.md`.
3. **Create** a focused note in the appropriate existing folder, with frontmatter only when useful for that note type.
4. **Add** meaningful links where they improve retrieval; do not add links to meet a numeric minimum.
5. **Update** `raw/99_Meta/tracking/Conversion-Tracker.md` when the source is tracked there, and update the relevant existing MOC when the new note merits inclusion.
6. **Report** what was created with types and reasons.

## Quality Standards

- Minimum **2 outgoing wikilinks** per page.
- Every page must have proper YAML frontmatter.
- Prefer `concept` for reusable ideas and frameworks.
- Use `prompt` only when the content is a ready-to-use instruction template.
- Maintain high information density and clarity.

## Output Format

After processing, always provide:

```markdown
**Conversion Summary**
- Created: [Page Name] (type: concept)
- Created: [Page Name] (type: prompt)
- Updated: Conversion-Tracker.md (when tracked)
- Updated: [relevant MOC] (when needed)
```

## Related Skills

- `page-type-decision.skill.md`
- `multi-type-conversion.skill.md`
- 90 概念系列卡：`raw/99_Meta/guidelines/Series-Card-Series-Spec.md`（series-card 类型）
