---
type: atomic
status: seed
created: 2027-01-01
updated: 2027-01-01
tags:
  - coding
  - pnpm
  - monorepo
  - tooling
source: "antigravity-history:196c2ca8"
---

# pnpm 12 放行依赖构建脚本须用 allowBuilds 而非 onlyBuiltDependencies

## 核心主张

在 pnpm 12 中安装包含原生构建脚本的依赖（如 `esbuild`）时，会因默认安全策略报 `ERR_PNPM_IGNORED_BUILDS`；此时在 `pnpm-workspace.yaml` 中使用旧版 `onlyBuiltDependencies` 不生效，须改用 **`allowBuilds` 映射**显式放行。

## 配置示例

```yaml
# pnpm-workspace.yaml
packages:
  - "apps/*"
  - "packages/*"
  - "scripts/*"

allowBuilds:
  esbuild: true
```

## 验证现象

- 使用 `onlyBuiltDependencies: [esbuild]` 重新 `pnpm install` 仍报 `ERR_PNPM_IGNORED_BUILDS`。
- 改为 `allowBuilds: { esbuild: true }` 后，`pnpm install` 正常通过并输出 `1 dependency was built: esbuild@...`。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2027-01-01_历史对话沉淀清单.md`
