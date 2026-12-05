# BG3-WoW friends launcher: finds the host's PC on the home network, pulls client updates from it (the patch, the DnD
# addon, this launcher), launches WoW, then keeps watching for updates from the tray while you play.
# Written for Windows PowerShell 5.1 so it runs on a stock Windows install. Source: tools/launcher/launcher.ps1 in the
# bg3-wow repo (adapted from the WotLK project's launcher); tools/publish_update.py fills in the address below.
$ServerIp   = '__SERVER_IP__'
$UpdatePort = __UPDATE_PORT__
$AuthPort   = __AUTH_PORT__
$WorldPort  = __WORLD_PORT__
$NetworkId  = '__ZT_NETWORK__'
# ONE world, passed between the crew's PCs (tools/baton.py): the host is whoever holds the baton in the synced BG3Shared
# folder, so follow it rather than the address this launcher was published with. No BG3Shared (a friend on ZeroTier
# but not on the crew's Syncthing - Crewdoyle, 2026-12-02): ask the crew's PCs, whose update servers serve their copy
# of the baton at /baton.json. Nobody answers: the published address, as before. Updates then come from the host too
# (files are matched by SHA-256, so it doesn't matter whose PC published them).
$BatonFile = Join-Path $env:USERPROFILE 'BG3Shared\host\baton.json'
if (Test-Path $BatonFile) {
    try { $baton = Get-Content $BatonFile -Raw | ConvertFrom-Json; if ($baton.address) { $ServerIp = $baton.address } } catch { }
} else {
    foreach ($ip in (@($ServerIp, '10.62.26.7', '10.62.26.6', '10.62.26.46') | Select-Object -Unique)) {   # Mason, mightmoo, yuri
        try {
            $baton = Invoke-RestMethod "http://${ip}:$UpdatePort/baton.json" -TimeoutSec 2
            if ($baton.address) { $ServerIp = $baton.address }
            break       # an answer - even "nobody hosting" - ends it: every crew PC has the same synced baton
        } catch { }
    }
}

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()

$LauncherDir = $PSScriptRoot
$ClientDir   = Split-Path $LauncherDir -Parent
$StateFile   = Join-Path $LauncherDir 'state.json'
$BaseUrl     = "http://${ServerIp}:$UpdatePort"
$ZeroTierExe = 'C:\ProgramData\ZeroTier\One\zerotier-one_x64.exe'
$RazormanPort = 8116          # Razorman Christmas's realm (tools/razorman_realm.py): same login server, its own world
$Preview     = $env:LAUNCHER_PREVIEW   # host-side screenshot of the window, no network: see the end of this file

# ---------------------------------------------------------------- helpers

function Get-Sha256($path) {
    $sha = [Security.Cryptography.SHA256]::Create(); $fs = [IO.File]::OpenRead($path)
    try { return ([BitConverter]::ToString($sha.ComputeHash($fs)) -replace '-', '') }
    finally { $fs.Close(); $sha.Dispose() }
}

function Write-Log($msg) {
    try { Add-Content (Join-Path $LauncherDir 'launcher.log') "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] $msg" } catch { }
}

function Test-Port([int]$port) {
    $c = New-Object Net.Sockets.TcpClient
    try { return ($c.ConnectAsync($ServerIp, $port).Wait(1500) -and $c.Connected) }
    catch { return $false }
    finally { $c.Close() }
}

# Local file hashes are cached by size+mtime so big files aren't re-hashed every launch.
function Read-State {
    $s = @{}
    if (Test-Path $StateFile) {
        try { foreach ($e in (Get-Content $StateFile -Raw | ConvertFrom-Json)) { $s[$e.path] = $e } } catch { }
    }
    return $s
}

function Save-State($state) {
    @($state.Values) | ConvertTo-Json -Depth 3 | Set-Content $StateFile -Encoding UTF8
}

function Get-LocalHash($rel, $state) {
    $full = Join-Path $ClientDir $rel
    if (-not (Test-Path -LiteralPath $full)) { return $null }
    $fi  = Get-Item -LiteralPath $full
    $key = "$($fi.Length)|$($fi.LastWriteTimeUtc.Ticks)"
    $hit = $state[$rel]
    if ($hit -and $hit.key -eq $key) { return $hit.sha256 }
    $hash = Get-Sha256 $full
    $state[$rel] = [pscustomobject]@{ path = $rel; key = $key; sha256 = $hash }
    return $hash
}

