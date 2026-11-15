-- DnD tavern table: dice, cards and drinking contests with villagers, for a wager (server: DndTavern.cpp).
-- The server deals, rolls and pays; this only draws the table and sends choices:
--   GO^name^games^purse^money          the table opens (games: "dice,cards" / "drink" / "" = they won't play you)
--   GS^dice^bet^phase^npc^mine^rerolled^cheated^note^result
--   GS^cards^bet^phase^dealer^mine^total^cheated^note^result      (cards: rank-1)*4+suit, "?" face down)
--   GS^drink^bet^phase^round^myDrunk^npcDrunk^drink^cheated^note^result
--   GX                                 the table closes
-- result: 1 win, 0 push, -1 loss, 2 still playing. Sends tav^play^game^bet, tav^act^action[^arg], tav^leave.

local G = "Interface\\AddOns\\DnD\\games\\"
local PW, PH = 600, 410
local BETS = { 100, 500, 1000 }
local GAME_INFO = {
    dice = { "Highroll", "Three dice each. You see their roll, then may reroll any of yours once. Triples beat pairs, "
        .. "pairs beat plain totals." },
    cards = { "Thane's Twenty-One", "Get closer to 21 than the dealer without going over. Faces count 10, aces 1 or 11. "
        .. "A natural 21 pays 3 to 2." },
    drink = { "Drinking Contest", "Round after round, drink and make a CON save - each round stronger. Three failed "
        .. "saves and you're under the table. Dwarves have advantage." },
}

local function Sfx(cue, fallback)
    if DnD_API and DnD_API.Sfx and DnD_API.Sfx(cue) then return end
    if fallback then PlaySound(fallback) end
end
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end
local function Gp(c) c = tonumber(c) or 0 return (c % 100 == 0) and string.format("%d gp", c / 100) or string.format("%.2f gp", c / 100) end

-- ------------------------------------------------------------------ the panel
local P = CreateFrame("Frame", "DnDTavern", UIParent)
P:SetWidth(PW)
P:SetHeight(PH)
P:SetPoint("CENTER", UIParent, "CENTER", 0, 30)
P:SetFrameStrata("FULLSCREEN_DIALOG")
P:EnableMouse(true)
P:SetMovable(true)
P:RegisterForDrag("LeftButton")
P:SetScript("OnDragStart", P.StartMoving)
P:SetScript("OnDragStop", P.StopMovingOrSizing)
P:Hide()
tinsert(UISpecialFrames, "DnDTavern")
local felt = P:CreateTexture(nil, "BACKGROUND")
felt:SetTexture(G .. "felt.tga")
do
    local l, r, t, b = 18, 18, 18, 18
    if DnD_DragonRail then l, r, t, b = DnD_DragonRail(0.55) end
    felt:SetPoint("TOPLEFT", l, -t)
    felt:SetPoint("BOTTOMRIGHT", -r, b)
end
local inset = DnD_DragonFrame and DnD_DragonFrame(P, 0.55) or 30

local function Text(font, size, r, g, b, flags)
    local fs = P:CreateFontString(nil, "OVERLAY")
    fs:SetFont(font, size, flags or "OUTLINE")
    fs:SetTextColor(r, g, b)
    return fs
