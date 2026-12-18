# Measures what NVDA says in Total Commander: stages a copy of the test TC with sample files,
# then runs the shared Sandbox tool (Skladiste\alati\sandbox\nvda.ps1) with a steps file.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\sandbox-tc.ps1 -Steps tests\faza0\01-ploca.txt [-WithExtended] [-Addon] [-LogFile x.log]
#
# -WithExtended: the old extendedTotalCMD add-on is enabled inside the Sandbox (it stays disabled in the working copy).
# -Addon: our add-on from the addon folder is installed inside the Sandbox.
# Panels start in C:\app\proba\lijevo and C:\app\proba\desno. Keep this file ASCII (PowerShell 5.1 reads it as ANSI).
param(
    [Parameter(Mandatory = $true)][string]$Steps,
    [switch]$WithExtended,
    [switch]$Addon,
    # With -Addon: another add-on folder instead of addon (e.g. a built package unpacked, to test the package itself).
    [string]$AddonFolder,
    [string]$Tc = 'D:\TotalCommanderPortable(OS)',
    [string]$LogFile,
    [int]$TimeoutSeconds = 280,
    # "relative path=content" written into the NVDA settings copy inside; a literal \n in content is a line break.
    [string[]]$NvdaFile = @(),
    # The panels on the vivid example for Synchronize dirs (tools\primjer-uskladivanje.ps1) instead of the samples.
    [switch]$Uskladivanje
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$tool = 'D:\Claude\Skladiste\alati\sandbox\nvda.ps1'
$Steps = (Resolve-Path -LiteralPath $Steps).Path

$stage = Join-Path $env:TEMP ('tc-sandbox-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
foreach ($d in 'App', 'Data') { Copy-Item -LiteralPath (Join-Path $Tc $d) -Destination (Join-Path $stage $d) -Recurse }

# TC settings: panels on the sample folders, fixed sorting. Latin-1 keeps every byte of the ANSI file as it was.
$ini = Join-Path $stage 'Data\TotalCommander\TotalCommander.ini'
$enc = [Text.Encoding]::GetEncoding(28591)
$t = [IO.File]::ReadAllText($ini, $enc)
$leftDir = if ($Uskladivanje) { 'Laptop' } else { 'lijevo' }
$rightDir = if ($Uskladivanje) { 'Backup' } else { 'desno' }
$t = [regex]::Replace($t, '(?ms)^(\[left\].*?^path=)[^\r\n]*', ('${1}C:\app\proba\' + $leftDir + '\'))
$t = [regex]::Replace($t, '(?ms)^(\[right\].*?^path=)[^\r\n]*', ('${1}C:\app\proba\' + $rightDir + '\'))
$t = [regex]::Replace($t, '(?m)^sortorder=\d+', 'sortorder=0')
$t = [regex]::Replace($t, '(?m)^negative Sortorder=\d+', 'negative Sortorder=0')
$t = [regex]::Replace($t, '(?m)^InstallDir=[^\r\n]*', 'InstallDir=C:\app\App\TotalCommander')
# Folder tabs saved in the test copy (the author's tries) point to folders the Sandbox does not have:
# each run starts with one tab per panel (2026-12-09).
$t = [regex]::Replace($t, '(?ms)^\[(left|right)tabs\][^\[]*', '')
[IO.File]::WriteAllText($ini, $t, $enc)

# Without a key file TC opens with its registration reminder; the test copy's key is used then.
$keyDir = Join-Path $stage 'Data\TotalCommander'
if (-not (Get-ChildItem -LiteralPath $stage -Recurse -Filter '*.key')) {
    Copy-Item -LiteralPath 'D:\TotalCommanderPortable(OS)\Data\TotalCommander\wincmd.key' -Destination $keyDir
}

# Sample files. Big files for the progress dialog are made inside with fsutil (a "!" line in the steps).
function W($rel, $text) {
    $p = Join-Path $stage ('proba\' + $rel)
    [void][IO.Directory]::CreateDirectory((Split-Path $p -Parent))
    [IO.File]::WriteAllText($p, $text)
}
$poem = "Prvi redak teksta.`r`nDrugi redak, malo duzi od prvoga.`r`nTreci redak.`r`n`r`nPeti redak nakon praznoga.`r`n"
W 'lijevo\citaj.txt' $poem
W 'lijevo\isto.txt' "Ista datoteka u obje ploce.`r`n"
W 'lijevo\razlika.txt' "Jedan`r`nDva`r`nTri`r`nCetiri`r`n"
W 'lijevo\Mapa A\a1.txt' "a1`r`n"
W 'lijevo\Mapa A\a2.txt' "a2`r`n"
W 'lijevo\Mapa B\b1.txt' "b1`r`n"
W 'desno\isto.txt' "Ista datoteka u obje ploce.`r`n"
W 'desno\razlika.txt' "Jedan`r`nDva i pol`r`nTri`r`nCetiri`r`nPet`r`n"
W 'desno\Mapa A\a1.txt' "a1`r`n"
W 'desno\samo desno.txt' "Samo u desnoj ploci.`r`n"
# Helper for "! Add-Type -Path C:\app\tc.cs" in the steps (TC commands, WM_USER+50, child windows).
Copy-Item -LiteralPath (Join-Path $root 'tests\faza0\tc.cs') -Destination $stage
& (Join-Path $PSScriptRoot 'primjer-usporedba.ps1') -Lijevo (Join-Path $stage 'proba\usporedba\lijevo') -Desno (Join-Path $stage 'proba\usporedba\desno') | Out-Null
# 7-jaws: the JAWS project's pair with deliberate traps (author's screenshot, 2026-11-29: 9 differences).
$jawsPair = 'D:\Claude\Total Commander Jaws skripta\tests\usporedba'
if (Test-Path -LiteralPath $jawsPair) {
    foreach ($p in @(@('lijevo', 'izmjena.txt'), @('desno', 'original.txt'))) {
        $d = Join-Path $stage ('proba\usporedba\' + $p[0] + '\7-jaws'); [void][IO.Directory]::CreateDirectory($d)
        # The same name on both sides: with different names TC opened only the left file (2026-11-29).
        Copy-Item -LiteralPath (Join-Path $jawsPair $p[1]) -Destination (Join-Path $d 'tekst.txt')
    }
}
if ($Uskladivanje) {
    & (Join-Path $PSScriptRoot 'primjer-uskladivanje.ps1') -Lijevo (Join-Path $stage ('proba\' + $leftDir)) -Desno (Join-Path $stage ('proba\' + $rightDir)) | Out-Null
}

$a = @{
    AppFolder = $stage; Exe = 'App\TotalCommander\TOTALCMD64.EXE'; Title = 'Total Commander'; Steps = $Steps
    ExeArgs = '/i=C:\app\Data\TotalCommander\TotalCommander.ini'; TimeoutSeconds = $TimeoutSeconds
}
if ($WithExtended) { $a.EnableAddons = @('extendedtotalcmd') }
if ($Addon) { $a.AddonFolder = if ($AddonFolder) { (Resolve-Path -LiteralPath $AddonFolder).Path } else { Join-Path $root 'addon' } }
if ($LogFile) { $a.LogFile = $LogFile }
if ($NvdaFile) { $a.NvdaFile = @($NvdaFile | ForEach-Object { $_.Replace('\n', "`r`n") }) }
try { & $tool @a; $code = $LASTEXITCODE }
finally { Remove-Item -LiteralPath $stage -Recurse -Force -Confirm:$false }
exit $code
