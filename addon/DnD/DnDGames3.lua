-- DnD treat minigames, the third set (the panel and kit are DnDGames.lua's; the helpers DnDGames2.lua's).
-- Payoffs (can't be lost):
--   knots    drag the pegs until no two ropes cross
--   mosaic   turn the tiles until the picture is whole
-- Puzzles (can be lost; level 1 is the hard one):
--   mirror   turn the mirrors so the sunbeam reaches the crystal
--   scales   match the idol's weight with the brass weights - in few weighings
--   drum     strike each drum as its ring closes on it
--   stack    drop the swinging stones into a cairn
--   maze     tilt the tray (the cursor) and roll the marble round the holes to the key
--   rats     catch the rat with the ring - not the others
--   dive     hold to swim down for it, let go to rise; mind your breath and the jellies
--   climb    grab the hold that flashed before your grip gives
--   smoke    hold the smoke on the bees as they get angry, until the hive settles
--   floor    cross the trapped floor: each safe stone tells how many traps touch it
--   dye      add drops to match the swatch's colour
--   crates   slide the crates aside until the chest can be pulled out
--   sneak    cross the room outside the lantern's sweep
--   sling    aim and time the throw to knock it down
--   stars    find the chart's constellation in the sky
-- DnDGame_State is what the offline smoke test (tools/smoke_treat_games3.py) reads to play each one.

local K = DnDGameKit
if not K or not K.Box then return end
local W, H, G = K.W, K.H, K.G
local stage, status, hint = K.stage, K.status, K.hint
local Tex, At, Cell, Burst, After, Shake, Sfx, Finish = K.Tex, K.At, K.Cell, K.Burst, K.After, K.Shake, K.Sfx, K.Finish
local Cursor, ItemIcon = K.CursorOnStage, K.ItemIcon
local Box, TopLeftBox, Label, Layer, Rot, CellQ, Pips = K.Box, K.TopLeftBox, K.Label, K.Layer, K.Rot, K.CellQ, K.Pips
local Reveal, Lose, Win, Hard = K.Reveal, K.Lose, K.Win, K.Hard
local function Cur() return K.Cur() end
local KIT3 = G .. "kit3.tga"
local function Kit(parent, k, layer)
    local t = Tex(parent or stage, KIT3, layer or "ARTWORK")
    Cell(t, 8, 8, k)
    return t
end
local function Kit4(parent, k, layer)                     -- a sprite from kit4.tga (8 x 8 cells)
    local t = Tex(parent or stage, G .. "kit4.tga", layer or "ARTWORK")
    Cell(t, 8, 8, k)
    return t
end
local function Kit5(parent, k, layer)                     -- a sprite from kit5.tga (8 x 8 cells)
    local t = Tex(parent or stage, G .. "kit5.tga", layer or "ARTWORK")
    Cell(t, 8, 8, k)
    return t
end
local function Kit5To(t, k) Cell(t, 8, 8, k) t:SetVertexColor(1, 1, 1) end   -- (an existing kit5 sprite changed)
local function Kit4Turn(t, k, a)
    local cu, cv, hw = (k % 8 + 0.5) / 8, (math.floor(k / 8) + 0.5) / 8, 0.7 / 16           -- (the circle inside the cell: no corner reaches a neighbour)
    local c, sn = math.cos(a), math.sin(a)
    local function P(px, py) return cu + (px * c + py * sn) * hw, cv + (-px * sn + py * c) * hw end
    local ulx, uly = P(-1, -1)
    local llx, lly = P(-1, 1)
    local urx, ury = P(1, -1)
    local lrx, lry = P(1, 1)
    t:SetTexCoord(ulx, uly, llx, lly, urx, ury, lrx, lry)
end
local function Dist(ax, ay, bx, by) return math.sqrt((ax - bx) ^ 2 + (ay - by) ^ 2) end
local function Shuffle(t) for i = #t, 2, -1 do local j = math.random(i) t[i], t[j] = t[j], t[i] end return t end
local function Tries(n) status:SetText("|cff9a8a70tries: " .. Pips(n) .. "|r") end

-- ================================================================== mirror: bend the sunbeam onto the crystal
local SLASH = { E = "N", N = "E", W = "S", S = "W" }       -- "/"
local BACK = { E = "S", S = "E", W = "N", N = "W" }        -- "\"
local STEP = { E = { 1, 0 }, W = { -1, 0 }, N = { 0, -1 }, S = { 0, 1 } }
local function StartMirror()
    local cols, rows = Hard() and 6 or 5, Hard() and 5 or 4
    local cs = Hard() and 46 or 54
    local ox, oy = (W - cols * cs) / 2, (H - rows * cs) / 2 + 6
    local grid, path, rs, rt
    for _ = 1, 60 do                                       -- a path east with at least two turns
        grid, path = {}, {}
        for c = 1, cols do grid[c] = {} end
        rs = math.random(1, rows)
        local c, r, d, turns = 1, rs, "E", 0
        while c <= cols do
            path[c * 10 + r] = true
            if d == "E" then
                local canN, canS = r > 1, r < rows
                if (canN or canS) and math.random() < 0.45 then
                    local nd = (canN and canS) and (math.random(2) == 1 and "N" or "S") or (canN and "N" or "S")
                    grid[c][r] = { m = nd == "N" and "/" or "\\", want = nd == "N" and "/" or "\\" }
                    d, turns = nd, turns + 1
                end
            else
                if (d == "N" and r == 1) or (d == "S" and r == rows) or math.random() < 0.5 then
                    grid[c][r] = { m = d == "N" and "/" or "\\", want = d == "N" and "/" or "\\" }
                    d, turns = "E", turns + 1
                end
            end
            c, r = c + STEP[d][1], r + STEP[d][2]
        end
        rt = r
        if turns >= 2 then break end
    end
    local decoys = Hard() and 5 or 3
    local guard = 0
    while decoys > 0 and guard < 200 do
        guard = guard + 1
        local c, r = math.random(1, cols), math.random(1, rows)
        if not path[c * 10 + r] and not grid[c][r] then
            local m = math.random(2) == 1 and "/" or "\\"
            grid[c][r] = { m = m }
            decoys = decoys - 1
        end
    end
    local wrong = 0
    local pathMirrors = {}
    for c = 1, cols do
        for r = 1, rows do
            local g = grid[c][r]
            if g then
                if math.random() < 0.5 then g.m = g.m == "/" and "\\" or "/" end
                if g.want then tinsert(pathMirrors, g) end
            end
        end
    end
    local function Wrong()
        local n = 0
        for _, g in ipairs(pathMirrors) do if g.m ~= g.want then n = n + 1 end end
        return n
    end
    if Wrong() < 2 then
        for i = 1, 2 do local g = pathMirrors[i] if g and g.m == g.want then g.m = g.m == "/" and "\\" or "/" end end
    end
    wrong = Wrong()
    local turnsLeft = wrong + (Hard() and 4 or 6)
    local function Pos(c, r) return ox + (c - 0.5) * cs, oy + (r - 0.5) * cs end
    for c = 1, cols do
        for r = 1, rows do
            local x, y = Pos(c, r)
            local floor = Kit5(stage, 13, "BACKGROUND")
            At(floor, x, y, cs)
            floor:SetVertexColor(0.8, 0.78, 0.74)
            local g = grid[c][r]
            if g then
                g.t = Kit5(stage, 12, "ARTWORK")
                At(g.t, x, y, cs - 2)
            end
        end
    end
    local sun = Kit(stage, 17, "ARTWORK")
    local sx, sy = Pos(0, rs)
    At(sun, sx + 8, sy, 34)
    sun:SetVertexColor(1, 0.9, 0.5)
    local crystal = Kit(stage, 17, "ARTWORK")
    local cx, cy = Pos(cols + 1, rt)
    At(crystal, cx - 8, cy, 40)
    crystal:SetVertexColor(0.6, 0.8, 1)
    local beams = {}
    local halos, cores = {}, {}                             -- the beam: a soft halo, the light, a white-hot core
    for i = 1, 40 do
        halos[i] = Box(0, 0, 1, 1, 1, 0.75, 0.3, 0.22, "OVERLAY") halos[i]:SetBlendMode("ADD") halos[i]:Hide()
        beams[i] = Box(0, 0, 1, 1, 1, 0.9, 0.4, 0.9, "OVERLAY") beams[i]:SetBlendMode("ADD") beams[i]:Hide()
        cores[i] = Box(0, 0, 1, 1, 1, 1, 0.9, 0.9, "OVERLAY") cores[i]:SetBlendMode("ADD") cores[i]:Hide()
    end
    local function Draw()
        for c = 1, cols do
            for r = 1, rows do
                local g = grid[c][r]
                if g then CellQ(g.t, 8, 8, 12, g.m == "/" and 0 or 1) end
            end
        end
        -- trace the beam
        local pts = { { ox, select(2, Pos(1, rs)) } }
        local c, r, d = 1, rs, "E"
        local reached = false
        for _ = 1, 80 do
            if c < 1 or c > cols or r < 1 or r > rows then
                reached = d == "E" and c == cols + 1 and r == rt
                local x, y = Pos(c, r)
                local px, py = x - STEP[d][1] * cs / 2, y - STEP[d][2] * cs / 2
                tinsert(pts, { px, py })
                break
            end
            local g = grid[c][r]
            if g then
                local x, y = Pos(c, r)
                tinsert(pts, { x, y })
                d = (g.m == "/" and SLASH or BACK)[d]
            end
            c, r = c + STEP[d][1], r + STEP[d][2]
        end
        for i, b in ipairs(beams) do
            local a, z = pts[i], pts[i + 1]
            if a and z then
                local x0, x1 = math.min(a[1], z[1]), math.max(a[1], z[1])
                local y0, y1 = math.min(a[2], z[2]), math.max(a[2], z[2])
                TopLeftBox(b, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4)
                TopLeftBox(halos[i], x0 - 6, y0 - 6, x1 - x0 + 12, y1 - y0 + 12)
                TopLeftBox(cores[i], x0 - 0.5, y0 - 0.5, x1 - x0 + 1, y1 - y0 + 1)
                b:Show() halos[i]:Show() cores[i]:Show()
            else
                b:Hide() halos[i]:Hide() cores[i]:Hide()
            end
        end
        return reached
    end
    local function Status() status:SetText("|cff9a8a70turns left: |cffffd100" .. turnsLeft .. "|r|r") end
    DnDGame_State = { grid = grid, Pos = Pos, cols = cols, rows = rows }
    Draw()
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs) + 1, math.floor((my - oy) / cs) + 1
        local g = grid[c] and grid[c][r]
        if not g then return end
        g.m = g.m == "/" and "\\" or "/"
        turnsLeft = turnsLeft - 1
        Sfx("game_stone", "igMainMenuOptionCheckBoxOn")
        Status()
        if Draw() then
            Burst(10, cx, cy, 3, 100, { col = 1, add = true, size = 26, g = 0, up = 0, color = { 0.7, 0.9, 1 } })
            Win("The crystal blazes with the sun.", cx - 30, cy)
        elseif turnsLeft <= 0 then
            Lose("The sun moves on, and the light with it.")
        end
    end)
    hint:SetText("|cffc8b890Click a mirror to turn it. Bend the sunbeam (left) onto the crystal (right).|r")
