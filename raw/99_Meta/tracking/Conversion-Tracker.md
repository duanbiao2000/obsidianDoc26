# Conversion Tracker

**Purpose**: Track which source notes have already been converted into useful derived notes.
**Rule**: Do not repeat work marked `done` unless the source or intended output has materially changed.

**Status Legend**:

- `pending` — Not yet processed
- `in-progress` — Currently being converted
- `done` — Successfully converted to a current Vault destination
- `skipped` — Intentionally left in raw only

---

## Summary

| Status    | Count |
|-----------|-------|
| pending   | 0     |
| done      | 22（15 篇单篇转换 + 7 个 series-card 系列） |
| skipped   | 0     |
| in-progress | 0   |

**Last Updated**: 2026-12-30

---

## Processed Files

| Source Path | Derived note(s) | Status | Date | Notes |
|----------|----------------------|--------|------|-------|
| `raw/20_Prompts/copilot/custom/KM-万能笔记重构引擎.md` | `raw/20_Prompts/KM-Universal-Note-Restructuring-Engine.md` | done | 2026-06-29 | First batch - Prompts |
| `raw/20_Prompts/copilot/custom/提示词质量评估标准.md` | `raw/20_Prompts/Prompt-Quality-Assessment-Standard.md` | done | 2026-06-29 | First batch - Prompts |
| `raw/20_Prompts/copilot/custom/雅思8.5口语语料生成规则.md` | `raw/20_Prompts/IELTS-8.5-Speaking-Corpus-Generation-Rules.md` | done | 2026-06-29 | First batch - Prompts |
| `raw/20_Prompts/copilot/custom/雅思官方标准的完整口语套题.md` | `raw/20_Prompts/IELTS-Official-Speaking-Question-Set-Generator.md` | done | 2026-06-29 | First batch - Prompts |
| `raw/20_Prompts/copilot/custom/KM-4D笔记重构助手.md` | `raw/20_Prompts/KM-4D-Note-Restructuring-Assistant.md` | done | 2026-06-29 | Prompts-Batch-02 (KM Sub-batch) |
| `raw/20_Prompts/copilot/custom/KM-Zettelkasten卡片生成器.md` | `raw/20_Prompts/KM-Zettelkasten-Card-Generator.md` | done | 2026-06-29 | Prompts-Batch-02 (KM Sub-batch) |
| `raw/20_Prompts/copilot/custom/KM-全能知识精炼大师.md` | `raw/20_Prompts/KM-Universal-Knowledge-Refiner.md` + 4 concepts | done | 2026-06-29 | Multi-type: prompt + concepts |
| `raw/20_Prompts/copilot/custom/KM-知识图谱构建分析师.md` | `raw/20_Prompts/KM-Knowledge-Graph-Synapse-Builder.md` | done | 2026-06-29 | Prompts-Batch-02 |
| `raw/20_Prompts/copilot/custom/KM-笔记结构化处理器.md` | `raw/20_Prompts/KM-Note-Structuring-Engine.md` + 2 concepts | done | 2026-06-29 | Multi-type: prompt + concepts |
| `raw/02_Areas/English/Expression/动词短语为王.md` | `raw/02_Areas/English/Verb-Phrase-Mastery.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/02_Areas/English/Expression/Lexical-Chunk.md` | `raw/30_WIKI/concepts/Lexical-Chunk-System.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/02_Areas/English/Expression/Eliminate-Weak-Language.md` | `raw/30_WIKI/concepts/Eliminate-Weak-Language.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/02_Areas/English/Expression/How-to-make-yourself-impressive-instead-of-clear.md` | `raw/02_Areas/English/Make-Yourself-Impressive.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/02_Areas/English/Expression/最小语言单元Track-every-step.md` | `raw/02_Areas/English/Minimal-Language-Unit-Tracking.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/02_Areas/English/Expression/从交谈中引申话题.md` | `raw/30_WIKI/concepts/Topic-Extension-Technique.md` | done | 2026-06-29 | English Expression Batch 01 |
| `raw/04_Archive/卡片式.md`（历史源，2026-09 前生成） | `raw/30_WIKI/concepts/90个哲学概念/`（90 卡 + 总索引） | done | 2026-09-03 | series-card：理工科的哲学起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个经济学概念/`（90 卡 + 总索引） | done | — | series-card：经济学起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个心理与认知概念/`（90 卡 + 总索引） | done | — | series-card：心理与认知起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个法律与治理概念/`（90 卡 + 总索引） | done | — | series-card：法律与治理起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个科技与社会概念/`（90 卡 + 总索引） | done | — | series-card：科技与社会起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个文化艺术与媒介概念/`（90 卡 + 总索引） | done | — | series-card：文化与艺术媒介起步 |
| 源清单未存库（历史遗留） | `raw/30_WIKI/concepts/90个历史与文明概念/`（90 卡 + 总索引） | done | — | series-card：历史与文明起步 |

---

## Instructions for Maintainers

When ingesting a file:

1. Check this table first.
2. If status is `done`, skip.
3. After successful conversion, add a new row with status `done`.

---

*This file is the single source of truth for conversion status. Output destinations follow the current Vault structure, not the historical root-level `wiki/` design.*
