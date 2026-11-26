# Runs all measurement steps with the add-on, one Sandbox after another, into tests\kontrola.
# A control after changes that should not change behaviour (e.g. splitting the code).
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\kontrola.ps1
$root = Split-Path $PSScriptRoot -Parent
$out = Join-Path $root 'tests\kontrola'
[void][IO.Directory]::CreateDirectory($out)
$runs = @(
    @('faza1\01-ploca.txt', ''), @('faza1\06-oznacavanje.txt', ''), @('faza1\07-prazno.txt', ''),
    @('faza1\09-stablo.txt', ''), @('faza1\11-prikazi.txt', ''), @('faza1\08-postavke.txt', 'nemovizTotalCommander-profile.done=x'),
    @('faza2\04-prepisivanje.txt', ''), @('faza2\05-diskovi-napredak.txt', ''), @('faza2\08-nvdab-pakiranje.txt', ''),
    @('faza3\02-lister-dodatak.txt', ''), @('faza3\03-lister-prozor.txt', ''), @('faza3\05-usporedba-dodatak.txt', ''),
    @('faza3\08-uskladivanje-dodatak.txt', ''), @('faza3\10-oznake.txt', ''), @('faza3\11-preimenovanje-retci.txt', '')
)
foreach ($r in $runs) {
    $steps = Join-Path $root ('tests\' + $r[0])
    $name = [IO.Path]::GetFileNameWithoutExtension($r[0])
    $log = Join-Path $env:TEMP "kontrola-$name.log"
    $a = @{ Steps = $steps; Addon = $true; LogFile = $log; TimeoutSeconds = 450 }
    if ($r[1]) { $a.NvdaFile = @($r[1]) }
    & (Join-Path $PSScriptRoot 'sandbox-tc.ps1') @a | Out-File -Encoding utf8 (Join-Path $out "$name.txt")
    $errors = @(Select-String -LiteralPath $log -Pattern 'appModules\totalcmd|globalPlugins\nemoviz' -ErrorAction SilentlyContinue).Count
    Write-Output "$name : add-on lines in errors = $errors"
}
