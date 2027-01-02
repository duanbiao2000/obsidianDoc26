---
type: journal
status: in-progress
created: 2026-06-17
updated: 2027-01-02
tags:
  - pkm
  - obsidian
  - notebooklm
source: "https://www.youtube.com/watch?v=as7rV87pwdw"
---

# Obsidian × NotebookLM：PARA 归档 + 三层闭环

> 一句话：**NotebookLM 负责“想明白”**（有源可查的洞见），**Obsidian 负责“记牢并连起来”**（可检索的长期知识），再把 Vault 反喂给 NotebookLM，让它指出你还没连起来的模式。

## 三层闭环

| 层 | 工具 | 做什么 | 产物 |
| :--- | :--- | :--- | :--- |
| 研究层 | NotebookLM | 对一个主题的多个来源做“策略性提问”：哪里互相矛盾、谁的证据更强、反方会怎么反驳 | 有出处的洞见 |
| 记忆层 | Obsidian | 用自己的话写成原子笔记，用双链挂到项目/领域/资源 | 长期可检索的知识 |
| 元思考层 | Obsidian → NotebookLM | 把 Vault 的 Markdown 作为 sources 上传，问“我还漏连了哪些模式？” | 跨笔记的新连接 |

## PARA：按“对你意味着什么”归档

- **Projects**：有截止日期的项目（产品发布、招聘计划、客户交付）。
- **Areas**：没有截止日期的持续责任（团队管理、个人理财、职业发展）。
- **Resources**：感兴趣但暂时不在做的主题（行业趋势、方法论、工具）。
- **Archives**：已结束或暂时搁置的所有东西。
- 规则：一条笔记只放在**当前最合适**的文件夹；等它“身份变化”时再移动，不按创建日期或来源 app 归档。

## 从资料到笔记的 4 步

1. **一个主题一个 notebook**：上传 PDF / Docs / 视频 / 网页 / 音频，只在这个范围里问答。
2. **别整段粘 AI 输出**：先让 AI 回答“策略性问题”（分歧点、证据强弱、反例），再**用自己的话**写成短笔记——半年后你只读得懂自己的表达。
3. **用洞见做标题**：`Retention drops when onboarding exceeds three steps`，不要 `Notes from McKinsey article`。
4. **给新笔记至少挂一条链接**：连到相关项目、领域或资源，让它在未来的上下文里能被再次碰到。

## 反喂 Vault 的“隐藏招”

导出 Obsidian 的 Markdown（或直接指定 vault 文件夹），作为 sources 放进一个 “My Second Brain” notebook，然后问：

> *Based on everything I’ve collected, what’s the biggest pattern I haven’t explicitly connected yet?*

讲者用这一招，从三个月的 AI 笔记里发现了两个被分开记录、从未连接的趋势，后来成了他演讲的核心论点。

## 收益节奏（讲者案例经验，非我的实测）

| 时间 | 规模 | 体感 |
| :--- | :--- | :--- |
| 一周 | 10–20 条互链笔记 | 连接稀疏，像“多了额外工作” |
| 一个月 | 50–100 条 | 系统开始回馈：旧洞见在新场景里突然相关 |
| 三个月 | 可搜索的知识库 | 能带上下文地调出某次会议、某个研究里的想法 |

## 落到本库（编辑建议，待验证）

- 本库已经有 PARA 与 `01_Inbox`，可迁移的是第 2 步：**AI 总结先过“自己的话”这一道**，否则只是换地方堆资料。
- 可试一次：挑一个在跑项目，用 NotebookLM 上传 3 个来源，只问“它们哪里矛盾/谁证据更强”，产出的 1–2 条洞见写成洞见式标题并挂双链。
- 待验证：本库 Vault 体量反喂后，是否真能给出“未连接模式”，还是只会复述已有内容？
