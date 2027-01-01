# Vault 常用 Canvas 模式（json-canvas）

按需读取。结合本库 `raw/30_WIKI/Canvas/` 的 4 个画布使用；创建前先读现有 `.canvas` 的布局与风格。

## 1. 结构模式

| 场景 | 节点组织 | 要点 |
|---|---|---|
| 主题地图（MOC Canvas） | 1 个 `text` 标题节点居中 + 若干 `file` 节点环绕 + 边指向主题 | 文件名用 vault-relative 路径（不含 `.md` 也可）；分组用 `group` 包住子节点，内边距 20–50 px |
| 项目看板 | 每组一列 `group`，内放 `text`/`file` 卡片 | 列宽统一 320–400，卡片高度按文本行数估算 |
| 流程/论证图 | `text` 节点为步骤，`edges` 连接 | 边用 `fromSide`/`toSide` 对齐方向（左→右或上→下），避免交叉 |
| 复盘/时间线 | 水平 `group` 区间 + 日期 `text` 节点 | 不对已有布局做整体重排，只追加 |

## 2. 布局约定

- 网格间距 50–100 px；新画布以 (0,0) 为中心向四周展开，避免负坐标过深。
- 节点宽度：短标签 220–320，段落 400–600；高度按每行约 24 px 估算 + 40 px 留白。
- 坐标只用整数；ID 用 16 位小写十六进制（随机生成即可），节点与边不得重复。
- 颜色用预设 `"1"`–`"6"`（红/橙/黄/绿/青/紫）或 `#RRGGBB`；同义节点保持同色。

## 3. 修改流程（安全）

1. 先 `json.load` 解析现有画布，保留全部既有节点/边顺序与未知字段（如 `metadata`）。
2. 只增/改目标节点；移动节点时同步检查其所属 `group` 边界与相连边。
3. 写回前用 `scripts/validate_canvas.py <file>.canvas` 校验，再写回或直接校验后再落盘。
4. 大改动前提交 Git（或先备份原文件），便于回溯。

## 4. 校验

```powershell
python .agents/skills/json-canvas/scripts/validate_canvas.py
python .agents/skills/json-canvas/scripts/validate_canvas.py "raw/30_WIKI/Canvas/Project-Monitor.canvas"
```

脚本检查 JSON 可解析、ID 唯一、边引用有效、节点必填字段、颜色/边参数枚举；不检查视觉重叠，视觉结果需在 Obsidian 中确认。
