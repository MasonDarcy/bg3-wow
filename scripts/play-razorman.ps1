# Razorman Christmas on this PC's own Razorman realm (Play-Razorman.cmd): the realm started if it isn't running
# (scripts/start-razorman.ps1), the client patched for it and pointed at it, and the client started.
#   .\scripts\play-razorman.ps1            Wow.exe
#   .\scripts\play-razorman.ps1 -Benilla   the new client (benilla-bg3)
#   .\scripts\play-razorman.ps1 -Join 203.0.113.7   join someone else's Razorman realm instead (their address, the
#                                                   same one as for their main realm): nothing is started here, but
#                                                   the snow patch still goes in
#
# The snow on the Barrens, Durotar and Orgrimmar is a client patch of its own, patch-R.MPQ (tools/make_snow_patch.py),
# and only this launcher puts it in the client: the main campaign's Orgrimmar must never be snowed on. The client reads
# its MPQs once, at start, so it goes in here and scripts/start.ps1 (every other way in) takes it out again.
param([switch]$Benilla, [string]$Join)
$root = (Resolve-Path "$PSScriptRoot\..").Path
$client = "$root\client"
$snow = "$root\data\patch-build\patch-R.MPQ"

if (Get-Process Wow, benilla -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$client\*" }) {
    Write-Host 'The BG3 client is already running - close it and run this again (the snow patch goes in at start).'
    Start-Sleep 5
    exit 0
}
$address = '127.0.0.1'
if ($Join) {
    $address = $Join
    Write-Host "Joining the Razorman realm at $address"
}
else {
    & "$PSScriptRoot\start-razorman.ps1"
    if (-not $?) { exit 1 }
    Write-Host 'Waiting for the Razorman realm (its first start builds its world: several minutes)...'
    for ($t = 0; $t -lt 900; $t += 3) {
        if (Get-NetTCPConnection -State Listen -LocalPort 8116 -ErrorAction SilentlyContinue) { break }
        Start-Sleep 3
    }
}

# the client: our patches (the D&D patch and the snow), the addon, fresh caches, our own login server, the Razorman realm
Copy-Item "$root\data\patch-build\patch-D.MPQ" "$client\Data\patch-D.MPQ" -Force -ErrorAction SilentlyContinue
if (Test-Path $snow) { Copy-Item $snow "$client\Data\patch-R.MPQ" -Force }
else { Write-Host 'No snow patch built yet (py tools\make_snow_patch.py) - the ground will be bare' }
Copy-Item "$root\addon\DnD" "$client\Interface\AddOns\" -Recurse -Force
Remove-Item "$client\Cache" -Recurse -Force -ErrorAction SilentlyContinue
Set-Content "$client\Data\enUS\realmlist.wtf" "set realmlist ${address}:3725" -Encoding ASCII
$wtf = "$client\WTF\Config.wtf"
if (Test-Path $wtf) {
    $lines = @(Get-Content $wtf | Where-Object { $_ -notmatch '^\s*SET\s+(realmList|realmName)\s' })
    Set-Content $wtf (@($lines) + "SET realmList `"${address}:3725`"" +'SET realmName "BG3 Razorman"') -Encoding ASCII
}
if ($Benilla -and (Test-Path "$client\benilla.exe")) {
    robocopy "$root\addon\BG3Glue" "$client\Interface\BG3Glue" /E /NFL /NDL /NJH /NJS /NP | Out-Null
    $env:WOW_HOST = "${address}:3725"
    Start-Process "$client\benilla.exe" -WorkingDirectory $client
}
else {
    Start-Process "$client\Wow.exe" -ArgumentList '-windowed' -WorkingDirectory $client
}
Write-Host 'Razorman Christmas: log in and pick BG3 Razorman. Use Play-BG3.cmd for the main campaign (it takes the snow off).'
