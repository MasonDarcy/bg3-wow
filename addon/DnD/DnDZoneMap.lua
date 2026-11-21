-- DnD zones on the world map: which zones have something to do, and at what level - so nobody walks to a zone that
-- isn't built yet. On a continent's map, a label on every zone: its name and level, coloured for you (green: your
-- level or below, yellow: one above, red with a skull: more), the zones not built yet "Closed" in grey, and the rest of
-- the world's zones a faint "nothing here yet". On a zone's own map, a banner at the top says the same.
-- The zones come from DnDMaps.lua's DnDZones (tools/make_addon_maps.py, from the server's own zone list).

local SKULL = "|TInterface\\TargetingFrame\\UI-TargetingFrame-Skull:13:13|t "
local CONTINENTS = { Azeroth = true, Kalimdor = true }

local layer = CreateFrame("Frame", nil, WorldMapButton)
layer:SetAllPoints(WorldMapButton)
local labels = {}
local banner = layer:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
banner:SetPoint("BOTTOM", WorldMapButton, "BOTTOM", 0, 16)     -- (the top is the map's own hover label)
banner:SetShadowOffset(1, -1)

local function Colour(level)
    local d = level - (UnitLevel("player") or 1)
    if d <= 0 then return "|cff40ff40", "" end
    if d == 1 then return "|cffffd100", "" end
    return "|cffff4030", SKULL
end

-- the continent's label ("Dun Morogh (2)"), or a zone map's banner ("Dun Morogh - level 2")
local function Describe(z, long)
    local name, level, open = z[1], z[3], z[4]
    if not open then
        return "|cff8a8a8a" .. name .. "|r  |cffff4030" .. (long and "- Closed: not built yet" or "Closed") .. "|r"
    end
    local col, skull = Colour(level)
    return skull .. col .. name .. (long and (" - level " .. level) or (" (" .. level .. ")")) .. "|r"
end

local function Label(i)
    local f = labels[i]
    if f then return f end
    f = layer:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    f:SetShadowOffset(1, -1)
    f:SetJustifyH("CENTER")
    labels[i] = f
    return f
end

-- where on the continent map b a zone's point (or its map's middle) falls: 0..1 across, 0..1 down
local function Place(b, z)
    local zb = DnDMaps[z[2]]
    local x, y = z[5], z[6]
    if not x and zb then x, y = (zb[4] + zb[5]) / 2, (zb[2] + zb[3]) / 2 end
    if not x then return nil end
    local nx, ny = (b[2] - y) / (b[2] - b[3]), (b[4] - x) / (b[4] - b[5])
    if nx < 0 or nx > 1 or ny < 0 or ny > 1 then return nil end
    return nx, ny
end

local function Update()
    for _, f in ipairs(labels) do f:Hide() end
    banner:SetText("")
    if not WorldMapFrame:IsShown() or not DnDMaps or not DnDZones then return end
    local file = GetMapInfo() or ""
    local b = DnDMaps[file]
    if not b then return end
    local w, h = WorldMapButton:GetWidth(), WorldMapButton:GetHeight()
    if CONTINENTS[file] then
        local n, ours = 0, {}
        for _, z in ipairs(DnDZones) do
            ours[z[2]] = true
            local zb = DnDMaps[z[2]]
            if zb and zb[1] == b[1] then
                local nx, ny = Place(b, z)
                if nx then
                    n = n + 1
                    local f = Label(n)
                    f:SetText(Describe(z))
                    f:ClearAllPoints()
                    f:SetPoint("CENTER", WorldMapButton, "TOPLEFT", nx * w, -ny * h)
                    f:Show()
                end
            end
        end
        -- the rest of this continent's zones: nothing to do there yet
        for mapfile, zb in pairs(DnDMaps) do
            if not ours[mapfile] and not CONTINENTS[mapfile] and zb[1] == b[1] then
                local nx, ny = Place(b, { "", mapfile, 0, false })
                if nx then
                    n = n + 1
                    local f = Label(n)
                    f:SetText("|cff6a6a6anothing here yet|r")
                    f:ClearAllPoints()
                    f:SetPoint("CENTER", WorldMapButton, "TOPLEFT", nx * w, -ny * h)
                    f:Show()
                end
            end
        end
        return
    end
    -- a zone's own map: what's here, in a banner (Dun Morogh's map holds Coldridge Valley too)
    local parts = {}
    for _, z in ipairs(DnDZones) do
        if z[2] == file then table.insert(parts, Describe(z, true)) end
    end
    banner:SetText(#parts > 0 and table.concat(parts, "     ") or "|cff8a8a8aNothing here yet - no encounters or quests in this zone.|r")
end

WorldMapFrame:HookScript("OnShow", function() pcall(Update) end)
local ev = CreateFrame("Frame")
ev:RegisterEvent("WORLD_MAP_UPDATE")
ev:RegisterEvent("PLAYER_LEVEL_UP")
ev:SetScript("OnEvent", function() pcall(Update) end)

-- (for tools/smoke tests)
DnDZoneMap_State = function() return banner:GetText(), #labels end
DnDZoneMap_Update = Update
DnDZoneMap_Labels = function() local t = {} for _, f in ipairs(labels) do if f:IsShown() then table.insert(t, f:GetText()) end end return t end
