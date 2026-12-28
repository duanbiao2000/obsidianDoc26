param(
    [int]$InboxThreshold = 15,
    [switch]$SkipStructureReport
)

$ErrorActionPreference = 'Stop'
$vaultRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$inboxPath = Join-Path $vaultRoot '01_Inbox'

if (-not (Test-Path -LiteralPath $inboxPath -PathType Container)) {
    throw "Inbox directory not found: $inboxPath"
}

$allMarkdown = @(Get-ChildItem -LiteralPath $inboxPath -File -Filter '*.md' -Recurse)
$inboxFiles = @($allMarkdown | Where-Object { $_.Name -notlike '_Index_of_*.md' })
$indexCount = $allMarkdown.Count - $inboxFiles.Count
Write-Output "Vault: $vaultRoot"
Write-Output "Inbox Markdown notes: $($inboxFiles.Count) (indexes: $indexCount; threshold: $InboxThreshold)"

if ($inboxFiles.Count -gt $InboxThreshold) {
    Write-Output 'Inbox is over threshold; review and triage these files:'
    foreach ($file in $inboxFiles) {
        Write-Output "  $($file.FullName.Substring($vaultRoot.Length + 1))"
    }
}
elseif ($inboxFiles.Count -gt 0) {
    Write-Output 'Inbox is within threshold.'
}
else {
    Write-Output 'Inbox is empty.'
}

if (-not $SkipStructureReport) {
    $generator = Join-Path $PSScriptRoot 'gen_vault_tree.py'
    $pythonLauncher = Get-Command py -ErrorAction SilentlyContinue
    if ($pythonLauncher) {
        & $pythonLauncher.Source -3 $generator
    }
    else {
        $python = Get-Command python -ErrorAction Stop
        & $python.Source $generator
    }

    if ($LASTEXITCODE -ne 0) {
        throw "Vault structure report generation failed with exit code $LASTEXITCODE."
    }
}
