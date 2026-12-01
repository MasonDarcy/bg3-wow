-- DnD tell: what you noticed as a conversation opened (DndDialogue.cpp ReadTheScene), pinned in a strip just above the
-- conversation panel for the whole talk, so it can be read again before every choice.
--   DTLX = clear (a new talk), DTL^<chunk> (repeated: the text, in pieces), and the talk's close (DX) clears it
-- Its own file: DnD.lua is at Lua's 200-local limit.

local strip, text, chunks = nil, nil, {}

local function Make()
    if strip or not DnDTalk then return end
    strip = CreateFrame("Frame", "DnDTellStrip", DnDTalk)
    strip:SetPoint("BOTTOMLEFT", DnDTalk, "TOPLEFT", 0, 4)
    strip:SetPoint("BOTTOMRIGHT", DnDTalk, "TOPRIGHT", 0, 4)
    strip:SetHeight(30)
    strip:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
        tile = true, tileSize = 16, edgeSize = 12, insets = { left = 3, right = 3, top = 3, bottom = 3 } })
    strip:SetBackdropColor(0.03, 0.05, 0.08, 0.92)
    strip:SetBackdropBorderColor(0.45, 0.65, 0.85, 1)
    text = strip:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    text:SetPoint("TOPLEFT", 12, -8)
    text:SetPoint("RIGHT", -12, 0)
    text:SetJustifyH("LEFT")
    text:SetSpacing(2)
    strip:Hide()
end

local function Show()
    Make()
    if not strip then return end
    local s = table.concat(chunks)
    if s == "" then strip:Hide() return end
    text:SetText(s)
    strip:SetHeight((text:GetHeight() or 14) + 16)
    strip:Show()
end

-- (DnD.lua routes DTL^ / DTLX / DX here)
function DnD_TellPin(msg)
    if msg == "DTLX" or msg == "DX" then
        chunks = {}
        if strip then strip:Hide() end
        return
    end
    table.insert(chunks, msg:sub(5))
    Show()
end

-- (for tools/smoke tests)
DnDTell_State = function() return strip ~= nil and strip:IsShown(), table.concat(chunks) end
