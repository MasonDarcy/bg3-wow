-- DnD placement review: the host walks every encounter group in the built world to check how it stands (DndPlacement.cpp
-- ReviewMessage; /bg3 review, or .dnd review). The server teleports you to a spot in sight of each group, in GM mode so
-- nothing starts; this panel says which group it is and takes your verdict - Good, or a note - and the server moves you
-- on. Type "good" or any note in the box and press Enter.
--   RV^<n>^<of>^<id>^<name>^<zone>^<level>^<members>^<up>^<verdict>^<note>    RV^done^<of>^<good>^<notes>    RV^off
-- Its own file: DnD.lua is at Lua's 200-local limit.

local GOLD = { 0.9, 0.72, 0.3 }
local function Ask(what) SendAddonMessage("DNDC", "review^" .. what, "WHISPER", UnitName("player")) end

local panel = CreateFrame("Frame", "DnDReview", UIParent)
panel:SetWidth(340)
panel:SetHeight(190)
panel:SetPoint("TOP", UIParent, "TOP", 0, -120)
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
    if DnDSaved then DnDSaved.reviewPos = { p, rp, x, y } end
end)
panel:Hide()

local head = panel:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
head:SetPoint("TOPLEFT", 12, -10)
head:SetPoint("RIGHT", -12, 0)
head:SetJustifyH("LEFT")
local title = panel:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
title:SetPoint("TOPLEFT", head, "BOTTOMLEFT", 0, -4)
title:SetPoint("RIGHT", -12, 0)
title:SetJustifyH("LEFT")
local info = panel:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
info:SetPoint("TOPLEFT", title, "BOTTOMLEFT", 0, -4)
info:SetPoint("RIGHT", -12, 0)
info:SetJustifyH("LEFT")
local mark = panel:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
mark:SetPoint("TOPLEFT", info, "BOTTOMLEFT", 0, -4)
mark:SetPoint("RIGHT", -12, 0)
mark:SetJustifyH("LEFT")

local box = CreateFrame("EditBox", "DnDReviewBox", panel, "InputBoxTemplate")
box:SetWidth(300)
box:SetHeight(20)
box:SetPoint("BOTTOMLEFT", 20, 42)
box:SetAutoFocus(false)
box:SetMaxLetters(240)
local hint = box:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
hint:SetPoint("LEFT", 2, 0)
hint:SetText("type good, or what's wrong - Enter")

local done = false
local function Verdict(text)
    text = (text or ""):gsub("^%s+", ""):gsub("%s+$", "")
    if text == "" or done then return end
    if text:lower() == "good" or text:lower() == "g" then Ask("good") else Ask("note^" .. text:gsub("%^", " ")) end
    box:SetText("")
    box:ClearFocus()
end
box:SetScript("OnEnterPressed", function(self) Verdict(self:GetText()) end)
box:SetScript("OnEscapePressed", function(self) self:ClearFocus() end)
box:SetScript("OnTextChanged", function(self) if self:GetText() == "" then hint:Show() else hint:Hide() end end)

local function Button(label, x, w, what, tip)
    local b = CreateFrame("Button", nil, panel, "UIPanelButtonTemplate")
    b:SetWidth(w)
    b:SetHeight(22)
    b:SetPoint("BOTTOMLEFT", x, 12)
    b:SetText(label)
    b:SetScript("OnClick", what)
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_BOTTOM")
        GameTooltip:AddLine(tip, 1, 1, 1, true)
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    return b
end
local goodBtn = Button("Good", 12, 56, function() Verdict("good") end, "It stands right: mark it good and go on to the next.")
Button("Note", 70, 50, function() Verdict(box:GetText()) end, "Save what you typed as a note on this group, and go on.")
Button("Back", 122, 50, function() Ask("prev") end, "The group before.")
Button("Skip", 174, 50, function() Ask("next") end, "On to the next without marking this one.")
Button("Again", 226, 50, function() Ask("again") end, "Back to the spot you were sent to for this group.")
Button("Stop", 278, 50, function() Ask("stop") end, "Stop the walk (GM mode off). Your marks are kept; the next walk picks up where you left off.")

-- after landing somewhere new: ask again how many of the group are up (the creatures load in a moment after you)
local lastN, wait = nil, 0
local poll = CreateFrame("Frame")
poll:Hide()
poll:SetScript("OnUpdate", function(self, dt)
    wait = wait - dt
    if wait <= 0 then
        self:Hide()
        if panel:IsShown() then Ask("here") end
    end
end)

function DnD_Review(msg)
    local f = { strsplit("^", msg) }
    if f[2] == "off" then
        panel:Hide()
        return
    end
    if f[2] == "open" then return end
    panel:Show()
    if f[2] == "done" then
        done = true
        head:SetText(string.format("Placement review - all %s groups", f[3] or "?"))
        title:SetText("The end of the walk")
        info:SetText(string.format("|cff60ff60%s good|r, |cffffb040%s with notes|r. Back to look again, or Stop.", f[4] or 0, f[5] or 0))
        mark:SetText("")
        goodBtn:Disable()
        lastN = nil
        return
    end
    done = false
    goodBtn:Enable()
    local n, of, id, name, zone, level, members, up, verdict, note = f[2], f[3], f[4], f[5], f[6], f[7], tonumber(f[8]) or 0,
        tonumber(f[9]) or 0, f[10] or "", f[11] or ""
    head:SetText(string.format("Placement review - %s of %s - %s (level %s)", n or "?", of or "?", zone or "?", level or "?"))
    title:SetText(string.format("%s  |cff9a8a70#%s|r", name or "?", id or "?"))
    if up >= members then
        info:SetText(string.format("%d creature%s, all up.", members, members == 1 and "" or "s"))
    elseif up == 0 then
        info:SetText(string.format("%d creature%s - none up right now (dead and respawning, or still loading).", members,
            members == 1 and "" or "s"))
    else
        info:SetText(string.format("%d creatures, %d up right now (the rest dead and respawning).", members, up))
    end
    if verdict == "good" then
        mark:SetText("|cff60ff60Marked good before.|r")
    elseif verdict == "note" then
        mark:SetText("|cffffb040Noted before:|r " .. note)
    else
        mark:SetText("")
    end
    if n ~= lastN then
        lastN = n
        wait = 3
        poll:Show()
    end
end

function DnD_ReviewSlash(arg)
    if arg == "review stop" then Ask("stop") elseif arg == "review first" then Ask("start^first") else Ask("start") end
end

local ev = CreateFrame("Frame")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:SetScript("OnEvent", function()
    local s = DnDSaved and DnDSaved.reviewPos
    if s then panel:ClearAllPoints() panel:SetPoint(s[1], UIParent, s[2], s[3], s[4]) end
end)

-- (for tools/smoke tests)
DnDReview_State = function() return panel:IsShown(), title:GetText(), info:GetText(), done end
