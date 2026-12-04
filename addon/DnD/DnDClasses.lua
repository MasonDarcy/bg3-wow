-- The Classes window (the Talents button on the bar, and N): your classes level by level, and - at a level-up - the
-- class the new level goes to (BG3's multiclassing: any class, no minimums; the server's DndClasses.cpp / DndLevels.cpp).
-- Built like Blizzard's own panels: it docks on the left beside the Character window and the spellbook, has their frame,
-- portrait and tabs, and Escape closes it.
--   CL^<levels still to choose>^<class:level:subclass;...>^<respec, copper>^<each level's class, 1 up; "?" to choose>
--   CF^<class>^<class level>^<features, |-separated>   (the levels you have)
--   CN^<class>^<its next level>^<features>^<hit die>^<casting ability>^<subclasses>^<your subclass in it>
--   CE                                                 (the end of a CF / CN batch)
-- A choice waiting (LP^...) makes the button glow; a class to choose (LP^class^<level>) opens the window on its picker.

local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local ORDER = { "Fighter", "Barbarian", "Rogue", "Monk", "Wizard", "Warlock", "Bard", "Druid", "Cleric" }
local ICON = {
    Fighter = "Interface\\Icons\\INV_Sword_27",
    Barbarian = "Interface\\Icons\\Ability_Racial_BloodRage",
    Rogue = "Interface\\Icons\\Ability_Stealth",
    Monk = "Interface\\Icons\\Ability_Kick",
    Wizard = "Interface\\Icons\\Spell_Holy_MagicalSentry",
    Warlock = "Interface\\Icons\\Spell_Shadow_ShadowBolt",
    Bard = "Interface\\Icons\\INV_Misc_Drum_01",
    Druid = "Interface\\Icons\\Spell_Nature_Regeneration",
    Cleric = "Interface\\Icons\\Spell_Holy_HolyBolt",
    ["?"] = "Interface\\Icons\\INV_Misc_QuestionMark",
}
DnD_CLASS_ICON = ICON
-- what each class is, in a line (systems only)
local BLURB = {
    Fighter = "Armour, every weapon, a fighting style; Second Wind, Action Surge, and Extra Attack at 5.",
    Barbarian = "Rage, Unarmored Defense (CON), Reckless Attack, a primal path at 3; Extra Attack at 5.",
    Rogue = "Sneak Attack, Expertise, Cunning Action as a Bonus Action; an archetype at 3.",
    Monk = "Martial Arts, ki, Unarmored Defense (WIS) and movement; Extra Attack at 5.",
    Wizard = "The arcane spellbook, cast with Intelligence; Arcane Recovery; a school at 2.",
    Warlock = "Pact Magic that comes back on a short rest, Eldritch Blast, invocations; a patron at 1.",
    Bard = "Spells cast with Charisma, Bardic Inspiration, Jack of All Trades; a college at 3.",
    Druid = "Spells cast with Wisdom, Wild Shape at 2; a circle at 2.",
    Cleric = "Spells cast with Wisdom, a domain at 1, Channel Divinity at 2.",
}

local GOLD, GREY, WHITE, PURPLE, GREEN = "|cffffd100", "|cff9a8a70", "|cffffffff", "|cffc8a0ff", "|cff80ff80"
local state = { pending = 0, classes = {}, byName = {}, levels = {}, respec = 0, choice = "", level = 1 }
local info = { feats = {}, next = {} }
local building
local selected
local Refresh

function DnD_ClassLevel(name) return state.byName[name] or 0 end
function DnD_ClassSplitText()
    local parts = {}
    for _, c in ipairs(state.classes) do table.insert(parts, c.name .. " " .. c.level) end
    return table.concat(parts, " / ")
end
local HIT_DIE = { Fighter = 10, Barbarian = 12, Rogue = 8, Monk = 8, Wizard = 6, Warlock = 8, Bard = 8, Druid = 8, Cleric = 8 }
function DnD_HitDiceText()
    local parts = {}
    for _, c in ipairs(state.classes) do table.insert(parts, c.level .. "d" .. (HIT_DIE[c.name] or 8)) end
    return table.concat(parts, " + ")
end
function DnD_ClassSubclasses()
    local parts = {}
    for _, c in ipairs(state.classes) do if c.sub ~= "" then table.insert(parts, c.sub) end end
    return table.concat(parts, ", ")
