---
type: prompt
status: active
created: 2026-05-29
updated: 2027-01-02
tags:
  - prompt
  - Domain/AI/PromptEngineering
  - Type/Reference
source: ""
copilot-command-context-menu-enabled: false
copilot-command-slash-enabled: true
copilot-command-context-menu-order: 9007199254740991
copilot-command-model-key: ""
copilot-command-last-used: 0
view-count: 3
related:
  - "[[TH-论题与结论]]"
  - "[[TH-系统化提问]]"
---

# Prompt：笔记核心要点速览（Callout + 语义化命名）

## 任务

阅读 `{activeNote}`，完成两件事：

1. 在恰当位置加入 **Obsidian callout**，帮助我快速扫读与记住核心要点。
2. 按下方规范生成 **3 条以上语义化命名**供我挑选。

## 1. Callout 规范

用 1–3 个 callout 概括，不要整段重贴原文，不改原意：

```markdown
> [!summary] 核心要点
> - 只写读完必须留下的 2–4 条。

> [!tip] 怎么用
> 一句可执行动作或应用场景。

> [!warning] 边界 / 易错
> 一句适用边界或反例（没有可省略）。
```

要求：每条 callout 控制在 4 行内；位置放在对应段落开头或文末。

## 2. 语义化命名规范

- **格式**：`[领域]-[核心概念]-[特性修饰]`
- **示例**：`认知心理学-工作记忆-容量限制`
- **具体命名**（示例）：
  1. `学习系统-间隔复习-遗忘曲线`
  2. `提示工程-输出契约-字段约束`
  3. `笔记写作-原子卡片-单想法`
- 要求：简明、精确、有启发性；标出首选；3 条以上。

## 3. 输出顺序

1. 改写后的笔记（只动 callout 与必要格式）
2. 命名候选（编号 + 推荐标记）

> 原笔记开头误贴了 Obsidian 官方文档的两段 callout 英文示例（“Highlights information…”），已换成可直接执行的中文模板；无意义的“### 1.2”编号已去掉。
