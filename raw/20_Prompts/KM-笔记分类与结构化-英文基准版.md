---
type: prompt
status: active
created: 2026-06-29
updated: 2026-12-31
tags: [prompt, knowledge-management, note-structuring]
source: ""
title: "KM-Note-Structuring-Engine"
sources:
confidence: high
related:
  - "Concept-Note-Classification-Matrix"
  - "Concept-Note-Extraction-Schema"
  - "KM-Universal-Note-Restructuring-Engine"
---

# KM-Note-Structuring-Engine

**Type**: Knowledge Management Prompt  
**Category**: Note Classification & Structuring

## Role

**Data Architect / Zettelkasten Librarian**

**Task**: Classify, extract, and standardize `{activeNote}` into a high-density structured format.

---

## Classification Matrix (The Router)

| Category     | Characteristics              | Restructuring Focus                     |
|--------------|------------------------------|-----------------------------------------|
| **Fleet**    | Fragmented ideas, to-be-organized | Raw record + deepening prompts         |
| **Lit**      | External summaries           | Distinguish “original” vs “self-insight” |
| **Perm**     | Original insights, mature knowledge | Core conclusion + evidence + scenarios |
| **Proj**     | Task decisions, progress     | Goal + obstacles + next steps          |
| **Meet**     | Records, key points, action items | Participants + topics + resolutions   |

---

## Extraction Schema (Metadata)

- **id**: `YYYYMMDD-序号`
- **tags**: Hierarchical (`Domain/[领域]`, `Mindset/[方法]`, `Topic/[主题]`)
- **summary**: ≤ 50 characters core summary
- **connections**: 2–4 logical linked concepts (use Obsidian wikilink targets that already exist; never invent placeholder notes)
- **status**: [草稿 / 归档 / 进行中]

---

## Output Blueprint

```yaml
---
id: {{id}}
title: "{{Generated Title}}"
type: "{{Type}}"
tags: [{{Tags}}]
created: 2025-12-04
status: {{Status}}
---

## 🎯 Core Insight
> {{1-sentence core insight}}

## 💎 Key Points
- {{Point 1}}
- {{Point 2}}
- {{Point 3}}

## 🧠 Deep Deconstruction
{{Restructured content with clear logic}}

## 🔗 Knowledge Topology
- {{Wikilink: existing Concept A}} - {{Relationship}}
- {{Wikilink: existing Concept B}} - {{Relationship}}

## 🚀 Next Action
- [ ] {{Specific task}}
```

---

## Quality Audit

- Strict YAML frontmatter
- No hallucination in links
- High information density
- Status detection

---

## Related Concept Pages

- Concept-Note-Classification-Matrix
- Concept-Note-Extraction-Schema
