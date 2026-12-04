# BG3-WoW one-click start: MySQL (3308), authserver (3725), worldserver (8086), then the client.
# Completely separate from C:\dev\wotlk-server (its own database, ports, client patch and addons).
#   .\scripts\start.ps1            # start everything that isn't running, then the client
#   .\scripts\start.ps1 -NoClient  # servers only
#   .\scripts\start.ps1 -Restart   # restart the worldserver (after a build or SQL change)
#   .\scripts\start.ps1 -Benilla   # play on the new client (benilla-bg3; Play-BG3-New.cmd) instead of Wow.exe
param([switch]$NoClient, [switch]$Restart, [switch]$Two, [switch]$Benilla)
$root   = (Resolve-Path "$PSScriptRoot\..").Path      # the repo, wherever it was cloned
# MySQL comes from local.json "mysql_dir" (tools/hostenv.py; written by scripts/setup-host.ps1) - Mason's PC: the WotLK project's
$mysqlDir = 'C:\dev\wotlk-server\mysql'
if (Test-Path "$root\local.json") { $cfg = Get-Content "$root\local.json" -Raw | ConvertFrom-Json; if ($cfg.mysql_dir) { $mysqlDir = $cfg.mysql_dir } }
$mysqld = Join-Path $mysqlDir 'bin\mysqld.exe'
$server = "$root\server"

function Test-Port($port) {
    [bool](Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue)
}
function Wait-Port($port, $seconds) {
    for ($t = 0; $t -lt $seconds; $t += 2) { if (Test-Port $port) { return $true }; Start-Sleep 2 }
    return $false
}
# processes started from this folder only: the wotlk server runs exes with the same names
function Get-Ours($name) {
    Get-Process $name -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$server\*" }
}

