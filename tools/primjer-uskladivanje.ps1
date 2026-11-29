# A vivid example for comparing and synchronizing folders: a laptop (left) and its backup
# (right), with music, photos and documents. Every case of Synchronize dirs has its own file;
# the file names are real-looking names, not explanations (author, 2026-11-29).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\primjer-uskladivanje.ps1 [-Lijevo <folder>] [-Desno <folder>]
#
# Default: tests\rad\uskladivanje\Laptop and ...\Backup (tests\rad is not in git). Existing files
# in the two folders are deleted first. Keep this file ASCII (PowerShell 5.1 reads it as ANSI):
# the names use no Croatian letters on purpose.
param(
    [string]$Lijevo = (Join-Path (Split-Path $PSScriptRoot -Parent) 'tests\rad\uskladivanje\Laptop'),
    [string]$Desno = (Join-Path (Split-Path $PSScriptRoot -Parent) 'tests\rad\uskladivanje\Backup')
)
$ErrorActionPreference = 'Stop'

foreach ($d in $Lijevo, $Desno) {
    if (Test-Path -LiteralPath $d) { Get-ChildItem -LiteralPath $d -Force | Remove-Item -Recurse -Force -Confirm:$false }
    [void][IO.Directory]::CreateDirectory($d)
}

# A file with given content (repeated to a size) and a modification date.
function F([string]$root, [string]$rel, [string]$content, [int]$repeat, [datetime]$date) {
    $path = Join-Path $root $rel
    [void][IO.Directory]::CreateDirectory((Split-Path $path -Parent))
    [IO.File]::WriteAllText($path, ($content * $repeat))
    (Get-Item -LiteralPath $path).LastWriteTime = $date
}

$old = Get-Date '2025-06-14 18:30'
$new = Get-Date '2026-03-02 21:15'

# Equal: same content, size and date on both sides.
F $Lijevo 'Glazba\Bijelo Dugme - Lipe cvatu.mp3' 'lipe' 4000 $old
F $Desno  'Glazba\Bijelo Dugme - Lipe cvatu.mp3' 'lipe' 4000 $old

# Newer on the left: edited on the laptop after the last backup (left to right).
F $Lijevo 'Glazba\Parni valjak - Jesen u meni.mp3' 'jesen nova ' 3000 $new
F $Desno  'Glazba\Parni valjak - Jesen u meni.mp3' 'jesen ' 3000 $old

# Newer on the right: changed in the backup (right to left).
F $Lijevo 'Glazba\Prljavo kazaliste - Mojoj majci.mp3' 'majci ' 3500 $old
F $Desno  'Glazba\Prljavo kazaliste - Mojoj majci.mp3' 'majci nova ' 3500 $new

# Only on the left: new on the laptop, not backed up yet.
F $Lijevo 'Glazba\Azra - Balkan.mp3' 'balkan ' 2500 $new

# Only on the right: deleted on the laptop, still in the backup.
F $Desno  'Glazba\Haustor - Moja prva ljubav.mp3' 'ljubav ' 2800 $old

# Same content, different dates (copied without keeping the date): TC still goes by the date,
# even with "by content" (measured 2026-11-29, tests\faza3\20).
F $Lijevo 'Glazba\Film - Zamisli zivot u ritmu muzike za ples.mp3' 'ples ' 3200 $old
F $Desno  'Glazba\Film - Zamisli zivot u ritmu muzike za ples.mp3' 'ples ' 3200 $new

# Same size and date, different content (a damaged copy): only "by content" finds it.
F $Lijevo 'Glazba\Leb i sol - Aber dojdi.mp3' 'aber ' 3000 $old
F $Desno  'Glazba\Leb i sol - Aber dojdi.mp3' 'abex ' 3000 $old

# Same date, different size (a cut-off copy): only the sizes tell them apart.
F $Lijevo 'Glazba\Novi fosili - Za dobra stara vremena.mp3' 'fosili ' 3000 $old
F $Desno  'Glazba\Novi fosili - Za dobra stara vremena.mp3' 'fosili ' 1800 $old

# Photos: one in both, one only on the laptop.
F $Lijevo 'Fotografije\More 2025\Plaza u Bolu 001.jpg' 'bol1 ' 5000 $old
F $Desno  'Fotografije\More 2025\Plaza u Bolu 001.jpg' 'bol1 ' 5000 $old
F $Lijevo 'Fotografije\More 2025\Plaza u Bolu 002.jpg' 'bol2 ' 5000 $new

# Documents: a contract edited in the backup, a CV only on the laptop.
F $Lijevo 'Dokumenti\Ugovor o najmu stana.docx' 'ugovor ' 1500 $old
F $Desno  'Dokumenti\Ugovor o najmu stana.docx' 'ugovor potpisan ' 1500 $new
F $Lijevo 'Dokumenti\Zivotopis 2026.docx' 'cv ' 1200 $new

Write-Output "Example ready: $Lijevo and $Desno"
