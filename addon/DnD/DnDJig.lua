-- The spell jig's panel (server: DndJig.cpp, GM `.dnd jig`): every spell, class action and consumable in a list; pick one
-- and you become a class that has it, it goes on action button 1 and three sparring partners come at you. Mark each
-- Pass or Fail (with a note); the server keeps the verdicts in logs/dnd_spelljig.tsv.
--   JO / JE^idx^kind^group^status^id^name / JD   the list
--   JS^idx^as     that entry is ready (tested as a class)        JV^idx^status   a verdict landed        JX   the jig is over
-- Sends jig^ready^idx, jig^again, jig^verdict^idx^p|f|c^note, jig^leave.

local ROWS, ROW_H, PW, PH = 16, 20, 430, 560
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local J = { entries = {}, shown = {}, filter = "All", offset = 0, sel = nil, as = "" }

local P = CreateFrame("Frame", "DnDJig", UIParent)
P:SetWidth(PW)
P:SetHeight(PH)
P:SetPoint("RIGHT", UIParent, "RIGHT", -40, 20)
P:SetFrameStrata("HIGH")
P:EnableMouse(true)
P:SetMovable(true)
P:RegisterForDrag("LeftButton")
P:SetScript("OnDragStart", P.StartMoving)
P:SetScript("OnDragStop", P.StopMovingOrSizing)
P:SetBackdrop({ bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background", edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border",
    tile = true, tileSize = 32, edgeSize = 32, insets = { left = 11, right = 12, top = 12, bottom = 11 } })
P:Hide()

local title = P:CreateFontString(nil, "OVERLAY")
title:SetFont("Fonts\\MORPHEUS.TTF", 20, "OUTLINE")
title:SetTextColor(1, 0.85, 0.35)
title:SetPoint("TOP", 0, -18)
title:SetText("The Spell Jig")
local tally = P:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
tally:SetPoint("TOP", title, "BOTTOM", 0, -4)

