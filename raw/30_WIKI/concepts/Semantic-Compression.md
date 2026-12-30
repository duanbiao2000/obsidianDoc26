---
title: "Semantic-Compression"
type: concept
created: 2026-06-29
updated: 2026-06-29
status: active
sources:
  - "[[raw/20_Prompts/Copilot/知识管理/KM-全能知识精炼大师]]"
tags: [concept, knowledge-management, compression]
confidence: high
related:
  - "[[Knowledge-Refinement-Modes]]"
  - "[[raw/20_Prompts/Copilot/知识管理/KM-全能知识精炼大师|KM-Universal-Knowledge-Refiner]]"
---

# Semantic-Compression

**Type**: Technique  
**Category**: Knowledge Management

## Definition

A rapid knowledge extraction method that reduces complex notes to their essential, reusable core while preserving structural relationships.

---

## Core Techniques

### 1. Three-Question Filtering

Only retain content that meets **all three** criteria:

- Is it a foundational building-block concept?
- Can it connect to at least two other concepts?
- Does it have cross-scenario transfer potential?

### 2. Minimalist Compression Structure

Convert complex sentences into:
> **Noun + Verb + Quantity/Result**

Example:

- Original: “免费发蚊帐→使用率30%；收费1美元→使用率60%”
- Compressed: “蚊帐收费 → 使用率↑30%”

### 3. Symbolic Marking

- ★ — Cornerstone concept
- △ — Transferable insight
- ❗ — Counter-intuitive / controversial point

### 4. Redundancy Removal & Context-Independent Abstraction

- Merge semantically repeated expressions
- Strip specific case backgrounds
- Retain only causal chains, contrasts, and core conclusions

---

## Output Rules

- Each compressed item ≤ 20 characters
- Use symbols to indicate type
- Express logical relationships with arrows (→, vs, ↑, ↓)
- Remove tone, rhetoric, and emotional coloring

---

## Related Pages

- [[Knowledge-Refinement-Modes]]
- [[raw/20_Prompts/Copilot/知识管理/KM-全能知识精炼大师|KM-Universal-Knowledge-Refiner]]

## 相关关系

- [[Knowledge-Refinement-Modes]] ← 支持
- [[Concept-Compression-Pack]] ← 支持
- [[Knowledge-Distillation-Entropy]] ← 支持
