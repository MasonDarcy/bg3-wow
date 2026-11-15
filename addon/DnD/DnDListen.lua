-- DnD "Listen in": a nearby player is talking to a villager (a private chat - not watched by whoever's near, the way
-- an encounter's talk is). The server offers it (DL^talker^villager) and withdraws it (DLX^talker); a button names
-- who's talking to whom, and a click watches it read-only (listen^talker -> the onlooker's panel, DW). No right-click
-- on the villager, which would start a talk of your own.
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end

local offers = {}                -- "talk:<talker>" / "game:<player>" -> { kind, who, with }, newest last in order
local order = {}

local B = DnD_GoldButton and DnD_GoldButton(UIParent, "Listen in", 300, 38, function() end)
    or CreateFrame("Button", "DnDListenButton", UIParent, "UIPanelButtonTemplate")
if not DnD_GoldButton then B:SetWidth(300) B:SetHeight(26) end
B:SetPoint("TOP", UIParent, "TOP", 0, -118)
B:SetFrameStrata("HIGH")
B:Hide()

local function Newest()
    for i = #order, 1, -1 do
        if offers[order[i]] then return order[i] end
    end
end

local function Render()
    local key = Newest()
    if not key then B:Hide() return end
    local o = offers[key]
    local label = o.kind == "game" and ("Watch the game: " .. o.who .. " at " .. o.with .. "'s table")
        or ("Listen in: " .. o.who .. " and " .. o.with)
    if B.SetText then B:SetText(label) end
    B.offer = o
    B.talker = o.who
    B:Show()
end

B:SetScript("OnClick", function(self)
    local o = self.offer
    if o then
        Send((o.kind == "game" and "tavwatch^" or "listen^") .. o.who)
        PlaySound("igMainMenuOptionCheckBoxOn")
    end
end)
B:SetScript("OnEnter", function(self)
    GameTooltip:SetOwner(self, "ANCHOR_BOTTOM")
    local game = self.offer and self.offer.kind == "game"
    GameTooltip:AddLine(game and "Watch the game" or "Listen in")
    GameTooltip:AddLine(game and ("Watch " .. (self.talker or "them") .. " play at the table, on your own panel. You can't play"
        .. " for them; close the panel to stop watching.") or ("Watch " .. (self.talker or "them") .. "'s conversation on your"
        .. " own panel. You can't choose for them; Escape stops listening."), 1, 1, 1, true)
    GameTooltip:Show()
end)
B:SetScript("OnLeave", function() GameTooltip:Hide() end)

-- DL / DLX (a villager chat) and DLG / DLGX (a game at a table) from the server (DnD.lua routes them here)
function DnD_Listen(msg)
    local k, who, with = strsplit("^", msg)
    if not who or who == "" then return end
    local kind = (k == "DLG" or k == "DLGX") and "game" or "talk"
    local key = kind .. ":" .. who
    if k == "DL" or k == "DLG" then
        offers[key] = { kind = kind, who = who, with = with or "someone" }
        for i = #order, 1, -1 do if order[i] == key then table.remove(order, i) end end
        table.insert(order, key)
    else
        offers[key] = nil
    end
    Render()
end

-- your own talk opening, or a panel you're already watching: no offers on screen (the server withdraws them too)
function DnD_ListenClear()
    wipe(offers)
    wipe(order)
    Render()
end

-- (for tools/smoke tests)
DnDListen_State = function() return B:IsShown(), B.talker end
