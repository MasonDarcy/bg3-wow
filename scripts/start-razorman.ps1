# Razorman Christmas's realms (set up by tools/razorman_realm.py setup): realm 3, "BG3 Razorman" (server-razorman\,
# port 8116, SOAP 7981), and with -Test realm 4, "BG3 Razorman Test" (server-razorman-test\, port 8126, SOAP 7982, GM
# accounts only). The main realms are never touched - this only starts or restarts one Razorman worldserver (and MySQL /
# the login server if they're down). Its first start builds its world database: several minutes.
#   .\scripts\start-razorman.ps1                  start the Razorman realm if it isn't running
#   .\scripts\start-razorman.ps1 -Test            the Razorman test realm
#   .\scripts\start-razorman.ps1 [-Test] -Restart restart it (onto a newer build, if there is one)
#   .\scripts\start-razorman.ps1 [-Test] -Stop    stop it
param([switch]$Test, [switch]$Restart, [switch]$Stop)
$root   = (Resolve-Path "$PSScriptRoot\..").Path      # the repo, wherever it was cloned
$server = "$root\server"
if ($Test) { $dir = "$root\server-razorman-test"; $port = 8126; $soap = 7982; $realm = 'razorman-test'; $name = 'Razorman test realm' }
else       { $dir = "$root\server-razorman";      $port = 8116; $soap = 7981; $realm = 'razorman';      $name = 'Razorman realm' }
# MySQL comes from local.json "mysql_dir" (tools/hostenv.py; written by scripts/setup-host.ps1)
$mysqlDir = 'C:\dev\wotlk-server\mysql'
if (Test-Path "$root\local.json") { $cfg = Get-Content "$root\local.json" -Raw | ConvertFrom-Json; if ($cfg.mysql_dir) { $mysqlDir = $cfg.mysql_dir } }
$mysqld = Join-Path $mysqlDir 'bin\mysqld.exe'

function Test-Port($p) {
    [bool](Get-NetTCPConnection -State Listen -LocalPort $p -ErrorAction SilentlyContinue)
}
function Wait-Port($p, $seconds) {
    for ($t = 0; $t -lt $seconds; $t += 2) { if (Test-Port $p) { return $true }; Start-Sleep 2 }
    return $false
}
# processes started from a folder of ours only (the other realms, and the wotlk server, run exes with the same names)
function Get-From($exe, $folder) {
    Get-Process $exe -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$folder\*" }
}

if (-not (Test-Path "$dir\configs\worldserver.conf")) { throw 'No Razorman realms yet - run: py tools\razorman_realm.py setup' }
if ($Restart -or $Stop) {
    $ws = Get-From worldserver $dir
    if ($ws) {
        try { & py "$root\tools\gm.py" --realm $realm "server shutdown 3" | Out-Null } catch { }
        $ws | Wait-Process -Timeout 45 -ErrorAction SilentlyContinue
        Get-From worldserver $dir | Stop-Process -Force -ErrorAction SilentlyContinue
        Start-Sleep 2
    }
    if ($Stop) { Write-Host "$name stopped"; return }
}
if (-not (Test-Port 3308)) {
    Start-Process $mysqld -ArgumentList "--defaults-file=$root\mysql-data\my.ini" -WindowStyle Hidden
    if (-not (Wait-Port 3308 60)) { throw 'MySQL did not start - see mysql-data\data\*.err' }
}
if (-not (Get-From authserver $server)) {
    Start-Process "$server\authserver.exe" -ArgumentList '-c', 'configs\authserver.conf' -WorkingDirectory $server -WindowStyle Minimized
}
# a newer build than this realm runs: install it
$built = "$root\build\bin\Release\worldserver.exe"
if (-not (Get-From worldserver $dir) -and (Test-Path $built) -and
    ((Get-Item $built).LastWriteTime -gt (Get-Item "$dir\worldserver.exe").LastWriteTime)) {
    for ($i = 0; $i -lt 20; $i++) {
        try { Copy-Item $built "$dir\worldserver.exe" -Force -ErrorAction Stop; break } catch { Start-Sleep -Milliseconds 500 }
    }
    Write-Host "Installed the newer worldserver build in the $name"
}
if (-not (Get-From worldserver $dir)) {
    Start-Process "$dir\worldserver.exe" -ArgumentList '-c', 'configs\worldserver.conf' -WorkingDirectory $dir -WindowStyle Minimized
}
# up when this realm's own worldserver listens on its port (the first start builds the world database: allow 30 min)
$up = $false
for ($t = 0; $t -lt 1800 -and -not $up; $t += 2) {
    $ws = Get-From worldserver $dir
    if (-not $ws) { throw "The $name stopped while starting - see $dir\logs\Server.log (a port taken? the SQL?)" }
    $up = [bool](Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue |
        Where-Object { $_.OwningProcess -eq $ws[0].Id })
    if (-not $up) { Start-Sleep 2 }
}
if (-not $up) { throw "The $name did not come up - see $dir\logs\Server.log" }
Write-Host "$name up: 127.0.0.1:$port (SOAP $soap)"
