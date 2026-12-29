$ErrorActionPreference = 'Stop'
$scriptRoot = $PSScriptRoot

function Invoke-PythonCheck {
    param(
        [Parameter(Mandatory)]
        [string]$ScriptName,
        [string[]]$Arguments = @()
    )

    $scriptPath = Join-Path $scriptRoot $ScriptName
    if (-not (Test-Path -LiteralPath $scriptPath -PathType Leaf)) {
        throw "Script not found: $scriptPath"
    }

    $launcher = Get-Command py -ErrorAction SilentlyContinue
    if ($launcher) {
        & $launcher.Source -3 $scriptPath @Arguments
    }
    else {
        $python = Get-Command python -ErrorAction Stop
        & $python.Source $scriptPath @Arguments
    }

    if ($LASTEXITCODE -ne 0) {
        throw "$ScriptName failed with exit code $LASTEXITCODE."
    }
}

while ($true) {
    Clear-Host
    Write-Host 'Vault 只读维护菜单'
    Write-Host '1. 检查 Inbox 状态'
    Write-Host '2. 全库健康审计'
    Write-Host '3. 查找 Wiki 孤儿候选'
    Write-Host '4. 生成 MOC 补链建议'
    Write-Host '5. 预览目录结构报告'
    Write-Host 'Q. 退出'
    $choice = (Read-Host '请选择').Trim().ToUpperInvariant()

    switch ($choice) {
        '1' {
            & (Join-Path $scriptRoot 'weekly_maintenance.ps1') -SkipStructureReport
        }
        '2' {
            Invoke-PythonCheck -ScriptName 'vault_audit.py'
        }
        '3' {
            Invoke-PythonCheck -ScriptName 'find-orphans.py'
        }
        '4' {
            Invoke-PythonCheck -ScriptName 'suggest-moc-links.py'
        }
        '5' {
            Invoke-PythonCheck -ScriptName 'gen_vault_tree.py' -Arguments @('--stdout')
        }
        'Q' {
            break
        }
        default {
            Write-Host '无效选项。' -ForegroundColor Yellow
        }
    }

    if ($choice -eq 'Q') {
        break
    }

    [void](Read-Host '按 Enter 返回菜单')
}
