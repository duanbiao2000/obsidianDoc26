---
type: methodology
status: active
created: 2026-12-31
updated: 2026-12-31
tags: [pkm, methodology, metacognition, measurement, heuristic-calibration]
source: "会话实践（commit 4bc1373）"
---

# 认知投入占比校准法（cognitive_ratio）

> **一句话主张**
> 用一个只读、极简、每周只看一次的 7 天变动占比脚本，把“我感觉最近挺努力”的模糊体感，校准成可核验的 `OUTPUT / INPUT / BUILDING` 结构分布——并强制配合 `--show-files` 区分“AI 生成素材”与“本人真实产出”。

## 1. 背景与要解决的问题

- **触发情境**：在 [[认知熵增管理系统]] 中新增第 6 种状态 `BUILDING`（造系统回避执行）后，需要一个不靠“感觉”的客观镜子来观察自己近期的投入倾斜。
- **对应盲点**：[[raw/01_Projects/Decision-Profile/Profile|我的决策画像]] 中的 `heuristic-calibration`（偏爱感觉评估）与 `BUILDING` / [[系统完成度阈值幻觉]]。
- **为什么允许建这个脚本**：它是**只读温度计**，不是新系统。明确边界：**不加仪表盘、不设自动定时任务、不扩复杂打分**；跑完看一眼就关，切回真实输出。

## 2. 分类口径与判定规则

脚本路径：`raw/99_Meta/scripts/cognitive_ratio.py`（登记于 `raw/99_Meta/scripts/README.md`，纯 Python 标准库、只读、无硬编码机器路径）。

| 分类 | 归属路径规则（优先级自上而下） | 诊断阈值（按权重占比） |
| :--- | :--- | :--- |
| **`BUILDING`** | `AGENTS.md` / `CLAUDE.md` / `HOME.md` / `Dashboard++.md`；`raw/99_Meta/`、`raw/10_Templates/`、`raw/20_Prompts/`、`raw/30_WIKI/`；任意 `MOC-*.md`、`README.md`、`_Index_of_01_Inbox.md` | **≥ 45%** → 触发警告：冻结结构修改，切回 30 分钟最小闭环产出 |
| **`ARCHIVE`** | `raw/04_Archive/` | — |
| **`INPUT`** | `01_Inbox/`、`raw/03_Resources/` | **≥ 50% 且 `OUTPUT` < 25%** → 触发 [[收藏不等于学习]] 闸门：每条输入绑定 3 分钟输出 |
| **`OUTPUT`** | `raw/01_Projects/`、`raw/05_Journals/Daily/`、`raw/05_Journals/Reflection/`、`raw/02_Areas/Atomic/`、`ME.md` | **≥ 40%** → 提示状态健康，保持节奏 |
| **`AREA_OTHER`** | 其余 `raw/02_Areas/` | — |

> 注：优先判定 `BUILDING` 是为了防止项目目录里的 `MOC-*.md`、`README.md` 等维护动作被误计入 `OUTPUT`。

## 3. 标准调用方式

默认按 `git` 改动行数统计近 **7 天**，时间窗与数据源均可自定义：

```powershell
# 默认：近 7 天（按 git 改动行数，贴近真实变动量）
py -3 .\raw\99_Meta\scripts\cognitive_ratio.py

# 自定义滚动天数
py -3 .\raw\99_Meta\scripts\cognitive_ratio.py --days 14

# 自定义起止日期 + 展开 Top 5 文件（强烈建议配合使用）
py -3 .\raw\99_Meta\scripts\cognitive_ratio.py --since 2026-12-30 --until 2026-12-31 --show-files

# 查看未提交文件的本地变动（按文件系统 mtime 字节）
py -3 .\raw\99_Meta\scripts\cognitive_ratio.py --days 3 --source mtime

# 机器可读 JSON 输出
py -3 .\raw\99_Meta\scripts\cognitive_ratio.py --days 7 --json
```

*(若本机未安装 `py` 启动器，用 `python` 替换 `py -3`。)*

## 4. 基线快照（可回溯锚点：2026-12-31）

### 4.1 近 7 天基线（`2026-12-25 ~ 2026-12-31`，git 口径）

| 分类 | 文件数 | 文件占比 | 改动行数 | 权重占比 |
| :--- | :---: | :---: | :---: | :---: |
| `OUTPUT`（产出 / 决策 / 反思 / 原子） | 208 | 14.8% | 2,993 | **12.9%** |
| `INPUT`（阅读 / 收藏 / 资源 / 捕获） | 23 | 1.6% | 712 | **3.1%** |
| `BUILDING`（系统 / 工具 / 模板 / 规则 / WIKI） | 1,099 | 78.3% | 18,813 | **81.2%** |
| `AREA_OTHER`（长期领域整理） | 70 | 5.0% | 623 | 2.7% |
| `ARCHIVE`（归档） | 4 | 0.3% | 16 | 0.1% |

- 诊断输出：`⚠️ 警告：BUILDING 占比偏高（疑似“造系统回避执行”），建议冻结结构修改、切回 30 分钟最小闭环产出。`
- 上下文说明：12-28～12-30 包含大规模结构整理与归档重构，拉高了 `BUILDING` 占比。

### 4.2 单日对照（`2026-12-31`）

- `OUTPUT`: **55.5%**（1,105 行 / 33 文件） · `INPUT`: **22.6%** · `BUILDING`: **19.5%** · `AREA_OTHER`: **2.3%**
- 诊断输出：`✅ 状态健康：OUTPUT 占主导，保持当前节奏。`

## 5. 教练式防误读边界（关键局限）

1. **只测 Vault 文件变动，不测线下真实投入**：无法统计线下开口录音、纸书阅读、Notion 行动推进或 E 盘档案交付耗时。
2. **百分比必须搭配 `--show-files` 解读**：2026-12-31 当天虽显示 `OUTPUT 55.5%`，但 Top 5 变动文件实际是 `IELTS-7.5/materials/` 下的素材库文件——**工具无法自动区分“AI 代生成的素材”与“本人原创产出/录音复盘”**。只看比例会被漂亮数字欺骗。
3. **防反噬提醒**：当你想优化本脚本本身、加图表或调权重时，立刻识别这是 `BUILDING` 状态——**工具已经够用，关掉编辑器去做 25 分钟真实输出**。

## 6. 变更与验证溯源

- **实现提交**：`4bc1373`（`feat(scripts): add read-only cognitive_ratio.py with configurable window`，`2 files changed, 292 insertions(+)`，已推送 `origin/main`）。
- **测试捕获并修复的 Bug**：初版使用 `.lstrip("./")` 规范化路径，误把 `.claude-skills/` 开头的 `.` 剥掉，导致 4 个本地工具目录文件混入 `BUILDING`（`1408` 文件）；已改为 `while p.startswith("./"): p = p[2:]`，重跑确认已过滤（`1404` 文件）。
- **通过的校验项**：默认 7 天、自定义 `--since/--until`、`--show-files`、`--json`（exit `0`）、`--source mtime`（exit `0`）。

## 7. 关联页面

- [[认知熵增管理系统]]
- [[系统建设与自我认知的张力复盘]]
- [[输出基础设施过剩与内容生产缺失]]
- [[执行前的最低可行系统定义]]
- [[raw/01_Projects/Decision-Profile/Profile|我的决策画像]]
- [[MOC-PKM]]