function Get-ZeroTierState {
    if (-not (Get-Service ZeroTierOneService -ErrorAction SilentlyContinue)) { return 'missing' }
    if (Get-NetAdapter -ErrorAction SilentlyContinue | Where-Object { $_.Name -like "*$NetworkId*" }) { return 'joined' }
    return 'notjoined'
}

function Test-SafePath($rel) {
    return -not ([IO.Path]::IsPathRooted($rel) -or $rel -match '(^|[\\/])\.\.([\\/]|$)')
}

function Set-Realmlist {
    $lists = @(Get-ChildItem (Join-Path $ClientDir 'Data') -Recurse -Filter realmlist.wtf -ErrorAction SilentlyContinue)
    if (-not $lists) { $lists = @(New-Item -Force (Join-Path $ClientDir 'Data\enUS\realmlist.wtf')) }
    foreach ($f in $lists) { Set-Content $f.FullName "set realmlist ${ServerIp}:$AuthPort" -Encoding ASCII }
    # Config.wtf can carry its own realmList line that overrides realmlist.wtf.
    $cfg = Join-Path $ClientDir 'WTF\Config.wtf'
    if (Test-Path $cfg) {
        $lines = Get-Content $cfg | Where-Object { $_ -notmatch '^SET (realmList|realmName) ' }
        $realm = $(if (Test-Razorman) { 'BG3 Razorman' } else { 'BG3 WoW' })      # (straight into the campaign picked)
        Set-Content $cfg (@($lines) + "SET realmList `"${ServerIp}:$AuthPort`"" + "SET realmName `"$realm`"") -Encoding ASCII
    }
}

# A client copied from another server's can carry that server's addons, loose Interface files and patches (the old
# kit never said to remove addons). Before WoW starts, anything that isn't BG3-WoW's or stock goes to "_other server"
# beside Wow.exe - moved, never deleted, so it can be put back. Only with the manifest in hand (it says what's ours).
$StockDataMpq = @('common.mpq', 'common-2.mpq', 'expansion.mpq', 'lichking.mpq', 'patch.mpq', 'patch-2.mpq', 'patch-3.mpq')
function Move-Leftovers {
    if (-not $script:Manifest) { return @() }
    $ours = @{}
    foreach ($f in @($script:Manifest.files)) { $ours[($f.path -replace '/', '\').ToLower()] = $true }
    $ours['data\patch-r.mpq'] = $true       # (Razorman's snow: copied in from Extras\ by Set-Snow, not a leftover)
    $oursAddons = @{}
    foreach ($k in $ours.Keys) { if ($k -match '^interface\\addons\\([^\\]+)\\') { $oursAddons[$Matches[1]] = $true } }
    # our own folders beside AddOns (Interface\BG3Glue: the new client's glue screens)
    $oursIface = @{}
    foreach ($k in $ours.Keys) { if ($k -match '^interface\\([^\\]+)\\') { $oursIface[$Matches[1]] = $true } }
    $away = Join-Path $ClientDir '_other server'
    $moved = @()
    $todo = @()
    $iface = Join-Path $ClientDir 'Interface'
    foreach ($d in @(Get-ChildItem -LiteralPath $iface -Force -ErrorAction SilentlyContinue)) {
        if ($d.Name -ieq 'AddOns' -and $d.PSIsContainer) {
            foreach ($a in @(Get-ChildItem -LiteralPath $d.FullName -Force -ErrorAction SilentlyContinue)) {
                if (-not $oursAddons.ContainsKey($a.Name.ToLower()) -and $a.Name -notlike 'Blizzard_*') { $todo += $a }
            }
        } elseif (-not $oursIface.ContainsKey($d.Name.ToLower())) { $todo += $d }   # (a stock client has only AddOns)
    }
    $data = Join-Path $ClientDir 'Data'
    foreach ($m in @(Get-ChildItem -LiteralPath $data -Filter *.mpq -File -ErrorAction SilentlyContinue)) {
        if ($StockDataMpq -notcontains $m.Name.ToLower() -and -not $ours.ContainsKey("data\$($m.Name.ToLower())")) { $todo += $m }
    }
    foreach ($loc in @(Get-ChildItem -LiteralPath $data -Directory -ErrorAction SilentlyContinue)) {
        foreach ($m in @(Get-ChildItem -LiteralPath $loc.FullName -Filter 'patch-*.mpq' -File -ErrorAction SilentlyContinue)) {
            if ($m.Name -match '^patch-[a-z]{4}-(.+)\.mpq$' -and @('2', '3') -notcontains $Matches[1]) { $todo += $m }
        }
    }
    foreach ($item in $todo) {
        $rel = $item.FullName.Substring($ClientDir.TrimEnd('\').Length + 1)
        $dest = Join-Path $away $rel
        try {
            New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
            if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
            Move-Item -LiteralPath $item.FullName -Destination $dest -Force
            $moved += $rel
            Write-Log "Moved leftover $rel to _other server"
        } catch { Write-Log "Could not move leftover ${rel}: $($_.Exception.Message)" }
    }
    return $moved
}

# Fullscreen in the 3.3.5 client often goes black on alt-tab with modern Windows, so default to a
# maximized window. Only fills in missing settings, so an in-game change to fullscreen sticks.
function Set-DisplayDefaults {
    $cfg = Join-Path $ClientDir 'WTF\Config.wtf'
    New-Item -ItemType Directory -Force (Split-Path $cfg) | Out-Null
    $lines = @(if (Test-Path $cfg) { Get-Content $cfg })
    $add = @()
    if (-not ($lines -match '^SET gxWindow '))   { $add += 'SET gxWindow "1"' }
    if (-not ($lines -match '^SET gxMaximize ')) { $add += 'SET gxMaximize "1"' }
    if ($add) { Set-Content $cfg ($lines + $add) -Encoding ASCII }
}

# ---------------------------------------------------------------- UI

function C($r, $g, $b) { return [Drawing.Color]::FromArgb($r, $g, $b) }
$stone   = C 14 11 9;    $stoneHi = C 38 28 20;   $ember = C 92 24 12
$gold    = C 214 172 92; $goldDim = C 140 108 58; $text  = C 222 210 190; $dim = C 150 136 116
$good    = C 112 210 98; $bad     = C 222 72 56;  $warn  = C 236 178 64
$crimson = C 128 22 18;  $crimsonHi = C 170 36 26

$W = 640; $H = 470; $Banner = 112
$form = New-Object Windows.Forms.Form -Property @{
    Text = 'BG3-WoW Launcher'; ClientSize = "$W,$H"; StartPosition = 'CenterScreen'
    FormBorderStyle = 'None'; BackColor = $stone; ForeColor = $text
    Font = New-Object Drawing.Font('Georgia', 10)
}
$wowIcon = Join-Path $ClientDir 'Wow.exe'
if (Test-Path $wowIcon) { try { $form.Icon = [Drawing.Icon]::ExtractAssociatedIcon($wowIcon) } catch { } }
try {   # flicker-free custom painting
    $form.GetType().GetProperty('DoubleBuffered', [Reflection.BindingFlags]'NonPublic,Instance').SetValue($form, $true, $null)
} catch { }

# Stone, embers and gold: the background, the banner and its engraved title, the frame.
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
        $rng = New-Object Random 7                       # embers drifting up from the banner's floor
        for ($i = 0; $i -lt 70; $i++) {
            $x = $rng.Next(0, $W); $y = $rng.Next(30, $Banner); $r = $rng.Next(1, 3)
            $a = [int](40 + 160 * ($y / $Banner))
            $ember1 = New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb($a, 255, $rng.Next(90, 170), 40))
            $g.FillEllipse($ember1, $x, $y, $r, $r); $ember1.Dispose()
        }

        $title = 'BG3 WOW'
        $font = New-Object Drawing.Font('Palatino Linotype', 26, [Drawing.FontStyle]::Bold)
        $fmt = New-Object Drawing.StringFormat; $fmt.Alignment = 'Center'
        $path = New-Object Drawing.Drawing2D.GraphicsPath
        $path.AddString($title, $font.FontFamily, [int]$font.Style, 34, (New-Object Drawing.Rectangle 0, 22, $W, 50), $fmt)
        $shadow = $path.Clone(); $m = New-Object Drawing.Drawing2D.Matrix; $m.Translate(2, 3); $shadow.Transform($m)
        $g.FillPath((New-Object Drawing.SolidBrush ([Drawing.Color]::FromArgb(200, 0, 0, 0))), $shadow)
        $goldBrush = New-Object Drawing.Drawing2D.LinearGradientBrush((New-Object Drawing.Rectangle 0, 24, $W, 40), (C 255 236 170), (C 168 104 30), 90)
        $g.FillPath($goldBrush, $path)
        $g.DrawPath((New-Object Drawing.Pen ((C 60 30 10), 1.2)), $path)
        $goldBrush.Dispose(); $path.Dispose(); $shadow.Dispose()

        $sub = New-Object Drawing.Font('Georgia', 9.5, [Drawing.FontStyle]::Italic)
        $g.DrawString("-  roll for initiative  -", $sub, (New-Object Drawing.SolidBrush $goldDim),
            (New-Object Drawing.RectangleF 0, 76, $W, 20), $fmt)

        $line = New-Object Drawing.Pen ($goldDim, 1)
        $g.DrawLine($line, 18, $Banner, $W - 18, $Banner)
        $diamond = [Drawing.Point[]]@((New-Object Drawing.Point ($W / 2), ($Banner - 5)), (New-Object Drawing.Point ($W / 2 + 6), $Banner),
                                     (New-Object Drawing.Point ($W / 2), ($Banner + 5)), (New-Object Drawing.Point ($W / 2 - 6), $Banner))
        $g.FillPolygon((New-Object Drawing.SolidBrush $gold), $diamond)
        $g.DrawRectangle((New-Object Drawing.Pen ($goldDim, 1)), 0, 0, $W - 1, $H - 1)
        $g.DrawRectangle((New-Object Drawing.Pen ((C 60 44 26), 1)), 3, 3, $W - 7, $H - 7)
    } catch { }
})

# Borderless window: drag it by anything that isn't a control.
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

$fClose = New-Object Drawing.Font('Segoe UI Symbol', 11)
$btnClose = New-Label ([string][char]0x2715) ($W - 34) 8 26 24 $fClose $goldDim
$btnMin   = New-Label ([string][char]0x2013) ($W - 62) 6 26 24 $fClose $goldDim
foreach ($b in @($btnClose, $btnMin)) {
    $b.TextAlign = 'MiddleCenter'; $b.Cursor = 'Hand'
    $b.Add_MouseEnter({ $this.ForeColor = $gold }); $b.Add_MouseLeave({ $this.ForeColor = $goldDim })
}
$btnClose.Add_Click({ $form.Close() })
$btnMin.Add_Click({ $form.WindowState = 'Minimized' })

# The little barbarian, if the update shipped him.
$barbGif = Join-Path $LauncherDir 'barbarian.gif'
if (Test-Path $barbGif) {
    try {
        $portrait = New-Object Windows.Forms.Panel -Property @{ Location = "$($W / 2 - 28),394"; Size = '56,62'; BackColor = $goldDim; Padding = '1,1,1,1' }
        $barb = New-Object Windows.Forms.PictureBox -Property @{
            Image = [Drawing.Image]::FromFile($barbGif); SizeMode = 'Zoom'; Dock = 'Fill'; BackColor = [Drawing.Color]::Black
        }
        $portrait.Controls.Add($barb); $form.Controls.Add($portrait)
    } catch { }
}

# Status rows: a rune-gem that glows with the state, a label, the detail.
$fLabel = New-Object Drawing.Font('Palatino Linotype', 10.5, [Drawing.FontStyle]::Bold)
$fGem   = New-Object Drawing.Font('Segoe UI Symbol', 11)
function New-StatusRow($name, $y) {
    $gem = New-Label ([string][char]0x25C6) 26 ($y - 2) 22 24 $fGem $dim
    [void](New-Label $name.ToUpper() 50 $y 100 22 $fLabel $gold)
    $detail = New-Label '...' 150 $y 460 22 $form.Font $text
    $detail.Tag = $gem
    return $detail
}
$lblNet    = New-StatusRow 'Network' 128
$lblServer = New-StatusRow 'Realm'   154
$lblUpd    = New-StatusRow 'Patch'   180

# News: a gold-framed scroll.
$newsFrame = New-Object Windows.Forms.Panel -Property @{ Location = '24,214'; Size = "$($W - 48),128"; BackColor = $goldDim; Padding = '1,1,1,1' }
$newsInner = New-Object Windows.Forms.Panel -Property @{ Dock = 'Fill'; BackColor = C 22 17 13; Padding = '10,8,4,6' }
$news = New-Object Windows.Forms.TextBox -Property @{
    Dock = 'Fill'; Multiline = $true; ReadOnly = $true; ScrollBars = 'Vertical'; BorderStyle = 'None'
    BackColor = C 22 17 13; ForeColor = $text; Font = New-Object Drawing.Font('Georgia', 9.5)
    Text = 'News from the host will show up here.'
}
$newsInner.Controls.Add($news); $newsFrame.Controls.Add($newsInner); $form.Controls.Add($newsFrame)

# Razorman Christmas: the holiday campaign, on its own realm. Ticked: its snow patch (Extras\patch-R.MPQ in the update,
# 78 MB - fetched only once this is ticked) goes into Data\ at PLAY, the realm check looks at Razorman's, and WoW opens
# on BG3 Razorman. Unticked, the snow comes out again: the main campaign is never snowed on (scripts/play-razorman.ps1
# does the same on the crew's own PCs). Remembered in Launcher\razorman.txt.
$RazormanFile = Join-Path $LauncherDir 'razorman.txt'
$chkRazor = New-Object Windows.Forms.CheckBox -Property @{
    Text = 'Razorman Christmas (the holiday campaign, with its snow)'; Location = "24,346"; Size = "460,24"; ForeColor = $gold
    BackColor = [Drawing.Color]::Transparent; Font = New-Object Drawing.Font('Palatino Linotype', 10, [Drawing.FontStyle]::Bold)
    Checked = (Test-Path $RazormanFile)
}
$form.Controls.Add($chkRazor)
function Test-Razorman { return [bool]$chkRazor.Checked }

# Progress: a fire-red bar in a gold frame (values 0-1000).
$script:Progress = 0
$bar = New-Object Windows.Forms.Panel -Property @{ Location = '24,374'; Size = "$($W - 48),12"; BackColor = C 20 14 10 }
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
function Set-Progress([int]$value) { $script:Progress = [math]::Max(0, [math]::Min(1000, $value)); $bar.Invalidate(); $bar.Update() }

function New-Button($t, $x, $y, $w, $h, $back, $hover, $fontSize) {
    $b = New-Object Windows.Forms.Button -Property @{
        Text = $t; Location = "$x,$y"; Size = "$w,$h"; FlatStyle = 'Flat'; BackColor = $back; ForeColor = $gold; Cursor = 'Hand'
        UseMnemonic = $false
        Font = New-Object Drawing.Font('Palatino Linotype', $fontSize, [Drawing.FontStyle]::Bold)
    }
    $b.FlatAppearance.BorderColor = $goldDim; $b.FlatAppearance.BorderSize = 1
    $b.FlatAppearance.MouseOverBackColor = $hover; $b.FlatAppearance.MouseDownBackColor = $back
    $form.Controls.Add($b); return $b
}
$btnFix  = New-Button 'Check again' 24 400 170 46 (C 44 34 26) (C 64 50 36) 10.5
$btnPlay = New-Button 'PLAY' ($W - 24 - 200) 400 200 46 $crimson $crimsonHi 13
$btnPlay.Enabled = $false
$btnPlay.Add_EnabledChanged({ $this.ForeColor = $(if ($this.Enabled) { $gold } else { $dim }) })
# the new client (benilla-bg3, 2026-12-02): our own build of the open-source 3.3.5a client - the tactical camera, the
# D&D character creation. Shown once the update carries benilla.exe; the choice is remembered in Launcher\newclient.txt.
$NewClientFile = Join-Path $LauncherDir 'newclient.txt'
$chkNew = New-Object Windows.Forms.CheckBox -Property @{
    Text = 'New client (beta)'; Location = "210,412"; Size = "190,24"; ForeColor = $gold; BackColor = [Drawing.Color]::Transparent
    Font = New-Object Drawing.Font('Palatino Linotype', 10, [Drawing.FontStyle]::Bold); Visible = $false
    Checked = (Test-Path $NewClientFile)
}
$chkNew.Add_CheckedChanged({
    if ($chkNew.Checked) { Set-Content $NewClientFile 'yes' } else { Remove-Item $NewClientFile -ErrorAction SilentlyContinue }
})
$form.Controls.Add($chkNew)
$chkRazor.Add_CheckedChanged({
    if ($chkRazor.Checked) { Set-Content $RazormanFile 'yes' } else { Remove-Item $RazormanFile -ErrorAction SilentlyContinue }
    if ($btnPlay.Enabled) { Update-Status }      # (the realm to check and the files to fetch change with it)
})

# an update file this launcher should fetch: Razorman's snow (Extras\) only for a Razorman player
function Test-Wanted($rel) {
    return (Test-SafePath $rel) -and ((Test-Razorman) -or $rel -notlike 'Extras\*')
}

# the snow in (Razorman) or out (anything else) - WoW reads its patches once, at start, so it's done at PLAY
function Set-Snow {
    $dst = Join-Path $ClientDir 'Data\patch-R.MPQ'
    $src = Join-Path $ClientDir 'Extras\patch-R.MPQ'
    if (Test-Razorman) {
        if (-not (Test-Path -LiteralPath $src)) { Write-Log 'Razorman: no snow patch downloaded yet - the ground will be bare'; return }
        $s = Get-Item -LiteralPath $src
        $d = Get-Item -LiteralPath $dst -ErrorAction SilentlyContinue
        if (-not $d -or $d.Length -ne $s.Length -or $d.LastWriteTimeUtc -ne $s.LastWriteTimeUtc) { Copy-Item -LiteralPath $src $dst -Force }
    } else {
        Remove-Item -LiteralPath $dst -Force -ErrorAction SilentlyContinue
    }
}

function Set-Status($label, $t, $color) {
    $label.Text = $t; $label.ForeColor = $color
    if ($label.Tag) { $label.Tag.ForeColor = $color }
    [Windows.Forms.Application]::DoEvents()
}

# ---------------------------------------------------------------- logic

$script:Pending  = @()
$script:Manifest = $null
$script:NetState = $null

# Client patch files fetched while WoW was running (Check-Live): swap them in now that it isn't.
function Install-Staged {
    if (Get-Process Wow -ErrorAction SilentlyContinue) { return }
    foreach ($p in @(Get-ChildItem (Join-Path $ClientDir 'Data') -Filter '*.pending' -File -ErrorAction SilentlyContinue)) {
        try { Move-Item -LiteralPath $p.FullName -Destination ($p.FullName -replace '\.pending$', '') -Force }
        catch { Write-Log "Could not swap in $($p.Name): $($_.Exception.Message)" }
    }
}

function Update-Status {
    $btnPlay.Enabled = $false; $script:Pending = @(); Set-Progress 0
    Install-Staged

    # ZeroTier: installed, on the host's network, and can we see the host's PC (its update server or login port)?
    $script:NetState = Get-ZeroTierState
    switch ($script:NetState) {
        'missing'   { Set-Status $lblNet 'ZeroTier is not installed - click "Get ZeroTier"' $bad; $btnFix.Text = 'Get ZeroTier' }
        'notjoined' { Set-Status $lblNet 'Not on the network yet - click "Join network"' $warn; $btnFix.Text = 'Join network' }
        default {
            $btnFix.Text = 'Check again'
            if ((Test-Port $UpdatePort) -or (Test-Port $AuthPort)) { Set-Status $lblNet "Connected - found the host's PC" $good }
            else { Set-Status $lblNet "On ZeroTier, but the host's PC isn't answering (off, or not approved you yet)" $warn }
        }
    }

    Set-Status $lblServer 'Checking...' $dim
    $auth = Test-Port $AuthPort; $world = Test-Port $(if (Test-Razorman) { $RazormanPort } else { $WorldPort })
    if ($auth -and $world) { Set-Status $lblServer $(if (Test-Razorman) { 'Online - BG3 Razorman' } else { 'Online' }) $good }
    elseif ($auth)         { Set-Status $lblServer 'Login is up, world is starting or restarting...' $warn }
    elseif ($script:NetState -eq 'joined') { Set-Status $lblServer "Offline - the host's server isn't running (or you're not approved yet)" $bad }
    else                   { Set-Status $lblServer 'Unreachable until you are on the network' $bad }

    Set-Status $lblUpd 'Checking...' $dim
    try {
        $script:Manifest = Invoke-RestMethod "$BaseUrl/manifest.json" -TimeoutSec 5
        if ($script:Manifest.news) { $news.Text = ($script:Manifest.news -replace "`r?`n", "`r`n") }
        $state = Read-State
        foreach ($f in @($script:Manifest.files)) {
            $rel = $f.path -replace '/', '\'
            if (-not (Test-Wanted $rel)) { continue }
            if ((Get-LocalHash $rel $state) -ne $f.sha256) { $script:Pending += $f }
        }
        Save-State $state
        if ($script:Pending.Count) {
            $mb = [math]::Round((($script:Pending | Measure-Object size -Sum).Sum) / 1MB, 1)
            Set-Status $lblUpd "Version $($script:Manifest.version): $($script:Pending.Count) file(s) to download ($mb MB)" $warn
        } else {
            Set-Status $lblUpd "Up to date (version $($script:Manifest.version))" $good
        }
    } catch {
        Write-Log "Update check failed: $($_.Exception.Message) $($_.InvocationInfo.PositionMessage)"
        Set-Status $lblUpd 'Could not reach the update server - you can still play' $warn
    }

    $btnPlay.Text = $(if ($script:Pending.Count) { 'UPDATE & PLAY' } else { 'PLAY' })
    $btnPlay.Enabled = $true
    $chkNew.Visible = (Test-Path (Join-Path $ClientDir 'benilla.exe')) -or
        [bool](@($script:Manifest.files) | Where-Object { $_.path -eq 'benilla.exe' })
}

# -Stage: for a file WoW holds open while it runs (the client patch in Data\): download it next to it as <name>.pending,
# and Install-Staged swaps it in before the next start.
function Save-Remote($f, [long]$doneBefore, [long]$total, [switch]$Stage) {
    $rel  = $f.path -replace '/', '\'
    $dest = Join-Path $ClientDir $rel
    if ($Stage) { $dest = "$dest.pending" }
    $tmp  = "$dest.download"
    $url  = "$BaseUrl/files/" + ((($f.path -split '/') | ForEach-Object { [Uri]::EscapeDataString($_) }) -join '/')
    New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null

    $resp = [Net.WebRequest]::Create($url).GetResponse()
    $in = $resp.GetResponseStream(); $out = [IO.File]::Create($tmp)
    try {
        $buf = New-Object byte[] 262144; $done = 0
        while (($n = $in.Read($buf, 0, $buf.Length)) -gt 0) {
            $out.Write($buf, 0, $n); $done += $n
            Set-Progress ([int](1000 * ($doneBefore + $done) / [math]::Max(1, $total)))
            [Windows.Forms.Application]::DoEvents()
        }
    } finally { $out.Close(); $in.Close(); $resp.Close() }

    if ((Get-Sha256 $tmp) -ne $f.sha256) {
        Remove-Item -LiteralPath $tmp -Force
        throw "Download of $rel was corrupted - try again."
    }
    Move-Item -LiteralPath $tmp -Destination $dest -Force
    return $rel
}

function Install-Updates {
    $total = [long](($script:Pending | Measure-Object size -Sum).Sum); $done = [long]0
    $selfUpdated = $false
    foreach ($f in $script:Pending) {
        Set-Status $lblUpd "Downloading $($f.path)..." $warn
        $rel = Save-Remote $f $done $total
        $done += [long]$f.size
        if ($rel -ieq 'Launcher\launcher.ps1') { $selfUpdated = $true }
    }
    # The client caches item/quest/creature data; stale cache shows old tooltips after server changes.
    $cache = Join-Path $ClientDir 'Cache'
    if (Test-Path $cache) { Remove-Item $cache -Recurse -Force -ErrorAction SilentlyContinue }
    Set-Status $lblUpd "Updated to version $($script:Manifest.version)" $good
    return $selfUpdated
}

# ---------------------------------------------------------------- companion: updates while you play
# After PLAY the launcher stays in the tray until WoW closes and checks for updates every minute. Addons and data go
# straight in (a /reload loads them); the client patch is staged for the next start.

$script:Wow = $null; $script:Tray = $null; $script:LiveVersion = $null; $script:Ticks = 0
$CheckEveryTicks = 4      # x 15 s

function Check-Live {
    $m = Invoke-RestMethod "$BaseUrl/manifest.json" -TimeoutSec 5
    if ($m.version -eq $script:LiveVersion) { return }
    $state = Read-State
    $reload = $false; $restart = $false; $failed = $false
    foreach ($f in @($m.files)) {
        $rel = $f.path -replace '/', '\'
        if (-not (Test-Wanted $rel) -or (Get-LocalHash $rel $state) -eq $f.sha256) { continue }
        try {   # one file failing (say, caught mid-publish) doesn't hold up the rest; it's tried again next time
            if ($rel -like 'Data\*') {
                $staged = (Join-Path $ClientDir $rel) + '.pending'
                if (-not ((Test-Path -LiteralPath $staged) -and (Get-Sha256 $staged) -eq $f.sha256)) { [void](Save-Remote $f 0 ([long]$f.size) -Stage) }
                $restart = $true
            } else {
                [void](Save-Remote $f 0 ([long]$f.size))
                $reload = $reload -or ($rel -like 'Interface\*')
            }
        } catch { $failed = $true; Write-Log "Live update of $rel failed: $($_.Exception.Message)" }
    }
    Save-State $state
    if (-not $failed) { $script:LiveVersion = $m.version }
    Write-Log "Live update to version $($m.version) (reload: $reload, restart: $restart)"
    if ($reload -or $restart) {
        $how = @()
        if ($reload)  { $how += 'type /reload in game for the new addons' }
        if ($restart) { $how += 'the rest loads next time you start WoW' }
        $script:Tray.ShowBalloonTip(10000, "Version $($m.version) is here", (($how -join '; ') + '.'), 'Info')
    }
}

function Start-Companion {
    $script:LiveVersion = $script:Manifest.version
    $script:Tray = New-Object Windows.Forms.NotifyIcon
    $script:Tray.Icon = $(if ($form.Icon) { $form.Icon } else { [Drawing.SystemIcons]::Application })
    $script:Tray.Text = 'BG3-WoW Launcher - keeping you up to date'
    $menu = New-Object Windows.Forms.ContextMenu
    [void]$menu.MenuItems.Add('Stop watching for updates', { $script:Tray.Visible = $false; [Windows.Forms.Application]::ExitThread() })
    $script:Tray.ContextMenu = $menu
    $script:Tray.Visible = $true
    $script:Timer = New-Object Windows.Forms.Timer
    $script:Timer.Interval = 15000
    $script:Timer.Add_Tick({
        if ($script:Wow.HasExited) {
            $script:Tray.Visible = $false; $script:Tray.Dispose()
            [Windows.Forms.Application]::ExitThread(); return
        }
        $script:Ticks++
        if ($script:Ticks % $CheckEveryTicks -eq 0) {
            try { Check-Live } catch { Write-Log "Live update check failed: $($_.Exception.Message)" }
        }
    })
    $script:Timer.Start()
}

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
    Update-Status
})

