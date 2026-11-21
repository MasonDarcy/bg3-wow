-- DnD active effects: what's working on you right now, shown two ways -
--   * the character sheet's "Active Effects" (DnDSaves.lua's DnD_SheetColumns asks DnD_EffectLines): the weather, every
--     D&D buff and condition you wear (with its rule, from the spell text), and the magic you have on - attuned, or
--     worn but not working because attunement is full, +N weapons, an elixir (the server's SG^ lines);
--   * a weather button on the minimap: what's falling in the zone, whether you're out in it or sheltered, and its rules.
-- Server -> client (DnD.lua routes them here):
--   W^<weather>                          the zone's weather ("Clear", "Fog", ... DndWeather.cpp sDefs)
--   SG  /  SG^<a|x|w|e>^<name>^<what>    the magic worn (DndDialogue.cpp SendMagicGear): SG alone starts the list
-- Its own file: DnD.lua is at Lua's 200-local limit.

local GOLD, GREY, WHITE, BLUE, RED, GREEN = "|cffffd100", "|cff9a8a70", "|cffffffff", "|cff9ad0ff", "|cffff5040", "|cff40ff40"

-- ---------------------------------------------------------------- the weather
-- zone weather -> (its buff, the buff's name: the rules are that spell's text)
local WEATHER = {
    Fog = { 200301, "Fog" }, Flurries = { 200302, "Flurries" }, Snowfall = { 200303, "Snowfall" },
    Blizzard = { 200304, "Blizzard" }, Drizzle = { 200305, "Damp" }, Downpour = { 200306, "Drenched" },
    Thunderstorm = { 200307, "Thunderstorm" }, Gale = { 200308, "Gale" },
}
local zoneWeather = "Clear"

local function WeatherRules(kind)
    local w = WEATHER[kind]
    return w and DnD_SPELL_TEXT and DnD_SPELL_TEXT[w[2] .. "|Weather"] or ""
end

-- out in it: the server puts the weather's buff on whoever stands outdoors in it
local function Exposed(kind)
    local w = WEATHER[kind]
    return w and UnitBuff("player", w[2]) ~= nil
end

local button
local function RenderWeather()
    if not button then return end
    local w = WEATHER[zoneWeather]
    if not w then button:Hide() return end
    local _, _, icon = GetSpellInfo(w[1])
    button.icon:SetTexture(icon or "Interface\\Icons\\Spell_Frost_WindWalkOn")
    button.icon:SetDesaturated(not Exposed(zoneWeather))
    button:Show()
end

local function BuildButton()
    if button or not Minimap then return end
    button = CreateFrame("Button", "DnDWeatherButton", Minimap)
    button:SetWidth(31)
    button:SetHeight(31)
    button:SetFrameStrata("MEDIUM")
    button:SetFrameLevel(8)
    button:RegisterForDrag("LeftButton")
    button:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local bg = button:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetWidth(24)
    bg:SetHeight(24)
    bg:SetPoint("TOPLEFT", 4, -4)
    button.icon = button:CreateTexture(nil, "ARTWORK")
    button.icon:SetWidth(20)
    button.icon:SetHeight(20)
    button.icon:SetPoint("TOPLEFT", 6, -5)
    button.icon:SetTexCoord(0.08, 0.92, 0.08, 0.92)
    local border = button:CreateTexture(nil, "OVERLAY")
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetWidth(53)
    border:SetHeight(53)
    border:SetPoint("TOPLEFT")
    local function Place()
        local a = math.rad(DnDSaved and DnDSaved.weatherButtonAngle or 280)
        button:ClearAllPoints()
        button:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * 80, math.sin(a) * 80)
    end
    button:SetScript("OnDragStart", function(self)
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local sc = Minimap:GetEffectiveScale()
            if DnDSaved then DnDSaved.weatherButtonAngle = math.deg(math.atan2(cy / sc - my, cx / sc - mx)) end
            Place()
        end)
    end)
    button:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    button:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:AddLine("Weather: " .. zoneWeather, 1, 0.82, 0)
        if Exposed(zoneWeather) then
            GameTooltip:AddLine("You're out in it:", 1, 1, 1)
            GameTooltip:AddLine(WeatherRules(zoneWeather), 0.6, 0.82, 1, true)
        else
            GameTooltip:AddLine("You're sheltered here - indoors, none of it applies. Outside:", 0.7, 0.7, 0.7, true)
            GameTooltip:AddLine(WeatherRules(zoneWeather), 0.6, 0.6, 0.6, true)
        end
        GameTooltip:AddLine("(Drag to move.)", 0.5, 0.5, 0.5)
        GameTooltip:Show()
    end)
    button:SetScript("OnLeave", function() GameTooltip:Hide() end)
    button.Place = Place
    Place()
    button:Hide()
end

function DnD_Weather(kind)
    zoneWeather = (kind and kind ~= "") and kind or "Clear"
    BuildButton()
    RenderWeather()
end

-- ---------------------------------------------------------------- magic worn (SG)
local gear = {}
function DnD_MagicGear(msg)
    if msg == "SG" then
        gear = {}
        return
    end
    local _, state, name, what = strsplit("^", msg)
    table.insert(gear, { state = state, name = name or "?", what = what or "" })
end

