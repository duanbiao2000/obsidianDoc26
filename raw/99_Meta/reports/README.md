# Vault 结构报告

默认查看最新日期的 `vault-structure-L4-<日期>.md`：这是当前推荐的结构概览，兼顾可读性与目录细节。

- `vault-structure-3level-<日期>.md`：较紧凑的概览。
- `vault-structure-L4-<日期>.md`：默认概览，推荐日常查看。
- `vault-structure-full-<日期>.md`：完整路径与文件名，适合深度审查。

从 Vault 根目录运行 `.\raw\99_Meta\scripts\weekly_maintenance.ps1` 可生成或刷新 L4 与全量报告。`gen_vault_tree.py` 默认深度为 4；需要 3 层报告时显式传入 `--levels 3`。
