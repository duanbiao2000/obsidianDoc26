# Scripts

本目录是 Vault 维护脚本的索引。常规维护优先从下方“按目的选择命令”开始；当前主要入口是 Windows PowerShell 和 Python。脚本应从自身位置推导 Vault 根目录，不要写入个人机器路径。Python 工具使用标准库，无需额外安装依赖（Python 3.10+）。

## 按目的选择命令

从 Vault 根目录运行。需要日常维护时，优先使用第一项；其他命令用于专项检查。

| 想完成的事 | 命令 | 结果与写入行为 |
|---|---|---|
| 打开只读维护菜单，按编号选择检查 | `.\raw\99_Meta\scripts\maintenance-menu.ps1` | 交互式菜单；只运行下列只读检查，不移动、修改或删除笔记。 |
| 常规维护：统计 Inbox 并生成目录报告 | `.\raw\99_Meta\scripts\weekly_maintenance.ps1` | 统计 `01_Inbox/`（排除 `_Index_of_*.md`），默认另生成 L4 与全量结构报告。只写报告，不移动、修改或删除笔记。 |
| 只检查 Inbox，不生成报告 | `.\raw\99_Meta\scripts\weekly_maintenance.ps1 -SkipStructureReport` | 在终端显示数量和阈值状态；不写文件。 |
| 检查全库链接、附件、属性和配置问题 | `py -3 .\raw\99_Meta\scripts\vault_audit.py` | 只读扫描并将结果输出到终端；这是启发式检查，不等同于 Obsidian 链接解析。 |
| 获取机器可读的全库审计结果 | `py -3 .\raw\99_Meta\scripts\vault_audit.py --json` | JSON 输出到终端；加 `--report <path>` 时会另写 Markdown 报告，JSON 仍只输出到终端。 |
| 查找没有入链或出链的 Wiki 笔记 | `py -3 .\raw\99_Meta\scripts\find-orphans.py` | 只报告 `raw/30_WIKI/` 候选，不修改笔记。 |
| 找出可能未加入 MOC 的页面 | `py -3 .\raw\99_Meta\scripts\suggest-moc-links.py` | 只输出补链建议，不修改 MOC。 |
| 生成 Vault 结构报告 | `py -3 .\raw\99_Meta\scripts\gen_vault_tree.py` | 写入 `raw/99_Meta/reports/`；加 `--stdout` 则只在终端预览，不写文件。 |
| 运行脚本回归测试 | `py -3 -m unittest discover -s .\raw\99_Meta\scripts\tests -v` | 测试使用临时目录，不修改实际 Vault。 |
| 手动双击生成结构报告 | `.\raw\99_Meta\scripts\vault-tree.cmd` | Windows 兼容包装器；结束时等待按键，不用于自动化。 |

`vault_audit.py` 与 `gen_vault_tree.py` 支持 `--vault <path>` 指定 Vault；其他当前脚本默认根据自身位置定位 Vault。常见退出码：成功为 `0`；找不到 Vault/Wiki 根目录为 `2`；`vault_audit.py --strict` 检出 P0 问题时为 `1`。具体错误会输出到终端。

## 历史与迁移脚本（不要作为日常入口运行）

以下脚本保留供历史追溯，不代表当前目录、路径或维护流程仍适用。尤其是带旧绝对路径、`00_Inbox`、移动或删除操作的脚本，不要在当前 Vault 上直接执行；如需复用，先逐项审查并改为预览、确认后再写入。

| 脚本 | 分类 | 已知行为 / 风险 |
|---|---|---|
| `weekly_maintenance.sh` | 已被替代 | 旧 WSL 周维护脚本；固定旧路径和 `00_Inbox`。使用 `weekly_maintenance.ps1`。 |
| `monthly_maintenance.sh` | 历史维护 | 固定旧路径；会创建备份、删除旧备份并修改/清理文件。禁止直接运行。 |
| `triage_inbox.sh` | 历史辅助 | 只读预览 Inbox，但依赖旧路径和 `00_Inbox`。 |
| `step4_merge.sh` | 一次性迁移 | 旧路径；含文件移动操作。 |
| `step5_properties.sh` | 一次性迁移 | 旧路径；修改属性并移动附件。 |
| `step6_journal_and_moc.sh` | 一次性迁移 | 旧路径；包含多项历史维护命令和配置片段。 |
| `step7_cleanup.sh` | 一次性清理 | 旧路径；包含删除和移动操作。禁止直接运行。 |
| `step7b_inbox_and_archive.sh` | 一次性分流 | 旧路径、`00_Inbox`；会移动笔记。禁止直接运行。 |
| `create_dashboard.sh` | 历史生成器 | 固定旧路径并写入旧 Dashboard 结构。 |
| `update-tracker.sh` | 旧 Wiki 工作流 | 向旧 `wiki/meta/Conversion-Tracker.md` 追加记录。 |
| `generate-batch-list.sh` | 历史批处理辅助 | Bash 工具；在当前工作目录写入文件清单，未纳入当前维护流程。 |
| `merge_wiki_into_raw.py` | 已完成的一次性迁移 | 面向旧 `wiki/` 目录，默认 dry-run；`--apply` 会执行 `git mv`，且脚本含旧机器路径。不要对当前 Vault 执行。 |

## 后续脚本约定

- 优先 Python 标准库；脚本自动定位 Vault，并在适用时提供 `--vault` 覆盖。
- 检查类工具默认只读；生成报告要明确说明输出路径和副作用。
- 任何笔记移动、修改或删除必须先提供逐项预览；未获确认不得批量执行。一次性迁移脚本不得伪装成日常工具。
- 使用临时目录编写回归测试，不以真实 Vault 内容作为可变测试夹具；错误写到 stderr，成功/失败使用稳定退出码。
- 新增脚本先登记在本索引，并更新对应测试和使用示例。

本轮保留现有文件位置，不搬动历史脚本，避免破坏历史引用。脚本清单和使用约定稳定后，再判断是否需要统一 CLI；目前没有必要再加一层入口。
