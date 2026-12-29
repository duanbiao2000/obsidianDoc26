---
type: handoff
task: 将项目提示词统一迁移并建立单一调用入口
status: completed
created: 2026-12-29
updated: 2026-12-29
---

# 提示词统一管理-handoff · 从这里继续

> 给任何 agent：用户说"继续 提示词统一管理"时，读本文件并从「下一步」继续，不重复已完成的部分。本文件应放在 `raw/99_Meta/handoff/`，文件命名为 `<任务名>-handoff.md`。

## 当前位置

- 已完成：目录盘点显示 `raw/20_Prompts/` 有 11 篇 Markdown，`copilot/copilot-custom-prompts/` 有 230 篇；后者包含提示词、分类索引与维护工具。
- 已确认：用户批准以 `raw/20_Prompts/` 为唯一根目录，并以 [[提示词中心]] 为唯一主入口。
- 已完成：按批准清单迁移 230 篇 Copilot Markdown，并重命名 10 篇现有提示词和 74 篇 Copilot 提示词；所有文件目标路径均通过执行前校验。
- 已完成：更新主入口、分类索引、Copilot 使用指南、文件索引、6 个 MOC、Dataview 查询、使用追踪器路径、跨工具 `sources` 链接、`AGENTS.md` 和目录结构说明。
- 已完成：将 12 篇导航、模板和参考文档的 Copilot slash/context-menu 开关关闭；可执行提示词保持可调用。
- 环境限制：工作区没有 `.obsidian` 配置目录，Obsidian 未运行，无法验证 Copilot/Templater 是否自动加载新目录；需要在 Obsidian 中检查或设置 `raw/20_Prompts/Copilot/`。
- **下一步**：本轮迁移与文档更新已完成；用户在 Obsidian 中验证插件加载后，如有目录配置问题再处理。

## 之后

- 静态校验所有迁移目标、MOC wikilinks、目录查询和非调用文档的命令开关。
- Obsidian 实际加载行为需在应用启动后验证。

## 关联

- [[raw/20_Prompts/提示词中心]]
- [[raw/20_Prompts/Copilot/Copilot提示词使用指南]]
- [[AGENTS]]
