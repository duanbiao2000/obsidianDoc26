# 本库 Bases 实例与常用模式

按需读取。本库现有 10 个 `.base`，集中在 `raw/30_WIKI/Dashboard/` 与 `raw/30_WIKI/DataBase/BASE/`；新建前先看同类实例。

## 1. 实有文件（2027-01-01）

| 文件 | 用途 | 关键写法 |
|---|---|---|
| `Dashboard/01_Inbox.base` | 收件箱看板 | `filters` 限定 `01_Inbox` + 时间排序 |
| `Dashboard/02_Recent.base` | 最近改动 | `file.mtime` 排序 |
| `Dashboard/04_Projects.base` | 活跃/沉睡项目 MOC | `formula.days_since_modified` + 不同视图不同 `filters` |
| `Dashboard/05_Journals.base` | 日记汇总 | 按日期/文件夹过滤 |
| `Dashboard/06_Health.base` | 健康类笔记 | 标签/属性过滤 |
| `DataBase/BASE/本日/本周/本月/上月/近3日笔记.base` | 时间窗口笔记 | `file.mtime >= today() - duration("7d")` |

## 2. 常用片段

按相对时间过滤（本日/本周/本月）：

```yaml
filters:
  and:
    - file.ext == "md"
    - file.mtime >= today() - duration("7d")
views:
  - type: table
    name: 本周
    order: [file.name, file.mtime, file.path]
    sort:
      - property: file.mtime
        direction: DESC
    columnSize:
      file.name: 260
```

跨视图差异化筛选（活跃/沉睡项目）：

```yaml
filters:
  and:
    - 'file.inFolder("raw/01_Projects")'
    - 'file.ext == "md"'
formulas:
  days_since_modified: '(today() - file.mtime).days'
views:
  - type: table
    name: 活跃
    filters:
      and:
        - 'file.name.contains("MOC")'
        - 'formula.days_since_modified <= 30'
  - type: table
    name: 沉睡
    filters:
      and:
        - 'file.name.contains("MOC")'
        - 'formula.days_since_modified > 30'
```

## 3. 约定与坑

- 带引号的表达式用 YAML 单引号包裹（内部双引号保留），例如 `'if(file.folder == "raw/01_Projects", "根目录", file.folder.split("/")[2])'`。
- `views[].name` 是 `![[My Base.base#View Name]]` 的锚点，改名需同步搜索全库改引用。
- 公式访问日期做减法时用 `.days` 取数值；`duration("7d")` 只能与日期直接比较。
- 视图 `order`/`groupBy`/`summaries` 只能引用 `file.*`、`note.*` 或已声明 `formula.*`。
- 写完后运行 `python .agents/skills/obsidian-bases/scripts/validate_base.py` 做结构 lint（无第三方依赖），并在 Obsidian 里打开确认渲染。
