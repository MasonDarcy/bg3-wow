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
    if head.tier < 0 then
        sub:SetText("|cffc8a0ff" .. head.kind .. "|r")             -- (someone who isn't a foe: no check to show)
    else
        sub:SetText(string.format("|cffc8a0ff%s|r  |cff9a8a70- %s (%s)|r", head.kind, TIERS[head.tier] or "", head.how))
    end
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
    foot:SetText(head.tier < 0 and "" or (head.more ~= "" and ("A better eye for this kind of creature - " .. head.more .. ".")
        or "You can tell all there is to see."))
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

-- ---------------------------------------------------------------- watching: the minimap eye
-- Click it and the panel stays open and follows whatever you target - a new creature is read at once, a hurt one is
-- read again as its health changes - and says so when there's nothing to read, instead of closing. Click it again
-- (or close the panel) to stop. Remembered per character (DnDSaved.inspectWatch).
local watching = false
local mini, miniIcon
local function IsCreature()
    return UnitExists("target") and not UnitIsPlayer("target") and not UnitIsDead("target")
end
local function ShowNothing()
    head = { name = "Nothing to inspect", kind = "", tier = -1, how = "", more = "" }
    lines = { { "", UnitExists("target") and UnitIsDead("target") and "It's dead. Nothing more to learn from it."
        or "Target a creature and what you can tell about it shows here." } }
    Render()
    sub:SetText("|cff9a8a70watching - the panel follows your target|r")
    foot:SetText("Click the eye on the minimap, or close this, to stop watching.")
end
local function MiniShow()
    if not miniIcon then return end
    miniIcon:SetDesaturated(not watching)
    miniIcon:SetVertexColor(watching and 1 or 0.75, watching and 1 or 0.75, watching and 1 or 0.75)
end
local function Watch(on)
    watching = on and true or false
    if DnDSaved then DnDSaved.inspectWatch = watching end
    MiniShow()
    if watching then
        if IsCreature() then Ask() else ShowNothing() end
    elseif panel:IsShown() then
        panel:Hide()
    end
end
panel:HookScript("OnHide", function() if watching then Watch(false) end end)

do
    local b = CreateFrame("Button", "DnDInspectButton", Minimap)
    b:SetWidth(31)
    b:SetHeight(31)
    b:SetFrameStrata("MEDIUM")
    b:SetFrameLevel(8)
    b:RegisterForClicks("LeftButtonUp", "RightButtonUp")
    b:RegisterForDrag("LeftButton")
    b:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local bg = b:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetWidth(20)
    bg:SetHeight(20)
    bg:SetPoint("TOPLEFT", 7, -5)
    miniIcon = b:CreateTexture(nil, "ARTWORK")
    miniIcon:SetTexture("Interface\\Icons\\Ability_EyeOfTheOwl")
    miniIcon:SetTexCoord(0.08, 0.92, 0.08, 0.92)
    miniIcon:SetWidth(19)
    miniIcon:SetHeight(19)
    miniIcon:SetPoint("TOPLEFT", 6, -6)
    local border = b:CreateTexture(nil, "OVERLAY")
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetWidth(53)
    border:SetHeight(53)
    border:SetPoint("TOPLEFT")
    local function Place()
        local a = math.rad((DnDSaved and DnDSaved.inspectButtonAngle) or 250)
        b:ClearAllPoints()
        b:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * 80, math.sin(a) * 80)
    end
    b:SetScript("OnDragStart", function(self)
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local sc = Minimap:GetEffectiveScale()
            if DnDSaved then DnDSaved.inspectButtonAngle = math.deg(math.atan2(cy / sc - my, cx / sc - mx)) end
            Place()
        end)
    end)
    b:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    b:SetScript("OnClick", function(self, button)
        PlaySound("igMainMenuOptionCheckBoxOn")
        Watch(not watching)
    end)
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:AddLine("Inspect" .. (watching and "  |cff60ff60(watching)|r" or ""), 1, 0.82, 0)
        GameTooltip:AddLine("Click: keep the inspect panel open, following whatever you target", 1, 1, 1, true)
        GameTooltip:AddLine("Drag to move", 0.6, 0.6, 0.6)
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnShow", Place)
    DnDInspectPlace = Place
    MiniShow()
end

-- a hurt target is read again, at most twice a second (the server's numbers: hit points, spells left)
local pending, since = false, 0
local throttle = CreateFrame("Frame")
throttle:SetScript("OnUpdate", function(_, dt)
    since = since + dt
    if pending and since >= 0.5 then
        pending, since = false, 0
        if panel:IsShown() and IsCreature() then Ask() end
    end
end)

-- a new target: the eye shows for creatures, and an open panel follows the target
local ev = CreateFrame("Frame")
ev:RegisterEvent("PLAYER_TARGET_CHANGED")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:RegisterEvent("UNIT_HEALTH")
ev:SetScript("OnEvent", function(_, event, unit)
    if event == "UNIT_HEALTH" then
        if unit == "target" and panel:IsShown() then
            if UnitIsDead("target") then
                if watching then ShowNothing() else panel:Hide() end
            else
                pending = true
            end
        end
        return
    end
    if event == "PLAYER_ENTERING_WORLD" then
        local s = DnDSaved and DnDSaved.inspectPos
        if s then panel:ClearAllPoints() panel:SetPoint(s[1], UIParent, s[2], s[3], s[4]) end
        DnDInspectPlace()
        if DnDSaved and DnDSaved.inspectWatch then watching = true end   -- (resumed: read below, once)
        MiniShow()
    end
    local creature = IsCreature()
    if creature then eye:Show() else eye:Hide() end
    if watching then
        if creature then Ask() else ShowNothing() end
    elseif panel:IsShown() then
        if creature then Ask() else panel:Hide() end
    end
end)

-- (for tools/smoke tests)
DnDInspect_State = function() return panel:IsShown(), head and head.tier, #lines end
