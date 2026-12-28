# Scripts

本目录的当前维护入口是 PowerShell；脚本根据自身位置推导 Vault 根目录，不要在命令中填写个人机器路径。

## 当前脚本

### `weekly_maintenance.ps1`

从 Vault 根目录运行：

```powershell
.\raw\99_Meta\scripts\weekly_maintenance.ps1
```

递归统计 `01_Inbox/` 的 Markdown 笔记（所有 `_Index_of_*.md` 索引文件不计入阈值）并提示是否超过 15 条；默认调用 `gen_vault_tree.py` 生成 4 层概览和全量结构报告。只检查 Inbox 时加 `-SkipStructureReport`。该脚本不会移动、修改或删除笔记。

### `find-orphans.py`

列出 `raw/30_WIKI/` 中没有入链或出链的笔记；入链会在整个内容库中查找，并排除工具状态目录。该脚本只报告，不修改笔记：

```powershell
py -3 .\raw\99_Meta\scripts\find-orphans.py
```

### `find-orphans.py` tests

```powershell
py -3 .\raw\99_Meta\scripts\tests\test_find_orphans.py
```

### `vault_audit.py` tests

```powershell
py -3 .\raw\99_Meta\scripts\tests\test_vault_audit.py
```

### `vault_audit.py`

从 Vault 根目录运行全库只读健康检查：

```powershell
py -3 .\raw\99_Meta\scripts\vault_audit.py
```

检查链接解析、附件、frontmatter、孤儿笔记、重复内容和配置卫生；排除 `copilot/` 工具与会话记录目录。默认只向终端输出；`--json` 可输出机器可读结果。链接检查是文本启发式扫描，批量修复前须在 Obsidian 中复核。此审计是周维护的补充步骤，不会替代 Inbox 分流确认规则。

### `gen_vault_tree.py`

只读扫描 Vault，默认生成 4 层概览和全量目录报告。直接运行时自动从脚本路径定位 Vault：

```powershell
py -3 .\raw\99_Meta\scripts\gen_vault_tree.py
```

### `update-moc.py`

扫描 `raw/30_WIKI/` 中带有 `type` 属性的页面，并对照现存的 `MOC-Concepts.md` 与 `MOC-Meta.md` 输出待补链接建议；只报告，不自动修改 MOC。

## 历史脚本

现有 `.sh` 文件属于早期 WSL 工作流，部分仍含旧机器路径或 `00_Inbox`，不作为当前维护入口。Windows 用户请使用上方 PowerShell 脚本。
