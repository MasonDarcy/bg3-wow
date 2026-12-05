-- Cinematics (the server's half: mod-dnd DndCinema.cpp; the scenes: tools/cinema.py, Razorman's tools/rm_prologue.py).
--
-- The server binds the view to a camera marker and moves it; this file does the rest of the picture: the interface
-- away, letterbox bars, the subtitles and the titles, fades, how far behind the marker the camera hangs (the zoom,
-- shot by shot), the names over heads off. Escape skips; /prologue plays the campaign's prologue again. Everything it
-- changes (camera settings, names) goes back as it was when the scene ends - kept in DnDSaved meanwhile, so a /reload
-- in the middle (or a disconnect) can't make the scene's settings stick.
--
-- Server -> client:  KI^start^<name>[^resume]   KI^say^<speaker>^<line>   KI^title^<text>^<ms>   KI^fade^out|in^<ms>
--                    KI^zoom^<distance>^<ms>    KI^end[^skipped]
-- Client -> server:  cine^skip   cine^play

local PREFIX_OUT = "DNDC"
local function Send(msg) SendAddonMessage(PREFIX_OUT, msg, "WHISPER", UnitName("player")) end

local FONT_TITLE = "Fonts\\MORPHEUS.TTF"
local FONT_TEXT = "Fonts\\FRIZQT__.TTF"
local GOLD = "|cffffd100"
local NARRATION = { 0.93, 0.89, 0.78 }        -- the narrator: parchment, set apart from the speakers

-- the zoom's speed: 3.3.5 has no cameraZoomSpeed (a newer client's) - its zoom eases at cameraDistanceMoveSpeed /
-- cameraDistanceSmoothSpeed. Whichever of them this client has.
local ZOOM_SPEED = { "cameraDistanceMoveSpeed", "cameraDistanceSmoothSpeed", "cameraZoomSpeed" }
local CVARS = { "cameraDistanceMax", "cameraDistanceMaxFactor", "cameraSmoothStyle", "UnitNameNPC", "UnitNameOwn",
    "UnitNameFriendlyPlayerName", unpack(ZOOM_SPEED) }
local MAX_ZOOM = 50

