-- What BG3-WoW does on our own client build (benilla, the open-source 3.3.5a client - "benilla-bg3"; Mason,
-- 2026-12-02: "lets experiment with a 'demo' of whats possible with the new client ... the advanced camera stuff ...
-- cinematics ... confined to dun morogh? Go wild"). Wow.exe has no BG3_* functions, so there this file does nothing.
--
--   the tactical camera   in a D&D fight the camera hangs high over the battle and keeps every combatant in frame
--                         (right-drag still swings it round). Off unless /bg3cam turns it on (Mason, 2026-12-03:
--                         "the locked aerial camera ... hasnt landed ... revert that change for now")
--   the Coldridge intro   a letterboxed fly-through of the valley with a narrator, the first time a character comes in
--                         on this client; /bg3intro plays it again
--
-- The camera itself is the client's (crates/benilla-app/src/bg3.rs in the benilla-wotlk fork, branch bg3).
if not BG3_ClientVersion then return end

local function Cfg()
    DnDSaved = DnDSaved or {}
    DnDSaved.bg3 = DnDSaved.bg3 or {}
    return DnDSaved.bg3
end

------------------------------------------------------------------------------ the tactical camera
-- DnD.lua's turn order calls this with its list of combatants whenever it redraws
function DnD_OnOrder(list)
    if not Cfg().tacticalOn then return end   -- a new key: the old default-on 'tactical' is ignored
    local guids = {}
    for _, c in ipairs(list) do
        if c.guid and not c.me then table.insert(guids, c.guid) end
    end
    BG3_CameraFrame(unpack(guids))
    BG3_CameraTactical(true, 58, 18)
end
if DnDOrder then
    DnDOrder:HookScript("OnHide", function() BG3_CameraTactical(false) end)
end

SLASH_DNDBG3CAM1 = "/bg3cam"
SlashCmdList.DNDBG3CAM = function()
    local cfg = Cfg()
    cfg.tacticalOn = not cfg.tacticalOn
    if not cfg.tacticalOn then BG3_CameraTactical(false) end
    DEFAULT_CHAT_FRAME:AddMessage("|cffffd100BG3-WoW|r tactical camera in fights: " .. (cfg.tacticalOn and "on" or "off"))
end

------------------------------------------------------------------------------ the Coldridge intro
-- eye x, y, z, then the point it looks at, then the seconds to reach it (WoW coordinates, map 0). The spots are the
-- valley's own encounters (tools/coldridge.py), so the shots land on places the player will fight for.
local INTRO = {
    { -6470, 230, 445,   -6270, 400, 385,   0 },     -- high over the valley's mouth
    { -6380, 330, 410,   -6290, 330, 377,   6 },     -- down to the wolves by the road
    { -6320, 470, 405,   -6250, 514, 386,   6 },     -- the Rockjaw dig
    { -6410, 410, 405,   -6474, 352, 378,   6 },     -- Grik'nir's camp
    { -6330, 250, 430,   -6166, 134, 423,   7 },     -- up the road to the pass
    { -6170, 200, 470,   -5800, -250, 430,  7 },     -- over the pass: Dun Morogh beyond
    { -6150, 190, 490,   -5700, -400, 440,  4 },
}
local LINES = {   -- seconds from the start, text
    { 0.5,  "Coldridge Valley. The frozen cradle of Khaz Modan." },
    { 6.5,  "Wolves have come down from the peaks, hungry and bold." },
    { 12.5, "The Rockjaw troggs dig where they should not." },
    { 18.5, "And in the west, Grik'nir the Cold gathers the Frostmane." },
    { 25,   "Beyond the pass lies Dun Morogh - and a road that will not wait for you." },
    { 32,   "Roll for initiative." },
}

local bars, caption, title
local function Bars()
    if bars then return end
    bars = {}
    for i, point in ipairs({ "TOP", "BOTTOM" }) do
        local f = CreateFrame("Frame", nil, nil)
        f:SetFrameStrata("FULLSCREEN_DIALOG")
        f:SetPoint(point .. "LEFT", WorldFrame, point .. "LEFT")
        f:SetPoint(point .. "RIGHT", WorldFrame, point .. "RIGHT")
        f:SetHeight(110)
        local t = f:CreateTexture(nil, "BACKGROUND")
        t:SetAllPoints()
        t:SetTexture(0, 0, 0, 1)
        f:Hide()
        bars[i] = f
    end
    caption = bars[2]:CreateFontString(nil, "OVERLAY", "GameFontHighlightLarge")
    caption:SetPoint("CENTER", bars[2], "CENTER", 0, 6)
    caption:SetWidth(900)
    title = bars[1]:CreateFontString(nil, "OVERLAY", "GameFontNormalHuge")
    title:SetPoint("CENTER", bars[1], "CENTER", 0, -8)
end

local runner = CreateFrame("Frame")
local started, nextLine, wasShown
local function Finish()
    runner:SetScript("OnUpdate", nil)
    for _, b in ipairs(bars) do b:Hide() end
    if wasShown then UIParent:Show() end
end

function DnD_PlayIntro()
    Bars()
    BG3_CameraTactical(false)
    BG3_CameraPath(INTRO)
    wasShown = UIParent:IsShown()
    UIParent:Hide()
    for _, b in ipairs(bars) do b:Show() end
    title:SetText("BG3-WoW")
    caption:SetText("")
    started, nextLine = GetTime(), 1
    Cfg().introSeen = true
    runner:SetScript("OnUpdate", function()
        local t = GetTime() - started
        local line = LINES[nextLine]
        if line and t >= line[1] then
            caption:SetText(line[2])
            nextLine = nextLine + 1
        end
        if t > 1 and not BG3_CameraPlaying() then Finish() end
    end)
end

SLASH_DNDBG3INTRO1 = "/bg3intro"
SlashCmdList.DNDBG3INTRO = function()
    if BG3_CameraPlaying() then BG3_CameraStop() else DnD_PlayIntro() end
end

-- the first time a character comes into Coldridge on this client: give the world a few seconds to stream in first
local watch = CreateFrame("Frame")
watch:RegisterEvent("PLAYER_ENTERING_WORLD")
watch:SetScript("OnEvent", function(self)
    self:UnregisterEvent("PLAYER_ENTERING_WORLD")
    if Cfg().introSeen or GetZoneText() ~= "Dun Morogh" then return end
    local wait = 6
    self:SetScript("OnUpdate", function(_, dt)
        wait = wait - dt
        if wait <= 0 then
            self:SetScript("OnUpdate", nil)
            DnD_PlayIntro()
        end
    end)
end)
