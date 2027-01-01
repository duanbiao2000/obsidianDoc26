---
type: note
status: active
created: 2026-12-28
updated: 2027-01-01
tags:
  - pkm
  - obsidian
  - obsidian-cli
  - claude-code
  - automation
aliases:
  - Obsidian CLI + Claude Code 自动化手册
source: "https://www.youtube.com/watch?v=6MBq1paspVU"
---

# Obsidian CLI + Claude Code 自动化实操手册

> **重构说明**：清除 Perplexity 行内角标噪音（`reddit+4`、`csdn+1`、`x+1` 等）、修复被管道符 `|` 炸裂的 Markdown 表格、修正标题层级与代码块，删去对话尾巴。原版可在 Git 历史回溯。

## 核心原理

- **Obsidian CLI（1.12+）**：提供 `read` / `create` / `append` / `search` 等命令，让终端脚本直接操控 Vault。
- **Claude Code**：在 Vault 根目录运行，自动读取 `CLAUDE.md` 规则并执行 CLI 链式操作。
- **协同链路**：自然语言指令 → Agent 读取规则与笔记 → 调用 Obsidian CLI 写入/检索。

---

## 高价值自动化场景

### 1. 每日笔记自动汇总
```text
根据今天所有更新过的 Markdown，生成日报总结（关键事件、待办、3 条 insights），并用 obsidian daily:append 写入今日日记。
```

### 2. 跨笔记知识提炼
```text
搜索包含 "机器学习" 的笔记，用 CLI read 核心段落，生成精简结构卡片并保存为新笔记（先检查是否已存在同名文件）。
```

### 3. 任务与过期项周报
```text
执行 obsidian search overdue 提取逾期任务，按优先级分组输出本周清理清单。
```

### 4. 多平台分发改写
```text
读取当前笔记，改写成适合短图文平台的结构（短段、去废话），追加到目标草稿文件，不覆盖原文。
```

### 5. 调试与 Git 提交留痕
```text
读取最近一次 git log -1 与 diff --stat，在调试日志中生成「背景 / 改动 / 验证结果」记录。
```

### 6. 进阶脚本组合（修复后的可读版）

| 场景 | 命令 / 组合思路 | 收益 |
| :--- | :--- | :--- |
| **RSS 摘要入库** | `curl <RSS> \| claude summarize` → CLI 写入 | 批量消化订阅源 |
| **会议纪要** | `obsidian create meeting-$(date +%F).md --template agenda` + AI 补全 | 结构统一、零手工建档 |
| **库内体检** | `obsidian search` + 只读审计脚本（先 dry-run 再修复） | 保持元数据与链接干净 |
| **插件原型** | 在测试 Vault 中让 Claude Code 编写并调试插件 | 快速验证想法 |

---

## 快速启动清单

1. 在 Vault 根目录维护 `CLAUDE.md` / `AGENTS.md`（写清写入边界、命名规范与 Git 策略）。
2. 终端 `cd` 到 Vault 根目录启动 Agent，优先先做只读测试再放开写入。
3. 可选参考：[obsidian-ai-cli (GitHub)](https://github.com/blackdragonbe/obsidian-ai-cli) · [CLI + 本地知识库实践](https://notes.suhaib.in/docs/tech/utilities/building-a-local-knowledge-base-with-obsidian-and-cli-scripts/) · [Reddit 每日笔记工作流](https://www.reddit.com/r/ObsidianMD/comments/1qln9d1/how_i_take_daily_notes_in_obsidian_with_claude/)
