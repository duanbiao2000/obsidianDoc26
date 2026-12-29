$ErrorActionPreference = 'Stop'
$scriptRoot = $PSScriptRoot

function Write-SanitizedOutput {
    param([object[]]$Lines)

    foreach ($line in $Lines) {
        $text = [string]$line
        $safeText = [regex]::Replace($text, '[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', '')
        Write-Host $safeText
    }
}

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
    $python = Get-Command python -ErrorAction SilentlyContinue
    if (-not $launcher -and -not $python) {
        throw 'Python was not found. Install Python 3 or make py/python available on PATH.'
    }

    $previousOutputEncoding = [Console]::OutputEncoding
    $previousPythonIoEncoding = $env:PYTHONIOENCODING
    try {
        [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
        $env:PYTHONIOENCODING = 'utf-8'

        $interpreters = @()
        if ($launcher) {
            $interpreters += @{ Command = $launcher; UseLauncher = $true }
        }
        if ($python) {
            $interpreters += @{ Command = $python; UseLauncher = $false }
        }

        $probeCode = 'import sys; sys.exit(0 if sys.version_info.major == 3 else 1)'
        $interpreter = $null
        $probeOutput = @()
        foreach ($candidate in $interpreters) {
            try {
                if ($candidate.UseLauncher) {
                    $candidateOutput = @(& $candidate.Command.Source -3 -c $probeCode 2>&1)
                }
                else {
                    $candidateOutput = @(& $candidate.Command.Source -c $probeCode 2>&1)
                }
                $probeExitCode = $LASTEXITCODE
            }
            catch {
                $candidateOutput = @($_.Exception.Message)
                $probeExitCode = 1
            }

            if ($probeExitCode -eq 0) {
                $interpreter = $candidate
                break
            }

            $probeOutput += $candidateOutput
        }

        if (-not $interpreter) {
            Write-SanitizedOutput -Lines $probeOutput
            throw 'No usable Python 3 interpreter was found on PATH.'
        }

        try {
            if ($interpreter.UseLauncher) {
                $output = @(& $interpreter.Command.Source -3 $scriptPath @Arguments 2>&1)
            }
            else {
                $output = @(& $interpreter.Command.Source $scriptPath @Arguments 2>&1)
            }
            $exitCode = $LASTEXITCODE
        }
        catch {
            $output = @($_.Exception.Message)
            $exitCode = 1
        }

        Write-SanitizedOutput -Lines $output
        if ($exitCode -ne 0) {
            throw "$ScriptName failed with exit code $exitCode."
        }
    }
    finally {
        [Console]::OutputEncoding = $previousOutputEncoding
        if ($null -eq $previousPythonIoEncoding) {
            Remove-Item Env:PYTHONIOENCODING -ErrorAction SilentlyContinue
        }
        else {
            $env:PYTHONIOENCODING = $previousPythonIoEncoding
        }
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
