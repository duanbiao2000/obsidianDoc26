---
type: reference
status: active
created: 2026-12-28
updated: 2027-01-01
tags:
  - mcp
  - obsidian
  - tools
  - reference
aliases:
  - MCP Obsidian 工具速查
source: "MCP Obsidian 工具定义快照"
---

# MCP Obsidian 工具速查（12 个工具）

> **重构说明**：删除 AI 对话首尾与重复的场景表，合并为一张带关键参数的单页速查表。原版可在 Git 历史回溯。

| 类别 | 工具名 | 功能 | 关键参数 / 注意 |
| :--- | :--- | :--- | :--- |
| **浏览** | `obsidianListFilesInVault` | 列出 Vault 根目录文件与文件夹 | — |
| | `obsidianListFilesInDir` | 列出指定目录下文件与子项 | `dirpath` |
| **读取** | `obsidianGetFileContents` | 读取单个文件全文 | `filepath` |
| | `obsidianBatchGetFileContents` | 批量读取多个文件并拼接返回 | `filepaths[]` |
| **搜索** | `obsidianSimpleSearch` | 简单全文搜索 | `query`, `context_length` |
| | `obsidianComplexSearch` | 高级搜索（JsonLogic / glob / regex / 标签组合） | JsonLogic 表达式 |
| **编辑** | `obsidianAppendContent` | 追加内容到新建或已有文件末尾 | `filepath`, `content` |
| | `obsidianPatchContent` | 按标题 / 块引用 / Frontmatter 精确插入或替换 | `target_type`, `target`, `operation`, `content` |
| | `obsidianDeleteFile` | **高危**：删除文件或目录 | 必须显式传 `confirm: true` |
| **周期笔记** | `obsidianGetPeriodicNote` | 获取当前周期笔记（daily/weekly/monthly/quarterly/yearly） | `period` |
| | `obsidianGetRecentPeriodicNotes` | 获取最近 N 篇周期笔记 | `period`, `limit`, `include_content` |
| **变更追踪** | `obsidianGetRecentChanges` | 获取最近修改的文件列表 | `days`, `limit` |
