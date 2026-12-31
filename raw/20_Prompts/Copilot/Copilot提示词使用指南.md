---
tags:
  - prompt
created: 2026-06-05
updated: 2026-12-29
copilot-command-context-menu-enabled: false
copilot-command-slash-enabled: false
copilot-command-context-menu-order: 10
copilot-command-model-key: ""
copilot-command-last-used: 0
---
tags:
  - Domain/AI/PromptEngineering
  - Type/Reference
copilot-command-context-menu-enabled: false
copilot-command-slash-enabled: false
copilot-command-context-menu-order: 9007199254740991
copilot-command-model-key: ""
copilot-command-last-used: 0
---
# Copilot 提示词使用指南

> 从全库唯一入口 [[提示词中心]] 开始；本页仅说明 Copilot 适配版的调用和维护方法。

## 查找与调用

1. 从 [[Copilot提示词分类索引]] 选择任务类别，或在 Obsidian 搜索框按 `KM-`、`TH-`、`WR-` 等前缀筛选。
2. 打开目标提示词查看输入要求，再用其文件名对应的 slash 命令调用。
3. 截至 2026-12-31，本机 Obsidian 未安装 `copilot` 插件（`.obsidian/community-plugins.json` 仅见 `github-copilot`），`copilot-command-*` 字段与 slash 命令无法在本地生效；请按正文复制使用。若日后启用 Copilot 插件，再在设置中检查自定义提示词文件夹是否为 `raw/20_Prompts/Copilot/`。

## 维护约定

- 每篇可执行提示词使用清楚的类别前缀和任务名称；管理文档、分类索引、MOC、Dataview 示例及参考示例不作为可调用命令。
- 新增或改名提示词后，更新对应 MOC 与 [[_Copilot提示词文件索引]]。
- 若有跨工具基准版，在基准版与工具适配版的 `sources` 属性中互相链接；适配版必须有明确差异，避免维护相同正文副本。
- 使用追踪模板位于 [[提示词使用追踪工具]]，统计文件路径为 `raw/20_Prompts/Copilot/usage_stats.json`。
