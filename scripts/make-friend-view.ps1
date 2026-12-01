# A friend's-eye install of the game on this PC: C:\dev\bg3-wow-friend-view, made from the friend bundle
# (tools/make_friend_bundle.py -> C:\dev\bg3-wow-friend\BG3-WoW), with a desktop shortcut that opens it through the
# friends' launcher - the same window, update check and PLAY button they get.
# The big read-only game files are hard links into the bundle (no extra disk); everything the launcher or the game writes
# to (the launcher itself, the addons, the realmlist, the shortcut scripts) is a real copy, so playing here never
# changes the bundle you hand to friends - and your settings (WTF) stay out of it.
#   powershell -ExecutionPolicy Bypass -File scripts/make-friend-view.ps1           make it (or bring it up to date)
param([string]$Bundle = 'C:\dev\bg3-wow-friend\BG3-WoW', [string]$Dest = 'C:\dev\bg3-wow-friend-view')

$ErrorActionPreference = 'Stop'
if (-not (Test-Path (Join-Path $Bundle 'Wow.exe'))) { throw "No friend bundle at $Bundle - run python tools/make_friend_bundle.py first" }

# what gets copied for real (written to by the launcher or the game); the rest is hard-linked
$CopyDirs  = @('Launcher', 'Interface')
$CopyFiles = @('realmlist.wtf', 'Play BG3.cmd', 'FRIEND-README.txt')
$SkipDirs  = @('Cache', 'WTF', 'Logs', 'Screenshots', 'Errors')

New-Item -ItemType Directory -Force $Dest | Out-Null
$linked = 0; $copied = 0
Get-ChildItem -LiteralPath $Bundle -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Substring($Bundle.Length).TrimStart('\')
    $top = $rel.Split('\')[0]
    if ($SkipDirs -contains $top) { return }
    $to = Join-Path $Dest $rel
    New-Item -ItemType Directory -Force (Split-Path $to -Parent) | Out-Null
    $copy = ($CopyDirs -contains $top) -or ($CopyFiles -contains $_.Name)
    if (Test-Path -LiteralPath $to) {
        if ($copy) { return }                 # (the launcher keeps its own copies up to date from here on)
        Remove-Item -LiteralPath $to -Force   # (a linked file the bundle has since replaced: link the new one)
    }
    if ($copy) { Copy-Item -LiteralPath $_.FullName $to; $script:copied++ }
    else { New-Item -ItemType HardLink -Path $to -Target $_.FullName | Out-Null; $script:linked++ }
}

# the desktop shortcut: the friends' launcher, as "Play BG3.cmd" starts it
$desktop = [Environment]::GetFolderPath('Desktop')
$lnk = Join-Path $desktop 'BG3-WoW (friend launcher).lnk'
$sh = New-Object -ComObject WScript.Shell
$s = $sh.CreateShortcut($lnk)
$s.TargetPath = 'powershell.exe'
$s.Arguments = "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$Dest\Launcher\launcher.ps1`""
$s.WorkingDirectory = $Dest
$s.IconLocation = "$Dest\Wow.exe,0"
$s.Description = 'BG3-WoW through the friends launcher (what your friends see)'
$s.Save()
Write-Host "friend view: $Dest ($linked files linked, $copied copied); shortcut: $lnk"