$btnPlay.Add_Click({
    $btnPlay.Enabled = $false; $btnFix.Enabled = $false
    try {
        if ($script:Pending.Count -and (Install-Updates)) {
            # The launcher updated itself: reopen the new version.
            Start-Process (Join-Path $ClientDir 'Play BG3.cmd') -WindowStyle Hidden
            $form.Close(); return
        }
        $moved = @(Move-Leftovers)
        if ($moved.Count) {
            [Windows.Forms.MessageBox]::Show("Moved $($moved.Count) thing(s) left over from another server out of the way " +
                "(addons, patches) - they're in the '_other server' folder next to Wow.exe if you ever want them back.",
                'BG3-WoW', 'OK', 'Information') | Out-Null
        }
        Set-Realmlist
        Set-Snow
        Set-DisplayDefaults
        # The client caches creature names and details by id; the server's bosses and rares get renamed and reworked,
        # so start from a clean cache every time (WoW rebuilds it as it goes).
        try { Remove-Item (Join-Path $ClientDir 'Cache\WDB') -Recurse -Force -ErrorAction Stop } catch { }
        $benilla = Join-Path $ClientDir 'benilla.exe'
        if ($chkNew.Visible -and $chkNew.Checked -and (Test-Path $benilla)) {
            $env:WOW_HOST = "${ServerIp}:$AuthPort"      # (benilla doesn't read realmlist.wtf)
            $script:Wow = Start-Process $benilla -WorkingDirectory $ClientDir -PassThru
        } else {
            $script:Wow = Start-Process (Join-Path $ClientDir 'Wow.exe') -WorkingDirectory $ClientDir -PassThru
        }
        if ($script:Manifest) { Start-Companion }   # (not when the update server was unreachable)
        $form.Close()
    } catch {
        [Windows.Forms.MessageBox]::Show($_.Exception.Message, 'Launcher error', 'OK', 'Error') | Out-Null
        $btnPlay.Enabled = $true; $btnFix.Enabled = $true
    }
})