local close = CreateFrame("Button", nil, P, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", -6, -6)
close:SetScript("OnClick", function() P:Hide() end)      -- (only hides it: `.dnd jig` brings it back; Leave ends the jig)

local function Btn(label, w, x, y, fn)
    local b = CreateFrame("Button", nil, P, "UIPanelButtonTemplate")
    b:SetWidth(w)
    b:SetHeight(22)
    b:SetText(label)
    b:SetPoint("TOPLEFT", x, y)
    b:SetScript("OnClick", fn)
    return b
end

-- ------------------------------------------------------------------ the filter
local FILTERS = { "All", "Spells", "Class", "Items", "Untested", "Failed" }
local filterBtn = {}
local Refresh
for i, f in ipairs(FILTERS) do
    filterBtn[f] = Btn(f, 64, 18 + (i - 1) * 66, -58, function() J.filter = f J.offset = 0 Refresh() end)
end

local function Passes(e)
    local f = J.filter
    return f == "All" or (f == "Spells" and e.kind == "spell") or (f == "Class" and e.kind == "class")
        or (f == "Items" and e.kind == "item") or (f == "Untested" and e.status == "") or (f == "Failed" and e.status == "fail")
end

-- ------------------------------------------------------------------ the list
local rows = {}
for i = 1, ROWS do
    local r = CreateFrame("Button", nil, P)
    r:SetWidth(PW - 40)
    r:SetHeight(ROW_H)
    r:SetPoint("TOPLEFT", 20, -86 - (i - 1) * ROW_H)
    r:SetHighlightTexture("Interface\\QuestFrame\\UI-QuestTitleHighlight", "ADD")
    local sel = r:CreateTexture(nil, "BACKGROUND")
    sel:SetAllPoints(r)
    sel:SetTexture("Interface\\Buttons\\WHITE8X8")
    sel:SetVertexColor(1, 0.8, 0.2, 0.25)
    sel:Hide()
    r.sel = sel
    r.mark = r:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    r.mark:SetPoint("LEFT", 2, 0)
    r.mark:SetWidth(16)
    r.group = r:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    r.group:SetPoint("LEFT", 20, 0)
    r.group:SetWidth(88)
    r.group:SetJustifyH("LEFT")
    r.name = r:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
    r.name:SetPoint("LEFT", 112, 0)
    r.name:SetWidth(PW - 160)
    r.name:SetJustifyH("LEFT")
    r:SetScript("OnClick", function(self) if self.idx then J.Ready(self.idx) end end)
    r:SetScript("OnEnter", function(self)
        local e = self.idx and J.entries[self.idx]
        if not e or (e.id or 0) == 0 then return end
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:SetHyperlink((e.kind == "item" and "item:" or "spell:") .. e.id)
        GameTooltip:Show()
    end)
    r:SetScript("OnLeave", function() GameTooltip:Hide() end)
    rows[i] = r
end
P:EnableMouseWheel(true)
P:SetScript("OnMouseWheel", function(_, d)
    J.offset = math.max(0, math.min(math.max(0, #J.shown - ROWS), J.offset - d * 3))
    Refresh()
end)

-- ------------------------------------------------------------------ the entry under test
local current = P:CreateFontString(nil, "OVERLAY", "GameFontNormal")
current:SetPoint("TOPLEFT", 20, -86 - ROWS * ROW_H - 10)
current:SetWidth(PW - 40)
current:SetJustifyH("LEFT")
local noteBox = CreateFrame("EditBox", "DnDJigNote", P, "InputBoxTemplate")
noteBox:SetWidth(PW - 60)
noteBox:SetHeight(20)
noteBox:SetPoint("TOPLEFT", 26, -86 - ROWS * ROW_H - 58)
noteBox:SetAutoFocus(false)
noteBox:SetMaxLetters(180)
noteBox:SetScript("OnEscapePressed", function(self) self:ClearFocus() end)
noteBox:SetScript("OnEnterPressed", function(self) self:ClearFocus() end)
local noteLabel = P:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
noteLabel:SetPoint("BOTTOMLEFT", noteBox, "TOPLEFT", -4, 2)
noteLabel:SetText("Note (what went wrong, or anything odd):")

local function Step(dir)
    if #J.shown == 0 then return end
    local at = 0
    for i, idx in ipairs(J.shown) do if idx == J.sel then at = i end end
    local nxt = J.shown[((at - 1 + dir) % #J.shown) + 1]
    if nxt then J.Ready(nxt) end
end
local function Verdict(v)
    if not J.sel then return end
    Send("jig^verdict^" .. (J.sel - 1) .. "^" .. v .. "^" .. (noteBox:GetText() or ""))
    noteBox:SetText("")
    if v ~= "c" then
        -- on to the next untested one in this list
        local at = 0
        for i, idx in ipairs(J.shown) do if idx == J.sel then at = i end end
        for k = 1, #J.shown do
            local idx = J.shown[((at - 1 + k) % #J.shown) + 1]
            if idx ~= J.sel and J.entries[idx].status == "" then J.Ready(idx) return end
        end
    end
end
local y = -86 - ROWS * ROW_H - 30
Btn("< Prev", 70, 20, y, function() Step(-1) end)
Btn("Next >", 70, 94, y, function() Step(1) end)
Btn("Fight again", 96, 168, y, function() Send("jig^again") end)
local y2 = -86 - ROWS * ROW_H - 86
local passB = Btn("Pass", 70, 20, y2, function() Verdict("p") end)
local failB = Btn("Fail", 70, 94, y2, function() Verdict("f") end)
Btn("Clear", 60, 168, y2, function() Verdict("c") end)
Btn("Leave the jig", 110, PW - 130, y2, function() Send("jig^leave") end)
passB:GetFontString():SetTextColor(0.5, 1, 0.5)
failB:GetFontString():SetTextColor(1, 0.5, 0.4)

function J.Ready(idx)
    J.sel = idx
    J.as = "..."
    Send("jig^ready^" .. (idx - 1))
    Refresh()
end

-- ------------------------------------------------------------------ drawing
local MARK = { pass = "|cff40ff40+|r", fail = "|cffff4040x|r", [""] = "|cff707070-|r" }
Refresh = function()
    J.shown = {}
    local pass, fail = 0, 0
    for i, e in ipairs(J.entries) do
        if Passes(e) then J.shown[#J.shown + 1] = i end
        if e.status == "pass" then pass = pass + 1 elseif e.status == "fail" then fail = fail + 1 end
    end
    tally:SetText(string.format("|cff40ff40%d passed|r   |cffff4040%d failed|r   |cffc8c8c8%d to go|r", pass, fail, #J.entries - pass - fail))
    for f, b in pairs(filterBtn) do b:GetFontString():SetTextColor(f == J.filter and 1 or 0.7, f == J.filter and 0.85 or 0.7, f == J.filter and 0.3 or 0.7) end
    for i, r in ipairs(rows) do
        local idx = J.shown[i + J.offset]
        local e = idx and J.entries[idx]
        r.idx = idx
        if e then
            r.mark:SetText(MARK[e.status] or MARK[""])
            r.group:SetText(e.group)
            r.name:SetText(e.name)
            if idx == J.sel then r.sel:Show() else r.sel:Hide() end
            r:Show()
        else
            r:Hide()
        end
    end
    local e = J.sel and J.entries[J.sel]
    current:SetText(e and string.format("Testing |cffffd100%s|r  |cff9a8a70(%s, as %s - on action button 1)|r", e.name, e.group, J.as)
        or "|cff9a8a70Pick something to test.|r")
end

function DnD_Jig(msg)
    local f = { strsplit("^", msg) }
    local k = f[1]
    if k == "JO" then
        J.entries = {}
    elseif k == "JE" then
        J.entries[(tonumber(f[2]) or 0) + 1] = { kind = f[3], group = f[4], status = f[5] or "", id = tonumber(f[6]) or 0,
            name = table.concat(f, "^", 7) }
    elseif k == "JD" then
        -- (server indices are 0-based; the panel's are 1-based: J.Ready and verdicts send idx - 1)
        P:Show()
        Refresh()
    elseif k == "JS" then
        J.sel = (tonumber(f[2]) or 0) + 1
        J.as = f[3] or "?"
        Refresh()
    elseif k == "JV" then
        local e = J.entries[(tonumber(f[2]) or 0) + 1]
        if e then e.status = f[3] or "" end
        Refresh()
    elseif k == "JX" then
        P:Hide()
        J.entries, J.sel = {}, nil
    end
end
