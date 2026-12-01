-- DnD upcasting: hold the mouse over a leveled spell - on an action bar or in the spellbook - and, if you have slots of a
-- higher level, a little row of numerals opens above it: II, III... Click one and the spell is cast with that slot; its
-- own level casts it as usual. A numeral stays on the spell's button while a higher slot is picked for its next cast (a
-- spell that needs a target you haven't chosen yet, say); picking its own level takes it off.
--   sends upcast^<spell id>^<level>      gets UC^<spell id>^<level> (picked), UC (used or taken back)
-- The buttons are secure ones (WoW never thinks you're in combat here: dnd_loader.cpp), so they can cast.
-- Its own file: DnD.lua is at Lua's 200-local limit. DnD.lua hands it the spells (DnD_UpcastSetup) and routes UC.

local ROMAN = { "I", "II", "III", "IV", "V", "VI" }
local SIZE, GAP = 30, 4
local GOLD = { 0.9, 0.72, 0.3 }
-- what a higher slot does, per level above the spell's own ("": nothing but the slot)
local MORE = {
    ["Magic Missile"] = "+1 dart", ["Burning Hands"] = "+1d6 damage", ["Chromatic Orb: Fire"] = "+1d8 damage",
    ["Chromatic Orb: Cold"] = "+1d8 damage", ["Chromatic Orb: Lightning"] = "+1d8 damage", ["Ice Knife"] = "+1d6 Cold",
    ["False Life"] = "+5 temporary hit points", ["Mage Armor"] = "an Abjurer's ward grows by 2",
    ["Scorching Ray"] = "+1 ray", ["Shatter"] = "+1d8 damage",
    ["Hold Person"] = "+1 target within 9 m", ["Fireball"] = "+1d6 damage", ["Lightning Bolt"] = "+1d6 damage",
    ["Healing Word"] = "+1d4 healing", ["Cure Wounds"] = "+1d8 healing", ["Thunderwave"] = "+1d8 damage",
    ["Moonbeam"] = "+1d10 damage", ["Call Lightning"] = "+1d10 damage", ["Ray of Sickness"] = "+1d8 damage",
    ["Witch Bolt"] = "+1d12 damage (the first bolt)", ["Sleep"] = "+2d8 hit points' worth", ["Heroism"] = "+1 friend",
    ["Cloud of Daggers"] = "+2d4 damage", ["Bless"] = "+1 friend", ["Guiding Bolt"] = "+1d6 damage",
    ["Inflict Wounds"] = "+1d10 damage", ["Aid"] = "+5 to both", ["Prayer of Healing"] = "+1d8 healing",
    ["Spirit Guardians"] = "+1d8 damage", ["Mass Healing Word"] = "+1d4 healing", ["Command"] = "+1 target within 9 m",
    ["Bane"] = "+1 target", ["Earth Tremor"] = "+1d6 damage", ["Catapult"] = "+1d8 damage", ["Chaos Bolt"] = "+1d6 damage",
    ["Color Spray"] = "+2d10 hit points' worth", ["Acid Arrow"] = "+1d4 now and later", ["Blindness"] = "+1 target within 9 m",
    ["Mind Spike"] = "+1d8 damage", ["Snowball Swarm"] = "+1d6 damage", ["Flaming Sphere"] = "+1d6 damage",
    ["Thunder Step"] = "+1d10 damage", ["Arms of Hadar"] = "+1d6 damage", ["Dissonant Whispers"] = "+1d6 damage",
    ["Vampiric Touch"] = "+1d6 damage",
}
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local SPELLS, Sheet = {}, function() end
local armed                                  -- { id, level, name }

-- the levels a spell could be cast at: its own, and every higher one this character has slots for
local function Levels(name)
    local sp, sh = SPELLS[name], Sheet()
    if not sp or not sp.slot or not sh or sh.class == "Warlock" then return nil end
    local out, higher = {}, false
    for l = sp.slot, 6 do
        local s = sh.slots and sh.slots[l]
        if s and s[2] > 0 then
            table.insert(out, { level = l, left = s[1] })
            if l > sp.slot then higher = true end
        end
    end
    return higher and out or nil
end

---------------------------------------------------------------------------- the row of numerals
local fly = CreateFrame("Frame", "DnDUpcastFlyout", UIParent)
fly:SetFrameStrata("TOOLTIP")
fly:SetHeight(SIZE + 12)
fly:EnableMouse(true)
fly:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
    tile = true, tileSize = 16, edgeSize = 12, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
fly:SetBackdropColor(0.06, 0.05, 0.04, 0.95)
fly:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
fly:Hide()
local buttons, owner, away = {}, nil, 0

local function Pick(self)
    Send("upcast^" .. self.id .. "^" .. self.level)     -- (before the cast: the server reads them in order)
end

local function Tip(self)
    GameTooltip:SetOwner(self, "ANCHOR_TOP")
    local base = SPELLS[self.name].slot
    GameTooltip:AddLine(string.format("%s - level %d slot", self.name, self.level), 1, 0.82, 0)
    GameTooltip:AddLine(string.format("%d left", self.left), self.left > 0 and 0.5 or 1, self.left > 0 and 0.8 or 0.3, self.left > 0 and 1 or 0.3)
    if self.level > base then
        local more = MORE[self.name]
        GameTooltip:AddLine(more and (more .. (self.level - base > 1 and (" a level (x" .. (self.level - base) .. ")") or ""))
            or "No stronger for it: only the slot is higher.", 1, 1, 1, true)
    end
    GameTooltip:Show()
end

local function Button(i)
    local b = buttons[i]
    if b then return b end
    b = CreateFrame("Button", "DnDUpcastButton" .. i, fly, "SecureActionButtonTemplate")
    b:SetWidth(SIZE)
    b:SetHeight(SIZE)
    b:SetPoint("LEFT", 6 + (i - 1) * (SIZE + GAP), 0)
    b:RegisterForClicks("AnyUp")
    b.icon = b:CreateTexture(nil, "ARTWORK")
    b.icon:SetAllPoints()
    b.text = b:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
    b.text:SetPoint("CENTER")
    b:SetHighlightTexture("Interface\\Buttons\\ButtonHilight-Square")
    b:SetScript("PreClick", Pick)
    b:SetScript("PostClick", function() fly:Hide() end)
    b:SetScript("OnEnter", Tip)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    buttons[i] = b
    return b
end

local function Open(over, name, id, texture)
    if InCombatLockdown() then return end    -- (never, on this server; a secure frame couldn't move)
    local levels = id and Levels(name)
    if not levels then
        if owner ~= over then fly:Hide() end
        return
    end
    owner, away = over, 0
    for i, l in ipairs(levels) do
        local b = Button(i)
        b.name, b.id, b.level, b.left = name, id, l.level, l.left
        b:SetAttribute("type", "spell")
        b:SetAttribute("spell", name)
        b.icon:SetTexture(texture)
        b.text:SetText(ROMAN[l.level])
        if l.left > 0 then
            b.icon:SetDesaturated(nil)
            b.icon:SetVertexColor(0.6, 0.6, 0.75)
            b.text:SetTextColor(1, 0.9, 0.5)
            b:Enable()
        else
            b.icon:SetDesaturated(1)
            b.icon:SetVertexColor(0.35, 0.35, 0.35)
            b.text:SetTextColor(0.5, 0.5, 0.5)
            b:Disable()
        end
        b:Show()
    end
    for i = #levels + 1, #buttons do buttons[i]:Hide() end
    fly:SetWidth(#levels * (SIZE + GAP) + 8)
    fly:ClearAllPoints()
    fly:SetPoint("BOTTOM", over, "TOP", 0, 0)
    fly:Show()
end

fly:SetScript("OnUpdate", function(self, dt)
    if self:IsMouseOver(4, -4, -4, 4) or (owner and owner:IsVisible() and owner:IsMouseOver()) then away = 0 return end
    away = away + dt
    if away > 0.25 then self:Hide() end
end)
fly:SetScript("OnHide", function() owner = nil end)

---------------------------------------------------------------------------- hovering the bars and the spellbook
local function IdOf(link) return link and tonumber(link:match("spell:(%d+)")) end

local function ActionSpell(b)
    local action = b.action
    if not action then return end
    local kind, id, _, spellId = GetActionInfo(action)
    if kind ~= "spell" then return end
    if not spellId then spellId = IdOf(GetSpellLink(id, BOOKTYPE_SPELL)) end
    if spellId then return GetSpellInfo(spellId), spellId, GetActionTexture(action) end
end

local BARS = { "ActionButton", "MultiBarBottomLeftButton", "MultiBarBottomRightButton", "MultiBarRightButton",
    "MultiBarLeftButton", "BonusActionButton" }
for _, prefix in ipairs(BARS) do
    for i = 1, 12 do
        local b = _G[prefix .. i]
        if b then
            b:HookScript("OnEnter", function(self)
                local name, id, tex = ActionSpell(self)
                if name then Open(self, name, id, tex) end
            end)
        end
    end
end
for i = 1, 12 do
    local b = _G["SpellButton" .. i]
    if b and SpellBook_GetSpellID then
        b:HookScript("OnEnter", function(self)
            if SpellBookFrame and SpellBookFrame.bookType ~= BOOKTYPE_SPELL then return end
            local slot = SpellBook_GetSpellID(self:GetID())
            local id = slot and IdOf(GetSpellLink(slot, BOOKTYPE_SPELL))
            if id then Open(self, (GetSpellInfo(id)), id, (GetSpellTexture(slot, BOOKTYPE_SPELL))) end
        end)
    end
end

---------------------------------------------------------------------------- the numeral on a button while a slot is picked
local marks = {}
local function Mark(b)
    local _, id = ActionSpell(b)
    local on = armed and id == armed.id
    if on and not marks[b] then
        marks[b] = b:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
        marks[b]:SetPoint("TOPRIGHT", -2, -2)
        marks[b]:SetTextColor(0.5, 0.8, 1)
    end
    if marks[b] then marks[b]:SetText(on and ROMAN[armed.level] or "") end
end
local function MarkAll()
    for _, prefix in ipairs(BARS) do
        for i = 1, 12 do
            local b = _G[prefix .. i]
            if b and b.action then Mark(b) end
        end
    end
end
if ActionButton_Update then hooksecurefunc("ActionButton_Update", function(b) if b and (armed or marks[b]) then Mark(b) end end) end

-- UC^<id>^<level> / UC from the server
function DnD_Upcast(msg)
    local _, id, level = strsplit("^", msg)
    id, level = tonumber(id), tonumber(level)
    armed = id and level and { id = id, level = level, name = (GetSpellInfo(id)) } or nil
    MarkAll()
end

-- the level a spell's next cast will take (its own if none is picked): DnD.lua's greying and tooltips
function DnD_UpcastLevel(name) return armed and armed.name == name and armed.level or nil end

DnDUpcast_Mark = function(b) return marks[b] end      -- (for tools/smoke_upcast.py)
function DnD_UpcastSetup(spells, sheet) SPELLS, Sheet = spells, sheet end