-- ---------------------------------------------------------------- the sheet's lines
-- the D&D buffs and conditions on you: their spell text by name (the weather's is shown with the weather)
local WEATHER_BUFFS = {}
for _, w in pairs(WEATHER) do WEATHER_BUFFS[w[2]] = true end
local scan
local function AuraText(name, rank, filter, i)
    local t = DnD_SPELL_TEXT and (DnD_SPELL_TEXT[name .. "|" .. (rank or "")] or DnD_SPELL_TEXT[name .. "|"])
    if t and t ~= name .. "." then return t end
    -- (a status icon's text lives in its tooltip: read it there)
    scan = scan or CreateFrame("GameTooltip", "DnDEffectsScan", UIParent, "GameTooltipTemplate")
    scan:SetOwner(UIParent, "ANCHOR_NONE")
    scan:ClearLines()
    if filter == "HELPFUL" then scan:SetUnitBuff("player", i) else scan:SetUnitDebuff("player", i) end
    local line = _G["DnDEffectsScanTextLeft2"]
    local text = line and line:GetText()
    scan:Hide()
    return text
end

local function Auras(filter)
    local out = {}
    for i = 1, 40 do
        local name, rank, _, count, _, _, expires, _, _, _, spellId
        if filter == "HELPFUL" then
            name, rank, _, count, _, _, expires, _, _, _, spellId = UnitBuff("player", i)
        else
            name, rank, _, count, _, _, expires, _, _, _, spellId = UnitDebuff("player", i)
        end
        if not name then break end
        if spellId and spellId >= 200000 and spellId < 210000 and not WEATHER_BUFFS[name] then
            local left = (expires and expires > 0) and math.max(0, expires - GetTime()) or nil
            table.insert(out, { name = name, text = AuraText(name, rank, filter, i), left = left })
        end
    end
    return out
end

local function Time(s)
    if not s then return "" end
    if s >= 3600 then return string.format("  %s%dh|r", GREY, math.floor(s / 3600)) end
    if s >= 60 then return string.format("  %s%dm|r", GREY, math.floor(s / 60)) end
    return string.format("  %s%ds|r", GREY, math.floor(s))
end

local function Head(t, s) if #t > 0 then table.insert(t, " ") end table.insert(t, GOLD .. s .. "|r") end

function DnD_EffectLines(R)
    Head(R, "Active Effects")
    local any = false
    -- the weather
    if WEATHER[zoneWeather] then
        any = true
        if Exposed(zoneWeather) then
            table.insert(R, string.format("%sWeather: %s|r  %s%s|r", WHITE, zoneWeather, BLUE, WeatherRules(zoneWeather)))
        else
            table.insert(R, string.format("%sWeather: %s|r  %s(sheltered here: none of it applies)|r", WHITE, zoneWeather, GREY))
        end
    end
    -- buffs, then conditions
    for _, a in ipairs(Auras("HELPFUL")) do
        any = true
        table.insert(R, string.format("%s%s|r%s%s", GREEN, a.name, Time(a.left), a.text and ("  " .. BLUE .. a.text .. "|r") or ""))
    end
    for _, a in ipairs(Auras("HARMFUL")) do
        any = true
        table.insert(R, string.format("%s%s|r%s%s", RED, a.name, Time(a.left), a.text and ("  " .. BLUE .. a.text .. "|r") or ""))
    end
    if not any then table.insert(R, GREY .. "nothing on you right now|r") end

    -- magic worn
    Head(R, "Magic Items")
    local attuned = 0
    for _, g in ipairs(gear) do if g.state == "a" then attuned = attuned + 1 end end
    table.insert(R, string.format("%sAttuned: %d / 3|r", GREY, attuned))
    for _, g in ipairs(gear) do
        if g.state == "a" then
            table.insert(R, string.format("%s%s|r  %s%s|r", WHITE, g.name, BLUE, g.what))
        elseif g.state == "x" then
            table.insert(R, string.format("%s%s|r  %s(not working: you're already attuned to 3 items)|r", WHITE, g.name, RED))
        elseif g.state == "w" then
            table.insert(R, string.format("%s%s|r  %s%s|r", WHITE, g.name, BLUE, g.what))
        elseif g.state == "e" then
            table.insert(R, string.format("%s%s|r %s(elixir)|r  %s%s|r", WHITE, g.name, GREY, BLUE, g.what))
        end
    end
    if #gear == 0 then table.insert(R, GREY .. "none worn|r") end
end

-- ---------------------------------------------------------------- keeping it current
-- buffs come and go and the weather turns: the button follows, and an open sheet redraws (gear: the server's numbers,
-- asked again)
local ev = CreateFrame("Frame")
ev:RegisterEvent("UNIT_AURA")
ev:RegisterEvent("UNIT_INVENTORY_CHANGED")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
local askAt = 0
ev:SetScript("OnEvent", function(_, event, unit)
    if event == "PLAYER_ENTERING_WORLD" then BuildButton() RenderWeather() return end
    if unit and unit ~= "player" then return end
    if event == "UNIT_AURA" then RenderWeather() end
    local open = DnDSheet and DnDSheet:IsShown()
    if not open then return end
    if event == "UNIT_INVENTORY_CHANGED" and GetTime() > askAt then
        askAt = GetTime() + 1
        SendAddonMessage("DNDC", "sheet", "WHISPER", UnitName("player"))
    elseif DnD_RenderSheet then
        DnD_RenderSheet()
    end
end)

-- (for tools/smoke tests)
DnDEffects_State = function() return zoneWeather, #gear, button and button:IsShown() end
