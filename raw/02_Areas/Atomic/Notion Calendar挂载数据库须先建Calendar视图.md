---
type: atomic
status: seed
created: 2026-12-31
updated: 2026-12-31
tags:
  - notion
  - notion-calendar
  - troubleshooting
  - toolchain
source: "antigravity-history:2e8318e7"
---

# Notion Calendar 挂载数据库须先建 Calendar 视图

## 核心主张

在 Notion Calendar 中添加 Notion 数据库（如 `任务` 或 `项目`）时，若看不到 `计划日期` 或 `Deadline` 等日期字段选项，通常不是字段不存在，而是数据库**缺少 `Calendar`（或 `Timeline`）类型视图**。

## 问题与根因

- **现象**：数据库中确实有 `计划日期`、`截止` 等 `Date` 属性，但仅有 `Table`、`Board` 或 `List` 视图时，Notion Calendar 侧边栏无法将其识别为可挂载日程源。
- **根因**：Notion Calendar 依赖数据库里已显式配置日期轴的日历/时间线视图来映射事件时间范围。

## 解决步骤

1. 在目标 Notion 数据库新建一个 **`Calendar`** 视图（例如命名为 `日历｜计划日期`）。
2. 将日历依据字段设为对应日期属性（通过 UI 设置，或使用 `notion-create-view` 传入 `CALENDAR BY "计划日期"`）。
3. 按需过滤掉终态记录（如 `FILTER "状态" != "已完成"; FILTER "状态" != "已取消"`），避免过期已完成条目铺满日历。
4. 回到 Notion Calendar 刷新并从侧边栏 **Notion → `+`** 挂载该数据库即可拖动时间块并反向同步日期。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2026-12-31_历史对话沉淀清单.md`
- 关联：[[Google Calendar与Notion Calendar分层时间块法]]
