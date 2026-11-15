-- DnD treat minigames: a few treats open a little hands-on moment instead of paying out on the spot.
--   geode / ice   click to crack it open (can't be lost)
--   dig           hold the mouse button and brush the snow (or, out of the snow, the earth) off the find (can't be lost)
--   runes         watch the runestones light up, then touch them in the same order (3 tries)
--   lock          set each pin as its gap crosses the shear line (3 picks)
-- The server opens one with TG^id^game^level^nonce^item (level 0 easy, 1 hard: the skill roll) and gets back
-- treatgame^id^nonce^1|0. Sprites: addon/DnD/games/*.tga (tools/make_treat_sprites.py); sounds: game_* cues.

local G = "Interface\\AddOns\\DnD\\games\\"
local W, H = 400, 300                                   -- the stage

local function Sfx(cue, fallback)
    if DnD_API and DnD_API.Sfx and DnD_API.Sfx(cue) then return end
    if fallback then PlaySound(fallback) end
end

local function Send(msg)
    SendAddonMessage("DNDC", msg, "WHISPER", UnitName("player"))
end

-- ------------------------------------------------------------------ the panel
local panel = CreateFrame("Frame", "DnDGame", UIParent)
panel:SetWidth(W + 60)
panel:SetHeight(H + 124)
panel:SetPoint("CENTER", UIParent, "CENTER", 0, 40)
panel:SetFrameStrata("FULLSCREEN_DIALOG")
panel:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", tile = true, tileSize = 16,
    insets = { left = 20, right = 20, top = 20, bottom = 20 } })
panel:SetBackdropColor(0.05, 0.04, 0.03, 0.96)
if DnD_DragonFrame then DnD_DragonFrame(panel, 0.45) end      -- the gold dragon frame (DnDSkin.lua)
panel:EnableMouse(true)
panel:SetMovable(true)
panel:RegisterForDrag("LeftButton")
panel:SetScript("OnDragStart", panel.StartMoving)
panel:SetScript("OnDragStop", panel.StopMovingOrSizing)
panel:Hide()
tinsert(UISpecialFrames, "DnDGame")

-- the panel's words sit on a layer of their own, above the stage and its backdrop (the status line touches the stage)
local words = CreateFrame("Frame", nil, panel)
words:SetAllPoints(panel)
words:SetFrameLevel(panel:GetFrameLevel() + 20)
local title = words:CreateFontString(nil, "OVERLAY")
title:SetFont("Fonts\\MORPHEUS.TTF", 22, "OUTLINE")
title:SetTextColor(1, 0.85, 0.35)
title:SetPoint("TOP", 0, -26)
local hint = words:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
hint:SetPoint("BOTTOM", 0, 30)
hint:SetWidth(W)
local status = words:CreateFontString(nil, "OVERLAY", "GameFontNormal")
status:SetPoint("TOP", title, "BOTTOM", 0, -4)
local closeBtn = CreateFrame("Button", nil, panel, "UIPanelCloseButton")
closeBtn:SetPoint("TOPRIGHT", -16, -16)
closeBtn:SetFrameLevel(panel:GetFrameLevel() + 30)

local stage = CreateFrame("Frame", nil, panel)
stage:SetWidth(W)
stage:SetHeight(H)
stage:SetPoint("TOP", 0, -64)
stage:EnableMouse(true)
-- the scene behind the stage (BACKDROPS below): a frame of its own, under the stage, so a game's own pieces - whatever
-- layer they're drawn on - always sit on top of it
local backdrop = CreateFrame("Frame", nil, panel)
backdrop:SetAllPoints(stage)
backdrop:SetFrameLevel(panel:GetFrameLevel() + 1)
local ambient = CreateFrame("Frame", nil, panel)          -- the scene's own life (AMBIENT below): over it, under the game
ambient:SetAllPoints(stage)
ambient:SetFrameLevel(panel:GetFrameLevel() + 2)
stage:SetFrameLevel(panel:GetFrameLevel() + 3)
local fx = CreateFrame("Frame", nil, stage)              -- particles above everything
fx:SetAllPoints(stage)
fx:SetFrameLevel(stage:GetFrameLevel() + 5)

local cur                                                -- the running game: { id, nonce, kind, level, item, ... }
local tuneButtons = {}                                   -- the tuning dials' arrow buttons (made once, hidden by Clear)
local clearHooks = {}                                    -- the other games' tidy-ups (DnDGames2.lua: their buttons, text)

-- textures from a pool per parent frame, re-used between games
local pools, used = {}, {}
local function Tex(parent, file, layer)
    parent = parent or stage
    pools[parent] = pools[parent] or {}
    local t = tremove(pools[parent]) or parent:CreateTexture()
    t.owner = parent
    t:SetDrawLayer(layer or "ARTWORK")
    t:SetTexture(file)
    t:SetTexCoord(0, 1, 0, 1)
    t:SetVertexColor(1, 1, 1)
    t:SetAlpha(1)
    t:SetBlendMode("BLEND")
    t:ClearAllPoints()
    t:Show()
    tinsert(used, t)
    return t
end
local function At(t, x, y, w, h)                         -- centred on (x, y) of the stage, y down
    t:ClearAllPoints()
    t:SetPoint("CENTER", stage, "TOPLEFT", x, -y)
    t:SetWidth(w)
    t:SetHeight(h or w)
end
local function Cell(t, cols, rows, k)                    -- a cell of a sheet split into cols x rows
    local c, r = k % cols, math.floor(k / cols)
    t:SetTexCoord(c / cols, (c + 1) / cols, r / rows, (r + 1) / rows)
end

local function ItemIcon(item)
    local icon = item and item > 0 and GetItemIcon(item)
    return icon or "Interface\\Icons\\INV_Misc_Coin_02"
end

-- ------------------------------------------------------------------ particles and timers
local parts, timers = {}, {}
local function Burst(n, x, y, row, speed, opts)
    opts = opts or {}
    for _ = 1, n do
        local t = Tex(fx, G .. "bits.tga", "OVERLAY")
        Cell(t, 4, 4, row * 4 + (opts.col or math.random(0, 3)))
        if opts.add then t:SetBlendMode("ADD") end
        if opts.color then t:SetVertexColor(unpack(opts.color)) end
        local a = math.random() * 6.283
        local v = speed * (0.4 + math.random() * 0.8)
        tinsert(parts, { t = t, x = x, y = y, vx = math.cos(a) * v, vy = math.sin(a) * v - (opts.up or 60),
            g = opts.g or 420, life = 0, max = opts.life or (0.6 + math.random() * 0.4),
            size = (opts.size or 26) * (0.6 + math.random() * 0.8), grow = opts.grow or 0 })
    end
end
local function After(delay, fn) tinsert(timers, { GetTime() + delay, fn }) end
-- fn(k) every frame for dur seconds, k going 0 -> 1 (it is always called with 1 at the end)
local tweens = {}
local function Tween(dur, fn) tinsert(tweens, { GetTime(), dur, fn }) end
local function EaseOut(k) return 1 - (1 - k) ^ 3 end
local function EaseBack(k) local c = 1.7 return 1 + (c + 1) * (k - 1) ^ 3 + c * (k - 1) ^ 2 end   -- (overshoots, settles)
-- a cell of a cols x cols sheet turned by a (radians, clockwise); only the circle inside the cell shows
local function Turn(t, cols, k, a)
    local cu, cv, hw = (k % cols + 0.5) / cols, (math.floor(k / cols) + 0.5) / cols, 0.7 / cols / 2
    local c, sn = math.cos(a), math.sin(a)
    local function P(px, py) return cu + (px * c + py * sn) * hw, cv + (-px * sn + py * c) * hw end
    local ulx, uly = P(-1, -1)
    local llx, lly = P(-1, 1)
    local urx, ury = P(1, -1)
    local lrx, lry = P(1, 1)
    t:SetTexCoord(ulx, uly, llx, lly, urx, ury, lrx, lry)
end
local function Kit4(parent, k, layer, add)
    local t = Tex(parent, G .. "kit4.tga", layer or "ARTWORK")
    Cell(t, 8, 8, k)
    if add then t:SetBlendMode("ADD") end
    return t
end
local WHITE8 = "Interface\\Buttons\\WHITE8X8"

local shakeUntil, shakeAmp = 0, 0
local function Shake(amp, dur) shakeAmp, shakeUntil = amp, GetTime() + dur end

local function Clear()
    for _, t in ipairs(used) do t:Hide() tinsert(pools[t.owner], t) end
    used, parts, timers, tweens = {}, {}, {}, {}
    DnDGame_Ambient = {}
    stage:SetScript("OnMouseDown", nil)
    stage:SetScript("OnMouseUp", nil)
    stage:SetScript("OnUpdate", nil)
    stage:SetScript("OnMouseWheel", nil)
    for _, b in pairs(tuneButtons) do b:Hide() end
    for _, fn in ipairs(clearHooks) do fn() end
    status:SetText("")
end

-- won: a warm flash, light turning round the find (where Reveal shows it, or the middle), gold drifting down
local function Flourish()
    local at = cur and cur.revealAt
    local x, y = at and at[1] or W / 2, at and at[2] - 20 or H / 2
    local flash = Tex(fx, WHITE8, "BACKGROUND")
    flash:SetAllPoints(stage)
    flash:SetBlendMode("ADD")
    flash:SetVertexColor(1, 0.8, 0.45)
    Tween(0.5, function(k) flash:SetAlpha(0.3 * (1 - k)) end)
    local glow, r1, r2 = Kit4(fx, 61, "BORDER", true), Kit4(fx, 60, "ARTWORK", true), Kit4(fx, 60, "ARTWORK", true)
    glow:SetVertexColor(1, 0.8, 0.4)
    r1:SetVertexColor(1, 0.9, 0.55)
    r2:SetVertexColor(1, 0.75, 0.35)
    Tween(1.6, function(k)
        local a = math.sin(math.min(1, k * 1.6) * math.pi / 2) * (1 - k * k)
        At(glow, x, y, 110 + 50 * k)
        glow:SetAlpha(0.7 * a)
        Turn(r1, 8, 60, k * 1.1)
        At(r1, x, y, 300 * EaseOut(math.min(1, k * 2)))
        r1:SetAlpha(0.75 * a)
        Turn(r2, 8, 60, 0.26 - k * 0.7)
        At(r2, x, y, 220 * EaseOut(math.min(1, k * 2.5)))
        r2:SetAlpha(0.55 * a)
    end)
    for _ = 1, 24 do
        After(math.random() * 0.7, function()
            Burst(1, math.random(16, W - 16), -8, 3, 24, { col = 1, add = true, size = 16, g = 120, up = -50, life = 1.5,
                color = { 1, 0.85, 0.4 } })
        end)
    end
end
-- lost: the light goes out of it, and grit trickles down
local function Gloom()
    local dim = Tex(fx, WHITE8, "BACKGROUND")
    dim:SetAllPoints(stage)
    dim:SetVertexColor(0.07, 0.02, 0.02)
    Tween(0.8, function(k) dim:SetAlpha(0.5 * EaseOut(k)) end)
    for _ = 1, 16 do
        After(math.random() * 0.8, function()
            Burst(1, math.random(10, W - 10), -6, 0, 12, { size = 9, g = 340, up = -30, life = 1.2, color = { 0.55, 0.5, 0.45 } })
        end)
    end
end

local function Finish(won, delay)
    if not cur or cur.done then return end
    cur.done = true
    Send(string.format("treatgame^%d^%d^%d", cur.id, cur.nonce, won and 1 or 0))
    if won then After(0.55, Flourish) else Gloom() end
    After(delay or (won and 2.2 or 1.6), function() panel:Hide() end)
end

panel:SetScript("OnHide", function()
    Clear()
    cur = nil
end)

-- the panel's own clock: particles, shakes, timers, then the game's tick
panel:SetScript("OnUpdate", function(self, dt)
    local now = GetTime()
    for i = #timers, 1, -1 do
        if now >= timers[i][1] then
            local fn = tremove(timers, i)[2]
            fn()
            if not panel:IsShown() then return end
        end
    end
    for i = #tweens, 1, -1 do
        local tw = tweens[i]
        local k = math.min(1, (now - tw[1]) / tw[2])
        if k >= 1 then tremove(tweens, i) end
        tw[3](k)
        if not panel:IsShown() then return end
    end
    local amb = DnDGame_Ambient
    if amb and amb.list then
        local A = amb.def
        for _, p in ipairs(amb.list) do
            if A.vy then                                   -- falling or rising, swaying as it goes
                p.y = p.y + p.vy * dt
                p.x = p.x + math.sin(now * 0.9 + p.ph) * (A.sway or 0) * dt
                if p.vy > 0 and p.y > H + 12 then p.y, p.x = -12, math.random(0, W) end
                if p.vy < 0 and p.y < -12 then p.y, p.x = H + 12, math.random(0, W) end
            else                                           -- drifting about where it is
                p.x = p.x + math.sin(now * 0.31 + p.ph) * A.drift * dt
                p.y = p.y + math.cos(now * 0.23 + p.ph * 1.7) * A.drift * dt
            end
            if p.x < -12 then p.x = W + 12 elseif p.x > W + 12 then p.x = -12 end
            local w = p.size
            if A.flutter then w = w * math.max(0.15, math.abs(math.cos(now * 2.2 + p.ph))) end
            At(p.t, p.x, p.y, w, p.size)
            if A.flicker then p.t:SetAlpha(p.a * (0.5 + 0.5 * math.sin(now * (1.3 + p.ph % 1.5) + p.ph))) end
        end
    end
    local down = IsMouseButtonDown and IsMouseButtonDown("LeftButton")
    if down and not panel.wasDown and cur and not cur.done and MouseIsOver and MouseIsOver(stage) then
        local cx, cy = GetCursorPosition()
        local sc = stage:GetEffectiveScale()
        local rx, ry = cx / sc - (stage:GetLeft() or 0), (stage:GetTop() or 0) - cy / sc
        local r = Kit4(fx, 62, "OVERLAY", true)
        r:SetVertexColor(1, 0.92, 0.75)
        Tween(0.35, function(k)
            if k >= 1 then r:Hide() return end
            At(r, rx, ry, 10 + 34 * EaseOut(k))
            r:SetAlpha(0.6 * (1 - k))
        end)
    end
    panel.wasDown = down
    for i = #parts, 1, -1 do
        local p = parts[i]
        p.life = p.life + dt
        if p.life >= p.max then
            p.t:Hide()
            tremove(parts, i)
        else
            p.vy = p.vy + p.g * dt
            p.x, p.y = p.x + p.vx * dt, p.y + p.vy * dt
            local k = p.life / p.max
            At(p.t, p.x, p.y, p.size * (1 + p.grow * k))
            p.t:SetAlpha(1 - k * k)
        end
    end
    local sx, sy = 0, 0
    if now < shakeUntil then
        local k = (shakeUntil - now) * shakeAmp * 10
        sx, sy = (math.random() - 0.5) * k, (math.random() - 0.5) * k
    end
    stage:ClearAllPoints()
    stage:SetPoint("TOP", sx, -64 + sy)
    if cur and cur.tick then cur.tick(dt, now) end
end)

local function CursorOnStage()
    local x, y = GetCursorPosition()
    local s = stage:GetEffectiveScale()
    return x / s - (stage:GetLeft() or 0), (stage:GetTop() or 0) - y / s
end

-- ------------------------------------------------------------------ geode / ice: crack it open
local BREAK = {
    geode = { sheet = "geode.tga", hits = 6, size = 230, hit = "game_rock_hit", brk = "game_rock_break",
        extra = "game_crystal", chips = 0, inner = 2, glow = { 0.75, 0.45, 1 }, title = "A Geode",
        hint = "Click the stone to crack it open." },
    ice = { sheet = "ice.tga", hits = 5, size = 230, hit = "game_ice_hit", brk = "game_ice_break", chips = 1, inner = 1,
        glow = { 0.6, 0.85, 1 }, frozen = true, title = "Frozen in the Ice", hint = "Click the ice to chip it away." },
}

local function StartBreak(def)
    local cx, cy = W / 2, H / 2 + 6
    local glow = Tex(stage, G .. "bits.tga", "BACKGROUND")
    Cell(glow, 4, 4, 14)
    glow:SetBlendMode("ADD")
    glow:SetVertexColor(unpack(def.glow))
    glow:SetAlpha(0)
    At(glow, cx, cy, 300)
    local icon
    if def.frozen then                                    -- the find, seen through the clear middle of the ice
        icon = Tex(stage, ItemIcon(cur.item), "BORDER")
        At(icon, cx, cy - 4, 58)
        icon:SetAlpha(0.8)
        icon:SetVertexColor(0.7, 0.85, 1)
    end
    local rock = Tex(stage, G .. def.sheet, "ARTWORK")
    Cell(rock, 4, 2, 0)
    At(rock, cx, cy, def.size)
    local hits, pop, halves = 0, 0, nil
    cur.tick = function(dt)
        if pop > 0 then
            pop = math.max(0, pop - dt * 6)
            At(rock, cx, cy, def.size * (1 + 0.05 * pop))
        end
        if halves then
            halves.t = halves.t + dt
            local k = math.min(1, halves.t / 0.45)
            local e = 1 - (1 - k) * (1 - k)
            for i, h in ipairs(halves) do
                local dir = i == 1 and -1 or 1
                local drop = def.frozen and (halves.t * halves.t * 260) or 0
                At(h, cx + dir * 72 * e, cy + drop, def.size * (def.frozen and 1 or 0.9))
                if def.frozen then h:SetAlpha(math.max(0, 1 - halves.t)) end
            end
            glow:SetAlpha(math.min(0.9, halves.t * 2))
        end
    end
    stage:SetScript("OnMouseDown", function()
        if halves or cur.done then return end
        hits = hits + 1
        local mx, my = CursorOnStage()
        pop = 1
        if hits < def.hits then
            Cell(rock, 4, 2, math.min(5, hits))
            Shake(0.6 + hits * 0.15, 0.18)
            Burst(4 + hits, mx, my, def.chips, 160, { size = 22 })
            Sfx(def.hit, "igQuestLogAbandonQuest")
            if hits >= def.hits - 2 then glow:SetAlpha(0.15 * (hits - def.hits + 3)) end
            return
        end
        -- open!
        rock:Hide()
        Shake(2, 0.3)
        Sfx(def.brk, "igQuestListComplete")
        if def.extra then After(0.15, function() Sfx(def.extra) end) end
        halves = { t = 0 }
        for k = 6, 7 do
            local h = Tex(stage, G .. def.sheet, "ARTWORK")
            Cell(h, 4, 2, k)
            At(h, cx, cy, def.size)
            tinsert(halves, h)
        end
        Burst(14, cx, cy, def.chips, 260, { size = 26 })
        Burst(10, cx, cy, def.inner, 200, { size = 18 })
        Burst(8, cx, cy, 3, 140, { col = 1, add = true, size = 34, g = 0, up = 0, life = 0.9, color = def.glow })
        After(0.55, function()
            local ic = icon or Tex(stage, ItemIcon(cur.item), "OVERLAY")
            ic:SetDrawLayer("OVERLAY")
            ic:SetVertexColor(1, 1, 1)
            ic:SetAlpha(1)
            local t0 = GetTime()
            local base = cur.tick
            cur.tick = function(dt, now)
                base(dt, now)
                local k = math.min(1, (now - t0) / 0.5)
                At(ic, cx, cy - 10 - 40 * k, 50 + 14 * k)
            end
            Burst(6, cx, cy - 50, 3, 90, { col = 1, add = true, size = 30, g = 0, up = 0, life = 1.0 })
            Sfx("game_reveal", "LOOTWINDOWCOINSOUND")
            Finish(true, 1.8)
        end)
    end)
end

-- ------------------------------------------------------------------ dig: brush the snow away
-- (the art is snow on frozen ground; anywhere but Dun Morogh it's tinted to earth)
local function StartDig()
    local snowy = not GetZoneText or GetZoneText() == "Dun Morogh"
    local soil = not snowy and { 0.62, 0.46, 0.3 } or nil
    local bg = Tex(stage, G .. "dig.tga", "BACKGROUND")
    bg:SetTexCoord(0, 1, 0, 0.5)
    At(bg, W / 2, H / 2, W, 200)
    if soil then
        bg:SetVertexColor(1, 0.82, 0.62)
        hint:SetText("|cffc8b890Hold the left mouse button and brush the earth away.|r")
    end
    local icon = Tex(stage, ItemIcon(cur.item), "BORDER")
    At(icon, W / 2, H / 2, 54)
    local clumps, total = {}, 0
    for gy = 0, 5 do
        for gx = 0, 10 do
            local c = Tex(stage, G .. "dig.tga", "ARTWORK")
            local k = math.random(0, 3)
            c:SetTexCoord(k / 4, (k + 1) / 4, 0.5, 0.75)
            if soil then c:SetVertexColor(soil[1], soil[2], soil[3]) end
            local x, y = 10 + gx * 38 + math.random(-6, 6), 60 + gy * 36 + math.random(-6, 6)
            local s = math.random(58, 72)
            At(c, x, y, s)
            tinsert(clumps, { t = c, x = x, y = y, a = 1 })
            total = total + 1
        end
    end
    local down, lastDig, done = false, 0, false
    stage:SetScript("OnMouseDown", function() down = true end)
    stage:SetScript("OnMouseUp", function() down = false end)
    cur.tick = function(dt, now)
        if done or not down then return end
        local mx, my = CursorOnStage()
        local brushed, left = false, 0
        for _, c in ipairs(clumps) do
            if c.a > 0 then
                local d = math.sqrt((c.x - mx) ^ 2 + (c.y - my) ^ 2)
                if d < 34 then
                    c.a = math.max(0, c.a - dt * 3.2 * (1 - d / 40))
                    c.t:SetAlpha(c.a)
                    brushed = true
                    if c.a == 0 then c.t:Hide() end
                end
                left = left + c.a
            end
        end
        if brushed and now - lastDig > 0.32 then
            lastDig = now
            Sfx("game_dig")
            Burst(2, mx, my, 3, 70, { col = 0, size = 30, g = 120, up = 40, life = 0.7, grow = 0.8, color = soil })
        end
        -- the middle uncovered (or most of it all): the rest blows away
        local middle = 0
        for _, c in ipairs(clumps) do
            if c.a > 0 and math.abs(c.x - W / 2) < 60 and math.abs(c.y - H / 2) < 50 then middle = middle + c.a end
        end
        if middle < 0.6 or left / total < 0.25 then
            done = true
            for _, c in ipairs(clumps) do
                if c.a > 0 then
                    local start = c.a
                    local t0 = now
                    c.fade = function(n) c.t:SetAlpha(math.max(0, start * (1 - (n - t0) / 0.5))) end
                end
            end
            local t0 = now
            cur.tick = function(_, n)
                for _, c in ipairs(clumps) do if c.fade then c.fade(n) end end
                local k = math.min(1, (n - t0) / 0.5)
                At(icon, W / 2, H / 2 - 30 * k, 54 + 12 * k)
            end
            Burst(8, W / 2, H / 2, 3, 120, { col = 1, add = true, size = 30, g = 0, up = 0, life = 1.0 })
            Sfx("game_secret", "igQuestListComplete")
            Finish(true, 1.9)
        end
    end
end

-- ------------------------------------------------------------------ runes: repeat the sequence
local function StartRunes()
    local n = cur.level == 0 and 3 or 5
    local seq = {}
    for i = 1, n do
        local r
        repeat r = math.random(1, 5) until r ~= seq[i - 1]
        seq[i] = r
    end
    local stones, lit = {}, {}
    for i = 1, 5 do
        local x = 44 + (i - 1) * 78
        local y = H / 2 + (i % 2 == 0 and 12 or -6)
        local s = Tex(stage, G .. "runes.tga", "ARTWORK")
        Cell(s, 4, 4, i - 1)
        At(s, x, y, 104)
        local l = Tex(stage, G .. "runes.tga", "OVERLAY")
        Cell(l, 4, 4, i + 4)
        At(l, x, y, 104)
        l:SetAlpha(0)
        stones[i], lit[i] = { x = x, y = y }, l
    end
    local tries, pos, mode, fade = 3, 1, "watch", {}
    local function Light(i, dur)
        lit[i]:SetAlpha(1)
        fade[i] = GetTime() + (dur or 0.45)
        -- each stone's chime (tools/make_tuning_sounds.py: D F A B D, the ocarina's five notes)
        if not (DnD_API and DnD_API.Muted and DnD_API.Muted()) then
            PlaySoundFile("Interface\\AddOns\\DnD\\sounds\\tune\\rune_" .. i .. ".ogg")
        end
    end
    local function Status()
        status:SetText((mode == "watch" and "|cffc8b890Watch...|r" or "|cffffd100Your turn|r") ..
            "   |cff9a8a70tries: " .. string.rep("|cff80d8ff*|r", tries) .. "|r")
    end
    local function Play()
        mode, pos = "watch", 1
        Status()
        for k, r in ipairs(seq) do After(0.5 + (k - 1) * 0.75, function() Light(r, 0.5) end) end
        After(0.5 + n * 0.75, function() mode = "input" Status() end)
    end
    cur.tick = function(dt, now)
        for i = 1, 5 do
            if fade[i] and now > fade[i] then
                local a = math.max(0, lit[i]:GetAlpha() - dt * 4)
                lit[i]:SetAlpha(a)
                if a == 0 then fade[i] = nil end
            end
        end
    end
    stage:SetScript("OnMouseDown", function()
        if mode ~= "input" or cur.done then return end
        local mx, my = CursorOnStage()
        local hit
        for i, s in ipairs(stones) do
            if math.abs(mx - s.x) < 32 and math.abs(my - s.y) < 46 then hit = i end
        end
        if not hit then return end
        Light(hit, 0.3)
        if hit == seq[pos] then
            pos = pos + 1
            if pos > n then
                mode = "done"
                status:SetText("|cff80ff80The runes answer.|r")
                After(0.4, function()
                    for i = 1, 5 do Light(i, 1.2) end
                    Sfx("game_solved", "igQuestListComplete")
                    for i = 1, 5 do Burst(3, stones[i].x, stones[i].y - 20, 3, 80, { col = 1, add = true, size = 26, g = 0, up = 0, color = { 0.5, 0.9, 1 } }) end
                end)
                After(1.4, function() Sfx("game_secret") end)
                Finish(true, 2.6)
            end
            return
        end
        tries = tries - 1
        Shake(0.8, 0.25)
        Sfx("game_wrong", "igQuestFailed")
        if tries <= 0 then
            mode = "done"
            status:SetText("|cffff6060The light fades from the stones.|r")
            Finish(false, 1.8)
        else
            mode = "watch"
            Status()
            After(0.9, Play)
        end
    end)
    Play()
end

-- ------------------------------------------------------------------ song: find (or remember) the stone's four-note air
-- The melody belongs to the treat (worked out from its id, so it's the same every time and for everyone). Level 0:
-- you learned the air somewhere - the stones play it first and you play it back. Level 1: you don't know it - six
-- attempts, and after each one every note is marked: green = right note, right place; amber = in the air, but
-- elsewhere; grey = not in it.
local function SongMelody(id)
    local m, s = {}, (id * 7919 + 13) % 3125
    for i = 1, 4 do
        m[i] = s % 5 + 1
        s = math.floor(s / 5)
    end
    if m[1] == m[2] and m[2] == m[3] and m[3] == m[4] then m[4] = m[4] % 5 + 1 end      -- never one note four times
    return m
end
local function StartSong()
    local NOTE = { "D", "F", "A", "B", "d" }
    local mel = SongMelody(cur.id)
    local n = #mel
    DnDGame_SongMelody = function() return mel end           -- (for tools/smoke_treat_games.py)
    local knows = cur.level == 0
    local stones, lit = {}, {}
    for i = 1, 5 do
        local x = 44 + (i - 1) * 78
        local y = H / 2 + (i % 2 == 0 and 12 or -6)
        local s = Tex(stage, G .. "runes.tga", "ARTWORK")
        Cell(s, 4, 4, i - 1)
        At(s, x, y, 104)
        local l = Tex(stage, G .. "runes.tga", "OVERLAY")
        Cell(l, 4, 4, i + 4)
        At(l, x, y, 104)
        l:SetAlpha(0)
        stones[i], lit[i] = { x = x, y = y }, l
    end
    local tries, mode, fade, entry, history = knows and 3 or 6, "input", {}, {}, {}
    local function Light(i, dur)
        lit[i]:SetAlpha(1)
        fade[i] = GetTime() + (dur or 0.45)
        if not (DnD_API and DnD_API.Muted and DnD_API.Muted()) then
            PlaySoundFile("Interface\\AddOns\\DnD\\sounds\\tune\\rune_" .. i .. ".ogg")
        end
    end
    local function Status()
        local shown = ""
        for k = 1, n do
            shown = shown .. (entry[k] and ("|cffffffff" .. NOTE[entry[k]] .. "|r ") or "|cff5a5248_|r ")
        end
        status:SetText((mode == "watch" and "|cffc8b890Listen...|r   " or "") .. shown ..
            "  |cff9a8a70tries: " .. string.rep("|cff80d8ff*|r", tries) .. "|r")
    end
    local function Demo()
        mode, entry = "watch", {}
        Status()
        for k, r in ipairs(mel) do After(0.5 + (k - 1) * 0.7, function() Light(r, 0.5) end) end
        After(0.5 + n * 0.7, function() mode = "input" Status() end)
    end
    local function Judge()
        local exact, left, marks = 0, {}, {}
        for k = 1, n do
            if entry[k] == mel[k] then
                exact = exact + 1
                marks[k] = "|cff60ff60"
            else
                left[mel[k]] = (left[mel[k]] or 0) + 1
            end
        end
        for k = 1, n do
            if not marks[k] then
                if (left[entry[k]] or 0) > 0 then
                    left[entry[k]] = left[entry[k]] - 1
                    marks[k] = "|cffffc040"
                else
                    marks[k] = "|cff707070"
                end
            end
        end
        if exact == n then
            mode = "done"
            status:SetText("|cff80ff80The stones take up the air.|r")
            After(0.4, function()
                for i = 1, 5 do Light(i, 1.2) end
                Sfx("game_solved", "igQuestListComplete")
                for i = 1, 5 do Burst(3, stones[i].x, stones[i].y - 20, 3, 80, { col = 1, add = true, size = 26, g = 0, up = 0, color = { 0.5, 0.9, 1 } }) end
            end)
            After(1.4, function() Sfx("game_secret") end)
            Finish(true, 2.6)
            return
        end
        local line = ""
        for k = 1, n do line = line .. marks[k] .. NOTE[entry[k]] .. "|r" end
        tinsert(history, line)
        hint:SetText(table.concat(history, "   "))
        tries = tries - 1
        Shake(0.8, 0.25)
        Sfx("game_wrong", "igQuestFailed")
        if tries <= 0 then
            mode = "done"
            status:SetText("|cffff6060The stones fall silent.|r")
            Finish(false, 1.8)
        elseif knows then
            After(0.9, Demo)
        else
            mode, entry = "input", {}
            Status()
        end
    end
    cur.tick = function(dt, now)
        for i = 1, 5 do
            if fade[i] and now > fade[i] then
                local a = math.max(0, lit[i]:GetAlpha() - dt * 4)
                lit[i]:SetAlpha(a)
                if a == 0 then fade[i] = nil end
            end
        end
    end
    stage:SetScript("OnMouseDown", function()
        if mode ~= "input" or cur.done then return end
        local mx, my = CursorOnStage()
        local hit
        for i, s in ipairs(stones) do
            if math.abs(mx - s.x) < 32 and math.abs(my - s.y) < 46 then hit = i end
        end
        if not hit then return end
        Light(hit, 0.3)
        tinsert(entry, hit)
        Status()
        if #entry == n then
            mode = "judge"
            After(0.35, Judge)
        end
    end)
    if knows then
        hint:SetText("|cffc8b890You know this air. Listen, then play it back.|r")
        Demo()
    else
        hint:SetText("|cffc8b890Find the four-note air.  |cff60ff60Green|r: right note, right place.  |cffffc040Amber|r: right note, elsewhere.|r")
        Status()
    end
end

-- ------------------------------------------------------------------ lock: set the pins
local function StartLock()
    local s = 400 / 512                                   -- the plate's scale on screen
    local plateX, plateY = W / 2, H / 2 - 10
    local plate = Tex(stage, G .. "lock.tga", "BACKGROUND")
    plate:SetTexCoord(0, 1, 0, 0.5)
    At(plate, plateX, plateY, 512 * s, 256 * s)
    local left, top = plateX - 256 * s, plateY - 128 * s
    local band = Tex(stage, G .. "lock.tga", "OVERLAY")
    band:SetTexCoord(0.125, 1, 0.625, 0.75)
    band:SetBlendMode("ADD")
    At(band, plateX, top + 172 * s, 448 * s, 64 * s)
    local period = cur.level == 0 and 1.7 or 1.1
    local tol = cur.level == 0 and 6 or 4
    local amp = 14
    local aligned = 134 - 96                              -- pin top below the plate top when its gap is on the line
    local pins = {}
    for i = 1, 4 do
        local p = Tex(stage, G .. "lock.tga", "ARTWORK")
        p:SetTexCoord(0, 0.125, 0.5, 1)
        pins[i] = { t = p, x = left + (128 + (i - 1) * 86) * s, off = aligned - amp, set = false, phase = math.random() * 6.28 }
    end
    local pick = Tex(stage, G .. "lock.tga", "OVERLAY")
    pick:SetTexCoord(0.125, 1, 0.5, 0.625)
    local picks, active, t = 3, 1, 0
    -- (for the offline smoke test, tools-side: is the active pin's gap on the line right now?)
    DnDGame_LockAligned = function(k) local p = pins[active] return p and math.abs(p.off - aligned) <= tol * (k or 0.6) end
    local function Status()
        status:SetText("|cff9a8a70picks: " .. string.rep("|cffd0d0e0/|r ", picks) .. "|r")
    end
    Status()
    cur.tick = function(dt, now)
        t = t + dt
        band:SetAlpha(0.35 + 0.25 * math.sin(now * 5))
        for i, p in ipairs(pins) do
            if not p.set then
                if i == active then
                    p.off = aligned + amp * math.sin(t * 6.283 / period + p.phase)
                    p.t:SetVertexColor(1, 1, 1)
                else
                    p.off = aligned - amp
                    p.t:SetVertexColor(0.6, 0.6, 0.6)
                end
            end
            p.t:ClearAllPoints()
            p.t:SetPoint("TOPLEFT", stage, "TOPLEFT", p.x - 32 * s, -(top + p.off))
            p.t:SetWidth(64 * s)
            p.t:SetHeight(256 * s)
        end
        local ap = pins[math.min(active, 4)]
        At(pick, ap.x - 216 * s, top + 236 * s, 448 * s, 64 * s)        -- the hook (x 440 of 448) under the pin
    end
    stage:SetScript("OnMouseDown", function()
        if cur.done or active > 4 then return end
        local p = pins[active]
        if math.abs(p.off - aligned) <= tol then
            p.set, p.off = true, aligned
            p.t:SetVertexColor(1, 0.92, 0.6)
            Sfx("game_pin", "igMainMenuOptionCheckBoxOn")
            Burst(3, p.x, top + 134, 3, 60, { col = 3, add = true, size = 14, g = 0, up = 0, life = 0.4 })
            active = active + 1
            t = 0
            if active > 4 then
                status:SetText("|cff80ff80Click.|r")
                After(0.25, function()
                    Sfx("game_unlock", "igQuestListComplete")
                    Shake(0.7, 0.2)
                    plate:SetVertexColor(1.15, 1.1, 0.9)
                end)
                After(0.9, function() Sfx("game_reveal") end)
                Finish(true, 1.8)
            end
            return
        end
        picks = picks - 1
        Shake(1, 0.25)
        Sfx("game_pick_snap", "igQuestFailed")
        Burst(5, p.x - 20, top + 236 * s, 1, 120, { size = 12, color = { 0.8, 0.8, 0.85 } })
        Status()
        if picks <= 0 then
            status:SetText("|cffff6060Your last pick snaps in the lock.|r")
            Finish(false, 1.8)
        end
    end)
end

-- ------------------------------------------------------------------ tune: the singing crystals
-- Each crystal sings with the root; off its interval the shared overtones beat (a wobble), true it rings still.
-- The tones are pre-rendered (tools/make_tuning_sounds.py): tune_<voice>_<k>.ogg, k = 9 + (dial - target) steps.
local TUNE = "Interface\\AddOns\\DnD\\sounds\\tune\\"
local function TuneButton(i, up)
    local key = i .. (up and "u" or "d")
    local b = tuneButtons[key]
    if not b then
        b = CreateFrame("Button", nil, stage, up and "UIPanelScrollUpButtonTemplate" or "UIPanelScrollDownButtonTemplate")
        b:SetFrameLevel(stage:GetFrameLevel() + 6)
        tuneButtons[key] = b
    end
    return b
end

local function StartTune()
    local voices = cur.level == 0 and { "fifth", "octave" } or { "fifth", "octave", "third" }
    local sheetCell = { fifth = 1, octave = 2, third = 3 }
    local n = #voices
    local function Muted() return DnD_API and DnD_API.Muted and DnD_API.Muted() end
    local lastPlay, queued = 0, nil
    local function Play(file)
        if Muted() then return end
        local now = GetTime()
        if now - lastPlay < 0.3 then queued = file return end   -- one at a time, or the wobbles smear together
        lastPlay, queued = now, nil
        PlaySoundFile(TUNE .. file .. ".ogg")
    end
    -- the root, on the left
    local rx, cy = 62, H / 2 + 10
    local root = Tex(stage, G .. "tune.tga", "ARTWORK")
    Cell(root, 4, 2, 0)
    At(root, rx, cy, 128)
    local rootLit = Tex(stage, G .. "tune.tga", "OVERLAY")
    Cell(rootLit, 4, 2, 4)
    At(rootLit, rx, cy, 128)
    rootLit:SetAlpha(0)
    local crystals = {}
    for i, v in ipairs(voices) do
        local x = 150 + (i - 1) * (250 / math.max(1, n - 1)) * (n > 1 and 1 or 0)
        if n == 2 then x = 180 + (i - 1) * 150 end
        local dark = Tex(stage, G .. "tune.tga", "ARTWORK")
        Cell(dark, 4, 2, sheetCell[v])
        At(dark, x, cy, 128)
        local lit = Tex(stage, G .. "tune.tga", "OVERLAY")
        Cell(lit, 4, 2, sheetCell[v] + 4)
        At(lit, x, cy, 128)
        lit:SetAlpha(0)
        local target = math.random(3, 9)
        local pos
        repeat pos = math.random(0, 12) until math.abs(pos - target) >= 2
        local c = { voice = v, x = x, target = target, pos = pos, lit = lit, notches = {} }
        for k = 0, 12 do                                   -- the dial's scale: 13 notches up the crystal's side
            local d = Tex(stage, G .. "bits.tga", "OVERLAY")
            Cell(d, 4, 4, 15)
            At(d, x + 52, cy + 60 - k * 10, 10)
            c.notches[k] = d
        end
        crystals[i] = c
        local function Nudge(dir)
            if cur.done then return end
            c.pos = math.max(0, math.min(12, c.pos + dir))
            Play("tune_" .. v .. "_" .. (9 + c.pos - c.target))
        end
        c.nudge = Nudge
        local up, dn = TuneButton(i, true), TuneButton(i, false)
        up:ClearAllPoints() up:SetPoint("CENTER", stage, "TOPLEFT", x + 52, -(cy - 82))
        dn:ClearAllPoints() dn:SetPoint("CENTER", stage, "TOPLEFT", x + 52, -(cy + 82))
        up:SetScript("OnClick", function() Nudge(1) end)
        dn:SetScript("OnClick", function() Nudge(-1) end)
        up:Show() dn:Show()
    end
    -- the panel's tests: what's true right now (the offline smoke test reads it too)
    DnDGame_Tune = crystals
    local solvedAt, done = nil, false
    stage:EnableMouseWheel(true)
    local function Hovered()
        local mx, my = CursorOnStage()
        if math.abs(mx - rx) < 40 and math.abs(my - cy) < 60 then return "root" end
        for _, c in ipairs(crystals) do
            if math.abs(mx - c.x) < 40 and math.abs(my - cy) < 60 then return c end
        end
    end
    stage:SetScript("OnMouseWheel", function(_, delta)
        local c = Hovered()
        if type(c) == "table" then c.nudge(delta > 0 and 1 or -1) end
    end)
    stage:SetScript("OnMouseDown", function()
        local c = Hovered()
        if c == "root" then
            Play("tune_root")
            rootLit:SetAlpha(1)
        elseif c then
            Play("tune_" .. c.voice .. "_" .. (9 + c.pos - c.target))
        end
    end)
    cur.tick = function(dt, now)
        if queued and now - lastPlay >= 0.3 then Play(queued) end
        rootLit:SetAlpha(math.max(done and 1 or 0.35, rootLit:GetAlpha() - dt * 1.5))
        local allTrue = true
        for _, c in ipairs(crystals) do
            local off = math.abs(c.pos - c.target)
            if off == 0 then
                c.lit:SetAlpha(0.95)                       -- true: a steady ring
            else
                allTrue = false
                -- the glow beats like the sound does: slow when close, a nervous flicker when far
                local rate = math.min(9, off * 1.6)
                c.lit:SetAlpha(0.15 + 0.35 * (0.5 + 0.5 * math.sin(now * rate * 6.283)))
            end
            for k, d in pairs(c.notches) do
                d:SetAlpha(k == c.pos and 1 or 0.18)
                d:SetVertexColor(k == c.pos and 1 or 0.8, k == c.pos and 0.85 or 0.8, k == c.pos and 0.4 or 0.8)
            end
        end
        if done then return end
        if allTrue then
            solvedAt = solvedAt or now
            if now - solvedAt > 0.9 then                   -- hold it a moment so the last one is heard ringing true
                done = true
                for _, b in pairs(tuneButtons) do b:Hide() end
                status:SetText("|cff80ff80The stones sing as one.|r")
                if not Muted() then PlaySoundFile(TUNE .. "tune_chord.ogg") end
                for _, c in ipairs(crystals) do
                    Burst(5, c.x, cy - 40, 3, 90, { col = 1, add = true, size = 28, g = 0, up = 0, life = 1.2 })
                end
                Burst(5, rx, cy - 40, 3, 90, { col = 1, add = true, size = 28, g = 0, up = 0, life = 1.2 })
                After(0.4, function() Sfx("game_solved") end)
                Finish(true, 3.2)
            end
        else
            solvedAt = nil
        end
    end
    status:SetText("|cffc8b890Click a crystal to hear it with the root (left). Turn it until the wobble stops.|r")
end

-- ------------------------------------------------------------------ open one
local GAMES = {
    geode = { function() StartBreak(BREAK.geode) end, BREAK.geode.title, BREAK.geode.hint },
    ice = { function() StartBreak(BREAK.ice) end, BREAK.ice.title, BREAK.ice.hint },
    dig = { StartDig, "Something Buried", "Hold the left mouse button and brush the snow away." },
    runes = { StartRunes, "The Runes Answer", "Watch the runes light up, then touch them in the same order." },
    lock = { StartLock, "A Lock", "Click when the moving pin's gap lines up with the gold line." },
    tune = { StartTune, "The Singing Stones", "Arrows or mouse wheel to tune. Click the left crystal to hear the root alone." },
    song = { StartSong, "The Stone's Song", "" },
}

-- the rest of the games (DnDGames2.lua) draw with the same kit and register themselves here
DnDGameKit = {
    W = W, H = H, G = G, stage = stage, fx = fx, panel = panel, status = status, hint = hint, title = title,
    Tex = Tex, At = At, Cell = Cell, ItemIcon = ItemIcon, Burst = Burst, After = After, Shake = Shake, Sfx = Sfx,
    Finish = Finish, CursorOnStage = CursorOnStage, Tween = Tween, EaseOut = EaseOut, EaseBack = EaseBack, Turn = Turn,
    Kit4 = Kit4,
    Cur = function() return cur end,
    OnClear = function(fn) tinsert(clearHooks, fn) end,
}
function DnD_RegisterGame(kind, start, name, how)
    GAMES[kind] = { start, name, how }
end

-- each game's scene (tools/make_game_backdrops.py: backdrops1-4.tga, four scenes a sheet, 2 x 2): weathered planks, an
-- iron plate, flagstones, earth / snow, a lake, under the water, a night sky / a cliff, a cellar, leather, a forge / bark,
-- a hide, carved stone, a workbench
local SCENE = { planks = 0, ironplate = 1, flagstones = 2, earth = 3, snow = 4, lake = 5, underwater = 6, nightsky = 7,
    cliff = 8, cellar = 9, leather = 10, forge = 11, bark = 12, hide = 13, carved = 14, workbench = 15 }
local BACKDROPS = {
    cipher = "workbench", climb = "cliff", crates = "planks", dial = "ironplate", dig = "snow", dive = "underwater",
    drum = "hide", dye = "leather", fish = "lake", floor = "flagstones", forge = "forge", geode = "workbench",
    ice = "snow", knots = "leather", lock = "planks", maze = "cellar", mirror = "carved", mosaic = "carved",
    pairs = "leather", pan = "earth", pipes = "flagstones", pour = "workbench", pry = "planks", rats = "cellar",
    runes = "flagstones", scales = "leather", shards = "carved", shells = "earth", sift = "earth", slide = "leather",
    sling = "cliff", smoke = "bark", sneak = "cellar", song = "flagstones", stack = "cliff", stars = "nightsky",
    sticks = "earth", tracks = "snow", tune = "carved", wards = "carved", wire = "ironplate",
}
-- each scene's own life, drawn between it and the game: kit4 cell, how many, sizes, and how they move (vy: fall / rise
-- at a speed in that range, swaying; else drift about), a band of the stage they keep to (top, bottom: 0-1)
local MOTES = { cell = 58, n = 9, size = { 6, 12 }, drift = 5, add = true, alpha = 0.35, flicker = true }
local AMBIENT = {
    snow = { cell = 56, n = 24, size = { 4, 10 }, vy = { 12, 28 }, sway = 16, alpha = 0.8 },
    forge = { cell = 57, n = 16, size = { 6, 14 }, vy = { -55, -25 }, sway = 14, add = true, alpha = 0.9, flicker = true },
    underwater = { cell = 35, n = 10, size = { 4, 10 }, vy = { -40, -16 }, sway = 10, alpha = 0.6 },
    nightsky = { cell = 59, n = 8, size = { 12, 20 }, drift = 10, add = true, alpha = 0.8, flicker = true, band = { 0.6, 0.95 } },
    cellar = { cell = 58, n = 14, size = { 6, 12 }, drift = 6, add = true, alpha = 0.45, flicker = true },
    lake = { cell = 7, n = 6, size = { 30, 46 }, drift = 4, add = true, alpha = 0.5, flicker = true },
    bark = { cell = 63, n = 4, size = { 10, 15 }, vy = { 16, 28 }, sway = 30, alpha = 0.9, flutter = true },
    earth = { cell = 63, n = 3, size = { 9, 14 }, vy = { 14, 24 }, sway = 30, alpha = 0.8, flutter = true },
    cliff = { cell = 63, n = 2, size = { 9, 13 }, vy = { 18, 30 }, sway = 40, alpha = 0.8, flutter = true },
    flagstones = MOTES, carved = MOTES, workbench = MOTES, planks = MOTES, leather = MOTES, hide = MOTES, ironplate = MOTES,
}
local function DrawBackdrop(kind)
    local k = SCENE[BACKDROPS[kind] or ""]
    if not k then return end
    local t = Tex(backdrop, G .. "backdrops" .. (math.floor(k / 4) + 1), "BACKGROUND")
    Cell(t, 2, 2, k % 4)
    t:ClearAllPoints()
    t:SetAllPoints(backdrop)
    local A = AMBIENT[BACKDROPS[kind]]
    if not A then return end
    local list = {}
    local top, bottom = (A.band or { 0, 1 })[1] * H, (A.band or { 0, 1 })[2] * H
    for i = 1, A.n do
        local p = { t = Kit4(ambient, A.cell, "ARTWORK", A.add), x = math.random(0, W), y = math.random(top, bottom),
            size = math.random(A.size[1], A.size[2]), ph = math.random() * 6.283, a = A.alpha or 1 }
        if A.vy then p.vy = math.random(math.min(A.vy[1], A.vy[2]), math.max(A.vy[1], A.vy[2])) end
        p.t:SetAlpha(p.a)
        list[i] = p
    end
    DnDGame_Ambient = { def = A, list = list }
end
DnDGame_Backdrops = function() return BACKDROPS end      -- (for tools/preview_games.py and the smoke tests)

function DnD_TreatGame(id, kind, level, nonce, item)
    local g = GAMES[kind]
    if not g then return end
    -- a skill roll just went up: let the big d20 land first
    if DnD_LastTreatDice and GetTime() - DnD_LastTreatDice < 0.5 then
        DnD_LastTreatDice = nil
        local f = CreateFrame("Frame")
        local at = GetTime() + 2.7
        f:SetScript("OnUpdate", function(self)
            if GetTime() >= at then self:SetScript("OnUpdate", nil) DnD_TreatGame(id, kind, level, nonce, item) end
        end)
        return
    end
    panel:Hide()
    Clear()
    cur = { id = id, nonce = nonce, kind = kind, level = level, item = item }
    title:SetText(g[2])
    hint:SetText("|cffc8b890" .. g[3] .. "|r")
    panel:Show()
    Sfx("game_open", "igCharacterInfoOpen")
    DrawBackdrop(kind)
    g[1]()
end

-- testing: /dndgame <kind> [hard] (any kind in GAMES; DnDGames2.lua adds most of them) (no reward - the server ignores an unknown nonce)
SLASH_DNDGAME1 = "/dndgame"
SlashCmdList["DNDGAME"] = function(arg)
    local kind, hard = strsplit(" ", arg or "")
    DnD_TreatGame(0, kind ~= "" and kind or "geode", hard == "hard" and 1 or 0, 0, 118)
end
