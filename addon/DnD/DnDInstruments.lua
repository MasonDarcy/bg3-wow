-- Your instrument (Divinity-style): picked once per character. Its sting plays when an enemy falls on your turn, and its
-- motif (a longer phrase) when a talk ends in peace. The cues are sting_<id> / motif_<id> in the sound bank
-- (tools/make_sounds.py, from data/sting_picks.json - sorted by ear in data/sting_picker.html: clips under 8 s are
-- stings, longer ones motifs). /bg3 instrument picks again. Its own file: DnD.lua is at Lua's 200-local limit.

local INSTRUMENTS = {
    { id = "tambura", name = "Tambura", text = "A droning string: buzzing, hypnotic, ancient." },
    { id = "bansuri", name = "Bansuri", text = "A bamboo flute: breathy and wandering, with a sigh in it." },
    { id = "lute", name = "Lute", text = "Warm plucked strings: a minstrel's quick, bright lines." },
    { id = "flute", name = "Flute", text = "A clear, sweet flute: light and soaring." },
    { id = "cello", name = "Cello", text = "Deep bowed strings: grave, warm and mournful." },
    { id = "oud", name = "Oud", text = "A fretless lute: earthy, rippling, a little wild." },
}

local function Cue(id, kind) return (kind or "sting") .. "_" .. id end
local function Count(id, kind) return (DnDSounds and DnDSounds[Cue(id, kind)]) or 0 end
local last, lastPick = {}, {}
-- a different one each time;
-- a preview (force) ignores mute and the sound menu's Fanfares switch, a kill or a motif doesn't
local function Play(id, force, kind)
    local cue = Cue(id, kind)
    local n = Count(id, kind)
    if n == 0 then return false end
    if not force then
        if DnDSaved and (DnDSaved.mute or (DnDSaved.sfxOff and DnDSaved.sfxOff.fanfare)) then return true end
        if last[cue] and GetTime() - last[cue] < 1.0 then return true end
    end
    last[cue] = GetTime()
    local i = math.random(n)
    if n > 1 and i == lastPick[cue] then i = i % n + 1 end
    lastPick[cue] = i
    -- (no channel argument: this client plays nothing when one is given)
    PlaySoundFile("Interface\\AddOns\\DnD\\sounds\\" .. cue .. "_" .. i .. ".ogg")
    return true
end

-- ---------------------------------------------------------------- who plays what
-- The players tell each other (addon messages, prefix DNDI): "I:<id>" says what you play - to your group when you pick
-- or the group changes, and in answer to "Q" (asked by whisper when a fight lists someone not known yet).
local PREFIX = "DNDI"
local known = {}                             -- character name -> instrument id
local asked, lastAnnounce = {}, 0

local function Mine() return DnDSaved and DnDSaved.instrument or nil end
local function InstrumentOf(name)
    if not name or name == "" or name == UnitName("player") then return Mine() end
    return known[name]
end

local function Announce(force)
    local id = Mine()
    if not id then return end
    if not force and GetTime() - lastAnnounce < 3 then return end
    lastAnnounce = GetTime()
    if GetNumRaidMembers() > 0 then SendAddonMessage(PREFIX, "I:" .. id, "RAID")
    elseif GetNumPartyMembers() > 0 then SendAddonMessage(PREFIX, "I:" .. id, "PARTY") end
end

-- someone in your fight whose instrument isn't known: ask them (once a minute at most)
function DnD_AskInstrument(name)
    if not name or name == "" or name == UnitName("player") or known[name] then return end
    if asked[name] and GetTime() - asked[name] < 60 then return end
    asked[name] = GetTime()
    SendAddonMessage(PREFIX, "Q", "WHISPER", name)
end

-- an enemy fell on someone's turn (DnD.lua's CombatSounds): their instrument's sting
function DnD_KillSting(name)
    local id = InstrumentOf(name)
    if id and id ~= "none" then Play(id) end
end

