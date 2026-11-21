-- DnD inspect: what you can tell about the creature you target - an eye on the target frame, /bg3 inspect, or a key
-- (Key Bindings > D&D). The server decides how much (DndRules.cpp Inspect): a passive Perception or lore score against
-- the creature's DC - the better you know its kind, the more you see:
--   IH^<name>^<kind>^<tier 0-3>^<how you know>^<what would tell more>    IL^<label>^<text> ...    IE
-- Free: in a fight or out. Its own file: DnD.lua is at Lua's 200-local limit.

local GOLD = { 0.9, 0.72, 0.3 }
local TIERS = { [0] = "a glance", "a fair look", "a good read", "you know its kind well" }
local function Ask() SendAddonMessage("DNDC", "inspect", "WHISPER", UnitName("player")) end

-- ---------------------------------------------------------------- the panel
local panel = CreateFrame("Frame", "DnDInspect", UIParent)
panel:SetWidth(330)
panel:SetHeight(120)
panel:SetPoint("LEFT", UIParent, "CENTER", 220, 60)
panel:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
    tile = true, tileSize = 16, edgeSize = 14, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
panel:SetBackdropColor(0.06, 0.05, 0.04, 0.94)
panel:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
panel:SetMovable(true)
panel:EnableMouse(true)
panel:RegisterForDrag("LeftButton")
panel:SetClampedToScreen(true)
panel:SetScript("OnDragStart", panel.StartMoving)
panel:SetScript("OnDragStop", function(self)
    self:StopMovingOrSizing()
    local p, _, rp, x, y = self:GetPoint()
    if DnDSaved then DnDSaved.inspectPos = { p, rp, x, y } end
end)
panel:Hide()
tinsert(UISpecialFrames, "DnDInspect")                 -- Escape closes it

local title = panel:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
title:SetPoint("TOPLEFT", 12, -10)
title:SetPoint("RIGHT", -30, 0)
title:SetJustifyH("LEFT")
local sub = panel:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
sub:SetPoint("TOPLEFT", title, "BOTTOMLEFT", 0, -3)
sub:SetPoint("RIGHT", -12, 0)
sub:SetJustifyH("LEFT")
local close = CreateFrame("Button", nil, panel, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", 2, 2)
local foot = panel:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
foot:SetPoint("BOTTOMLEFT", 12, 9)
foot:SetPoint("RIGHT", -12, 0)
foot:SetJustifyH("LEFT")

local rows = {}
local function Row(i)
    local r = rows[i]
    if r then return r end
    r = {}
    r.label = panel:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    r.label:SetWidth(86)
    r.label:SetJustifyH("LEFT")
    r.label:SetJustifyV("TOP")
    r.text = panel:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    r.text:SetWidth(218)
    r.text:SetJustifyH("LEFT")
    r.text:SetJustifyV("TOP")
    rows[i] = r
    return r
end

local lines, head = {}, nil
local function Render()
    if not head then return end
    title:SetText(head.name)
    sub:SetText(string.format("|cffc8a0ff%s|r  |cff9a8a70- %s (%s)|r", head.kind, TIERS[head.tier] or "", head.how))
    local y = -48
    for i, l in ipairs(lines) do
        local r = Row(i)
        r.label:ClearAllPoints()
        r.label:SetPoint("TOPLEFT", 12, y)
        r.label:SetText(l[1])
        r.text:ClearAllPoints()
        r.text:SetPoint("TOPLEFT", 100, y)
        r.text:SetText(l[2])
        r.label:Show()
        r.text:Show()
        y = y - math.max(r.text:GetHeight(), 12) - 5
    end
    for i = #lines + 1, #rows do rows[i].label:Hide() rows[i].text:Hide() end
    foot:SetText(head.more ~= "" and ("A better eye for this kind of creature - " .. head.more .. ".") or "You can tell all there is to see.")
    panel:SetHeight(-y + 30)
    panel:Show()
end

-- the server's IH / IL / IE (DnD.lua routes them here)
function DnD_Inspect(msg)
    if msg == "IE" then Render() return end
    local f = { strsplit("^", msg) }
    if f[1] == "IH" then
        head = { name = f[2] or "?", kind = f[3] or "", tier = tonumber(f[4]) or 0, how = f[5] or "", more = f[6] or "" }
        lines = {}
    elseif f[1] == "IL" and head then
        table.insert(lines, { f[2] or "", f[3] or "" })
    end
end

-- /bg3 inspect, the key binding, the eye: inspect what you target (again, to close it)
function DnD_InspectTarget()
    if panel:IsShown() and head and head.name == UnitName("target") then panel:Hide() return end
    if not UnitExists("target") or UnitIsPlayer("target") then
        UIErrorsFrame:AddMessage("Target a creature to inspect it.", 1, 0.3, 0.2)
        return
    end
    Ask()
end
BINDING_NAME_DND_INSPECT = "Inspect Target"

-- ---------------------------------------------------------------- the eye on the target frame
local eye = CreateFrame("Button", "DnDInspectEye", TargetFrame)
eye:SetWidth(24)
eye:SetHeight(24)
eye:SetPoint("TOPRIGHT", TargetFrame, "TOPRIGHT", -2, -6)
eye:SetFrameLevel(TargetFrame:GetFrameLevel() + 5)
local eyeTex = eye:CreateTexture(nil, "ARTWORK")
eyeTex:SetAllPoints()
eyeTex:SetTexture("Interface\\Icons\\Ability_EyeOfTheOwl")
eyeTex:SetTexCoord(0.08, 0.92, 0.08, 0.92)
eye:SetHighlightTexture("Interface\\Buttons\\ButtonHilight-Square")
eye:SetScript("OnClick", DnD_InspectTarget)
eye:SetScript("OnEnter", function(self)
    GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
    GameTooltip:AddLine("Inspect", 1, 0.82, 0)
    GameTooltip:AddLine("What you can tell about it. The better your Perception - or your lore for its kind: Nature, "
        .. "Arcana, Religion, History - the more you see. Free, in a fight or out.", 1, 1, 1, true)
    GameTooltip:Show()
end)
eye:SetScript("OnLeave", function() GameTooltip:Hide() end)

-- a new target: the eye shows for creatures, and an open panel follows the target
local ev = CreateFrame("Frame")
ev:RegisterEvent("PLAYER_TARGET_CHANGED")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:SetScript("OnEvent", function(_, event)
    if event == "PLAYER_ENTERING_WORLD" then
        local s = DnDSaved and DnDSaved.inspectPos
        if s then panel:ClearAllPoints() panel:SetPoint(s[1], UIParent, s[2], s[3], s[4]) end
    end
    local creature = UnitExists("target") and not UnitIsPlayer("target") and not UnitIsDead("target")
    if creature then eye:Show() else eye:Hide() end
    if panel:IsShown() then
        if creature then Ask() else panel:Hide() end
    end
end)

-- (for tools/smoke tests)
DnDInspect_State = function() return panel:IsShown(), head and head.tier, #lines end
