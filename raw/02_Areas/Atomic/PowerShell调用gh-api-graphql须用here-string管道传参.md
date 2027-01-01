---
type: atomic
status: seed
created: 2027-01-01
updated: 2027-01-01
tags:
  - coding
  - powershell
  - github-cli
  - windows
source: "antigravity-history:4d6821f5"
---

# PowerShell 5.1 调用 gh api graphql 须用 here-string 管道传参

## 核心主张

在 Windows PowerShell 5.1 中使用 `gh api graphql -f query='...'` 内联传递含双引号的 GraphQL 查询时，参数解析会剥离双引号导致服务端报错（如把 `"flight-board"` 误解析为减号表达式 `Expected type 'number'`）。应改用**单引号 here-string 经管道传给 `--input -`**。

## 正确写法

```powershell
@'
{"query":"query { repository(owner: \"OWNER\", name: \"REPO\") { issues(first: 20, states: OPEN) { nodes { number title } } } }"}
'@ | gh api graphql --input -
```

## 要点

- 必须使用单引号 here-string（`@' ... '@`），避免 PowerShell 提前展开变量或处理转义。
- 适合所有包含嵌套引号或特殊字符（如 `-`）的 `gh api` GraphQL 查询。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2027-01-01_历史对话沉淀清单.md`
