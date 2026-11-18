-- DnD treat minigames, the second set (the first is DnDGames.lua, whose panel and drawing kit these share).
-- Payoffs (can't be lost - the find is already yours, this is getting it out):
--   pry      lever the nails out of a crate lid: press on a nail and drag down
--   pan      swirl the pan (circle the mouse, button held) until the silt washes out
--   sift     shake the sieve (button held, side to side) until the sand falls through
--   shards   drag the pieces of a broken tablet back into its outline
-- Puzzles (can be lost; level 1 is the hard one):
--   dial     a strongbox's dial: turn it until a tumbler clicks, then pull the handle - three or four numbers
--   slide    a torn map pasted on tiles: slide them back into place before the moves run out
--   pipes    turn the channel stones until the water runs from the spring to the basin
--   wards    a seal of glyphs: touching one flips it and its neighbours - put them all out
--   pairs    tiles face down: turn two at a time and find every pair
--   sticks   a fallen heap of beams: lift them off one by one, never one with another lying on it
--   wire     guide the probe along the trap's groove without touching the sides
--   pour     fill each vial to its mark - the stream keeps running a moment after you let go
--   fish     reel it in: keep the line's tension in the band while it fights
--   cipher   a clasp of letter wheels that turn their neighbours too: spell the word
--   tracks   read a trail across a field of crossing tracks, print by print (another of its kind crossed it)
--   shells   keep your eye on the cup with the find under it
--   forge    work the bellows to hold the metal at the right heat until the seal gives
-- Each game registers itself with DnD_RegisterGame; the server only knows which are payoffs (DndTreats.cpp).
-- DnDGame_State is what the offline smoke test (tools/smoke_treat_games.py) reads to play each one.

local K = DnDGameKit
if not K then return end
local W, H, G = K.W, K.H, K.G
local stage, status, hint = K.stage, K.status, K.hint
local Tex, At, Cell, Burst, After, Shake, Sfx, Finish = K.Tex, K.At, K.Cell, K.Burst, K.After, K.Shake, K.Sfx, K.Finish
local Cursor, ItemIcon = K.CursorOnStage, K.ItemIcon
local WHITE = "Interface\\Buttons\\WHITE8X8"
local function Cur() return K.Cur() end
local function Hard() return Cur().level == 1 end
local function Kit5(k, layer, parent)                     -- a sprite from kit5.tga (8 x 8 cells)
    local t = K.Tex(parent or K.stage, K.G .. "kit5.tga", layer or "ARTWORK")
    K.Cell(t, 8, 8, k)
    return t
end
local function Kit4(k, layer, parent)                     -- a sprite from kit4.tga (8 x 8 cells)
    local t = K.Tex(parent or K.stage, K.G .. "kit4.tga", layer or "ARTWORK")
    K.Cell(t, 8, 8, k)
    return t
end

K.fx:SetFrameLevel(stage:GetFrameLevel() + 30)       -- particles over the layered pieces below

-- words over the stage
local textFrame = CreateFrame("Frame", nil, stage)
textFrame:SetAllPoints(stage)
textFrame:SetFrameLevel(stage:GetFrameLevel() + 25)
local labels, usedLabels = {}, {}
local function Label(x, y, text, size, r, g, b)
    local f = tremove(labels) or textFrame:CreateFontString(nil, "OVERLAY")
    f:SetFont("Fonts\\MORPHEUS.TTF", size or 18, "OUTLINE")
    f:SetTextColor(r or 1, g or 0.85, b or 0.35)
    f:ClearAllPoints()
    f:SetPoint("CENTER", stage, "TOPLEFT", x, -y)
    f:SetText(text)
    f:Show()
    tinsert(usedLabels, f)
    return f
end

-- layers: a frame per depth, for pieces that must stack in a set order (beams, dragged shards)
local layers = {}
local function Layer(i)
    local f = layers[i]
    if not f then
        f = CreateFrame("Frame", nil, stage)
        f:SetAllPoints(stage)
        layers[i] = f
    end
    f:SetFrameLevel(stage:GetFrameLevel() + 1 + i)
    f:Show()
    return f
end

K.OnClear(function()
    for _, f in ipairs(usedLabels) do f:Hide() tinsert(labels, f) end
    usedLabels = {}
    DnDGame_State = nil
end)

local function Box(x, y, w, h, r, g, b, a, layer, parent)
    local t = Tex(parent or stage, WHITE, layer or "ARTWORK")
    t:SetVertexColor(r, g, b)
    t:SetAlpha(a or 1)
    At(t, x, y, w, h)
    return t
end
local function TopLeftBox(t, x, y, w, h)              -- a box hung from its top-left corner (bars that grow)
    t:ClearAllPoints()
    t:SetPoint("TOPLEFT", stage, "TOPLEFT", x, -y)
    t:SetWidth(math.max(0.01, w))
    t:SetHeight(math.max(0.01, h))
end

-- a whole texture turned by angle a (radians, clockwise on screen); the art must have room to turn in
local function Rot(t, a)
    local c, s = math.cos(a), math.sin(a)
    local function P(x, y) return 0.5 + (x * c + y * s) * 0.5, 0.5 + (-x * s + y * c) * 0.5 end
    local ulx, uly = P(-1, -1)
    local llx, lly = P(-1, 1)
    local urx, ury = P(1, -1)
    local lrx, lry = P(1, 1)
    t:SetTexCoord(ulx, uly, llx, lly, urx, ury, lrx, lry)
end
-- a sheet's cell turned q quarter turns clockwise (exact corners, so no bleed)
local function CellQ(t, cols, rows, k, q)
    local c, r = k % cols, math.floor(k / cols)
    local u0, u1, v0, v1 = c / cols, (c + 1) / cols, r / rows, (r + 1) / rows
    local UL, LL, UR, LR = { u0, v0 }, { u0, v1 }, { u1, v0 }, { u1, v1 }
    for _ = 1, (q or 0) % 4 do UL, LL, UR, LR = LL, LR, UL, UR end
    t:SetTexCoord(UL[1], UL[2], LL[1], LL[2], UR[1], UR[2], LR[1], LR[2])
end

local function Pips(n, sym, col)
    return string.rep("|cff" .. (col or "80d8ff") .. (sym or "*") .. "|r", math.max(0, n))
end
local function Muted() return DnD_API and DnD_API.Muted and DnD_API.Muted() end
local function Chime(i)
    if not Muted() then PlaySoundFile("Interface\\AddOns\\DnD\\sounds\\tune\\rune_" .. i .. ".ogg") end
end
local function Reveal(x, y, size)
    Cur().revealAt = { x, y }
    local ic = Tex(K.fx, ItemIcon(Cur().item), "OVERLAY")
    local t0 = GetTime()
    local tick = Cur().tick
    Cur().tick = function(dt, now)
        if tick then tick(dt, now) end
        local k = math.min(1, (now - t0) / 0.5)
        At(ic, x, y - 30 * K.EaseOut(k), (size or 50) + 14 * K.EaseBack(k))
    end
    Burst(8, x, y, 3, 120, { col = 1, add = true, size = 30, g = 0, up = 0, life = 1.0 })
    Sfx("game_reveal", "LOOTWINDOWCOINSOUND")
end
local function Lose(text, delay)
    status:SetText("|cffff6060" .. text .. "|r")
    Shake(1, 0.3)
    Finish(false, delay or 1.8)
end
local function Win(text, x, y, delay)
    status:SetText("|cff80ff80" .. text .. "|r")
    Sfx("game_solved", "igQuestListComplete")
    After(0.5, function() Reveal(x or W / 2, y or H / 2) end)
    Finish(true, delay or 2.4)
end

-- (shared with the third set, DnDGames3.lua)
K.Box, K.TopLeftBox, K.Label, K.Layer, K.Rot, K.CellQ, K.Pips = Box, TopLeftBox, Label, Layer, Rot, CellQ, Pips
K.Chime, K.Reveal, K.Lose, K.Win, K.Hard, K.WHITE = Chime, Reveal, Lose, Win, Hard, WHITE
K.MapTexture = function(n)
    local f = GetMapInfo and GetMapInfo()
    if f and f ~= "" then return "Interface\\WorldMap\\" .. f .. "\\" .. f .. (n or 6) end
    return "Interface\\WorldMap\\DunMorogh\\DunMorogh" .. (n or 6)
end

-- ================================================================== pry: nails out of a crate lid
local function StartPry()
    local s = 400 / 512
    local cx, cy = W / 2, H / 2
    Box(cx, cy, 380, 180, 0.12, 0.08, 0.05, 1, "BACKGROUND")       -- the crate's dark inside
    local lid = Tex(stage, G .. "pry.tga", "ARTWORK")
    lid:SetTexCoord(0, 1, 0, 0.5)
    At(lid, cx, cy, 512 * s, 256 * s)
    local spots = { { 70, 43 }, { 442, 43 }, { 70, 217 }, { 442, 217 } }
    if Hard() then tinsert(spots, { 70, 130 }) tinsert(spots, { 442, 130 }) end
    local nails = {}
    for i, p in ipairs(spots) do
        local x, y = cx - 256 * s + p[1] * s, cy - 128 * s + p[2] * s
        local hole = Tex(stage, G .. "pry.tga", "BORDER")
        hole:SetTexCoord(64 / 512, 128 / 512, 320 / 512, 384 / 512)
        At(hole, x, y, 40)
        hole:Hide()
        local n = Tex(stage, G .. "pry.tga", "OVERLAY")
        n:SetTexCoord(0, 64 / 512, 256 / 512, 384 / 512)
        nails[i] = { x = x, y = y, t = n, hole = hole, out = 0 }
    end
    local bar = Tex(K.fx, G .. "pry.tga", "OVERLAY")
    bar:SetTexCoord(64 / 512, 1, 256 / 512, 320 / 512)
    local held, startY, lastCreak, left, open = nil, 0, 0, #nails, nil
    DnDGame_State = { nails = nails }
    local function Draw(n)
        -- seen from above: the nail climbs out toward you, its shank showing more and more
        local k = n.out
        n.t:ClearAllPoints()
        n.t:SetPoint("BOTTOM", stage, "TOPLEFT", n.x, -(n.y + 6))
        n.t:SetWidth(22 + 10 * k)
        n.t:SetHeight(14 + 46 * k)
        n.t:SetTexCoord(0, 64 / 512, (256 + 8) / 512, (256 + 8 + 20 + 100 * k) / 512)
    end
    for _, n in ipairs(nails) do Draw(n) end
    status:SetText("|cffc8b890Nails: " .. left .. "|r")
    stage:SetScript("OnMouseDown", function()
        if open or Cur().done then return end
        local mx, my = Cursor()
        for _, n in ipairs(nails) do
            if n.out < 1 and math.abs(mx - n.x) < 22 and math.abs(my - n.y) < 22 then held, startY = n, my end
        end
    end)
    stage:SetScript("OnMouseUp", function() held = nil end)
    Cur().tick = function(dt, now)
        local mx, my = Cursor()
        At(bar, mx - 220 * 0.55, my + 2, 448 * 0.55, 64 * 0.55)
        if open then
            open.t = open.t + dt
            local k = math.min(1, open.t / 0.6)
            At(lid, cx + 260 * k * k, cy + 30 * k, 512 * s, 256 * s)
            lid:SetAlpha(1 - k)
            return
        end
        if not held then return end
        local pull = math.max(0, my - startY) / 80
        if pull > held.out then
            held.out = math.min(1, pull)
            Draw(held)
            if now - lastCreak > 0.28 then lastCreak = now Sfx("game_creak", "igMainMenuOptionCheckBoxOn") end
        end
        if held.out >= 1 then
            held.t:Hide()
            held.hole:Show()
            Burst(4, held.x, held.y, 0, 140, { size = 14, color = { 0.7, 0.68, 0.65 } })
            Sfx("game_pop", "igMainMenuOptionCheckBoxOn")
            held = nil
            left = left - 1
            status:SetText("|cffc8b890Nails: " .. left .. "|r")
            if left == 0 then
                open = { t = 0 }
                Sfx("game_lid", "igQuestListComplete")
                bar:Hide()
                status:SetText("|cff80ff80The lid comes away.|r")
                After(0.4, function() Reveal(cx, cy) end)
                Finish(true, 2.2)
            end
        end
    end
end

-- ================================================================== pan: swirl the silt away
local function StartPan(sieve)
    local cx, cy = W / 2, H / 2 + 4
    local dish = Tex(stage, G .. "pan.tga", "BACKGROUND")
    Cell(dish, 2, 2, sieve and 1 or 0)
    At(dish, cx, cy, 250)
    local water
    if not sieve then
        water = Tex(stage, G .. "bits.tga", "BORDER")
        Cell(water, 4, 4, 14)
        water:SetVertexColor(0.35, 0.55, 0.8)
        water:SetAlpha(0.35)
        At(water, cx, cy, 240)
    end
    local icon = Tex(stage, ItemIcon(Cur().item), "BORDER")
    At(icon, cx, cy, 40)
    icon:SetAlpha(0.9)
    local blobs = {}
    for i = 1, (sieve and 14 or 16) do
        local b = Tex(stage, G .. "pan.tga", "ARTWORK")
        Cell(b, 2, 2, sieve and 3 or 2)
        local a, r = math.random() * 6.283, math.random() * (sieve and 45 or 55)
        blobs[i] = { t = b, a = a, r = r, size = math.random(80, 120), alpha = 1 }
    end
    local need = sieve and 14 or 4 * 6.283              -- shakes, or radians of swirl
    local done, progress, down = false, 0, false
    local lastA, lastX, dirX, lastSound, sx = nil, nil, 0, 0, 0
    DnDGame_State = { cx = cx, cy = cy, sieve = sieve }
    local function Draw()
        for _, b in ipairs(blobs) do
            At(b.t, cx + sx + math.cos(b.a) * b.r, cy + math.sin(b.a) * b.r * 0.8, b.size)
            b.t:SetAlpha(b.alpha)
        end
        At(dish, cx + sx, cy, 250)
        At(icon, cx + sx, cy, 40)
    end
    Draw()
    stage:SetScript("OnMouseDown", function() down = true lastA, lastX = nil, nil end)
    stage:SetScript("OnMouseUp", function() down = false end)
    local function Advance(amount, now)
        progress = progress + amount
        local k = math.min(1, progress / need)
        for i, b in ipairs(blobs) do
            local mine = math.max(0, math.min(1, k * 1.25 - (i - 1) / #blobs * 0.25))
            b.alpha = 1 - mine
            if not sieve then b.a, b.r = b.a + amount * 0.4, b.r + amount * 3 end
        end
        if now - lastSound > 0.4 then
            lastSound = now
            Sfx(sieve and "game_sift" or "game_slosh", "igQuestLogAbandonQuest")
        end
        if k >= 1 and not done then
            done = true
            for _, b in ipairs(blobs) do b.t:Hide() end
            status:SetText(sieve and "|cff80ff80The last of the sand falls through.|r" or "|cff80ff80The water runs clear.|r")
            Burst(10, cx, cy, 3, 90, { col = 1, add = true, size = 28, g = 0, up = 0, life = 1.0 })
            Sfx("game_secret", "igQuestListComplete")
            After(0.3, function() icon:Hide() Reveal(cx, cy) end)
            Finish(true, 2)
        end
    end
    Cur().tick = function(dt, now)
        if done then return end
        if sieve then sx = sx * math.max(0, 1 - dt * 6) end
        if down then
            local mx, my = Cursor()
            if sieve then
                if lastX then
                    local dx = mx - lastX
                    sx = math.max(-40, math.min(40, sx + dx * 0.6))
                    local d = dx > 3 and 1 or dx < -3 and -1 or 0
                    if d ~= 0 and d ~= dirX then
                        if dirX ~= 0 then
                            Advance(1, now)
                            Burst(4, cx + sx, cy + 60, 0, 60, { size = 10, color = { 0.85, 0.7, 0.45 }, up = -40, g = 500 })
                        end
                        dirX = d
                    end
                end
                lastX = mx
            else
                local r = math.sqrt((mx - cx) ^ 2 + (my - cy) ^ 2)
                local a = math.atan2(my - cy, mx - cx)
                if lastA and r > 25 and r < 130 then
                    local da = a - lastA
                    if da > math.pi then da = da - 6.283 elseif da < -math.pi then da = da + 6.283 end
                    if math.abs(da) < 1.2 then Advance(math.abs(da), now) end
                end
                lastA = a
            end
        end
        Draw()
    end
    status:SetText(sieve and "|cffc8b890Hold the button and shake it side to side.|r" or
        "|cffc8b890Hold the button and swirl the pan round.|r")
end

-- ================================================================== shards: piece the tablet together
local function StartShards()
    local size = 220
    local hx, hy = W - 130, H / 2                            -- where the tablet goes
    local ghost = Tex(stage, G .. "shards.tga", "BACKGROUND")
    Cell(ghost, 4, 2, 0)
    At(ghost, hx, hy, size)
    -- each piece's middle, relative to the cell's centre (the cuts fan out from (0.47, 0.53) - make_treat_sprites2.py)
    local mids = { 0.9, 2.05, 3.15, 4.35, 5.65 }
    local pieces = {}
    for i = 1, 5 do
        local t = Tex(Layer(i), G .. "shards.tga", "ARTWORK")
        Cell(t, 4, 2, i)
        local mx = (0.47 - 0.5) * size + math.cos(mids[i]) * size * 0.22
        local my = (0.53 - 0.5) * size + math.sin(mids[i]) * size * 0.22
        local dx, dy
        repeat
            dx, dy = math.random(-250, -90), math.random(-90, 90)
        until hx + mx + dx > 30 and hx + mx + dx < W - 30 and hy + my + dy > 30 and hy + my + dy < H - 30
        pieces[i] = { t = t, dx = dx, dy = dy, mx = mx, my = my, set = false, layer = i }
    end
    local function Draw(p) At(p.t, hx + p.dx, hy + p.dy, size) end
    for _, p in ipairs(pieces) do Draw(p) end
    local drag, ox, oy, left, top = nil, 0, 0, 5, 5
    DnDGame_State = { pieces = pieces, hx = hx, hy = hy }
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local x, y = Cursor()
        local best
        for _, p in ipairs(pieces) do
            if not p.set and math.abs(x - (hx + p.dx + p.mx)) < 36 and math.abs(y - (hy + p.dy + p.my)) < 36 then
                if not best or p.layer > best.layer then best = p end
            end
        end
        if best then
            drag, ox, oy = best, x - best.dx, y - best.dy
            top = top + 1
            best.layer = top
            best.t:SetParent(Layer(math.min(top, 20)))
        end
    end)
    stage:SetScript("OnMouseUp", function()
        if not drag then return end
        if math.abs(drag.dx) < 18 and math.abs(drag.dy) < 18 then
            drag.dx, drag.dy, drag.set = 0, 0, true
            Draw(drag)
            Sfx("game_stone", "igMainMenuOptionCheckBoxOn")
            Burst(5, hx + drag.mx, hy + drag.my, 0, 90, { size = 14 })
            left = left - 1
            if left == 0 then
                local whole = Tex(K.fx, G .. "shards.tga", "ARTWORK")
                Cell(whole, 4, 2, 6)
                At(whole, hx, hy, size)
                status:SetText("|cff80ff80The last piece fits.|r")
                Sfx("game_secret", "igQuestListComplete")
                After(0.5, function() Reveal(hx, hy) end)
                Finish(true, 2.4)
            end
        end
        drag = nil
    end)
    Cur().tick = function()
        if drag then
            local x, y = Cursor()
            drag.dx, drag.dy = x - ox, y - oy
            Draw(drag)
        end
    end
    status:SetText("|cffc8b890Drag the pieces into the outline.|r")
end

-- ================================================================== dial: a strongbox's combination
local function StartDial()
    local cx, cy, size = 150, H / 2 + 8, 210
    local face = Tex(stage, G .. "dialface.tga", "ARTWORK")
    At(face, cx, cy, size)
    local ring = Tex(stage, G .. "dial.tga", "OVERLAY")
    ring:SetTexCoord(0.5, 1, 0, 1)
    At(ring, cx, cy, size * 1.08)
    local n = Hard() and 4 or 3
    local combo = {}
    for i = 1, n do
        local v
        repeat v = math.random(0, 39) until v ~= combo[i - 1] and math.abs(v - (combo[i - 1] or 99)) > 4
        combo[i] = v
    end
    local pos, step, tries = math.random(0, 39), 1, 3
    local handle = Tex(stage, G .. "lock.tga", "ARTWORK")      -- the handle: the lock plate's brass, end on
    handle:SetTexCoord(0, 0.25, 0, 0.5)
    local hx, hy = 330, H / 2 + 8
    At(handle, hx, hy, 70, 140)
    Label(hx, hy + 88, "Pull", 16)
    local tumblers = {}
    for i = 1, n do
        local t = Tex(stage, G .. "bits.tga", "OVERLAY")
        Cell(t, 4, 4, 13)
        At(t, 270 + (i - 1) * 40 - (n - 3) * 20, 34, 30)
        t:SetVertexColor(0.4, 0.4, 0.45)
        tumblers[i] = t
    end
    local readout = Label(cx, cy, "", 22, 1, 0.95, 0.8)
    local wiggle = 0
    -- a real safe: right to the first number, left to the second, right to the third...; a gate only catches when
    -- you come to it turning the right way, and the notches beside it click too (hard: just like it - only the real
    -- one makes the dial shiver)
    local dir, lastDir = {}, 0
    for i = 1, n do dir[i] = (i % 2 == 1) and 1 or -1 end
    local way = Label(cx, cy + size / 2 + 16, "", 14, 0.9, 0.8, 0.55)
    local function Way() way:SetText(step <= n and (dir[step] > 0 and "turn right  >>" or "<<  turn left") or "") end
    DnDGame_State = { combo = combo, hx = hx, hy = hy, cx = cx, cy = cy, dir = dir }
    function DnDGame_State.pos() return pos end
    function DnDGame_State.step() return step end
    local function Status()
        status:SetText("|cff9a8a70tries: " .. Pips(tries) .. "|r")
    end
    local function Show()
        Rot(face, -pos / 40 * 6.283)
        readout:SetText(tostring(pos))
    end
    local function Turn(d)
        if Cur().done then return end
        pos = (pos + d) % 40
        lastDir = d
        Show()
        local off = math.abs(pos - (combo[step] or -99))
        off = math.min(off, 40 - off)
        if d == dir[step] and off == 0 then
            Sfx("game_tumbler", "igMainMenuOptionCheckBoxOn")
            wiggle = 1
        elseif d == dir[step] and off <= (Hard() and 2 or 1) then
            if Hard() then Sfx("game_tumbler", "igMainMenuOptionCheckBoxOn") else Sfx("game_pin", nil) end   -- a near miss
        else
            Sfx("game_dial", nil)
        end
    end
    local function Pull()
        if Cur().done then return end
        if pos == combo[step] and lastDir == dir[step] then
            tumblers[step]:SetVertexColor(1, 0.85, 0.4)
            Burst(4, 270 + (step - 1) * 40 - (n - 3) * 20, 34, 3, 60, { col = 1, add = true, size = 20, g = 0, up = 0 })
            Sfx("game_pin", "igMainMenuOptionCheckBoxOn")
            step = step + 1
            lastDir = 0                                  -- (the next number is dialled the other way)
            Way()
            if step > n then
                Sfx("game_unlock", "igQuestListComplete")
                Win("The door swings open.", hx - 60, hy)
            end
            return
        end
        tries = tries - 1
        Sfx("game_wrong", "igQuestFailed")
        Shake(0.8, 0.25)
        if Hard() then                                  -- the hard ones drop every tumbler on a wrong pull
            step = 1
            for _, t in ipairs(tumblers) do t:SetVertexColor(0.4, 0.4, 0.45) end
            Way()
        end
        Status()
        if tries <= 0 then Lose("The bolts hold. You won't get further with it.") end
    end
    DnDGame_State.Turn, DnDGame_State.Pull = Turn, Pull
    Way()
    stage:EnableMouseWheel(true)
    stage:SetScript("OnMouseWheel", function(_, delta) Turn(delta > 0 and 1 or -1) end)
    local dragA
    stage:SetScript("OnMouseDown", function()
        local mx, my = Cursor()
        if math.abs(mx - hx) < 40 and math.abs(my - hy) < 75 then Pull() return end
        if (mx - cx) ^ 2 + (my - cy) ^ 2 < (size / 2) ^ 2 then dragA = math.atan2(my - cy, mx - cx) end
    end)
    stage:SetScript("OnMouseUp", function() dragA = nil end)
    Cur().tick = function(dt)
        if wiggle > 0 then
            wiggle = math.max(0, wiggle - dt * 5)
            At(face, cx + math.sin(wiggle * 30) * 2 * wiggle, cy, size)
        end
        if dragA then                                    -- drag round the dial: a notch per 9 degrees
            local mx, my = Cursor()
            local a = math.atan2(my - cy, mx - cx)
            local da = a - dragA
            if da > math.pi then da = da - 6.283 elseif da < -math.pi then da = da + 6.283 end
            local steps = math.floor(math.abs(da) / (6.283 / 40))
            if steps > 0 then
                for _ = 1, steps do Turn(da > 0 and 1 or -1) end
                dragA = dragA + (da > 0 and 1 or -1) * steps * 6.283 / 40
            end
        end
    end
    Show()
    Status()
    hint:SetText("|cffc8b890" .. n .. " numbers, each dialled the other way from the last (wheel up turns right). A gate only "
        .. "catches turning the right way, and the notches beside it click too" .. (Hard() and " - just like it: the real one makes the dial shiver" or "")
        .. ". Pull on the gate.|r")
end

-- ================================================================== slide: the torn map
local function MapTexture()
    local f = GetMapInfo and GetMapInfo()
    if f and f ~= "" then return "Interface\\WorldMap\\" .. f .. "\\" .. f .. "6" end
    return "Interface\\WorldMap\\DunMorogh\\DunMorogh6"
end
local function StartSlide()
    local cs, ox, oy = 86, W / 2 - 129, 20
    local file = MapTexture()
    local ghost = Tex(stage, file, "BACKGROUND")
    TopLeftBox(ghost, ox, oy, cs * 3, cs * 3)
    ghost:SetAlpha(0.18)
    local grid, tiles = {}, {}
    for k = 1, 8 do
        local t = Tex(stage, file, "ARTWORK")
        local c, r = (k - 1) % 3, math.floor((k - 1) / 3)
        t:SetTexCoord(c / 3, (c + 1) / 3, r / 3, (r + 1) / 3)
        tiles[k] = { t = t, home = k }
        grid[k] = k
    end
    grid[9] = 0
    local empty = 9
    local function Neighbours(i)
        local out, c, r = {}, (i - 1) % 3, math.floor((i - 1) / 3)
        if c > 0 then tinsert(out, i - 1) end
        if c < 2 then tinsert(out, i + 1) end
        if r > 0 then tinsert(out, i - 3) end
        if r < 2 then tinsert(out, i + 3) end
        return out
    end
    local scramble, last = Hard() and 30 or 12, nil
    local trail = { 9 }                                   -- where the gap has been (the smoke test walks it back)
    for _ = 1, scramble do
        local opts = {}
        for _, j in ipairs(Neighbours(empty)) do if j ~= last then tinsert(opts, j) end end
        local j = opts[math.random(#opts)]
        grid[empty], grid[j] = grid[j], 0
        last, empty = empty, j
        tinsert(trail, j)
    end
    local moves = Hard() and 80 or 45
    local anim = {}
    local function Pos(i) return ox + ((i - 1) % 3) * cs + cs / 2, oy + math.floor((i - 1) / 3) * cs + cs / 2 end
    local function Place(k, i) local x, y = Pos(i) At(tiles[k].t, x, y, cs - 3) end
    for i = 1, 9 do if grid[i] > 0 then Place(grid[i], i) end end
    local function Solved() for i = 1, 8 do if grid[i] ~= i then return false end end return true end
    local function Status() status:SetText("|cff9a8a70moves left: |cffffd100" .. moves .. "|r|r") end
    DnDGame_State = { grid = grid, Pos = Pos, trail = trail }
    function DnDGame_State.empty() return empty end
    if Solved() then                                      -- (a scramble that walked home: one more step)
        local j = Neighbours(empty)[1]
        grid[empty], grid[j] = grid[j], 0
        Place(grid[empty], empty)
        empty = j
        tinsert(trail, j)
    end
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs), math.floor((my - oy) / cs)
        if c < 0 or c > 2 or r < 0 or r > 2 then return end
        local i = r * 3 + c + 1
        local adj = false
        for _, j in ipairs(Neighbours(empty)) do if j == i then adj = true end end
        if not adj then return end
        local k = grid[i]
        grid[empty], grid[i] = k, 0
        local fx, fy = Pos(i)
        local tx, ty = Pos(empty)
        anim[k] = { fx = fx, fy = fy, tx = tx, ty = ty, t = 0 }
        empty = i
        moves = moves - 1
        Sfx("game_slide", "igMainMenuOptionCheckBoxOn")
        Status()
        if Solved() then
            local last9 = Tex(stage, file, "ARTWORK")
            last9:SetTexCoord(2 / 3, 1, 2 / 3, 1)
            local x9, y9 = Pos(9)
            At(last9, x9, y9, cs - 3)
            ghost:SetAlpha(0)
            Win("The map is whole again.", W / 2, H / 2)
        elseif moves <= 0 then
            Lose("The old paper tears along the folds.")
        end
    end)
    Cur().tick = function(dt)
        for k, a in pairs(anim) do
            a.t = math.min(1, a.t + dt * 8)
            At(tiles[k].t, a.fx + (a.tx - a.fx) * a.t, a.fy + (a.ty - a.fy) * a.t, cs - 3)
            if a.t >= 1 then anim[k] = nil end
        end
    end
    hint:SetText("|cffc8b890Click a piece next to the gap to slide it. The faint picture underneath is the whole.|r")
end

-- ================================================================== pipes: run the water through
local N, E, S, Wd = 1, 2, 4, 8
local function RotMask(m, q)
    for _ = 1, q % 4 do m = (m * 2 % 16) + (m >= 8 and 1 or 0) end
    return m
end
local BASE = { [0] = E + Wd, [1] = N + E, [2] = Wd + N + E, [3] = E }      -- pipes.tga cells
local function StartPipes()
    local cols, rows = Hard() and 5 or 4, Hard() and 4 or 3
    local cs = Hard() and 56 or 64
    local ox, oy = (W - cols * cs) / 2, (H - rows * cs) / 2 + 6
    local r0, r1 = math.random(1, rows), math.random(1, rows)
    -- a random path from the spring (left of (1, r0)) to the basin (right of (cols, r1))
    local path, seen = nil, {}
    local function Key(c, r) return c * 10 + r end
    local function Walk(c, r, trail)
        if c == cols and r == r1 then return trail end
        local dirs = { { 1, 0 }, { 0, 1 }, { 0, -1 }, { -1, 0 } }
        for i = #dirs, 2, -1 do local j = math.random(i) dirs[i], dirs[j] = dirs[j], dirs[i] end
        for _, d in ipairs(dirs) do
            local nc, nr = c + d[1], r + d[2]
            if nc >= 1 and nc <= cols and nr >= 1 and nr <= rows and not seen[Key(nc, nr)] and #trail < cols * rows * 0.7 then
                seen[Key(nc, nr)] = true
                tinsert(trail, { nc, nr })
                local got = Walk(nc, nr, trail)
                if got then return got end
                tremove(trail)
                seen[Key(nc, nr)] = nil
            end
        end
    end
    seen[Key(1, r0)] = true
    path = Walk(1, r0, { { 1, r0 } })
    local cells = {}
    for c = 1, cols do cells[c] = {} end
    local function DirTo(a, b)
        if b[1] > a[1] then return E elseif b[1] < a[1] then return Wd elseif b[2] > a[2] then return S else return N end
    end
    local function Opp(d) return d == N and S or d == S and N or d == E and Wd or E end
    local need = 0
    for i, p in ipairs(path) do
        local into = i == 1 and Wd or Opp(DirTo(path[i - 1], p))
        local out = i == #path and E or DirTo(p, path[i + 1])
        local want = into + out
        local kind = (want == E + Wd or want == N + S) and 0 or 1
        local q0
        for q = 0, 3 do if RotMask(BASE[kind], q) == want then q0 = q end end
        local q = math.random(0, 3)
        need = need + ((q0 - q) % 4 > 0 and ((kind == 0 and (q0 - q) % 2) or (q0 - q) % 4) or 0)
        cells[p[1]][p[2]] = { kind = kind, q = q, onPath = true }
    end
    for c = 1, cols do
        for r = 1, rows do
            if not cells[c][r] then cells[c][r] = { kind = math.random(0, 2), q = math.random(0, 3) } end
        end
    end
    local clicks = need + (Hard() and 6 or 10)
    local function Pos(c, r) return ox + (c - 0.5) * cs, oy + (r - 0.5) * cs end
    for c = 1, cols do
        for r = 1, rows do
            local x, y = Pos(c, r)
            local t = Tex(stage, G .. "pipes.tga", "ARTWORK")
            At(t, x, y, cs)
            cells[c][r].t = t
        end
    end
    local spring = Tex(stage, G .. "pipes.tga", "ARTWORK")
    local sx, sy = Pos(0, r0)
    At(spring, sx, sy, cs)
    CellQ(spring, 4, 2, 7, 0)                              -- the spring: running, open to the east
    local basin = Tex(stage, G .. "pipes.tga", "ARTWORK")
    local bx, by = Pos(cols + 1, r1)
    At(basin, bx, by, cs)
    local won = false
    local function Flow()
        local wet, stack = {}, {}
        local c0 = cells[1][r0]
        local function Mask(cl) return RotMask(BASE[cl.kind], cl.q) end
        if (Mask(c0) % 16) >= 8 then stack = { { 1, r0 } } wet[Key(1, r0)] = true end
        local reached = false
        while #stack > 0 do
            local p = tremove(stack)
            local m = Mask(cells[p[1]][p[2]])
            for _, d in ipairs({ N, E, S, Wd }) do
                if math.floor(m / d) % 2 == 1 then
                    local nc = p[1] + (d == E and 1 or d == Wd and -1 or 0)
                    local nr = p[2] + (d == S and 1 or d == N and -1 or 0)
                    if nc == cols + 1 and nr == r1 then
                        reached = true
                    elseif nc >= 1 and nc <= cols and nr >= 1 and nr <= rows and not wet[Key(nc, nr)] then
                        local back = Opp(d)
                        if math.floor(Mask(cells[nc][nr]) / back) % 2 == 1 then
                            wet[Key(nc, nr)] = true
                            tinsert(stack, { nc, nr })
                        end
                    end
                end
            end
        end
        for c = 1, cols do
            for r = 1, rows do
                local cl = cells[c][r]
                CellQ(cl.t, 4, 2, cl.kind + (wet[Key(c, r)] and 4 or 0), cl.q)
            end
        end
        CellQ(basin, 4, 2, 3 + (reached and 4 or 0), 2)
        return reached
    end
    local function Status() status:SetText("|cff9a8a70turns left: |cffffd100" .. clicks .. "|r|r") end
    DnDGame_State = { cells = cells, path = path, Pos = Pos, cols = cols, rows = rows, BASE = BASE, RotMask = RotMask, r0 = r0, r1 = r1 }
    if Flow() then                                         -- (already joined up by chance: turn one path stone)
        cells[path[1][1]][path[1][2]].q = cells[path[1][1]][path[1][2]].q + 1
        Flow()
    end
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done or won then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs) + 1, math.floor((my - oy) / cs) + 1
        if c < 1 or c > cols or r < 1 or r > rows then return end
        local cl = cells[c][r]
        cl.q = (cl.q + 1) % 4
        clicks = clicks - 1
        Sfx("game_stone", "igMainMenuOptionCheckBoxOn")
        Status()
        if Flow() then
            won = true
            Sfx("game_flow", nil)
            Win("The water runs all the way through.", bx, by)
        elseif clicks <= 0 then
            Lose("A channel stone cracks under your hands.")
        end
    end)
    hint:SetText("|cffc8b890Click a stone to turn it. Join the spring (left) to the basin (right).|r")
