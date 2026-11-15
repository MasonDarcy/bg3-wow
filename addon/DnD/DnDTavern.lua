-- DnD tavern table: dice, cards and drinking contests with villagers, for a wager (server: DndTavern.cpp).
-- The server deals, rolls and pays; this only draws the table and sends choices:
--   GO^name^games^purse^money^inn^maxbet[^wager]   the table opens (games: "dice,cards" / "drink" / "" = they won't
--                                          play you; wager 1: an encounter's single hand - "Continue" goes back to the talk)
--   GS^dice^bet^phase^npc^mine^rerolled^cheated^note^result
--   GS^cards^bet^phase^dealer^mine^total^cheated^note^result      (cards: rank-1)*4+suit, "?" face down)
--   GS^drink^bet^phase^round^myDrunk^npcDrunk^drink^cheated^note^result
--   GX                                     the table closes
-- result: 1 win, 0 push, -1 loss, 2 still playing. Sends tav^play^game^bet, tav^act^action[^arg], tav^menu (the purses
-- again, after a hand), tav^leave.
-- Money is shown the way the bag shows it (1 gp here is a WoW silver): coins, not "gp".

local G = "Interface\\AddOns\\DnD\\games\\"
local PW, PH = 600, 410
local MIN_BET, STEP = 100, 100                            -- a silver, in silvers (the server holds the top: GO's maxbet)
local GAME_INFO = {
    dice = { "Highroll", "Three dice each. You see their roll, then may reroll any of yours once. Triples beat pairs, "
        .. "pairs beat plain totals." },
    cards = { "Thane's Twenty-One", "Get closer to 21 than the dealer without going over. Faces count 10, aces 1 or 11. "
        .. "A natural 21 pays 3 to 2." },
    drink = { "Drinking Contest", "Round after round, drink and make a CON save - each round stronger. Three failed "
        .. "saves and you're under the table. Dwarves have advantage." },
}
local TILE = { dice = 6, cards = 7, drink = 8 }           -- tavern2.tga: the menu's game tiles

local function Sfx(cue, fallback)
    if DnD_API and DnD_API.Sfx and DnD_API.Sfx(cue) then return end
    if fallback then PlaySound(fallback) end
end
local function Send(msg) SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player")) end
-- copper as the bag shows it: 1 gold 20 silver 5 copper, with the coins' own icons
local COIN = "|TInterface\\MoneyFrame\\UI-%sIcon:%d:%d:2:0|t"
local function Coins(c, size)
    c = math.floor(tonumber(c) or 0)
    size = size or 0
    local g, s, k = math.floor(c / 10000), math.floor(c / 100) % 100, c % 100
    local out = {}
    if g > 0 then out[#out + 1] = g .. COIN:format("Gold", size, size) end
    if s > 0 then out[#out + 1] = s .. COIN:format("Silver", size, size) end
    if k > 0 or #out == 0 then out[#out + 1] = k .. COIN:format("Copper", size, size) end
    return table.concat(out, " ")
end
local function Cell4(t, k) t:SetTexCoord((k % 4) / 4, (k % 4 + 1) / 4, math.floor(k / 4) / 4, (math.floor(k / 4) + 1) / 4) end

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

local function Text(font, size, r, g, b, flags, parent)
    local fs = (parent or P):CreateFontString(nil, "OVERLAY")
    fs:SetFont(font, size, flags or "OUTLINE")
    fs:SetTextColor(r, g, b)
    return fs
end
local title = Text("Fonts\\MORPHEUS.TTF", 22, 1, 0.85, 0.35)
title:SetPoint("TOP", 0, -inset + 4)
local sub = Text("Fonts\\FRIZQT__.TTF", 11, 0.85, 0.8, 0.65, "")
sub:SetPoint("TOP", title, "BOTTOM", 0, -2)
-- the result's banner: over the table's pieces (they live on `stage`, a child frame), under the buttons
local banner = CreateFrame("Frame", nil, P)
banner:SetAllPoints(P)
banner:SetFrameLevel(P:GetFrameLevel() + 20)
local ribbon = banner:CreateTexture(nil, "ARTWORK")
ribbon:SetTexture(G .. "tavern2.tga")
Cell4(ribbon, 15)
ribbon:Hide()
local big = Text("Fonts\\MORPHEUS.TTF", 30, 1, 0.85, 0.35, nil, banner)
big:SetPoint("CENTER", 0, 8)
local note = Text("Fonts\\FRIZQT__.TTF", 13, 1, 0.95, 0.8, nil, banner)
note:SetPoint("BOTTOM", 0, inset + 54)
note:SetWidth(PW - 2 * inset - 20)

local S = { bet = 100, sel = {} }                                   -- the table's state as the server last sent it
local close = CreateFrame("Button", nil, P, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", -inset + 10, -inset + 10)
close:SetFrameLevel(P:GetFrameLevel() + 30)
close:SetScript("OnClick", function() Send(S.watch and "tav^unwatch" or "tav^leave") S.watch = nil P:Hide() end)

local stage = CreateFrame("Frame", nil, P)                -- everything game-specific lives here
stage:SetAllPoints(P)

local function At(t, x, y, w, h)                          -- centred, x from the panel's middle, y from its top
    t:ClearAllPoints()
    t:SetPoint("CENTER", P, "TOP", x, -y)
    t:SetWidth(w)
    t:SetHeight(h or w)
end

-- ------------------------------------------------------------------ pieces
local function Button(label, w, onClick)
    local b = DnD_GoldButton and DnD_GoldButton(P, label, w, 38, onClick) or CreateFrame("Button", nil, P, "UIPanelButtonTemplate")
    if not DnD_GoldButton then b:SetWidth(w) b:SetHeight(24) b:SetText(label) b:SetScript("OnClick", onClick) end
    b:SetFrameLevel(P:GetFrameLevel() + 25)
    b:Hide()
    return b
end
local function Row(buttons, y, gap)                       -- centre a row of buttons y above the bottom
    gap = gap or 8
    local total = 0
    for _, b in ipairs(buttons) do total = total + b:GetWidth() + gap end
    local x = -(total - gap) / 2
    for _, b in ipairs(buttons) do
        b:ClearAllPoints()
        b:SetPoint("BOTTOMLEFT", P, "BOTTOM", x, y)
        b:Show()
        x = x + b:GetWidth() + gap
    end
end

local all = {}
local function Track(b) table.insert(all, b) return b end

-- the wager: a brass rail with a coin to drag, - / + and all in; the wheel works anywhere on it
local function MaxBet()
    local m = math.min(S.money or 0, S.maxBet or 0)
    return math.max(MIN_BET, math.floor(m / STEP) * STEP)
end
local wager = CreateFrame("Frame", nil, P)
wager:SetWidth(240)
wager:SetHeight(40)
wager:SetFrameLevel(P:GetFrameLevel() + 24)
wager:EnableMouse(true)
wager:EnableMouseWheel(true)
wager:Hide()
Track(wager)
local rail = wager:CreateTexture(nil, "ARTWORK")
rail:SetTexture(G .. "tavern2.tga")
rail:SetTexCoord(0.5, 0.75, 0.75 + 0.38 / 4, 0.75 + 0.62 / 4)
rail:SetPoint("LEFT", 0, 0)
rail:SetPoint("RIGHT", 0, 0)
rail:SetHeight(26)
local knob = wager:CreateTexture(nil, "OVERLAY")
knob:SetTexture(G .. "tavern2.tga")
Cell4(knob, 13)
knob:SetWidth(40)
knob:SetHeight(40)
local wagerText = Text("Fonts\\MORPHEUS.TTF", 17, 1, 0.9, 0.6, nil, wager)
wagerText:SetPoint("BOTTOM", wager, "TOP", 0, 8)
local wagerPile = wager:CreateTexture(nil, "ARTWORK")
wagerPile:SetTexture(G .. "tavern2.tga")
wagerPile:SetWidth(76)
wagerPile:SetHeight(76)
wagerPile:SetPoint("LEFT", wager, "RIGHT", 112, 14)
local function UpdateWager()
    local mx = MaxBet()
    local f = mx > MIN_BET and (S.bet - MIN_BET) / (mx - MIN_BET) or 0
    knob:ClearAllPoints()
    knob:SetPoint("CENTER", wager, "LEFT", 8 + f * (wager:GetWidth() - 16), 0)
    wagerText:SetText("Your wager:  " .. Coins(S.bet, 15))
    Cell4(wagerPile, f < 0.25 and 0 or (f < 0.7 and 1 or 2))
end
local function SetBet(c)
    local was = S.bet
    S.bet = math.max(MIN_BET, math.min(MaxBet(), math.floor((tonumber(c) or MIN_BET) / STEP + 0.5) * STEP))
    if S.bet ~= was then Sfx("tav_bet") end
    UpdateWager()
end
function DnD_TavernBet(c) SetBet(c) end                   -- (the smoke test sets the wager this way)
local function FromCursor()
    local x = GetCursorPosition() / wager:GetEffectiveScale() - (wager:GetLeft() or 0)
    local f = math.max(0, math.min(1, (x - 8) / (wager:GetWidth() - 16)))
    SetBet(MIN_BET + f * (MaxBet() - MIN_BET))
end
wager:SetScript("OnMouseDown", function(self) self.drag = true FromCursor() end)
wager:SetScript("OnMouseUp", function(self) self.drag = nil end)
wager:SetScript("OnUpdate", function(self) if self.drag then FromCursor() end end)
wager:SetScript("OnMouseWheel", function(_, d) SetBet(S.bet + d * STEP * (IsShiftKeyDown() and 5 or 1)) end)
local minus = Track(Button("-", 40, function() SetBet(S.bet - STEP) end))
local plus = Track(Button("+", 40, function() SetBet(S.bet + STEP) end))
local allIn = Track(Button("All in", 84, function() SetBet(MaxBet()) end))

local gameBtn = {}
for _, g in ipairs({ "dice", "cards", "drink" }) do
    local b = CreateFrame("Button", nil, P)
    b:SetWidth(124)
    b:SetHeight(146)
    local t = b:CreateTexture(nil, "ARTWORK")
    t:SetTexture(G .. "tavern2.tga")
    Cell4(t, TILE[g])
    t:SetPoint("TOP", 0, 0)
    t:SetWidth(124)
    t:SetHeight(124)
    local hl = b:CreateTexture(nil, "HIGHLIGHT")
    hl:SetTexture(G .. "tavern2.tga")
    Cell4(hl, TILE[g])
    hl:SetAllPoints(t)
    hl:SetBlendMode("ADD")
    hl:SetAlpha(0.35)
    local fs = b:CreateFontString(nil, "OVERLAY")
    fs:SetFont("Fonts\\MORPHEUS.TTF", 14, "OUTLINE")
    fs:SetTextColor(1, 0.85, 0.4)
    fs:SetPoint("BOTTOM", 0, 2)
    b:SetFontString(fs)
    b:SetText(GAME_INFO[g][1])
    b:SetFrameLevel(P:GetFrameLevel() + 25)
    b:SetScript("OnClick", function() Sfx("tav_bet") Send("tav^play^" .. g .. "^" .. S.bet) end)
    b:SetScript("OnEnter", function() note:SetText("|cffc8b890" .. GAME_INFO[g][2] .. "|r") end)
    b:Hide()
    gameBtn[g] = Track(b)
end
local leave = Track(Button("Leave", 96, function() Send("tav^leave") P:Hide() end))
local stopB = Track(Button("Stop watching", 150, function() Send("tav^unwatch") S.watch = nil P:Hide() end))
local homeB = Track(Button("Make this inn your home", 230, function() Send("tav^home") end))   -- an innkeeper's table
local again = Track(Button("Again", 110, function() Sfx("tav_bet") Send("tav^play^" .. S.game .. "^" .. S.bet) end))
local backB = Track(Button("Other games", 130, function() Send("tav^menu") S.view = "menu" S.render() end))
local continueB = Track(Button("Continue", 120, function() Send("tav^leave") P:Hide() end))   -- an encounter's wager: back to the talk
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
    b:SetScript("OnEnter", function() note:SetText("|cffc8b890Sleight of Hand. Caught, and the wager's gone - and the "
        .. "one you're cheating may not take it kindly.|r") end)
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
    t:SetBlendMode("BLEND")
    t:ClearAllPoints()
    t:Show()
    table.insert(used, t)
    return t
end
local function T2(k, layer) local t = Tex(G .. "tavern2.tga", layer) Cell4(t, k) return t end
local fsPool, fsUsed = {}, {}
local function FS(size, r, g, b)
    local f = tremove(fsPool) or stage:CreateFontString(nil, "OVERLAY")
    f:SetFont("Fonts\\MORPHEUS.TTF", size, "")
    f:SetTextColor(r, g, b)
    f:SetAlpha(1)
    f:ClearAllPoints()
    f:Show()
    table.insert(fsUsed, f)
    return f
end
local anim = {}                                           -- key -> { t0, dur, fn(k) }
local flames = {}                                         -- the candles' flames (they flicker on the clock)
local function ClearStage()
    for k in pairs(anim) do anim[k] = nil end            -- (their textures go back to the pool)
    for _, t in ipairs(used) do t:Hide() table.insert(pool, t) end
    for _, f in ipairs(fsUsed) do f:Hide() table.insert(fsPool, f) end
    used, fsUsed, flames = {}, {}, {}
    for _, b in ipairs(all) do b:Hide() end
    big:SetText("")
    ribbon:Hide()
end

-- ------------------------------------------------------------------ animation clock
local function Animate(key, dur, fn) anim[key] = { GetTime(), dur, fn } end
local function Ease(k) return 1 - (1 - k) ^ 3 end
P:SetScript("OnUpdate", function(self)
    local now = GetTime()
    for k, a in pairs(anim) do
        local f = math.min(1, (now - a[1]) / a[2])
        a[3](f)
        if f >= 1 then anim[k] = nil end
    end
    for i, fl in ipairs(flames) do
        local j = math.sin(now * 9 + i * 2) * 0.5 + math.sin(now * 23 + i) * 0.3
        fl.t:SetAlpha(0.8 + 0.2 * j)
        At(fl.t, fl.x + math.sin(now * 5 + i) * 0.8, fl.y, fl.s * (1 + 0.05 * j))
    end
    -- a few drinks in, the table won't hold still
    local d = S.view == "drink" and (S.myDrunk or 0) or 0
    if d > 0 then
        P:ClearAllPoints()
        P:SetPoint("CENTER", UIParent, "CENTER", math.sin(now * 1.3) * d * 5, 30 + math.cos(now * 0.9) * d * 3)
    end
end)

-- the table's dressing: a candle at each near corner
local function Candles()
    for _, x in ipairs({ -PW / 2 + inset + 34, PW / 2 - inset - 34 }) do
        local y = PH - inset - 56
        At(T2(4, "BORDER"), x, y, 72)
        local f = T2(5, "ARTWORK")
        f:SetBlendMode("ADD")
        table.insert(flames, { t = f, x = x, y = y - 10, s = 84 })
    end
end

-- the pot: the stake on the table, and where it goes when the hand is done
local function Pot(x, y)
    local k = S.bet >= 1500 and 2 or (S.bet >= 500 and 1 or 0)
    local t = T2(k, "ARTWORK")
    At(t, x, y, 92)
    local l = FS(13, 1, 0.92, 0.75)
    l:SetPoint("TOP", P, "TOP", x, -(y + 30))
    l:SetText(Coins(S.bet, 12))
    if S.phase ~= "done" or S.result == 0 or S.potShown then return end
    S.potShown = true
    local win = S.result == 1
    local tx, ty = 0, win and (PH - inset - 40) or (inset + 30)
    Animate("pot", 0.8, function(e)
        e = Ease(e)
        At(t, x + (tx - x) * e, y + (ty - y) * e, 92 * (1 + (win and 0.25 or -0.5) * e))
        t:SetAlpha(1 - 0.85 * e)
        l:SetAlpha(1 - e)
    end)
    for i = 1, win and 10 or 6 do                          -- coins skittering after it
        local c = T2(3, "OVERLAY")
        At(c, x, y, 1)
        local d, ox = 0.15 + i * 0.05, (math.random() - 0.5) * 60
        Animate("coin" .. i, 0.6 + d, function(e)
            local q = math.max(0, (e * (0.6 + d) - d) / 0.6)
            local qe = Ease(math.min(1, q))
            At(c, x + (tx + ox - x) * qe, y + (ty - y) * qe - math.sin(qe * 3.14) * 40, q > 0 and 18 or 0.1)
            c:SetAlpha(q > 0 and (1 - qe * 0.6) or 0)
        end)
    end
end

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
    who:SetPoint("CENTER", P, "TOP", -190, -(inset + 100))
    who:SetText(S.name)
    who:SetWidth(120)
    local you = FS(16, 0.7, 0.9, 1)
    you:SetPoint("CENTER", P, "TOP", -190, -(inset + 222))
    you:SetText("You")
    for i = 1, 3 do
        local changedN = S.prevNpc and S.prevNpc[i] ~= npc[i]
        local changedM = S.prevMine and S.prevMine[i] ~= mine[i]
        Die(npc[i] or 1, (i - 2) * 72, inset + 100, 60, changedN or not S.prevNpc, "n" .. i)
        Die(mine[i] or 1, (i - 2) * 72, inset + 222, 60, changedM or not S.prevMine, "m" .. i)
        if S.sel[i] and S.phase == "yours" then
            local ring = Tex(G .. "dice6.tga", "OVERLAY")
            ring:SetTexCoord(0.5, 0.75, 0.5, 1)
            At(ring, (i - 2) * 72, inset + 222, 70)
        end
    end
    if (not S.prevMine) or S.prevMine[1] ~= mine[1] or S.prevMine[2] ~= mine[2] or S.prevMine[3] ~= mine[3] then Sfx("dice_small") end
    S.prevNpc, S.prevMine = npc, mine
    Pot(196, inset + 160)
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
local DECK_X, DECK_Y = 222, inset + 92                    -- the deck, beside the dealer's hand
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
    if fresh then                                          -- dealt from the deck
        Sfx("tav_card", "igAbilityIconPickup")
        Animate(key, 0.28, function(k)
            local e = 1 - (1 - k) * (1 - k)
            place(DECK_X + (x - DECK_X) * e, DECK_Y + (y - DECK_Y) * e, 0.3 + 0.7 * e)
        end)
    end
end

local function Cards(list) local t = {} for v in string.gmatch(list or "", "[^,]+") do table.insert(t, v) end return t end

local function RenderCards()
    local dealer, mine = Cards(S.dealer), Cards(S.mine)
    for k = 2, 0, -1 do                                    -- the deck, a little stack of backs
        local deck = Tex(G .. "cards.tga", "BORDER")
        deck:SetTexCoord(0.25, 0.5, 0, 0.375)
        At(deck, DECK_X + k * 2, DECK_Y + k * 2, 72, 108)
        if k > 0 then deck:SetVertexColor(0.7, 0.7, 0.7) end
    end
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
    Pot(222, inset + 214)
    if S.phase == "yours" then
        local row = { hit, stand }
        if not S.cheated then table.insert(row, palmCard) end
        Row(row, inset + 6)
    end
end

-- ------------------------------------------------------------------ drinking
local DRINK_ICON = { ["Thunder Ale"] = 9, ["Dark Stout"] = 10, ["Dwarven Whiskey"] = 11, ["Moonshine"] = 12 }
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

local DRINK_ORDER = { 9, 10, 11, 12, 12 }
local function Mugs(x, y, n, flip)                        -- the empties so far, lined up
    for i = 1, n do
        local m = T2(DRINK_ORDER[math.min(5, i)], "ARTWORK")
        At(m, x + (flip and -1 or 1) * (i - 1) * 28, y, 44)
        m:SetAlpha(0.6)
    end
end

local function RenderDrink()
    local my, npc, round = S.myDrunk or 0, S.npcDrunk or 0, S.round or 0
    Bar(-150, inset + 70, (3 - my) / 3, 0.85, 0.2, 0.2, "You")
    Bar(150, inset + 70, (3 - npc) / 3, 0.9, 0.6, 0.15, S.name)
    Mugs(-230, inset + 130, round, false)
    Mugs(230, inset + 130, round, true)
    local cup = T2(DRINK_ICON[S.drink or ""] or 9, "ARTWORK")
    At(cup, 0, inset + 150, 116)
    local name = FS(18, 1, 0.85, 0.4)
    name:SetPoint("CENTER", P, "TOP", 0, -(inset + 218))
    name:SetText(S.phase == "yours" and (S.drink or "") or "")
    if S.prevRound and round > S.prevRound then
        Sfx("tav_drink", "igQuestLogAbandonQuest")
        Animate("cup", 0.6, function(k)
            At(cup, 0, inset + 150 - math.sin(k * 3.14) * 40, 116 * (1 + 0.15 * math.sin(k * 3.14)))
            cup:SetAlpha(1 - 0.5 * math.sin(k * 3.14))
        end)
    end
    S.prevRound = round
    Pot(196, inset + 196)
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
    sub:SetText(string.format("Their purse: %s     Yours: %s", Coins(S.purse, 11), Coins(S.money, 11)))
    local row = {}
    for g in string.gmatch(S.games, "[^,]+") do if gameBtn[g] then table.insert(row, gameBtn[g]) end end
    Row(row, inset + 158, 22)
    -- the wager
    wager:ClearAllPoints()
    wager:SetPoint("BOTTOM", P, "BOTTOM", -34, inset + 96)
    wager:Show()
    minus:ClearAllPoints() minus:SetPoint("RIGHT", wager, "LEFT", -6, 0) minus:Show()
    plus:ClearAllPoints() plus:SetPoint("LEFT", wager, "RIGHT", 6, 0) plus:Show()
    allIn:ClearAllPoints() allIn:SetPoint("LEFT", plus, "RIGHT", 6, 0) allIn:Show()
    SetBet(S.bet)
    Row(S.inn and { homeB, leave } or { leave }, inset + 6)
    note:SetText((S.money or 0) < MIN_BET and "|cffff8080You haven't a silver to your name.|r"
        or "|cffc8b890Set your wager, then pick a game. Point at one to hear its rules.|r")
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
    Candles()
    if S.view == "menu" then return RenderMenu() end
    if S.view == "wait" then return end                   -- (a wager: the hand is a moment away)
    title:SetText(GAME_INFO[S.game][1])
    sub:SetText(string.format("%s     wager %s", S.name or "", Coins(S.bet, 11)))
    note:SetText(S.note or "")
    if S.game == "dice" then RenderDice() elseif S.game == "cards" then RenderCards() else RenderDrink() end
    if S.phase == "done" then
        local r = S.result
        At(ribbon, 0, PH / 2 - 8, 330, 165)
        if r == 1 then ribbon:SetVertexColor(0.95, 0.72, 0.22) elseif r == 0 then ribbon:SetVertexColor(0.5, 0.48, 0.44)
        else ribbon:SetVertexColor(0.62, 0.12, 0.1) end
        ribbon:Show()
        big:SetText(r == 1 and "|cff3a2008You win!|r" or (r == 0 and "|cfff0e0c0A push.|r" or "|cffffd0c0You lose.|r"))
        if not S.cheered then
            S.cheered = true
            if r == 1 then Sfx("tav_win", "LOOTWINDOWCOINSOUND") elseif r == -1 then Sfx("tav_lose") end
        end
        Row(S.wager and { continueB } or { again, backB, leave }, inset + 6)
    end
end

function DnD_Tavern(msg)
    local f = { strsplit("^", msg) }
    if f[1] == "GX" then S.watch = nil P:Hide() return end
    if f[1] == "GV" then S.watch = f[2] or "someone" return end   -- watching their table: the GO / GS that follow are theirs
    if f[1] == "GO" then
        S.name, S.games, S.purse, S.money, S.inn = f[2], f[3] or "", tonumber(f[4]) or 0, tonumber(f[5]) or 0, f[6] == "1"
        S.maxBet = tonumber(f[7]) or math.min(S.purse, 2500)
        S.wager = f[8] == "1"                             -- an encounter's wager: one hand, then back to the talk
        S.view = S.wager and "wait" or "menu"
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
        S.sel, S.potShown, S.cheered = {}, nil, nil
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
