# 在 Vault 中使用 miyo-parse（按需参考）

## 何时用 / 不用

| 场景 | 选择 |
|---|---|
| 本地 PDF/EPUB，需全文 Markdown | ✅ miyo-parse（本地解析，不上传云端） |
| 只需回答 PDF 中某几页/某个问题 | 可先 miyo-search 命中笔记，再决定是否解析；避免整书倾倒进 Vault |
| 文件想长期留在库里 | 放进 `raw/90_Attachments/` 或 `raw/03_Resources/Research/books/`，解析产物放对应主题目录并在出处「关联文件」注明 |
| 只是临时阅读 | 只打印 stdout，不落盘 |

## 落盘约定

- 一次性解析结果写到 `raw/03_Resources/Research/books/<书名>.md`（或项目目录）；长书优先存 `references` 摘要而非全文。
- 最小 frontmatter：`type`、`status`、`created`、`updated`、`tags`、`source`（保留原始文件路径或 URL）。
- 文件放 Vault 内没问题时也**不要求先入库**再解析：脚本可直接读任意绝对路径。
- 大文件（>40KB）在 Vault 里应拆分或只留章节索引（参考 note-quality-loop 体积阈值与本库红线 11）。

## 命令

```powershell
# 仅查看
python .agents/skills/miyo-parse/scripts/parse_to_markdown.py "D:\Books\book.pdf"

# 保存成笔记（自动加 frontmatter）
python .agents/skills/miyo-parse/scripts/parse_to_markdown.py "D:\Books\book.pdf" --out "raw/03_Resources/Research/books/book.md" --title "Book Title"
```

## 故障排查

- `miyo CLI not installed`：本机未安装 Miyo；选项是安装 Miyo 或切换到云端文档处理器（本库默认保持本地解析）。
- 解析报错：直接停止该文档，不重试、不回退到云端 PDF 解析器。
- 输出为空/乱码：确认是 PDF/EPUB 且未加密；扫描版 PDF 需 OCR，本脚本不处理。