end

-- ================================================================== wards: put the glyphs out
local function StartWards()
    local n = Hard() and 4 or 3
    local cs = Hard() and 62 or 76
    local ox, oy = (W - n * cs) / 2, (H - n * cs) / 2 + 6
    local lit, tiles = {}, {}
    for r = 1, n do
        for c = 1, n do
            local i = (r - 1) * n + c
            local x, y = ox + (c - 0.5) * cs, oy + (r - 0.5) * cs
            local glyph = (i - 1) % 5
            local d = Tex(stage, G .. "runes.tga", "ARTWORK")
            Cell(d, 4, 4, glyph)
            At(d, x, y, cs + 18)
            local l = Tex(stage, G .. "runes.tga", "OVERLAY")
            Cell(l, 4, 4, glyph + 5)
            At(l, x, y, cs + 18)
            tiles[i] = { x = x, y = y, lit = l, glyph = glyph }
            lit[i] = false
        end
    end
    local function Flip(i)
        local r, c = math.floor((i - 1) / n), (i - 1) % n
        for _, j in ipairs({ i, c > 0 and i - 1 or nil, c < n - 1 and i + 1 or nil, r > 0 and i - n or nil, r < n - 1 and i + n or nil }) do
            if j then lit[j] = not lit[j] end
        end
    end
    local presses = Hard() and 6 or 4
    local picked = {}
    while #picked < presses do
        local i = math.random(1, n * n)
        local dup = false
        for _, j in ipairs(picked) do if j == i then dup = true end end
        if not dup then tinsert(picked, i) Flip(i) end
    end
    local any = false
    for i = 1, n * n do if lit[i] then any = true end end
    if not any then Flip(1) tinsert(picked, 1) end
    local moves = #picked + (Hard() and 5 or 5)
    local function Draw()
        for i, t in ipairs(tiles) do t.lit:SetAlpha(lit[i] and 1 or 0) end
    end
    local function Status() status:SetText("|cff9a8a70touches left: |cffffd100" .. moves .. "|r|r") end
    DnDGame_State = { lit = lit, tiles = tiles, n = n, Flip = Flip, picked = picked }
    Draw()
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs), math.floor((my - oy) / cs)
        if c < 0 or c >= n or r < 0 or r >= n then return end
        local i = r * n + c + 1
        Flip(i)
        Draw()
        Chime(tiles[i].glyph + 1)
        moves = moves - 1
        Status()
        local left = 0
        for j = 1, n * n do if lit[j] then left = left + 1 end end
        if left == 0 then
            Sfx("game_secret", nil)
            Win("The seal goes dark and lets go.")
        elseif moves <= 0 then
            Lose("The glyphs flare and burn the seal shut.")
        end
    end)
    hint:SetText("|cffc8b890Touching a glyph flips it and the ones beside it. Put every glyph out.|r")
