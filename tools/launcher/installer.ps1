# BG3-WoW friends installer: makes a BG3-WoW client from a WoW 3.3.5a client the friend already has (copied, never
# changed), pulls the mod's files from the host's update server, sets the realmlist, adds shortcuts and opens the
# launcher. tools/publish_update.py fills in the address below and wraps this in "Install-BG3-WoW.cmd" (served by
# update_server.py at /Install-BG3-WoW.cmd). Windows PowerShell 5.1, stock Windows, ASCII only (the .cmd wrapper).
#   BG3_INSTALL_PREVIEW=<png>       draw the window with sample state to a PNG and exit (no network)
#   BG3_INSTALL_TEST=<src>|<dest>   no window: copy, download and set up, print what happened, exit (no shortcuts)
$ServerIp   = '__SERVER_IP__'
$UpdatePort = __UPDATE_PORT__
$AuthPort   = __AUTH_PORT__
$NetworkId  = '__ZT_NETWORK__'

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()

$BaseUrl     = "http://${ServerIp}:$UpdatePort"
$ZeroTierExe = 'C:\ProgramData\ZeroTier\One\zerotier-one_x64.exe'
$Preview     = $env:BG3_INSTALL_PREVIEW
$TestRun     = $env:BG3_INSTALL_TEST
$script:Ui   = -not $TestRun
$script:Cancel = $false

# What the copy leaves behind: the friend's own settings, caches and addons, and other servers' patches.
$SkipTop      = @('Cache', 'WTF', 'Logs', 'Screenshots', 'Errors', 'Launcher', '_other server')
$StockDataMpq = @('common.mpq', 'common-2.mpq', 'expansion.mpq', 'lichking.mpq', 'patch.mpq', 'patch-2.mpq', 'patch-3.mpq')

# ---------------------------------------------------------------- helpers

function Get-Sha256($path) {
    $sha = [Security.Cryptography.SHA256]::Create(); $fs = [IO.File]::OpenRead($path)
    try { return ([BitConverter]::ToString($sha.ComputeHash($fs)) -replace '-', '') }
    finally { $fs.Close(); $sha.Dispose() }
}

function Test-Port([int]$port) {
    $c = New-Object Net.Sockets.TcpClient
    try { return ($c.ConnectAsync($ServerIp, $port).Wait(1500) -and $c.Connected) }
    catch { return $false }
    finally { $c.Close() }
}

function Get-ZeroTierState {
    if (-not (Get-Service ZeroTierOneService -ErrorAction SilentlyContinue)) { return 'missing' }
    if (Get-NetAdapter -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "*$NetworkId*" }) { return 'joined' }
    return 'notjoined'
}

function Test-SafePath($rel) {
    return -not ([IO.Path]::IsPathRooted($rel) -or $rel -match '(^|[\\/])\.\.([\\/]|$)')
}

function Format-Size([double]$bytes) {
    if ($bytes -ge 1GB) { return '{0:N1} GB' -f ($bytes / 1GB) }
    return '{0:N0} MB' -f ($bytes / 1MB)
}

function Test-BG3Install($dir) { return (Test-Path -LiteralPath (Join-Path $dir 'Launcher\launcher.ps1')) }

# a usable 3.3.5a client: $null, or why not
function Test-WowClient($dir) {
    if (-not $dir -or -not (Test-Path -LiteralPath $dir -PathType Container)) { return 'Pick the folder that has Wow.exe in it.' }
    $exe = Join-Path $dir 'Wow.exe'
    if (-not (Test-Path -LiteralPath $exe)) { return 'There is no Wow.exe in that folder.' }
    if (-not (Test-Path -LiteralPath (Join-Path $dir 'Data\lichking.mpq'))) { return 'That WoW has no Data\lichking.MPQ - it needs to be Wrath of the Lich King (3.3.5a).' }
    $v = (Get-Item -LiteralPath $exe).VersionInfo
    if ($v.FileMajorPart -and ("$($v.FileMajorPart).$($v.FileMinorPart).$($v.FileBuildPart)" -ne '3.3.5')) {
        return "That Wow.exe is version $($v.FileMajorPart).$($v.FileMinorPart).$($v.FileBuildPart) - it has to be 3.3.5a."
    }
    return $null
}

