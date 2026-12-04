-- The Character window's Feats tab (where WoW's Currency tab was): the feats this character has taken, and every feat
-- there is - what it does, and whether this character could take one (some are for fighters, some for spellcasters).
-- The list is DnD.lua's DnD_FEATS; what's taken is the sheet's picks (feat1: the starting feat, feat: an ASI's).

local INK = { 0.12, 0.07, 0.02 }
local RUBRIC = { 0.47, 0.09, 0.04 }
local FADED = { 0.32, 0.23, 0.13 }
local ICON = {
    ["Alert"] = "Ability_Hunter_EagleEye",
    ["Athlete"] = "Ability_Rogue_Sprint",
    ["Crossbow Expert"] = "INV_Weapon_Crossbow_04",
    ["Durable"] = "Spell_Holy_WordFortitude",
    ["Elemental Adept"] = "Spell_Fire_Volcano",
    ["Great Weapon Master"] = "INV_Axe_09",
    ["Heavy Armour Master"] = "INV_Chest_Plate06",
    ["Martial Adept"] = "Ability_Warrior_Sunder",
    ["Medium Armour Master"] = "INV_Chest_Chain_05",
    ["Mobile"] = "Ability_Druid_Dash",
    ["Resilient"] = "Spell_Holy_DevotionAura",
    ["Savage Attacker"] = "Ability_Warrior_Rampage",
    ["Shield Master"] = "Ability_Warrior_ShieldBash",
    ["Spell Sniper"] = "Spell_Arcane_StarFire",
    ["Tavern Brawler"] = "INV_Drink_05",
    ["Tough"] = "Spell_Holy_Devotion",
    ["War Caster"] = "Spell_Holy_PowerWordShield",
    ["Weapon Master"] = "INV_Sword_27",
}
for k, v in pairs(ICON) do DnD_CHOICE_ICON = DnD_CHOICE_ICON or {} DnD_CHOICE_ICON[k] = DnD_CHOICE_ICON[k] or v end
local ABIL = { STR = "Strength", DEX = "Dexterity", CON = "Constitution", INT = "Intelligence", WIS = "Wisdom", CHA = "Charisma" }
local WHO = { fighter = "Fighters only", medium = "Fighters and barbarians", wizard = "Spellcasters only" }

local function Ink(fs, c) fs:SetTextColor(c[1], c[2], c[3]) fs:SetShadowOffset(0, 0) end
local function Text(parent, size, font, color)
    local fs = parent:CreateFontString(nil, "OVERLAY")
    fs:SetFont(font or "Fonts\\FRIZQT__.TTF", size)
    Ink(fs, color or INK)
    fs:SetJustifyH("LEFT")
    return fs
end
local function Has(class) return DnD_ClassLevel and DnD_ClassLevel(class) > 0 end
local function Allowed(who)
    if who == "fighter" then return Has("Fighter") end
    if who == "medium" then return Has("Fighter") or Has("Barbarian") end
    if who == "wizard" then
        for _, c in ipairs({ "Wizard", "Sorcerer", "Warlock", "Bard", "Druid", "Cleric" }) do if Has(c) then return true end end
        return false
    end
    return true
end

local F = CreateFrame("Frame", "DnDFeatsFrame", CharacterFrame)
F:SetAllPoints(CharacterFrame)
F:SetHitRectInsets(0, 30, 0, 75)
F:EnableMouse(true)
F:SetID(5)
F:Hide()
for _, a in ipairs({ { "TopLeft", 256, 2, -1 }, { "TopRight", 128, 258, -1 }, { "BotLeft", 256, 2, -257 }, { "BotRight", 128, 258, -257 } }) do
    local t = F:CreateTexture(nil, "BACKGROUND")
    t:SetTexture("Interface\\Spellbook\\UI-SpellbookPanel-" .. a[1])
    t:SetWidth(a[2])
    t:SetHeight(256)
    t:SetPoint("TOPLEFT", a[3], a[4])
end
local count = F:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
count:SetPoint("TOP", F, "TOP", 6, -46)
count:SetWidth(250)

