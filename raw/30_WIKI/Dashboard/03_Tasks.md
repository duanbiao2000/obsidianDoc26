---
tags: [dashboard, tasks]
created: 2026-06-26
---

## ✅ 行动看板

> 📦 需要插件：**Tasks**（Settings → Community plugins → 搜索 "Tasks"）
> 任务写法：`- [ ] 内容 📅 2026-06-30 #标签`

### 今日到期 + 已逾期

```tasks
not done
(due before tomorrow) OR (due today)
sort by due
limit 15
```

### 本周到期

```tasks
not done
due after yesterday
due before in 7 days
sort by due
limit 20
```

### 无截止日期的任务

```tasks
not done
no due date
sort by path
limit 15
```

### 按区域筛选

```tasks
not done
(path includes 01_Projects) OR (path includes 02_Areas)
group by folder
limit 30
```