# WoW 3.3.5a folders in the usual places (two levels down from each drive, Games folders, Desktop/Downloads/Documents)
function Find-WowClients {
    $roots = New-Object Collections.Generic.List[string]
    foreach ($d in [IO.DriveInfo]::GetDrives()) {
        if ($d.DriveType -ne 'Fixed' -or -not $d.IsReady) { continue }
        $roots.Add($d.RootDirectory.FullName)
        foreach ($sub in @('Games', 'Program Files', 'Program Files (x86)')) { $roots.Add((Join-Path $d.RootDirectory.FullName $sub)) }
    }
    foreach ($k in @('Desktop', 'MyDocuments')) { $roots.Add([Environment]::GetFolderPath($k)) }
    $roots.Add((Join-Path $env:USERPROFILE 'Downloads'))
    $found = New-Object Collections.Generic.List[string]
    foreach ($r in $roots) {
        if (-not (Test-Path -LiteralPath $r)) { continue }
        $dirs = @(Get-Item -LiteralPath $r) + @(Get-ChildItem -LiteralPath $r -Directory -ErrorAction SilentlyContinue)
        $dirs += @($dirs | Select-Object -Skip 1 | ForEach-Object { Get-ChildItem -LiteralPath $_.FullName -Directory -ErrorAction SilentlyContinue })
        foreach ($dir in $dirs) {
            if ($dir.FullName -match '\\(Windows|\$Recycle\.Bin|ProgramData)(\\|$)') { continue }
            if ((Test-BG3Install $dir.FullName) -or (Test-WowClient $dir.FullName)) { continue }
            if (-not $found.Contains($dir.FullName)) { $found.Add($dir.FullName) }
        }
    }
    return @($found)
}