-- a talk ended in peace (DnD.lua's "resolved"; name = who settled it): their instrument's motif, if it has one - true
-- when it played (then the stock fanfare doesn't)
function DnD_ResolveMotif(name)
    local id = InstrumentOf(name)
    return id and id ~= "none" and Play(id, false, "motif") or false
end

local net = CreateFrame("Frame")
net:RegisterEvent("CHAT_MSG_ADDON")
net:RegisterEvent("PARTY_MEMBERS_CHANGED")
net:RegisterEvent("RAID_ROSTER_UPDATE")
net:RegisterEvent("PLAYER_ENTERING_WORLD")
net:SetScript("OnEvent", function(_, event, prefix, msg, channel, sender)
    if event ~= "CHAT_MSG_ADDON" then
        Announce()
        return
    end
    if prefix ~= PREFIX or not sender or sender == UnitName("player") then return end
    if msg == "Q" then
        local id = Mine()
        if id then SendAddonMessage(PREFIX, "I:" .. id, "WHISPER", sender) end
    elseif msg:sub(1, 2) == "I:" then
        local fresh = known[sender] == nil
        known[sender] = msg:sub(3)
        if fresh and channel ~= "WHISPER" then Announce() end   -- (a newcomer: tell them yours back)
    end
end)

local f = CreateFrame("Frame", "DnDInstrumentFrame", UIParent)
f:SetWidth(420)
f:SetHeight(110 + #INSTRUMENTS * 46)
f:SetPoint("CENTER", 0, 60)
f:SetFrameStrata("DIALOG")
f:SetBackdrop({ bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background",
    edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border", tile = true, tileSize = 32, edgeSize = 32,
    insets = { left = 11, right = 12, top = 12, bottom = 11 } })
f:EnableMouse(true)
f:SetMovable(true)
f:RegisterForDrag("LeftButton")
f:SetScript("OnDragStart", f.StartMoving)
f:SetScript("OnDragStop", f.StopMovingOrSizing)
f:Hide()

local title = f:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
title:SetPoint("TOP", 0, -20)
title:SetText("Choose Your Instrument")
local sub = f:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
sub:SetPoint("TOP", title, "BOTTOM", 0, -6)
sub:SetWidth(380)
sub:SetText("Its sting plays when you fell a foe. Listen first; /bg3 instrument changes it later.")

local rows = {}
local function Refresh()
    for _, r in ipairs(rows) do
        local picked = DnDSaved and DnDSaved.instrument == r.id
        r.pick:SetText(picked and "Chosen" or "Choose")
        if picked then r.pick:Disable() else r.pick:Enable() end
        if Count(r.id) == 0 then r.listen:Disable() else r.listen:Enable() end
    end
end

for i, inst in ipairs(INSTRUMENTS) do
    local y = -58 - (i - 1) * 46
    local name = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    name:SetPoint("TOPLEFT", 24, y)
    name:SetText(inst.name)
    local text = f:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    text:SetPoint("TOPLEFT", name, "BOTTOMLEFT", 0, -3)
    text:SetWidth(210)
    text:SetJustifyH("LEFT")
    text:SetText(inst.text)
    local listen = CreateFrame("Button", nil, f, "UIPanelButtonTemplate")
    listen:SetWidth(70)
    listen:SetHeight(22)
    listen:SetPoint("TOPRIGHT", -100, y + 2)
    listen:SetText("Listen")
    listen:SetScript("OnClick", function()
        local ok = Play(inst.id, true)
        DEFAULT_CHAT_FRAME:AddMessage(string.format("|cff9a8a70%s: %d sting%s in the bank%s|r", inst.name, Count(inst.id),
            Count(inst.id) == 1 and "" or "s", ok and " - playing one" or " - nothing to play"))
    end)
    local pick = CreateFrame("Button", nil, f, "UIPanelButtonTemplate")
    pick:SetWidth(76)
    pick:SetHeight(22)
    pick:SetPoint("TOPRIGHT", -22, y + 2)
    pick:SetScript("OnClick", function()
        DnDSaved.instrument = inst.id
        Announce(true)                       -- (your group hears your new instrument from now on)
        Play(inst.id, true)
        Refresh()
        DEFAULT_CHAT_FRAME:AddMessage("|cffe6b84aYour instrument: " .. inst.name .. ".|r")
        f:Hide()
    end)
    rows[#rows + 1] = { id = inst.id, pick = pick, listen = listen }
end

local none = CreateFrame("Button", nil, f, "UIPanelButtonTemplate")
none:SetWidth(120)
none:SetHeight(22)
none:SetPoint("BOTTOM", 0, 18)
none:SetText("No sting for me")
none:SetScript("OnClick", function()
    DnDSaved.instrument = "none"
    Announce(true)
    f:Hide()
end)

function DnD_InstrumentPicker()
    Refresh()
    f:Show()
end

-- a new character (nothing chosen yet) is asked once, a little after arriving - not in a fight, a talk, or while the
-- character builder or a level-up card is open (a new character builds first, then picks subrace and feat)
local ask = CreateFrame("Frame")
local function Busy()
    return UnitAffectingCombat("player") or (DnDTalk and DnDTalk:IsShown())
        or (DnDCreate and DnDCreate:IsShown()) or (DnDLevelUp and DnDLevelUp:IsShown())
end
local function AskLater(wait)
    ask:SetScript("OnUpdate", function(self, elapsed)
        wait = wait - elapsed
        if wait > 0 then return end
        wait = 5
        if not DnDSaved or DnDSaved.instrument then self:SetScript("OnUpdate", nil) return end
        if Busy() then return end
        local any = false
        for _, inst in ipairs(INSTRUMENTS) do if Count(inst.id) > 0 then any = true end end
        if not any then self:SetScript("OnUpdate", nil) return end   -- (no stings in the bank yet: don't ask)
        self:SetScript("OnUpdate", nil)
        DnD_InstrumentPicker()
    end)
end
ask:RegisterEvent("PLAYER_ENTERING_WORLD")
ask:SetScript("OnEvent", function(self)
    self:UnregisterEvent("PLAYER_ENTERING_WORLD")
    AskLater(8)
    -- the builder opening over an unanswered prompt (the server can open it): step aside, ask again once it's done
    if DnDCreate then
        DnDCreate:HookScript("OnShow", function()
            if f:IsShown() and DnDSaved and not DnDSaved.instrument then
                f:Hide()
                AskLater(3)
            end
        end)
    end
end)
