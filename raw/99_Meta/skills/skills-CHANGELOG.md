# Skill Changelog

All changes to wiki conversion skills are tracked here.

---

## [1.3] - 2027-01-01

### Added

- `.agents/skills/wiki-conversion/SKILL.md`：4 个转换技能（conversion-agent / wiki-conversion / page-type-decision / multi-type-conversion）的 Agent 自动发现入口，含加载顺序与共享治理规则摘要；`references/README.md` 作为按需参考索引。本目录 4 个 `.skill.md` 仍是唯一事实源，无重复正文。

### Unchanged

- 4 个转换技能正文与版本号保持不变（conversion-agent 仍为 1.2）。

---

## [1.2] - 2026-12-31

### Changed

- `conversion-agent.skill.md`：改为入口索引，只保留加载顺序与共享治理规则（Knowledge Explosion、MOC 维护、风格要求），不再复制三个模块的判定表与模式表（version 1.2）
- `README.md`：修正两条失效路径（`Wiki-Page-Type-Guide.md`、`Karpathy-LLM-Wiki-Conversion-SOP.md` 实际位于 `raw/99_Meta/guidelines/`）；补列 `oil-tone`、`去AI味`、`knowledge-workflow-retrospective` 三个按需技能；更正「Never modify files in raw/」为不改源笔记

### Removed

- `2026-08-07-Kimi Widget.md`：Kimi 平台专用，引用的 `references/design-system.md`、`references/icon-system.md`、`assets/icons/` 均不存在，且无任何入链

---

## [1.1] - 2026-06-29

### Added

- `conversion-agent.skill.md` — Combined main skill (recommended for most users)
- `page-type-decision.skill.md` — Standalone type decision framework
- `multi-type-conversion.skill.md` — Strategy for extracting multiple page types
- `wiki-conversion.skill.md` — Core conversion workflow

### Changed

- Updated all skills to follow latest Agent Skill standard (YAML frontmatter + tags + priority)
- Added explicit multi-type conversion recommendations

### Improved

- Strengthened decision tree in `page-type-decision.skill.md`
- Added clear output format requirements

---

## [1.0] - 2026-06-29

### Initial Release

- First version of conversion skills based on Karpathy LLM Wiki pattern
- Basic type definitions and conversion workflow

---

*Maintained by Wiki Maintainer*
