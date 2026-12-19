# Builds the add-on's help (opened from NVDA's add-on manager) from the manuals shared with the JAWS
# project: docs\prirucnik-hr.md (the Croatian original) and docs\manual-<language>.md, into
# addon\doc\<language>\readme.html. Same conversion as the JAWS project's tools\make-manual-html.ps1:
# # headings, - and 1. lists, paragraphs, [text](link). UTF-8 with a byte order mark.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\make-manual-html.ps1
$root = Split-Path $PSScriptRoot -Parent
$docs = Join-Path $root "docs"
$utf8 = New-Object Text.UTF8Encoding $true

function Inline([string]$t) {
    # escape &, < and > unless already an entity, then links
    $t = [regex]::Replace($t, '&(?!(amp|lt|gt|quot|#\d+);)', '&amp;')
    $t = $t.Replace('<', '&lt;').Replace('>', '&gt;')
    return [regex]::Replace($t, '\[([^\]]+)\]\(([^)]+)\)', '<a href="$2">$1</a>')
}

$sources = @(Get-ChildItem $docs -Filter "manual-*.md") + @(Get-Item (Join-Path $docs "prirucnik-hr.md"))
foreach ($file in $sources) {
    $lang = if ($file.Name -eq "prirucnik-hr.md") { "hr" } else { $file.BaseName -replace '^manual-', '' }
    $lines = [IO.File]::ReadAllLines($file.FullName, [Text.Encoding]::UTF8)
    $out = New-Object Collections.Generic.List[string]
    $title = ""
    $list = ""
    $para = New-Object Collections.Generic.List[string]
    $flush = {
        if ($para.Count) { $out.Add("<p>" + (Inline ($para -join " ")) + "</p>"); $para.Clear() }
    }
    foreach ($l in $lines) {
        $kind = ""
        if ($l -match '^(#{1,3}) (.*)$') { $kind = "h" }
        elseif ($l -match '^- (.*)$') { $kind = "ul" }
        elseif ($l -match '^\d+\. (.*)$') { $kind = "ol" }
        if ($list -and $kind -ne $list) { $out.Add("</$list>"); $list = "" }
        if ($kind -eq "h") {
            & $flush
            $level = $Matches[1].Length
            if (-not $title) { $title = $Matches[2] }
            $out.Add("<h$level>" + (Inline $Matches[2]) + "</h$level>")
        } elseif ($kind) {
            & $flush
            $item = $l -replace '^(- |\d+\. )', ''
            if (-not $list) { $out.Add("<$kind>"); $list = $kind }
            $out.Add("<li>" + (Inline $item) + "</li>")
        } elseif (-not $l.Trim()) {
            & $flush
        } else {
            $para.Add($l.Trim())
        }
    }
    & $flush
    if ($list) { $out.Add("</$list>") }
    $html = @("<!DOCTYPE html>", "<html lang=""$lang"">", "<head>", "<meta charset=""utf-8"">",
        ("<title>" + (Inline $title) + "</title>"), "</head>", "<body>") + $out + @("</body>", "</html>")
    # NVDA's own codes where they differ from the manuals' (Norwegian Bokmal nb_NO, simplified
    # Chinese zh_CN): the add-on's help is looked up under NVDA's language code, so both are written.
    $nvdaCodes = @{ nb = "nb_NO"; zh = "zh_CN" }
    $folders = @($lang)
    if ($nvdaCodes.ContainsKey($lang)) { $folders += $nvdaCodes[$lang] }
    foreach ($folder in $folders) {
        $dir = Join-Path $root ("addon\doc\" + $folder)
        [void][IO.Directory]::CreateDirectory($dir)
        $target = Join-Path $dir "readme.html"
        [IO.File]::WriteAllLines($target, [string[]]$html, $utf8)
        "{0} -> {1}" -f $file.Name, $target.Substring($root.Length + 1)
    }
}
