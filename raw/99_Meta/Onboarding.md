# Vault Onboarding Guide

**Purpose**: 用一页说明当前 Vault 的入口、目录职责和维护方式。

> 当前只有一个内容根目录 `raw/`。旧方案中的根级 `wiki/` 已合并进 Vault；
> 当前目录规则以 [[目录结构说明]] 为准。

---

## 1. 这个 Wiki 是做什么的？

这是一个 PARA 结构的个人知识库，`raw/` 是长期内容的唯一事实来源：

- 新内容先进入根目录 `01_Inbox/`，再分流到 `raw/`。
- 项目、领域、资源、日志分别归入 `raw/01_Projects/`、`raw/02_Areas/`、`raw/03_Resources/`、`raw/05_Journals/`。
- 长青概念与方法集中在 `raw/30_WIKI/`；提示词和模板分别位于 `raw/20_Prompts/`、`raw/10_Templates/`。
- `raw/99_Meta/` 保存维护说明、脚本、转换记录和 handoff。

---

## 2. 核心入口（MOC 系统）

这个 Wiki 通过以下几个 MOC（Map of Content）进行导航：

| MOC | 作用 | 路径 |
|-----|------|------|
| **MOC-Wiki** | 整个 Wiki 的总入口 | `raw/30_WIKI/MOC-Wiki.md` |
| **MOC-Concepts** | 所有核心概念的聚合 | `raw/30_WIKI/concepts/MOC-Concepts.md` |
| **MOC-Meta** | 方法、模板、Skill 的聚合 | `raw/99_Meta/MOC-Meta.md` |
| **MOC-English** | English 领域入口 | `raw/02_Areas/English/MOC-English.md` |
| **MOC-IELTS** | IELTS 项目入口 | `raw/01_Projects/IELTS-Prep/MOC-IELTS.md` |

**推荐从 `MOC-Wiki.md` 开始浏览**。

---

## 3. 目录结构说明

```text
Vault/
├── 01_Inbox/                # 唯一捕获入口
├── copilot/                 # Copilot 工具数据
└── raw/
    ├── 01_Projects/
    ├── 02_Areas/
    ├── 03_Resources/
    ├── 05_Journals/
    ├── 10_Templates/
    ├── 20_Prompts/
    ├── 20_Skills/
    ├── 30_WIKI/
    └── 99_Meta/
```

### 各目录职责

| 目录 | 存放内容 | 典型页面类型 |
|------|----------|--------------|
| `raw/01_Projects/` | 有明确产出的项目 | IELTS、软件开发 |
| `raw/02_Areas/` | 长期维护的领域 | English、Coding、Career |
| `raw/03_Resources/` | 外部参考资料 | Books、Tools、Research |
| `raw/30_WIKI/` | 长青概念、方法、速查与导航 | Concepts、Methods、QuickRef |
| `raw/99_Meta/` | Vault 维护资料 | 指南、脚本、跟踪、handoff |

---

## 4. 常用操作

### 检查 MOC

```powershell
py -3 .\raw\99_Meta\scripts\suggest-moc-links.py
```

该脚本只输出建议，不会自动修改 MOC。每周状态检查与目录报告使用：

```powershell
.\raw\99_Meta\scripts\weekly_maintenance.ps1
```

### Wiki 转换规则

参考 `raw/99_Meta/skills/wiki-conversion.skill.md` 和 `raw/99_Meta/SCHEMA.md`。
不要创建根级 `wiki/`，也不要为了满足旧规范而拆分内容。

### 新建页面时的注意事项

1. 先读实际内容，再判断归属；不要只按标题移动。
2. 只在确有用途时使用模板和 frontmatter。
3. 添加有助于检索的链接，不为数量指标补链接。
4. 新页面值得成为导航入口时，再更新对应 MOC。

---

## 5. 推荐阅读顺序

1. `HOME.md`（日常首页）
2. `raw/99_Meta/目录结构说明.md`（当前目录规则）
3. `raw/30_WIKI/MOC-Wiki.md`（长青知识入口）
4. `raw/99_Meta/知识库定期维护操作指导书.md`（当前维护入口）

---

*本指南描述当前 Vault 结构；历史的独立 `wiki/` 方案见 `SCHEMA.md` 的历史部分。*
