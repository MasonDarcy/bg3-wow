-- DnD throw bar: everything you could throw, from your bags - spare daggers, handaxes and javelins, junk (rocks,
-- bottles, a net...), grenades - and your main-hand weapon if it flies. Click one: it's thrown at your target, as your
-- Action (DndSpells.cpp ThrowFromBag). What doesn't break comes down by the target as a glint you can click to pick up.
-- Open it with the key binding (Key Bindings > D&D), /bg3 throw, or the Throw action's tooltip hint.
--   TL^<entry>:<count>:<kind>:<dice>:<type>:<range>:<long>:<breaks>:<effect>^...   (kind m main hand, w weapon, j junk,
--   g grenade, p a healing potion - thrown to a friend; a long list ends "^more" and goes on in TL+^...)
-- Its own file: DnD.lua is at Lua's 200-local limit.

local GOLD = { 0.9, 0.72, 0.3 }
local SIZE, GAP, PER_ROW = 36, 4, 8
local EFFECTS = {
    poison = "A hit: CON save (DC 10) or Poisoned.",
    blind = "A hit: CON save (DC 10) or Blinded until your next turn.",
    net = "A hit: Restrained until it tears free.",
    prone = "A hit: STR save (DC 10) or knocked Prone.",
}
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local bar = CreateFrame("Frame", "DnDThrowBar", UIParent)
bar:SetWidth(PER_ROW * (SIZE + GAP) + 16)
bar:SetHeight(SIZE + 40)
bar:SetPoint("BOTTOM", UIParent, "BOTTOM", 0, 230)
bar:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
    tile = true, tileSize = 16, edgeSize = 14, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
bar:SetBackdropColor(0.06, 0.05, 0.04, 0.92)
bar:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
bar:SetMovable(true)
bar:EnableMouse(true)
bar:RegisterForDrag("LeftButton")
bar:SetClampedToScreen(true)
bar:SetScript("OnDragStart", bar.StartMoving)
bar:SetScript("OnDragStop", function(self)
    self:StopMovingOrSizing()
    local p, _, rp, x, y = self:GetPoint()
    if DnDSaved then DnDSaved.throwPos = { p, rp, x, y } end
end)
bar:Hide()

local title = bar:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
title:SetPoint("TOPLEFT", 10, -8)
title:SetText("Throw  |cff9a8a70- at your target, as your Action|r")
local close = CreateFrame("Button", nil, bar, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", 2, 2)
close:SetScript("OnClick", function() bar:Hide() if DnDSaved then DnDSaved.throwOpen = false end end)
local empty = bar:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
empty:SetPoint("TOPLEFT", 12, -28)
empty:SetPoint("RIGHT", -12, 0)
empty:SetJustifyH("LEFT")
empty:SetText("Nothing to throw. Spare daggers, handaxes and javelins go here, and the junk the fallen leave - rocks, "
    .. "bottles, a net - and grenades.")

local list, pending = {}, {}
local slots = {}

local function Tip(self)
    local t = self.t
    if not t then return end
    GameTooltip:SetOwner(self, "ANCHOR_TOP")
    local name = GetItemInfo(t.entry) or "?"
    GameTooltip:AddLine(name .. (t.count > 1 and ("  |cffffffffx" .. t.count .. "|r") or ""), 1, 0.82, 0)
    if t.kind == "g" then
        GameTooltip:AddLine("A grenade: a 3 m burst at your target's feet, Dexterity save DC 13. Used up.", 1, 1, 1, true)
    elseif t.kind == "p" then
        GameTooltip:AddLine("A healing potion, thrown to a friend up to 18 m off (a Bonus Action): a Dexterity roll against "
            .. "10 - on a hit they get the healing, on a miss it smashes at their feet.", 1, 1, 1, true)
    else
        local dmg = (t.dice == "" or t.dice == "0") and (t.kind == "j" and "No damage" or "Its own dice")
            or (t.dice .. (t.dtype ~= "" and (" " .. t.dtype) or ""))
        GameTooltip:AddLine(string.format("%s, %s m (%s m at disadvantage).", dmg, t.range, t.long), 1, 1, 1, true)
        if t.kind == "m" then
            GameTooltip:AddLine("Your main-hand weapon: it comes back to your hand.", 0.6, 0.9, 0.6, true)
        elseif t.kind == "j" then
            GameTooltip:AddLine("Improvised: your Strength; proficient only with Tavern Brawler.", 0.8, 0.8, 0.8, true)
        end
        if EFFECTS[t.effect] then GameTooltip:AddLine(EFFECTS[t.effect], 0.9, 0.7, 1, true) end
        if t.kind ~= "m" then
            local b = tonumber(t.breaks) or 0
            GameTooltip:AddLine(b >= 100 and "It breaks." or (b > 0 and string.format("It may break (%d in 100); if not, you can "
                .. "pick it up again.", b) or "It lands by the target: click the glint to pick it up again."), 0.7, 0.7, 0.7, true)
        end
    end
    GameTooltip:AddLine(t.kind == "p" and "Click: throw it to your target." or "Click: throw it at your target.", 0.5, 0.8, 1)
    GameTooltip:Show()
end

local function Slot(i)
    local b = slots[i]
    if b then return b end
    b = CreateFrame("Button", nil, bar)
    b:SetWidth(SIZE)
    b:SetHeight(SIZE)
    b.icon = b:CreateTexture(nil, "ARTWORK")
    b.icon:SetAllPoints()
    b.count = b:CreateFontString(nil, "OVERLAY", "NumberFontNormal")
    b.count:SetPoint("BOTTOMRIGHT", -2, 2)
    b.tag = b:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    b.tag:SetPoint("TOPLEFT", 2, -2)
    b:SetHighlightTexture("Interface\\Buttons\\ButtonHilight-Square")
    b:SetScript("OnEnter", Tip)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnClick", function(self)
        if not self.t then return end
        if self.t.kind == "p" then
            if not UnitExists("target") or not UnitIsPlayer("target") or UnitIsUnit("target", "player")
                or UnitIsEnemy("player", "target") then
                UIErrorsFrame:AddMessage("Target the friend you want to throw it to.", 1, 0.3, 0.2)
                return
            end
        elseif not UnitExists("target") or UnitIsPlayer("target") or UnitIsDead("target") then
            UIErrorsFrame:AddMessage("Target what you want to hit first.", 1, 0.3, 0.2)
            return
        end
        Send("throw^" .. (self.t.kind == "m" and "main" or self.t.entry))
    end)
    slots[i] = b
    return b
