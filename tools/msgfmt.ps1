# Compiles gettext .po files to .mo (there is no Python or gettext on the build machine).
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\msgfmt.ps1 [-Root addon\locale]
# Every locale\<lang>\LC_MESSAGES\nvda.po becomes nvda.mo next to it. Fuzzy entries and empty translations are left out.
# Keep this file ASCII (PowerShell 5.1 reads it as ANSI).
param([string]$Root = (Join-Path (Split-Path $PSScriptRoot -Parent) 'addon\locale'))
$ErrorActionPreference = 'Stop'
$utf8 = New-Object Text.UTF8Encoding($false)

function Unquote([string]$s) {
    $s = $s.Trim()
    if (-not ($s.StartsWith('"') -and $s.EndsWith('"'))) { throw "Not a quoted string: $s" }
    $s = $s.Substring(1, $s.Length - 2)
    $b = New-Object Text.StringBuilder
    for ($i = 0; $i -lt $s.Length; $i++) {
        $c = $s[$i]
        if ($c -eq '\' -and $i + 1 -lt $s.Length) {
            $i++; $e = $s[$i]
            switch -CaseSensitive ($e) { 'n' { [void]$b.Append("`n") } 't' { [void]$b.Append("`t") } 'r' { [void]$b.Append("`r") } default { [void]$b.Append($e) } }
        } else { [void]$b.Append($c) }
    }
    $b.ToString()
}

function Read-Po([string]$path) {
    # Case-sensitive: a PowerShell hashtable treated "browse" and "Browse" as one key (2026-11-28).
    $entries = New-Object 'System.Collections.Generic.Dictionary[string,string]'([StringComparer]::Ordinal)
    $id = $null; $str = $null; $ctx = $null; $cur = $null; $fuzzy = $false; $nextFuzzy = $false
    # Called when the next entry starts and at the end of the file.
    $flush = {
        if ($null -ne $id -and $null -ne $str -and -not $fuzzy -and ($str -ne '' -or $id -eq '')) {
            $key = if ($null -ne $ctx) { $ctx + [char]4 + $id } else { $id }
            $entries[$key] = $str
        }
    }
    foreach ($line in [IO.File]::ReadAllLines($path, $utf8)) {
        $l = $line.Trim()
        if ($l -eq '') { continue }
        if ($l.StartsWith('#,') -and $l -match 'fuzzy') { $nextFuzzy = $true; continue }
        if ($l.StartsWith('#')) { continue }
        if ($l.StartsWith('msgctxt ')) {
            & $flush; $fuzzy = $nextFuzzy; $nextFuzzy = $false
            $id = $null; $str = $null; $ctx = Unquote $l.Substring(8); $cur = 'ctx'; continue
        }
        if ($l.StartsWith('msgid ')) {
            if ($cur -ne 'ctx') { & $flush; $fuzzy = $nextFuzzy; $nextFuzzy = $false; $ctx = $null }
            $id = Unquote $l.Substring(6); $str = $null; $cur = 'id'; continue
        }
        if ($l.StartsWith('msgstr ')) { $str = Unquote $l.Substring(7); $cur = 'str'; continue }
        if ($l.StartsWith('"')) {
            $v = Unquote $l
            switch ($cur) { 'id' { $id += $v } 'str' { $str += $v } 'ctx' { $ctx += $v } }
            continue
        }
        throw "Unexpected line in ${path}: $line"
    }
    & $flush
    , $entries  # the comma keeps the dictionary whole instead of unrolling it
}

function Write-Mo($entries, [string]$path) {
    # Keys sorted by their UTF-8 bytes, as gettext expects.
    [string[]]$keys = @($entries.Keys)
    [string[]]$hex = @($keys | ForEach-Object { [BitConverter]::ToString($utf8.GetBytes($_)) })
    [Array]::Sort($hex, $keys, [StringComparer]::Ordinal)
    $n = $keys.Count
    $ids = @($keys | ForEach-Object { , $utf8.GetBytes($_) })
    $strs = @($keys | ForEach-Object { , $utf8.GetBytes($entries[$_]) })
    $ms = New-Object IO.MemoryStream
    $w = New-Object IO.BinaryWriter($ms)
    $origTable = 28; $transTable = $origTable + 8 * $n; $data = $transTable + 8 * $n
    foreach ($v in [uint32]2500072158, [uint32]0, [uint32]$n, [uint32]$origTable, [uint32]$transTable, [uint32]0, [uint32]$data) { $w.Write([uint32]$v) }
    $off = $data
    foreach ($b in $ids) { $w.Write([uint32]$b.Length); $w.Write([uint32]$off); $off += $b.Length + 1 }
    foreach ($b in $strs) { $w.Write([uint32]$b.Length); $w.Write([uint32]$off); $off += $b.Length + 1 }
    foreach ($b in $ids + $strs) { $w.Write([byte[]]$b); $w.Write([byte]0) }
    $w.Flush()
    [IO.File]::WriteAllBytes($path, $ms.ToArray())
}

$count = 0
foreach ($po in Get-ChildItem -LiteralPath $Root -Recurse -Filter 'nvda.po') {
    $entries = Read-Po $po.FullName
    $mo = [IO.Path]::ChangeExtension($po.FullName, '.mo')
    Write-Mo $entries $mo
    Write-Output ("{0}: {1} messages" -f $mo, ($entries.Count - [int]$entries.ContainsKey('')))
    $count++
}
if ($count -eq 0) { Write-Output "No nvda.po under $Root" }