end

-- ================================================================== pairs: turn two, find the pairs
local PAIR_ITEMS = { 774, 818, 1210, 1206, 1705, 1529, 3864, 7909, 7910, 12361, 12799, 12364 }   -- stock gems
local function StartPairs()
    local cols, rows = 4, Hard() and 4 or 3
    local cs = Hard() and 62 or 72
    local ox, oy = (W - cols * cs) / 2, (H - rows * cs) / 2 + 6
    local kinds = {}
    local pool = {}
    for _, v in ipairs(PAIR_ITEMS) do tinsert(pool, v) end
    for i = #pool, 2, -1 do local j = math.random(i) pool[i], pool[j] = pool[j], pool[i] end
    for k = 1, cols * rows / 2 do tinsert(kinds, pool[k]) tinsert(kinds, pool[k]) end
    for i = #kinds, 2, -1 do local j = math.random(i) kinds[i], kinds[j] = kinds[j], kinds[i] end
    local tiles = {}
    for i = 1, cols * rows do
        local c, r = (i - 1) % cols, math.floor((i - 1) / cols)
        local x, y = ox + (c + 0.5) * cs, oy + (r + 0.5) * cs
        local back = Kit5(14, "ARTWORK")
        At(back, x, y, cs - 2)
        local face = Kit5(15, "ARTWORK")
        At(face, x, y, cs - 2)
        local icon = Tex(stage, GetItemIcon(kinds[i]) or "Interface\\Icons\\INV_Misc_QuestionMark", "OVERLAY")
        At(icon, x, y, cs - 30)
        tiles[i] = { x = x, y = y, back = back, face = face, icon = icon, kind = kinds[i], up = false, gone = false, w = cs - 2 }
    end
    local misses = Hard() and 10 or 8
    local open, busy, left = {}, false, cols * rows / 2
    local function Sides(t, up)
        t.back:SetAlpha(up and 0 or 1)
        t.face:SetAlpha(up and 1 or 0)
        t.icon:SetAlpha(up and 1 or 0)
    end
    local function Show(t, up)
        t.up = up
        local was = not up
        K.Tween(0.18, function(k)
            local q = math.abs(1 - 2 * k)                  -- 1 -> 0 (on edge) -> 1
            Sides(t, k < 0.5 and was or up)
            At(t.back, t.x, t.y, math.max(1, t.w * q), t.w)
            At(t.face, t.x, t.y, math.max(1, t.w * q), t.w)
            At(t.icon, t.x, t.y, math.max(1, (t.w - 28) * q), t.w - 28)
        end)
    end
    for _, t in ipairs(tiles) do t.up = false Sides(t, false) end
    local function Status() status:SetText("|cff9a8a70misses left: |cffffd100" .. misses .. "|r|r") end
    DnDGame_State = { tiles = tiles }
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done or busy then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs), math.floor((my - oy) / cs)
        if c < 0 or c >= cols or r < 0 or r >= rows then return end
        local t = tiles[r * cols + c + 1]
        if t.up or t.gone then return end
        Show(t, true)
        Sfx("game_flip", "igMainMenuOptionCheckBoxOn")
        tinsert(open, t)
        if #open < 2 then return end
        local a, b = open[1], open[2]
        open = {}
        if a.kind == b.kind then
            a.gone, b.gone = true, true
            Burst(4, a.x, a.y, 3, 60, { col = 1, add = true, size = 22, g = 0, up = 0 })
            Burst(4, b.x, b.y, 3, 60, { col = 1, add = true, size = 22, g = 0, up = 0 })
            Sfx("game_pin", nil)
            left = left - 1
            if left == 0 then Win("Every pair found.") end
            return
        end
        misses = misses - 1
        Status()
        busy = true
        After(0.8, function()
            Show(a, false)
            Show(b, false)
            busy = false
            if misses <= 0 then Lose("You've lost track of which is which.") end
        end)
        if misses <= 0 then busy = true end
    end)
    hint:SetText("|cffc8b890Turn two tiles at a time. A matching pair stays up.|r")