end

local function Render()
    for i, t in ipairs(list) do
        local b = Slot(i)
        b.t = t
        b:ClearAllPoints()
        b:SetPoint("TOPLEFT", 8 + ((i - 1) % PER_ROW) * (SIZE + GAP), -24 - math.floor((i - 1) / PER_ROW) * (SIZE + GAP))
        b.icon:SetTexture(GetItemIcon(t.entry) or "Interface\\Icons\\INV_Misc_QuestionMark")
        b.count:SetText(t.count > 1 and t.count or "")
        b.tag:SetText(t.kind == "m" and "|cff80ff80hand|r" or "")
        b:Show()
    end
    for i = #list + 1, #slots do slots[i]:Hide() slots[i].t = nil end
    local rows = math.max(1, math.ceil(#list / PER_ROW))
    if #list == 0 then empty:Show() bar:SetHeight(64) else empty:Hide() bar:SetHeight(rows * (SIZE + GAP) + 30) end
end

-- the server's list (DnD.lua routes TL here)
function DnD_ThrowList(msg)
    local f = { strsplit("^", msg) }
    if f[1] == "TL" then pending = {} end
    local more = false
    for i = 2, #f do
        if f[i] == "more" then
            more = true
        elseif f[i] ~= "" then
            local e, n, kind, dice, dtype, range, long, breaks, effect = strsplit(":", f[i])
            table.insert(pending, { entry = tonumber(e), count = tonumber(n) or 1, kind = kind or "j", dice = dice or "",
                dtype = dtype or "", range = range or "6", long = long or "18", breaks = breaks or "0", effect = effect or "" })
        end
    end
    if not more then
        list = pending
        pending = {}
        Render()
    end
end

function DnD_ToggleThrow()
    if bar:IsShown() then
        bar:Hide()
    else
        bar:Show()
        Send("throwlist")
    end
    if DnDSaved then DnDSaved.throwOpen = bar:IsShown() end
end
-- (the Throw action with nothing throwable in hand opens the bar - the server says "TO" - and sends the list after it)
function DnD_OpenThrow()
    if not bar:IsShown() then
        bar:Show()
        if DnDSaved then DnDSaved.throwOpen = true end
    end
end
BINDING_NAME_DND_THROW = "Throw Bar"

-- the bags changed (a pickup, a loot, a purchase): ask again, at most twice a second
local dirty, wait = false, 0
local ev = CreateFrame("Frame")
ev:RegisterEvent("BAG_UPDATE")
ev:RegisterEvent("UNIT_INVENTORY_CHANGED")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:SetScript("OnEvent", function(_, event, unit)
    if event == "PLAYER_ENTERING_WORLD" then
        local s = DnDSaved and DnDSaved.throwPos
        if s then bar:ClearAllPoints() bar:SetPoint(s[1], UIParent, s[2], s[3], s[4]) end
        if DnDSaved and DnDSaved.throwOpen then bar:Show() dirty = true end
        return
    end
    if event == "UNIT_INVENTORY_CHANGED" and unit ~= "player" then return end
    if bar:IsShown() then dirty = true end
end)
ev:SetScript("OnUpdate", function(_, dt)
    wait = wait - dt
    if dirty and wait <= 0 then
        dirty, wait = false, 0.5
        Send("throwlist")
    end
end)

-- (for tools/smoke tests)
DnDThrow_State = function() return bar:IsShown(), #list end
