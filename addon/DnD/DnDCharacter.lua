-- The Character window's Sheet tab: the D&D character sheet, on the spellbook's parchment, where WoW's weapon-skill tab
-- was (WoW's skills mean nothing here). Ability scores with their modifiers and saves, the eighteen skills, the senses,
-- and the features and traits - every number the server's own (S^, SV^, SX^, SD^, CL^; DnDSaves.lua keeps the details).
-- The Character tab's title says the class split too.

local INK = { 0.18, 0.11, 0.04 }          -- the sheet's text
local RUBRIC = { 0.47, 0.09, 0.04 }       -- its headings (a 5e sheet's red)
local FADED = { 0.32, 0.23, 0.13 }
local ABBR = { "STR", "DEX", "CON", "INT", "WIS", "CHA" }
local LONG = { "STRENGTH", "DEXTERITY", "CONSTITUTION", "INTELLIGENCE", "WISDOM", "CHARISMA" }
local ABIL_TIP = {
    "Melee attacks and damage, Athletics, shoving, how far you jump.",
    "Armour Class, initiative, finesse and ranged attacks; Acrobatics, Stealth, Sleight of Hand.",
    "Hit points every level, and holding concentration.",
    "Wizard spells; Arcana, History, Investigation, Nature, Religion.",
    "Cleric and druid spells; Perception, Insight, Medicine, Survival, Animal Handling.",
    "Warlock and bard spells; Persuasion, Deception, Intimidation, Performance.",
}
local SKILL_TIP = {
    Athletics = "Climbing, swimming, shoving and grappling; forcing things.",
    Acrobatics = "Keeping your feet, slipping a hold, tumbling.",
    ["Sleight of Hand"] = "Quick fingers: locks, pockets, palming.",
    Stealth = "Not being seen or heard.",
    Arcana = "Magic: spells, runes, wards, the planes.",
    History = "Old wars, kingdoms, ruins and their makers.",
    Investigation = "Working out how a thing works, or where the catch is.",
    Nature = "Plants, beasts, weather and the land.",
    Religion = "Gods, rites, the dead and the holy.",
    ["Animal Handling"] = "Calming, reading and steering animals.",
    Insight = "Reading people: a lie, a mood, an intent.",
    Medicine = "Wounds, sickness and poisons.",
    Perception = "Noticing: a sound, a track, a hidden thing.",
    Survival = "Tracks, shelter, the way through the wild.",
    Deception = "Lying well.",
    Intimidation = "Making them afraid to say no.",
    Performance = "Music, story, a show.",
    Persuasion = "Honest convincing: reason, charm, a fair offer.",
}

local function Signed(n) return (n >= 0 and "+" or "") .. n end
local function Mod(score) return math.floor(((score or 10) - 10) / 2) end
local function Ink(fs, c) fs:SetTextColor(c[1], c[2], c[3]) fs:SetShadowOffset(0, 0) end
local function Text(parent, size, font, color, layer)
    local fs = parent:CreateFontString(nil, layer or "OVERLAY")
    fs:SetFont(font or "Fonts\\FRIZQT__.TTF", size)
    Ink(fs, color or INK)
    return fs
end
local function Hex(c) return string.format("|cff%02x%02x%02x", c[1] * 255, c[2] * 255, c[3] * 255) end

------------------------------------------------------------------------------ the tab's frame
local F = CreateFrame("Frame", "DnDSheetFrame", CharacterFrame)
F:SetAllPoints(CharacterFrame)
F:SetHitRectInsets(0, 30, 0, 75)
F:EnableMouse(true)
F:SetID(4)
F:Hide()
for _, a in ipairs({ { "TopLeft", 256, 2, -1 }, { "TopRight", 128, 258, -1 }, { "BotLeft", 256, 2, -257 }, { "BotRight", 128, 258, -257 } }) do
    local t = F:CreateTexture(nil, "BACKGROUND")
    t:SetTexture("Interface\\Spellbook\\UI-SpellbookPanel-" .. a[1])
    t:SetWidth(a[2])
    t:SetHeight(256)
    t:SetPoint("TOPLEFT", a[3], a[4])
end
local who = F:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
who:SetPoint("TOP", F, "TOP", 6, -46)
who:SetWidth(250)

-- the six abilities: the modifier large, the score and the save under it
local boxes = {}
for i = 1, 6 do
    local b = CreateFrame("Button", nil, F)
    b:SetWidth(98)
    b:SetHeight(48)
    b:SetPoint("TOPLEFT", F, "TOPLEFT", 28 + ((i - 1) % 3) * 102, -80 - math.floor((i - 1) / 3) * 52)
    b:SetBackdrop({ bgFile = "Interface\\Buttons\\WHITE8X8", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
        tile = true, tileSize = 16, edgeSize = 12, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
    b:SetBackdropColor(1, 0.97, 0.88, 0.62)
    b:SetBackdropBorderColor(0.36, 0.2, 0.07, 1)
    b.label = Text(b, 10, "Fonts\\FRIZQT__.TTF", RUBRIC)
    b.label:SetPoint("TOP", b, "TOP", 0, -5)
    b.label:SetText(LONG[i])
    b.mod = Text(b, 22, "Fonts\\MORPHEUS.TTF", { 0.08, 0.04, 0.01 })
    b.mod:SetPoint("TOP", b, "TOP", 0, -14)
    b.score = Text(b, 10, nil, INK)
    b.score:SetPoint("BOTTOMLEFT", b, "BOTTOMLEFT", 7, 5)
    b.save = Text(b, 10, nil, INK)
    b.save:SetPoint("BOTTOMRIGHT", b, "BOTTOMRIGHT", -7, 5)
    b.pip = b:CreateTexture(nil, "OVERLAY")
    b.pip:SetWidth(5)
    b.pip:SetHeight(5)
    b.pip:SetPoint("RIGHT", b.save, "LEFT", -3, 0)
    b:SetScript("OnEnter", function(self)
        local sh = DnD_SheetData
        if not sh then return end
        local saves = DnD_SheetExtras and select(1, DnD_SheetExtras())
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:AddLine(string.format("%s %d (%s)", LONG[i]:sub(1, 1) .. LONG[i]:sub(2):lower(), sh.abil[i], Signed(Mod(sh.abil[i]))), 1, 0.82, 0)
        GameTooltip:AddLine(ABIL_TIP[i], 1, 1, 1, true)
        if saves then
            GameTooltip:AddLine(" ")
            GameTooltip:AddLine(string.format("Saving throw %s%s", Signed(saves.bonus[i]), saves.prof[i] and "  (proficient)" or ""), 1, 0.82, 0)
            for _, n in ipairs(saves.notes[i] or {}) do GameTooltip:AddLine(n, 0.6, 0.82, 1, true) end
            for _, n in ipairs(saves.notes[0] or {}) do GameTooltip:AddLine(n, 0.6, 0.82, 1, true) end
        end
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    boxes[i] = b
end

-- the eighteen skills, two columns
local skillHead = Text(F, 13, "Fonts\\MORPHEUS.TTF", RUBRIC)
skillHead:SetPoint("TOPLEFT", F, "TOPLEFT", 30, -186)
skillHead:SetText("Skills")
local skillKey = Text(F, 8, nil, FADED)
skillKey:SetPoint("BOTTOMRIGHT", F, "TOPLEFT", 334, -198)
local rows = {}
for j = 1, 18 do
    local r = CreateFrame("Button", nil, F)
    r:SetWidth(150)
    r:SetHeight(12)
    r:SetPoint("TOPLEFT", F, "TOPLEFT", 30 + (j > 9 and 158 or 0), -202 - ((j - 1) % 9) * 12)
    r.pip = r:CreateTexture(nil, "OVERLAY")
    r.pip:SetWidth(6)
    r.pip:SetHeight(6)
    r.pip:SetPoint("LEFT", r, "LEFT", 0, 0)
    r.name = Text(r, 10)
    r.name:SetPoint("LEFT", r, "LEFT", 10, 0)
    r.bonus = Text(r, 10)
    r.bonus:SetPoint("RIGHT", r, "RIGHT", -2, 0)
    r:SetHighlightTexture("Interface\\QuestFrame\\UI-QuestTitleHighlight", "ADD")
    r:GetHighlightTexture():SetAlpha(0.25)
    r:SetScript("OnEnter", function(self)
        if not self.skill then return end
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:AddLine(string.format("%s %s", self.skill, Signed(self.value or 0)), 1, 0.82, 0)
        GameTooltip:AddLine(SKILL_TIP[self.skill] or "", 1, 1, 1, true)
        local how = ({ [0] = "Not proficient: the " .. (self.abil or "") .. " modifier alone.",
            [1] = "Proficient: + your proficiency bonus.", [2] = "Expertise: + twice your proficiency bonus.",
            [3] = "Jack of All Trades: + half your proficiency bonus." })[self.flag or 0]
        GameTooltip:AddLine(how, 0.75, 0.75, 0.75, true)
        GameTooltip:Show()
    end)
    r:SetScript("OnLeave", function() GameTooltip:Hide() end)
    rows[j] = r
end

-- senses and the rest, then the features and traits (scrolling)
local senses = Text(F, 10)
senses:SetPoint("TOPLEFT", F, "TOPLEFT", 30, -314)
senses:SetWidth(306)
senses:SetJustifyH("LEFT")
local traitHead = Text(F, 13, "Fonts\\MORPHEUS.TTF", RUBRIC)
traitHead:SetPoint("TOPLEFT", F, "TOPLEFT", 30, -340)
traitHead:SetText("Features & Traits")
local sf = CreateFrame("ScrollFrame", "DnDSheetFrameScroll", F, "UIPanelScrollFrameTemplate")
sf:SetPoint("TOPLEFT", F, "TOPLEFT", 30, -356)
sf:SetPoint("BOTTOMRIGHT", F, "BOTTOMRIGHT", -66, 84)
local child = CreateFrame("Frame", nil, sf)
child:SetWidth(282)
child:SetHeight(10)
sf:SetScrollChild(child)
local traits = Text(child, 10)
traits:SetPoint("TOPLEFT", child, "TOPLEFT", 0, 0)
traits:SetWidth(280)
traits:SetJustifyH("LEFT")
traits:SetSpacing(2)

local function FeatDesc(name)
    for _, f in ipairs(DnD_FEATS or {}) do if f[1] == name then return f[2] end end
end

local function TraitLines(sh)
    local L, R, F2 = {}, Hex(RUBRIC), Hex(FADED)
    local race, raceKey = UnitRace("player")
    if DnD_ClassSubclasses and DnD_ClassSubclasses() ~= "" then table.insert(L, R .. "Subclass:|r " .. DnD_ClassSubclasses()) end
    if raceKey and DnD_RACE_TRAITS and DnD_RACE_TRAITS[raceKey] then table.insert(L, R .. (race or "Race") .. ":|r " .. DnD_RACE_TRAITS[raceKey]) end
    for pick in string.gmatch(sh.picks or "", "[^,]+") do
        local kind, what = pick:match("^(%w+):(.+)$")
        if kind == "subrace" then
            table.insert(L, R .. what .. ":|r " .. (DnD_SubraceText and DnD_SubraceText(what) or ""))
        elseif kind == "feat" or kind == "feat1" then
            local name, variant = what:match("^([^:]+):(.+)$")
            name = name or what
            local d = FeatDesc(name)
            table.insert(L, string.format("%s%s:|r %s%s", R, kind == "feat1" and "Starting feat" or "Feat",
                name .. (variant and (" (" .. variant .. ")") or ""), d and (F2 .. " - " .. d .. "|r") or ""))
        elseif kind == "asi" then table.insert(L, R .. "Ability Score Improvement:|r " .. what .. " +2")
        elseif kind == "asi2" then table.insert(L, R .. "Ability Score Improvement:|r " .. what:gsub("%+", " +1, ") .. " +1")
        elseif kind == "style" then table.insert(L, R .. "Fighting Style:|r " .. what)
        elseif kind == "skill" then table.insert(L, R .. "Learned in the world:|r " .. what)
        elseif kind == "meta" then table.insert(L, R .. "Metamagic:|r " .. what)
        elseif kind == "inv" then table.insert(L, R .. "Invocation:|r " .. what)
        elseif kind == "pact" then table.insert(L, R .. "Pact Boon:|r the " .. what)
        elseif kind == "boon" then
            local res = what:match("^resist:(.+)$")
            table.insert(L, R .. "A find's gift:|r " .. (res and ("resistance to " .. string.lower(res)) or ("+1 " .. what)))
        end
    end
    local build = DnD_BuildData
    table.insert(L, R .. "Background:|r " .. ((build and build.background) or "?") ..
        ((build and not build.created) and (F2 .. "  (not built yet - the builder waits)|r") or ""))
    return L
end

local SKILL_ABBR = { "STR", "DEX", "CON", "INT", "WIS", "CHA" }
local function Render()
    local sh = DnD_SheetData
    if not sh or not F:IsShown() then return end
    local saves, skills, details
    if DnD_SheetExtras then saves, skills, details = DnD_SheetExtras() end
    local race = UnitRace("player") or ""
    local split = DnD_ClassSplitText and DnD_ClassSplitText() or ""
    who:SetText(string.format("Level %d %s  %s", sh.level or 1, race, split ~= "" and split or (sh.class or "")))
    for i, b in ipairs(boxes) do
        local v = sh.abil[i] or 10
        b.mod:SetText(Signed(Mod(v)))
        b.score:SetText(tostring(v))
        if saves then
            b.save:SetText("save " .. Signed(saves.bonus[i]))
            b.pip:SetTexture(RUBRIC[1], RUBRIC[2], RUBRIC[3])
            if saves.prof[i] then b.pip:Show() else b.pip:Hide() end
        else
            b.save:SetText("")
            b.pip:Hide()
        end
    end
    skillKey:SetText("|TInterface\\Buttons\\WHITE8X8:6:6:0:0:8:8:0:8:0:8:120:23:10|t proficient   " ..
        "|TInterface\\Buttons\\WHITE8X8:6:6:0:0:8:8:0:8:0:8:192:97:15|t expertise")
    for j, name in ipairs(DnDSkillOrder or {}) do
        local r = rows[j]
        local ab = DnDSkillAbility and DnDSkillAbility[name] or 1
        local bonus, flag
        if skills then bonus, flag = skills.bonus[j] or 0, skills.flag[j] or 0
        else
            flag = (DnD_BuildData and DnD_BuildData.skills and DnD_BuildData.skills[name]) and 1 or 0
            bonus = Mod(sh.abil[ab]) + (flag == 1 and (sh.prof or 2) or 0)
        end
        r.skill, r.value, r.flag, r.abil = name, bonus, flag, SKILL_ABBR[ab]
        r.name:SetText(name .. " " .. Hex(FADED) .. SKILL_ABBR[ab]:lower() .. "|r")
        r.bonus:SetText(Signed(bonus))
        if flag == 2 then r.pip:SetTexture(0.75, 0.38, 0.06) r.pip:SetAlpha(1)
        elseif flag == 1 then r.pip:SetTexture(RUBRIC[1], RUBRIC[2], RUBRIC[3]) r.pip:SetAlpha(1)
        elseif flag == 3 then r.pip:SetTexture(RUBRIC[1], RUBRIC[2], RUBRIC[3]) r.pip:SetAlpha(0.35)
        else r.pip:SetTexture(FADED[1], FADED[2], FADED[3]) r.pip:SetAlpha(0.25) end
    end
    local s = {}
    if details then
        table.insert(s, string.format("Passive Perception %d,  Insight %d,  Investigation %d", details.passPer, details.passIns, details.passInv))
    end
    local line2 = string.format("Speed %s m   Initiative %s   Proficiency +%d", sh.speed or "?", Signed(details and details.init or Mod(sh.abil[2])), sh.prof or 2)
    if DnD_HitDiceText and DnD_HitDiceText() ~= "" then line2 = line2 .. "   Hit dice " .. DnD_HitDiceText() end
    table.insert(s, line2)
    if details and #details.resists > 0 then table.insert(s, "Resistant to " .. string.lower(table.concat(details.resists, ", "))) end
    senses:SetText(table.concat(s, "\n"))
    traits:SetText(table.concat(TraitLines(sh), "\n"))
    child:SetHeight(math.max(10, traits:GetHeight() + 4))
    sf:UpdateScrollChildRect()
end
DnD_RenderSheetTab = Render
F:SetScript("OnShow", function()
    SendAddonMessage("DNDC", "sheet", "WHISPER", UnitName("player"))
    Render()
end)
-- the sheet's numbers changed (S^, and the saves and skills after it): redraw if it's up
function DnD_OnSheet() if F:IsShown() then Render() end end
local function After(sec, fn)
    local t, w = 0, CreateFrame("Frame")
    w:SetScript("OnUpdate", function(self, e) t = t + e if t >= sec then self:SetScript("OnUpdate", nil) fn() end end)
end
if DnD_SetDetails then
    hooksecurefunc("DnD_SetDetails", function() if F:IsShown() then After(0.05, Render) end end)
end

------------------------------------------------------------------------------ the tab itself, in WoW's Character window
for i, v in ipairs(CHARACTERFRAME_SUBFRAMES or {}) do
    if v == "SkillFrame" then CHARACTERFRAME_SUBFRAMES[i] = "DnDSheetFrame" end
end
if CharacterFrameTab4 then
    CharacterFrameTab4:SetText("Sheet")
    CharacterFrameTab4:SetScript("OnClick", function()
        ToggleCharacter("DnDSheetFrame")
        PlaySound("igCharacterInfoTab")
    end)
    CharacterFrameTab4:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:SetText("Character Sheet", 1, 1, 1)
        GameTooltip:AddLine("Abilities, saves, skills, senses, features and traits.", 1, 0.82, 0, true)
        GameTooltip:Show()
    end)
    CharacterFrameTab4:SetScript("OnLeave", function() GameTooltip:Hide() end)
    PanelTemplates_TabResize(CharacterFrameTab4, 0)
end
-- anything still asking for WoW's skill list gets the sheet
hooksecurefunc("CharacterFrame_ShowSubFrame", function(name)
    if name == "SkillFrame" then DnDSheetFrame:Show() end
end)
function DnD_OpenSheetTab()
    if not (CharacterFrame:IsShown() and F:IsShown()) then ToggleCharacter("DnDSheetFrame") end
end

-- the Character tab's level line: the classes, not the WoW class it rides on
local function LevelLine()
    local split = DnD_ClassSplitText and DnD_ClassSplitText() or ""
    if split ~= "" and CharacterLevelText then
        CharacterLevelText:SetFormattedText("Level %d %s  %s", UnitLevel("player"), UnitRace("player") or "", split)
    end
end
if PaperDollFrame_SetLevel then hooksecurefunc("PaperDollFrame_SetLevel", LevelLine) end
function DnD_OnClassSplit()
    if PaperDollFrame and PaperDollFrame:IsVisible() then LevelLine() end
    if F:IsShown() then Render() end
end
