-- The Journal (server: DndStory.cpp): the campaign's story so far - one shared world for everyone on the server.
--   YO                                   the journal follows (it replaces what was shown)
--   YF^id^name^standing^about            a faction and your standing with it (-10..10)
--   YL^lean^ruthless^merciful            the lean (-10..10) and its two ends' names
--   YT^thread^title / YE^thread^text / Y+^more     a thread and its entries so far (in order)
--   YD                                   done
--   YN^thread title                      a new entry: a toast
--   YM^title^headline                    a milestone: a banner, a fanfare, a line in chat (and mail)
-- Sends "journal" (send it all again). Open it with /journal, the key binding, or the book on the character strip.

local PW, PH = 560, 440
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local J = { factions = {}, threads = {}, order = {}, lean = 0, leanNames = { "Ruthless", "Merciful" }, tab = "threads", sel = nil,
    log = {} }    -- log: the Chronicle, oldest first: { at, who, kind, text }

local P = CreateFrame("Frame", "DnDJournal", UIParent)
P:SetWidth(PW)
P:SetHeight(PH)
P:SetPoint("CENTER", 0, 40)
P:SetFrameStrata("HIGH")
P:EnableMouse(true)
P:SetMovable(true)
P:RegisterForDrag("LeftButton")
P:SetScript("OnDragStart", P.StartMoving)
P:SetScript("OnDragStop", P.StopMovingOrSizing)
P:SetBackdrop({ bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background", edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border",
    tile = true, tileSize = 32, edgeSize = 32, insets = { left = 11, right = 12, top = 12, bottom = 11 } })
P:Hide()
tinsert(UISpecialFrames, "DnDJournal")
local parchment = P:CreateTexture(nil, "BACKGROUND")
parchment:SetTexture("Interface\\QuestFrame\\QuestBG")
parchment:SetTexCoord(0, 0.586, 0, 0.65)
parchment:SetPoint("TOPLEFT", 12, -12)
parchment:SetPoint("BOTTOMRIGHT", -12, 12)
parchment:SetAlpha(0.35)

