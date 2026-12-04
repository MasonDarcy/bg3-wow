# Play the current build on this PC's test realm (Play-BG3-Test.cmd; Mason, 2026-12-04: "a launcher for my specific tests
# / current version on my desktop"): the test realm started, or restarted onto a newer build than it runs, then the new
# client (benilla-bg3) with the latest addon, pointed at this PC whoever holds the baton. Pick "BG3-WoW Test" in the list.
$root = (Resolve-Path "$PSScriptRoot\..").Path
$client = "$root\client"
if (Get-Process benilla, Wow -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$client\*" }) {
    Write-Host 'The BG3 client is already running - close it first (the test realm is not restarted under a player).'
    Start-Sleep 5
    exit 0
}
$built = "$root\build\bin\Release\worldserver.exe"
$running = "$root\server-test\worldserver.exe"
$newer = (Test-Path $built) -and (Test-Path $running) -and ((Get-Item $built).LastWriteTime -gt (Get-Item $running).LastWriteTime)
Write-Host ($(if ($newer) { 'A newer build: restarting the test realm onto it...' } else { 'Starting the test realm (if it is down)...' }))
if ($newer) { & "$PSScriptRoot\start-test.ps1" -Restart } else { & "$PSScriptRoot\start-test.ps1" }
if (-not $?) { Write-Host 'The test realm did not come up - see server-test\logs\Server.log'; Start-Sleep 10; exit 1 }

robocopy "$root\addon\DnD" "$client\Interface\AddOns\DnD" /MIR /NFL /NDL /NJH /NJS /NP | Out-Null
robocopy "$root\addon\BG3Glue" "$client\Interface\BG3Glue" /E /NFL /NDL /NJH /NJS /NP | Out-Null
if (Test-Path "$root\data\patch-build\patch-D.MPQ") {
    $p = "$client\Data\patch-D.MPQ"
    if (-not (Test-Path $p) -or (Get-Item "$root\data\patch-build\patch-D.MPQ").LastWriteTime -gt (Get-Item $p).LastWriteTime) {
        Copy-Item "$root\data\patch-build\patch-D.MPQ" $p -Force     # the newest client patch (tools/make_patch.py)
    }
}
$exe = "$client\benilla.exe"
if (-not (Test-Path $exe)) { $exe = "$client\Wow.exe" }
$env:WOW_HOST = '127.0.0.1:3725'
Start-Process $exe -WorkingDirectory $client
