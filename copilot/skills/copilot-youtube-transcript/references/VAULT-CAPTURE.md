# 把 YouTube 字幕沉淀进 Vault（按需参考）

## 典型流程

1. 用户给出 YouTube 链接，先抓字幕（不抓视频）。
2. 需要长期留存时再保存为笔记；否则只在回答里总结/引用。
3. 保存位置：默认 `01_Inbox/YYYY-MM-DD-<slug>.md`（捕获入口），整理时再分流到 `raw/03_Resources/Research/youtube/` 或对应项目/Area。
4. 本库大量英语学习类视频笔记位于 `raw/03_Resources/Research/youtube/` 与 `raw/01_Projects/IELTS-Prep/`，优先复用同类结构（摘要、要点、金句、生词/表达）。

## 命令

```powershell
# 只打印字幕
python .agents/skills/copilot-youtube-transcript/scripts/fetch_to_vault.py "https://www.youtube.com/watch?v=VIDEO_ID"

# 保存为带 frontmatter 的笔记
python .agents/skills/copilot-youtube-transcript/scripts/fetch_to_vault.py "https://www.youtube.com/watch?v=VIDEO_ID" --out "01_Inbox/2027-01-01-video-title.md" --title "Video Title"
```

## 质量与边界

- 需要 Copilot Plus 授权；脚本报授权不可用时不要重试，改用内置能力或告知用户。
- 字幕可能无标点/机翻；引用金句前对照视频或人工校对，不要把机翻当原话。
- 长视频（>40KB 转录）不要整篇塞进精修笔记：留摘要 + 关键段落 + 时间戳，或按 note-quality-loop 的体积阈值拆分。
- 公开仓库：只保存公开视频内容，不粘贴含个人隐私的字幕/私密链接。
