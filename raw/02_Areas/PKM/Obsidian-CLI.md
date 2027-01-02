---
type: note
status: in-progress
created: 2026-12-28
updated: 2027-01-02
tags:
  - obsidian
  - cli
  - tool
source: ""
---

# Obsidian CLI：官方内置 vs 第三方（命令样例）

> 2027-01-02 质检：原笔记带搜索角标（`sspai+1`、`help.obsidian+1`），且版本/许可证要求未核实；以下保留命令样例，**使用前以你机器上的 `obsidian --help` 与官方文档为准**。

## 两种 CLI

- **官方内置 CLI**：Obsidian 内置（原笔记称 1.12+，需 Catalyst 许可证启用）——在设置中开启 CLI，默认针对当前工作目录的 Vault。
- **第三方工具**：如 `Yakitrak/obsidian-cli`（社区项目）。

## 官方 CLI 命令样例

- 打开今日每日笔记：`obsidian daily`
- 追加任务到每日笔记：`obsidian daily:append content="- [ ] 买菜"`
- 搜索笔记：`obsidian search query="会议笔记"`
- 创建笔记并打开：`obsidian create name="新笔记" content="# 标题\n正文" open`
- 列出所有任务：`obsidian tasks`
- 读取当前文件：`obsidian read`
- 执行 Obsidian 命令：`obsidian command id="editor:toggle-bold"`

## 边界与待核实

- 原笔记没记录实测版本/系统环境；“必须 Catalyst”“1.12+”等说法需按官方文档核实。
- 若只是批量读写 Markdown，直接操作文件/Git 常常更简单，不必为了 CLI 折腾许可证。