end

local function Money(copper)
    if GetCoinTextureString then return GetCoinTextureString(copper or 0) end
    return string.format("%dg %ds", math.floor((copper or 0) / 10000), math.floor((copper or 0) / 100) % 100)
end

------------------------------------------------------------------------------ the frame (Blizzard's, left-docked)
local F = CreateFrame("Frame", "DnDClassFrame", UIParent)
F:SetWidth(384)
F:SetHeight(512)
F:SetPoint("TOPLEFT", UIParent, "TOPLEFT", 0, -104)
F:SetHitRectInsets(0, 30, 0, 75)
F:EnableMouse(true)
F:SetToplevel(true)
F:Hide()
UIPanelWindows["DnDClassFrame"] = { area = "left", pushable = 5, whileDead = 1 }

local portrait = F:CreateTexture(nil, "BACKGROUND")
portrait:SetWidth(60)
portrait:SetHeight(60)
portrait:SetPoint("TOPLEFT", 7, -6)
for _, a in ipairs({ { "TopLeft", 256, 2, -1 }, { "TopRight", 128, 258, -1 }, { "BottomLeft", 256, 2, -257 },
                     { "BottomRight", 128, 258, -257 } }) do
    local t = F:CreateTexture(nil, "BORDER")
    t:SetTexture("Interface\\PaperDollInfoFrame\\UI-Character-General-" .. a[1])
    t:SetWidth(a[2])
    t:SetHeight(256)
    t:SetPoint("TOPLEFT", a[3], a[4])
end
local title = F:CreateFontString(nil, "OVERLAY", "GameFontNormal")
title:SetPoint("TOP", F, "TOP", 6, -17)
title:SetText("Classes & Levels")
local close = CreateFrame("Button", "DnDClassFrameCloseButton", F, "UIPanelCloseButton")
close:SetPoint("CENTER", F, "TOPRIGHT", -44, -25)
local subtitle = F:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
subtitle:SetPoint("TOP", F, "TOP", 6, -46)

-- two pages, with Blizzard's tabs along the bottom
local pages = {}
for i = 1, 2 do
    local pg = CreateFrame("Frame", nil, F)
    pg:SetAllPoints(F)
    pg:Hide()
    pages[i] = pg
end
local tabs = {}
for i, text in ipairs({ "Your Classes", "All Classes" }) do
    local t = CreateFrame("Button", "DnDClassFrameTab" .. i, F, "CharacterFrameTabButtonTemplate")
    t:SetID(i)
    t:SetText(text)
    if i == 1 then t:SetPoint("BOTTOMLEFT", F, "BOTTOMLEFT", 11, 46)
    else t:SetPoint("LEFT", tabs[i - 1], "RIGHT", -16, 0) end
    t:SetScript("OnClick", function(self)
        PanelTemplates_SetTab(F, self:GetID())
        PlaySound("igCharacterInfoTab")
        Refresh()
    end)
    tabs[i] = t
end
PanelTemplates_SetNumTabs(F, 2)
PanelTemplates_SetTab(F, 1)

-- a scroll area on a page: a ScrollFrame with Blizzard's bar and a child to put lines on
local function Scroller(parent, name, top, bottom)
    local sf = CreateFrame("ScrollFrame", name, parent, "UIPanelScrollFrameTemplate")
    sf:SetPoint("TOPLEFT", parent, "TOPLEFT", 26, top)
    sf:SetPoint("BOTTOMRIGHT", parent, "BOTTOMRIGHT", -66, bottom)
    local child = CreateFrame("Frame", nil, sf)
    child:SetWidth(286)
    child:SetHeight(10)
    sf:SetScrollChild(child)
    child.lines, child.icons, child.used, child.iconsUsed = {}, {}, 0, 0
    return sf, child
end

local function Reset(child)
    for _, l in ipairs(child.lines) do l:Hide() end
    for _, t in ipairs(child.icons) do t:Hide() end
    child.used, child.iconsUsed, child.y = 0, 0, -2
end
-- a line of text (font, x indent, width); returns it
local function Line(child, text, font, x, width, gap)
    child.used = child.used + 1
    local l = child.lines[child.used]
    if not l then
        l = child:CreateFontString(nil, "OVERLAY")
        l:SetJustifyH("LEFT")
        l:SetSpacing(2)
        child.lines[child.used] = l
    end
    l:SetFontObject(font or GameFontHighlightSmall)
    l:SetWidth(width or (286 - (x or 0)))
    l:ClearAllPoints()
    l:SetPoint("TOPLEFT", child, "TOPLEFT", x or 0, child.y - (gap or 0))
    l:SetText(text)
    l:Show()
    child.y = child.y - (gap or 0) - l:GetHeight() - 3
    return l
end
local function Icon(child, tex, x, size)
    child.iconsUsed = child.iconsUsed + 1
    local t = child.icons[child.iconsUsed]
    if not t then
        t = child:CreateTexture(nil, "ARTWORK")
        child.icons[child.iconsUsed] = t
    end
    t:SetTexture(tex)
    t:SetTexCoord(0.07, 0.93, 0.07, 0.93)
    t:SetWidth(size)
    t:SetHeight(size)
    t:ClearAllPoints()
    t:SetPoint("TOPLEFT", child, "TOPLEFT", x, child.y)
    t:Show()
    return t
end
local function Finish(child) child:SetHeight(math.max(10, -child.y + 4)) end

------------------------------------------------------------------------------ page 1: your classes
local P1 = pages[1]
-- the levels, one slot each: the class it was taken in
local track = {}
for i = 1, 6 do
    local b = CreateFrame("Button", nil, P1)
    b:SetWidth(36)
    b:SetHeight(36)
    b:SetPoint("TOPLEFT", P1, "TOPLEFT", 33 + (i - 1) * 53, -78)
    b.icon = b:CreateTexture(nil, "ARTWORK")
    b.icon:SetAllPoints(b)
    b.border = b:CreateTexture(nil, "OVERLAY")
    b.border:SetTexture("Interface\\Buttons\\UI-Quickslot2")
    b.border:SetWidth(62)
    b.border:SetHeight(62)
    b.border:SetPoint("CENTER", b, "CENTER", 0, -1)
    b.num = b:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    b.num:SetPoint("TOP", b, "BOTTOM", 0, -4)
    b.num:SetText(i)
    b:SetHighlightTexture("Interface\\Buttons\\ButtonHilight-Square", "ADD")
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        local cls = state.levels[i]
        if i > state.level then
            GameTooltip:AddLine("Level " .. i, 0.6, 0.6, 0.6)
            GameTooltip:AddLine("Not reached yet.", 0.6, 0.6, 0.6)
        elseif cls == "?" then
            GameTooltip:AddLine("Level " .. i .. ": choose its class", 1, 0.82, 0)
            GameTooltip:AddLine("Any class - one you have, or a new one.", 1, 1, 1, true)
        elseif cls then
            local n = 0
            for j = 1, i do if state.levels[j] == cls then n = n + 1 end end
            GameTooltip:AddLine(string.format("Level %d: %s %d", i, cls, n), 1, 0.82, 0)
            local f = info.feats[cls] and info.feats[cls][n]
            for line in string.gmatch(f or "", "[^|]+") do GameTooltip:AddLine("- " .. line, 1, 1, 1, true) end
        end
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnClick", function()
        if state.levels[i] == "?" then
            PanelTemplates_SetTab(F, 2)
            Refresh()
        end
    end)
    track[i] = b