# what gets copied: (relative path, size) for every file the BG3 client needs from the friend's client
function Get-CopyList($src) {
    $src = (Get-Item -LiteralPath $src).FullName.TrimEnd('\')
    $list = New-Object Collections.Generic.List[object]
    foreach ($f in Get-ChildItem -LiteralPath $src -Recurse -File -Force -ErrorAction SilentlyContinue) {
        $rel = $f.FullName.Substring($src.Length + 1)
        $parts = $rel -split '\\'
        if ($parts.Count -gt 1 -and $SkipTop -contains $parts[0]) { continue }
        # Interface: only the stock Blizzard_* signature folders - other addons and loose files are another server's
        if ($parts[0] -eq 'Interface' -and -not ($parts.Count -gt 3 -and $parts[1] -eq 'AddOns' -and $parts[2] -like 'Blizzard_*')) { continue }
        if ($parts.Count -eq 1 -and $f.Name -match '\.(cmd|bat|log)$') { continue }   # (another launcher's scripts)
        if ($parts[0] -eq 'Data') {
            $name = $f.Name.ToLower()
            if ($parts.Count -eq 2 -and $name -like '*.mpq' -and $StockDataMpq -notcontains $name) { continue }
            # a locale folder's stock patches are patch-xxXX, -2 and -3; anything past that is another server's
            if ($parts.Count -eq 3 -and $name -match '^patch-[a-z]{4}-(.+)\.mpq$' -and @('2', '3') -notcontains $Matches[1]) { continue }
            if ($name -like '*.pending' -or $name -like '*.download' -or $name -eq 'realmlist.wtf') { continue }   # (ours is written after)
        }
        $list.Add([pscustomobject]@{ Rel = $rel; Size = [long]$f.Length; Time = $f.LastWriteTimeUtc })
    }
    return $list
}

function Copy-Client($src, $dst, $list, [scriptblock]$onProgress) {
    $total = [long](($list | Measure-Object Size -Sum).Sum); $done = [long]0; $copied = 0
    $buf = New-Object byte[] (4MB)
    foreach ($f in $list) {
        if ($script:Cancel) { throw 'Install cancelled.' }
        $from = Join-Path $src $f.Rel; $to = Join-Path $dst $f.Rel
        $have = Get-Item -LiteralPath $to -ErrorAction SilentlyContinue
        if ($have -and $have.Length -eq $f.Size -and $have.LastWriteTimeUtc -eq $f.Time) { $done += $f.Size; continue }   # (a re-run carries on)
        New-Item -ItemType Directory -Force (Split-Path $to) | Out-Null
        $in = [IO.File]::OpenRead($from); $out = [IO.File]::Create("$to.copying")
        try {
            while (($n = $in.Read($buf, 0, $buf.Length)) -gt 0) {
                if ($script:Cancel) { throw 'Install cancelled.' }
                $out.Write($buf, 0, $n); $done += $n
                & $onProgress $done $total $f.Rel
            }
        } finally { $out.Close(); $in.Close() }
        Move-Item -LiteralPath "$to.copying" -Destination $to -Force
        [IO.File]::SetLastWriteTimeUtc($to, $f.Time)
        $copied++
    }
    return $copied
}

function Get-Manifest { return (Invoke-RestMethod "$BaseUrl/manifest.json" -TimeoutSec 10) }

function Save-Remote($f, $dst, [long]$doneBefore, [long]$total, [scriptblock]$onProgress) {
    $rel  = $f.path -replace '/', '\'
    $dest = Join-Path $dst $rel
    if ((Test-Path -LiteralPath $dest) -and (Get-Sha256 $dest) -eq $f.sha256) { return $false }
    $tmp  = "$dest.download"
    $url  = "$BaseUrl/files/" + ((($f.path -split '/') | ForEach-Object { [Uri]::EscapeDataString($_) }) -join '/')
    New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
    $resp = [Net.WebRequest]::Create($url).GetResponse()
    $in = $resp.GetResponseStream(); $out = [IO.File]::Create($tmp)
    try {
        $buf = New-Object byte[] 262144; $done = 0
        while (($n = $in.Read($buf, 0, $buf.Length)) -gt 0) {
            if ($script:Cancel) { throw 'Install cancelled.' }
            $out.Write($buf, 0, $n); $done += $n
            & $onProgress ($doneBefore + $done) $total $f.path
        }
    } finally { $out.Close(); $in.Close(); $resp.Close() }
    if ((Get-Sha256 $tmp) -ne $f.sha256) { Remove-Item -LiteralPath $tmp -Force; throw "The download of $rel was corrupted - try again." }
    Move-Item -LiteralPath $tmp -Destination $dest -Force
    return $true
}

function Install-ModFiles($dst, $manifest, [scriptblock]$onProgress) {
    $files = @($manifest.files | Where-Object { Test-SafePath ($_.path -replace '/', '\') })
    $total = [long](($files | Measure-Object size -Sum).Sum); $done = [long]0; $got = 0
    foreach ($f in $files) {
        if (Save-Remote $f $dst $done $total $onProgress) { $got++ }
        $done += [long]$f.size
    }
    return $got
}

function Set-ClientConfig($dst) {
    $lists = @(Get-ChildItem (Join-Path $dst 'Data') -Recurse -Filter realmlist.wtf -ErrorAction SilentlyContinue)
    if (-not $lists) { $lists = @(New-Item -Force (Join-Path $dst 'Data\enUS\realmlist.wtf')) }
    foreach ($f in $lists) { Set-Content $f.FullName "set realmlist ${ServerIp}:$AuthPort" -Encoding ASCII }
    $cfg = Join-Path $dst 'WTF\Config.wtf'                 # windowed-maximized: fullscreen goes black on alt-tab
    New-Item -ItemType Directory -Force (Split-Path $cfg) | Out-Null
    $lines = @(if (Test-Path $cfg) { Get-Content $cfg | Where-Object { $_ -notmatch '^SET realmList ' } })
    if (-not ($lines -match '^SET gxWindow '))   { $lines += 'SET gxWindow "1"' }
    if (-not ($lines -match '^SET gxMaximize ')) { $lines += 'SET gxMaximize "1"' }
    Set-Content $cfg (@($lines) + "SET realmList `"${ServerIp}:$AuthPort`"") -Encoding ASCII
}

function New-Shortcuts($dst) {
    $sh = New-Object -ComObject WScript.Shell
    $menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'BG3-WoW.lnk'
    foreach ($lnk in @((Join-Path ([Environment]::GetFolderPath('Desktop')) 'BG3-WoW.lnk'), $menu)) {
        $s = $sh.CreateShortcut($lnk)
        $s.TargetPath = Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
        $s.Arguments = "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$(Join-Path $dst 'Launcher\launcher.ps1')`""
        $s.WorkingDirectory = $dst; $s.WindowStyle = 7
        $s.IconLocation = "$(Join-Path $dst 'Wow.exe'),0"
        $s.Description = 'BG3-WoW launcher'
        $s.Save()
    }
}

function Start-Launcher($dst) {
    Start-Process powershell -WindowStyle Hidden -WorkingDirectory $dst -ArgumentList '-NoProfile', '-ExecutionPolicy', 'Bypass',
        '-WindowStyle', 'Hidden', '-File', "`"$(Join-Path $dst 'Launcher\launcher.ps1')`""
}

# the whole install: copy, download, configure. $say(text, color) and $bar(0..1000) report progress.
function Invoke-Install($src, $dst, [scriptblock]$say, [scriptblock]$bar, [switch]$NoShortcuts) {
    $say.Invoke('Reaching the host...', 'dim')
    $manifest = Get-Manifest
    $say.Invoke('Working out what to copy...', 'dim')
    $list = Get-CopyList $src
    $need = [long](($list | Measure-Object Size -Sum).Sum)
    New-Item -ItemType Directory -Force $dst | Out-Null
    $free = (New-Object IO.DriveInfo ([IO.Path]::GetPathRoot((Get-Item -LiteralPath $dst).FullName))).AvailableFreeSpace
    $have = [long]((Get-ChildItem -LiteralPath $dst -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum)
    if ($need - $have + 200MB -gt $free) { throw "Not enough space: the copy needs about $(Format-Size ($need - $have)) and that drive has $(Format-Size $free) free." }
    $script:LastTick = [DateTime]::MinValue
    $copied = Copy-Client $src $dst $list {
        param($done, $total, $rel)
        if (([DateTime]::Now - $script:LastTick).TotalMilliseconds -lt 150) { return }
        $script:LastTick = [DateTime]::Now
        $bar.Invoke([int](850 * $done / [math]::Max(1, $total)))
        $say.Invoke("Copying your WoW: $(Format-Size $done) of $(Format-Size $total)", 'warn')
    }
    $got = Install-ModFiles $dst $manifest {
        param($done, $total, $path)
        if (([DateTime]::Now - $script:LastTick).TotalMilliseconds -lt 150) { return }
        $script:LastTick = [DateTime]::Now
        $bar.Invoke(850 + [int](140 * $done / [math]::Max(1, $total)))
        $say.Invoke("Downloading BG3-WoW (version $($manifest.version)): $path", 'warn')
    }
    Set-ClientConfig $dst
    if (-not $NoShortcuts) { New-Shortcuts $dst }
    $bar.Invoke(1000)
    return [pscustomobject]@{ Copied = $copied; Files = $list.Count; Downloaded = $got; Version = $manifest.version; Bytes = $need }
}

# ---------------------------------------------------------------- test mode (no window)

if ($TestRun) {
    $src, $dst = $TestRun -split '\|', 2
    $why = Test-WowClient $src
    if ($why) { Write-Output "NOT A CLIENT: $why"; return }
    $r = Invoke-Install $src $dst { param($t, $c) } { param($v) } -NoShortcuts
    Write-Output ("INSTALLED: copied {0} of {1} files ({2}), downloaded {3} mod files, version {4}" -f $r.Copied, $r.Files, (Format-Size $r.Bytes), $r.Downloaded, $r.Version)
    return
}

# ---------------------------------------------------------------- UI

function C($r, $g, $b) { return [Drawing.Color]::FromArgb($r, $g, $b) }
$stone   = C 14 11 9;    $stoneHi = C 38 28 20;   $ember = C 92 24 12
$gold    = C 214 172 92; $goldDim = C 140 108 58; $text  = C 222 210 190; $dim = C 150 136 116
$good    = C 112 210 98; $bad     = C 222 72 56;  $warn  = C 236 178 64
$crimson = C 128 22 18;  $crimsonHi = C 170 36 26
$Colors  = @{ good = $good; bad = $bad; warn = $warn; dim = $dim; text = $text }

$W = 640; $H = 470; $Banner = 112
$form = New-Object Windows.Forms.Form -Property @{
    Text = 'BG3-WoW Installer'; ClientSize = "$W,$H"; StartPosition = 'CenterScreen'
    FormBorderStyle = 'None'; BackColor = $stone; ForeColor = $text
    Font = New-Object Drawing.Font('Georgia', 10)
}
try { $form.GetType().GetProperty('DoubleBuffered', [Reflection.BindingFlags]'NonPublic,Instance').SetValue($form, $true, $null) } catch { }

$form.Add_Paint({
    param($s, $e)
    try {
        $g = $e.Graphics
        $g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAliasGridFit'
        $all = New-Object Drawing.Rectangle 0, 0, $W, $H
        $bgBrush = New-Object Drawing.Drawing2D.LinearGradientBrush($all, $stoneHi, $stone, 90)
        $g.FillRectangle($bgBrush, $all); $bgBrush.Dispose()
        $band = New-Object Drawing.Rectangle 0, 0, $W, $Banner
        $bandBrush = New-Object Drawing.Drawing2D.LinearGradientBrush($band, (C 8 5 4), $ember, 90)
        $g.FillRectangle($bandBrush, $band); $bandBrush.Dispose()
        $rng = New-Object Random 7
        for ($i = 0; $i -lt 70; $i++) {
            $x = $rng.Next(0, $W); $y = $rng.Next(30, $Banner); $r = $rng.Next(1, 3)
            $a = [int](40 + 160 * ($y / $Banner))
            $em = New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb($a, 255, $rng.Next(90, 170), 40))
            $g.FillEllipse($em, $x, $y, $r, $r); $em.Dispose()
        }
        $font = New-Object Drawing.Font('Palatino Linotype', 26, [Drawing.FontStyle]::Bold)
        $fmt = New-Object Drawing.StringFormat; $fmt.Alignment = 'Center'
        $path = New-Object Drawing.Drawing2D.GraphicsPath
        $path.AddString('BG3 WOW', $font.FontFamily, [int]$font.Style, 34, (New-Object Drawing.Rectangle 0, 22, $W, 50), $fmt)
        $shadow = $path.Clone(); $m = New-Object Drawing.Drawing2D.Matrix; $m.Translate(2, 3); $shadow.Transform($m)
        $g.FillPath((New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(200, 0, 0, 0))), $shadow)
        $goldBrush = New-Object Drawing.Drawing2D.LinearGradientBrush((New-Object Drawing.Rectangle 0, 24, $W, 40), (C 255 236 170), (C 168 104 30), 90)
        $g.FillPath($goldBrush, $path)
        $g.DrawPath((New-Object Drawing.Pen ((C 60 30 10), 1.2)), $path)
        $goldBrush.Dispose(); $path.Dispose(); $shadow.Dispose()
        $sub = New-Object Drawing.Font('Georgia', 9.5, [Drawing.FontStyle]::Italic)
        $g.DrawString('-  installer  -', $sub, (New-Object Drawing.SolidBrush $goldDim), (New-Object Drawing.RectangleF 0, 76, $W, 20), $fmt)
        $line = New-Object Drawing.Pen ($goldDim, 1)
        $g.DrawLine($line, 18, $Banner, $W - 18, $Banner)
        $g.DrawRectangle((New-Object Drawing.Pen ($goldDim, 1)), 0, 0, $W - 1, $H - 1)
        $g.DrawRectangle((New-Object Drawing.Pen ((C 60 44 26), 1)), 3, 3, $W - 7, $H - 7)
    } catch { }
})

$script:Drag = $null
$form.Add_MouseDown({ param($s, $e) if ($e.Button -eq 'Left') { $script:Drag = $e.Location } })
$form.Add_MouseMove({ param($s, $e) if ($script:Drag) { $form.Location = New-Object Drawing.Point ($form.Left + $e.X - $script:Drag.X), ($form.Top + $e.Y - $script:Drag.Y) } })
$form.Add_MouseUp({ $script:Drag = $null })

function New-Label($t, $x, $y, $w, $h, $font, $color) {
    $l = New-Object Windows.Forms.Label -Property @{
        Text = $t; Location = "$x,$y"; Size = "$w,$h"; ForeColor = $color; BackColor = [Drawing.Color]::Transparent; Font = $font
    }
    $form.Controls.Add($l); return $l
}
function New-Button($t, $x, $y, $w, $h, $back, $hover, $fontSize) {
    $b = New-Object Windows.Forms.Button -Property @{
        Text = $t; Location = "$x,$y"; Size = "$w,$h"; FlatStyle = 'Flat'; BackColor = $back; ForeColor = $gold; Cursor = 'Hand'
        UseMnemonic = $false; Font = New-Object Drawing.Font('Palatino Linotype', $fontSize, [Drawing.FontStyle]::Bold)
    }
    $b.FlatAppearance.BorderColor = $goldDim; $b.FlatAppearance.BorderSize = 1
    $b.FlatAppearance.MouseOverBackColor = $hover; $b.FlatAppearance.MouseDownBackColor = $back
    $b.Add_EnabledChanged({ $this.ForeColor = $(if ($this.Enabled) { $gold } else { $dim }) })
    $form.Controls.Add($b); return $b
}
function New-PathBox($y) {
    $box = New-Object Windows.Forms.TextBox -Property @{
        Location = "150,$y"; Size = '360,24'; BackColor = C 22 17 13; ForeColor = $text; BorderStyle = 'FixedSingle'
        Font = New-Object Drawing.Font('Segoe UI', 9.5)
    }
    $form.Controls.Add($box); return $box
}

$fClose = New-Object Drawing.Font('Segoe UI Symbol', 11)
$btnClose = New-Label ([string][char]0x2715) ($W - 34) 8 26 24 $fClose $goldDim
$btnClose.TextAlign = 'MiddleCenter'; $btnClose.Cursor = 'Hand'
$btnClose.Add_MouseEnter({ $this.ForeColor = $gold }); $btnClose.Add_MouseLeave({ $this.ForeColor = $goldDim })
$btnClose.Add_Click({ $form.Close() })

$fLabel = New-Object Drawing.Font('Palatino Linotype', 10.5, [Drawing.FontStyle]::Bold)
$fGem   = New-Object Drawing.Font('Segoe UI Symbol', 11)
$fSmall = New-Object Drawing.Font('Georgia', 8.5, [Drawing.FontStyle]::Italic)

# 1 network, 2 your WoW, 3 where to put BG3-WoW
$gemNet = New-Label ([string][char]0x25C6) 26 126 22 24 $fGem $dim
[void](New-Label 'NETWORK' 50 128 100 22 $fLabel $gold)
$lblNet = New-Label 'Checking...' 150 128 460 22 $form.Font $dim

[void](New-Label 'YOUR WOW' 50 172 100 22 $fLabel $gold)
$boxSrc = New-PathBox 170
$btnSrc = New-Button 'Browse' 518 169 92 26 (C 44 34 26) (C 64 50 36) 9.5
$lblSrc = New-Label 'Your World of Warcraft 3.3.5a folder (the one with Wow.exe). It is copied, never changed.' 150 197 470 34 $fSmall $dim

[void](New-Label 'INSTALL TO' 50 238 100 22 $fLabel $gold)
$boxDst = New-PathBox 236
$btnDst = New-Button 'Browse' 518 235 92 26 (C 44 34 26) (C 64 50 36) 9.5
$lblDst = New-Label 'A new folder for BG3-WoW.' 150 263 470 34 $fSmall $dim

$lblStatus = New-Label '' 26 318 588 44 $form.Font $text
$lblHelp = New-Label 'No WoW 3.3.5a on this PC? Ask the host for the full BG3-WoW folder instead.' 26 446 588 18 $fSmall $dim

$script:Progress = 0
$bar = New-Object Windows.Forms.Panel -Property @{ Location = '24,370'; Size = "$($W - 48),12"; BackColor = C 20 14 10 }
$bar.Add_Paint({
    param($s, $e)
    try {
        $g = $e.Graphics; $w = [int](($s.Width - 2) * $script:Progress / 1000)
        if ($w -gt 0) {
            $fill = New-Object Drawing.Drawing2D.LinearGradientBrush((New-Object Drawing.Rectangle 1, 1, $s.Width, ($s.Height - 2)), (C 150 20 10), (C 255 140 40), 0)
            $g.FillRectangle($fill, 1, 1, $w, $s.Height - 2); $fill.Dispose()
        }
        $g.DrawRectangle((New-Object Drawing.Pen $goldDim), 0, 0, $s.Width - 1, $s.Height - 1)
    } catch { }
})
$form.Controls.Add($bar)

$btnFix     = New-Button 'Check again' 24 392 170 46 (C 44 34 26) (C 64 50 36) 10.5
$btnInstall = New-Button 'INSTALL' ($W - 24 - 200) 392 200 46 $crimson $crimsonHi 13
$btnInstall.Enabled = $false

function Set-Progress([int]$value) { $script:Progress = [math]::Max(0, [math]::Min(1000, $value)); $bar.Invalidate(); $bar.Update() }
function Set-Text($label, $t, $color) {
    $label.Text = $t; $label.ForeColor = $(if ($Colors.ContainsKey("$color")) { $Colors["$color"] } else { $color })
    [Windows.Forms.Application]::DoEvents()
}

# ---------------------------------------------------------------- logic

$script:NetOk = $false; $script:NetState = $null; $script:Done = $null; $script:Busy = $false

function Update-Net {
    $script:NetState = Get-ZeroTierState
    $script:NetOk = $false
    switch ($script:NetState) {
        'missing'   { Set-Text $lblNet 'ZeroTier is not installed - click "Get ZeroTier"' $bad; $btnFix.Text = 'Get ZeroTier' }
        'notjoined' { Set-Text $lblNet 'Not on the host''s network yet - click "Join network"' $warn; $btnFix.Text = 'Join network' }
        default {
            $btnFix.Text = 'Check again'
            if (Test-Port $UpdatePort) { $script:NetOk = $true; Set-Text $lblNet "Connected - found the host's PC" $good }
            else { Set-Text $lblNet "On ZeroTier, but the host's PC isn't answering (off, or not approved yet)" $warn }
        }
    }
    $gemNet.ForeColor = $lblNet.ForeColor
}

# the INSTALL button only when everything checks out; the hints under the boxes say what's wrong
function Update-Ready {
    if ($script:Busy -or $script:Done) { return }
    $src = $boxSrc.Text.Trim(); $dst = $boxDst.Text.Trim()
    $whySrc = Test-WowClient $src
    if ($src -and (Test-BG3Install $src)) { $whySrc = 'That is already a BG3-WoW folder - pick your ordinary WoW 3.3.5a instead.' }
    Set-Text $lblSrc $(if ($whySrc) { $whySrc } else { 'Found WoW 3.3.5a. It is copied, never changed.' }) $(if ($whySrc -and $src) { $bad } elseif ($whySrc) { $dim } else { $good })
    $whyDst = $null
    if (-not $dst) { $whyDst = 'Pick where BG3-WoW should go.' }
    elseif (-not [IO.Path]::IsPathRooted($dst)) { $whyDst = 'Use a full path, like C:\Games\BG3-WoW.' }
    elseif ($src -and ($dst.TrimEnd('\') -ieq $src.TrimEnd('\') -or $dst.StartsWith($src.TrimEnd('\') + '\', 'OrdinalIgnoreCase'))) { $whyDst = 'Pick a folder outside your WoW folder - your WoW stays as it is.' }
    elseif ((Test-Path -LiteralPath $dst) -and -not (Test-BG3Install $dst) -and @(Get-ChildItem -LiteralPath $dst -Force -ErrorAction SilentlyContinue).Count) { $whyDst = 'That folder already has things in it - pick a new or empty one.' }
    $dstNote = $(if ($whyDst) { $whyDst } elseif (Test-BG3Install $dst) { 'BG3-WoW is already here: installing again repairs it and carries on where it stopped.' } else { 'A new folder for BG3-WoW.' })
    Set-Text $lblDst $dstNote $(if ($whyDst) { $bad } else { $dim })
    $btnInstall.Enabled = $script:NetOk -and -not $whySrc -and -not $whyDst
    if (-not $script:NetOk) { Set-Text $lblStatus 'Get connected to the host first (the NETWORK line above).' $dim }
    elseif ($btnInstall.Enabled) { Set-Text $lblStatus 'Ready. This copies your WoW (about 17 GB, a few minutes) and downloads the mod.' $text }
    else { Set-Text $lblStatus '' $text }
}

function Pick-Folder($box, $what) {
    $dlg = New-Object Windows.Forms.FolderBrowserDialog -Property @{ Description = $what; ShowNewFolderButton = $true }
    if ($box.Text -and (Test-Path -LiteralPath $box.Text)) { $dlg.SelectedPath = $box.Text }
    if ($dlg.ShowDialog($form) -eq 'OK') { $box.Text = $dlg.SelectedPath }
}

function Suggest-Destination($src) {
    $base = $(if ($src -and (Test-Path -LiteralPath $src)) { Split-Path $src -Parent } else { 'C:\Games' })
    $cand = Join-Path $base 'BG3-WoW'; $n = 2
    while ((Test-Path -LiteralPath $cand) -and -not (Test-BG3Install $cand) -and @(Get-ChildItem -LiteralPath $cand -Force -ErrorAction SilentlyContinue).Count) {
        $cand = Join-Path $base "BG3-WoW $n"; $n++
    }
    return $cand
}

$btnSrc.Add_Click({
    Pick-Folder $boxSrc 'Pick your World of Warcraft 3.3.5a folder (the one with Wow.exe in it).'
    if (-not $boxDst.Modified) { $boxDst.Text = Suggest-Destination $boxSrc.Text.Trim() }
})
$btnDst.Add_Click({ Pick-Folder $boxDst 'Pick (or make) a folder for BG3-WoW.'; $boxDst.Modified = $true })
$boxSrc.Add_TextChanged({ Update-Ready })
$boxDst.Add_TextChanged({ Update-Ready })
$boxSrc.Add_Leave({ if (-not $boxDst.Modified -and -not (Test-WowClient $boxSrc.Text.Trim())) { $boxDst.Text = Suggest-Destination $boxSrc.Text.Trim() } })

$btnFix.Add_Click({
    switch ($script:NetState) {
        'missing' { Start-Process 'https://www.zerotier.com/download/' }
        'notjoined' {
            try {
                Start-Process $ZeroTierExe -ArgumentList '-q', 'join', $NetworkId -Verb RunAs -Wait -WindowStyle Hidden
                [Windows.Forms.MessageBox]::Show("Join request sent!`n`nTell the host to approve you in ZeroTier, then click 'Check again'.", 'ZeroTier') | Out-Null
            } catch { }
        }
    }
    Update-Net; Update-Ready
})

$btnInstall.Add_Click({
    if ($script:Done) { Start-Launcher $script:Done; $form.Close(); return }
    $src = $boxSrc.Text.Trim(); $dst = $boxDst.Text.Trim()
    $script:Busy = $true
    foreach ($c in @($btnInstall, $btnFix, $btnSrc, $btnDst)) { $c.Enabled = $false }
    $boxSrc.ReadOnly = $true; $boxDst.ReadOnly = $true
    try {
        $r = Invoke-Install $src $dst { param($t, $c) Set-Text $lblStatus $t $c } { param($v) Set-Progress $v }
        $script:Done = $dst
        Set-Text $lblStatus "Installed! A BG3-WoW shortcut is on your desktop. Click PLAY to open the launcher - log in with the account the host gave you." $good
        $btnInstall.Text = 'PLAY'; $btnInstall.Enabled = $true
    } catch {
        Set-Text $lblStatus "Stopped: $($_.Exception.Message) Click INSTALL to try again - it carries on where it stopped." $bad
        $script:Cancel = $false
        foreach ($c in @($btnFix, $btnSrc, $btnDst)) { $c.Enabled = $true }
        $boxSrc.ReadOnly = $false; $boxDst.ReadOnly = $false
        $script:Busy = $false; Update-Ready
    } finally { $script:Busy = $false }
})

$form.Add_FormClosing({
    param($s, $e)
    if ($script:Busy) {
        $a = [Windows.Forms.MessageBox]::Show('Stop installing? You can run the installer again later and it carries on.', 'BG3-WoW', 'YesNo', 'Question')
        if ($a -ne 'Yes') { $e.Cancel = $true; return }
        $script:Cancel = $true
    }
})

if ($Preview) {
    $form.StartPosition = 'Manual'; $form.Location = New-Object Drawing.Point -3000, -3000
    $form.Show()
    $script:Busy = $true                       # (the sample paths aren't real here: don't check them)
    Set-Text $lblNet "Connected - found the host's PC" $good; $gemNet.ForeColor = $good
    $boxSrc.Text = 'C:\Games\World of Warcraft 3.3.5a'; Set-Text $lblSrc 'Found WoW 3.3.5a. It is copied, never changed.' $good
    $boxDst.Text = 'C:\Games\BG3-WoW'; Set-Text $lblDst 'A new folder for BG3-WoW.' $dim
    Set-Text $lblStatus 'Copying your WoW: 9.4 GB of 16.8 GB' $warn
    Set-Progress 470; $btnInstall.Enabled = $false; $btnFix.Enabled = $false
    [Windows.Forms.Application]::DoEvents()
    $bmp = New-Object Drawing.Bitmap $W, $H
    $form.DrawToBitmap($bmp, (New-Object Drawing.Rectangle 0, 0, $W, $H))
    $bmp.Save($Preview, [Drawing.Imaging.ImageFormat]::Png)
    $script:Busy = $false                      # (or closing asks "Stop installing?")
    $form.Close(); return
}

$form.Add_Shown({
    $form.Activate()
    Update-Net
    Set-Text $lblStatus 'Looking for World of Warcraft 3.3.5a on this PC...' $dim
    $found = @(Find-WowClients)
    if ($found.Count) { $boxSrc.Text = $found[0]; $boxDst.Text = Suggest-Destination $found[0] }
    else { $boxDst.Text = Suggest-Destination $null }
    if ($found.Count -gt 1) { $lblHelp.Text = "Found $($found.Count) WoW folders - using the first; Browse to pick another." }
    Update-Ready
})
[void]$form.ShowDialog()
