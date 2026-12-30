# Wiki Page Type Guide

**Version**: 1.2  
**Last Updated**: 2026-06-29  
**Purpose**: Official definitions and decision framework for all wiki page types.

---

## 1. Page Types Overview

| Type          | Purpose                                      | Can Generate Multiple? | Recommended Location |
|---------------|----------------------------------------------|------------------------|----------------------|
| `concept`     | Reusable ideas, frameworks, principles       | Yes, when distinct     | `raw/30_WIKI/concepts/` |
| `prompt`      | Ready-to-use instruction templates          | Yes, when distinct     | `raw/20_Prompts/` |
| `entity`      | People, tools, organizations, exams          | Rarely                 | Existing Resource or Area folder |
| `project`     | Specific projects with goals & timeline     | Yes, when distinct     | `raw/01_Projects/` |
| `template`    | Reusable note structures                     | Rarely                 | `raw/10_Templates/` |
| `source`      | Faithful summary of a source                 | Rarely                 | Keep with the relevant Resource |
| `synthesis`   | Cross-source analysis & integration          | When useful            | `raw/30_WIKI/concepts/` or `raw/30_WIKI/methods/` |
| `qa`          | High-quality Q&A records                     | Rarely                 | Relevant existing Area or Resource folder |
| `quickref`    | Tables, lists, comparisons, cheat sheets     | Rarely                 | `raw/30_WIKI/QuickRef/` |
| `area`        | Domain homepage (MOC)                        | No                     | Existing `raw/02_Areas/` folder |
| `overview`    | High-level strategic summary of a domain     | No                     | Existing Area or Project folder |
| `series-card` | 90 概念系列的概念卡（同构模板，学习进度状态） | Yes（成系列批量）       | `raw/30_WIKI/concepts/90个*/` — 见 `Series-Card-Series-Spec.md` |

---

## 2. Decision Framework

### Step-by-Step Decision Tree

1. **Is it instructional / copy-paste ready?**  
   → `prompt` or `template`

2. **Is it an abstract, reusable idea or framework?**  
   → `concept` (primary choice)

3. **Is it a specific person, tool, exam, or organization?**  
   → `entity`

4. **Does it describe a project with goals and timeline?**  
   → `project`

5. **Is it best represented as a table or list?**  
   → `quickref`

6. **Is it a faithful compression of one long raw note?**  
   → `source`

7. **Does it synthesize multiple sources?**  
   → `synthesis`

8. **Is it a high-quality, reusable Q&A?**  
   → `qa`

9. **Is it a domain navigation page?**  
   → `area` (MOC) or `overview`

10. **Is it a card in a 90-concept series (numbered list + fixed 7-section template)?**  
   → `series-card`（见 `Series-Card-Series-Spec.md`）

---

## 3. Multi-Type Conversion Strategy

**Recommended Output Combinations**:

| Raw Note Category             | Recommended Output                          | Example |
|-------------------------------|---------------------------------------------|--------|
| Prompt Engineering            | 1 `prompt` + 1–3 `concept`                 | KM-全能知识精炼大师 |
| Expression / Speaking         | 1 `concept` (+ optional `prompt`)          | 动词短语为王 |
| Style / Principle             | 1 `concept`                                | 纽约客风格 |
| Framework / Mental Model      | 1 `concept`                                | 第一性原理 |
| Tool / Person / Exam          | 1 `entity`                                 | IELTS |
| Project Work                  | 1 `project` + 1–2 `concept`                | 架构迁移项目 |
| Vocabulary / Comparison       | 1 `quickref`                               | 近义词替换表 |
| Long Technical Note           | 1 `source` + 1 `concept`                   | 复杂系统笔记 |

**Rule**: Create a concept note only when it adds a distinct, reusable explanation; do not make a second copy solely to satisfy a type rule.

---

## 4. Content Requirements by Type

### `area` & `overview`

- `area`: 用于构建领域导航（MOC），应包含该领域的主要概念、实体、项目链接。
- `overview`: 用于对某个主题或领域进行战略性总结，通常由多个 `synthesis` 页面聚合而成。

### `series-card`（90 概念系列）

- 仅用于「90 个必须先弄懂的概念」系列：一个系列 = 90 张同构卡片 + 1 个 `00-总索引-MOC.md`。
- 见 `Series-Card-Series-Spec.md`；不适用 `Wiki-Note-Quality-Checklist.md` 的 8 字段硬性要求。

---

## 5. Version Management

**Guide version**: 1.3
**Last reviewed**: 2026-12-30

### Versioning Rules

- **Major version** (1.x → 2.x): Structural changes to wiki architecture or type system
- **Minor version** (1.0 → 1.1): Addition of new page types, significant guideline updates
- **Patch** (1.1.0 → 1.1.1): Bug fixes in guides or small improvements

### Change Log

- **v1.3 (2026-12-30)**: Added `series-card` type (90 概念系列卡，指向 `Series-Card-Series-Spec.md`)
- **v1.1 (2026-06-29)**: Added official `area` and `overview` type definitions; Introduced Skill system; Created `Wiki-Page-Type-Guide.md` v1.2
- **v1.0 (2026-06-29)**: Initial Karpathy LLM Wiki structure; Core page types defined

### How to Update Version

1. Update this section
2. Update `raw/30_WIKI/MOC-Wiki.md` if the change affects the knowledge entry point.
3. Record major operational changes in `raw/99_Meta/Changelog.md`.

---

*Maintained by Wiki Maintainer.*

**Recommended Templates**: Use the templates in `raw/10_Templates/` when creating pages to maintain structural consistency.

**Knowledge Explosion**: When a note contains multiple high-value dimensions, consider triggering the Knowledge Explosion process (see `raw/99_Meta/guidelines/Knowledge-Explosion-Workflow.md`).