end
local yourScroll, yourChild = Scroller(P1, "DnDClassFrameYourScroll", -136, 118)
local respecNote = P1:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
respecNote:SetPoint("BOTTOMLEFT", P1, "BOTTOMLEFT", 28, 86)
respecNote:SetWidth(200)
respecNote:SetJustifyH("LEFT")
local chooseNow = CreateFrame("Button", nil, P1, "UIPanelButtonTemplate")
chooseNow:SetWidth(110)
chooseNow:SetHeight(22)
chooseNow:SetPoint("BOTTOMRIGHT", P1, "BOTTOMRIGHT", -44, 86)
chooseNow:SetText("Choose now")
chooseNow:SetScript("OnClick", function()
    if state.pending > 0 then
        PanelTemplates_SetTab(F, 2)
        Refresh()
    else
        Send("pending")                      -- (the server sends the choice again: its card opens)
    end
end)
local choiceText = P1:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
choiceText:SetPoint("BOTTOMRIGHT", chooseNow, "TOPRIGHT", 0, 4)

local CHOICE_NAMES = { subrace = "your people", style = "a fighting style", feat1 = "a starting feat", subclass = "a subclass",
    pact = "a pact boon", inv = "invocations", meta = "metamagic", asi = "an ability improvement", class = "a class" }

