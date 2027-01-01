# 本库 Obsidian Markdown 约定（按需参考）

本库（`D:\Vaults\obsidianDoc26`）为公开 GitHub 仓库，属性类型见 `.obsidian/types.json`。写笔记时遵循以下约定：

## 最小 frontmatter

```yaml
---
type: note          # note / report / index / moc / project / area / daily / handoff / decision-card ...
status: active      # active / in-progress / completed / archived ...
created: 2027-01-01
updated: 2027-01-01
tags: [domain]
source: ""          # URL、出处或空字符串
---
```

- 日期写 `YYYY-MM-DD`；`tags` 用 YAML 列表或行内数组；含冒号/特殊字符的值加引号。
- `30_WIKI/` 新笔记必须至少从一个 MOC 入链（`MOC-Wiki`、`MOC-Concepts` 或领域 MOC）。
- 捕获笔记命名 `YYYY-MM-DD-主题.md`，新内容先入 `01_Inbox/`。

## 常用语法

- 链接：同库优先 `[[笔记标题]]`（按标题解析，移动文件不断链）；中文段落前加空格避免解析失败；嵌入用 `![[文件]]`。
- Callout：`> [!note] 标题`、`[!tip]`、`[!warning]`、`[!question]`（折叠 `> [!question]-`），类型列表见 `references/CALLOUTS.md`。
- 属性：正文属性行或 frontmatter；类型约束以 `.obsidian/types.json` 为准（`tags` 为 tags 类型、`cssclasses` 为 multitext 等）。
- 代码块：Prompt 用裸 ``` 围栏，不要转义反斜杠；表格单元格内 `|` 写成 `\|`。
- 避免：`\u200b` 零宽空格、`[[site](url)]` 双括号、搜索引擎行内角标（`reddit+4`）、过期 S3 预签名链接。

## 写前/写后检查

```powershell
python .agents/skills/obsidian-markdown/scripts/lint_obsidian_markdown.py "raw/<path>/<note>.md"
```

脚本只读，检查零宽空格、双括号、转义围栏、引用角标、未闭合代码块与最小 frontmatter；语义类问题交给 `note-quality-loop`。

## 更多语法细节

- 调用/嵌入/属性：`references/CALLOUTS.md`、`references/EMBEDS.md`、`references/PROPERTIES.md`
- 上游全文存档：`references/FULL-UPSTREAM.md`
