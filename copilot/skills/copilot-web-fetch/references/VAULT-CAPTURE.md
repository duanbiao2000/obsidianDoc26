# 网页抓取沉淀进 Vault（按需参考）

## 何时用哪个

| 需求 | 工具 |
|---|---|
| 用户给了具体 URL，要读全文/总结 | 本技能 `web-fetch.*`（Copilot Plus） |
| 要搜索/发现信息 | 内置 `websearch`（已替代旧的 copilot-web-search 技能） |
| 一般网页的备用抓取 | 内置 `webfetch`；本技能失败/无授权时直接回退，不重试 |
| 已剪藏列表 | 保存到 `raw/03_Resources/Research/Clippings/`（网页剪藏）或 `raw/03_Resources/Research/Glasp/`（划线导出） |

## 落盘流程

1. 先回答用户问题；仅在用户需要留存或来源值得归档时才保存。
2. 默认保存到 `01_Inbox/YYYY-MM-DD-<slug>.md`，整理时按 AGENTS §5 分流到 `raw/03_Resources/Research/Clippings/` 或主题目录。
3. 保留 `source: "<url>"`；正文前加一行原文标题与站点名。
4. 不整页搬运低价值导航/广告文本：摘要 + 关键段落优先；长文超过 ~40KB 时拆分或留摘要。
5. 公开仓库，不保存含登录态/内网/隐私内容的页面。

## 命令

```powershell
# 打印 Markdown
python .agents/skills/copilot-web-fetch/scripts/fetch_to_vault.py "https://example.com/article"

# 保存成笔记
python .agents/skills/copilot-web-fetch/scripts/fetch_to_vault.py "https://example.com/article" --out "01_Inbox/2027-01-01-article.md" --title "Article Title"
```

## 回退

- 脚本提示 Copilot Plus 不可用：**不要重试**，改用内置 `webfetch`，并简短告知用户。
- 提示 Self-Host 模式：用内置 `websearch` 的结果回答；抓不到全文时直接说明。