end

-- ================================================================== knots: untangle the ropes
local function SegCross(a, b, c, d)
    local function o(p, q, r) return (q[1] - p[1]) * (r[2] - p[2]) - (q[2] - p[2]) * (r[1] - p[1]) end
    if a == c or a == d or b == c or b == d then return false end
    local d1, d2, d3, d4 = o(a, b, c), o(a, b, d), o(c, d, a), o(c, d, b)
    return ((d1 > 0) ~= (d2 > 0)) and ((d3 > 0) ~= (d4 > 0))
end
local function StartKnots()
    local cols, rows = 4, 2
    local nodes, edges = {}, {}
    for r = 1, rows do
        for c = 1, cols do tinsert(nodes, { gx = c, gy = r }) end
    end
    local function Id(c, r) return (r - 1) * cols + c end
    for r = 1, rows do
        for c = 1, cols do
            if c < cols then tinsert(edges, { Id(c, r), Id(c + 1, r) }) end
            if r < rows then tinsert(edges, { Id(c, r), Id(c, r + 1) }) end
            if c < cols and r < rows then
                if math.random(2) == 1 then tinsert(edges, { Id(c, r), Id(c + 1, r + 1) })
                else tinsert(edges, { Id(c + 1, r), Id(c, r + 1) }) end
            end
        end
    end
    local function Crossings()
        local n = 0
        for i = 1, #edges do
            for j = i + 1, #edges do
                local a, b = nodes[edges[i][1]], nodes[edges[i][2]]
                local c, d = nodes[edges[j][1]], nodes[edges[j][2]]
                if SegCross(a.p, b.p, c.p, d.p) then n = n + 1 end
            end
        end
        return n
    end
    for _ = 1, 30 do
        local slots = {}
        for i = 1, #nodes do
            local a = (i - 1) / #nodes * 6.283
            tinsert(slots, { W / 2 + math.cos(a) * 120, H / 2 + 8 + math.sin(a) * 110 })
        end
        Shuffle(slots)
        for i, n in ipairs(nodes) do n.p = slots[i] end
        if Crossings() >= 3 then break end
    end
    local DOTS = 24
    for _, e in ipairs(edges) do
        e.dots = {}
        for k = 1, DOTS do e.dots[k] = Kit4(stage, 33, "ARTWORK") end
    end
    for _, n in ipairs(nodes) do n.t = Kit4(Layer(3), 32, "OVERLAY") end
    local drag
    local function Draw()
        local bad = {}
        for i = 1, #edges do
            for j = i + 1, #edges do
                local a, b = nodes[edges[i][1]], nodes[edges[i][2]]
                local c, d = nodes[edges[j][1]], nodes[edges[j][2]]
                if SegCross(a.p, b.p, c.p, d.p) then bad[i], bad[j] = true, true end
            end
        end
        for i, e in ipairs(edges) do
            local a, b = nodes[e[1]].p, nodes[e[2]].p
            for k, t in ipairs(e.dots) do
                local f = (k - 0.5) / DOTS
                At(t, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f, 11)
                if bad[i] then t:SetVertexColor(1, 0.4, 0.3) else t:SetVertexColor(1, 1, 1) end
            end
        end
        for _, n in ipairs(nodes) do At(n.t, n.p[1], n.p[2], n == drag and 40 or 34) end
    end
    DnDGame_State = { nodes = nodes, edges = edges, Crossings = Crossings }
    Draw()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        for _, n in ipairs(nodes) do if Dist(mx, my, n.p[1], n.p[2]) < 16 then drag = n end end
    end)
    stage:SetScript("OnMouseUp", function()
        if not drag then return end
        drag = nil
        Sfx("game_stone", nil)
        Draw()
        if Crossings() == 0 then
            status:SetText("|cff80ff80The last knot falls loose.|r")
            Sfx("game_secret", "igQuestListComplete")
            After(0.3, function() Reveal(W / 2, H / 2) end)
            Finish(true, 2)
        end
    end)
    Cur().tick = function()
        if drag then
            local mx, my = Cursor()
            drag.p = { math.max(14, math.min(W - 14, mx)), math.max(14, math.min(H - 14, my)) }
            Draw()
        end
    end
    status:SetText("|cffc8b890Drag the pegs until no two ropes cross (red ones cross).|r")
end