# ONE world, hosted by one PC at a time (tools/baton.py): starting the play realm on a PC that doesn't hold the baton would
# bring up a stale copy of it. tools/baton.py take sets BG3_IGNORE_BATON for its own calls mid-takeover.
# The client's realm address: this PC's own server, or whoever holds the baton. Config.wtf can carry its own realmList
# line that overrides realmlist.wtf, so both are set (as the friend launcher does).
function Set-Realm($address) {
    Set-Content "$root\client\Data\enUS\realmlist.wtf" "set realmlist ${address}:3725" -Encoding ASCII
    $wtf = "$root\client\WTF\Config.wtf"
    if (Test-Path $wtf) {
        # (and not straight into the Razorman realm, if Play-Razorman.cmd was used last: scripts/play-razorman.ps1)
        $lines = @(Get-Content $wtf | Where-Object { $_ -notmatch '^\s*SET\s+realmList\s' -and $_ -notmatch '^\s*SET\s+realmName\s+"BG3 Razorman"' })
        Set-Content $wtf (@($lines) + "SET realmList `"${address}:3725`"") -Encoding ASCII
    }
}
# Start the client on a realm address. -Benilla: our own build of the open-source client (2026-12-02), shipped in the
# synced BG3Shared\kit\benilla\ (nobody needs Rust); its glue screens' D&D additions (addon\BG3Glue) go beside it.
function Start-Client($address) {
    # Razorman's snow is for Razorman only (scripts/play-razorman.ps1): never in the client for the main campaign
    Remove-Item "$root\client\Data\patch-R.MPQ" -Force -ErrorAction SilentlyContinue
    Copy-Item "$root\addon\DnD" "$root\client\Interface\AddOns\" -Recurse -Force    # (joining someone: their main = ours)
    if ($Benilla) {
        $shared = python -c "import sys; sys.path.insert(0, r'$root\tools'); import hostenv; print(hostenv.SHARED)"
        $kit = "$shared\kit\benilla\benilla.exe"
        $exe = "$root\client\benilla.exe"
        if ((Test-Path $kit) -and (-not (Test-Path $exe) -or (Get-Item $kit).LastWriteTime -gt (Get-Item $exe).LastWriteTime)) {
            Copy-Item $kit $exe -Force
        }
        robocopy "$root\addon\BG3Glue" "$root\client\Interface\BG3Glue" /E /NFL /NDL /NJH /NJS /NP | Out-Null
        if (Test-Path $exe) {
            $env:WOW_HOST = "${address}:3725"
            Start-Process $exe -WorkingDirectory "$root\client"
            return
        }
        Write-Host "No benilla.exe (BG3Shared\kit\benilla\ not synced yet?) - starting Wow.exe instead"
    }
    Start-Process "$root\client\Wow.exe" -ArgumentList '-windowed' -WorkingDirectory "$root\client"
}
if (-not $env:BG3_IGNORE_BATON) {
    python "$root\tools\baton.py" check
    if ($LASTEXITCODE -ne 0) {
        # someone else hosts: play on THEIR world instead of refusing (Mason, 2026-12-02: "my play-bg3 doesnt work? can
        # i connect to mightmoo?")
        $shared = python -c "import sys; sys.path.insert(0, r'$root\tools'); import hostenv; print(hostenv.SHARED)"
        $baton = try { Get-Content "$shared\host\baton.json" -Raw | ConvertFrom-Json } catch { $null }
        if ($NoClient -or -not $baton.address) { exit 1 }
        if (Get-Process Wow -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$root\client\*" }) {
            Write-Host 'The BG3 client is already running - close it and run this again to join them.'; Start-Sleep 4; exit 0
        }
        Set-Realm $baton.address
        Remove-Item "$root\client\Cache" -Recurse -Force -ErrorAction SilentlyContinue
        Write-Host "Joining $($baton.holder)'s world at $($baton.address)..."
        Start-Client $baton.address
        exit 0
    }
}

if (-not (Test-Port 3308)) {
    Start-Process $mysqld -ArgumentList "--defaults-file=$root\mysql-data\my.ini" -WindowStyle Hidden
    if (-not (Wait-Port 3308 60)) { throw 'MySQL did not start - see mysql-data\data\*.err' }
}
# a build made while the worldserver ran couldn't install over the locked exe: restart onto it automatically
$built = "$root\build\bin\Release\worldserver.exe"
$newer = (Test-Path $built) -and ((Get-Item $built).LastWriteTime -gt (Get-Item "$server\worldserver.exe").LastWriteTime)
if ($newer -and (Get-Ours worldserver)) { Write-Host 'Newer worldserver build found - restarting the worldserver'; $Restart = $true }
# world data (encounters, dialogue) is applied at startup: newer SQL than the running server means a restart too
$running = Get-Ours worldserver | Select-Object -First 1
if ($running -and -not $Restart) {
    $sql = Get-ChildItem "$root\azerothcore\modules\mod-dnd\data\sql" -Recurse -Filter *.sql |
        Where-Object { $_.LastWriteTime -gt $running.StartTime }
    if ($sql) { Write-Host 'Newer world data found - restarting the worldserver'; $Restart = $true }
}
if ($Restart) {
    # save everyone and shut down cleanly first: killing the worldserver loses all progress since the last character save
    $ws = Get-Ours worldserver
    if ($ws) {
        try { & python "$PSScriptRoot\..\tools\gm.py" "server shutdown 3" | Out-Null } catch { }
        $ws | Wait-Process -Timeout 45 -ErrorAction SilentlyContinue
        Get-Ours worldserver | Stop-Process -Force -ErrorAction SilentlyContinue
        Start-Sleep 2
    }
}
if ($newer -and -not (Get-Ours worldserver)) {
    # the exited process can hold the file for a moment: retry until the copy really lands
    for ($i = 0; $i -lt 20; $i++) {
        try { Copy-Item $built "$server\worldserver.exe" -Force -ErrorAction Stop } catch { }
        if ((Get-Item "$server\worldserver.exe").Length -eq (Get-Item $built).Length -and
            (Get-Item "$server\worldserver.exe").LastWriteTime -eq (Get-Item $built).LastWriteTime) { break }
        Start-Sleep -Milliseconds 500
    }
    if ($i -lt 20) { Write-Host 'Installed the newer worldserver build' }
    else { Write-Host 'WARNING: could not install the newer worldserver build - still running the old one' }
}
if (-not (Get-Ours authserver)) {
    Start-Process "$server\authserver.exe" -ArgumentList '-c', 'configs\authserver.conf' -WorkingDirectory $server -WindowStyle Minimized
}
if (-not (Get-Ours worldserver)) {
    Start-Process "$server\worldserver.exe" -ArgumentList '-c', 'configs\worldserver.conf' -WorkingDirectory $server -WindowStyle Minimized
}
if (-not (Wait-Port 8086 300)) { throw 'Worldserver did not come up - see server\logs\Server.log' }
Write-Host 'Servers up: auth 127.0.0.1:3725, world 127.0.0.1:8086'

# friends' launchers: the newest patch / addon / launcher published (version goes up only on a change), and the little
# update server on port 8087 running (tools/publish_update.py, tools/update_server.py)
try { python "$root\tools\publish_update.py" } catch { Write-Host "friend update: publish failed - $_" }
$updServer = Get-CimInstance Win32_Process -Filter "Name = 'pythonw.exe' OR Name = 'python.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -like '*bg3-wow*update_server.py*' }
if (-not $updServer) {
    $pyw = (Get-Command pythonw -ErrorAction SilentlyContinue).Source
    if ($pyw) { Start-Process $pyw -ArgumentList "`"$root\tools\update_server.py`"" -WindowStyle Hidden }
    else { Write-Host 'friend update: pythonw not found - the update server is not running' }
}

$clientRunning = Get-Process Wow -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$root\client\*" }
if (-not $NoClient -and $clientRunning) {
    Write-Host 'The BG3 client is already running - log back in. Close it and run this again to pick up new addon files or sounds.'
    Start-Sleep 4
}
elseif (-not $NoClient) {
    # newest client patch and addon (tools/make_patch.py stages them; the running client locks the MPQ)
    Copy-Item "$root\data\patch-build\patch-D.MPQ" "$root\client\Data\patch-D.MPQ" -Force -ErrorAction SilentlyContinue
    Copy-Item "$root\addon\DnD" "$root\client\Interface\AddOns\" -Recurse -Force
    # stale item/creature caches would show stock WoW names and stats
    Remove-Item "$root\client\Cache" -Recurse -Force -ErrorAction SilentlyContinue
    Set-Realm '127.0.0.1'       # back on our own server, after playing on someone else's
    # -windowed: the client rewrites Config.wtf on first run and can drop gxWindow
    Start-Client '127.0.0.1'
    if ($Two) {
        # a second window for a second account (Play-BG3-Two.cmd): the same client folder, a few seconds behind
        Start-Sleep 6
        Start-Process "$root\client\Wow.exe" -ArgumentList '-windowed' -WorkingDirectory "$root\client"
    }
}