local function RenderYours()
    for i, b in ipairs(track) do
        local cls = state.levels[i]
        if i > state.level or not cls then
            b.icon:SetTexture(ICON["?"])
            b.icon:SetDesaturated(true)
            b.icon:SetAlpha(0.25)
            b.num:SetTextColor(0.5, 0.5, 0.5)
        else
            b.icon:SetTexture(ICON[cls] or ICON["?"])
            b.icon:SetDesaturated(false)
            b.icon:SetAlpha(1)
            if cls == "?" then b.num:SetTextColor(0.25, 1, 0.25) else b.num:SetTextColor(1, 0.82, 0) end
        end
        b.icon:SetTexCoord(0.07, 0.93, 0.07, 0.93)
    end
    local c = yourChild
    Reset(c)
    if #state.classes == 0 then
        Line(c, GREY .. "Asking the server...|r")
    end
    for _, cl in ipairs(state.classes) do
        Icon(c, ICON[cl.name] or ICON["?"], 0, 22)
        local head = string.format("%s%s %d|r%s", GOLD, cl.name, cl.level, cl.sub ~= "" and ("  " .. PURPLE .. cl.sub .. "|r") or "")
        local l = Line(c, head, GameFontNormal, 28, 258)
        c.y = c.y + l:GetHeight() + 3 - 22 - 2           -- (the line sits beside the icon; the next goes under the icon)
        local feats = info.feats[cl.name] or {}
        for lv = 1, cl.level do
            local text = feats[lv]
            if text and text ~= "" then
                local parts = {}
                for f in string.gmatch(text, "[^|]+") do table.insert(parts, f) end
                Line(c, string.format("%s%d|r  %s", GOLD, lv, table.concat(parts, "\n    ")), GameFontHighlightSmall, 8, 276, 2)
            end
        end
        c.y = c.y - 8
    end
    Finish(c)
    yourScroll:UpdateScrollChildRect()
    respecNote:SetText(state.respec > 0 and ("Brother Marrow, at any graveyard, will unmake every choice your levels made, for " ..
        Money(state.respec) .. ".") or "")
    local kind = state.choice:match("^([^%^]+)")
    if kind then
        choiceText:SetText("Waiting: " .. (CHOICE_NAMES[kind] or kind))
        choiceText:Show()
        chooseNow:Show()
    else
        choiceText:Hide()
        chooseNow:Hide()
    end
end

------------------------------------------------------------------------------ page 2: every class (and the pick)
local P2 = pages[2]
local ask = P2:CreateFontString(nil, "OVERLAY", "GameFontNormal")
ask:SetPoint("TOPLEFT", P2, "TOPLEFT", 28, -76)
ask:SetWidth(300)
ask:SetJustifyH("LEFT")
local cards = {}
for i, name in ipairs(ORDER) do
    local b = CreateFrame("Button", nil, P2)
    b:SetWidth(100)
    b:SetHeight(40)
    b:SetPoint("TOPLEFT", P2, "TOPLEFT", 24 + ((i - 1) % 3) * 104, -96 - math.floor((i - 1) / 3) * 44)
    b.icon = b:CreateTexture(nil, "ARTWORK")
    b.icon:SetWidth(32)
    b.icon:SetHeight(32)
    b.icon:SetPoint("LEFT", b, "LEFT", 4, 0)
    b.icon:SetTexture(ICON[name])
    b.icon:SetTexCoord(0.07, 0.93, 0.07, 0.93)
    b.name = b:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    b.name:SetPoint("TOPLEFT", b.icon, "TOPRIGHT", 5, -3)
    b.name:SetText(name)
    b.sub = b:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    b.sub:SetPoint("BOTTOMLEFT", b.icon, "BOTTOMRIGHT", 5, 3)
    b:SetHighlightTexture("Interface\\QuestFrame\\UI-QuestTitleHighlight", "ADD")
    b:SetScript("OnClick", function()
        selected = name
        PlaySound("igMainMenuOptionCheckBoxOn")
        Refresh()
    end)
    b.class = name
    cards[i] = b
