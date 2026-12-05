-- Magic Missile's darts and Scorching Ray's rays, split BG3's way: in a fight each cast sends one, at whatever you have
-- targeted, and the rest of the volley is free that turn (DndSpells.cpp TakeDart). While some are left: the count on the
-- spell's buttons, and a prompt over the turn bar - pick the next target and cast again; End Turn, or any other action,
-- sends the rest at the last one's target. DnD.lua calls DnD_OnVolley from its economy message.
local BARS = { "ActionButton", "MultiBarBottomLeftButton", "MultiBarBottomRightButton", "MultiBarRightButton",
    "MultiBarLeftButton", "BonusActionButton" }

local prompt = CreateFrame("Frame", "DnDVolleyPrompt", UIParent)
prompt:SetSize(420, 46)
prompt:SetPoint("BOTTOM", UIParent, "BOTTOM", 0, 205)
prompt:SetFrameStrata("HIGH")
prompt:Hide()
local bg = prompt:CreateTexture(nil, "BACKGROUND")
bg:SetAllPoints()
bg:SetTexture(0, 0, 0, 0.55)
local icon = prompt:CreateTexture(nil, "ARTWORK")
icon:SetSize(36, 36)
icon:SetPoint("LEFT", 6, 0)
local title = prompt:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
title:SetPoint("TOPLEFT", icon, "TOPRIGHT", 8, -1)
local hint = prompt:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
hint:SetPoint("BOTTOMLEFT", icon, "BOTTOMRIGHT", 8, 2)
hint:SetText("Target the next foe and cast it again (free).  End Turn sends the rest at the last one.")

-- pulse the prompt so it's seen
local t = 0
prompt:SetScript("OnUpdate", function(_, dt)
    t = t + dt
    prompt:SetAlpha(0.8 + 0.2 * math.sin(t * 4))
end)

local counts = {}                           -- button -> our count text
local function CountText(b)
    local fs = counts[b]
    if not fs then
        fs = b:CreateFontString(nil, "OVERLAY", "NumberFontNormalHuge")
        fs:SetPoint("CENTER", b, "CENTER", 0, 0)
        fs:SetTextColor(1, 0.85, 0.3)
        counts[b] = fs
    end
    return fs
end

local current = { n = 0 }
local function Paint()
    for _, prefix in ipairs(BARS) do
        for i = 1, 12 do
            local b = _G[prefix .. i]
            if b and b.action then
                local kind, id, _, spellId = GetActionInfo(b.action)
                local name = kind == "spell" and (spellId and GetSpellInfo(spellId) or GetSpellName(id, BOOKTYPE_SPELL))
                if current.n > 0 and name and name == current.spell then
                    CountText(b):SetText(current.n)
                    CountText(b):Show()
                elseif counts[b] then
                    counts[b]:Hide()
                end
            end
        end
    end
end

function DnD_OnVolley(n, spell, myTurn)
    current.n = (myTurn and spell) and n or 0
    current.spell = spell
    if current.n > 0 then
        local rays = spell == "Scorching Ray"
        title:SetText(string.format("|cffffd100%s|r  -  %d %s left", spell, n, rays and (n == 1 and "ray" or "rays") or
            (n == 1 and "dart" or "darts")))
        icon:SetTexture((select(3, GetSpellInfo(spell))))
        prompt:Show()
    else
        prompt:Hide()
    end
    Paint()
end

local ev = CreateFrame("Frame")
ev:RegisterEvent("ACTIONBAR_SLOT_CHANGED")
ev:RegisterEvent("ACTIONBAR_PAGE_CHANGED")
ev:SetScript("OnEvent", function() if current.n > 0 then Paint() end end)
