-- Trials: a find you test yourself against, rung after rung (DndTreats.cpp "trials"). The server sends the ladder
-- (TT^id^nonce^title^check^rung^dcs^rewards^text: rung = how many are passed, dcs ',' and rewards '|' one per rung) and
-- TTX when it's over; this panel shows it and answers treattrial^id^nonce^roll|stop. Each roll is the big d20 (TD^...):
-- the panel waits for its verdict before showing what's next. Its own file: DnD.lua is at Lua's 200-local limit.

local f = CreateFrame("Frame", "DnDTrialFrame", UIParent)
f:SetWidth(470)
f:SetHeight(300)
f:SetPoint("CENTER", 0, 80)
f:SetFrameStrata("DIALOG")
f:SetBackdrop({ bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background",
    edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border", tile = true, tileSize = 32, edgeSize = 32,
    insets = { left = 11, right = 12, top = 12, bottom = 11 } })
f:EnableMouse(true)
f:SetMovable(true)
f:RegisterForDrag("LeftButton")
f:SetScript("OnDragStart", f.StartMoving)
f:SetScript("OnDragStop", f.StopMovingOrSizing)
f:Hide()
tinsert(UISpecialFrames, "DnDTrialFrame")        -- (Escape puts it aside; the find remembers how far you got)

local title = f:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
title:SetPoint("TOP", 0, -20)
local body = f:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
body:SetPoint("TOPLEFT", 24, -46)
body:SetWidth(422)
body:SetJustifyH("LEFT")
local note = f:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
note:SetWidth(422)
note:SetJustifyH("LEFT")
note:SetText("Stop after any rung and take its reward. Fail a roll and you come away with nothing.")

local rows = {}
for i = 1, 8 do
    local r = f:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    r:SetWidth(422)
    r:SetJustifyH("LEFT")
    rows[i] = r
end

local roll = CreateFrame("Button", "DnDTrialRoll", f, "UIPanelButtonTemplate")
roll:SetHeight(24)
roll:SetPoint("BOTTOMLEFT", 22, 18)
local stop = CreateFrame("Button", "DnDTrialStop", f, "UIPanelButtonTemplate")
stop:SetHeight(24)
stop:SetPoint("BOTTOMRIGHT", -22, 18)

local cur, pending, closing = nil, nil, false

local function Send(what)
    if not cur then return end
    roll:Disable()
    stop:Disable()
    SendAddonMessage("DNDC", "treattrial^" .. cur.id .. "^" .. cur.nonce .. "^" .. what, "WHISPER", UnitName("player"))
end
roll:SetScript("OnClick", function() Send("roll") end)
stop:SetScript("OnClick", function() Send("stop") end)

local function Render(t)
    cur = t
    title:SetText(t.title)
    body:SetText(t.text)
    local y = -52 - body:GetHeight()
    note:ClearAllPoints()
    note:SetPoint("TOPLEFT", 24, y)
    y = y - note:GetHeight() - 10
    for i, r in ipairs(rows) do
        local dc, reward = t.dcs[i], t.rewards[i]
        if dc then
            local mark, col
            if i <= t.rung then mark, col = "|cff40ff40passed|r", "|cff9a9a9a"
            elseif i == t.rung + 1 then mark, col = "|cffffd100next  >|r", "|cffffffff"
            else mark, col = "|cff707070later|r", "|cffb0a890" end
            local top = i == #t.dcs and "  |cffffd100(the whole of it)|r" or ""
            r:SetText(string.format("%s   %sRung %d  -  DC %d  -  %s|r%s", mark, col, i, dc, reward or "?", top))
            r:ClearAllPoints()
            r:SetPoint("TOPLEFT", 24, y)
            r:Show()
            y = y - r:GetHeight() - 6
        else
            r:Hide()
        end
    end
    local nextDc = t.dcs[t.rung + 1]
    roll:SetText(nextDc and string.format("Roll %s (DC %d)", t.check, nextDc) or "")
    roll:SetWidth(math.max(160, roll:GetFontString():GetStringWidth() + 30))
    if nextDc then roll:Enable() roll:Show() else roll:Hide() end
    stop:SetText(t.rung == 0 and "Walk away" or ("Stop: take " .. (t.rewards[t.rung] or "it")))
    stop:SetWidth(math.min(250, math.max(120, stop:GetFontString():GetStringWidth() + 30)))
    stop:Enable()
    f:SetHeight(-y + 60)
    f:Show()
end

-- a message, held until the d20 on screen has shown its verdict
local waiter = CreateFrame("Frame")
waiter:Hide()
waiter:SetScript("OnUpdate", function(self)
    if DnD_DiceBusy and DnD_DiceBusy() then return end
    self:Hide()
    if closing then
        closing = false
        cur = nil
        f:Hide()
    elseif pending then
        local t = pending
        pending = nil
        Render(t)
    end
end)

-- the ladder's text in full, sent ahead of it (UB, UT^<piece>...): the ladder line itself is cut at the message limit
local fullText = nil

function DnD_Trial(msg)
    if msg == "UB" then
        fullText = ""
        return
    elseif msg:sub(1, 3) == "UT^" then
        fullText = (fullText or "") .. msg:sub(4)
        return
    end
    if msg == "TTX" then
        closing, pending = true, nil
        waiter:Show()
        return
    end
    local _, id, nonce, ttl, check, rung, dcs, rewards, text = strsplit("^", msg, 9)
    local t = { id = id, nonce = nonce, title = ttl or "", check = check or "", rung = tonumber(rung) or 0, dcs = {}, rewards = {},
        text = (fullText and fullText ~= "") and fullText or text or "" }
    fullText = nil
    for d in string.gmatch(dcs or "", "[^,]+") do t.dcs[#t.dcs + 1] = tonumber(d) end
    for r in string.gmatch(rewards or "", "[^|]+") do t.rewards[#t.rewards + 1] = r end
    if #t.dcs == 0 then return end               -- (not a ladder: never put up an empty panel nothing can close)
    closing, pending = false, t
    waiter:Show()
end