local sf = CreateFrame("ScrollFrame", "DnDFeatsFrameScroll", F, "UIPanelScrollFrameTemplate")
sf:SetPoint("TOPLEFT", F, "TOPLEFT", 26, -76)
sf:SetPoint("BOTTOMRIGHT", F, "BOTTOMRIGHT", -66, 84)
local child = CreateFrame("Frame", nil, sf)
child:SetWidth(290)
child:SetHeight(10)
sf:SetScrollChild(child)

local heads, entries = {}, {}
local function Head(i)
    if not heads[i] then
        local h = Text(child, 14, "Fonts\\MORPHEUS.TTF", RUBRIC)
        h.rule = child:CreateTexture(nil, "ARTWORK")
        h.rule:SetTexture(RUBRIC[1], RUBRIC[2], RUBRIC[3], 0.5)
        h.rule:SetHeight(1)
        h.rule:SetWidth(286)
        h.rule:SetPoint("TOPLEFT", h, "BOTTOMLEFT", 0, -2)
        h.note = Text(child, 9, nil, FADED)
        h.note:SetPoint("TOPLEFT", h.rule, "BOTTOMLEFT", 0, -3)
        h.note:SetWidth(286)
        heads[i] = h
    end
    return heads[i]
end
local function Entry(i)
    local e = entries[i]
    if e then return e end
    e = CreateFrame("Frame", nil, child)
    e:SetWidth(288)
    e:EnableMouse(true)
    e.icon = e:CreateTexture(nil, "ARTWORK")
    e.icon:SetPoint("TOPLEFT", e, "TOPLEFT", 2, -2)
    e.frame = e:CreateTexture(nil, "OVERLAY")
    e.frame:SetTexture("Interface\\Buttons\\UI-Quickslot2")
    e.frame:SetPoint("CENTER", e.icon, "CENTER", 0, 0)
    e.name = Text(e, 12, "Fonts\\MORPHEUS.TTF", INK)
    e.tag = Text(e, 9, nil, FADED)
    e.tag:SetJustifyH("RIGHT")
    e.tag:SetPoint("TOPRIGHT", e, "TOPRIGHT", -2, -4)
    e.desc = Text(e, 10, nil, INK)
    e.desc:SetSpacing(1)
    e.bg = e:CreateTexture(nil, "BACKGROUND")
    e.bg:SetAllPoints(e)
    entries[i] = e
    return e
end

local function Taken()
    local out = {}
    for pick in string.gmatch((DnD_SheetData and DnD_SheetData.picks) or "", "[^,]+") do
        local kind, what = pick:match("^(%w+):(.+)$")
        if kind == "feat" or kind == "feat1" then
            local name, variant = what:match("^([^:]+):(.+)$")
            table.insert(out, { name = name or what, variant = variant, start = kind == "feat1" })
        end
    end
    return out
end

