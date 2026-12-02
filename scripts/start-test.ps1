# BG3-WoW test realm (realm 2, "BG3-WoW Test"; set up by tools/test_realm.py setup): a second worldserver in
# server-test\ on port 8106 (SOAP 7980), with its own databases and logs. The play realm (scripts/start.ps1) is never
# touched - this only starts or restarts the test realm's worldserver (and MySQL / the login server if they're down).
#   .\scripts\start-test.ps1            start it if it isn't running
#   .\scripts\start-test.ps1 -Restart   restart it (onto a newer build, if there is one)
#   .\scripts\start-test.ps1 -Stop      stop it
param([switch]$Restart, [switch]$Stop)
$root   = (Resolve-Path "$PSScriptRoot\..").Path      # the repo, wherever it was cloned
$server = "$root\server"
$test   = "$root\server-test"
# MySQL comes from local.json "mysql_dir" (tools/hostenv.py; written by scripts/setup-host.ps1) - Mason's PC: the WotLK project's
$mysqlDir = 'C:\dev\wotlk-server\mysql'
if (Test-Path "$root\local.json") { $cfg = Get-Content "$root\local.json" -Raw | ConvertFrom-Json; if ($cfg.mysql_dir) { $mysqlDir = $cfg.mysql_dir } }
$mysqld = Join-Path $mysqlDir 'bin\mysqld.exe'

function Test-Port($port) {
    [bool](Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue)
}
function Wait-Port($port, $seconds) {
    for ($t = 0; $t -lt $seconds; $t += 2) { if (Test-Port $port) { return $true }; Start-Sleep 2 }
    return $false
}
# processes started from a folder of ours only (the wotlk server runs exes with the same names)
function Get-From($name, $dir) {
    Get-Process $name -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$dir\*" }
}

if (-not (Test-Path "$test\configs\worldserver.conf")) { throw 'No test realm yet - run: python tools\test_realm.py setup' }
if ($Restart -or $Stop) {
    $ws = Get-From worldserver $test
    if ($ws) {
        try { & python "$root\tools\gm.py" --test "server shutdown 3" | Out-Null } catch { }
        $ws | Wait-Process -Timeout 45 -ErrorAction SilentlyContinue
        Get-From worldserver $test | Stop-Process -Force -ErrorAction SilentlyContinue
        Start-Sleep 2
    }
    if ($Stop) { Write-Host 'Test realm stopped'; return }
}
if (-not (Test-Port 3308)) {
    Start-Process $mysqld -ArgumentList "--defaults-file=$root\mysql-data\my.ini" -WindowStyle Hidden
    if (-not (Wait-Port 3308 60)) { throw 'MySQL did not start - see mysql-data\data\*.err' }
}
if (-not (Get-From authserver $server)) {
    Start-Process "$server\authserver.exe" -ArgumentList '-c', 'configs\authserver.conf' -WorkingDirectory $server -WindowStyle Minimized
}
# a newer build than the test realm runs: install it (the play realm keeps its own until scripts/start.ps1 -Restart)
$built = "$root\build\bin\Release\worldserver.exe"
if (-not (Get-From worldserver $test) -and (Test-Path $built) -and
    ((Get-Item $built).LastWriteTime -gt (Get-Item "$test\worldserver.exe").LastWriteTime)) {
    for ($i = 0; $i -lt 20; $i++) {
        try { Copy-Item $built "$test\worldserver.exe" -Force -ErrorAction Stop; break } catch { Start-Sleep -Milliseconds 500 }
    }
    Write-Host 'Installed the newer worldserver build in the test realm'
}
if (-not (Get-From worldserver $test)) {
    Start-Process "$test\worldserver.exe" -ArgumentList '-c', 'configs\worldserver.conf' -WorkingDirectory $test -WindowStyle Minimized
}
# up when the test realm's own worldserver listens on its port (not just anything: another program could hold it -
# Jellyfin's default is 8096, which is why the test realm isn't there)
$up = $false
for ($t = 0; $t -lt 600 -and -not $up; $t += 2) {
    $ws = Get-From worldserver $test
    if (-not $ws) { throw 'The test realm stopped while starting - see server-test\logs\Server.log (a port taken?)' }
    $up = [bool](Get-NetTCPConnection -State Listen -LocalPort 8106 -ErrorAction SilentlyContinue |
        Where-Object { $_.OwningProcess -eq $ws[0].Id })
    if (-not $up) { Start-Sleep 2 }
}
if (-not $up) { throw 'The test realm did not come up - see server-test\logs\Server.log' }
Write-Host 'Test realm up: 127.0.0.1:8106 (SOAP 7980)'
