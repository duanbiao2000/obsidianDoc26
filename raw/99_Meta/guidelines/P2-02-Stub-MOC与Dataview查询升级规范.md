---
type: guideline
status: active
created: 2027-01-01
updated: 2027-01-01
tags: [guideline, p2, moc, dataview, performance]
source: P2 架构优化方案（2027-01-01 实盘审计）
---

# P2-02：Stub MOC 与 Dataview 查询升级规范

> 适用范围：`raw/` 下所有 `MOC-*.md`、仪表板（Dashboard）与 Dataview 查询文档。
> 核心目标：区分「纯 Markdown 导航 MOC」「作用域受限仪表板」与「教学示例查询」，消除无界 `FROM ""` 全库扫描。

---

## 1. 现状盘点（2027-01-01 实盘基线）

### A. `MOC-*.md` 全景（19 个活跃文件）
- **已使用 Dataview（5 个）**：`MOC-Decision-Profile.md`（38 行）、`MOC-IELTS.md`（43 行）、`MOC-Journals.md`（44 行）、`MOC-Wiki.md`（129 行）、`MOC-Maintenance-Guide.md`（84 行）。
- **纯 Markdown 导航（14 个）**：大多数结构健康；**篇幅偏薄（< 30 行）待补强候选（3 个）**：
  - `raw/01_Projects/Software-Dev/MOC-Software-Dev.md`（25 行）
  - `raw/01_Projects/道德经/MOC-道德经.md`（26 行）
  - `raw/03_Resources/Research/Travel/MOC-Travel.md`（28 行）

### B. 含 `FROM ""` 的活跃文件（8 个，全部位于 `raw/30_WIKI/Dataview/`）
| 分类 | 文件 | 处置策略 |
|---|---|---|
| **教学/参考文档（6 个）** | `Dataview查询指南.md`<br>`Dataview错误处理最佳实践.md`<br>`Obsidian内置字段完全指南.md`<br>`字段速查表.md`<br>`排除特定目录的查询.md`<br>`日期函数替代方案.md` | 核查是否为 fenced code block 示例；教学示例代码**可保留或加 `LIMIT 5` 示例注释**，在审计中归入文档豁免 |
| **实际视图/索引页（2 个）** | `raw/30_WIKI/Dataview/总览仪表板.md`<br>`raw/30_WIKI/Dataview/研究笔记索引.md` | **优先改造**：收窄 `FROM` 路径并显式排除归档与模板目录 |

> 注：其余 2 处 `FROM ""` 命中在 `raw/99_Meta/reports/` 历史审计基线报告内，只读追溯不改写。

---

## 2. MOC 与查询设计标准

### A. 导航型 MOC（优先纯 Markdown，零插件依赖）
1. 核心入口 MOC（`MOC-Wiki`、`MOC-English`、`MOC-Tools` 等）以**人工精选分组 wikilink** 为主体，确保在 Obsidian 之外（GitHub、VS Code、Agent 检索）依然完整可读。
2. 至少包含：领域定位一句话 + 核心子主题分组链接 + 关联跨领域 MOC 指针。
3. 禁止用空壳 Dataview 查询替代人工精选结构（“只有标题 + 一段 `LIST FROM ""`”视为 Stub MOC）。

### B. 动态查询 / 仪表板（强制收窄作用域）
所有用于**实际运行**（非纯教学示例）的 Dataview 查询必须满足 4 条硬约束：
1. **明确目录作用域**：必须写 `FROM "raw/具体目录"`，禁止裸 `FROM ""`。
2. **显式排除噪音**：若作用域涵盖多目录，必须加 `WHERE !startswith(file.folder, "raw/04_Archive") AND !startswith(file.folder, "raw/10_Templates")`。
3. **显式限制结果数**：列表/表格默认带 `LIMIT 20` 或 `LIMIT 50`，防止大库卡顿。
4. **标注依赖与降级说明**：在 Dataview 仪表板顶部注明 `依赖插件：Dataview`；静态核心索引仍由纯 Markdown MOC 承担。

标准改造模板：
````markdown
```dataview
TABLE file.mtime AS "更新时间", status AS "状态"
FROM "raw/03_Resources/Research"
WHERE type != "moc"
SORT file.mtime DESC
LIMIT 30
```
````

---

## 3. 分批升级计划与验证标准

1. **第一批（低风险高收益）**：改造 `总览仪表板.md` 与 `研究笔记索引.md`，将 `FROM ""` 收窄为具体目录 + `LIMIT`。
2. **第二批（薄弱 MOC 补强）**：逐一核查 `MOC-Software-Dev.md`、`MOC-道德经.md`、`MOC-Travel.md` 的同目录笔记，补齐未入链的活跃笔记。
3. **第三批（既存 Dataview MOC 体检）**：抽查 5 个含 Dataview 的 `MOC-*.md`，确认无全库无界查询且均有纯 Markdown 兜底入口。
4. **验证标准**：运行 `vault_audit.py` 后，**导航 MOC 与实际仪表板的无界 `FROM ""` = 0**；所有教学文档中的 `FROM ""` 在代码注释或文档头明确标注为示例。
