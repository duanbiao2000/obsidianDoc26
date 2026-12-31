# AGENTS.md — Obsidian 知识库操作守则

> 本文件是本仓库（Obsidian 知识库）对 agent 的总操作守则。项目内更具体的 AGENTS.md 优先于本文件。
> 最后更新：2026-12-31（目录校正、Git 与隐私规则、三系统入口与审计边界；§6 提交规则改为自动提交并同步 push）

## 0. 目录结构（以实际为准）

内容根目录是 `raw/`（PARA 结构）；`01_Inbox/` 是唯一捕获入口。`raw/` 外的根级文件（AGENTS.md、CLAUDE.md、Dashboard++.md、HOME.md）是导航/配置，不要随意删除或移动。

```text
Vault 根目录/
├── 01_Inbox/            ← 唯一捕获入口：超过约 15 条触发分流
├── raw/                 ← 内容根目录
│   ├── 01_Projects/     ← 有截止日期/明确产出的项目
│   ├── 02_Areas/        ← 长期维护领域
│   │   ├── Atomic/      ← 原子笔记 + 主索引（英语口语/默会知识/LLM-Agentic/技能路由/基础工具）
│   │   ├── Career/  Coding/  English/  Philosophy/  PKM/  transcript/
│   ├── 03_Resources/    ← 参考资料/外部输入
│   │   ├── Research/    ← books/ Examples/ People/ Places/ Travel/ youtube/ Clippings/ Glasp/ Economics/ time-as-a-partner/
│   │   ├── Tools/       ← 工具笔记（含 Prompts技巧/）
│   ├── 04_Archive/      ← 已完结/一次性内容
│   ├── 05_Journals/     ← Attachments/ + Daily/（YYYY-MM-DD.md）+ Reflection/
│   ├── 10_Templates/    ← 仅模板
│   ├── 20_Prompts/      ← 唯一提示词入口（根目录跨工具版 + Copilot/ 工具适配版）
│   ├── 30_WIKI/         ← 长青笔记/QuickRef/OKF/Canvas/concepts
│   ├── 90_Attachments/  ← 全局附件
│   └── 99_Meta/         ← handoff/、skills/、scripts/、维护手册、目录结构说明
└── copilot/             ← Copilot 工具/会话记录（工具目录，勿手动编辑）
```

## 1. Vault 启动提醒

每次会话开始，先做这一步，再处理用户的其他请求：

1. 扫描 `raw/99_Meta/handoff/` 下所有 frontmatter `type: handoff` 且 `status: active` 的文件。（忽略文件名以 `_` 开头的模板文件，如 `_模板.md`；`status: paused` 的任务不提醒。）
2. 若有：在本会话第一条回复的最开头，列出所有 handoff 任务清单（文件名 + frontmatter `task` 字段 + 该文件里的「下一步」），提示用户回复"继续 <任务名>"即可接上。用户已说明暂停或不再继续的任务，应先将其状态更新为 `paused`，不得继续提醒。
3. 若没有：无需提醒，正常开始。

## 2. Handoff 约定（适用于任何长期任务）

- 位置：`raw/99_Meta/handoff/`；命名 `<任务名>-handoff.md`（中英文均可）。
- frontmatter 必填：`type: handoff`、`task: <一句话描述>`、`status: active|paused|completed`、`created`、`updated`。`paused` 表示保留接续信息但暂不推进，也不触发启动提醒；恢复时由用户明确提出后再改为 `active`。
- 正文结构：当前位置 / 下一步 / 之后 / 关联文件。
- 任务完成时把 `status` 改为 `completed` 或删除文件，提醒自动失效；**保留文件时把文件名改为 `<任务名>-handoff(已完成).md`**（与已暂停的 `-handoff(已暂停).md` 同构），避免后续 agent 误当作可继续的 handoff。
- 模板见 `raw/99_Meta/handoff/_模板.md`；未来任何长期任务都按此创建，agent 启动时自动发现并提醒。
- 使用时机：预计跨多个会话/多轮执行的任务才建 handoff；一次性任务不要建。

## 3. 阅读与检索守则

- 不要凭标题猜内容：引用或修改笔记前，先读实际内容（标题可能与内容不符）。
- 以文件系统/工具的实际列表为准：文件名可能有繁简差异、多余空格、日期前缀不一致（例：`2026-07-11- 吴军的谷歌方法论阅读笔记.md` 在 `-` 后有空格；`專注的思維` 是繁体）。构造路径前先列出目录确认准确文件名。
- 检索顺序：先本地（Obsidian 工具/全文搜索），本地不足再用 Miyo 语义搜索；外部问题才走 web。
- **最小元数据 schema**：新笔记或迁移笔记的 frontmatter 至少包含 `type`、`status`、`created`、`updated`、`tags`、`source`（不适用可留空；历史笔记逐步补齐，不批量改写）。属性类型见 `.obsidian/types.json`。
- **30_WIKI 入链规则**：`raw/30_WIKI/` 新笔记必须从至少一个 MOC 入链（`MOC-Wiki`、`MOC-Concepts` 或领域 MOC）；批量生成的概念先做价值审计，低价值的合并或归档，不无限加量。

## 4. 文件操作守则（加固）