if ($Preview) {
    # Host-side check of the look: sample state, drawn off screen to a PNG, then exit. No network, no WoW.
    $form.StartPosition = 'Manual'; $form.Location = New-Object Drawing.Point -3000, -3000
    $form.Show()
    Set-Status $lblNet "Connected - found the host's PC" $good
    Set-Status $lblServer 'Online' $good
    Set-Status $lblUpd 'Version 16: 2 file(s) to download (4.7 MB)' $warn
    $news.Text = "Welcome to BG3-WoW!`r`n`r`nUPDATE v3: more minigames in the finds.`r`n`r`nUPDATE v2: a starting feat for every character."
    $btnPlay.Text = 'UPDATE & PLAY'; $btnPlay.Enabled = $true; Set-Progress 620
    [Windows.Forms.Application]::DoEvents()
    $bmp = New-Object Drawing.Bitmap $W, $H
    $form.DrawToBitmap($bmp, (New-Object Drawing.Rectangle 0, 0, $W, $H))
    $bmp.Save($Preview, [Drawing.Imaging.ImageFormat]::Png)
    $form.Close(); return
}

$form.Add_Shown({ $form.Activate(); Update-Status })
[void]$form.ShowDialog()
if ($script:Tray) { [Windows.Forms.Application]::Run() }   # the companion: tray icon and timer until WoW closes
