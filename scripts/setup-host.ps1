# Make this PC able to BUILD, CHANGE and HOST BG3-WoW - for mightmoo and yuri (user, 2026-12-01: "share the bg3 WoW
# project ... and the server stuff there with them so they can modify/host it"). Every step checks whether it's already
# done, so re-running it carries on where it stopped.
#
#   1. clone this repo (git@github.com:MasonDarcy/bg3-wow.git) to C:\dev\bg3-wow - Mason adds you as a collaborator first
#   2. powershell -ExecutionPolicy Bypass -File scripts\setup-host.ps1 -Name yuri -Client "D:\Games\BG3-WoW"
#
# -Client: your WoW 3.3.5a folder (the BG3-WoW one the installer made is fine). Needs, from Syncthing (Mason's PC introduces
# you; accept each folder): BG3Shared, BG3-boost, BG3-mysql, BG3-mapdata, BG3-sounds - all in your user folder.
# Then hosting is: python tools\baton.py take ... python tools\baton.py release   (see SHARING.md)
param(
    [Parameter(Mandatory = $true)][ValidateSet('Mason', 'mightmoo', 'yuri')][string]$Name,
    [string]$Client = '',
    [switch]$SkipBuild
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path "$PSScriptRoot\..").Path
$me = $env:USERPROFILE
function Step($t) { Write-Host ""; Write-Host "== $t" -ForegroundColor Cyan }
function Ok($t) { Write-Host "   ok: $t" -ForegroundColor Green }
function Need($t) { Write-Host "   NEEDED: $t" -ForegroundColor Yellow; exit 1 }