end
local detailScroll, detailChild = Scroller(P2, "DnDClassFrameDetailScroll", -232, 114)
local take = CreateFrame("Button", nil, P2, "UIPanelButtonTemplate")
take:SetWidth(210)
take:SetHeight(22)
take:SetPoint("BOTTOM", P2, "BOTTOMLEFT", 185, 86)
take:SetScript("OnClick", function()
    if not selected or state.pending <= 0 then return end
    PlaySound("igMainMenuOptionCheckBoxOn")
    Send("pick^class^" .. selected)
    take:Disable()                           -- (until the server answers)
end)

local function RenderAll()
    local lvl = state.level - state.pending + 1
    if state.pending > 0 then
        ask:SetText(string.format("Level %d: choose its class", lvl))
    else
        ask:SetText(GREY .. "What the next level in each class would bring.|r")
    end
    if not selected then selected = (state.classes[1] and state.classes[1].name) or ORDER[1] end
    for _, b in ipairs(cards) do
        local have = state.byName[b.class] or 0
        b.sub:SetText(have > 0 and (have .. " -> " .. (have + 1)) or "new")
        if have > 0 then b.sub:SetTextColor(0.25, 1, 0.25) else b.sub:SetTextColor(0.6, 0.6, 0.6) end
        if b.class == selected then b:LockHighlight() else b:UnlockHighlight() end
    end
    local c = detailChild
    Reset(c)
    local n = info.next[selected]
    local have = state.byName[selected] or 0
    Icon(c, ICON[selected], 0, 30)
    local l = Line(c, string.format("%s%s %d|r", GOLD, selected, have + 1), GameFontNormalLarge, 38, 248)
    c.y = c.y + l:GetHeight() + 3 - 32
    if n then
        Line(c, string.format("Hit die %sd%d|r%s", WHITE, n.die, n.cast ~= "" and ("     Spellcasting: " .. WHITE .. n.cast .. "|r") or ""),
            GameFontHighlightSmall, 0, 286, 2)
    end
    Line(c, GREY .. (BLURB[selected] or "") .. "|r", GameFontHighlightSmall, 0, 286, 2)
    if n and n.level > 6 then
        Line(c, GREY .. "As far as levels go, for now.|r", GameFontHighlightSmall, 0, 286, 6)
    elseif n then
        Line(c, string.format("%sAt %s %d:|r", GOLD, selected, n.level), GameFontNormalSmall, 0, 286, 8)
        for f in string.gmatch(n.features or "", "[^|]+") do Line(c, "- " .. f, GameFontHighlightSmall, 6, 280, 0) end
        if n.features == "" then Line(c, GREY .. "Nothing new at this level but the hit points.|r", GameFontHighlightSmall, 6, 280) end
        if n.subs ~= "" then
            Line(c, string.format("%sSubclasses:|r %s%s", GOLD, n.subs:gsub(",", ", "),
                n.mine ~= "" and ("  " .. PURPLE .. "(yours: " .. n.mine .. ")|r") or ""), GameFontHighlightSmall, 0, 286, 8)
        end
    end
    if have == 0 and #state.classes > 0 then
        Line(c, GREY .. "A new class: your saving throws and starting skills stay your first class's. Its spells use its own " ..
            "ability and its own level; spell slots pool together.|r", GameFontHighlightSmall, 0, 286, 8)
    end
    Finish(c)
    detailScroll:UpdateScrollChildRect()
    detailScroll:SetVerticalScroll(0)
    if state.pending > 0 then
        take:SetText("Take a level in " .. selected)
        take:Enable()
        take:Show()
    else
        take:Hide()
    end
end

