# Vault 结构报告

本目录只保留有对照价值的**审计基线报告**（如 `vault-audit-clean-baseline-2026-12-30.md`、`project-inventory-2026-12-30.md`）。

可再生的目录树快照（`vault-structure-3level-*.md`、`vault-structure-L4-*.md`、`vault-structure-full-*.md`）已于 2026-12-31 停止纳入 Git 跟踪（见 `.gitignore`），避免文件一动就产生数千行 diff。

需要临时查看目录结构时，按需运行（推荐仅输出到终端）：

```powershell
py -3 .\raw\99_Meta\scripts\gen_vault_tree.py --stdout
```

若确需在本地落盘生成快照，运行 `py -3 .\raw\99_Meta\scripts\gen_vault_tree.py`（默认深度 4；`--levels 3` 生成 3 层），产物仅留本地不入库。