local title = P:CreateFontString(nil, "OVERLAY")
title:SetFont("Fonts\\MORPHEUS.TTF", 22, "OUTLINE")
title:SetTextColor(1, 0.85, 0.35)
title:SetPoint("TOP", 0, -18)
title:SetText("Journal")
local close = CreateFrame("Button", nil, P, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", -6, -6)

-- ------------------------------------------------------------------ tabs
local Render
local tabs = {}
for i, t in ipairs({ { "threads", "Threads" }, { "chronicle", "Chronicle" }, { "standing", "Standing" }, { "finds", "Finds" } }) do
    local b = CreateFrame("Button", nil, P, "UIPanelButtonTemplate")
    b:SetWidth(92)
    b:SetHeight(22)
    b:SetText(t[2])
    b:SetPoint("TOPLEFT", 20 + (i - 1) * 96, -46)
    b:SetScript("OnClick", function() J.tab = t[1] Render() end)
    tabs[t[1]] = b
end

-- ------------------------------------------------------------------ threads: a list on the left, the story on the right
local listRows = {}
for i = 1, 14 do
    local r = CreateFrame("Button", nil, P)
    r:SetWidth(160)
    r:SetHeight(22)
    r:SetPoint("TOPLEFT", 20, -78 - (i - 1) * 23)
    r:SetHighlightTexture("Interface\\QuestFrame\\UI-QuestTitleHighlight", "ADD")
    r.text = r:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    r.text:SetPoint("LEFT", 6, 0)
    r.text:SetWidth(150)
    r.text:SetJustifyH("LEFT")
    r:SetScript("OnClick", function(self) J.sel = self.id Render() end)
    listRows[i] = r
end
local scroll = CreateFrame("ScrollFrame", "DnDJournalScroll", P, "UIPanelScrollFrameTemplate")
scroll:SetPoint("TOPLEFT", 196, -80)
scroll:SetPoint("BOTTOMRIGHT", -40, 22)
local body = CreateFrame("Frame", nil, scroll)
body:SetWidth(PW - 250)
body:SetHeight(10)
scroll:SetScrollChild(body)
local story = body:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
story:SetPoint("TOPLEFT", 0, 0)
story:SetWidth(PW - 250)
story:SetJustifyH("LEFT")
story:SetJustifyV("TOP")
story:SetSpacing(4)

-- ------------------------------------------------------------------ standing: a bar a faction, and the lean
local bars = {}
local function Bar(i)
    if bars[i] then return bars[i] end
    local f = CreateFrame("Frame", nil, P)
    f:SetWidth(PW - 60)
    f:SetHeight(44)
    f:SetPoint("TOPLEFT", 30, -80 - (i - 1) * 46)
    f.name = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    f.name:SetPoint("TOPLEFT", 0, 0)
    f.tier = f:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    f.tier:SetPoint("TOPRIGHT", 0, 0)
    local bg = f:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Buttons\\WHITE8X8")
    bg:SetVertexColor(0.1, 0.08, 0.06, 0.8)
    bg:SetPoint("TOPLEFT", 0, -16)
    bg:SetWidth(PW - 60)
    bg:SetHeight(10)
    f.fill = f:CreateTexture(nil, "ARTWORK")
    f.fill:SetTexture("Interface\\TargetingFrame\\UI-StatusBar")
    f.fill:SetHeight(10)
    f.mid = f:CreateTexture(nil, "OVERLAY")
    f.mid:SetTexture("Interface\\Buttons\\WHITE8X8")
    f.mid:SetVertexColor(1, 1, 1, 0.6)
    f.mid:SetWidth(2)
    f.mid:SetHeight(14)
    f.mid:SetPoint("TOP", bg, "TOP", 0, 2)
    f.about = f:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    f.about:SetPoint("TOPLEFT", 0, -29)
    f.about:SetWidth(PW - 60)
    f.about:SetJustifyH("LEFT")
    f.bg = bg
    bars[i] = f
    return f
end
local TIERS = { { -6, "Enemy", { 0.9, 0.15, 0.1 } }, { -2, "Distrusted", { 0.9, 0.5, 0.2 } }, { 1, "Unknown", { 0.8, 0.8, 0.7 } },
    { 5, "Trusted", { 0.4, 0.85, 0.35 } }, { 10, "Champion", { 0.3, 0.7, 1 } } }
local function Tier(v)
    for _, t in ipairs(TIERS) do if v <= t[1] then return t[2], t[3] end end
    return TIERS[#TIERS][2], TIERS[#TIERS][3]
end
local function SetBar(f, name, v, about, lo, hi, colourByValue)
    f.name:SetText(name)
    local half = (PW - 60) / 2
    local w = math.max(1, half * math.abs(v) / 10)
    f.fill:ClearAllPoints()
    if v >= 0 then f.fill:SetPoint("TOPLEFT", f.bg, "TOP", 0, 0) else f.fill:SetPoint("TOPRIGHT", f.bg, "TOP", 0, 0) end
    f.fill:SetWidth(w)
    local label, col
    if colourByValue then
        label, col = Tier(v)
    else
        label = v == 0 and "Balanced" or (v > 0 and hi or lo)
        col = v >= 0 and { 0.45, 0.8, 1 } or { 0.85, 0.25, 0.25 }
    end
    f.fill:SetVertexColor(col[1], col[2], col[3])
    f.tier:SetText(string.format("|cff%02x%02x%02x%s|r  (%+d)", col[1] * 255, col[2] * 255, col[3] * 255, label, v))
    f.about:SetText(about or "")
    f:Show()
end

-- ------------------------------------------------------------------ finds (what treats taught you, by zone)
local finds = P:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
finds:SetPoint("TOPLEFT", 30, -84)
finds:SetWidth(PW - 60)
finds:SetJustifyH("LEFT")
finds:SetJustifyV("TOP")

-- ------------------------------------------------------------------ drawing
Render = function()
    for k, b in pairs(tabs) do b:GetFontString():SetTextColor(k == J.tab and 1 or 0.7, k == J.tab and 0.85 or 0.7, k == J.tab and 0.3 or 0.7) end
    local threadsTab, standingTab = J.tab == "threads", J.tab == "standing"
    for _, r in ipairs(listRows) do r:Hide() end
    for _, f in pairs(bars) do f:Hide() end
    scroll:Hide()
    finds:Hide()
    if threadsTab then
        if not J.sel and J.order[1] then J.sel = J.order[1] end
        for i, id in ipairs(J.order) do
            local r = listRows[i]
            if r then
                r.id = id
                r.text:SetText((id == J.sel and "|cffffffff" or "|cffd8b878") .. J.threads[id].title .. "|r")
                r:Show()
            end
        end
        scroll:Show()
        local t = J.sel and J.threads[J.sel]
        if t then
            story:SetText("|cffffd100" .. t.title .. "|r\n\n" .. table.concat(t.entries, "\n\n"))
        else
            story:SetText("|cff9a8a70Nothing written yet. What you do that matters - who you spare, whose side you take - "
                .. "will be set down here, and the world will remember it.|r")
        end
        body:SetHeight(math.max(10, story:GetStringHeight() + 10))
    elseif J.tab == "chronicle" then
        -- one shared record, the same for everyone: what happened, who did it, and when (newest first)
        scroll:Show()
        local colour = { settled = "ffd100", journal = "e8d8b0", standing = "80c0ff", find = "a0e080" }
        local lines = {}
        for i = #J.log, math.max(1, #J.log - 120), -1 do
            local e = J.log[i]
            lines[#lines + 1] = string.format("|cff8a7a60%s|r  |cffffffff%s|r  |cff%s%s|r", date("%d %b %H:%M", e.at), e.who,
                colour[e.kind] or "d0d0d0", e.text)
        end
        story:SetText(#lines > 0 and table.concat(lines, "\n\n") or "|cff9a8a70Nothing has happened yet. The Chronicle is "
            .. "the same for all of you: every encounter settled, every turn of the story, who did it and when.|r")
        body:SetHeight(math.max(10, story:GetStringHeight() + 10))
    elseif standingTab then
        for i, f in ipairs(J.factions) do SetBar(Bar(i), f.name, f.value, f.about, nil, nil, true) end
        SetBar(Bar(#J.factions + 1), "Your way", J.lean, "Mercy or cruelty: how you've dealt with the ones at your mercy.",
            J.leanNames[1], J.leanNames[2], false)
    else
        local lines = {}
        local saved = DnDSaved and DnDSaved.finds or {}
        for zone, list in pairs(saved) do
            lines[#lines + 1] = "|cffffd100" .. zone .. "|r"
            for _, f in ipairs(list) do lines[#lines + 1] = "  - " .. table.concat(f, " ") end
        end
        finds:SetText(#lines > 0 and table.concat(lines, "\n") or "|cff9a8a70Nothing found yet.|r")
        finds:Show()
    end
end

-- ------------------------------------------------------------------ the toast
local toast = CreateFrame("Frame", nil, UIParent)
toast:SetWidth(420)
toast:SetHeight(40)
toast:SetPoint("TOP", 0, -150)
toast:Hide()
local toastText = toast:CreateFontString(nil, "OVERLAY")
toastText:SetFont("Fonts\\MORPHEUS.TTF", 20, "OUTLINE")
toastText:SetTextColor(1, 0.85, 0.4)
toastText:SetPoint("CENTER")
toast:SetScript("OnUpdate", function(self)
    local a = GetTime() - (self.t0 or 0)
    if a > 5 then self:Hide() return end
    self:SetAlpha(a < 0.4 and a / 0.4 or (a > 4 and (5 - a) or 1))
end)

local last
function DnD_Journal(msg)
    local f = { strsplit("^", msg) }
    local k = f[1]
    if k == "YO" then
        J.factions, J.threads, J.order, last = {}, {}, {}, nil
    elseif k == "YF" then
        J.factions[#J.factions + 1] = { id = f[2], name = f[3] or "?", value = tonumber(f[4]) or 0, about = f[5] or "" }
    elseif k == "YL" then
        J.lean, J.leanNames = tonumber(f[2]) or 0, { f[3] or "Ruthless", f[4] or "Merciful" }
    elseif k == "YT" then
        J.threads[f[2]] = { title = f[3] or f[2], entries = {} }
        J.order[#J.order + 1] = f[2]
    elseif k == "YE" then
        local t = J.threads[f[2]]
        if t then
            t.entries[#t.entries + 1] = table.concat(f, "^", 3)
            last = t
        end
    elseif k == "Y+" then
        if last then last.entries[#last.entries] = last.entries[#last.entries] .. table.concat(f, "^", 2) end
    elseif k == "YD" then
        if J.sel and not J.threads[J.sel] then J.sel = nil end
        if P:IsShown() then Render() end
    elseif k == "YK" then
        J.log = {}
    elseif k == "YC" then
        J.log[#J.log + 1] = { at = tonumber(f[2]) or 0, who = f[3] or "?", kind = f[4] or "", text = table.concat(f, "^", 5) }
        if #J.log > 300 then table.remove(J.log, 1) end
        if P:IsShown() and J.tab == "chronicle" then Render() end
    elseif k == "YM" then
        -- a milestone: a thread has turned, for the whole world - the banner, a fanfare, the headline, and a letter on
        -- its way to every character's mailbox
        if DnD_API and DnD_API.Banner then DnD_API.Banner(f[2] or "") end
        if not (DnD_API and DnD_API.SfxAny and DnD_API.SfxAny("cleared", 0, false)) then PlaySound("LEVELUPSOUND") end
        DEFAULT_CHAT_FRAME:AddMessage("|cffffd100" .. (f[2] or "") .. ":|r |cffe8d8a8" .. table.concat(f, "^", 3) ..
            "|r  |cff9a8a70(A letter is waiting at your mailbox.)|r")
    elseif k == "YN" then
        toastText:SetText("Journal updated: " .. (f[2] or ""))
        toast.t0 = GetTime()
        toast:Show()
        PlaySound("igQuestLogOpen")
    end
end

function DnD_ToggleJournal()
    if P:IsShown() then P:Hide() return end
    P:Show()
    Render()
    Send("journal")
end
SLASH_DNDJOURNAL1 = "/journal"
SlashCmdList["DNDJOURNAL"] = DnD_ToggleJournal
BINDING_NAME_DND_JOURNAL = "Toggle Journal"
