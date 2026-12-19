# Helper for translating the add-on's messages (addon\locale\<lang>\LC_MESSAGES\nvda.po).
# The Croatian .po (hr) is the template: its English msgids, in file order, are the source.
#
#   -Extract            writes tests\rad\prevedi\izvor.txt: "n|English text" (a line per message)
#   -Merge <lang>       reads tests\rad\prevedi\<lang>.txt ("n|translation") and writes the .po and the
#                       locale manifest for <lang>; checks the placeholders {x} and the line count
#
# The translations files keep the placeholders {x} and the sign & (keyboard accelerator) unchanged.
# Keep this file ASCII (PowerShell 5.1 reads it as ANSI).
param([switch]$Extract, [switch]$Build, [string]$Merge, [string]$Summary, [string]$Description)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$template = Join-Path $root 'addon\locale\hr\LC_MESSAGES\nvda.po'
$work = Join-Path $root 'tests\rad\prevedi'
[void][IO.Directory]::CreateDirectory($work)
$utf8 = New-Object Text.UTF8Encoding($false)

function Unq([string]$s) {
    $s = $s.Trim(); $s = $s.Substring(1, $s.Length - 2)
    $b = New-Object Text.StringBuilder
    for ($i = 0; $i -lt $s.Length; $i++) {
        if ($s[$i] -eq '\' -and $i + 1 -lt $s.Length) { $i++; switch ($s[$i]) { 'n' { [void]$b.Append('\n') } '"' { [void]$b.Append('"') } '\' { [void]$b.Append('\') } default { [void]$b.Append('\' + $s[$i]) } } }
        else { [void]$b.Append($s[$i]) }
    }
    $b.ToString()
}
function Esc([string]$s) { $s.Replace('\n', "`u{0001}").Replace('\', '\\').Replace('"', '\"').Replace("`u{0001}", '\n') }

# [{ Comments, MsgId }] in file order, without the header entry.
function Read-Template {
    $entries = New-Object Collections.Generic.List[object]
    $comments = New-Object Collections.Generic.List[string]
    $id = $null; $mode = ''
    foreach ($line in [IO.File]::ReadAllLines($template, $utf8)) {
        $l = $line.Trim()
        if ($l.StartsWith('#')) { if ($null -ne $id) { $entries.Add([pscustomobject]@{ Comments = @($comments); MsgId = $id }); $id = $null; $comments.Clear() } ; if ($l.StartsWith('#.')) { $comments.Add($l) }; continue }
        if ($l.StartsWith('msgid ')) { if ($null -ne $id) { $entries.Add([pscustomobject]@{ Comments = @($comments); MsgId = $id }); $comments.Clear() }; $id = Unq $l.Substring(6); $mode = 'id'; continue }
        if ($l.StartsWith('msgstr ')) { $mode = 'str'; continue }
        if ($l.StartsWith('"') -and $mode -eq 'id') { $id += Unq $l; continue }
    }
    if ($null -ne $id) { $entries.Add([pscustomobject]@{ Comments = @($comments); MsgId = $id }) }
    @($entries | Where-Object { $_.MsgId -ne '' })
}

$entries = Read-Template
if ($Extract) {
    $out = for ($i = 0; $i -lt $entries.Count; $i++) { '{0}|{1}' -f ($i + 1), $entries[$i].MsgId }
    [IO.File]::WriteAllLines((Join-Path $work 'izvor.txt'), [string[]]$out, $utf8)
    "{0} messages -> {1}" -f $entries.Count, (Join-Path $work 'izvor.txt')
    return
}
if ($Build) {
    # Translations from the JAWS scripts' language files (tools\prijevodi-karta.txt) and the hand-made
    # ones (tools\prijevodi-rucno.txt: [lang] sections of "number|text"), written as <lang>.txt, then merged.
    $jaws = 'D:\Claude\Total Commander Jaws skripta\src'
    $map = @{}
    foreach ($l in [IO.File]::ReadAllLines((Join-Path $PSScriptRoot 'prijevodi-karta.txt'), $utf8)) {
        if ($l.Trim() -eq '' -or $l.StartsWith('#')) { continue }
        $p = $l.Split('|'); $map[[int]$p[0]] = $p
    }
    $hand = @{}; $section = $null
    foreach ($l in [IO.File]::ReadAllLines((Join-Path $PSScriptRoot 'prijevodi-rucno.txt'), $utf8)) {
        if ($l -match '^\[(\w+)\]$') { $section = $Matches[1]; $hand[$section] = @{}; continue }
        if ($section -and $l -match '^(\d+)\|(.*)$') { $hand[$section][[int]$Matches[1]] = $Matches[2] }
    }
    $langs = 'cs','da','de','es','fr','hu','it','ko','nb','nl','pl','ro','ru','sk','sl','sr','sv','uk','zh'
    foreach ($lang in $langs) {
        $ini = @{}
        foreach ($l in [IO.File]::ReadAllLines((Join-Path $jaws "TOTALCMD64.$lang.ini"), $utf8)) { if ($l -match '^(msgTc\w+)=(.*)$') { $ini[$Matches[1]] = $Matches[2] } }
        $out = New-Object Collections.Generic.List[string]
        for ($i = 1; $i -le $entries.Count; $i++) {
            if ($map.ContainsKey($i)) {
                $p = $map[$i]
                if (-not $ini.ContainsKey($p[1])) { throw "$lang : no $($p[1])" }
                $t = $ini[$p[1]]
                if ($p.Count -gt 3 -and $p[3] -eq 'strip') { $t = [regex]::Replace($t, '\s*[,\uFF0C]\s*%1\s*$', '') }
                if ($p.Count -gt 3 -and $p[3] -eq 'lower') { $t = $t.Substring(0, 1).ToLowerInvariant() + $t.Substring(1) }
                if ($p.Count -gt 2 -and $p[2]) {
                    $names = $p[2].Split(',')
                    for ($n = $names.Count; $n -ge 1; $n--) { $t = $t.Replace("%$n", '{' + $names[$n - 1] + '}') }
                }
                $out.Add("$i|$t")
            } elseif ($hand.ContainsKey($lang) -and $hand[$lang].ContainsKey($i)) {
                $out.Add("$i|" + $hand[$lang][$i])
            } else { throw "$lang : message $i has no translation ($($entries[$i - 1].MsgId))" }
        }
        [IO.File]::WriteAllLines((Join-Path $work "$lang.txt"), [string[]]$out, $utf8)
    }
    $desc = @{}
    foreach ($l in [IO.File]::ReadAllLines((Join-Path $PSScriptRoot 'prijevodi-opisi.txt'), $utf8)) { if ($l -match '^(\w+)\|(.+)$') { $desc[$Matches[1]] = $Matches[2] } }
    foreach ($lang in $langs) {
        & $PSCommandPath -Merge $lang -Summary 'Blind Commander by Nemoviz' -Description $desc[$lang]
    }
    return
}
if ($Merge) {
    $lang = $Merge
    $lines = [IO.File]::ReadAllLines((Join-Path $work "$lang.txt"), $utf8) | Where-Object { $_.Trim() }
    $tr = @{}
    foreach ($l in $lines) { $p = $l.IndexOf('|'); $tr[[int]$l.Substring(0, $p)] = $l.Substring($p + 1) }
    if ($tr.Count -ne $entries.Count) { throw "$lang : $($tr.Count) translations for $($entries.Count) messages" }
    $bad = @()
    for ($i = 0; $i -lt $entries.Count; $i++) {
        $src = $entries[$i].MsgId; $dst = $tr[$i + 1]
        if (-not $dst) { $bad += "$($i + 1): empty"; continue }
        $a = ([regex]::Matches($src, '\{[a-z]+\}') | % Value | Sort-Object) -join ','
        $b = ([regex]::Matches($dst, '\{[a-z]+\}') | % Value | Sort-Object) -join ','
        if ($a -ne $b) { $bad += "$($i + 1): placeholders $a / $b" }
        if (($src -match '&') -ne ($dst -match '&')) { $bad += "$($i + 1): the & accelerator differs" }
    }
    if ($bad) { $bad | Select-Object -First 20; throw "$lang : $($bad.Count) problems" }
    $dir = Join-Path $root "addon\locale\$lang\LC_MESSAGES"
    [void][IO.Directory]::CreateDirectory($dir)
    $po = New-Object Collections.Generic.List[string]
    $po.Add("# Blind Commander for NVDA: $lang (machine translation from English, not reviewed).")
    $po.Add('# Design and project: Nemoguca vizija; Coding: Claude (Anthropic). GPL-2.0.')
    $po.Add('msgid ""'); $po.Add('msgstr ""'); $po.Add('"Project-Id-Version: blindCommander 1.0.0\n"'); $po.Add("`"Language: $lang\n`"")
    $po.Add('"MIME-Version: 1.0\n"'); $po.Add('"Content-Type: text/plain; charset=UTF-8\n"'); $po.Add('"Content-Transfer-Encoding: 8bit\n"'); $po.Add('')
    for ($i = 0; $i -lt $entries.Count; $i++) {
        foreach ($c in $entries[$i].Comments) { $po.Add($c) }
        $po.Add('msgid "' + (Esc $entries[$i].MsgId) + '"')
        $po.Add('msgstr "' + (Esc $tr[$i + 1]) + '"')
        $po.Add('')
    }
    [IO.File]::WriteAllLines((Join-Path $dir 'nvda.po'), [string[]]$po, $utf8)
    if ($Summary) {
        $man = "summary = `"$Summary`"`ndescription = `"`"`"$Description`"`"`"`n"
        [IO.File]::WriteAllText((Join-Path $root "addon\locale\$lang\manifest.ini"), $man, $utf8)
    }
    "{0}: {1} messages written" -f $lang, $entries.Count
}
