---
type: changelog
status: active
created: 2026-08-27
updated: 2026-12-31
tags: [meta, agents]
source: AGENTS.md
---

# AGENTS.md 更新记录

> 本文件保存根目录 `AGENTS.md` 的历次修订摘要（自 2026-08-27 起）。规则正文只在 `AGENTS.md` 维护；修改该文件后在此追加一行（日期 + 改动摘要）。

- 2026-08-27：整体加固——新增目录结构（第 0 节）、阅读与检索守则、文件操作守则、Inbox 纪律；保留原 handoff 启动提醒与约定。
- 2026-12-28：结构收敛——旧 `wiki/` 已并入 `raw/`；根级导航补 `raw/` 前缀；可复用提示词以 `raw/20_Prompts/` 为资源入口，工具专用提示词保留在 `copilot/copilot-custom-prompts/`；导航与 Inbox 规则统一为 `01_Inbox/`。
- 2026-12-28：下一轮熵减——目录快照改为与工作区无关的逻辑根目录，移除过时机器路径提示。
- 2026-12-28：规则核查——handoff 增加 paused 状态并停止提醒；明确 Inbox 批量分流需先确认；校正目录快照。
- 2026-12-29：提示词集中管理——所有可复用及 Copilot 适配提示词统一归入 `raw/20_Prompts/`，以 `提示词中心.md` 为唯一入口。
- 2026-12-30：协同升级——目录快照校正（移除不存在的 `raw/20_Skills/`，skills 实际在 `raw/99_Meta/skills/`）；新增 Git 提交与隐私规则（第 6 节）、E 盘协同指针（第 8 节）；维护节顺延为第 7 节。
- 2026-12-30：知识治理——新增最小元数据 schema 与 `30_WIKI` 必须从 MOC 入链规则；`MOC-Wiki` 补齐孤岛链接。
- 2026-12-30：远端协同——用户确认 Vault GitHub 仓库为有意公开；规则改为阶段性重要更新审查后同步远端，敏感边界不放松。
- 2026-12-30：认知减负迭代——将 §4 示例 `[[链接]]` 改为行内代码，消除审计脚本误报。
- 2026-12-30：series-card 治理——新增 `raw/99_Meta/guidelines/Series-Card-Series-Spec.md`（90 概念系列卡生成规范）；`Wiki-Page-Type-Guide.md` v1.3 新增 `series-card` 类型；7 个系列总索引接入 `MOC-Wiki` / `MOC-Concepts`；630 张卡中 198 个悬空 wikilink 目标已去链；`Conversion-Tracker` 补记 7 个系列。
- 2026-12-30：handoff 收尾——两个 active handoff（提示词统一管理、项目迭代优化）已在正文标为 completed，文件重命名为 `-handoff(已完成).md`（与 `-handoff(已暂停).md` 同构）；§2 补充完成后的命名约定，避免后续 agent 误接续。
- 2026-12-31：现行契约收口——§8 改指三系统契约，旧双系统契约仅作历史；方法说明与分工同步，现行规范与实施回执分开，不改变业务记录或授权边界。
- 2026-12-31：限定自检边界——库内审计仅说明结构检查结果，不能替代外部路径可读性、交付验收或跨系统一致性的人工证据核验；不据此运行全量检查或新增同步。
- 2026-12-31：同步规则收紧——§6 明确 Obsidian 仓库每次本地提交后同步执行 `git push origin main` 并向用户报告同步结果（push 前仍须检查敏感内容）。
- 2026-12-31：更新记录迁出至本文件；`AGENTS.md` §7 改为指向本文件，「更新记录」节只留指针。
- 2026-12-31：补齐工具目录清单——§6「工具目录不入库」增列 `.workbuddy/`、`.workbuddy-ai/`（均已在 `.gitignore` 忽略，`git ls-files .workbuddy` 为 0）。
- 2026-12-31：提交规则统一为「自动提交并暴露结果」——§6 改为日常文档写完可直接 `git add` + `git commit`，回复给出实际命令、提交哈希、变更文件列表与 `git status`；提交后仍按 §6 同步执行 `git push origin main` 并报告；批量改名/移动/删除等高风险变更仍先审后交。
