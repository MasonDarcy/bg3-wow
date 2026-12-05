-- Rangefinders on the new client (benilla-bg3): BG3's shapes on the ground for the spell in hand. Point at a spell on
-- your bars and its range shows as a ring round you, and what it would cover as a template: a cone ahead of you, a line
-- through your target, a circle round you or round the target. Arm one (it waits for a click) and the template follows
-- the cursor - gold in range, red out of it. Wow.exe has no BG3_* functions, so there this file does nothing.
--
-- The shapes come from the spells' own tooltips, which say them in metres ("a 6 m radius", "a 5 m cone", "a 30 m
-- line", "within 4.5 m", "Range 18 m"; this server's metre is a yard), read once per spell from a hidden tooltip - so
-- every class's spells get them, and a new spell needs nothing here. The client draws them (BG3_GroundShape, the
-- benilla fork's bg3_ground.rs) draped over the terrain like WoW's own spell reticle.
if not BG3_ClientVersion or not BG3_GroundShape then return end

local LINE_WIDTH = 1.5                      -- a line spell's width (5e's 5 feet)
local CONE_ARC = math.rad(60)               -- the server's cones: 60 degrees ahead (Spell::SelectImplicitConeTargets)
local GOLD = { 1, 0.82, 0.38 }
local AREA = { 1, 0.5, 0.12 }
local FAR = { 1, 0.18, 0.12 }

local scan = CreateFrame("GameTooltip", "DnDShapeScan", UIParent, "GameTooltipTemplate")
local cache = {}

local function Num(s) return s and tonumber((s:gsub(",", "."))) end

-- what a spell covers, from its tooltip: { range = m or nil, kind = "disc" | "cone" | "line" | nil, size = m }
local function ShapeOf(id)
    if cache[id] ~= nil then return cache[id] end
    scan:SetOwner(UIParent, "ANCHOR_NONE")
    scan:ClearLines()
    scan:SetHyperlink("spell:" .. id)
    local parts = {}
    for i = 1, scan:NumLines() do
        local l = _G["DnDShapeScanTextLeft" .. i]
        if l and l:GetText() then table.insert(parts, l:GetText()) end
    end
    scan:Hide()
    local t = table.concat(parts, " ")
    local sh = { range = Num(t:match("Range (%d+[%.,]?%d*) m")) }
    local maxRange = select(9, GetSpellInfo(id))
    if not sh.range and maxRange and maxRange > 0 then sh.range = maxRange end
    local n = t:match("(%d+[%.,]?%d*) m cone")
    if n then sh.kind, sh.size = "cone", Num(n) end
    n = not sh.kind and t:match("(%d+[%.,]?%d*) m line")
    if n then sh.kind, sh.size = "line", Num(n) end
    n = not sh.kind and (t:match("(%d+[%.,]?%d*) m radius") or t:match("(%d+[%.,]?%d*)%-m radius") or
        t:match("(%d+[%.,]?%d*) m sphere") or t:match("(%d+[%.,]?%d*) m burst"))
    if n then sh.kind, sh.size = "disc", Num(n) end
    if not sh.kind then
        n = Num(t:match("within (%d+[%.,]?%d*) m of where you stood"))
        if n then sh.kind, sh.size, sh.self = "disc", n, true end
    end
    if not sh.kind and sh.range then
        n = Num(t:match("within (%d+[%.,]?%d*) m of it"))              -- round the target (Slow, Bane, Ice Knife)
        if n then sh.kind, sh.size = "disc", n end
    elseif not sh.kind then
        n = Num(t:match("within (%d+[%.,]?%d*) m"))                    -- round you (Thunderwave, Arms of Hadar...)
        if n then sh.kind, sh.size = "disc", n end
    end
    cache[id] = sh
    return sh
end

local function SpellIdOf(name)
    local link = name and GetSpellLink(name)
    return link and tonumber(link:match("spell:(%d+)"))
end

