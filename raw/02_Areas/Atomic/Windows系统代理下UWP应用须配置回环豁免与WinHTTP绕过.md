---
type: atomic
status: seed
created: 2027-01-01
updated: 2027-01-01
tags:
  - coding
  - windows
  - proxy
  - uwp
source: "antigravity-history:2a6bccbc"
---

# Windows 系统代理下 UWP 应用须配置回环豁免与 WinHTTP 绕过

## 核心主张

在仅开启本地系统代理（如 `127.0.0.1:7897`、未开启 TUN 虚拟网卡模式）的 Windows 环境下，UWP 应用与微软账号登录组件（WAM）会因 AppContainer 回环隔离无法访问本地代理；直连又被重置时会形成登录死锁，需**一次性添加 UWP 回环豁免并为 WinHTTP 代理补齐本地绕过列表**。

## 排查与最小修复

```powershell
# 1. 查看当前已豁免的 AppContainer 与 WinHTTP 代理
CheckNetIsolation LoopbackExempt -s
netsh winhttp show proxy

# 2. 管理员 PowerShell：豁免目标 UWP 与 WAM 认证组件（持久化，仅需执行一次）
CheckNetIsolation LoopbackExempt -a -n="<目标UWP的PackageFamilyName>"
CheckNetIsolation LoopbackExempt -a -n="Microsoft.AAD.BrokerPlugin_cw5n1h2txyewy"
CheckNetIsolation LoopbackExempt -a -n="Microsoft.AccountsControl_cw5n1h2txyewy"
CheckNetIsolation LoopbackExempt -a -n="Microsoft.Windows.CloudExperienceHost_cw5n1h2txyewy"
CheckNetIsolation LoopbackExempt -a -n="Microsoft.Win32WebViewHost_cw5n1h2txyewy"

# 3. 补齐 WinHTTP 本地绕过列表（端口按实际调整）
netsh winhttp set proxy proxy-server="http://127.0.0.1:7897" bypass-list="localhost;127.*;<local>"
```

## 例外与边界

- 若后续改用 TUN 模式或停用本地代理，执行 `netsh winhttp reset proxy` 清空静态 WinHTTP 代理，避免系统服务指向已关闭的端口。
- 仅在更换代理端口、重装系统或策略被重置时需重新执行；应用小版本更新不影响已有豁免。

## 来源与关联

- 盘点快照：`[E] E:\05_总控台\操作日志\2027-01-01_历史对话沉淀清单.md`
- 详细本机归档：`[E] E:\70_知识与输出\模板与SOP\2026-12-31_WindowsCopilot_登录失败与UWP回环豁免修复指南.md`
