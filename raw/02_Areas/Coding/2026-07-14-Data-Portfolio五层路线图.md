---
type: note
status: active
created: 2026-07-14
updated: 2027-01-01
tags:
  - data-analytics
  - portfolio
  - dbt
  - career
aliases:
  - Data Portfolio 五层路线图
source: "自 raw/02_Areas/Coding/2026-07-14.md 无损拆分（已清理过期 S3 签名链接）"
---

# 6 个月 Data Portfolio 五层路线图

> **核心判断**：作品集不是工具清单（SQL / Python / dbt / ML），而是一座**逐层递进的塔**——后一层项目应当**复用并升级**前一层的数据，而不是做 5 个互不相关的 Kaggle 玩具。

![[Pasted image 20260714224445.png]]
![[Pasted image 20260714225118.png]]

---

## 五层塔总览

| 层级 | 周期 | 交付项目 | 核心证明 | 常见陷阱 |
| :--- | :--- | :--- | :--- | :--- |
| **1. Foundation（基本功）** | 第 1–2 月 | SQL 多表 Case（CTE/窗口函数）、Python EDA、BI KPI 看板 | 能独立完成清洗、分析与可视化 | 先导入数据再硬画图，没有真实业务问题 |
| **2. Business（业务决策）** | 第 2–3 月 | Funnel 漏斗、Cohort 留存热力图、A/B Test 显著性评估 | 能把数据翻译成**下一步行动** | 停留在现象描述，不给明确决策建议 |
| **3. Data Modeling（dbt 建模）** | 第 3–4 月 | staging → intermediate → mart（Star Schema + dbt tests） | 能把原始数据变成可信、可复用数据产品 | 为了用 dbt 而用，缺唯一性/非空/关系测试 |
| **4. Differentiation（差异化）** | 第 4–5 月 | **只选 1 条做深**：ML 预测 API / 实时流管道 / 500 万行查询优化 | 在一个垂直方向有深度 | 什么都浅尝辄止 |
| **5. Storytelling（叙事定位）** | 第 5–6 月 | 专业 README + 架构图 + 3–5 分钟 Demo 视频 + 拆解短帖 | 让人 3 分钟看懂业务价值 | 只写 “Used SQL, Python, dbt” 不写结果 |

---

## 个人定制压缩版（3 个互联主项目 · 内容 × 数据）

1. **Content Analytics Foundation**（SQL + Python + BI）：分析自己的视频/文章/学习库主题、长度、发布时间与反馈。
2. **Audience Funnel & Retention**（SQL + Cohort + Dashboard）：追踪「曝光 → 点击 → 观看 → 互动 → 订阅」最大流失点。
3. **Knowledge-Content Warehouse**（dbt + Star Schema + 自动更新）：沉淀视频元数据、字幕特征与表现指标，服务选题决策。

> **定位一句话**：*"I build data systems for content decisions, not just dashboards."*

![[Pasted image 20260714225253.png]]
