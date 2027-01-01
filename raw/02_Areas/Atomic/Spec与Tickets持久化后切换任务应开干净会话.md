---
type: atomic
status: seed
created: 2027-01-01
updated: 2027-01-01
tags:
  - methodology
  - llm-agentic
  - workflow
  - context-management
source: "antigravity-history:025388b2,196c2ca8"
---

# Spec 与 Tickets 持久化后切换任务应开干净会话

## 核心主张

当仓库约定（`AGENTS.md`）、完整 Spec 与带依赖边的 Tickets 已经持久化到 Issue Tracker 后，切换工作区或推进下一阶段任务时应**直接新开干净会话按指针读取**，而不是搬运冗长的头脑风暴历史。

## 为什么有效

1. **避免旧规则污染**：旧会话常带着上一工作区（如知识库）的约束与试错噪音，切到代码仓库后容易产生规则冲突。
2. **上下文窗口最大化**：每张纵向切片 Ticket 本身按“单个干净上下文窗口可完成”设计，直接读 `AGENTS.md` + 目标 Spec/Ticket 即可进入执行。
3. **验证闭环**：只要交接指针清晰，新会话的产出错漏率更低、可复现性更强。

## 实证参考

在 `flight-board` 项目中，方案讨论与 Spec/Tickets（`#1`–`#11`）持久化到 GitHub Issues 后，切换到项目工作区直接新开会话，仅以一句指针指令读取 `AGENTS.md` 与 Issue `#1`/`#2`，即零损耗完成 monorepo 脚手架、Schema 与测试（10/10 通过）。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2027-01-01_历史对话沉淀清单.md`