-- ================================================================== scales: match the idol's weight
local function StartScales()
    local set = Hard() and { 1, 2, 4, 8, 16 } or { 1, 2, 4, 8 }
    local top = Hard() and 31 or 15
    local idol = math.random(1, top)
    local weighings = 5
    local px, py, arm = W / 2, 70, 110
    local post = Kit5(stage, 23, "BORDER")
    At(post, px, py + 62, 140)
    local beam = {}
    for k = 1, 30 do beam[k] = Box(0, 0, 9, 7, 0.78, 0.6, 0.28, 1, "ARTWORK") end
    local left, right = Kit5(stage, 21), Kit5(stage, 21)
    local icon = Tex(stage, ItemIcon(Cur().item), "OVERLAY")
    local weights, onPan = {}, {}
    for i, v in ipairs(set) do
        local x = W / 2 + (i - (#set + 1) / 2) * 62
        local t = Kit5(stage, 22)
        weights[i] = { v = v, t = t, x = x, y = 262, on = false, label = Label(x, 270, tostring(v), 15, 0.2, 0.1, 0) }
        At(t, x, 262, 52)
    end
    local weighBtn = Kit5(stage, 30, "ARTWORK")
    At(weighBtn, px, 170, 104, 46)
    Label(px, 170, "Weigh", 16)
    local tilt, want = 0, 0
    local function Total() local s = 0 for _, w in ipairs(weights) do if w.on then s = s + w.v end end return s end
    local function Draw()
        local lx, ly = px - math.cos(tilt) * arm, py - math.sin(tilt) * arm
        local rx, ry = px + math.cos(tilt) * arm, py + math.sin(tilt) * arm
        for k, b in ipairs(beam) do
            local f = (k - 1) / (#beam - 1)
            At(b, lx + (rx - lx) * f, ly + (ry - ly) * f, 9, 7)
        end
        At(left, lx, ly + 40, 96)
        At(right, rx, ry + 40, 96)
        At(icon, lx, ly + 54, 30)
        local n = 0
        for _, w in ipairs(weights) do
            if w.on then
                n = n + 1
                At(w.t, rx - 30 + n * 12, ry + 52, 30)
                w.label:ClearAllPoints()
                w.label:SetPoint("CENTER", stage, "TOPLEFT", rx - 30 + n * 12, -(ry + 30))
            else
                At(w.t, w.x, w.y, 52)
                w.label:ClearAllPoints()
                w.label:SetPoint("CENTER", stage, "TOPLEFT", w.x, -(w.y + 8))
            end
        end
    end
    local function Status()
        status:SetText("|cff9a8a70on the pan: |cffffd100" .. Total() .. "|r   weighings left: |cffffd100" .. weighings .. "|r|r")
    end
    DnDGame_State = { idol = idol, weights = weights, px = px }
    function DnDGame_State.weighings() return weighings end
    Draw()
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        if math.abs(mx - px) < 45 and math.abs(my - 170) < 14 then
            weighings = weighings - 1
            local t = Total()
            Sfx("game_stone", nil)
            if t == idol then
                want = 0
                Win("The pans hang level. The plate beneath the idol stays still.")
                return
            end
            want = t > idol and 0.2 or -0.2
            status:SetText((t > idol and "|cffffd100The weights are heavier.|r" or "|cffffd100The idol is heavier.|r") ..
                "   |cff9a8a70weighings left: |cffffd100" .. weighings .. "|r|r")
            if weighings <= 0 then Lose("The plate sinks. Something below goes click - and seals.") end
            return
        end
        for _, w in ipairs(weights) do
            local wx, wy = w.x, w.y
            if w.on then wx, wy = nil, nil end
            if wx and math.abs(mx - wx) < 26 and math.abs(my - wy) < 30 then
                w.on = true
                Sfx("game_pin", nil)
                Draw()
                Status()
                return
            end
        end
        -- a weight on the pan comes off when you click the pan
        local rx, ry = px + math.cos(tilt) * arm, py + math.sin(tilt) * arm
        if math.abs(mx - rx) < 50 and math.abs(my - (ry + 45)) < 35 then
            for i = #weights, 1, -1 do if weights[i].on then weights[i].on = false break end end
            Sfx("game_pin", nil)
            Draw()
            Status()
        end
    end)
    Cur().tick = function(dt)
        if math.abs(tilt - want) > 0.001 then
            tilt = tilt + (want - tilt) * math.min(1, dt * 6)
            Draw()
        end
    end
    hint:SetText("|cffc8b890Put weights on the right pan (click the pan to take one off), then Weigh. Match the idol exactly.|r")
end

-- ================================================================== drum: strike as the ring closes
local function StartDrum()
    local drums = { { x = W / 2 - 95, y = 170 }, { x = W / 2 + 95, y = 170 } }
    for _, d in ipairs(drums) do
        d.t = Kit5(stage, 20)
        At(d.t, d.x, d.y, 136)
    end
    local n = Hard() and 14 or 10
    local window = Hard() and 0.11 or 0.16
    local lead = Hard() and 0.8 or 1.05
    local lives = Hard() and 2 or 3
    local t0 = GetTime() + 1.4
    local beats, at = {}, 0
    for i = 1, n do
        at = at + (Hard() and math.random(55, 85) or math.random(85, 125)) / 100
        beats[i] = { t = t0 + at, d = math.random(1, 2), done = false }
        beats[i].ring = Tex(K.fx, "Interface\\AddOns\\DnD\\ring.tga", "OVERLAY")
        beats[i].ring:SetVertexColor(1, 0.85, 0.4)
        beats[i].ring:Hide()
    end
    local left = n
    local function Status() status:SetText("|cff9a8a70beats left: " .. left .. "   misses: " .. Pips(lives, "o", "ff8060") .. "|r") end
    local function Miss(b)
        b.done = true
        b.ring:Hide()
        lives = lives - 1
        left = left - 1
        Sfx("game_wrong", "igQuestFailed")
        Shake(0.6, 0.2)
        Status()
        if lives <= 0 then Lose("You've lost the beat.") end
    end
    DnDGame_State = { beats = beats, drums = drums, window = window }
    Status()
    local finished = false
    stage:SetScript("OnMouseDown", function()
        if Cur().done or finished then return end
        local mx, my = Cursor()
        local di
        for i, d in ipairs(drums) do if Dist(mx, my, d.x, d.y) < 65 then di = i end end
        if not di then return end
        local now = GetTime()
        At(drums[di].t, drums[di].x, drums[di].y + 3, 124)
        After(0.08, function() At(drums[di].t, drums[di].x, drums[di].y, 130) end)
        local best
        for _, b in ipairs(beats) do
            if not b.done and b.d == di and (not best or math.abs(b.t - now) < math.abs(best.t - now)) then best = b end
        end
        if best and math.abs(best.t - now) <= window then
            best.done = true
            best.ring:Hide()
            left = left - 1
            Sfx("game_drum", "igMainMenuOptionCheckBoxOn")
            Burst(5, drums[di].x, drums[di].y, 3, 100, { col = 1, add = true, size = 22, g = 0, up = 0 })
            Status()
        elseif best and best.t - now < lead then
            Miss(best)
        else
            Sfx("game_drum", nil)
        end
        if left == 0 and lives > 0 and not Cur().done then
            finished = true
            Win("The last beat rolls away into the hills.")
        end
    end)
    Cur().tick = function(dt, now)
        if Cur().done or finished then return end
        for _, b in ipairs(beats) do
            if not b.done then
                local k = (b.t - now) / lead
                if k <= 1 and k > -1 then
                    b.ring:Show()
                    local d = drums[b.d]
                    At(b.ring, d.x, d.y, 110 * (1 + math.max(0, k) * 1.4))
                    b.ring:SetAlpha(math.min(1, 1.5 - k))
                end
                if now > b.t + window then Miss(b) if Cur().done then return end end
            end
        end
        if left == 0 and lives > 0 and not finished then
            finished = true
            Win("The last beat rolls away into the hills.")
        end
    end
    hint:SetText("|cffc8b890Click a drum the moment its ring closes on it.|r")
end

-- ================================================================== stack: build the cairn
local function StartStack()
    local need = Hard() and 7 or 5
    local tries = Hard() and 2 or 3
    local omega = Hard() and 3.1 or 2.1
    local sw, sh = 76, 26
    local ground = 284
    At(Kit4(stage, 43, "BORDER"), W / 2, ground + 6, 170)
    local placed = {}
    local swing = Kit5(Layer(5), 25 + math.random(0, 2))
    local rope = Box(W / 2, 20, 2, 40, 0.6, 0.5, 0.4, 1, "BORDER")
    local falling, t, view = nil, 0, 0
    local function Y(i) return ground - (i - 0.5) * sh + view end
    local function DrawStack()
        for i, p in ipairs(placed) do At(p.t, p.x, Y(i), sw * 128 / 104) end
    end
    local function NewStone(x)
        local s = Kit5(Layer(5), 25 + math.random(0, 2))
        local v = 0.7 + math.random() * 0.3
        s:SetVertexColor(v, v * 0.97, v * 0.92)
        return s
    end
    local function Status() status:SetText("|cff9a8a70stones: " .. #placed .. " of " .. need .. "   tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = { placed = placed, sw = sw }
    function DnDGame_State.swingX() return W / 2 + 120 * math.sin(t * omega) end
    function DnDGame_State.topX() return placed[#placed] and placed[#placed].x or W / 2 end
    function DnDGame_State.ready() return falling == nil end
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done or falling then return end
        local x = W / 2 + 120 * math.sin(t * omega)
        falling = { x = x, y = 50, vy = 0, t = NewStone(x) }
        swing:Hide()
        Sfx("game_beam", nil)
    end)
    Cur().tick = function(dt)
        if Cur().done then return end
        t = t + dt
        if not falling then
            swing:Show()
            local x = W / 2 + 120 * math.sin(t * omega)
            At(swing, x, 50, sw * 128 / 104)
            TopLeftBox(rope, x - 1, 0, 2, 40)
            return
        end
        local f = falling
        f.vy = f.vy + 900 * dt
        f.y = f.y + f.vy * dt
        local landY = Y(#placed + 1)
        if f.toppling then
            f.x = f.x + f.dir * 120 * dt
            At(f.t, f.x, f.y, sw * 128 / 104)
            f.t:SetAlpha(math.max(0, 1 - (f.y - landY) / 80))
            if f.y > landY + 80 then f.t:Hide() falling = nil end
            return
        end
        At(f.t, f.x, math.min(f.y, landY), sw * 128 / 104)
        if f.y >= landY then
            local below = placed[#placed]
            local dx = f.x - (below and below.x or W / 2)
            local limit = below and sw * 0.45 or 60
            if math.abs(dx) > limit then
                f.toppling, f.dir = true, dx > 0 and 1 or -1
                tries = tries - 1
                Sfx("game_rubble", "igQuestFailed")
                Shake(0.8, 0.25)
                Status()
                if tries <= 0 then Lose("The cairn tumbles, and the stones roll away down the slope.") end
                return
            end
            tinsert(placed, { x = f.x, t = f.t })
            do
                local st, sx, n = f.t, f.x, #placed
                Burst(6, sx, Y(n) + sh / 2, 0, 70, { size = 8, color = { 0.6, 0.56, 0.5 }, life = 0.5, up = 30 })
                K.Tween(0.25, function(k)
                    if placed[n] ~= nil and placed[n].t == st then
                        local q = math.sin(k * math.pi) * 0.12
                        At(st, sx, Y(n) + q * 8, sw * 128 / 104 * (1 + q), sw * 128 / 104 * (1 - q))
                    end
                end)
            end
            falling = nil
            Sfx("game_stone", nil)
            if #placed > 4 then view = (#placed - 4) * sh end
            DrawStack()
            Status()
            if #placed >= need then Win("The cairn stands. The spirits seem satisfied.", W / 2, 80) end
        end
    end
    hint:SetText("|cffc8b890Click to drop the swinging stone. Keep each one over the stone below it.|r")
end

-- ================================================================== maze: tilt the tray
local function StartMaze()
    local x0, y0, x1, y1 = 16, 24, W - 16, H - 10
    At(Kit4(stage, 44, "BACKGROUND"), (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0 + 28, y1 - y0 + 20)
    local sx, sy = 46, (y0 + y1) / 2
    local gx, gy = W - 46, math.random(60, H - 50)
    local holes = {}
    local nh = Hard() and 8 or 5
    local guard = 0
    while #holes < nh and guard < 400 do
        guard = guard + 1
        local hx, hy = math.random(90, W - 90), math.random(y0 + 24, y1 - 24)
        local ok = Dist(hx, hy, sx, sy) > 60 and Dist(hx, hy, gx, gy) > 50
        for _, h in ipairs(holes) do if Dist(hx, hy, h.x, h.y) < 70 then ok = false end end   -- (room to pass between)
        if ok then
            local t = Kit4(stage, 45, "BORDER")
            At(t, hx, hy, 44)
            tinsert(holes, { x = hx, y = hy })
        end
    end
    local key = Kit(stage, 16)
    At(key, gx, gy, 40)
    local ballShade = Kit4(Layer(3), 54, "ARTWORK")
    ballShade:SetAlpha(0.7)
    local ball = Kit(Layer(4), 1)
    local bx, by, vx, vy = sx, sy, 0, 0
    local tries = Hard() and 2 or 3
    local accel = Hard() and 330 or 250
    local wait = 0.6
    DnDGame_State = { holes = holes, gx = gx, gy = gy }
    function DnDGame_State.ball() return bx, by, vx, vy end
    Tries(tries)
    Cur().tick = function(dt)
        if Cur().done then return end
        if wait > 0 then wait = wait - dt At(ball, bx, by, 26) At(ballShade, bx + 4, by + 7, 30, 14) return end
        local mx, my = Cursor()
        local tx, ty = (mx - W / 2) / 150, (my - H / 2) / 150
        local l = math.sqrt(tx * tx + ty * ty)
        if l > 1 then tx, ty = tx / l, ty / l end
        vx, vy = (vx + tx * accel * dt) * (0.985 ^ (dt * 60)), (vy + ty * accel * dt) * (0.985 ^ (dt * 60))
        bx, by = bx + vx * dt, by + vy * dt
        if bx < x0 + 10 then bx, vx = x0 + 10, -vx * 0.4 elseif bx > x1 - 10 then bx, vx = x1 - 10, -vx * 0.4 end
        if by < y0 + 10 then by, vy = y0 + 10, -vy * 0.4 elseif by > y1 - 10 then by, vy = y1 - 10, -vy * 0.4 end
        At(ball, bx, by, 26)
        At(ballShade, bx + 4, by + 7, 30, 14)
        for _, h in ipairs(holes) do
            if Dist(bx, by, h.x, h.y) < 14 then
                tries = tries - 1
                Sfx("game_wrong", "igQuestFailed")
                Shake(0.6, 0.2)
                Tries(tries)
                if tries <= 0 then Lose("The marble drops out of sight with a hollow clatter.") return end
                bx, by, vx, vy, wait = sx, sy, 0, 0, 0.8
                return
            end
        end
        if Dist(bx, by, gx, gy) < 18 then
            Sfx("game_unlock", nil)
            Win("The marble drops into the key's socket.", gx - 30, gy)
        end
    end
    hint:SetText("|cffc8b890The tray tilts toward your cursor. Roll the marble to the key and keep it out of the holes.|r")
end

-- ================================================================== rats: the one with the ring
local function StartRats()
    local spots = { { 80, 110 }, { 200, 110 }, { 320, 110 }, { 80, 220 }, { 200, 220 }, { 320, 220 } }
    for _, s in ipairs(spots) do At(Kit4(stage, 16, "BORDER"), s[1], s[2] + 16, 96) end
    for _ = 1, 5 do At(Kit4(stage, 19, "BORDER"), math.random(30, W - 30), math.random(40, H - 40), 70) end   -- (old straw)
    local lives = Hard() and 2 or 3
    local life = Hard() and 0.8 or 1.15
    local every = Hard() and 0.5 or 0.72
    local rats, nextAt, sinceRing = {}, GetTime() + 0.8, 0
    local function Status() status:SetText("|cff9a8a70chances: " .. Pips(lives) .. "|r") end
    DnDGame_State = {}
    function DnDGame_State.rats() return rats end
    Status()
    local function Lost(text)
        lives = lives - 1
        Sfx("game_wrong", "igQuestFailed")
        Shake(0.5, 0.2)
        Status()
        if lives <= 0 then Lose(text) end
    end
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        for i, r in ipairs(rats) do
            if Dist(mx, my, r.x, r.y) < 34 then
                r.t:Hide()
                if r.glint then r.glint:Hide() r.band:Hide() end
                tremove(rats, i)
                if r.ring then
                    Sfx("game_squeak", nil)
                    Win("Got it - and the ring with it.", r.x, r.y)
                else
                    Sfx("game_squeak", nil)
                    Lost("Too many wrong rats - the one you want has gone to ground.")
                end
                return
            end
        end
    end)
    Cur().tick = function(dt, now)
        if Cur().done then return end
        if now >= nextAt then
            nextAt = now + every
            local free = {}
            for i, s in ipairs(spots) do
                local used = false
                for _, r in ipairs(rats) do if r.spot == i then used = true end end
                if not used then tinsert(free, i) end
            end
            if #free > 0 then
                local i = free[math.random(#free)]
                sinceRing = sinceRing + 1
                local ring = sinceRing >= 5 or math.random() < 0.25
                if ring then sinceRing = 0 end
                local t = Kit4(Layer(4), 17)
                local r = { spot = i, x = spots[i][1], y = spots[i][2], t = t, born = now, ring = ring, face = 1 }
                if math.random(2) == 1 then t:SetTexCoord(2 / 8, 1 / 8, 2 / 8, 3 / 8) r.face = -1 end    -- (facing left)
                if ring then                                -- the ring, in its teeth, catching the light
                    r.band = Kit4(Layer(5), 18)
                    r.glint = Tex(K.fx, G .. "bits.tga", "OVERLAY")
                    Cell(r.glint, 4, 4, 13)
                    r.glint:SetBlendMode("ADD")
                    r.glint:SetVertexColor(1, 0.85, 0.3)
                end
                tinsert(rats, r)
                Burst(5, r.x, r.y + 18, 0, 60, { size = 8, color = { 0.42, 0.3, 0.18 }, life = 0.45 })
            end
        end
        for i = #rats, 1, -1 do
            local r = rats[i]
            local age = now - r.born
            local k = math.min(1, age / 0.15, (life - age) / 0.15)
            local ry = r.y + (1 - K.EaseBack(math.min(1, age / 0.24))) * 24 + (1 - math.min(1, (life - age) / 0.15)) * 20
            At(r.t, r.x, ry, 84)
            r.t:SetAlpha(math.max(0, k))
            if r.glint then
                local bx = r.x + r.face * 36
                At(r.band, bx, ry + 6, 24)
                r.band:SetAlpha(math.max(0, k))
                At(r.glint, bx + 4, ry, 22 + 6 * math.sin(now * 12))
            end
            if age >= life then
                r.t:Hide()
                if r.glint then r.glint:Hide() r.band:Hide() end
                tremove(rats, i)
                if r.ring then Lost("It slipped away with the ring - for good, this time.") if Cur().done then return end end
            end
        end
    end
    hint:SetText("|cffc8b890Click the rat with the glint of gold - and only that one.|r")
end

-- ================================================================== mosaic: turn the tiles
local function StartMosaic()
    local file = K.MapTexture(7)
    local n, cs = 3, 86
    local ox, oy = W / 2 - n * cs / 2, 20
    local tiles = {}
    local turned = 0
    for k = 0, n * n - 1 do
        local q = math.random(0, 3)
        tiles[k + 1] = { q = q, t = Tex(stage, file, "ARTWORK") }
        if q ~= 0 then turned = turned + 1 end
    end
    if turned < 5 then for k = 1, 5 do tiles[k].q = math.random(1, 3) end end
    local function Draw()
        for k, tile in ipairs(tiles) do
            local c, r = (k - 1) % n, math.floor((k - 1) / n)
            At(tile.t, ox + (c + 0.5) * cs, oy + (r + 0.5) * cs, cs - 2)
            CellQ(tile.t, n, n, k - 1, tile.q)
        end
    end
    DnDGame_State = { tiles = tiles, n = n, cs = cs, ox = ox, oy = oy }
    Draw()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs), math.floor((my - oy) / cs)
        if c < 0 or c >= n or r < 0 or r >= n then return end
        local tile = tiles[r * n + c + 1]
        tile.q = (tile.q + 1) % 4
        Sfx("game_stone", nil)
        Draw()
        for _, x in ipairs(tiles) do if x.q ~= 0 then return end end
        status:SetText("|cff80ff80The picture is whole.|r")
        Sfx("game_secret", "igQuestListComplete")
        After(0.4, function() Reveal(W / 2, H / 2) end)
        Finish(true, 2.2)
    end)
    status:SetText("|cffc8b890Click a tile to turn it until the picture is whole.|r")
end

-- ================================================================== dive: down and back on one breath
local function StartDive()
    for _, w in ipairs({ { 30, 96 }, { 120, 70 }, { 250, 84 }, { 372, 100 } }) do At(Kit4(stage, 37, "BORDER"), w[1], H - 60, w[2]) end
    At(Kit4(stage, 38, "BORDER"), 70, H - 40, 80)
    At(Kit4(stage, 38, "BORDER"), 320, H - 36, 70)
    for k = 0, 3 do At(Kit4(stage, 39, "BORDER"), 50 + k * 100, H - 24, 101, 80) end     -- the sandy bottom
    local surface = 42
    local fx, fy = math.random(70, W - 70), H - 26
    local find = Tex(stage, ItemIcon(Cur().item), "ARTWORK")
    At(find, fx, fy, 30)
    local me = Kit4(Layer(4), 34, "OVERLAY")
    local facing = 1
    local bubbles, nextBubble = {}, 0
    for k = 1, 8 do bubbles[k] = { t = Kit4(Layer(4), 35, "ARTWORK") } bubbles[k].t:Hide() end
    local jellies = {}
    for i = 1, (Hard() and 5 or 3) do
        local t = Kit4(stage, 36, "ARTWORK")
        tinsert(jellies, { t = t, x = math.random(30, W - 30), y = 90 + (i - 1) * (150 / (Hard() and 5 or 3)) + math.random(0, 20),
            v = (math.random(2) == 1 and 1 or -1) * math.random(30, 60), cool = 0 })
    end
    local gaugeBack = Box(70, 14, 110, 10, 0.05, 0.05, 0.05, 1, "ARTWORK")
    local gauge = Box(70, 14, 106, 6, 0.5, 0.85, 1, 1, "OVERLAY")
    local x, y, down, breath, carrying = W / 2, surface, false, 1, false
    local drain = 1 / (Hard() and 7 or 9.5)
    local tries = Hard() and 2 or 3
    DnDGame_State = { fx = fx, fy = fy, surface = surface }
    function DnDGame_State.me() return x, y, carrying, breath end
    function DnDGame_State.jellies() return jellies end
    Tries(tries)
    stage:SetScript("OnMouseDown", function() down = true end)
    stage:SetScript("OnMouseUp", function() down = false end)
    Cur().tick = function(dt, now)
        if Cur().done then return end
        local mx = Cursor()
        x = x + math.max(-80 * dt, math.min(80 * dt, mx - x))
        y = math.max(surface, math.min(H - 24, y + (down and 95 or -75) * dt))
        if y > surface + 4 then breath = breath - drain * dt else breath = math.min(1, breath + 0.6 * dt) end
        if mx - x > 3 then facing = 1 elseif mx - x < -3 then facing = -1 end
        if facing > 0 then me:SetTexCoord(2 / 8, 3 / 8, 4 / 8, 5 / 8) else me:SetTexCoord(3 / 8, 2 / 8, 4 / 8, 5 / 8) end
        local tilt = down and 5 or -4                       -- (head down going down)
        At(me, x, y + tilt, 62)
        if y > surface + 6 and now >= nextBubble then        -- breath, escaping
            nextBubble = now + 0.25 + math.random() * 0.35
            for _, b in ipairs(bubbles) do
                if not b.t:IsShown() then
                    b.x, b.y, b.s = x + facing * 12, y - 8, math.random(6, 11)
                    b.t:Show()
                    break
                end
            end
        end
        for _, b in ipairs(bubbles) do
            if b.t:IsShown() then
                b.y = b.y - 45 * dt
                b.x = b.x + math.sin(now * 5 + b.s) * 12 * dt
                At(b.t, b.x, b.y, b.s)
                if b.y < surface - 6 then b.t:Hide() end
            end
        end
        for _, j in ipairs(jellies) do
            j.x = j.x + j.v * dt
            if j.x < 20 or j.x > W - 20 then j.v = -j.v end
            local jy = j.y + math.sin(now * 2 + j.x * 0.02) * 8
            At(j.t, j.x, jy, 52 + math.sin(now * 3 + j.x * 0.05) * 3)
            j.cool = math.max(0, j.cool - dt)
            if j.cool == 0 and Dist(x, y, j.x, jy) < 20 then
                j.cool = 1
                breath = breath - 0.25
                y = math.max(surface, y - 20)
                Sfx("game_zap", nil)
                Shake(0.4, 0.15)
            end
        end
        if not carrying and Dist(x, y, fx, fy) < 22 then
            carrying = true
            Sfx("game_pin", nil)
        end
        if carrying then At(find, x, y + 14, 30) end
        TopLeftBox(gauge, 17, 11, 106 * math.max(0, breath), 6)
        if breath <= 0 then
            tries = tries - 1
            Sfx("game_splash", "igQuestFailed")
            Tries(tries)
            if tries <= 0 then Lose("You come up gasping, empty-handed, and can't face going down again.") return end
            x, y, breath, carrying = W / 2, surface, 1, false
            At(find, fx, fy, 30)
            return
        end
        if carrying and y <= surface + 2 then
            Sfx("game_splash", nil)
            Win("You break the surface with it in your hand.", x, surface + 30)
        end
    end
    hint:SetText("|cffc8b890Hold the button to swim down, let go to rise; you follow the cursor. Fetch it before your breath runs out.|r")
end

-- ================================================================== climb: the right hold
local function StartClimb()
    for y = 32, H - 20, 56 do At(Kit4(stage, 13, "BORDER"), 22, y, 60) end           -- a fixed rope down the left
    At(Kit4(stage, 12, "BORDER"), 32, 10, 40)
    for _, p in ipairs({ { 120, 210 }, { 300, 160 }, { 210, 270 } }) do                -- old pitons left in the rock
        local t = Kit4(stage, 12, "BORDER")
        At(t, p[1], p[2], 34)
        t:SetAlpha(0.8)
    end
    local puff = Kit4(K.fx, 14, "OVERLAY")                  -- chalk shaken off as you grab
    puff:Hide()
    local puffAt, puffX, puffY = -9, 0, 0
    local need = Hard() and 10 or 7
    local choices = Hard() and 4 or 3
    local flash = Hard() and 0.5 or 0.75
    local drain = Hard() and 0.17 or 0.11
    local tries = Hard() and 2 or 3
    local gaugeBack = Box(W - 24, H / 2, 14, 200, 0.05, 0.05, 0.05, 1, "ARTWORK")
    local gauge = Box(W - 24, H / 2, 10, 196, 0.9, 0.7, 0.3, 1, "OVERLAY")
    local me = Kit4(Layer(4), 11, "OVERLAY")                -- your hand, chalked, on the last hold
    local holds, target, shownAt = {}, 1, 0
    local step, grip, mx0, my0 = 0, 1, W / 2, 250
    local function Offer()
        for _, h in ipairs(holds) do h.t:Hide() if h.glow then h.glow:Hide() end end
        holds = {}
        for i = 1, choices do
            local t = Kit4(stage, 8 + math.random(0, 2))
            local x = 60 + (i - 0.5) * (W - 120) / choices + math.random(-14, 14)
            local y = 90 + math.random(-20, 20)
            At(t, x, y, 76)
            holds[i] = { t = t, x = x, y = y }
        end
        target = math.random(1, choices)
        local g = Tex(K.fx, G .. "bits.tga", "OVERLAY")
        Cell(g, 4, 4, 14)
        g:SetBlendMode("ADD")
        g:SetVertexColor(1, 0.9, 0.4)
        At(g, holds[target].x, holds[target].y, 70)
        holds[target].glow = g
        shownAt = GetTime()
    end
    local function Status() status:SetText("|cff9a8a70holds: " .. step .. " of " .. need .. "   tries: " .. Pips(tries) .. "|r") end
    DnDGame_State = {}
    function DnDGame_State.holds() return holds, target end
    Offer()
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local x, y = Cursor()
        for i, h in ipairs(holds) do
            if Dist(x, y, h.x, h.y) < 26 then
                if i == target then
                    step = step + 1
                    grip = math.min(1, grip + 0.35)
                    mx0, my0 = h.x, h.y
                    puffAt, puffX, puffY = GetTime(), h.x, h.y
                    Sfx("game_step", nil)
                    Status()
                    if step >= need then
                        for _, q in ipairs(holds) do q.t:Hide() end
                        Win("You haul yourself over the lip of the ledge.", h.x, h.y)
                        return
                    end
                    Offer()
                else
                    grip = grip - 0.35
                    Sfx("game_rubble", nil)
                    Shake(0.6, 0.2)
                end
                return
            end
        end
    end)
    Cur().tick = function(dt, now)
        if Cur().done then return end
        if holds[target] and holds[target].glow and now - shownAt > flash then holds[target].glow:Hide() end
        grip = grip - drain * dt
        my0 = my0 + (250 - my0) * math.min(1, dt * 3)               -- (you climb: the hold slides down beneath you)
        At(me, mx0, my0 + 8, 64)
        local pa = now - puffAt
        if pa < 0.6 then
            puff:Show()
            At(puff, puffX, puffY - pa * 30, 40 + pa * 80)
            puff:SetAlpha(1 - pa / 0.6)
        else
            puff:Hide()
        end
        TopLeftBox(gauge, W - 29, H / 2 - 98 + 196 * (1 - math.max(0, grip)), 10, 196 * math.max(0, grip))
        if grip <= 0 then
            tries = tries - 1
            Sfx("game_rubble", "igQuestFailed")
            Shake(1, 0.3)
            if tries <= 0 then Lose("Your fingers give. You slide back down to the scree.") return end
            step, grip = 0, 1
            Status()
            Offer()
        end
    end
    hint:SetText("|cffc8b890One hold flashes - grab it before your grip (right) gives out. A wrong one costs grip.|r")
end

-- ================================================================== smoke: calm the hive
local function StartSmoke()
    local hx, hy = W / 2, H / 2 + 10
    local hive = Kit5(stage, 28)
    At(hive, hx, hy, 110)
    At(Kit4(stage, 46, "BORDER"), 46, H - 42, 96)
    At(Kit4(stage, 46, "BORDER"), W - 50, H - 38, 84)
    local bees = {}
    local nb = Hard() and 8 or 6
    for i = 1, nb do
        local t = Kit(Layer(4), 4)
        tinsert(bees, { t = t, a = math.random() * 6.283, r = math.random(60, 120), sp = (math.random(2) == 1 and 1 or -1) * math.random(8, 14) / 10,
            mood = math.random() * 0.3, rate = (Hard() and math.random(10, 15) or math.random(6, 10)) / 100 })
    end
    local need = Hard() and 15 or 12
    local tries = Hard() and 2 or 3
    local calm, down, lastPuff = 0, false, 0
    local bar = Box(W / 2, 14, 1, 6, 0.6, 0.9, 0.5, 1, "OVERLAY")
    Box(W / 2, 14, 204, 10, 0.05, 0.05, 0.05, 1, "ARTWORK")
    DnDGame_State = { bees = bees }
    Tries(tries)
    stage:SetScript("OnMouseDown", function() down = true end)
    stage:SetScript("OnMouseUp", function() down = false end)
    Cur().tick = function(dt, now)
        if Cur().done then return end
        local mx, my = Cursor()
        if down and now - lastPuff > 0.12 then
            lastPuff = now
            Burst(1, mx, my, 3, 30, { col = 0, size = 40, g = -40, up = 20, life = 1.0, grow = 1.2, color = { 0.8, 0.8, 0.8 } })
        end
        for _, b in ipairs(bees) do
            b.a = b.a + b.sp * (1 + b.mood * 1.5) * dt
            b.x, b.y = hx + math.cos(b.a) * b.r, hy + math.sin(b.a) * b.r * 0.7
            b.mood = math.min(1, b.mood + b.rate * dt)
            if down and Dist(mx, my, b.x, b.y) < 55 then b.mood = math.max(0, b.mood - 0.7 * dt) end
            At(b.t, b.x, b.y, 30 + b.mood * 12)
            b.t:SetVertexColor(1, 1 - b.mood * 0.7, 1 - b.mood * 0.8)
            if b.mood >= 1 then
                b.mood = 0.3
                tries = tries - 1
                Sfx("game_zap", "igQuestFailed")
                Shake(0.8, 0.25)
                Tries(tries)
                if tries <= 0 then Lose("Stung, and stung again. You back off, swearing.") return end
            end
        end
        calm = calm + dt
        TopLeftBox(bar, W / 2 - 100, 11, 200 * math.min(1, calm / need), 6)
        if calm >= need then
            Win("The hive falls drowsy and quiet. You reach in.", hx, hy)
        end
    end
    hint:SetText("|cffc8b890Hold the button to puff smoke. Keep it on the bees as they turn red, until the bar fills.|r")
end

-- ================================================================== floor: the trapped flagstones
local function StartFloor()
    local cols, rows = Hard() and 8 or 7, Hard() and 6 or 5
    local cs = Hard() and 38 or 42
    local ox, oy = (W - cols * cs) / 2, (H - rows * cs) / 2 + 6
    local nt = Hard() and 10 or 6
    local sr = math.ceil(rows / 2)
    local trap, open, cells = {}, {}, {}
    local function Key(c, r) return c * 100 + r end
    local function Count(c, r)
        local n = 0
        for dc = -1, 1 do for dr = -1, 1 do if (dc ~= 0 or dr ~= 0) and trap[Key(c + dc, r + dr)] then n = n + 1 end end end
        return n
    end
    local function FreeRun()                              -- does Reveal1(1, sr)'s flood reach the last column?
        local seen, q, h = { [Key(1, sr)] = true }, { { 1, sr } }, 1
        while h <= #q do
            local c, r = q[h][1], q[h][2]
            h = h + 1
            if c == cols then return true end
            if Count(c, r) == 0 then
                for dc = -1, 1 do for dr = -1, 1 do
                    local a, b = c + dc, r + dr
                    if a >= 1 and a <= cols and b >= 1 and b <= rows and not seen[Key(a, b)] and not trap[Key(a, b)] then
                        seen[Key(a, b)] = true
                        q[#q + 1] = { a, b }
                    end
                end end
            end
        end
        return false
    end
    -- traps scattered anywhere past the first two columns - dealt again until a way through exists (one stone at a
    -- time, diagonals too, from the first column to the last: random traps can wall the far side off), and until the
    -- opening reveal doesn't already flood to the far side (nothing would be left to step on, and no step, no win)
    local function Passable()
        local seen, q, h = {}, {}, 1
        for r = 1, rows do q[#q + 1] = { 1, r } seen[Key(1, r)] = true end
        while h <= #q do
            local c, r = q[h][1], q[h][2]
            h = h + 1
            if c == cols then return true end
            for dc = -1, 1 do for dr = -1, 1 do
                local a, b = c + dc, r + dr
                if a >= 1 and a <= cols and b >= 1 and b <= rows and not seen[Key(a, b)] and not trap[Key(a, b)] then
                    seen[Key(a, b)] = true
                    q[#q + 1] = { a, b }
                end
            end end
        end
        return false
    end
    local deals = 0
    repeat
        deals = deals + 1
        trap = {}
        local left, guard = nt, 0
        while left > 0 and guard < 500 do
            guard = guard + 1
            local c, r = math.random(1, cols), math.random(1, rows)
            if c > 2 and not trap[Key(c, r)] then trap[Key(c, r)] = true left = left - 1 end
        end
    until (Passable() and not FreeRun()) or deals >= 50
    local function Pos(c, r) return ox + (c - 0.5) * cs, oy + (r - 0.5) * cs end
    for c = 1, cols do
        for r = 1, rows do
            local x, y = Pos(c, r)
            local t = Kit5(stage, 8, "ARTWORK")
            At(t, x, y, cs)
            cells[Key(c, r)] = { t = t, x = x, y = y }
        end
    end
    local tries = Hard() and 2 or 3
    local function Reveal1(c, r)
        local k = Key(c, r)
        if open[k] or c < 1 or c > cols or r < 1 or r > rows then return end
        open[k] = true
        local cl = cells[k]
        Kit5To(cl.t, 9)
        if cl.flag then cl.flag:Hide() end
        local n = Count(c, r)
        if n > 0 then
            local cols3 = { { 0.2, 0.4, 0.9 }, { 0.1, 0.55, 0.2 }, { 0.8, 0.2, 0.1 }, { 0.4, 0.1, 0.6 } }
            local col = cols3[math.min(4, n)]
            Label(cl.x, cl.y, tostring(n), 18, col[1], col[2], col[3])
        else
            for dc = -1, 1 do for dr = -1, 1 do if not trap[Key(c + dc, r + dr)] then Reveal1(c + dc, r + dr) end end end
        end
    end
    local function Adjacent(c, r)
        for dc = -1, 1 do for dr = -1, 1 do if open[Key(c + dc, r + dr)] then return true end end end
        return false
    end
    Reveal1(1, sr)
    local function Status() Tries(tries) end
    DnDGame_State = { trap = trap, open = open, cols = cols, rows = rows, Pos = Pos, Key = Key, sr = sr }
    Status()
    local sprung = {}
    stage:SetScript("OnMouseDown", function(_, button)
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs) + 1, math.floor((my - oy) / cs) + 1
        if c < 1 or c > cols or r < 1 or r > rows then return end
        local k = Key(c, r)
        if open[k] or sprung[k] then return end
        local cl = cells[k]
        if button == "RightButton" then
            if cl.flag then cl.flag:Hide() cl.flag = nil
            else cl.flag = Kit5(stage, 11, "OVERLAY") At(cl.flag, cl.x, cl.y, cs * 0.8) end
            return
        end
        if not Adjacent(c, r) then return end
        if trap[k] then
            sprung[k] = true
            Kit5To(cl.t, 10)
            if cl.flag then cl.flag:Hide() end
            tries = tries - 1
            Sfx("game_zap", "igQuestFailed")
            Shake(1, 0.3)
            Burst(8, cl.x, cl.y, 0, 140, { size = 14, color = { 1, 0.5, 0.2 } })
            Status()
            if tries <= 0 then Lose("Another plate clicks underfoot. You get out the way you came, while you still can.") end
            return
        end
        Sfx("game_step", nil)
        Reveal1(c, r)
        for rr = 1, rows do
            if open[Key(cols, rr)] then
                Win("You reach the far side without a scratch.", cells[Key(cols, rr)].x - 30, cells[Key(cols, rr)].y)
                return
            end
        end
    end)
    hint:SetText("|cffc8b890Step onto stones next to safe ones. A number counts the traps touching it. Right-click marks a trap. Reach the far side.|r")
end

-- ================================================================== dye: match the swatch
local DYES = { { 0.86, 0.12, 0.1 }, { 0.97, 0.84, 0.12 }, { 0.14, 0.3, 0.86 } }      -- red, yellow, blue
local function Mix(n)
    local total = n[1] + n[2] + n[3]
    if total == 0 then return 0.92, 0.9, 0.86 end
    local out = { 1, 1, 1 }
    for i = 1, 3 do
        local w = n[i] / total
        for ch = 1, 3 do out[ch] = out[ch] * (DYES[i][ch] ^ w) end
    end
    return out[1], out[2], out[3]
end
local function StartDye()
    local want
    repeat
        if Hard() then want = { math.random(0, 4), math.random(0, 4), math.random(0, 4) }
        else want = { math.random(0, 3), math.random(0, 3), math.random(0, 3) } end
        local nz = (want[1] > 0 and 1 or 0) + (want[2] > 0 and 1 or 0) + (want[3] > 0 and 1 or 0)
        local tot = want[1] + want[2] + want[3]
        local g = 0
        for d = 2, 4 do if want[1] % d == 0 and want[2] % d == 0 and want[3] % d == 0 then g = d end end
    until nz >= (Hard() and 3 or 2) and tot >= 3 and g == 0
    local tries = Hard() and 2 or 3
    local got = { 0, 0, 0 }
    Label(110, 30, "the swatch", 14, 0.8, 0.7, 0.5)
    local swatch = Kit5(stage, 17, "ARTWORK")
    At(swatch, 110, 84, 118, 104)
    swatch:SetVertexColor(Mix(want))
    Label(290, 30, "your bowl", 14, 0.8, 0.7, 0.5)
    local bowl = Kit5(stage, 19, "ARTWORK")                -- the dye; the bowl round it
    At(bowl, 290, 96, 132)
    bowl:SetVertexColor(Mix(got))
    At(Kit5(stage, 18, "OVERLAY"), 290, 96, 132)
    local jars = {}
    for i = 1, 3 do
        local x = 90 + (i - 1) * 90
        Box(x, 222, 40, 50, DYES[i][1], DYES[i][2], DYES[i][3], 1, "BORDER")
        local t = Kit5(stage, 29)
        At(t, x, 214, 80)
        jars[i] = { x = x, y = 214 }
    end
    At(Kit5(stage, 30, "ARTWORK"), 350, 214, 86, 44)
    Label(350, 214, "Pour out", 14)
    local function Match()
        local tw, tg = want[1] + want[2] + want[3], got[1] + got[2] + got[3]
        for i = 1, 3 do if got[i] * tw ~= want[i] * tg then return false end end
        return tg > 0
    end
    local function Status()
        status:SetText("|cff9a8a70drops: " .. (got[1] + got[2] + got[3]) .. "   tries: " .. Pips(tries) .. "|r")
    end
    DnDGame_State = { want = want, jars = jars }
    Status()
    local function Spoil(text)
        tries = tries - 1
        got = { 0, 0, 0 }
        bowl:SetVertexColor(Mix(got))
        Sfx("game_pour", nil)
        Status()
        if tries <= 0 then Lose(text) end
    end
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        if math.abs(mx - 350) < 35 and math.abs(my - 214) < 14 then
            if got[1] + got[2] + got[3] > 0 then Spoil("That's the last of the dye gone. The colour will never match.") end
            return
        end
        for i, j in ipairs(jars) do
            if math.abs(mx - j.x) < 30 and math.abs(my - j.y) < 40 then
                got[i] = got[i] + 1
                bowl:SetVertexColor(Mix(got))
                Sfx("game_drip", nil)
                Burst(3, 290, 70, 3, 40, { col = 2, size = 14, color = DYES[i], g = 200 })
                Status()
                if Match() then
                    Win("The colours match. The dyer's seal on the box lifts away.", 290, 120)
                elseif got[1] + got[2] + got[3] >= 12 then
                    Spoil("The bowl slops over. That's the last of the dye.")
                end
                return
            end
        end
    end)
    hint:SetText("|cffc8b890Click a jar to add a drop to your bowl. Match the swatch; pour out to start again (it costs a try).|r")
end

-- ================================================================== crates: free the chest (sliding blocks)
local function CratesSolve(blocks, limit)
    -- blocks[i] = { c, r, len, horiz }; blocks[1] is the chest (row 3, horizontal). BFS over positions.
    local n = #blocks
    local function Enc(p) return table.concat(p, ",") end
    local start = {}
    for i, b in ipairs(blocks) do start[i] = b.horiz and b.c or b.r end
    local seen, queue, head = { [Enc(start)] = 0 }, { start }, 1
    while head <= #queue do
        local p = queue[head]
        head = head + 1
        local depth = seen[Enc(p)]
        if p[1] + blocks[1].len - 1 == 6 then return depth end
        if #queue > (limit or 6000) then return nil end
        local occ = {}
        for i, b in ipairs(blocks) do
            for k = 0, b.len - 1 do
                local c = b.horiz and p[i] + k or b.c
                local r = b.horiz and b.r or p[i] + k
                occ[c * 10 + r] = i
            end
        end
        for i, b in ipairs(blocks) do
            for _, dir in ipairs({ -1, 1 }) do
                local pos = p[i]
                while true do
                    local np = pos + dir
                    local lo, hi = np, np + b.len - 1
                    if lo < 1 or hi > 6 then break end
                    local cell = dir > 0 and hi or lo
                    local c = b.horiz and cell or b.c
                    local r = b.horiz and b.r or cell
                    if occ[c * 10 + r] then break end
                    pos = np
                    local q = {}
                    for j = 1, n do q[j] = p[j] end
                    q[i] = pos
                    local e = Enc(q)
                    if not seen[e] then seen[e] = depth + 1 tinsert(queue, q) end
                end
            end
        end
    end
    return nil
end
local function CratesMake(hard)
    local lo, hi = hard and 8 or 3, hard and 22 or 9
    for _ = 1, 40 do
        local blocks = { { c = math.random(1, 2), r = 3, len = 2, horiz = true } }
        local occ = {}
        local function Fits(b)
            for k = 0, b.len - 1 do
                local c = b.horiz and b.c + k or b.c
                local r = b.horiz and b.r or b.r + k
                if c > 6 or r > 6 or occ[c * 10 + r] then return false end
            end
            return true
        end
        local function Mark(b)
            for k = 0, b.len - 1 do occ[(b.horiz and b.c + k or b.c) * 10 + (b.horiz and b.r or b.r + k)] = true end
        end
        Mark(blocks[1])
        local want = hard and math.random(9, 11) or math.random(6, 8)
        local guard = 0
        while #blocks < want and guard < 300 do
            guard = guard + 1
            local horiz = math.random(2) == 1
            local b = { c = math.random(1, 6), r = math.random(1, 6), len = math.random() < 0.7 and 2 or 3, horiz = horiz }
            if not (horiz and b.r == 3) and Fits(b) then Mark(b) tinsert(blocks, b) end
        end
        local d = CratesSolve(blocks, 6000)
        if d and d >= lo and d <= hi then return blocks, d end
    end
    -- (none came out right: a small one that always works)
    local blocks = { { c = 1, r = 3, len = 2, horiz = true }, { c = 4, r = 2, len = 2, horiz = false },
        { c = 5, r = 3, len = 3, horiz = false }, { c = 3, r = 5, len = 3, horiz = true } }
    return blocks, CratesSolve(blocks, 6000) or 3
end
local function StartCrates()
    local blocks, best = CratesMake(Hard())
    local cs = 40
    local ox, oy = (W - 6 * cs) / 2, (H - 6 * cs) / 2 + 6
    Box(W / 2, oy + 3 * cs, 6 * cs + 10, 6 * cs + 10, 0.14, 0.1, 0.06, 1, "BACKGROUND")
    for c = 1, 6 do for r = 1, 6 do At(Kit5(stage, 5, "BORDER"), ox + (c - 0.5) * cs, oy + (r - 0.5) * cs, cs) end end
    At(Kit5(stage, 6, "BORDER"), ox + 6 * cs + 8, oy + 2.5 * cs, 26, cs + 6)       -- the way out
    for i, b in ipairs(blocks) do
        b.sh = Box(0, 0, 1, 1, 0, 0, 0, 0.4, "BORDER", Layer(2))
        b.t = Tex(Layer(3), G .. "kit5.tga", "ARTWORK")
        Cell(b.t, 8, 8, i == 1 and 4 or (b.horiz and (b.len == 2 and 0 or 1) or (b.len == 2 and 2 or 3)))
        if i > 1 then local v = 0.88 + math.random() * 0.12 b.t:SetVertexColor(v, v * 0.97, v * 0.93) end
    end
    local moves = best + (Hard() and 6 or 6)
    local function Draw(b, pos)
        local c = b.horiz and pos or b.c
        local r = b.horiz and b.r or pos
        local w = (b.horiz and b.len or 1) * cs - 4
        local h = (b.horiz and 1 or b.len) * cs - 4
        TopLeftBox(b.t, ox + (c - 1) * cs + 2, oy + (r - 1) * cs + 2, w, h)
        TopLeftBox(b.sh, ox + (c - 1) * cs + 5, oy + (r - 1) * cs + 6, w, h)
    end
    local function PosOf(b) return b.horiz and b.c or b.r end
    for _, b in ipairs(blocks) do Draw(b, PosOf(b)) end
    local function Range(i)
        local b = blocks[i]
        local occ = {}
        for j, o in ipairs(blocks) do
            if j ~= i then
                for k = 0, o.len - 1 do occ[(o.horiz and o.c + k or o.c) * 10 + (o.horiz and o.r or o.r + k)] = true end
            end
        end
        local p = PosOf(b)
        local lo, hi = p, p
        while lo > 1 do
            local cell = lo - 1
            if occ[(b.horiz and cell or b.c) * 10 + (b.horiz and b.r or cell)] then break end
            lo = lo - 1
        end
        while hi + b.len - 1 < 6 do
            local cell = hi + b.len
            if occ[(b.horiz and cell or b.c) * 10 + (b.horiz and b.r or cell)] then break end
            hi = hi + 1
        end
        return lo, hi
    end
    local function Status() status:SetText("|cff9a8a70moves left: |cffffd100" .. moves .. "|r|r") end
    DnDGame_State = { blocks = blocks, ox = ox, oy = oy, cs = cs, Solve = CratesSolve }
    Status()
    local drag, start, lo, hi, cur
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local c, r = math.floor((mx - ox) / cs) + 1, math.floor((my - oy) / cs) + 1
        for i, b in ipairs(blocks) do
            for k = 0, b.len - 1 do
                if (b.horiz and b.c + k or b.c) == c and (b.horiz and b.r or b.r + k) == r then
                    drag, start = i, b.horiz and mx or my
                    lo, hi = Range(i)
                    cur = PosOf(b)
                    return
                end
            end
        end
    end)
    stage:SetScript("OnMouseUp", function()
        if not drag then return end
        local b = blocks[drag]
        if cur ~= PosOf(b) then
            if b.horiz then b.c = cur else b.r = cur end
            moves = moves - 1
            Sfx("game_slide", nil)
            Status()
            if blocks[1].c + blocks[1].len - 1 == 6 then
                drag = nil
                Win("The chest slides free.", ox + 6 * cs, oy + 2.5 * cs)
                return
            elseif moves <= 0 then
                Lose("The stack shifts and jams solid.")
            end
        end
        Draw(b, PosOf(b))
        drag = nil
    end)
    Cur().tick = function()
        if not drag then return end
        local mx, my = Cursor()
        local b = blocks[drag]
        local d = math.floor(((b.horiz and mx or my) - start) / cs + 0.5)
        cur = math.max(lo, math.min(hi, PosOf(b) + d))
        Draw(b, cur)
    end
    hint:SetText("|cffc8b890Drag the crates along their length. Slide the chest out to the right.|r")
end

-- ================================================================== sneak: out of the lantern's light
local function StartSneak()
    for _, b in ipairs({ { 22, 22 }, { 46, 18 }, { W - 22, H - 22 }, { 20, H - 24 } }) do At(Kit4(stage, 49, "BORDER"), b[1], b[2], 38) end
    local sx, sy = 30, H / 2
    local gx, gy = W - 30, math.random(50, H - 50)
    local chest = Kit(stage, 20)
    At(chest, gx, gy, 40)
    -- each guard looks about over the side they face (base +- amp), so there is always a shadow behind them
    local guards = Hard() and { { x = 150, y = 90, base = math.pi / 2, amp = 1.25, w = 1.2, ph = 0 },
                                { x = 260, y = 210, base = -math.pi / 2, amp = 1.25, w = 0.95, ph = 2 } }
        or { { x = W / 2, y = H / 2, base = math.pi, amp = 1.2, w = 0.9, ph = 0 } }
    local half, range = 0.36, Hard() and 130 or 150
    local clock = 0
    local function Facing(g, at) return g.base + g.amp * math.sin(g.w * (clock + (at or 0)) + g.ph) end
    for _, g in ipairs(guards) do
        g.t = Kit4(Layer(3), 47)
        At(g.t, g.x, g.y, 58)
        g.rays = {}
        for ray = 1, 5 do
            for k = 1, 8 do
                local t = Tex(stage, G .. "bits.tga", "BORDER")
                Cell(t, 4, 4, 14)
                t:SetBlendMode("ADD")
                t:SetVertexColor(1, 0.8, 0.35)
                t:SetAlpha(0.22)
                tinsert(g.rays, { t = t, ray = ray, k = k })
            end
        end
    end
    local me = Kit4(Layer(4), 48, "OVERLAY")
    local heading = 0
    local x, y, down, grace = sx, sy, false, 0.8
    local tries = Hard() and 2 or 3
    local speed = 70
    local function Lit(px, py, at)
        for _, g in ipairs(guards) do
            local a = Facing(g, at)
            local d = Dist(px, py, g.x, g.y)
            if d < 20 then return true end
            if d < range then
                local da = math.atan2(py - g.y, px - g.x) - a
                da = (da + math.pi) % (2 * math.pi) - math.pi
                if math.abs(da) < half then return true end
            end
        end
        return false
    end
    DnDGame_State = { gx = gx, gy = gy, guards = guards, Lit = Lit, speed = speed }
    function DnDGame_State.me() return x, y end
    Tries(tries)
    stage:SetScript("OnMouseDown", function() down = true end)
    stage:SetScript("OnMouseUp", function() down = false end)
    Cur().tick = function(dt)
        if Cur().done then return end
        clock = clock + dt
        for _, g in ipairs(guards) do
            local facing = Facing(g)
            Kit4Turn(g.t, 47, facing)
            for _, r in ipairs(g.rays) do
                local a = facing + (r.ray - 3) / 2 * half
                local d = r.k / 8 * range
                At(r.t, g.x + math.cos(a) * d, g.y + math.sin(a) * d, 18 + d * 0.25)
            end
        end
        if down then
            local mx, my = Cursor()
            local d = Dist(mx, my, x, y)
            if d > 1 then
                local s = math.min(d, speed * dt)
                x, y = x + (mx - x) / d * s, y + (my - y) / d * s
                heading = math.atan2(my - y, mx - x)
            end
        end
        Kit4Turn(me, 48, heading)
        At(me, x, y, 34)
        grace = math.max(0, grace - dt)
        if grace == 0 and Lit(x, y) then
            tries = tries - 1
            Sfx("game_wrong", "igQuestFailed")
            Shake(0.8, 0.25)
            Tries(tries)
            if tries <= 0 then Lose("'Who's there?' You're out of the door before they see a face.") return end
            x, y, grace = sx, sy, 1
            return
        end
        if Dist(x, y, gx, gy) < 22 then Win("You reach it without a sound.", gx - 20, gy) end
    end
    hint:SetText("|cffc8b890Hold the button to creep toward the cursor. Stay out of the lantern light; reach the chest.|r")
end

-- ================================================================== sling: knock it down
local function StartSling()
    local ground = 276
    for k = 0, 3 do At(Kit4(stage, 42, "BORDER"), 50 + k * 100, ground + 3, 101, 60) end
    local ox, oy = 40, ground - 16
    local tx, ty = math.random(250, 360), math.random(60, 160)
    At(Kit4(stage, 40, "BORDER"), tx + 8, 50, 150)
    Box(tx, (ty + 30) / 2, 2, ty - 30, 0.7, 0.6, 0.4, 1, "BORDER")
    local target = Tex(stage, ItemIcon(Cur().item), "ARTWORK")
    At(target, tx, ty, 32)
    local wind = Hard() and math.random(-40, 40) or 0
    if wind ~= 0 then Label(W / 2, 30, (wind > 0 and "wind  >>" or "<<  wind"), 14, 0.7, 0.8, 1) end
    local stoneShade = Kit4(stage, 54, "BORDER")
    At(stoneShade, ox, ground - 2, 22, 6)
    stoneShade:SetAlpha(0.6)
    local me = Kit4(stage, 41)
    At(me, ox, oy, 22)
    local aim = {}
    for k = 1, 6 do aim[k] = Box(0, 0, 4, 4, 1, 1, 1, 0.6, "OVERLAY") end
    local trail = {}
    for k = 1, 40 do trail[k] = Box(0, 0, 3, 3, 0.9, 0.85, 0.7, 0.6, "ARTWORK") trail[k]:Hide() end
    local barBack = Box(ox + 20, ground + 2, 60, 8, 0.05, 0.05, 0.05, 1, "OVERLAY")
    local bar = Box(ox + 20, ground + 2, 1, 4, 1, 0.6, 0.2, 1, "OVERLAY")
    local stones = Hard() and 4 or 6
    local charging, chargeT, flying = false, 0, nil
    local G_ = 300
    local function Angle()
        local mx, my = Cursor()
        local a = math.atan2(oy - my, mx - ox)
        return math.max(0.08, math.min(1.4, a))
    end
    local function Power() local k = (chargeT % 1.6) / 0.8 return k <= 1 and k or 2 - k end
    local function Sim(a, p)                               -- (the smoke test aims with this)
        local vx, vy = math.cos(a) * (160 + 260 * p), -math.sin(a) * (160 + 260 * p)
        local x, y, best = ox, oy, 1e9
        for _ = 1, 400 do
            vx, vy = vx + wind * 0.005, vy + G_ * 0.005
            x, y = x + vx * 0.005, y + vy * 0.005
            best = math.min(best, Dist(x, y, tx, ty))
            if y > ground or x > W + 20 or x < -20 then break end
        end
        return best
    end
    local function Status() status:SetText("|cff9a8a70stones: " .. Pips(stones, "o", "c8c0b0") .. "|r") end
    DnDGame_State = { Sim = Sim, ox = ox, oy = oy, tx = tx, ty = ty }
    function DnDGame_State.power() return Power() end
    function DnDGame_State.ready() return flying == nil end
    Status()
    stage:SetScript("OnMouseDown", function()
        if Cur().done or flying then return end
        charging, chargeT = true, 0
    end)
    stage:SetScript("OnMouseUp", function()
        if not charging or Cur().done then return end
        charging = false
        local a, p = Angle(), Power()
        flying = { x = ox, y = oy, vx = math.cos(a) * (160 + 260 * p), vy = -math.sin(a) * (160 + 260 * p), n = 0, t = 0 }
        for _, d in ipairs(trail) do d:Hide() end
        Sfx("game_whoosh", nil)
    end)
    Cur().tick = function(dt)
        if Cur().done then return end
        local a = Angle()
        for k, d in ipairs(aim) do At(d, ox + math.cos(a) * k * 12, oy - math.sin(a) * k * 12, 4, 4) end
        if charging then chargeT = chargeT + dt end
        TopLeftBox(bar, ox - 8, ground, 56 * (charging and Power() or 0), 4)
        local f = flying
        if not f then return end
        local steps = math.max(1, math.floor(dt / 0.005))
        for _ = 1, steps do
            f.vx, f.vy = f.vx + wind * 0.005, f.vy + G_ * 0.005
            f.x, f.y = f.x + f.vx * 0.005, f.y + f.vy * 0.005
            if Dist(f.x, f.y, tx, ty) < 18 then
                flying = nil
                Sfx("game_pop", nil)
                Win("A clean hit - it drops into the grass.", tx, ty)
                return
            end
            if f.y > ground or f.x > W + 20 or f.x < -20 then
                flying = nil
                stones = stones - 1
                Sfx("game_stone", nil)
                Status()
                if stones <= 0 then Lose("Out of stones, and it's still up there.") end
                return
            end
        end
        f.t = f.t + dt
        f.n = f.n + 1
        local d = trail[(f.n - 1) % #trail + 1]
        At(d, f.x, f.y, 3, 3)
        d:Show()
        At(me, f.x, f.y, 18)
        local up = math.max(0, ground - f.y)
        At(stoneShade, f.x, ground - 2, math.max(6, 22 - up * 0.06), 6)
        stoneShade:SetAlpha(math.max(0.1, 0.6 - up * 0.002))
        if not flying then At(me, ox, oy, 22) end
    end
    hint:SetText("|cffc8b890Aim with the cursor. Hold the button to wind up, let go to throw.|r")
end

-- ================================================================== stars: find the constellation
local function StartStars()
    for i = 0, 3 do At(Kit4(stage, 51, "ARTWORK"), 50 + i * 100, H - 22, 101, 50) end
    At(Kit4(stage, 50, "BORDER"), 42, H - 86, 70)
    local k = Hard() and 5 or 4
    local tries = Hard() and 2 or 3
    -- the figure: k points in a 90 x 70 box
    local fig = {}
    repeat
        fig = {}
        for i = 1, k do tinsert(fig, { math.random(0, 90), math.random(0, 70) }) end
        local ok = true
        for i = 1, k do for j = i + 1, k do if Dist(fig[i][1], fig[i][2], fig[j][1], fig[j][2]) < 22 then ok = false end end end
    until ok
    -- the chart, top left, the same size as in the sky, with its lines
    At(Kit4(stage, 52, "BORDER"), 55, 46, 122, 112)
    local chart = {}
    for i, p in ipairs(fig) do
        local t = Tex(stage, G .. "bits.tga", "OVERLAY")
        Cell(t, 4, 4, 13)
        t:SetVertexColor(0.3, 0.16, 0.06)                   -- (inked on the parchment)
        At(t, 10 + p[1], 10 + p[2] * 0.95, 16)
        chart[i] = t
        if i > 1 then
            local a = fig[i - 1]
            for s = 1, 6 do
                local f = s / 7
                Box(10 + a[1] + (p[1] - a[1]) * f, 10 + (a[2] + (p[2] - a[2]) * f) * 0.95, 2, 2, 0.4, 0.26, 0.12, 0.8, "ARTWORK")
            end
        end
    end
    -- the sky: the figure somewhere (same size), and field stars
    local fx, fy = math.random(130, W - 110), math.random(30, H - 130)   -- (clear of the trees)
    local stars = {}
    local function Free(x, y)
        if x < 112 and y < 90 then return false end
        if x < 84 and y > H - 125 then return false end     -- (the moon)
        for _, s in ipairs(stars) do if Dist(x, y, s.x, s.y) < 16 then return false end end
        return true
    end
    for i, p in ipairs(fig) do tinsert(stars, { x = fx + p[1], y = fy + p[2], part = i }) end
    local guard = 0
    while #stars < (Hard() and 38 or 28) and guard < 1000 do
        guard = guard + 1
        local x, y = math.random(10, W - 10), math.random(10, H - 48)
        if Free(x, y) then tinsert(stars, { x = x, y = y }) end
    end
    for _, s in ipairs(stars) do
        s.t = Tex(stage, G .. "bits.tga", "OVERLAY")
        Cell(s.t, 4, 4, 13)
        s.t:SetBlendMode("ADD")
        local v = 0.6 + math.random() * 0.4
        s.t:SetVertexColor(v, v, 1)
        s.size = math.random(10, 18)
        At(s.t, s.x, s.y, s.size)
    end
    local found = 0
    DnDGame_State = { stars = stars }
    Tries(tries)
    stage:SetScript("OnMouseDown", function()
        if Cur().done then return end
        local mx, my = Cursor()
        local best
        for _, s in ipairs(stars) do
            if not s.got and Dist(mx, my, s.x, s.y) < 10 and (not best or Dist(mx, my, s.x, s.y) < Dist(mx, my, best.x, best.y)) then best = s end
        end
        if not best then return end
        if best.part then
            best.got = true
            best.t:SetVertexColor(1, 0.85, 0.4)
            At(best.t, best.x, best.y, 22)
            chart[best.part]:SetVertexColor(0.1, 0.55, 0.1)
            found = found + 1
            Sfx("game_pin", nil)
            if found == k then Win("There it is, plain as day once you see it.", fx + 45, fy + 35) end
        else
            tries = tries - 1
            best.t:SetVertexColor(1, 0.3, 0.3)
            Sfx("game_wrong", "igQuestFailed")
            Tries(tries)
            if tries <= 0 then Lose("Clouds roll in. The stars are gone for tonight.") end
        end
    end)
    hint:SetText("|cffc8b890Find the chart's figure (top left) among the stars - same size, same way up. Click its stars.|r")
end

-- ------------------------------------------------------------------ register them
DnD_RegisterGame("mirror", StartMirror, "The Sunbeam", "")
DnD_RegisterGame("knots", StartKnots, "A Tangle of Rope", "")
DnD_RegisterGame("scales", StartScales, "The Idol's Weight", "")
DnD_RegisterGame("drum", StartDrum, "The Drums", "")
DnD_RegisterGame("stack", StartStack, "A Cairn", "")
DnD_RegisterGame("maze", StartMaze, "The Tilting Tray", "")
DnD_RegisterGame("rats", StartRats, "Rats!", "")
DnD_RegisterGame("mosaic", StartMosaic, "A Mosaic", "")
DnD_RegisterGame("dive", StartDive, "Under the Water", "")
DnD_RegisterGame("climb", StartClimb, "The Climb", "")
DnD_RegisterGame("smoke", StartSmoke, "The Hive", "")
DnD_RegisterGame("floor", StartFloor, "A Trapped Floor", "")
DnD_RegisterGame("dye", StartDye, "The Dyer's Box", "")
DnD_RegisterGame("crates", StartCrates, "Boxed In", "")
DnD_RegisterGame("sneak", StartSneak, "The Lantern", "")
DnD_RegisterGame("sling", StartSling, "Out of Reach", "")
DnD_RegisterGame("stars", StartStars, "The Night Sky", "")
