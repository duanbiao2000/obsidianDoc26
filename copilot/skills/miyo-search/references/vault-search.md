# Miyo 检索在本库的用法（按需参考）

> 遵循 `AGENTS.md` §3：先本地（Obsidian CLI / 文本搜索），本地不足再用 Miyo 语义搜索；外部问题才走 web。

## 何时切换到 Miyo

| 场景 | 首选 |
|---|---|
| 已知精确词、文件名、标签、属性 | `rg`/grep、Obsidian CLI（`search`/`properties`/`tags`） |
| 只记得大意、换过说法、中英文混写 | **Miyo 语义搜索** |
| 需要跨多篇笔记找同一主题的碎片 | Miyo |
| 查某个决定的历史/理由 | Miyo → 再打开原笔记核对 |
| 外部事实/最新信息 | web 搜索，不用 Miyo |

## 查询写法

- 用完整自然语言问句，不要只丢两三个关键词（语义模型对上下文更敏感）。
- 带上限定语：领域 + 时间 + 角色（例：「2026 年下半年关于英语口语练习方法的反思」）。
- 结果里的 `path` 必须引用；把命中的 `content` 当线索，打开原笔记读全文后再下结论（摘要/片段可能截断）。
- 结果为空或明显不相关：换成同义表达再查一次；仍不行就回退到文本搜索，并如实说明。
- 本库为公开 GitHub 仓库：不要把敏感查询结果粘贴进回答以外的任何文件。

## 结果消费流程

1. 取 top 3–5 条 `path`。
2. 用 `read`/CLI 打开对应笔记，核对上下文（标题可能与内容不符）。
3. 在回答里用 wikilink 或相对路径引用来源；需要落盘时遵守 note-quality-loop 的笔记红线（不搬运整段语义搜索输出）。

## 命令

```powershell
# 包装脚本（返回格式化列表）
python .agents/skills/miyo-search/scripts/search_notes.py "英语口语练习方法的反思" -n 5

# 原始 JSON（脚本本身输出 JSON，直接读 stdout）
& ".agents/skills/miyo-search/miyo-search.cmd" "your question"
```
