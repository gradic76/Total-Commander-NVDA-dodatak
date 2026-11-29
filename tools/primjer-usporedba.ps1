# Pairs of files for Compare by content (author, 2026-11-29: how does it behave beyond plain txt?).
# Each pair in its own folder, so the file is the only item after "..":
#   1-utf8   text in UTF-8 with Croatian letters, one line changed, one added
#   2-utf16  the same text in UTF-16 LE
#   3-slika  two PNG images, 64x64, one pixel different
#   4-word   two minimal .docx documents, one word different
#   5-puno   40 lines with many differences (changed, inserted, deleted)
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\primjer-usporedba.ps1 -Lijevo <folder> -Desno <folder>
#
# Saved as UTF-8 with BOM: PowerShell 5.1 reads a file without BOM as ANSI, and the Croatian letters were garbled (2026-11-29).
param([Parameter(Mandatory = $true)][string]$Lijevo, [Parameter(Mandatory = $true)][string]$Desno)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.IO.Compression

function U([string]$s) { [regex]::Unescape($s) }
function PairDir([string]$root, [string]$pair) { $d = Join-Path $root $pair; [void][IO.Directory]::CreateDirectory($d); $d }

$utf8 = New-Object Text.UTF8Encoding($false)
$leftText = (U "Pjesma o moru`r`nŠum valova na žalu.`r`nĆuk se javlja noću.`r`nĐurđica cvjeta u svibnju.`r`nKraj.`r`n")
$rightText = (U "Pjesma o moru`r`nŠum valova na žalu.`r`nĆuk se javlja u ponoć.`r`nĐurđica cvjeta u svibnju.`r`nKraj.`r`nDodani redak na kraju.`r`n")
[IO.File]::WriteAllText((Join-Path (PairDir $Lijevo '1-utf8') 'pjesma.txt'), $leftText, $utf8)
[IO.File]::WriteAllText((Join-Path (PairDir $Desno '1-utf8') 'pjesma.txt'), $rightText, $utf8)
[IO.File]::WriteAllText((Join-Path (PairDir $Lijevo '2-utf16') 'pjesma.txt'), $leftText, [Text.Encoding]::Unicode)
[IO.File]::WriteAllText((Join-Path (PairDir $Desno '2-utf16') 'pjesma.txt'), $rightText, [Text.Encoding]::Unicode)

foreach ($side in @(@($Lijevo, $false), @($Desno, $true))) {
    $bmp = New-Object Drawing.Bitmap 64, 64
    $g = [Drawing.Graphics]::FromImage($bmp); $g.Clear([Drawing.Color]::SkyBlue); $g.FillEllipse([Drawing.Brushes]::Gold, 16, 16, 32, 32); $g.Dispose()
    if ($side[1]) { $bmp.SetPixel(5, 5, [Drawing.Color]::Red) }
    $bmp.Save((Join-Path (PairDir $side[0] '3-slika') 'more.png'), [Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
}

function Docx([string]$path, [string]$text) {
    if (Test-Path -LiteralPath $path) { Remove-Item -LiteralPath $path -Force -Confirm:$false }
    $zip = [IO.Compression.ZipFile]::Open($path, 'Create')
    $parts = @{
        '[Content_Types].xml' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>'
        '_rels/.rels' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>'
        'word/document.xml' = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>' + $text + '</w:t></w:r></w:p></w:body></w:document>'
    }
    foreach ($name in $parts.Keys) {
        $e = $zip.CreateEntry($name); $w = New-Object IO.StreamWriter($e.Open(), $utf8); $w.Write($parts[$name]); $w.Dispose()
    }
    $zip.Dispose()
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
Docx (Join-Path (PairDir $Lijevo '4-word') 'ugovor.docx') (U 'Najam stana počinje prvog svibnja.')
Docx (Join-Path (PairDir $Desno '4-word') 'ugovor.docx') (U 'Najam stana počinje prvog lipnja.')

$l = New-Object Collections.Generic.List[string]; $r = New-Object Collections.Generic.List[string]
for ($i = 1; $i -le 40; $i++) {
    $l.Add("Redak $i izvornog teksta.")
    if ($i % 7 -eq 0) { $r.Add("Redak $i promijenjenog teksta.") }
    elseif ($i % 11 -eq 0) { $r.Add("Umetnuti redak prije retka $i."); $r.Add("Redak $i izvornog teksta.") }
    elseif ($i % 13 -eq 0) { }
    else { $r.Add("Redak $i izvornog teksta.") }
}
[IO.File]::WriteAllLines((Join-Path (PairDir $Lijevo '5-puno') 'popis.txt'), $l, $utf8)
[IO.File]::WriteAllLines((Join-Path (PairDir $Desno '5-puno') 'popis.txt'), $r, $utf8)
# 6-dugo: 300 lines with a reasonable number of differences (author, 2026-11-29): a word, a block
# of three, an inserted and a deleted line, spaces only, case only, a line added at the end.
$words = 'jutro', 'rijeka', 'most', 'grad', 'kamen', 'vjetar', 'brod', 'otok', 'luka', 'polje'
$l = New-Object Collections.Generic.List[string]
for ($i = 1; $i -le 300; $i++) { $l.Add("Redak ${i}: " + $words[$i % 10] + ' i ' + $words[($i * 3) % 10] + ' u tekstu koji se ne mijenja.') }
$r = New-Object Collections.Generic.List[string]
$r.AddRange($l)
$r[11] = 'Redak 12: ' + $words[2] + ' i nova rijec u tekstu koji se ne mijenja.'
for ($i = 44; $i -le 46; $i++) { $r[$i] = "Redak $($i + 1): blok od tri promijenjena retka." }
$r[229] = $r[229].Replace(' i ', '   i   ')
$r[279] = $r[279].ToUpper()
$r[199] = $r[199].Replace('tekstu', 'tekstu, ali drukcije')
$r.RemoveAt(149)
$r.Insert(89, 'Ovaj redak postoji samo desno.')
$r.Add('Dodani redak na samom kraju.')
[IO.File]::WriteAllLines((Join-Path (PairDir $Lijevo '6-dugo') 'dugo.txt'), $l, $utf8)
[IO.File]::WriteAllLines((Join-Path (PairDir $Desno '6-dugo') 'dugo.txt'), $r, $utf8)
Write-Output "Pairs ready: $Lijevo and $Desno"
