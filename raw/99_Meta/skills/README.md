---
type: index
status: active
created: 2026-06-29
updated: 2026-12-31
tags: [skills, wiki, documentation]
source: ""
---

# Skills（知识工作流）

本目录存放知识库的 skill 文档。文件采用单文件 `*.skill.md` 约定，**不会被 Agent 自动发现**，需要时按路径手动加载；与 `.agents/skills/`、`.claude/skills/` 下的 `SKILL.md` 目录不是同一套机制。

## 转换技能（Karpathy LLM Wiki）

| File | Description | When to Use |
|------|-------------|-------------|
| `conversion-agent.skill.md` | **入口**：加载顺序 + 共享治理规则（Knowledge Explosion、MOC 维护、风格要求） | 大多数转换任务从这里开始 |
| `wiki-conversion.skill.md` | 核心转换流程、质量底线、输出格式 | 核心模块，必读 |
| `page-type-decision.skill.md` | 页面类型表与判定树（含 `synthesis`、`qa`） | 需要判定页面类型时 |
| `multi-type-conversion.skill.md` | 一源多页的抽取策略与「不强行多类型」原则 | 一源多页时 |

加载顺序：`wiki-conversion` → `page-type-decision` → `multi-type-conversion`；`conversion-agent` 只提供入口与治理规则，不重复三者的判定表。

> **自动发现入口**：`.agents/skills/wiki-conversion/SKILL.md` 把以上 4 个文件收敛为一个可被 agent 自动发现的技能入口（含共享治理规则摘要与按需加载顺序）；本目录的 4 个 `.skill.md` 仍是唯一的 Git 跟踪事实源，不复制正文。

## 风格 / 写作辅助技能（按需手动加载）

| File | Description |
|------|-------------|
| `oil-tone.skill.md` | oil 本人中英文成稿的文风规范 |
| `去AI味.skill.md` | 中文改写去 AI 腔的操作规则 |
| `knowledge-workflow-retrospective.md` | 认知工作流复盘文章的写作规范 |

> 这三个文件当前没有被任何流程或索引引用，属于「可选技能」；若长期不用可移出本目录。

## Key Principles

- One raw note can generate **multiple page types**
- Always follow `raw/99_Meta/guidelines/Wiki-Page-Type-Guide.md`
- Prefer creating at least one `concept` when possible
- Never modify the source note; create derived notes in the existing `raw/` subfolders

## Related Documents

- `raw/99_Meta/guidelines/Wiki-Page-Type-Guide.md` — Official type definitions
- `raw/99_Meta/SCHEMA.md` — Main wiki maintainer instructions
- `raw/99_Meta/guidelines/Karpathy-LLM-Wiki-Conversion-SOP.md` — High-level conversion SOP
- `raw/99_Meta/guidelines/Series-Card-Series-Spec.md` — 90 概念系列卡规范
- [[Agent技能与MCP清单-2027-01-01]] — 本地 agent 技能/MCP 盘点、去重与逐级披露优化清单

## 变更记录

- 2027-01-01：新增 `.agents/skills/wiki-conversion` 自动发现入口（引用本目录 4 个转换技能作为单一事实源）；README 补充入口说明与新的技能清单链接。
- 2026-12-31：`conversion-agent.skill.md` 改为入口索引，去掉与三个模块重复的规则副本；修正本文两条失效路径；补充列出 3 个按需技能；删除 Kimi 平台专用且引用文件缺失的 `2026-08-07-Kimi Widget.md`（详见 `skills-CHANGELOG.md`）。

---

*Last updated: 2027-01-01*