- **移动/归档**：
  - 任何批量或多文件移动（包括 Inbox 分流）前，先向用户给出完整清单（源 → 目标），获得确认后再执行。用户明确要求移动单个文件时可直接执行；不得把“分流”解释为批量移动的免确认例外。
  - 使用原生 PowerShell `Move-Item -LiteralPath`；逐个校验解析后的绝对路径在 vault 根目录内，杜绝跨目录误移。
  - 归档按主题归位到 `raw/` 对应区：02_Areas 按领域、03_Resources 按资源类型、一次性内容进 04_Archive、元文档进 99_Meta。
  - 完成后汇报：移动数量 + 源→目标映射表；如有跳过（文件名不匹配）要说明原因并补办。
- **删除**：只清理 0 字节空文件、空画布、明确的误建文件；删除前列出清单；不删除有内容的笔记（除非用户明确要求）。
- **链接**：Obsidian wikilink 按标题解析，移动文件不破坏 `[[链接]]`，无需批量改写；移动后可在相关 MOC 中补充新条目。
- **命名**：捕获笔记 `YYYY-MM-DD-主题.md`；原子笔记用「一句话主张」式标题；不建空文件。
- **不覆盖**：修改已有笔记时优先用 patch/追加，避免整篇覆盖丢失历史（整篇重写需用户认可）。

## 5. Inbox 纪律

- 新捕获内容统一进 `01_Inbox/`，不要直接散落在 `raw/` 各目录。
- 分流阈值：Inbox 超过 ~15 条或用户提出清理时，触发分流：
  - 已有主题的补充 → 直接归位到对应目录
  - 新主题且值得长期保留 → 在对应 Area/Project 建文件夹后移入
  - 一次性参考 → `raw/04_Archive/`
  - 不确定 → 留在 Inbox 等下次检查，或问用户
- 子目录约定：`Atomic/`（原子笔记）、`Clippings/`（网页剪藏）、`Glasp/`（划线导出）是捕获期容器，整理时归位到 `raw/02_Areas/Atomic`、`raw/03_Resources/Research/Clippings|Glasp`。

## 6. 版本、提交与隐私（Git）

- **自动提交并暴露结果**：日常笔记/文档完成写入后可直接 `git add` + `git commit`（仍遵守下一条提交粒度与敏感内容检查），并在回复中给出实际执行的提交命令、提交哈希、变更文件列表与 `git status` 结果；批量改名、批量移动、删除文件或用户明确要求先审再交的高风险变更，先列清单经用户确认后再执行。
- **一个逻辑变更一次提交**：同一主题正文与其索引/生成产物可同提交；IELTS 批量生成、配置变更、工具文件、文档批次不得混在一个提交。
- **工具目录不入库**：`.agents/`、`.claude/`、`.claude-skills/`、`.opencode/`、`.copilot/`、`.omo/`、`.sisyphus/`、`.agent-state/`、`.workbuddy/`、`.workbuddy-ai/` 是本地 agent 运行态，不纳入 Git 跟踪；不要用 `git add -f` 绕过 `.gitignore`。`.obsidian/` 不进 Git，关键配置单独本地备份。
- **敏感边界**：密码、验证码、两步验证恢复码、助记词、私钥永不进 Vault；证件、财务、合同、医疗等档案只在 E 盘加密环境，不进 Vault（本库有 GitHub 公开远端）。新增内容不得引用或复制上述信息。
- **远端**：Vault 的 GitHub 仓库由用户确认为**有意公开**（2026-12-30）；**每次完成本地提交后，均应同步执行 `git push origin main`（不再仅停留在本地提交）**，并在回复中明确告知同步结果（推送命令、分支与哈希范围、`git push` 输出）。push 前必须检查是否含敏感内容；不重写历史，误提交后的处理以更换凭据与清理历史为先。

## 7. 维护与参考

- 定期维护流程见 [[知识库定期维护操作指导书]]；目录规划见 [[目录结构说明]]（实际结构以第 0 节为准）。
- 修改本文件后，在 `raw/99_Meta/AGENTS-更新记录.md` 追加一行（日期 + 改动摘要）。

## 8. 三系统协同：E 盘 × Notion × Obsidian（2026-12-31 入口收口）

- **主契约**：`E:\05_总控台\控制文档\2026-12-30_三系统_协同契约.md`（第三节至第七节为现行规范；实施与验收记录不另作规则）。历史路线图：`E:\05_总控台\控制文档\2026-12-30_Obsidian知识库_升级方案与方法论.md`。`2026-12-30_双系统_协同契约.md` 仅为历史追溯。本库只留指针，不复制契约正文。
- **边界与检查**：行动完成不等于交付已验收，不将业务进度或敏感资料复制到 Vault；有正式交付或可复用内容时才补入口，保持唯一主正文。库内审计是结构检查，不外推为外部路径、Notion 字段、业务交付或跨系统一致性的核验；需要时按当周人工范围留证。不在本库复制业务记录或另设跨系统审计规则正文，以现行契约正文为准。
- **跨盘引用**：Vault→E 写 `[E] E:\...` 或 `file:///E:/...`；E→Vault 写 Vault 相对路径或 `obsidian://open?path=...`。纯文本路径与可点击链接分开保存，链接不代替主位置和证据。

## 更新记录

历次修订摘要已迁至 `raw/99_Meta/AGENTS-更新记录.md`（[[AGENTS-更新记录]]）；修改本文件后在彼处追加一行。