# ------------------------------------------------------------------ tools
Step 'Tools (winget): Python, CMake, OpenSSL, Visual Studio 2022 C++ build tools'
function Has($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
# run it, don't just find it: Get-Command also finds the Microsoft Store stub (WindowsApps\python.exe), which isn't a Python.
# mightmoo's PC (2026-12-01) had the stub on PATH and a real Python 3.13 that wasn't
function PythonVersion { try { $v = (& python --version 2>&1 | Out-String).Trim(); if ($v -match '^Python 3\.(\d+)') { $v } } catch { $null } }
if (-not (PythonVersion)) {
    $real = Get-ChildItem "$env:LOCALAPPDATA\Programs\Python\Python3*\python.exe", "$env:ProgramFiles\Python3*\python.exe" -ErrorAction SilentlyContinue |
            Sort-Object FullName -Descending | Select-Object -First 1
    if ($real) {
        Need "Python is installed at $($real.DirectoryName) but not on PATH (or the Microsoft Store stub comes first). Add it and its Scripts folder to PATH, or turn off the 'python.exe' App execution alias in Settings, then open a NEW terminal and run this again"
    }
    winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
    Need 'Python installed - open a NEW terminal and run this again'
}
Ok (PythonVersion)
# what the tools import beyond the standard library (mightmoo's PC had none of them)
python -m pip install --quiet --disable-pip-version-check pillow numpy lupa
if ($LASTEXITCODE) { Need 'pip install pillow numpy lupa' }
Ok 'python packages: pillow numpy lupa'
if (-not (Has cmake) -and -not (Test-Path 'C:\Program Files\CMake\bin\cmake.exe')) { winget install -e --id Kitware.CMake --accept-source-agreements --accept-package-agreements }
if (-not (Has cmake)) { $env:Path += ';C:\Program Files\CMake\bin' }
Ok 'cmake'
$openssl = 'C:\Program Files\OpenSSL-Win64'
if (-not (Test-Path "$openssl\include\openssl")) {
    # OpenSSL 3.5 LTS (what Mason builds with), straight from slproweb, checked against their published SHA-256 list.
    # Not winget: ShiningLight.OpenSSL.Dev's download URLs 404 now, and it would pick 4.x anyway (mightmoo's setup, 2026-12-01).
    # The full installer also puts libcrypto/libssl in System32, which libmysql.dll needs.
    $hashes = (Invoke-RestMethod 'https://raw.githubusercontent.com/slproweb/opensslhashes/master/win32_openssl_hashes.json').files
    $pick = $hashes.PSObject.Properties | Where-Object { $_.Name -match '^Win64OpenSSL-3_5_\d+\.msi$' } |
            Sort-Object { [version]$_.Value.basever } -Descending | Select-Object -First 1
    if (-not $pick) { Need "OpenSSL 3.5 (64-bit, full - not Light) from https://slproweb.com/products/Win32OpenSSL.html into $openssl" }
    $msi = Join-Path $env:TEMP $pick.Name
    Write-Host "   downloading $($pick.Name)..."
    Invoke-WebRequest $pick.Value.url -OutFile $msi -UseBasicParsing
    if ((Get-FileHash $msi -Algorithm SHA256).Hash -ne $pick.Value.sha256) { Remove-Item $msi; Need "$($pick.Name) download didn't match its SHA-256 - run this again" }
    Write-Host '   installing it (asks for admin)...'
    Start-Process msiexec.exe -ArgumentList "/i `"$msi`" /passive" -Verb RunAs -Wait
    Remove-Item $msi -ErrorAction SilentlyContinue
}
if (-not (Test-Path "$openssl\include\openssl")) { Need "OpenSSL (with headers) at $openssl" }
Ok 'OpenSSL'
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$vs = if (Test-Path $vswhere) { & $vswhere -latest -products * -version '[17.0,18.0)' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath } else { $null }
if (-not $vs) {
    Write-Host '   installing the VS 2022 C++ build tools (several GB; asks for admin)...'
    winget install -e --id Microsoft.VisualStudio.2022.BuildTools --accept-source-agreements --accept-package-agreements `
        --override '--wait --passive --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended'
    $vs = & $vswhere -latest -products * -version '[17.0,18.0)' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath
    if (-not $vs) { Need 'Visual Studio 2022 with the C++ workload (re-run this when the installer is done)' }
}
Ok "Visual Studio C++: $vs"
$bash = 'C:\Program Files\Git\bin\bash.exe'
if (-not (Test-Path $bash)) { Need "Git for Windows ($bash)" }
Ok 'git bash'

# ------------------------------------------------------------------ the synced folders
Step 'Synced folders (Syncthing - accept them from Mason on http://127.0.0.1:8384)'
$shared = "$me\BG3Shared"; $boost = "$me\BG3-boost"; $mysql = "$me\BG3-mysql"; $sounds = "$me\BG3-sounds"; $maps = "$me\BG3-mapdata"
foreach ($p in @(@($shared, 'kit\server-data\dbc'), @($boost, 'boost\version.hpp'), @($mysql, 'bin\mysqld.exe'), @($maps, 'mmaps'), @($sounds, 'wc3'))) {
    if (-not (Test-Path (Join-Path $p[0] $p[1]))) { Need "$($p[0]) (still syncing, or not accepted yet: check the Syncthing page)" }
    Ok $p[0]
}

# ------------------------------------------------------------------ local.json
Step 'local.json (this PC''s paths - not in git)'
$cfg = [ordered]@{ name = $Name; mysql_dir = $mysql; boost_root = $boost; openssl_root = $openssl; shared_dir = $shared
                   dbc_reference = "$shared\kit\server-data\dbc" }
# no BOM: Windows PowerShell 5.1's 'Set-Content -Encoding UTF8' writes one, and Python's json refused it
[IO.File]::WriteAllText("$root\local.json", ($cfg | ConvertTo-Json), (New-Object Text.UTF8Encoding $false))
python "$root\tools\hostenv.py"

# ------------------------------------------------------------------ the code
Step 'AzerothCore (upstream, untouched, at d5e818f) and mod-dnd'
if (-not (Test-Path "$root\azerothcore\.git")) {
    git clone --filter=blob:none https://github.com/azerothcore/azerothcore-wotlk.git "$root\azerothcore"
}
git -C "$root\azerothcore" checkout -q d5e818f
Ok "azerothcore $(git -C "$root\azerothcore" rev-parse --short HEAD)"
if (-not (Test-Path "$root\azerothcore\modules\mod-dnd\.git")) {
    git clone git@github.com:MasonDarcy/mod-dnd.git "$root\azerothcore\modules\mod-dnd"
}
git -C "$root\azerothcore\modules\mod-dnd" pull -q --ff-only
Ok "mod-dnd $(git -C "$root\azerothcore\modules\mod-dnd" rev-parse --short HEAD)"

# ------------------------------------------------------------------ data the tools rebuild from the client, shipped instead
Step 'Server map data, stock DBCs, sound packs, client'
New-Item -ItemType Directory -Force "$root\server\data", "$root\data", "$root\logs" | Out-Null
# BG3's own DBCs are a copy (the patched ones); the maps are the stock 3.3.5a extraction, linked from the synced folder
robocopy "$shared\kit\server-data\dbc" "$root\server\data\dbc" /E /NFL /NDL /NJH /NJS /NP | Out-Null
foreach ($d in 'Cameras', 'maps', 'mmaps', 'vmaps') {
    if (-not (Test-Path "$root\server\data\$d")) { New-Item -ItemType Junction -Path "$root\server\data\$d" -Target "$maps\$d" | Out-Null }
}
robocopy "$shared\kit\dbc.stock" "$root\data\dbc.stock" /E /NFL /NDL /NJH /NJS /NP | Out-Null
Ok 'server\data, data\dbc.stock'
if (-not (Test-Path "$root\sounds-src")) { New-Item -ItemType Junction -Path "$root\sounds-src" -Target $sounds | Out-Null }
Ok "sounds-src -> $sounds"
if (-not (Test-Path "$root\client\Wow.exe")) {
    if (-not $Client -or -not (Test-Path "$Client\Wow.exe")) { Need '-Client "<your WoW 3.3.5a folder>" (the folder with Wow.exe)' }
    New-Item -ItemType Junction -Path "$root\client" -Target $Client | Out-Null
}
Ok "client -> $((Get-Item "$root\client").Target)"

# ------------------------------------------------------------------ MySQL: this PC's own database server, port 3308
Step 'MySQL (port 3308, data in mysql-data\, its own password in db-password.txt)'
$data = "$root\mysql-data\data"
if (-not (Test-Path "$root\mysql-data\my.ini")) {
    New-Item -ItemType Directory -Force "$root\mysql-data" | Out-Null
    @"
[mysqld]
basedir=$($mysql -replace '\\','/')
datadir=$($data -replace '\\','/')
port=3308
bind-address=127.0.0.1
mysqlx=OFF
character-set-server=utf8mb4
max_allowed_packet=64M
[client]
port=3308
"@ | Set-Content "$root\mysql-data\my.ini" -Encoding ASCII
}
if (-not (Test-Path "$data\mysql")) {
    & "$mysql\bin\mysqld.exe" "--defaults-file=$root\mysql-data\my.ini" --initialize-insecure
    if ($LASTEXITCODE) { Need 'MySQL initialize failed (see mysql-data\data\*.err)' }
}
$listening = { [bool](Get-NetTCPConnection -State Listen -LocalPort 3308 -ErrorAction SilentlyContinue) }
if (-not (& $listening)) {
    Start-Process "$mysql\bin\mysqld.exe" -ArgumentList "--defaults-file=$root\mysql-data\my.ini" -WindowStyle Hidden
    for ($i = 0; $i -lt 30 -and -not (& $listening); $i++) { Start-Sleep 2 }
}
if (-not (Test-Path "$root\db-password.txt")) {
    $pw = -join ((48..57) + (65..90) + (97..122) | Get-Random -Count 24 | ForEach-Object { [char]$_ })
    $q = "CREATE USER IF NOT EXISTS 'acore'@'localhost' IDENTIFIED BY '$pw'; CREATE USER IF NOT EXISTS 'acore'@'127.0.0.1' IDENTIFIED BY '$pw'; " +
         "GRANT ALL PRIVILEGES ON ``bg3\_%``.* TO 'acore'@'localhost' WITH GRANT OPTION; GRANT ALL PRIVILEGES ON ``bg3\_%``.* TO 'acore'@'127.0.0.1' WITH GRANT OPTION; " +
         "GRANT PROCESS, RELOAD ON *.* TO 'acore'@'localhost', 'acore'@'127.0.0.1'; FLUSH PRIVILEGES;"
    & "$mysql\bin\mysql.exe" -uroot -P3308 -h 127.0.0.1 -e $q   # '-h 127.0.0.1' apart: Windows PowerShell 5.1 splits '-h127.0.0.1' at the dot
    if ($LASTEXITCODE) { Need 'creating the acore MySQL user failed' }
    "acore=$pw" | Set-Content "$root\db-password.txt" -Encoding ASCII
}
Ok 'MySQL up, acore user, db-password.txt'

# ------------------------------------------------------------------ build and first start
if (-not $SkipBuild) {
    Step 'Building the server (first time: 20-60 min)'
    & $bash -lc "cd '$($root -replace '\\','/')' && sh scripts/build.sh"
    if (-not (Test-Path "$root\server\worldserver.exe")) { Need 'a successful build - see logs\build.log' }
}
Ok 'server\worldserver.exe'
# Two DLLs the servers need beside them, which Mason's PC has from setting it up by hand (mightmoo's setup, 2026-12-01 -
# without either, worldserver and authserver die before writing a log):
#  - libmysql.dll: loaded at start; a new host has it only in the synced MySQL folder
#  - legacy.dll: OpenSSL 3's legacy provider; AzerothCore ASSERTs it is next to the exe (OpenSSLCrypto.cpp), exit 0xC0000420
foreach ($d in "$root\server", "$root\server-test") {
    if (-not (Test-Path $d)) { continue }
    if (-not (Test-Path "$d\libmysql.dll")) { Copy-Item "$mysql\lib\libmysql.dll" "$d\libmysql.dll" }
    if (-not (Test-Path "$d\legacy.dll")) {
        $legacy = Get-ChildItem "$openssl\bin\legacy.dll", "$openssl\lib\ossl-modules\legacy.dll" -ErrorAction SilentlyContinue | Select-Object -First 1
        if (-not $legacy) { Need "OpenSSL's legacy.dll (looked in $openssl\bin and lib\ossl-modules)" }
        Copy-Item $legacy.FullName "$d\legacy.dll"
    }
}
Ok 'libmysql.dll and legacy.dll beside the servers'

Step 'Configs, client patch, and the first start (creates and fills the databases: several minutes)'
python "$root\tools\make_configs.py"
python "$root\tools\make_patch.py"
$env:BG3_IGNORE_BATON = '1'     # an empty world of our own, just to create the databases; the real one comes by baton take
# AzerothCore asks "Do you want to create it? [yes / no]" for each missing database and waits on the console - in a
# minimised window nobody sees, so the first start hung (mightmoo's setup, 2026-12-01). This answers yes (DBUpdater.cpp).
$env:AC_DISABLE_INTERACTIVE = '1'
& "$root\scripts\start.ps1" -NoClient
Remove-Item Env:BG3_IGNORE_BATON
Remove-Item Env:AC_DISABLE_INTERACTIVE
python "$root\tools\hostctl.py" stop --force
Ok 'databases created'

Step 'Done'
Write-Host "This PC can build and host BG3-WoW. Next:"
Write-Host "  python tools\baton.py            who hosts now"
Write-Host "  python tools\baton.py take       host the shared world here (after the holder releases it)"
Write-Host "  python tools\baton.py release    hand it back when you're done"
Write-Host "Before you host the first time: scripts\open-firewall.ps1 (asks for admin) so the others can connect."
Write-Host "Make changes like Mason: README.md 'Change things', then sh scripts/build.sh and scripts\start.ps1 -Restart."
