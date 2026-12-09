# Install the packaged OpenCode framework config into your OpenCode config dir.
# Default target: %USERPROFILE%\.config\opencode  (override with -TargetDir for testing).
# Safe by default: backs up any existing config first, never overwrites opencode.json
# unless -Force is given, and never writes real secrets (placeholders only).
param([switch]$Force, [string]$TargetDir = "")
$ErrorActionPreference = "Stop"

$Repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$Src = Join-Path $Repo "opencode"
$Cfg = if ($TargetDir) { $TargetDir } else { Join-Path $env:USERPROFILE ".config\opencode" }

if (Test-Path $Cfg) {
    $stamp = "$(Get-Date -Format 'yyyyMMdd-HHmmss')-$PID"
    $backup = "$Cfg.backup-$stamp"
    Copy-Item $Cfg $backup -Recurse -Force
    if (-not (Test-Path $backup)) { throw "Backup failed, aborting: $backup" }
    Write-Host "Backup of existing config: $backup"
}

foreach ($dir in @("agents", "commands", "skills")) {
    $target = Join-Path $Cfg $dir
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Copy-Item (Join-Path $Src $dir\*) $target -Recurse -Force
    Write-Host "Installed $dir -> $target"
}
Copy-Item (Join-Path $Src "AGENTS.md") (Join-Path $Cfg "AGENTS.md") -Force
Write-Host "Installed AGENTS.md (global orchestrator protocol)"

$jsonDst = Join-Path $Cfg "opencode.json"
$jsonSrc = Join-Path $Src "configuration\opencode.json.example"
if (-not (Test-Path $jsonDst)) {
    Copy-Item $jsonSrc $jsonDst
    Write-Host "Created opencode.json from example. Now set YOUR provider + API key (see docs/configuration.md)."
} elseif ($Force) {
    Copy-Item $jsonDst "$jsonDst.bak" -Force
    Copy-Item $jsonSrc $jsonDst -Force
    Write-Host "opencode.json replaced (-Force); previous version saved as opencode.json.bak"
} else {
    Write-Host "SKIPPED opencode.json (already exists; your provider settings kept). Use -Force to replace."
}

$envDst = Join-Path $Repo ".env"
if (-not (Test-Path $envDst)) {
    Copy-Item (Join-Path $Repo ".env.example") $envDst
    Write-Host "Created .env from .env.example (placeholders). Fill in YOUR OWN values; .env is git-ignored."
}

Write-Host ""
Write-Host "Done. Next steps:"
Write-Host "  1. Set your API key env var (see docs/configuration.md) - never commit it."
Write-Host "  2. Launch OpenCode in your project:  opencode"
Write-Host "  3. Try the /orchestrate command with a multi-part objective."