local function Render()
    if not F:IsShown() then return end
    local feats = DnD_FEATS or {}
    local byName = {}
    for _, f in ipairs(feats) do byName[f[1]] = f end
    local taken = Taken()
    local mine = {}
    for _, t in ipairs(taken) do mine[t.name] = true end
    count:SetText(#taken == 0 and "No feats yet" or (#taken == 1 and "1 feat" or (#taken .. " feats")))
    for _, h in ipairs(heads) do h:Hide() h.rule:Hide() h.note:Hide() end
    for _, e in ipairs(entries) do e:Hide() end
    local y, n = 0, 0
    local function Put(big, name, desc, tag, tagColor, dim)
        n = n + 1
        local e = Entry(n)
        local size = big and 36 or 24
        e.icon:SetWidth(size)
        e.icon:SetHeight(size)
        e.frame:SetWidth(size * 1.72)
        e.frame:SetHeight(size * 1.72)
        e.icon:SetTexture("Interface\\Icons\\" .. (ICON[name] or "INV_Misc_Book_11"))
        e.icon:SetDesaturated(dim and true or false)
        e.icon:SetAlpha(dim and 0.6 or 1)
        e.name:ClearAllPoints()
        e.name:SetPoint("TOPLEFT", e.icon, "TOPRIGHT", 8, big and -1 or 0)
        e.name:SetText(name)
        e.tag:SetText(tag or "")
        Ink(e.tag, tagColor or FADED)
        e.desc:ClearAllPoints()
        e.desc:SetPoint("TOPLEFT", e.name, "BOTTOMLEFT", 0, -2)
        e.desc:SetWidth(288 - size - 12)
        e.desc:SetText(desc or "")
        Ink(e.name, dim and FADED or INK)
        Ink(e.desc, dim and FADED or INK)
        e.bg:SetTexture(1, 0.97, 0.86, big and 0.35 or ((n % 2 == 0) and 0.14 or 0))
        local h = math.max(size + 4, 2 + e.name:GetHeight() + 2 + e.desc:GetHeight() + 6)
        e:SetHeight(h)
        e:ClearAllPoints()
        e:SetPoint("TOPLEFT", child, "TOPLEFT", 0, y)
        e:Show()
        y = y - h - (big and 6 or 2)
    end
    local function Heading(i, text, note)
        local h = Head(i)
        h:ClearAllPoints()
        h:SetPoint("TOPLEFT", child, "TOPLEFT", 0, y)
        h:SetText(text)
        h.note:SetText(note or "")
        h:Show() h.rule:Show() h.note:Show()
        y = y - 20 - (note and note ~= "" and (h.note:GetHeight() + 6) or 0)
    end
    Heading(1, "Your Feats", "Your first feat comes with your first level; each Ability Score Improvement (class level 4, "
        .. "and 6 for fighters) can be a feat instead.")
    if #taken == 0 then
        Put(true, "None yet", "Choose one when the game asks - the level-up card has the list.", nil, nil, true)
        entries[n].icon:SetTexture("Interface\\Icons\\INV_Misc_QuestionMark")
    end
    for _, t in ipairs(taken) do
        local f = byName[t.name]
        local name = t.name .. (t.variant and (" (" .. (ABIL[t.variant] or t.variant) .. ")") or "")
        Put(true, name, f and f[2] or "", t.start and "starting feat" or "improvement", RUBRIC)
    end
    y = y - 8
    Heading(2, "All Feats", "Point at one to read it. Greyed: not for your classes.")
    for _, f in ipairs(feats) do
        local ok = not f[4] or Allowed(f[4])
        local tag = mine[f[1]] and "taken" or (f[4] and WHO[f[4]] or nil)
        Put(false, f[1], f[2] .. (f[3] and ("  Choose: " .. table.concat((function()
            local o = {}
            for _, v in ipairs(f[3]) do table.insert(o, ABIL[v] or v) end
            return o
        end)(), ", ") .. ".") or ""), tag, mine[f[1]] and RUBRIC or FADED, not ok)
    end
    child:SetHeight(math.max(10, -y + 4))
    sf:UpdateScrollChildRect()
end
DnD_RenderFeatsTab = Render
F:SetScript("OnShow", function()
    SendAddonMessage("DNDC", "sheet", "WHISPER", UnitName("player"))
    Render()
end)
local old = DnD_OnSheet
function DnD_OnSheet()
    if old then old() end
    Render()
end

------------------------------------------------------------------------------ the tab, where Currency was
for i, v in ipairs(CHARACTERFRAME_SUBFRAMES or {}) do
    if v == "TokenFrame" then CHARACTERFRAME_SUBFRAMES[i] = "DnDFeatsFrame" end
end
if CharacterFrameTab5 then
    local tab = CharacterFrameTab5
    tab:SetText("Feats")
    tab:SetScript("OnClick", function()
        ToggleCharacter("DnDFeatsFrame")
        PlaySound("igCharacterInfoTab")
    end)
    tab:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:SetText("Feats", 1, 1, 1)
        GameTooltip:AddLine("The feats you have, and every feat there is.", 1, 0.82, 0, true)
        GameTooltip:Show()
    end)
    tab:SetScript("OnLeave", function() GameTooltip:Hide() end)
    tab:Show()
    hooksecurefunc(tab, "Hide", function(self) self:Show() end)      -- (WoW hides it with no currencies)
    PanelTemplates_TabResize(tab, 0)
end
hooksecurefunc("CharacterFrame_ShowSubFrame", function(name)
    if name == "TokenFrame" then DnDFeatsFrame:Show() end
end)
