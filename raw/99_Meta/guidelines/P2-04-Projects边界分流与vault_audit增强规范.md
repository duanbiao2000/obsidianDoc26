---
type: guideline
status: active
created: 2027-01-01
updated: 2027-01-01
tags: [guideline, p2, projects, para, audit, script]
source: P2 架构优化方案（2027-01-01 实盘审计）
---

# P2-04：01_Projects 边界分流与 vault_audit.py 增强规范

> 适用范围：`raw/01_Projects/` 与 `raw/99_Meta/scripts/vault_audit.py`。
> 核心目标：澄清 Project 与 Area 的准入边界（防止长期领域堆积在项目区），并基于 `vault_audit.py` 现有能力做精准增量增强，避免重复造轮子。

---

## 1. `raw/01_Projects/` 实盘分类与分流原则（2027-01-01）

当前共 7 个一级目录。按 PARA 定义：**Project 必须有明确截止日期或可验收产物**；无截止日期、持续维护的领域属于 **Area**。

| 目录 | 文件数 | 性质判定 | 建议策略 |
|---|---|---|---|
| `IELTS-Prep/` | 359 | **真项目**（明确考试目标与产出，含活跃并发任务 `IELTS-7.5/`） | **保留不动**；考完后整体评估归档或沉淀语言资产到 `02_Areas/English/` |
| `外贸销售准备/` | 2 | **阶段性项目**（求职/岗位准备手册） | **保留**；目标阶段完成后归档至 `04_Archive/` |
| `Decision-Profile/` | 22 | **长期运行系统**（决策卡片 + 画像持续迭代，无终点） | 暂保留以兼容技能/现有路径；若迁移至 `02_Areas/` 需同步更新 `decision-loop` 技能路径 |
| `Anki-Cards/` | 2 | **产出容器**（当前仅 2 份雅思超级卡） | 候选并入 `IELTS-Prep/` 或 `02_Areas/English/`（先确认是否还会放非雅思卡） |
| `Speech/` | 3 | **专项训练/稿件**（含演讲稿与短交传材料） | 若无近期演讲截止日期，候选迁至 `02_Areas/English/` 或 `03_Resources/` |
| `Software-Dev/` | 6 | **长期学习资料**（含 `MOC-Software-Dev.md`、数据集与工具清单） | 与 `02_Areas/Coding/` 高度重叠，候选逐步合并入 `02_Areas/Coding/` |
| `道德经/` | 7 | **长期主题研读**（哲学笔记与认知杠杆） | 与 `02_Areas/Philosophy/` 高度重叠，候选合并入 `02_Areas/Philosophy/` |

> **非破坏性原则**：以上迁移候选均须先核查活跃入链、技能/脚本引用并取得用户确认后分批执行；**不批量动 `IELTS-Prep/` 与 `Decision-Profile/`**。

---

## 2. `vault_audit.py` 现有能力核查（避免重复开发）

经 2027-01-01 实读 `raw/99_Meta/scripts/vault_audit.py`（709 行），**以下检查已内置**：
- 资产盘点与 Frontmatter 覆盖率
- 链接解析（相对路径 → Vault 根 → 唯一裸文件名）、歧义目标与断链
- 孤岛/浮动笔记、未引用附件、极小/空文件
- 重复基名（Duplicate basenames）与重复内容哈希
- Stub MOC 宽泛 Dataview 查询检测
- 配置卫生（`.gitignore`、CRLF、过期路径、空备份、Git 垃圾）与根页面链接健康

---

## 3. `vault_audit.py` 精准增量增强清单（真正缺失的能力）

后续迭代脚本时，仅聚焦以下 4 项真实缺口：

1. **P0/P1 已清理旧路径回归检测**：
   - 新增禁用旧路径表（`STALE_PATHS`），自动扫描活跃 `.md` 正文中是否重新出现已迁出/已删除路径：
     - `raw/03_Resources/Tools/Prompts技巧`
     - `raw/99_Meta/quickref`
     - `raw/99_Meta/Specs`
     - `raw/02_Areas/transcript`
     - `raw/10_Templates/copilot`
     - `raw/99_Meta/pathtree.txt`
     - `raw/03_Resources/Research/books/*.pdf` / `*.epub`（防止版权书回流）
   - 自动排除 `raw/04_Archive/`、`raw/99_Meta/archive/`、`raw/99_Meta/reports/`、`raw/05_Journals/Daily/`。

2. **结构性重复基名白名单（降噪）**：
   - 将 `README`、`SKILL`、`00-总索引-MOC` 以及 `IELTS-7.5/materials/` 固定槽位名（`01-核心词汇与搭配` 等）拆分为「结构性同名（INFO）」，使报告顶部仅突出**真语义碰撞**（如 `Jane-Jacobs`、`成长型思维`）。

3. **`FROM ""` 查询上下文区分（降噪）**：
   - 在宽泛 Dataview 检测中，区分 `fenced code block` 内的**教学示例**（尤其 `raw/30_WIKI/Dataview/` 下指南文档）与**实际仪表板 / `MOC-*.md`**，避免长期误报淹没真实问题。

4. **兼容既有基线**：
   - 所有新增规则保持只读、默认不破坏既有 `--json` 字段；建议以新段落 `P2 Hygiene Checks` 或可选开关输出，确保与 `2026-12-30` 基线报告可横向对比。

---

## 4. 验收标准

- `01_Projects/` 分流：每次仅迁移 1 个确认完毕的小目录，逐个验证路径与 MOC 入链，独立提交并推送。
- `vault_audit.py` 增强：修改后运行一次全库只读审计（不破坏基线），验证 4 项新增检测输出准确、误报率为 0、无跨目录写操作。
