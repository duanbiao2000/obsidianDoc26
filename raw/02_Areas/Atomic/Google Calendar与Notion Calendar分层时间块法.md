---
type: atomic
status: seed
created: 2026-12-31
updated: 2026-12-31
tags:
  - methodology
  - calendar
  - timeblocking
  - toolchain
source: "antigravity-history:2e8318e7"
---

# Google Calendar 与 Notion Calendar 分层时间块法

## 核心主张

不要把日历变成第四套独立的任务清单：**Google Calendar 作底层时间总线，Notion Calendar 作前端统一驾驶舱**；日历只排“确定要花整块时间做”的事，5–15 分钟的零碎杂事留在 Notion 列表里批量处理。

## 职责分工与最小子日历分层

- **Google Calendar（底层存储 & 外部生态）**：拆分为 **3 个颜色子日历**即可（超过 5 个会增加新建摩擦）：
  1. **主日历（硬日程）**：外部会议、预约、出行、不可移动的约定。
  2. **深度工作（Timeblock）**：专注推进核心项目的预留时段，按需占位防打扰。
  3. **节律（固定习惯）**：运动、每周复盘与三系统对账等重复性节律。
- **Notion Calendar（前端统一视图）**：同时渲染上述 Google 子日历，并叠加按 **`计划日期`** 展示的 Notion `任务` 日历视图；拖拽方块可直接同步回写 Notion 日期。

## 三条避坑边界

1. **未决定哪天做的事不进日历**：留在 Notion `任务` 库等待排期。
2. **零碎杂事不塞满日历**：5–15 分钟小任务放「今天计划」列表批处理，避免一旦延误整张日历失真。
3. **日历面向未来，不做历史档案**：过期未完任务直接改期或退回列表；事实归 E 盘，方法归 Obsidian。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2026-12-31_历史对话沉淀清单.md`
- 关联：[[Notion Calendar挂载数据库须先建Calendar视图]]、[[raw/30_WIKI/methods/Three-System-Workflow|三系统协作：按职责划界，不复制同一份工作]]