-- a setting this client doesn't have is skipped, never an error: an error here once left the scene with no letterbox
-- and no subtitles (SetCVar on a name the client doesn't know raises one)
local function CVarGet(k)
    local ok, v = pcall(GetCVar, k)
    if ok then return v end
end
local function CVarSet(k, v)
    if CVarGet(k) ~= nil then pcall(SetCVar, k, v) end
end
local function ZoomSpeed(speed)
    for _, k in ipairs(ZOOM_SPEED) do CVarSet(k, speed) end
end

local playing, saved, uiWasShown, zoom, skipAt = false, nil, true, MAX_ZOOM, nil
local SKIP_WAIT = 4                           -- seconds: Escape and no answer (the server lost the scene) ends it here
local root, top, bottom, black, title, caption, skipHint

local function Build()
    if root then return end
    root = CreateFrame("Frame", "DnDCinemaFrame", nil)
    root:SetFrameStrata("FULLSCREEN_DIALOG")
    root:SetAllPoints(WorldFrame)
    root:Hide()

    local function Bar(point)
        local f = CreateFrame("Frame", nil, root)
        f:SetPoint(point .. "LEFT", WorldFrame, point .. "LEFT")
        f:SetPoint(point .. "RIGHT", WorldFrame, point .. "RIGHT")
        f:SetHeight(math.floor(GetScreenHeight() * 0.12 + 0.5))
        local t = f:CreateTexture(nil, "BACKGROUND")
        t:SetAllPoints()
        t:SetTexture(0, 0, 0, 1)
        return f
    end
    top, bottom = Bar("TOP"), Bar("BOTTOM")

    black = CreateFrame("Frame", nil, root)
    black:SetAllPoints(WorldFrame)
    black:SetFrameLevel(root:GetFrameLevel() + 10)
    local bt = black:CreateTexture(nil, "BACKGROUND")
    bt:SetAllPoints()
    bt:SetTexture(0, 0, 0, 1)
    black:SetAlpha(0)

    title = root:CreateFontString(nil, "OVERLAY")
    title:SetFont(FONT_TITLE, 46, "OUTLINE")
    title:SetTextColor(0.98, 0.86, 0.55)
    title:SetShadowOffset(2, -2)
    title:SetPoint("CENTER", WorldFrame, "CENTER", 0, GetScreenHeight() * 0.18)
    title:SetAlpha(0)

    caption = bottom:CreateFontString(nil, "OVERLAY")
    caption:SetFont(FONT_TEXT, 17)
    caption:SetPoint("CENTER", bottom, "CENTER", 0, 2)
    caption:SetWidth(math.min(1100, GetScreenWidth() * 0.8))
    caption:SetJustifyH("CENTER")
    caption:SetAlpha(0)

    skipHint = top:CreateFontString(nil, "OVERLAY")
    skipHint:SetFont(FONT_TEXT, 11)
    skipHint:SetTextColor(0.6, 0.6, 0.6)
    skipHint:SetPoint("RIGHT", top, "RIGHT", -24, 0)
    skipHint:SetText("Esc  skip")

    -- Escape skips (the keyboard is the scene's while it plays: the hero is rooted anyway)
    root:EnableKeyboard(true)
    root:SetScript("OnKeyDown", function(_, key)
        if key == "ESCAPE" then
            skipHint:SetText("skipping...")
            skipAt = skipAt or GetTime()
            Send("cine^skip")
        elseif key == "PRINTSCREEN" then
            Screenshot()
        end
    end)
end

------------------------------------------------------------------------------ fades (title, caption, the black)
-- a fade: from its alpha now to `to` over secs; then, after `hold` seconds, back to `back` (a title's in-hold-out)
local fades = {}
local function FadeTo(region, to, secs, hold, back)
    fades[region] = { from = region:GetAlpha(), to = to, start = GetTime(), len = math.max(secs, 0.001), hold = hold,
        back = back }
end

local captionUntil = 0
local ticker = CreateFrame("Frame")
ticker:SetScript("OnUpdate", function()
    if not playing and not next(fades) then return end
    local now = GetTime()
    for region, f in pairs(fades) do
        if now >= f.start then
            local u = math.min((now - f.start) / f.len, 1)
            region:SetAlpha(f.from + (f.to - f.from) * u)
            if u >= 1 then
                if f.back then
                    fades[region] = { from = f.to, to = f.back, start = now + (f.hold or 0), len = 0.8 }
                else
                    fades[region] = nil
                end
            end
        end
    end
    if captionUntil > 0 and now > captionUntil then
        captionUntil = 0
        FadeTo(caption, 0, 0.5)
    end
    if skipAt and playing and now - skipAt > SKIP_WAIT then
        DnD_Cinema("KI^end^skipped")
    end
end)

------------------------------------------------------------------------------ the camera's distance
local function SetZoom(dist, ms)
    dist = math.max(1, math.min(MAX_ZOOM, dist))
    local delta = dist - zoom
    if math.abs(delta) < 0.05 then return end
    local speed = (ms and ms > 0) and math.max(1, math.min(50, math.abs(delta) / (ms / 1000))) or 50
    ZoomSpeed(speed)
    if delta > 0 then pcall(CameraZoomOut, delta) else pcall(CameraZoomIn, -delta) end
    zoom = dist
end

------------------------------------------------------------------------------ in and out of a scene
local function Start(resume)
    Build()
    if playing then return end
    playing = true
    skipAt = nil
    -- the picture first (nothing below can stop the letterbox and the subtitles)
    uiWasShown = UIParent:IsShown()
    if uiWasShown then UIParent:Hide() end
    caption:SetText("")
    caption:SetAlpha(0)
    title:SetAlpha(0)
    skipHint:SetText("Esc  skip")
    black:SetAlpha(resume and 0 or 1)          -- (a scene opens from black: its first beat fades in)
    root:Show()
    -- the player's own settings: those from before an unfinished scene if there was one (a /reload in the middle: the
    -- settings now are the scene's)
    DnDSaved = DnDSaved or {}
    saved = DnDSaved.cinemaCvars
    if not saved then
        saved = {}
        for _, k in ipairs(CVARS) do saved[k] = CVarGet(k) end
        DnDSaved.cinemaCvars = saved
    end
    CVarSet("cameraDistanceMax", MAX_ZOOM)
    CVarSet("cameraDistanceMaxFactor", 1)
    CVarSet("cameraSmoothStyle", 2)            -- always swing round behind what the view follows
    CVarSet("UnitNameNPC", 0)
    CVarSet("UnitNameOwn", 0)
    CVarSet("UnitNameFriendlyPlayerName", 0)
    pcall(SetView, 2)
    ZoomSpeed(50)
    pcall(CameraZoomOut, MAX_ZOOM)
    zoom = MAX_ZOOM
end

local function Restore()
    saved = saved or (DnDSaved and DnDSaved.cinemaCvars)
    if saved then
        for k, v in pairs(saved) do if v then CVarSet(k, v) end end
    end
    saved = nil
    if DnDSaved then DnDSaved.cinemaCvars = nil end
end

local function Stop(skipped)
    if not playing then return end
    playing = false
    skipAt = nil
    fades = {}
    captionUntil = 0
    root:Hide()
    if uiWasShown then UIParent:Show() end
    ZoomSpeed(50)                              -- (quickly back to the hero; then the player's own speed)
    pcall(SetView, 2)
    if zoom > 12 then pcall(CameraZoomIn, zoom - 12) elseif zoom < 12 then pcall(CameraZoomOut, 12 - zoom) end
    zoom = MAX_ZOOM
    Restore()
end

local function Say(speaker, line)
    if speaker and speaker ~= "" then
        caption:SetTextColor(1, 1, 1)
        caption:SetText(GOLD .. speaker .. "|r   " .. line)
    else
        caption:SetTextColor(unpack(NARRATION))
        caption:SetText(line)
    end
    caption:SetAlpha(0)
    FadeTo(caption, 1, 0.35)
    captionUntil = GetTime() + 2.4 + #line * 0.055
end

function DnD_Cinema(msg)
    local f = {}
    for part in (msg .. "^"):gmatch("([^%^]*)%^") do f[#f + 1] = part end
    local kind = f[2]
    if kind == "start" then
        Start(f[4] == "resume")
    elseif not playing and kind ~= "end" then
        return
    elseif kind == "say" then
        Say(f[3], f[4] or "")
    elseif kind == "title" then
        title:SetText(f[3] or "")
        title:SetAlpha(0)
        local secs = (tonumber(f[4]) or 3000) / 1000
        FadeTo(title, 1, 0.9, math.max(secs - 1.7, 0.5), 0)
    elseif kind == "fade" then
        local secs = (tonumber(f[4]) or 1000) / 1000
        FadeTo(black, f[3] == "out" and 1 or 0, secs)
    elseif kind == "zoom" then
        SetZoom(tonumber(f[3]) or 12, tonumber(f[4]) or 0)
    elseif kind == "end" then
        Stop(f[3] == "skipped")
    end
end

-- logged in with a scene's settings still on (a disconnect in the middle): put the player's back, unless the server
-- picks the scene up again (its "KI^start^...^resume" comes straight after the addon's hello)
local stale = CreateFrame("Frame")
stale:RegisterEvent("PLAYER_ENTERING_WORLD")
stale:SetScript("OnEvent", function(self)
    self:UnregisterAllEvents()
    local waited = 0
    self:SetScript("OnUpdate", function(_, elapsed)
        waited = waited + elapsed
        if waited < 10 then return end
        self:SetScript("OnUpdate", nil)
        if not playing and DnDSaved and DnDSaved.cinemaCvars then Restore() end
    end)
end)

SLASH_DNDPROLOGUE1 = "/prologue"
SlashCmdList.DNDPROLOGUE = function()
    if playing then Send("cine^skip") else Send("cine^play") end
end
