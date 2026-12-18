# Development install: compiles the translations and copies the add-on folder into NVDA's
# user configuration, so both copies of NVDA run the same version.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\deploy.ps1            (Claude's working copy only)
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\deploy.ps1 -Author    (also the author's installed NVDA)
#
# Working copy: D:\Claude\Alati\NVDA\userConfig. Author's NVDA: %APPDATA%\nvda. NVDA loads the add-on
# after a restart (NVDA+Q, then start it again). Keep this file ASCII (PowerShell 5.1 reads it as ANSI).
param(
    [switch]$Author,
    [string]$WorkingCopy = 'D:\Claude\Alati\NVDA\userConfig'
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$addon = Join-Path $root 'addon'
& (Join-Path $PSScriptRoot 'msgfmt.ps1')
& (Join-Path $PSScriptRoot 'make-manual-html.ps1') | Out-Null

$nameLine = Get-Content -LiteralPath (Join-Path $addon 'manifest.ini') -Encoding UTF8 | Where-Object { $_ -match '^name\s*=' } | Select-Object -First 1
$name = ($nameLine -replace '^name\s*=\s*', '').Trim().Trim('"')

$targets = @($WorkingCopy)
if ($Author) { $targets += (Join-Path $env:APPDATA 'nvda') }
foreach ($cfg in $targets) {
    if (-not (Test-Path -LiteralPath (Join-Path $cfg 'nvda.ini'))) { Write-Output "Not an NVDA configuration: $cfg"; continue }
    $dest = Join-Path $cfg ('addons\' + $name)
    if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force -Confirm:$false }
    Copy-Item -LiteralPath $addon -Destination $dest -Recurse
    Get-ChildItem -LiteralPath $dest -Recurse -Directory -Filter '__pycache__' | Remove-Item -Recurse -Force -Confirm:$false
    Write-Output "Installed $name into $dest"
}