end
local title = Text("Fonts\\MORPHEUS.TTF", 22, 1, 0.85, 0.35)
title:SetPoint("TOP", 0, -inset + 4)
local sub = Text("Fonts\\FRIZQT__.TTF", 11, 0.85, 0.8, 0.65, "")
sub:SetPoint("TOP", title, "BOTTOM", 0, -2)
local note = Text("Fonts\\FRIZQT__.TTF", 13, 1, 0.95, 0.8)
note:SetPoint("BOTTOM", 0, inset + 54)
note:SetWidth(PW - 2 * inset - 20)
local big = Text("Fonts\\MORPHEUS.TTF", 30, 1, 0.85, 0.35)
big:SetPoint("CENTER", 0, 8)
local close = CreateFrame("Button", nil, P, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", -inset + 10, -inset + 10)
close:SetFrameLevel(P:GetFrameLevel() + 30)
close:SetScript("OnClick", function() Send(S.watch and "tav^unwatch" or "tav^leave") S.watch = nil P:Hide() end)

local S = { bet = 100, sel = {} }                                   -- the table's state as the server last sent it
local stage = CreateFrame("Frame", nil, P)                -- everything game-specific lives here
stage:SetAllPoints(P)

-- ------------------------------------------------------------------ pieces
local function Button(label, w, onClick)
    local b = DnD_GoldButton and DnD_GoldButton(P, label, w, 38, onClick) or CreateFrame("Button", nil, P, "UIPanelButtonTemplate")
    if not DnD_GoldButton then b:SetWidth(w) b:SetHeight(24) b:SetText(label) b:SetScript("OnClick", onClick) end
    b:SetFrameLevel(P:GetFrameLevel() + 25)
    b:Hide()
    return b
end
local function Row(buttons, y)                            -- centre a row of buttons y above the bottom
    local total = 0
    for _, b in ipairs(buttons) do total = total + b:GetWidth() + 8 end
    local x = -total / 2
    for _, b in ipairs(buttons) do
        b:ClearAllPoints()
        b:SetPoint("BOTTOMLEFT", P, "BOTTOM", x, y)
        b:Show()
        x = x + b:GetWidth() + 8
    end
end

local all = {}
local function Track(b) table.insert(all, b) return b end
local gameBtn, betBtn = {}, {}
for _, g in ipairs({ "dice", "cards", "drink" }) do
    gameBtn[g] = Track(Button(GAME_INFO[g][1], 160, function() Sfx("tav_bet") Send("tav^play^" .. g .. "^" .. S.bet) end))
    gameBtn[g]:SetScript("OnEnter", function() note:SetText("|cffc8b890" .. GAME_INFO[g][2] .. "|r") end)
end
for i, c in ipairs(BETS) do
    betBtn[i] = Track(Button(Gp(c), 78, function() S.bet = c Sfx("tav_bet") S.render() end))
end
local leave = Track(Button("Leave", 96, function() Send("tav^leave") P:Hide() end))
local stopB = Track(Button("Stop watching", 150, function() Send("tav^unwatch") S.watch = nil P:Hide() end))
local homeB = Track(Button("Make this inn your home", 230, function() Send("tav^home") end))   -- an innkeeper's table
local again = Track(Button("Again", 110, function() Sfx("tav_bet") Send("tav^play^" .. S.game .. "^" .. S.bet) end))
local backB = Track(Button("Other games", 130, function() S.view = "menu" S.render() end))
local reroll = Track(Button("Reroll", 110, function()
    local m = 0
    for i = 1, 3 do if S.sel[i] then m = m + 2 ^ (i - 1) end end
    if m > 0 then Send("tav^act^reroll^" .. m) end
end))
local stand = Track(Button("Stand", 100, function() Send("tav^act^stand") end))
local palmSix = Track(Button("Palm a six", 128, function()
    for i = 1, 3 do if S.sel[i] then Send("tav^act^cheat^" .. (i - 1)) return end end
    note:SetText("|cffc8b890Pick the die to swap first.|r")
end))
local hit = Track(Button("Hit", 100, function() Send("tav^act^hit") end))
local palmCard = Track(Button("Palm a card", 132, function() Send("tav^act^cheat") end))
local drinkB = Track(Button("Drink!", 110, function() Send("tav^act^drink") end))
local concede = Track(Button("Concede", 104, function() Send("tav^act^concede") end))
local spit = Track(Button("Spittoon", 112, function() Send("tav^act^cheat") end))
for _, b in ipairs({ palmSix, palmCard, spit }) do
    b:SetScript("OnEnter", function() note:SetText("|cffc8b890Sleight of Hand. Caught, and the wager's gone - and so is your welcome at this table.|r") end)
end

-- textures, pooled per game view
local pool, used = {}, {}
local function Tex(file, layer)
    local t = tremove(pool) or stage:CreateTexture()
    t:SetDrawLayer(layer or "ARTWORK")
    t:SetTexture(file)
    t:SetTexCoord(0, 1, 0, 1)
    t:SetVertexColor(1, 1, 1)
    t:SetAlpha(1)
    t:ClearAllPoints()
    t:Show()
    table.insert(used, t)
    return t
end
local fsPool, fsUsed = {}, {}
local function FS(size, r, g, b)
    local f = tremove(fsPool) or stage:CreateFontString(nil, "OVERLAY")
    f:SetFont("Fonts\\MORPHEUS.TTF", size, "")
    f:SetTextColor(r, g, b)
    f:ClearAllPoints()
    f:Show()
    table.insert(fsUsed, f)
    return f
end
local anim = {}                                           -- key -> { t0, dur, fn(k) }
local function ClearStage()
    for k in pairs(anim) do anim[k] = nil end            -- (their textures go back to the pool)
    for _, t in ipairs(used) do t:Hide() table.insert(pool, t) end
    for _, f in ipairs(fsUsed) do f:Hide() table.insert(fsPool, f) end
    used, fsUsed = {}, {}
    for _, b in ipairs(all) do b:Hide() end
    big:SetText("")
end
local function At(t, x, y, w, h)                          -- centred, x from the panel's middle, y from its top
    t:ClearAllPoints()
    t:SetPoint("CENTER", P, "TOP", x, -y)
    t:SetWidth(w)
    t:SetHeight(h or w)
end

-- ------------------------------------------------------------------ animation clock
local function Animate(key, dur, fn) anim[key] = { GetTime(), dur, fn } end
P:SetScript("OnUpdate", function(self)
    local now = GetTime()
    for k, a in pairs(anim) do
        local f = math.min(1, (now - a[1]) / a[2])
        a[3](f)
        if f >= 1 then anim[k] = nil end
    end
    -- a few drinks in, the table won't hold still
    local d = S.view == "drink" and (S.myDrunk or 0) or 0
    if d > 0 then
        P:ClearAllPoints()
        P:SetPoint("CENTER", UIParent, "CENTER", math.sin(now * 1.3) * d * 5, 30 + math.cos(now * 0.9) * d * 3)
    end
end)

-- ------------------------------------------------------------------ dice
local function Die(v, x, y, size, rolling, key)
    local t = Tex(G .. "dice6.tga")
    local function face(n) local k = n - 1 t:SetTexCoord((k % 4) / 4, (k % 4 + 1) / 4, math.floor(k / 4) / 2, (math.floor(k / 4) + 1) / 2) end
    face(v)
    At(t, x, y, size)
    if rolling then
        local last = 0
        Animate(key, 0.55 + math.random() * 0.25, function(k)
            if k < 1 then
                if GetTime() - last > 0.05 then last = GetTime() face(math.random(1, 6)) end
                At(t, x + (math.random() - 0.5) * 10 * (1 - k), y + (math.random() - 0.5) * 10 * (1 - k) - math.sin(k * 3.14) * 18, size)
            else
                face(v)
                At(t, x, y, size)
            end
        end)
    end
    return t
end

local function RenderDice()
    local npc, mine = S.npcDice or {}, S.myDice or {}
    local who = FS(16, 1, 0.9, 0.7)
    who:SetPoint("CENTER", P, "TOP", 0, -inset - 50)
    who:SetText(S.name)
    local you = FS(16, 0.7, 0.9, 1)
    you:SetPoint("CENTER", P, "TOP", 0, -inset - 172)
    you:SetText("You")
    for i = 1, 3 do
        local changedN = S.prevNpc and S.prevNpc[i] ~= npc[i]
        local changedM = S.prevMine and S.prevMine[i] ~= mine[i]
        Die(npc[i] or 1, (i - 2) * 72, inset + 100, 60, changedN or not S.prevNpc, "n" .. i)
        local d = Die(mine[i] or 1, (i - 2) * 72, inset + 222, 60, changedM or not S.prevMine, "m" .. i)
        if S.sel[i] and S.phase == "yours" then
            local ring = Tex(G .. "dice6.tga", "OVERLAY")
            ring:SetTexCoord(0.5, 0.75, 0.5, 1)
            At(ring, (i - 2) * 72, inset + 222, 70)
        end
    end
    if (not S.prevMine) or S.prevMine[1] ~= mine[1] or S.prevMine[2] ~= mine[2] or S.prevMine[3] ~= mine[3] then Sfx("dice_small") end
    S.prevNpc, S.prevMine = npc, mine
    if S.phase == "yours" then
        local row = { stand }
        if not S.rerolled then table.insert(row, 1, reroll) end
        if not S.cheated then table.insert(row, palmSix) end
        Row(row, inset + 6)
    end
end

-- clicking your dice (to pick which to reroll) happens on the panel itself
P:SetScript("OnMouseUp", function()
    if S.watch or S.view ~= "dice" or S.phase ~= "yours" or S.rerolled then return end
    local x, y = GetCursorPosition()
    local s = P:GetEffectiveScale()
    x, y = x / s - (P:GetLeft() + PW / 2), (P:GetTop() - y / s)
    for i = 1, 3 do
        if math.abs(x - (i - 2) * 72) < 32 and math.abs(y - (inset + 222)) < 32 then
            S.sel[i] = not S.sel[i]
            PlaySound("igMainMenuOptionCheckBoxOn")
            S.render()
        end
    end
end)

-- ------------------------------------------------------------------ cards
local RANK = { "A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "D", "T", "K" }
local FACE_EMBLEM = { [11] = 0, [12] = 2, [13] = 1 }       -- Dwarf: hammer, Thane: axe, King: crown
local SUIT_COLOR = { { 0.75, 0.1, 0.15 }, { 0.15, 0.25, 0.7 }, { 0.2, 0.55, 0.15 }, { 0.8, 0.5, 0.05 } }
local function Card(code, x, y, key, fresh)
    local w, h = 72, 108
    local c = tonumber(code)
    local parts = {}
    local face = Tex(G .. "cards.tga")
    if not c then
        face:SetTexCoord(0.25, 0.5, 0, 0.375)                 -- the back
    else
        face:SetTexCoord(0, 0.25, 0, 0.375)
        local rank, suit = math.floor(c / 4) + 1, c % 4
        local col = SUIT_COLOR[suit + 1]
        local gem = Tex(G .. "cards.tga", "OVERLAY")
        gem:SetTexCoord(0.5 + suit * 0.125, 0.5 + (suit + 1) * 0.125, 0, 0.125)
        local tl = FS(15, col[1], col[2], col[3])
        tl:SetText(RANK[rank])
        local br = FS(15, col[1], col[2], col[3])
        br:SetText(RANK[rank])
        local em
        if FACE_EMBLEM[rank] then
            em = Tex(G .. "cards.tga", "OVERLAY")
            local e = FACE_EMBLEM[rank]
            em:SetTexCoord(e * 0.125, (e + 1) * 0.125, 0.375, 0.5)
        end
        parts = { gem = gem, tl = tl, br = br, em = em }
    end
    local function place(px, py, a)
        At(face, px, py, w, h)
        face:SetAlpha(a)
        if parts.gem then
            if parts.em then
                At(parts.em, px, py + 2, 46)
                At(parts.gem, px + 20, py + 36, 18)
                parts.em:SetAlpha(a)
            else
                At(parts.gem, px, py + 4, 34)
            end
            parts.gem:SetAlpha(a)
            parts.tl:ClearAllPoints() parts.tl:SetPoint("TOPLEFT", P, "TOP", px - w / 2 + 6, -(py - h / 2 + 5))
            parts.br:ClearAllPoints() parts.br:SetPoint("BOTTOMRIGHT", P, "TOP", px + w / 2 - 6, -(py + h / 2 - 5))
            parts.tl:SetAlpha(a) parts.br:SetAlpha(a)
        end
    end
    place(x, y, 1)
    if fresh then                                          -- dealt from the deck on the right
        Sfx("tav_card", "igAbilityIconPickup")
        Animate(key, 0.28, function(k)
            local e = 1 - (1 - k) * (1 - k)
            place(220 + (x - 220) * e, 70 + (y - 70) * e, 0.3 + 0.7 * e)
        end)
    end
end

local function Cards(list) local t = {} for v in string.gmatch(list or "", "[^,]+") do table.insert(t, v) end return t end

local function RenderCards()
    local dealer, mine = Cards(S.dealer), Cards(S.mine)
    local deck = Tex(G .. "cards.tga", "BORDER")
    deck:SetTexCoord(0.25, 0.5, 0, 0.375)
    At(deck, 220, 70 + 0, 72, 108)
    local who = FS(15, 1, 0.9, 0.7)
    who:SetPoint("CENTER", P, "TOP", -200, -inset - 70)
    who:SetText(S.name)
    local you = FS(15, 0.7, 0.9, 1)
    you:SetPoint("CENTER", P, "TOP", -200, -inset - 196)
    you:SetText("You: " .. (S.total or ""))
    local prevD, prevM = S.prevDealer or {}, S.prevMineCards or {}
    for i, c in ipairs(dealer) do
        Card(c, (i - (#dealer + 1) / 2) * 60, inset + 92, "d" .. i, prevD[i] ~= c)
    end
    for i, c in ipairs(mine) do
        Card(c, (i - (#mine + 1) / 2) * 60, inset + 214, "c" .. i, prevM[i] ~= c)
    end
    S.prevDealer, S.prevMineCards = dealer, mine
    if S.phase == "yours" then
        local row = { hit, stand }
        if not S.cheated then table.insert(row, palmCard) end
        Row(row, inset + 6)
    end
end

-- ------------------------------------------------------------------ drinking
local DRINK_ICON = { ["Thunder Ale"] = 0, ["Dark Stout"] = 1, ["Dwarven Whiskey"] = 2, ["Moonshine"] = 3 }
local function Bar(x, y, frac, r, g, b, label)
    local fill = Tex("Interface\\Buttons\\WHITE8X8", "ARTWORK")
    fill:SetVertexColor(r, g, b)
    fill:ClearAllPoints()
    -- the frame's interior: 20..322 x 44..66 of 352x92, drawn at 0.6
    local s = 0.6
    fill:SetPoint("TOPLEFT", P, "TOP", x - 176 * s + 20 * s, -(y - 46 * s + 44 * s))
    fill:SetWidth(math.max(1, 302 * s * frac))
    fill:SetHeight(22 * s)
    local fr = Tex(G .. "bar.tga", "OVERLAY")
    fr:SetTexCoord(0, 352 / 512, 0, 92 / 128)
    At(fr, x, y, 352 * s, 92 * s)
    local l = FS(13, 1, 0.92, 0.75)
    l:SetPoint("BOTTOM", P, "TOP", x, -(y - 24))
    l:SetText(label)
end

local function Mugs(x, y, n, flip)
    for i = 1, n do
        local m = Tex(G .. "drinks.tga")
        local k = math.min(3, math.floor((i - 1) / 1))
        m:SetTexCoord(k / 4, (k + 1) / 4, 0, 0.25)
        At(m, x + (flip and -1 or 1) * (i - 1) * 26, y, 34)
        m:SetAlpha(0.55)
    end
end

local function RenderDrink()
    local my, npc, round = S.myDrunk or 0, S.npcDrunk or 0, S.round or 0
    Bar(-150, inset + 70, (3 - my) / 3, 0.85, 0.2, 0.2, "You")
    Bar(150, inset + 70, (3 - npc) / 3, 0.9, 0.6, 0.15, S.name)
    Mugs(-230, inset + 130, round, false)
    Mugs(230, inset + 130, round, true)
    local icon = DRINK_ICON[S.drink or ""] or 0
    local cup = Tex(G .. "drinks.tga")
    cup:SetTexCoord(icon / 4, (icon + 1) / 4, 0, 0.25)
    At(cup, 0, inset + 150, 96)
    local name = FS(18, 1, 0.85, 0.4)
    name:SetPoint("CENTER", P, "TOP", 0, -(inset + 214))
    name:SetText(S.phase == "yours" and (S.drink or "") or "")
    if S.prevRound and round > S.prevRound then
        Sfx("tav_drink", "igQuestLogAbandonQuest")
        Animate("cup", 0.6, function(k)
            At(cup, 0, inset + 150 - math.sin(k * 3.14) * 40, 96 * (1 + 0.15 * math.sin(k * 3.14)))
            cup:SetAlpha(1 - 0.5 * math.sin(k * 3.14))
        end)
    end
    S.prevRound = round
    if S.phase == "yours" then
        local row = { drinkB, concede }
        if not S.cheated then table.insert(row, spit) end
        Row(row, inset + 6)
    end
end

-- ------------------------------------------------------------------ views
local function RenderMenu()
    title:SetText(S.name or "")
    if (S.games or "") == "" then
        big:SetText("")
        note:SetText("|cffff8080\"I'll not sit at a table with you again.\"|r")
        Row(S.inn and { homeB, leave } or { leave }, inset + 6)
        return
    end
    sub:SetText(string.format("Their purse: %s   |   Yours: %s", Gp(S.purse), Gp(S.money)))
    local row = {}
    for g in string.gmatch(S.games, "[^,]+") do if gameBtn[g] then table.insert(row, gameBtn[g]) end end
    Row(row, inset + 120)
    for i, b in ipairs(betBtn) do
        b:GetNormalTexture():SetVertexColor(BETS[i] == S.bet and 1 or 0.6, BETS[i] == S.bet and 1 or 0.6, BETS[i] == S.bet and 1 or 0.6)
    end
    Row(betBtn, inset + 64)
    Row(S.inn and { homeB, leave } or { leave }, inset + 6)
    local wager = FS(14, 0.9, 0.85, 0.7)
    wager:SetPoint("BOTTOM", P, "BOTTOM", 0, inset + 106)
    wager:SetText("Your wager")
    note:SetText("|cffc8b890Pick a game. Point at it to hear the rules.|r")
end

local RenderTable                    -- (the table as the player sees it; S.render adds the watcher's read-only view)

function S.render()
    RenderTable()
    if not S.watch then return end
    -- watching someone else play: nothing to press but "Stop watching"
    for _, b in ipairs(all) do b:Hide() end
    Row({ stopB }, inset + 6)
    sub:SetText("|cffc8b890Watching " .. S.watch .. " play|r")
end

RenderTable = function()
    ClearStage()
    if S.view == "menu" then return RenderMenu() end
    title:SetText(GAME_INFO[S.game][1])
    sub:SetText(string.format("%s  |  wager %s", S.name or "", Gp(S.bet)))
    note:SetText(S.note or "")
    if S.game == "dice" then RenderDice() elseif S.game == "cards" then RenderCards() else RenderDrink() end
    if S.phase == "done" then
        local r = S.result
        big:SetText(r == 1 and "|cff80ff80You win!|r" or (r == 0 and "|cffe0d0a0A push.|r" or "|cffff7070You lose.|r"))
        if r == 1 then Sfx("tav_win", "LOOTWINDOWCOINSOUND") elseif r == -1 then Sfx("tav_lose") end
        Row({ again, backB, leave }, inset + 6)
    end
end

function DnD_Tavern(msg)
    local f = { strsplit("^", msg) }
    if f[1] == "GX" then S.watch = nil P:Hide() return end
    if f[1] == "GV" then S.watch = f[2] or "someone" return end   -- watching their table: the GO / GS that follow are theirs
    if f[1] == "GO" then
        S.name, S.games, S.purse, S.money, S.inn = f[2], f[3] or "", tonumber(f[4]) or 0, tonumber(f[5]) or 0, f[6] == "1"
        S.view = "menu"
        P:ClearAllPoints()
        P:SetPoint("CENTER", UIParent, "CENTER", 0, 30)
        P:Show()
        Sfx("game_open", "igCharacterInfoOpen")
        S.render()
        return
    end
    if f[1] ~= "GS" then return end
    local game = f[2]
    if S.game ~= game or S.view ~= game or (f[4] == "yours" and S.phase == "done") then
        -- a new hand: forget what was on the table
        S.prevNpc, S.prevMine, S.prevDealer, S.prevMineCards, S.prevRound = nil, nil, {}, {}, 0
        S.sel = {}
    end
    S.view, S.game, S.bet, S.phase = game, game, tonumber(f[3]) or S.bet, f[4]
    if game == "dice" then
        local function nums(s) local t = {} for v in string.gmatch(s or "", "%d+") do table.insert(t, tonumber(v)) end return t end
        S.npcDice, S.myDice, S.rerolled, S.cheated, S.note, S.result = nums(f[5]), nums(f[6]), f[7] == "1", f[8] == "1", f[9], tonumber(f[10])
        if S.phase ~= "yours" then S.sel = {} end
    elseif game == "cards" then
        S.dealer, S.mine, S.total, S.cheated, S.note, S.result = f[5], f[6], f[7], f[8] == "1", f[9], tonumber(f[10])
    else
        S.round, S.myDrunk, S.npcDrunk, S.drink, S.cheated, S.note, S.result =
            tonumber(f[5]), tonumber(f[6]), tonumber(f[7]), f[8], f[9] == "1", f[10], tonumber(f[11])
    end
    if not P:IsShown() then P:Show() end
    S.render()
end