-- the spell the mouse is on (a button's tooltip), and the one armed (waiting for a click)
local armed
hooksecurefunc("UseAction", function(slot)
    local kind, id, _, spellId = GetActionInfo(slot)
    if kind == "spell" then
        armed = spellId or SpellIdOf(GetSpellName(id, BOOKTYPE_SPELL))
    end
end)
hooksecurefunc("CastSpellByName", function(name) armed = SpellIdOf(name) end)

local function Hovered()
    if not GameTooltip:IsShown() then return nil end
    local owner = GameTooltip:GetOwner()
    if owner and owner.action then
        local kind, id, _, spellId = GetActionInfo(owner.action)
        if kind == "spell" then return spellId or SpellIdOf(GetSpellName(id, BOOKTYPE_SPELL)) end
    end
    return SpellIdOf((GameTooltip:GetSpell()))
end

local function Dist(ax, ay, bx, by) return math.sqrt((ax - bx) ^ 2 + (ay - by) ^ 2) end
local function Put(id, kind, x, y, z, size, width, tox, toy, c, a)
    BG3_GroundShape(id, { kind = kind, x = x, y = y, z = z, radius = size, length = size, width = width,
        tox = tox, toy = toy, r = c[1], g = c[2], b = c[3], a = a })
end

local up = false
local function Clear()
    if up then BG3_GroundClear() up = false end
end

local function UnitAt(unit)
    local g = UnitExists(unit) and UnitGUID(unit)
    if not g then return nil end
    local x, y, z = BG3_GetUnitPosition(g)
    return x and { x, y, z }
end

local function Draw()
    local targeting = SpellIsTargeting and SpellIsTargeting()
    local id = targeting and armed or Hovered()
    if not id then return Clear() end
    local sh = ShapeOf(id)
    local px, py, pz = BG3_GetPlayerPosition()
    if not px or (px == 0 and py == 0) then return Clear() end
    local drew = {}
    -- the range: a ring round you (not for a cone: it's aimed at a spot only for its direction)
    if sh.range and sh.range > 0 and sh.kind ~= "cone" then
        Put("range", "ring", px, py, pz, sh.range, nil, nil, nil, GOLD, 0.7)
        drew.range = true
    end
    -- where the spell would land: the cursor while armed (or the creature under it), else your target
    local at
    if targeting then
        at = UnitAt("mouseover")
        if not at then
            local cx, cy, cz = BG3_GetCursorWorldPosition()
            if cx then at = { cx, cy, cz } end
        end
    elseif sh.range then
        at = UnitAt("target")
    end
    local c, a = AREA, 0.75
    if at and sh.range and Dist(px, py, at[1], at[2]) > sh.range + 0.5 then c, a = FAR, 0.6 end
    if sh.kind == "cone" then
        -- ahead of you: the way you face (or toward the cursor while you aim)
        local f = GetPlayerFacing() or 0
        local tx, ty = px + math.cos(f) * 10, py + math.sin(f) * 10
        if at then tx, ty = at[1], at[2] end
        Put("area", "cone", px, py, pz, sh.size, 2 * sh.size * math.tan(CONE_ARC / 2), tx, ty, AREA, 0.75)
        drew.area = true
    elseif sh.kind == "line" and at then
        Put("area", "line", px, py, pz, sh.size, LINE_WIDTH, at[1], at[2], c, a)
        drew.area = true
    elseif sh.kind == "disc" then
        if not sh.range or sh.self then
            Put("area", "disc", px, py, pz, sh.size, nil, nil, nil, AREA, 0.6)            -- all round you
            drew.area = true
        elseif at then
            Put("area", "disc", at[1], at[2], at[3], sh.size, nil, nil, nil, c, a)
            drew.area = true
        end
    elseif at and targeting and sh.range then
        Put("area", "disc", at[1], at[2], at[3], 0.9, nil, nil, nil, c, a)               -- a single target: a spot
        drew.area = true
    end
    if not drew.range then BG3_GroundClear("range") end
    if not drew.area then BG3_GroundClear("area") end
    up = drew.range or drew.area
end

local f = CreateFrame("Frame")
local acc = 0
f:SetScript("OnUpdate", function(_, dt)
    acc = acc + dt
    if acc < 0.03 then return end
    acc = 0
    if DnDSaved and DnDSaved.bg3 and DnDSaved.bg3.rangefinder == false then return Clear() end
    Draw()
end)

SLASH_DNDBG3RANGE1 = "/bg3range"
SlashCmdList.DNDBG3RANGE = function()
    DnDSaved.bg3 = DnDSaved.bg3 or {}
    DnDSaved.bg3.rangefinder = DnDSaved.bg3.rangefinder == false
    if not DnDSaved.bg3.rangefinder then Clear() end
    DEFAULT_CHAT_FRAME:AddMessage("|cffffd100BG3-WoW|r rangefinders: " .. (DnDSaved.bg3.rangefinder and "on" or "off"))
end