Refresh = function()
    if not F:IsShown() then return end
    subtitle:SetText(string.format("Level %d%s", state.level, #state.classes > 0 and ("   " .. DnD_ClassSplitText()) or ""))
    local tab = PanelTemplates_GetSelectedTab(F) or 1
    pages[1]:SetShown(tab == 1)
    pages[2]:SetShown(tab == 2)
    tabs[2]:SetText(state.pending > 0 and (GREEN .. "Level Up!|r") or "All Classes")
    PanelTemplates_TabResize(tabs[2], 0)
    if tab == 1 then RenderYours() else RenderAll() end
end
-- (3.3.5's frames have no SetShown)
for _, pg in ipairs(pages) do
    if not pg.SetShown then pg.SetShown = function(self, on) if on then self:Show() else self:Hide() end end end
end

F:SetScript("OnShow", function()
    SetPortraitTexture(portrait, "player")
    PlaySound("igCharacterInfoOpen")
    Send("classinfo")
    if state.pending > 0 then PanelTemplates_SetTab(F, 2) end
    Refresh()
    if UpdateMicroButtons then UpdateMicroButtons() end
end)
F:SetScript("OnHide", function()
    PlaySound("igCharacterInfoClose")
    if UpdateMicroButtons then UpdateMicroButtons() end
end)

------------------------------------------------------------------------------ the server's messages
function DnD_Classes(msg)
    local f = { strsplit("^", msg) }
    if f[1] == "CL" then
        state.pending = tonumber(f[2]) or 0
        state.classes, state.byName = {}, {}
        for name, lvl, sub in string.gmatch(f[3] or "", "([^:;]+):(%d+):([^;]*)") do
            table.insert(state.classes, { name = name, level = tonumber(lvl), sub = sub })
            state.byName[name] = tonumber(lvl)
        end
        state.respec = tonumber(f[4]) or 0
        state.levels = {}
        for c in string.gmatch(f[5] or "", "[^,]+") do table.insert(state.levels, c) end
        state.level = #state.levels > 0 and #state.levels or (UnitLevel("player") or 1)
        if state.pending <= 0 and PanelTemplates_GetSelectedTab(F) == 2 and F:IsShown() and selected then
            -- (the level's class just chosen: back to the classes, with the new level in its slot)
            PanelTemplates_SetTab(F, 1)
        end
        if DnD_OnClassSplit then DnD_OnClassSplit() end
        Refresh()
    elseif f[1] == "CF" or f[1] == "CN" then
        building = building or { feats = {}, next = {} }
        if f[1] == "CF" then
            building.feats[f[2]] = building.feats[f[2]] or {}
            building.feats[f[2]][tonumber(f[3]) or 0] = f[4] or ""
        else
            building.next[f[2]] = { level = tonumber(f[3]) or 1, features = f[4] or "", die = tonumber(f[5]) or 8, cast = f[6] or "",
                subs = f[7] or "", mine = f[8] or "" }
        end
    elseif f[1] == "CE" then
        if building then info = building end
        building = nil
        Refresh()
    end
end

-- DnD.lua passes every pending choice through here (LP^...): a class to choose opens the picker; any choice glows
function DnD_ClassChoice(choice)
    state.choice = choice or ""
    if TalentMicroButton and SetButtonPulse then
        if state.choice ~= "" then SetButtonPulse(TalentMicroButton, 60, 1) else SetButtonPulse(TalentMicroButton, 0, 1) end
    end
    if state.choice:find("^class") then
        selected = nil
        PanelTemplates_SetTab(F, 2)
        if not F:IsShown() then ShowUIPanel(F) end
    end
    Refresh()
end

------------------------------------------------------------------------------ the Talents button and N
if TalentMicroButton then
    TALENTS_BUTTON = "Classes & Levels"
    NEWBIE_TOOLTIP_TALENTS = "Your classes, level by level - and at a level-up, the class the new level goes to."
    TalentMicroButton.minLevel = 1
    TalentMicroButton.tooltipText = MicroButtonTooltipText and MicroButtonTooltipText(TALENTS_BUTTON, "TOGGLETALENTS") or TALENTS_BUTTON
    TalentMicroButton.newbieText = NEWBIE_TOOLTIP_TALENTS
    TalentMicroButton:SetScript("OnShow", nil)
    TalentMicroButton:Show()
    TalentMicroButton:Enable()
end
function ToggleTalentFrame()
    if F:IsShown() then HideUIPanel(F) else ShowUIPanel(F) end
end
if UpdateMicroButtons then
    hooksecurefunc("UpdateMicroButtons", function()
        if not TalentMicroButton then return end
        if F:IsShown() then
            TalentMicroButton:SetButtonState("PUSHED", 1)
        else
            TalentMicroButton:Enable()
            TalentMicroButton:SetButtonState("NORMAL")
        end
    end)
end
SLASH_DNDCLASSES1 = "/classes"
SlashCmdList.DNDCLASSES = ToggleTalentFrame
