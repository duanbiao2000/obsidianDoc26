# Obsidian CLI 在本库的安全用法（按需参考）

> 结合 `AGENTS.md` §3（先本地检索）、§4（批量移动先确认）、§7（维护脚本）使用。
> 相关库内笔记：`[[Obsidian-CLI]]`、`raw/02_Areas/PKM/` 下的 Obsidian CLI + Claude Code 实践笔记。

## 优先用 CLI 的场景

| 需求 | CLI 示例（先 `obsidian help <cmd>` 确认版本语法） |
|---|---|
| 列出/筛选任务 | `obsidian tasks` / `tasks todo` / `tasks done` |
| 属性、标签审计 | `obsidian properties` / `tags` |
| 链接体检 | `backlinks file="..."` / `links file="..."` / `unresolved` / `orphans` |
| 查询 Bases 视图 | `obsidian base:query ...`（与 `raw/30_WIKI/Dashboard/*.base` 对照） |
| 每日笔记 | `obsidian daily` / `daily:append content="- [ ] ..."` |
| 模板插入 | `obsidian templates`（模板在 `raw/10_Templates/`） |
| 链接感知移动/改名 | `obsidian move` / `rename`（优先于 shell `Move-Item`，可自动更新 wikilink） |

普通文件读写、目录列表、文本搜索继续用 shell / `rg` / `read`，不要用 CLI 代替。

## 本库约束

- 所有带 `vault=` 的调用写明 `vault=obsidianDoc26`；精确文件用 `path=`。
- 写操作（create/append/delete/rename）先确认目标在 Vault 内，且不在 `.obsidian/`、`.agents/` 等工具目录。
- 批量移动、删除、改名遵守 `AGENTS.md` §4：先列清单经用户确认；删除优先走回收站（trash）而非永久删除。
- 禁止从会话内重载/重启 Obsidian 或重载宿主插件（见 SKILL.md "Preserve the host session"）。
- CLI 探测命令（PowerShell）：

```powershell
$obsidianCli = if ($env:COPILOT_OBSIDIAN_CLI) { $env:COPILOT_OBSIDIAN_CLI } else { "obsidian" }
& $obsidianCli version
& $obsidianCli help
```

探测失败时的兜底：改用 `rg` / `vault_audit.py` / 文件系统工具完成能完成的部分；确需运行时能力再请用户打开 Obsidian → Settings → General → Command line interface。