end

-- ================================================================== sticks: lift the beams off the heap
local function SegDist(px, py, ax, ay, bx, by)
    local dx, dy = bx - ax, by - ay
    local t = math.max(0, math.min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    local qx, qy = ax + dx * t, ay + dy * t
    return math.sqrt((px - qx) ^ 2 + (py - qy) ^ 2)
end
local function SegsCross(a, b)
    local function o(px, py, qx, qy, rx, ry) return (qx - px) * (ry - py) - (qy - py) * (rx - px) end
    local d1 = o(a.x1, a.y1, a.x2, a.y2, b.x1, b.y1)
    local d2 = o(a.x1, a.y1, a.x2, a.y2, b.x2, b.y2)
    local d3 = o(b.x1, b.y1, b.x2, b.y2, a.x1, a.y1)
    local d4 = o(b.x1, b.y1, b.x2, b.y2, a.x2, a.y2)
    if ((d1 > 0) ~= (d2 > 0)) and ((d3 > 0) ~= (d4 > 0)) then return true end
    return math.min(SegDist(b.x1, b.y1, a.x1, a.y1, a.x2, a.y2), SegDist(b.x2, b.y2, a.x1, a.y1, a.x2, a.y2),
        SegDist(a.x1, a.y1, b.x1, b.y1, b.x2, b.y2), SegDist(a.x2, a.y2, b.x1, b.y1, b.x2, b.y2)) < 12
end
local function StartSticks()
    local n = Hard() and 10 or 7
    local cx, cy, len = W / 2, H / 2 + 8, 150
    local icon = Tex(stage, ItemIcon(Cur().item), "BORDER")
    At(icon, cx, cy, 40)
    local beams = {}
    for i = 1, n do
        local a = math.random() * math.pi
        local mx, my = cx + math.random(-50, 50), cy + math.random(-40, 40)
        local dx, dy = math.cos(a) * len / 2, math.sin(a) * len / 2
        local t = Tex(Layer(i), G .. "beam.tga", "ARTWORK")
        At(t, mx, my, len * 128 / 118)
        Rot(t, a)
        local shade = 0.75 + math.random() * 0.25
        t:SetVertexColor(shade, shade * 0.95, shade * 0.9)
        beams[i] = { t = t, x1 = mx - dx, y1 = my - dy, x2 = mx + dx, y2 = my + dy, z = i, gone = false }
    end
    local tries = Hard() and 2 or 3
    local left = n
    local function Pinned(b)
        for _, o in ipairs(beams) do
            if not o.gone and o.z > b.z and SegsCross(b, o) then return true end
        end
        return false
    end
    local function Status() status:SetText("|cff9a8a70beams: " .. left .. "   tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = { beams = beams, Pinned = Pinned }
    Status()
    local flying = {}
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local best
        for _, b in ipairs(beams) do
            if not b.gone and SegDist(mx, my, b.x1, b.y1, b.x2, b.y2) < 10 and (not best or b.z > best.z) then best = b end
        end
        if not best then return end
        if Pinned(best) then
            tries = tries - 1
            Sfx("game_rubble", "igQuestFailed")
            Shake(1.2, 0.35)
            Burst(6, mx, my, 0, 120, { size = 14 })
            Status()
            if tries <= 0 then Lose("The heap shifts and settles over it for good.") end
            return
        end
        best.gone = true
        left = left - 1
        Sfx("game_beam", "igMainMenuOptionCheckBoxOn")
        tinsert(flying, { b = best, t = 0, x = (best.x1 + best.x2) / 2, y = (best.y1 + best.y2) / 2 })
        Status()
        if left == 0 then Win("The last beam comes away.", cx, cy) end
    end)
    Cur().tick = function(dt)
        for i = #flying, 1, -1 do
            local f = flying[i]
            f.t = f.t + dt
            local k = math.min(1, f.t / 0.4)
            At(f.b.t, f.x, f.y - 60 * k, len * 128 / 118 * (1 + 0.2 * k))
            f.b.t:SetAlpha(1 - k)
            if k >= 1 then f.b.t:Hide() tremove(flying, i) end
        end
    end
    hint:SetText("|cffc8b890Lift the beams one at a time - only one with nothing lying across it.|r")
end

-- ================================================================== wire: the steady hand
local function StartWire()
    local s = 400 / 512
    local plate = Tex(stage, G .. "lock.tga", "BACKGROUND")
    plate:SetTexCoord(0, 1, 0, 0.5)
    At(plate, W / 2, H / 2, 512 * s, 256 * s)
    plate:SetVertexColor(0.55, 0.5, 0.45)
    local segs = Hard() and 10 or 7
    local pts = {}
    for i = 0, segs do
        local x = 40 + i * (W - 80) / segs
        local y = (i == 0 or i == segs) and H / 2 or (H / 2 + math.random(-70, 70))
        pts[#pts + 1] = { x, y }
    end
    local half = Hard() and 9 or 13
    -- the groove: dots along the line, and how far along each dot is
    local dots, total = {}, 0
    for i = 1, #pts - 1 do
        local ax, ay, bx, by = pts[i][1], pts[i][2], pts[i + 1][1], pts[i + 1][2]
        local L = math.sqrt((bx - ax) ^ 2 + (by - ay) ^ 2)
        for d = 0, L, 6 do
            local k = d / L
            local t = Tex(stage, G .. "bits.tga", "ARTWORK")
            Cell(t, 4, 4, 14)
            t:SetVertexColor(0.05, 0.04, 0.03)
            At(t, ax + (bx - ax) * k, ay + (by - ay) * k, half * 2.6)
            tinsert(dots, { t = t, at = total + d })
        end
        total = total + L
    end
    local startR = Tex(stage, G .. "bits.tga", "OVERLAY")
    Cell(startR, 4, 4, 14)
    startR:SetVertexColor(0.4, 1, 0.5)
    At(startR, pts[1][1], pts[1][2], 40)
    local endR = Tex(stage, G .. "bits.tga", "OVERLAY")
    Cell(endR, 4, 4, 14)
    endR:SetVertexColor(1, 0.85, 0.3)
    At(endR, pts[#pts][1], pts[#pts][2], 40)
    local probe = Tex(K.fx, G .. "bits.tga", "OVERLAY")
    Cell(probe, 4, 4, 13)
    probe:SetBlendMode("ADD")
    probe:Hide()
    local tries = Hard() and 2 or 3
    local holding, best = false, 0
    local function Along(x, y)                             -- distance to the groove, and how far along it that is
        local bestD, bestAt, run = 1e9, 0, 0
        for i = 1, #pts - 1 do
            local ax, ay, bx, by = pts[i][1], pts[i][2], pts[i + 1][1], pts[i + 1][2]
            local dx, dy = bx - ax, by - ay
            local L2 = dx * dx + dy * dy
            local t = math.max(0, math.min(1, ((x - ax) * dx + (y - ay) * dy) / L2))
            local d = math.sqrt((x - ax - dx * t) ^ 2 + (y - ay - dy * t) ^ 2)
            if d < bestD then bestD, bestAt = d, run + t * math.sqrt(L2) end
            run = run + math.sqrt(L2)
        end
        return bestD, bestAt
    end
    local function Light()
        for _, d in ipairs(dots) do
            if d.at <= best then d.t:SetVertexColor(0.9, 0.7, 0.3) else d.t:SetVertexColor(0.05, 0.04, 0.03) end
        end
    end
    local function Status() status:SetText("|cff9a8a70tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = { pts = pts, half = half }
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        if (mx - pts[1][1]) ^ 2 + (my - pts[1][2]) ^ 2 < 18 ^ 2 then
            holding, best = true, 0
            probe:Show()
            Sfx("game_pin", nil)
        end
    end)
    stage:SetScript("OnMouseUp", function()
        if holding then holding = false best = 0 Light() probe:Hide() end
    end)
    Cur().tick = function()
        if not holding or Cur().done then return end
        local mx, my = Cursor()
        At(probe, mx, my, 26)
        local d, at = Along(mx, my)
        if d > half or at > best + 40 then                 -- off the groove (or jumped ahead across a bend)
            holding, best = false, 0
            probe:Hide()
            Light()
            tries = tries - 1
            Sfx("game_zap", "igQuestFailed")
            Shake(1, 0.3)
            Burst(8, mx, my, 3, 150, { col = 1, add = true, size = 18, color = { 1, 0.4, 0.2 } })
            Status()
            if tries <= 0 then Lose("The trap snaps shut on an empty hand.") end
            return
        end
        if at > best then best = at Light() end
        if best >= total - 8 then
            holding = false
            probe:Hide()
            Sfx("game_unlock", nil)
            Win("The catch gives with a soft click.", pts[#pts][1] - 40, H / 2)
        end
    end
    hint:SetText("|cffc8b890Press on the green end and draw the probe along the groove to the gold one. Don't touch the sides.|r")
end

-- ================================================================== pour: fill each vial to its mark
local function StartPour()
    local xs = { 110, 200, 290 }
    local top, bottom = 78, 230                            -- the inside of a vial on screen
    local colours = { { 0.3, 0.8, 0.4 }, { 0.8, 0.3, 0.6 }, { 0.3, 0.6, 1.0 } }
    local rate = Hard() and 0.42 or 0.3
    local tol = Hard() and 0.03 or 0.045
    local lag = 0.22                                       -- seconds of stream still in the air after you let go
    local vials = {}
    for i, x in ipairs(xs) do
        local liquid = Box(x, bottom, 40, 1, colours[i][1], colours[i][2], colours[i][3], 0.85, "BORDER")
        local surface = Box(x, bottom, 40, 3, math.min(1, colours[i][1] + 0.35), math.min(1, colours[i][2] + 0.35),
            math.min(1, colours[i][3] + 0.35), 0.9, "BORDER")
        local glass = Kit5(16, "ARTWORK")
        At(glass, x, 145, 192)
        local mark = math.random(30, 85) / 100
        local my = bottom - (bottom - top) * mark
        Box(x, my, 46, 3, 1, 0.85, 0.3, 1, "OVERLAY")
        Box(x, my, 40, (bottom - top) * tol * 2, 1, 0.85, 0.3, 0.18, "OVERLAY")
        vials[i] = { x = x, level = 0, mark = mark, liquid = liquid, surface = surface, pour = 0, set = false, col = colours[i] }
    end
    local tries = Hard() and 2 or 3
    local active, lastSound, left = nil, 0, 3
    local function Status() status:SetText("|cff9a8a70tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = { vials = vials, top = top, bottom = bottom, tol = tol, rate = rate, lag = lag }
    function DnDGame_State.active() return active end
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        for _, v in ipairs(vials) do
            if not v.set and math.abs(mx - v.x) < 30 and my > top - 30 and my < bottom + 20 then active = v end
        end
    end)
    stage:SetScript("OnMouseUp", function()
        if active then active.pour = lag end
        active = nil
    end)
    Cur().tick = function(dt, now)
        for _, v in ipairs(vials) do
            if not v.set then
                local flowing = v == active or v.pour > 0
                if flowing then
                    v.level = v.level + rate * dt
                    if v ~= active then v.pour = math.max(0, v.pour - dt) end
                    if now - lastSound > 0.45 then lastSound = now Sfx("game_pour", nil) end
                end
                TopLeftBox(v.liquid, v.x - 20, bottom - (bottom - top) * v.level, 40, (bottom - top) * v.level)
                TopLeftBox(v.surface, v.x - 20, bottom - (bottom - top) * v.level - 1, 40, v.level > 0 and 3 or 0.01)
                if v.level > v.mark + tol then
                    v.level, v.pour = 0, 0
                    if active == v then active = nil end
                    tries = tries - 1
                    Sfx("game_wrong", "igQuestFailed")
                    Burst(6, v.x, top, 3, 80, { col = 2, size = 20, color = v.col })
                    Status()
                    if tries <= 0 then Lose("Spoiled. There isn't enough left to try again.") return end
                elseif not flowing and v.level >= v.mark - tol then
                    v.set = true
                    left = left - 1
                    Sfx("game_pin", "igMainMenuOptionCheckBoxOn")
                    Burst(4, v.x, bottom - (bottom - top) * v.level, 3, 60, { col = 1, add = true, size = 20, g = 0, up = 0 })
                    if left == 0 then Win("All three to the mark. Something clicks inside.") return end
                end
            end
        end
    end
    hint:SetText("|cffc8b890Hold the button on a vial to pour. Stop at the gold mark - it runs on a moment after you let go.|r")
end

-- ================================================================== fish: reel it in
local function StartFish()
    -- the pond: pads and a lily, reeds at the margins, the rod in your hands at the bottom
    for _, p in ipairs({ { 52, 70, 64 }, { 300, 52, 54 }, { 92, 205, 58 }, { 334, 236, 70 } }) do
        local pad = Kit4(3, "BORDER")
        At(pad, p[1], p[2], p[3])
        pad:SetVertexColor(0.9, 0.95, 0.9)
    end
    At(Kit4(4, "ARTWORK"), 334, 230, 44)
    At(Kit4(5, "ARTWORK"), 24, H - 54, 110)
    At(Kit4(5, "ARTWORK"), W - 84, H - 50, 100)
    local tipX, tipY = W / 2 + 20, H - 95                  -- the rod's tip, where the line comes from
    At(Kit4(6, "OVERLAY"), tipX - 46, tipY + 46, 110)
    local glints = {}
    for i = 1, 4 do
        local g = Kit4(7, "BORDER")
        g:SetBlendMode("ADD")
        glints[i] = { t = g, x = math.random(40, W - 60), y = math.random(30, H - 120), ph = math.random() * 6 }
    end
    local shade = Kit4(2, "BORDER")                        -- the fish, a shadow under the water
    local ripple = Kit4(1, "ARTWORK")
    local float = Kit4(0, "OVERLAY")
    local line = {}
    for i = 1, 24 do line[i] = Box(0, 0, 2, 2, 0.85, 0.85, 0.8, 0.8, "ARTWORK") end
    local gx, gtop, gh = W - 26, 40, 220                   -- the tension gauge
    Box(gx, gtop + gh / 2, 18, gh + 4, 0.05, 0.05, 0.05, 1, "ARTWORK")
    local lo, hi = Hard() and 0.35 or 0.3, Hard() and 0.72 or 0.78
    Box(gx, gtop + gh * (1 - (lo + hi) / 2), 14, gh * (hi - lo), 0.2, 0.6, 0.25, 0.6, "ARTWORK")
    local fill = Box(gx, 0, 10, 1, 1, 0.85, 0.4, 1, "OVERLAY")
    local lines = Hard() and 2 or 3
    local dist, tension, reeling = 1, 0.4, false
    local burst, nextBurst, slack, lastTick = 0, 1.5, 0, 0
    local fishX = W / 2
    local function Status() status:SetText("|cff9a8a70lines: " .. Pips(lines, "/", "d0d0e0") .. "|r") end
    DnDGame_State = { lo = lo, hi = hi }
    function DnDGame_State.tension() return tension end
    function DnDGame_State.dist() return dist end
    Status()
    stage:SetScript("OnMouseDown", function() reeling = true end)
    stage:SetScript("OnMouseUp", function() reeling = false end)
    local over = false
    Cur().tick = function(dt, now)
        if over or Cur().done then return end
        if burst <= 0 then nextBurst = nextBurst - dt end
        if nextBurst <= 0 then                             -- it fights: a run that pulls hard for a moment
            burst = Hard() and 1.0 or 0.8
            nextBurst = math.random(20, 35) / 10
            Sfx("game_splash", nil)
            Burst(6, fishX, 50 + (1 - dist) * 170, 3, 90, { col = 0, size = 16, color = { 0.7, 0.85, 1 } })
        end
        local pull = burst > 0 and (Hard() and 0.6 or 0.45) or 0
        burst = math.max(0, burst - dt)
        if reeling then                                    -- reeling against a run: the tension soars
            tension = tension + (0.3 + pull) * dt
            dist = dist - (tension > hi and 0 or 0.14) * dt
            if now - lastTick > 0.15 then lastTick = now Sfx("game_reel", nil) end
        else                                               -- easing off: the line pays out on a run
            tension = tension - (0.35 - pull * 0.3) * dt
            dist = math.min(1, dist + (burst > 0 and 0.03 or 0) * dt)
        end
        tension = math.max(0, tension)
        slack = tension < lo * 0.5 and slack + dt or 0
        fishX = W / 2 + math.sin(now * 1.3) * 80 * dist
        local fy = 50 + (1 - dist) * 170
        local bob = burst > 0 and math.sin(now * 30) * 4 + 4 or math.sin(now * 6) * 2   -- (a run drags the float under)
        At(float, fishX, fy + bob, 44)
        local ring = (now * (burst > 0 and 2.5 or 0.8)) % 1
        At(ripple, fishX, fy + 12, 40 + ring * 50)
        ripple:SetAlpha((1 - ring) * 0.8)
        local swim = math.cos(now * 1.3)                    -- the shadow swims under the float, facing the way it goes
        if swim > 0 then shade:SetTexCoord(3 / 8, 2 / 8, 0, 1 / 8) else shade:SetTexCoord(2 / 8, 3 / 8, 0, 1 / 8) end
        At(shade, fishX + (swim > 0 and -18 or 18), fy + 22, 70 + (1 - dist) * 20)
        shade:SetAlpha(0.35 + (1 - dist) * 0.45)
        for _, g in ipairs(glints) do
            At(g.t, g.x + math.sin(now * 0.4 + g.ph) * 10, g.y, 40)
            g.t:SetAlpha(0.25 + 0.25 * math.sin(now * 1.7 + g.ph))
        end
        for i, b in ipairs(line) do                         -- the line: from the rod tip to the float
            local k = i / #line
            At(b, tipX + (fishX - tipX) * k, tipY + (fy - tipY) * k + math.sin(k * 3.14) * (1 - tension) * 20, 2, 2)
        end
        TopLeftBox(fill, gx - 5, gtop + gh * (1 - math.min(1, tension)), 10, gh * math.min(1, tension))
        if tension >= 1 or slack > 2.2 then
            local snapped = tension >= 1
            lines = lines - 1
            Sfx(snapped and "game_snap" or "game_splash", "igQuestFailed")
            Shake(1, 0.3)
            Status()
            tension, dist, slack, reeling = 0.4, 1, 0, false
            if lines <= 0 then
                over = true
                Lose(snapped and "The line parts. It's gone." or "It throws the hook and is gone.")
            else
                status:SetText((status:GetText() or "") .. "   |cffff8060It's off the hook!|r")
            end
            return
        end
        if dist <= 0 then
            over = true
            Burst(10, fishX, fy, 3, 100, { col = 1, add = true, size = 26, g = 0, up = 0 })
            Win("You haul it up out of the water.", fishX, fy - 20)
        end
    end
    hint:SetText("|cffc8b890Hold to reel, let go to ease off. Keep the tension in the green; it fights in bursts.|r")
end

-- ================================================================== cipher: wheels that turn their neighbours
local WORDS4 = { "IRON", "TIDE", "OATH", "STAR", "MOSS", "RUNE", "HELM", "WOLF", "SALT", "GOLD", "ROOT", "ASHE", "KEEL", "LAMP" }
local WORDS5 = { "STONE", "FLAME", "RAVEN", "CROWN", "SWORD", "EMBER", "FROST", "GRAIL", "ANVIL", "THORN", "CHALK", "SPEAR" }
local ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
local function StartCipher()
    local word = Hard() and WORDS5[math.random(#WORDS5)] or WORDS4[math.random(#WORDS4)]
    local n = #word
    local ring = 8
    local wheels = {}
    local cw = 70
    local ox = (W - n * cw) / 2
    for i = 1, n do
        local letters, used = { word:sub(i, i) }, { [word:sub(i, i)] = true }
        while #letters < ring do
            local k = math.random(1, 26)
            local ch = ABC:sub(k, k)
            if not used[ch] then used[ch] = true tinsert(letters, ch) end
        end
        for j = #letters, 2, -1 do local m = math.random(j) letters[j], letters[m] = letters[m], letters[j] end
        local want
        for j, ch in ipairs(letters) do if ch == word:sub(i, i) then want = j - 1 end end
        local x = ox + (i - 0.5) * cw
        local drum = Tex(stage, G .. "kit.tga", "ARTWORK")
        Cell(drum, 8, 8, 7)
        At(drum, x, H / 2 + 10, 130)
        wheels[i] = { x = x, letters = letters, want = want, pos = want,
            big = Label(x, H / 2 + 10, "", 30, 0.2, 0.12, 0.05),
            above = Label(x, H / 2 - 30, "", 16, 0.45, 0.32, 0.15),
            below = Label(x, H / 2 + 50, "", 16, 0.45, 0.32, 0.15) }
    end
    local function Linked(i)                               -- the wheels that turn when wheel i is turned
        if Hard() then return { i - 1, i, i + 1 } end
        return { i, i + 1 }
    end
    local function Turn(i, d)
        for _, j in ipairs(Linked(i)) do
            if wheels[j] then
                wheels[j].pos = (wheels[j].pos + d) % ring
                wheels[j].flash = 0.45                     -- (shows which wheels a turn moved)
            end
        end
    end
    -- the gearing, drawn between the wheels: easy drives the next wheel only (>>), hard both ways (<<>>) - players
    -- took a neighbour turning with it for a broken wheel
    for i = 1, n - 1 do
        Label(ox + i * cw, H / 2 + 10, Hard() and "<>" or ">", 18, 0.75, 0.55, 0.2)
    end
    local scramble = Hard() and 7 or 5
    for _ = 1, scramble do Turn(math.random(1, n), math.random(0, 1) == 0 and 1 or -1) end
    local function Solved() for _, w in ipairs(wheels) do if w.pos ~= w.want then return false end end return true end
    if Solved() then Turn(1, 1) end
    for _, w in ipairs(wheels) do w.flash = 0 end         -- (the scramble isn't a turn of yours: nothing flashes)
    local moves = scramble * 2 + 6
    local function Draw()
        for _, w in ipairs(wheels) do
            w.big:SetText(w.letters[w.pos + 1])
            w.above:SetText(w.letters[(w.pos - 1) % ring + 1])
            w.below:SetText(w.letters[(w.pos + 1) % ring + 1])
        end
    end
    local function Status()
        status:SetText("|cffc8b890The clasp is stamped: |cffffd100" .. word .. "|r   |cff9a8a70turns left: |cffffd100" .. moves .. "|r|r")
    end
    DnDGame_State = { wheels = wheels, Linked = Linked, ring = ring, cw = cw, ox = ox }
    Draw()
    Status()
    -- pointing at a wheel lights every wheel that will turn with it; a wheel that just turned flashes
    Cur().tick = function(dt)
        local mx, my = Cursor()
        local hover = (mx and my and my >= H / 2 - 60 and my <= H / 2 + 80) and math.floor((mx - ox) / cw) + 1 or nil
        local lit = {}
        if hover and hover >= 1 and hover <= n then for _, j in ipairs(Linked(hover)) do lit[j] = true end end
        for j, w in ipairs(wheels) do
            w.flash = math.max(0, (w.flash or 0) - dt)
            if w.flash > 0 then
                w.big:SetTextColor(1, 0.85, 0.3)
            elseif lit[j] then
                w.big:SetTextColor(0.7, 0.3, 0.05)
            else
                w.big:SetTextColor(0.2, 0.12, 0.05)
            end
        end
    end
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local i = math.floor((mx - ox) / cw) + 1
        if i < 1 or i > n or my < H / 2 - 60 or my > H / 2 + 80 then return end
        Turn(i, my < H / 2 + 10 and -1 or 1)
        Sfx("game_wheel", "igMainMenuOptionCheckBoxOn")
        moves = moves - 1
        Draw()
        Status()
        if Solved() then
            Sfx("game_unlock", nil)
            Win("The clasp springs open.")
        elseif moves <= 0 then
            Lose("The wheels jam fast.")
        end
    end)
    hint:SetText("|cffc8b890Click above or below a wheel's letter to turn it. The wheels are geared: " ..
        (Hard() and "turning one turns BOTH its neighbours too (<>)." or "turning one turns the wheel to its RIGHT too (>).") ..
        " Point at a wheel to see what moves with it. Start from one end.|r")
end

-- ================================================================== tracks: read the trail
-- A snowfield crossed by several trails, each print turned the way its beast was heading. Start at the marked print and
-- click the next one, step by step, to wherever it leads. Another beast of the same kind crossed the trail: the picture
-- won't tell them apart - its stride (and, easy, its size) and the way the prints point will.
local function StartTracks()
    local kinds = { 20, 21, 22, 23, 24, 25, 27 }                       -- (not the bird: a bird's trail is a few hops)
    local quarry = kinds[math.random(#kinds)]
    local steps = Hard() and 8 or 6
    local tries = Hard() and 2 or 3
    local stride = 40
    local twinStride = Hard() and 52 or 60                             -- the other beast of the same kind: longer legs
    local printSize, twinSize = 26, Hard() and 28 or 32
    local prints                                                       -- every print on the field
    local function Clear(x, y)
        if x < 22 or x > W - 22 or y < 22 or y > H - 22 then return false end
        for _, p in ipairs(prints) do if (p.x - x) ^ 2 + (p.y - y) ^ 2 < 20 * 20 then return false end end
        return true
    end
    -- a trail from (x, y) heading a, n prints a stride apart, weaving a little and steering off the edges
    -- (the quarry's trail must be whole; another's just loses the prints that fall off the field or crowd one already
    -- there - the snow's been walked on)
    local function Walk(x, y, a, n, len, kind, size, trail, wander)
        local out = {}
        for i = 1, n do
            local side = (i % 2 == 0) and 7 or -7                      -- left foot, right foot
            local px, py = x + math.cos(a + math.pi / 2) * side, y + math.sin(a + math.pi / 2) * side
            if Clear(px, py) then
                local p = { x = px, y = py, a = a, kind = kind, size = size, trail = trail, i = i }
                tinsert(prints, p)
                tinsert(out, p)
            elseif trail == "quarry" then
                return nil
            end
            local cx, cy = W / 2 - x, H / 2 - y                        -- (the middle of the field pulls a little)
            local toward = math.atan2(cy, cx) - a
            while toward > math.pi do toward = toward - 2 * math.pi end
            while toward < -math.pi do toward = toward + 2 * math.pi end
            a = a + (math.random() - 0.5) * wander + toward * 0.12
            x, y = x + math.cos(a) * len, y + math.sin(a) * len
        end
        return out
    end
    local quarryTrail
    for _ = 1, 200 do
        prints = {}
        local sx, sy = math.random(40, 90), math.random(70, H - 70)    -- in from the left
        quarryTrail = Walk(sx, sy, (math.random() - 0.5) * 0.8, steps, stride, quarry, printSize, "quarry", 0.9)
        local ok = quarryTrail ~= nil
        -- the twin crosses the quarry's trail near its middle, at a slant
        if ok then
            local mid = quarryTrail[math.floor(steps / 2) + 1]
            local a = mid.a + (math.random(2) == 1 and 1 or -1) * (math.pi / 2 + (math.random() - 0.5) * 0.9)
            local back = 3
            local tx, ty = mid.x - math.cos(a) * twinStride * back, mid.y - math.sin(a) * twinStride * back
            local twin = Walk(tx, ty, a, back * 2 + 1, twinStride, quarry, twinSize, "twin", 0.4)
            ok = #twin >= 4                                            -- (enough of it to be a trail, near the crossing)
        end
        -- the others: other beasts wandering across
        for _ = 1, (Hard() and 2 or 1) do
            if ok then
                local k
                repeat k = kinds[math.random(#kinds)] until k ~= quarry
                local fromTop = math.random(2) == 1
                local ox = math.random(110, W - 60)
                Walk(ox, fromTop and 30 or H - 30, fromTop and math.pi / 2 or -math.pi / 2, 6, 36, k, printSize, "other", 0.7)
            end
        end
        if ok then break end
    end
    -- draw them all (a print is turned to its heading: the toes point the way it went)
    local function Draw(p)
        local t = Kit4(p.kind, "ARTWORK")
        At(t, p.x, p.y, p.size)
        local a = p.a + math.pi / 2                                     -- (the sprite's toes point up)
        local cu, cv, hw = (p.kind % 8 + 0.5) / 8, (math.floor(p.kind / 8) + 0.5) / 8, 1 / 16
        local c, sn = math.cos(a), math.sin(a)
        local function P(px, py) return cu + (px * c + py * sn) * hw, cv + (-px * sn + py * c) * hw end
        local ulx, uly = P(-1, -1)
        local llx, lly = P(-1, 1)
        local urx, ury = P(1, -1)
        local lrx, lry = P(1, 1)
        t:SetTexCoord(ulx, uly, llx, lly, urx, ury, lrx, lry)
        local v = 0.8 + math.random() * 0.15
        t:SetVertexColor(v, v, v, 0.92)
        p.t = t
    end
    for _, p in ipairs(prints) do Draw(p) end
    local step = 1                                                      -- the last print you've followed
    local ring = Box(0, 0, 30, 30, 1, 0.85, 0.35, 0.35, "BORDER")
    local function Mark()
        local p = quarryTrail[step]
        ring:ClearAllPoints()
        At(ring, p.x, p.y, 30, 30)
        p.t:SetVertexColor(1, 0.85, 0.45, 1)
    end
    local function Status()
        status:SetText("|cff9a8a70print " .. step .. " of " .. steps .. "   tries: " .. Pips(tries) .. "|r")
    end
    DnDGame_State = { quarry = quarry }
    function DnDGame_State.next() return quarryTrail[step + 1] end
    function DnDGame_State.prints() return prints end
    function DnDGame_State.step() return step end
    Mark()
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local best, bd = nil, 18 * 18
        for _, p in ipairs(prints) do
            local d = (p.x - mx) ^ 2 + (p.y - my) ^ 2
            if d < bd then best, bd = p, d end
        end
        if not best or best == quarryTrail[step] or best.done then return end
        if best == quarryTrail[step + 1] then
            Sfx("game_step", "igMainMenuOptionCheckBoxOn")
            quarryTrail[step].t:SetVertexColor(0.55, 0.45, 0.3, 0.9)  -- (followed)
            quarryTrail[step].done = true
            step = step + 1
            if step >= steps then
                Mark()
                Win("The trail ends in a hollow under the snow - and there it is.", best.x, best.y)
                return
            end
            Mark()
            Status()
        else
            tries = tries - 1
            Sfx("game_wrong", "igQuestFailed")
            Shake(0.6, 0.2)
            best.t:SetVertexColor(1, 0.3, 0.2, 1)
            Status()
            if tries <= 0 then Lose("You've lost the trail.") end
        end
    end)
    hint:SetText("|cffc8b890Follow the trail from the marked print: click the next one each time. Another beast crossed it - "
        .. "mind the stride and the way the prints point.|r")
end

-- ================================================================== shells: watch the cup
local function StartShells()
    local n = Hard() and 4 or 3
    local swaps = Hard() and 11 or 7
    local speed = Hard() and 0.34 or 0.46
    local tries = 1                                       -- (two guesses at three cups was a coin toss after a miss)
    local y = H / 2 + 30
    local function X(slot) return W / 2 + (slot - (n + 1) / 2) * (Hard() and 86 or 110) end
    local cups = {}
    local prizeCup = math.random(1, n)                    -- the cup the find is under (it goes where the cup goes)
    local icon = Tex(stage, ItemIcon(Cur().item), "BORDER")
    At(icon, X(prizeCup), y + 20, 36)
    for i = 1, n do
        local t = Kit5(2, "ARTWORK", Layer(i))
        Cell(t, 8, 8, 24)
        cups[i] = { t = t, slot = i, x = X(i), y = y - 60, yo = 0 }
    end
    local phase, plan, applied, t0 = "show", {}, 0, GetTime()
    local function Plan()
        plan, applied = {}, 0
        for _ = 1, swaps do
            local a, b = math.random(1, n), math.random(1, n - 1)
            if b >= a then b = b + 1 end
            tinsert(plan, { a, b })
        end
    end
    local function Apply(sw)                               -- a swap done: the two cups trade places
        for _, c in ipairs(cups) do
            if c.slot == sw[1] then c.slot = sw[2] elseif c.slot == sw[2] then c.slot = sw[1] end
        end
    end
    local function Status() status:SetText("|cff9a8a70guesses: " .. Pips(tries) .. "|r") end
    DnDGame_State = { cups = cups, X = X }
    function DnDGame_State.phase() return phase end
    function DnDGame_State.prizeSlot() return cups[prizeCup].slot end
    Plan()
    Status()
    Cur().tick = function(dt, now)
        if phase == "show" then
            local k = math.min(1, (now - t0 - 1.0) / 0.4)
            if k > 0 then for _, c in ipairs(cups) do c.y = y - 60 * (1 - k) end end
            if k >= 1 then
                icon:Hide()
                phase, t0 = "shuffle", now
            end
        elseif phase == "shuffle" then
            local idx = math.floor((now - t0) / speed) + 1
            while applied < math.min(idx - 1, #plan) do
                applied = applied + 1
                Apply(plan[applied])
                if applied < #plan then Sfx("game_cup", nil) end
            end
            for _, c in ipairs(cups) do c.x, c.yo = X(c.slot), 0 end
            if idx > #plan then
                phase = "guess"
                status:SetText("|cffffd100Which one?|r   |cff9a8a70guesses: " .. Pips(tries) .. "|r")
            else
                local k = ((now - t0) % speed) / speed
                local sw = plan[idx]
                for _, c in ipairs(cups) do
                    if c.slot == sw[1] or c.slot == sw[2] then
                        local to = c.slot == sw[1] and sw[2] or sw[1]
                        c.x = X(c.slot) + (X(to) - X(c.slot)) * k
                        c.yo = math.sin(k * math.pi) * (c.slot == sw[1] and -18 or 18)
                    end
                end
            end
        end
        for _, c in ipairs(cups) do At(c.t, c.x, c.y + c.yo, 110) end
    end
    stage:SetScript("OnMouseDown", function()
        if phase ~= "guess" or Cur().done then return end
        local mx = Cursor()
        local pick
        for i, c in ipairs(cups) do if math.abs(mx - c.x) < 40 then pick = i end end
        if not pick then return end
        cups[pick].y = y - 70
        local pc = cups[prizeCup]
        if pick == prizeCup then
            At(icon, pc.x, y + 20, 36)
            icon:Show()
            phase = "done"
            Win("There it is.", pc.x, y + 20)
            return
        end
        tries = tries - 1
        Sfx("game_wrong", "igQuestFailed")
        Status()
        After(0.5, function() pc.y = y - 70 At(icon, pc.x, y + 20, 36) icon:Show() end)
        if tries <= 0 then
            phase = "done"
            Lose("Empty. The other one had it all along.", 2.4)
        else
            phase = "wait"
            After(1.6, function()                          -- once more: lower them and shuffle again
                icon:Hide()
                for _, q in ipairs(cups) do q.y = y end
                Plan()
                phase, t0 = "shuffle", GetTime()
            end)
        end
    end)
    hint:SetText("|cffc8b890Watch the cup with the find under it.|r")
end

-- ================================================================== forge: hold the heat
local function StartForge()
    local cx, cy = 180, H / 2 + 30
    local bowl = Tex(stage, G .. "kit.tga", "ARTWORK")
    Cell(bowl, 8, 8, 17)
    At(bowl, cx, cy + 10, 170)
    local lump = Tex(stage, G .. "kit.tga", "OVERLAY")
    Cell(lump, 8, 8, 5)
    At(lump, cx, cy - 4, 120)
    local glow = Tex(stage, G .. "bits.tga", "BORDER")
    Cell(glow, 4, 4, 14)
    glow:SetBlendMode("ADD")
    At(glow, cx, cy - 4, 220)
    local bx, by = 330, H / 2 + 20
    local bellows = Tex(stage, G .. "kit.tga", "ARTWORK")
    Cell(bellows, 8, 8, 16)
    At(bellows, bx, by, 120)
    Label(bx, by + 70, "Pump", 16)
    local gx, gtop, gh = 40, 30, 230
    Box(gx, gtop + gh / 2, 18, gh + 4, 0.05, 0.05, 0.05, 1, "ARTWORK")
    local lo, hi = Hard() and 0.6 or 0.55, Hard() and 0.72 or 0.75
    local burn = 0.92
    Box(gx, gtop + gh * (1 - (lo + hi) / 2), 14, gh * (hi - lo), 0.3, 0.8, 0.3, 0.5, "ARTWORK")
    Box(gx, gtop + gh * (1 - burn), 18, 2, 1, 0.2, 0.1, 1, "OVERLAY")
    local fill = Box(gx, 0, 10, 1, 1, 0.5, 0.15, 1, "OVERLAY")
    local pbarBack = Box(cx, 26, 160, 10, 0.05, 0.05, 0.05, 1, "ARTWORK")
    local pbar = Box(cx, 26, 1, 6, 1, 0.85, 0.4, 1, "OVERLAY")
    local need = Hard() and 6 or 5
    local heat, held, puff, tries = 0.3, 0, 0, Hard() and 2 or 3
    local function Status() status:SetText("|cff9a8a70tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = { lo = lo, hi = hi, bx = bx, by = by }
    function DnDGame_State.heat() return heat end
    Status()
    local over = false
    stage:SetScript("OnMouseDown", function()
        if over or Cur().done then return end
        local mx, my = Cursor()
        if math.abs(mx - bx) < 55 and math.abs(my - by) < 60 then
            puff = 0.15
            Sfx("game_bellows", nil)
            At(bellows, bx, by + 6, 112)
            Burst(4, cx, cy - 30, 3, 80, { col = 1, add = true, size = 12, color = { 1, 0.6, 0.2 }, up = 120, g = -60 })
        end
    end)
    stage:SetScript("OnMouseUp", function() At(bellows, bx, by, 120) end)
    Cur().tick = function(dt)
        if over or Cur().done then return end
        if puff > 0 then
            local d = math.min(puff, dt)
            puff = puff - d
            heat = heat + d / 0.15 * 0.11
        end
        heat = math.max(0, heat - (Hard() and 0.1 or 0.085) * dt)
        -- colour: dull iron -> red -> orange -> yellow-white
        local r = math.min(1, 0.35 + heat * 1.2)
        local g = math.max(0.2, math.min(1, (heat - 0.45) * 2))
        local b = math.max(0.2, math.min(1, (heat - 0.8) * 4))
        lump:SetVertexColor(r, g, b)
        glow:SetVertexColor(1, 0.45, 0.1)
        glow:SetAlpha(math.max(0, heat - 0.3))
        TopLeftBox(fill, gx - 5, gtop + gh * (1 - math.min(1, heat)), 10, gh * math.min(1, heat))
        if heat >= lo and heat <= hi then held = held + dt end
        TopLeftBox(pbar, cx - 78, 23, 156 * math.min(1, held / need), 6)
        if heat > burn then
            tries = tries - 1
            Sfx("game_hiss", "igQuestFailed")
            Shake(1, 0.3)
            Burst(10, cx, cy - 10, 0, 160, { size = 14, color = { 1, 0.4, 0.1 } })
            heat, held = 0.3, math.max(0, held - need * 0.4)
            Status()
            if tries <= 0 then over = true Lose("Too hot - it slumps and runs. Ruined.") end
            return
        end
        if held >= need then
            over = true
            Win("The seal softens and peels away.", cx, cy - 10)
        end
    end
    hint:SetText("|cffc8b890Click the bellows to pump. Hold the heat in the green until the bar fills; past the red line it ruins.|r")
end

-- ------------------------------------------------------------------ register them
DnD_RegisterGame("pry", StartPry, "Nailed Shut", "Press on a nail and drag down to lever it out.")
DnD_RegisterGame("pan", function() StartPan(false) end, "Panning", "")
DnD_RegisterGame("sift", function() StartPan(true) end, "Sifting", "")
DnD_RegisterGame("shards", StartShards, "In Pieces", "")
DnD_RegisterGame("dial", StartDial, "A Strongbox", "")
DnD_RegisterGame("slide", StartSlide, "A Torn Map", "")
DnD_RegisterGame("pipes", StartPipes, "The Channels", "")
DnD_RegisterGame("wards", StartWards, "A Warded Seal", "")
DnD_RegisterGame("pairs", StartPairs, "Turned Tiles", "")
DnD_RegisterGame("sticks", StartSticks, "A Fallen Heap", "")
DnD_RegisterGame("wire", StartWire, "A Trapped Catch", "")
DnD_RegisterGame("pour", StartPour, "Three Vials", "")
DnD_RegisterGame("fish", StartFish, "Something on the Line", "")
DnD_RegisterGame("cipher", StartCipher, "A Lettered Clasp", "")
DnD_RegisterGame("tracks", StartTracks, "The Trail", "")
DnD_RegisterGame("shells", StartShells, "Under Which Cup?", "")
DnD_RegisterGame("forge", StartForge, "The Seal", "")
