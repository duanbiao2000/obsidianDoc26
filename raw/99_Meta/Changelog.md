# Wiki Changelog

本文档记录 Wiki 结构和重要规范的重大变更。

---

## [1.4] - 2026-12-30

### Added

- `raw/99_Meta/guidelines/Series-Card-Series-Spec.md`：90 概念系列卡（series-card）生成规范
- `Wiki-Page-Type-Guide.md` v1.3：新增 `series-card` 类型
- `MOC-Wiki.md` / `MOC-Concepts.md`：新增「概念卡系列」区块，收录 7 个系列总索引

### Fixed

- 630 张系列卡中 198 个悬空 wikilink 目标（287 处引用）已去链
- `Conversion-Tracker.md` 补记 7 个 series-card 系列

---

## [1.3] - 2026-07-01

### Added

- Created `methods/` directory
- Created `areas/MOC-Areas.md`, `areas/English.md`, `areas/Career.md`
- Created `meta/Wiki-Architecture.md`
- Created `meta/MOC-PKM.md`, `meta/MOC-Thinking.md` (skeleton)
- Created `meta/Changelog.md`

### Changed

- Migrated `templates/` to `meta/templates/`
- Migrated `quickref/` to `meta/quickref/`
- Removed `INDEX.md` (navigation responsibility moved to `MOC-Wiki.md`)
- Updated `MOC-Meta.md` with clearer section partitioning
- Optimized `update-moc.py` (v2.0)

### Improved

- Added MOC maintenance reminder in `conversion-agent.skill.md`
- Established Wiki version release mechanism

---

## [1.2] - 2026-06-29

### Added

- Wiki Style Upgrade Rules
- `Wiki-Note-Quality-Checklist.md`
- Knowledge Explosion related documents and constraints

### Changed

- Updated `conversion-agent.skill.md` with file saving rules

---

## [1.1] - 2026-06-29

### Added

- Core MOC system (`MOC-Wiki`, `MOC-Concepts`, `MOC-Meta`)
- Agent Skill system
- Type definitions and decision framework

---

*版本号遵循 [语义化版本](https://semver.org/) 思想，重大结构变更会提升主版本号。*
