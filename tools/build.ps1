# Builds the add-on package dist\<name>-<version>.nvda-addon: translations compiled, help made from
# the shared manuals, the add-on folder zipped with tar.exe (Compress-Archive writes backslashes).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\build.ps1
# Keep this file ASCII (PowerShell 5.1 reads it as ANSI).
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$addon = Join-Path $root 'addon'
& (Join-Path $PSScriptRoot 'msgfmt.ps1') | Out-Null
& (Join-Path $PSScriptRoot 'make-manual-html.ps1') | Out-Null

$manifest = Get-Content -LiteralPath (Join-Path $addon 'manifest.ini') -Encoding UTF8
$name = (($manifest | Where-Object { $_ -match '^name\s*=' } | Select-Object -First 1) -replace '^name\s*=\s*', '').Trim().Trim('"')
$version = (($manifest | Where-Object { $_ -match '^version\s*=' } | Select-Object -First 1) -replace '^version\s*=\s*', '').Trim().Trim('"')

# A clean copy without caches and compiled files, so the package holds only what the add-on needs.
$stage = Join-Path $env:TEMP ('addon-build-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
Copy-Item -LiteralPath $addon -Destination $stage -Recurse
Get-ChildItem -LiteralPath $stage -Recurse -Directory -Filter '__pycache__' | Remove-Item -Recurse -Force -Confirm:$false
# (Where-Object, not -Include: with -LiteralPath, -Include matched every file in Windows PowerShell 5.1.)
Get-ChildItem -LiteralPath $stage -Recurse -File | Where-Object { $_.Extension -in '.pyc', '.po' } | Remove-Item -Force -Confirm:$false

$dist = Join-Path $root 'dist'
[void][IO.Directory]::CreateDirectory($dist)
$zip = Join-Path $dist "$name-$version.zip"
$package = Join-Path $dist "$name-$version.nvda-addon"
foreach ($f in $zip, $package) { if (Test-Path -LiteralPath $f) { Remove-Item -LiteralPath $f -Force -Confirm:$false } }
# The top-level names, not ".": entries named "./manifest.ini" would not be found by NVDA.
$top = @(Get-ChildItem -LiteralPath $stage | ForEach-Object { $_.Name })
& tar.exe -a -c -f $zip -C $stage @top
if ($LASTEXITCODE -ne 0) { throw 'tar.exe failed' }
Move-Item -LiteralPath $zip -Destination $package
Remove-Item -LiteralPath $stage -Recurse -Force -Confirm:$false
$size = [int]((Get-Item -LiteralPath $package).Length / 1KB)
"Built $package ($size KB)"
