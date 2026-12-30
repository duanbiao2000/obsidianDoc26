---
tags: [dashboard, tasks]
created: 2026-06-26
updated: 2026-12-30
---

## ✅ 行动看板（学习与捕获轻量视图）

> 运营/生活/项目待办主位置：`E:\05_总控台\待办与台账\`。本看板仅汇总 Vault 内显式标记 `#todo` 或 `#next` 的任务（或 `01_Inbox` 内待分流任务），避免学习练习 checkbox 污染首页。
> 任务写法：`- [ ] 内容 #todo 📅 2026-12-31`

### 今日到期 + 已逾期

```tasks
not done
(tag includes #todo) OR (tag includes #next) OR (path includes 01_Inbox)
(due before tomorrow) OR (due today)
sort by due
limit 15
```

### 本周到期

```tasks
not done
(tag includes #todo) OR (tag includes #next) OR (path includes 01_Inbox)
due after yesterday
due before in 7 days
sort by due
limit 20
```

### 无截止日期（显式 #todo / #next）

```tasks
not done
(tag includes #todo) OR (tag includes #next)
no due date
sort by path
limit 15
```

### 按区域筛选（仅显式标记）

```tasks
not done
(tag includes #todo) OR (tag includes #next) OR (path includes 01_Inbox)
group by folder
limit 30
```
