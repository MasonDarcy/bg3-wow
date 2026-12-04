-- WoW's own window look for the D&D panels: the stock dialog frame (the Game Menu's border and title banner), the
-- quest-reward style rows the level-up card offers its choices on (an icon, the name, what it does), and the character
-- builder dressed the same way with the character's own model beside it, turning under the mouse. Loaded before
-- DnD.lua, which calls these as it builds its panels (DnD.lua is at Lua's 200-local limit).

local DIALOG = {
    bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background-Dark",
    edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border",
    tile = true, tileSize = 32, edgeSize = 32,
    insets = { left = 11, right = 12, top = 12, bottom = 11 },
}

-- the stock dialog frame with a title banner across its top edge; returns the banner's text
function DnD_BlizzDialog(f, title)
    f:SetBackdrop(DIALOG)
    f:SetBackdropColor(1, 1, 1, 1)
    f:SetBackdropBorderColor(1, 1, 1, 1)
    local h = f:CreateTexture(nil, "ARTWORK")
    h:SetTexture("Interface\\DialogFrame\\UI-DialogBox-Header")
    h:SetWidth(320)
    h:SetHeight(64)
    h:SetPoint("TOP", f, "TOP", 0, 12)
    local t = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    t:SetPoint("TOP", h, "TOP", 0, -14)
    t:SetText(title or "")
    f.banner, f.bannerArt = t, h
    return t
end

-- an inset group box drawn on the frame itself (so the frame's own text stays on top): dark fill, a fine grey edge
function DnD_InsetBox(f, x, y, w, h, alpha)
    local fill = f:CreateTexture(nil, "BACKGROUND", nil)
    fill:SetTexture(0, 0, 0, alpha or 0.38)
    fill:SetPoint("TOPLEFT", f, "TOPLEFT", x, y)
    fill:SetWidth(w)
    fill:SetHeight(h)
    local function line(a, b, ww, hh, r, g, bl, al)
        local l = f:CreateTexture(nil, "BORDER")
        l:SetTexture(r, g, bl, al)
        l:SetPoint(a, fill, b)
        if ww then l:SetWidth(ww) end
        if hh then l:SetHeight(hh) end
        return l
    end
    local top = line("TOPLEFT", "TOPLEFT", w, 1, 0.55, 0.5, 0.42, 0.7)
    local bottom = line("BOTTOMLEFT", "BOTTOMLEFT", w, 1, 0.75, 0.7, 0.6, 0.35)
    local left = line("TOPLEFT", "TOPLEFT", 1, h, 0.55, 0.5, 0.42, 0.7)
    local right = line("TOPRIGHT", "TOPRIGHT", 1, h, 0.75, 0.7, 0.6, 0.35)
    return fill
end

-- each choice's icon, by what it picks (a subrace, subclass, style, pact, invocation, metamagic, feat; "asi:STR";
-- the level-up card's pages "page:split" / "page:feats")
DnD_CHOICE_ICON = {
    ["Stormwind"] = "INV_BannerPVP_02",
    ["Lordaeron"] = "Spell_Shadow_AbominationExplosion",
    ["Kul Tiran"] = "Spell_Frost_SummonWaterElemental",
    ["Hill Dwarf"] = "Spell_Nature_StoneSkinTotem",
    ["Mountain Dwarf"] = "INV_Shield_06",
    ["Dark Iron Dwarf"] = "Spell_Fire_Incinerate",
    ["Sentinel"] = "Ability_Druid_Dash",
    ["Highborne"] = "Spell_Arcane_StarFire",
    ["Rock Gnome"] = "INV_Misc_Gear_01",
    ["Forest Gnome"] = "Spell_Nature_ProtectionformNature",
    ["Vindicator"] = "Spell_Holy_AuraOfLight",
    ["Anchorite"] = "Spell_Holy_FlashHeal",
    ["Abjuration"] = "Spell_Holy_PowerWordShield",
    ["Evocation"] = "Spell_Fire_FlameBolt",
    ["Champion"] = "Ability_Warrior_DecisiveStrike",
    ["Battle Master"] = "Ability_Warrior_Sunder",
    ["Berserker"] = "Ability_Warrior_EndlessRage",
    ["Bear Totem"] = "Ability_Racial_BearForm",
    ["Thief"] = "INV_Misc_Bag_11",
    ["Assassin"] = "Ability_Rogue_Eviscerate",
    ["Open Hand"] = "INV_Gauntlets_04",
    ["Shadow"] = "Ability_Rogue_ShadowStep",
    ["Draconic Red"] = "INV_Misc_Head_Dragon_Red",
    ["Draconic White"] = "INV_Misc_Head_Dragon_Blue",
    ["Draconic Blue"] = "INV_Misc_Head_Dragon_Bronze",
    ["Wild Magic"] = "Spell_Nature_WispSplode",
    ["Fiend"] = "Spell_Shadow_Metamorphosis",
    ["Archfey"] = "Spell_Nature_FaerieFire",
    ["Great Old One"] = "Spell_Shadow_MindRot",
    ["Lore"] = "INV_Misc_Book_09",
    ["Valor"] = "Ability_Warrior_BattleShout",
    ["Land"] = "Spell_Nature_ProtectionformNature",
    ["Moon"] = "Spell_Nature_MoonGlow",
    ["Life"] = "Spell_Holy_Renew",
    ["Tempest"] = "Spell_Nature_CallStorm",
    ["Archery"] = "Ability_Marksmanship",
    ["Defense"] = "Ability_Defend",
    ["Dueling"] = "Ability_Parry",
    ["Great Weapon Fighting"] = "INV_Axe_09",
    ["Two-Weapon Fighting"] = "Ability_DualWield",
    ["Blade"] = "INV_Sword_39",
    ["Tome"] = "INV_Misc_Book_06",
    ["Agonizing Blast"] = "Spell_Shadow_PainSpike",
    ["Armor of Shadows"] = "Spell_Shadow_AntiShadow",
    ["Beguiling Influence"] = "Spell_Shadow_ShadowWordDominate",
    ["Fiendish Vigour"] = "Spell_Shadow_LifeDrain02",
    ["Searing Blast"] = "Spell_Fire_SoulBurn",
    ["Thirsting Blade"] = "Ability_Warrior_Riposte",
    ["Empowered"] = "Spell_Arcane_ArcanePotency",
    ["Heightened"] = "Spell_Holy_MindVision",
    ["Quickened"] = "Spell_Arcane_Blink",
    ["Twinned"] = "Spell_Arcane_MassDispel",
    ["asi:STR"] = "Spell_Nature_Strength",
    ["asi:DEX"] = "Ability_Rogue_Sprint",
    ["asi:CON"] = "Spell_Holy_WordFortitude",
    ["asi:INT"] = "Spell_Holy_ArcaneIntellect",
    ["asi:WIS"] = "Spell_Holy_SealOfWisdom",
    ["asi:CHA"] = "Spell_Holy_SealOfSalvation",
    ["page:split"] = "Spell_ChargePositive",
    ["page:feats"] = "INV_Misc_Book_11",
}
DnD_CHOICE_ICON["Draconic Blue"] = "Spell_Nature_Lightning"

function DnD_ChoiceIcon(action)
    local kind, name = (action or ""):match("^pick%^(%a+)%^([^%^]+)")
    local key = action
    if kind == "asi" then key = "asi:" .. name elseif name then key = name end
    return "Interface\\Icons\\" .. (DnD_CHOICE_ICON[key] or "INV_Misc_QuestionMark")
end

-- a choice row: the icon in a slot, the name in gold, what it does under it; the whole row is the button
local rows = {}
function DnD_ChoiceRow(parent, i, width)
    rows[parent] = rows[parent] or {}
    local r = rows[parent][i]
    if not r then
        r = CreateFrame("Button", nil, parent)
        r:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
            tile = true, tileSize = 16, edgeSize = 12, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
        r:SetBackdropColor(0.1, 0.09, 0.08, 0.85)
        r:SetBackdropBorderColor(0.5, 0.45, 0.38, 0.9)
        r.icon = r:CreateTexture(nil, "ARTWORK")
        r.icon:SetWidth(32)
        r.icon:SetHeight(32)
        r.icon:SetPoint("TOPLEFT", r, "TOPLEFT", 8, -6)
        local slot = r:CreateTexture(nil, "OVERLAY")
        slot:SetTexture("Interface\\Buttons\\UI-Quickslot2")
        slot:SetWidth(56)
        slot:SetHeight(56)
        slot:SetPoint("CENTER", r.icon, "CENTER", 0, 0)
        r.name = r:CreateFontString(nil, "OVERLAY", "GameFontNormal")
        r.name:SetPoint("TOPLEFT", r.icon, "TOPRIGHT", 12, -1)
        r.name:SetJustifyH("LEFT")
        r.desc = r:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        r.desc:SetPoint("TOPLEFT", r.name, "BOTTOMLEFT", 0, -3)
        r.desc:SetJustifyH("LEFT")
        r.desc:SetSpacing(2)
        r:SetHighlightTexture("Interface\\QuestFrame\\UI-QuestTitleHighlight", "ADD")
        r:GetHighlightTexture():SetAlpha(0.5)
        r:SetScript("OnEnter", function(self) self:SetBackdropBorderColor(1, 0.82, 0, 1) end)
        r:SetScript("OnLeave", function(self) self:SetBackdropBorderColor(0.5, 0.45, 0.38, 0.9) end)
        r:SetScript("OnMouseDown", function(self) self.icon:SetPoint("TOPLEFT", self, "TOPLEFT", 9, -7) end)
        r:SetScript("OnMouseUp", function(self) self.icon:SetPoint("TOPLEFT", self, "TOPLEFT", 8, -6) end)
        rows[parent][i] = r
    end
    width = width or 456
    r:SetWidth(width)
    r.desc:SetWidth(width - 70)
    function r:Set(name, desc, icon)
        self.name:SetText(name)
        self.desc:SetText(desc or "")
        self.icon:SetTexture(icon)
        self:SetHeight(math.max(44, 14 + self.name:GetHeight() + 3 + self.desc:GetHeight()))
    end
    r:ClearAllPoints()
    return r
end
function DnD_HideChoiceRows(parent)
    for _, r in pairs(rows[parent] or {}) do r:Hide() end
end

------------------------------------------------------------------------------ the character builder
-- Called by DnD.lua once its builder is made: WoW's dialog frame, the scores and skills in inset boxes, the stock
-- round +/- buttons and page arrows, and the character's model on the left.
local PANE = 230
local function Restyle(b, kind)
    local tex = ({
        ["+"] = { "Interface\\Buttons\\UI-PlusButton-Up", "Interface\\Buttons\\UI-PlusButton-Down", "Interface\\Buttons\\UI-PlusButton-Disabled", 20 },
        ["-"] = { "Interface\\Buttons\\UI-MinusButton-Up", "Interface\\Buttons\\UI-MinusButton-Down", "Interface\\Buttons\\UI-MinusButton-Disabled", 20 },
        ["<"] = { "Interface\\Buttons\\UI-SpellbookIcon-PrevPage-Up", "Interface\\Buttons\\UI-SpellbookIcon-PrevPage-Down", "Interface\\Buttons\\UI-SpellbookIcon-PrevPage-Disabled", 26 },
        [">"] = { "Interface\\Buttons\\UI-SpellbookIcon-NextPage-Up", "Interface\\Buttons\\UI-SpellbookIcon-NextPage-Down", "Interface\\Buttons\\UI-SpellbookIcon-NextPage-Disabled", 26 },
    })[kind]
    if not tex then return end
    b:SetText("")
    b:SetNormalTexture(tex[1])
    b:SetPushedTexture(tex[2])
    b:SetDisabledTexture(tex[3])
    b:SetHighlightTexture((kind == "+" or kind == "-") and "Interface\\Buttons\\UI-PlusButton-Hilight" or "Interface\\Buttons\\UI-Common-MouseHilight", "ADD")
    for _, t in ipairs({ b:GetNormalTexture(), b:GetPushedTexture(), b:GetDisabledTexture(), b:GetHighlightTexture() }) do
        if t then t:SetTexCoord(0, 1, 0, 1) t:ClearAllPoints() t:SetAllPoints(b) end
    end
    local p, rel, rp, x, y = b:GetPoint(1)
    local grow = (tex[4] - b:GetHeight()) / 2
    b:SetWidth(tex[4])
    b:SetHeight(tex[4])
    b:ClearAllPoints()
    b:SetPoint(p, rel, rp, x, y + grow)
end

-- move everything anchored to f right by dx (f grows by dx on its left)
local function ShiftRight(f, dx)
    local function shift(o)
        local pts = {}
        for i = 1, o:GetNumPoints() do pts[i] = { o:GetPoint(i) } end
        o:ClearAllPoints()
        for _, pt in ipairs(pts) do
            local p, rel, rp, x, y = pt[1], pt[2], pt[3], pt[4] or 0, pt[5] or 0
            if rel == f or rel == nil then
                local edge = rp or p
                if edge:find("LEFT") then x = x + dx elseif not edge:find("RIGHT") then x = x + dx / 2 end
            end
            o:SetPoint(p, rel or f, rp or p, x, y)
        end
    end
    for _, c in ipairs({ f:GetChildren() }) do shift(c) end
    for _, r in ipairs({ f:GetRegions() }) do if r:GetNumPoints() > 0 then shift(r) end end
end

function DnD_StyleBuilder(f)
    -- the stock +/- and arrow buttons for the score and background steppers
    for _, c in ipairs({ f:GetChildren() }) do
        if c.GetText and c:GetObjectType() == "Button" then
            local t = c:GetText()
            if t == "+" or t == "-" or t == "<" or t == ">" then Restyle(c, t) end
        end
    end
    -- the panel: WoW's dialog, wider, the old title gone into the banner
    if f.title then f.title:Hide() end
    ShiftRight(f, PANE)
    f:SetWidth(f:GetWidth() + PANE)
    DnD_BlizzDialog(f, "Create Your Character")
    local close = CreateFrame("Button", nil, f, "UIPanelCloseButton")
    close:SetPoint("TOPRIGHT", f, "TOPRIGHT", -4, -4)
    -- the builder's sections, boxed (their own headings already sit at these heights)
    local X = PANE + 10
    DnD_InsetBox(f, X, -28, 460, 204)
    DnD_InsetBox(f, X, -234, 460, 44)
    DnD_InsetBox(f, X, -282, 460, 116)
    DnD_InsetBox(f, X, -402, 460, 80, 0.25)
    for i = 0, 5, 2 do                                    -- every other ability row striped
        local s = f:CreateTexture(nil, "BORDER")
        s:SetTexture(1, 0.85, 0.5, 0.05)
        s:SetPoint("TOPLEFT", f, "TOPLEFT", X + 2, -68 - i * 26)
        s:SetWidth(456)
        s:SetHeight(26)
    end
    -- the character, turning under the mouse
    DnD_InsetBox(f, 14, -28, PANE - 10, 452, 0.55)
    local glow = f:CreateTexture(nil, "BORDER")
    glow:SetTexture("Interface\\Glues\\CharacterCreate\\UI-CharacterCreate-Background")
    glow:SetPoint("TOPLEFT", f, "TOPLEFT", 15, -29)
    glow:SetWidth(PANE - 12)
    glow:SetHeight(390)
    glow:SetAlpha(0.35)
    local m = CreateFrame("DressUpModel", "DnDCreateModel", f)
    m:SetPoint("TOPLEFT", f, "TOPLEFT", 16, -34)
    m:SetWidth(PANE - 14)
    m:SetHeight(360)
    m:EnableMouse(true)
    m:EnableMouseWheel(true)
    local facing, zoom = 0, 0
    m:SetScript("OnShow", function(self)
        self:SetUnit("player")
        self:SetFacing(facing)
        self:SetPosition(zoom, 0, 0)
    end)
    m:SetScript("OnMouseDown", function(self) self.dragX = GetCursorPosition() end)
    m:SetScript("OnMouseUp", function(self) self.dragX = nil end)
    m:SetScript("OnUpdate", function(self)
        if self.dragX then
            local x = GetCursorPosition()
            facing = facing + (x - self.dragX) * 0.012
            self.dragX = x
            self:SetFacing(facing)
        end
    end)
    m:SetScript("OnMouseWheel", function(self, d)
        zoom = math.max(0, math.min(2.2, zoom + d * 0.3))
        self:SetPosition(zoom, 0, 0)
    end)
    local name = f:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
    name:SetPoint("TOP", f, "TOPLEFT", 14 + (PANE - 10) / 2, -404)
    local who = f:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
    who:SetPoint("TOP", name, "BOTTOM", 0, -4)
    local turn = f:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    turn:SetPoint("TOP", who, "BOTTOM", 0, -10)
    turn:SetWidth(PANE - 30)
    turn:SetText("Drag to turn, wheel to come closer.")
    f:HookScript("OnShow", function()
        name:SetText(UnitName("player"))
        local cls = DnD_SheetData and DnD_SheetData.class or UnitClass("player")
        who:SetText(string.format("%s %s", UnitRace("player") or "", cls or ""))
        m:SetUnit("player")
    end)
end
