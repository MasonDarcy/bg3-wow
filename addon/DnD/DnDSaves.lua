-- The full character sheet (/dnd sheet) and the saving throws on the character screen, from the server's own numbers,
-- sent after every sheet (S^):
--   SV^str^dex^con^int^wis^cha^<proficient, six 0/1>^<notes "i:text;..." (i 1-6 an ability, 0 any save)>  (SendSaves)
--   SX^<18 skill bonuses>^<18 flags: 0 none, 1 proficient, 2 expertise, 3 half - Jack of All Trades>   (SendDetails)
--   SD^<initiative>^<passive Perception>^<passive Insight>^<passive Investigation>^<resistances>^<items: "i:score:name;...">
-- Saves show three ways: a SAVES column on the character screen (where WoW's resistance icons were - DnD.lua hides
-- them), the sheet, and each ability's tooltip on the character screen (DnD_SaveTip). Its own file: DnD.lua is at
-- Lua's 200-local limit.

local NAMES = { "STR", "DEX", "CON", "INT", "WIS", "CHA" }
local LONG = { "Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma" }
local saves, skills, details = nil, nil, nil

local GOLD, GREY, WHITE, BLUE, GREEN, RED, ORANGE = "|cffffd100", "|cff9a8a70", "|cffffffff", "|cff9ad0ff", "|cff40ff40", "|cffff5040", "|cffff9933"
local function Signed(n) return (n >= 0 and "+" or "") .. n end
local function Mod(score) return math.floor(((score or 10) - 10) / 2) end
local function AbilityIndex(name)
    for i, n in ipairs(NAMES) do if n == string.upper(name or "") then return i end end
end

function DnD_SetSaves(msg)
    local f = { strsplit("^", msg) }
    local s = { bonus = {}, prof = {}, notes = {} }
    for i = 1, 6 do
        s.bonus[i] = tonumber(f[i + 1]) or 0
        s.prof[i] = (f[8] or ""):sub(i, i) == "1"
    end
    for idx, text in string.gmatch(f[9] or "", "(%d+):([^;]+)") do
        idx = tonumber(idx)
        s.notes[idx] = s.notes[idx] or {}
        table.insert(s.notes[idx], text)
    end
    saves = s
    if DnD_RefreshSaves then DnD_RefreshSaves() end
end

function DnD_SetDetails(msg)
    local f = { strsplit("^", msg) }
    if f[1] == "SX" then
        local sk = { bonus = {}, flag = {} }
        local i = 0
        for v in string.gmatch(f[2] or "", "[^,]+") do i = i + 1; sk.bonus[i] = tonumber(v) or 0 end
        for j = 1, 18 do sk.flag[j] = tonumber((f[3] or ""):sub(j, j)) or 0 end
        skills = sk
    elseif f[1] == "SD" then
        details = { init = tonumber(f[2]) or 0, passPer = tonumber(f[3]) or 10, passIns = tonumber(f[4]) or 10,
            passInv = tonumber(f[5]) or 10, resists = {} }
        for r in string.gmatch(f[6] or "", "[^,]+") do table.insert(details.resists, r) end
        details.items = {}                                   -- abilities an item sets higher: [i] = { score, item }
        for i, n, name in string.gmatch(f[7] or "", "(%d+):(%d+):([^;]+)") do
            details.items[tonumber(i)] = { tonumber(n), name }
        end
    end
end

-- for the Character window's Sheet tab (DnDCharacter.lua)
function DnD_SheetExtras() return saves, skills, details end

-- the tooltip line for ability i on the character screen ("" until the server has said)
function DnD_SaveTip(i)
    if not saves then return "" end
    local t = string.format("\n\n%s%s saving throw: %s|r%s", GOLD, LONG[i], Signed(saves.bonus[i]),
        saves.prof[i] and ("  " .. GREEN .. "(proficient)|r") or "")
    for _, n in ipairs(saves.notes[i] or {}) do t = t .. "\n" .. BLUE .. n .. "|r" end
    return t
end

-- ---------------------------------------------------------------- the sheet
local function FeatText(name)
    for _, f in ipairs(DnD_FEATS or {}) do if f[1] == name then return f[2] end end
    return nil
end

-- what a pick adds to ability i (as the server's PickAbilityBonus): asi +2, asi2 +1 +1, a feat's +1, a boon's +1
local FEAT_FIXED = { ["Durable"] = 3, ["Heavy Armour Master"] = 1 }
local function PickBonus(pick, i)
    local kind, what = pick:match("^(%w+):(.+)$")
    if kind == "asi" then return AbilityIndex(what) == i and 2 or 0 end
    if kind == "asi2" then
        local n = 0
        for a in string.gmatch(what, "[^+]+") do if AbilityIndex(a) == i then n = n + 1 end end
        return n
    end
    if kind == "feat" or kind == "feat1" then
        local name, variant = what:match("^([^:]+):(.+)$")
        name = name or what
        if FEAT_FIXED[name] then return FEAT_FIXED[name] == i and 1 or 0 end
        return (variant and AbilityIndex(variant) == i) and 1 or 0
    end
    if kind == "boon" then return AbilityIndex(what) == i and 1 or 0 end
    return 0
end
local function PickLabel(pick)
    local kind, what = pick:match("^(%w+):(.+)$")
    if kind == "asi" or kind == "asi2" then return "ASI" end
    if kind == "feat" or kind == "feat1" then return (what:match("^([^:]+)") or what) end
    if kind == "boon" then return "a find" end
    return kind or pick
end

local function Add(t, s) table.insert(t, s) end
local function Head(t, s) if #t > 0 then Add(t, " ") end Add(t, GOLD .. s .. "|r") end

-- d: { sh = S.sheet, skills = S.skills, background, created, build }. Returns the left and right columns' lines.
function DnD_SheetColumns(d)
    local sh = d.sh
    local L, R = {}, {}
    local race, raceKey = UnitRace("player")
    local subrace, picks = nil, {}
    for pick in string.gmatch(sh.picks or "", "[^,]+") do
        table.insert(picks, pick)
        local sr = pick:match("^subrace:(.+)$")
        if sr then subrace = sr end
    end

    -- who
    Add(L, string.format("%s%s|r", GOLD, UnitName("player") or "?"))
    Add(L, string.format("Level %d %s%s %s%s", sh.level or 1, subrace and (subrace .. " ") or "", race or "", sh.class or "",
        (sh.subclass or "") ~= "" and ("  |cffc8a0ff" .. sh.subclass .. "|r") or ""))
    local xp, xpMax = UnitXP("player"), UnitXPMax("player")
    if xpMax and xpMax > 0 then Add(L, string.format("%sExperience|r  %d / %d  (%d to go)", GREY, xp, xpMax, xpMax - xp)) end

    -- ability scores, with where each number comes from
    Head(L, "Ability Scores")
    local base, plus2, plus1
    if d.build and d.build ~= "" then
        local b = { strsplit("^", d.build) }
        base = {}
        for v in string.gmatch(b[1] or "", "[^,]+") do table.insert(base, tonumber(v)) end
        plus2, plus1 = (tonumber(b[2]) or -1) + 1, (tonumber(b[3]) or -1) + 1
    end
    for i = 1, 6 do
        local v = sh.abil[i]
        local line = string.format("%s  %s%2d|r  (%s)", NAMES[i], WHITE, v, Signed(Mod(v)))
        if saves then
            line = line .. string.format("   %ssave %s|r", saves.prof[i] and GOLD or GREY, Signed(saves.bonus[i]))
        end
        Add(L, line)
        if base and base[i] then
            local parts, total = { base[i] .. " bought" }, base[i]
            if i == plus2 then table.insert(parts, "+2 build"); total = total + 2 end
            if i == plus1 then table.insert(parts, "+1 build"); total = total + 1 end
            for _, pick in ipairs(picks) do
                local n = PickBonus(pick, i)
                if n > 0 then table.insert(parts, "+" .. n .. " " .. PickLabel(pick)); total = total + n end
            end
            total = math.min(20, total)
            local item = details and details.items and details.items[i]
            if item and item[1] > total then             -- (worn: the item's score counts, and the sheet shows it)
                table.insert(parts, BLUE .. item[2] .. " sets it to " .. item[1] .. "|r" .. GREY)
                total = item[1]
            end
            local note = GREY .. "      = " .. table.concat(parts, ", ") .. "|r"
            if total ~= v then note = note .. RED .. "  (adds up to " .. total .. " - tell the host)|r" end
            Add(L, note)
        end
    end

    -- combat
    Head(L, "Combat")
    local die = tonumber((sh.hpText or ""):match("d(%d+)")) or 8
    Add(L, string.format("Armour Class  %s%d|r", WHITE, sh.ac or 10))
    Add(L, string.format("Hit Points  %s%d / %d|r%s", WHITE, sh.hp or 0, sh.maxhp or 0,
        (sh.temp or 0) > 0 and ("  " .. BLUE .. "+" .. sh.temp .. " temporary|r") or ""))
    if DnD_HitDiceText and DnD_HitDiceText() ~= "" then
        Add(L, string.format("Hit Dice  %s%s|r", WHITE, DnD_HitDiceText()))
    else
        Add(L, string.format("Hit Dice  %s%dd%d|r  %s(d%d + CON %s a level)|r", WHITE, sh.level or 1, die, GREY, die, Signed(Mod(sh.abil[3]))))
    end
    Add(L, string.format("Initiative  %s%s|r", WHITE, Signed(details and details.init or Mod(sh.abil[2]))))
    Add(L, string.format("Movement  %s%s m|r a turn", WHITE, sh.speed or "?"))
    Add(L, string.format("Proficiency Bonus  %s+%d|r", WHITE, sh.prof or 2))
    if sh.fighter then
        Add(L, string.format("%s  %s%d|r", sh.dcName or "Save DC", WHITE, sh.dc or 0))
        Add(L, string.format("Weapon Attack  %s+%d|r", WHITE, sh.atk or 0))
    else
        Add(L, string.format("Spell Save DC  %s%d|r  %s(8 + prof + %s)|r", WHITE, sh.dc or 0, GREY, sh.castAbil or "INT"))
        Add(L, string.format("Spell Attack  %s+%d|r", WHITE, sh.atk or 0))
    end
    if (sh.ward or 0) > 0 then Add(L, string.format("Arcane Ward  %s%d|r", BLUE, sh.ward)) end
    if details then
        Add(L, string.format("Passive Perception  %s%d|r", WHITE, details.passPer))
        Add(L, string.format("Passive Insight  %s%d|r", WHITE, details.passIns))
        Add(L, string.format("Passive Investigation  %s%d|r", WHITE, details.passInv))
    end

    -- saving throws
    if saves then
        Head(L, "Saving Throws")
        Add(L, GREY .. "gold: proficient (" .. (sh.saveText or "?") .. ")|r")
        for i = 1, 6 do
            local extra = ""
            for _, n in ipairs(saves.notes[i] or {}) do extra = extra .. "  " .. BLUE .. n .. "|r" end
            Add(L, string.format("%s  %s%s|r%s", NAMES[i], saves.prof[i] and GOLD or WHITE, Signed(saves.bonus[i]), extra))
        end
        for _, n in ipairs(saves.notes[0] or {}) do Add(L, BLUE .. n .. "|r") end
        Add(L, GREY .. "Death saves: d20, 10 or more passes; three of either ends it.|r")
    end

    -- resources
    Head(L, "Resources")
    Add(L, string.format("Short Rests  %s%d / 2|r  %s(a long rest refreshes everything)|r", WHITE, sh.rests or 0, GREY))
    local ORD = { "1st", "2nd", "3rd", "4th", "5th", "6th" }
    for lvl = 1, 6 do
        local s = sh.slots and sh.slots[lvl]
        if s and (s[2] or 0) > 0 then Add(L, string.format("%s-level slots  %s%d / %d|r", ORD[lvl], WHITE, s[1], s[2])) end
    end
    for _, res in ipairs(sh.res or {}) do Add(L, string.format("%s  %s%d / %d|r", res.name, WHITE, res.left, res.max)) end

    -- skills, all eighteen
    Head(R, "Skills")
    Add(R, GREY .. "gold: proficient   " .. ORANGE .. "orange|r" .. GREY .. ": expertise (x2)   white: not   'half': Jack of All Trades|r")
    for j, name in ipairs(DnDSkillOrder or {}) do
        local ab = DnDSkillAbility and DnDSkillAbility[name] or 1
        local bonus, flag
        if skills then bonus, flag = skills.bonus[j] or 0, skills.flag[j] or 0
        else
            flag = (d.skills and d.skills[name]) and 1 or 0
            bonus = Mod(sh.abil[ab]) + (flag == 1 and sh.prof or 0)
        end
        local col = flag == 2 and ORANGE or flag == 1 and GOLD or WHITE
        Add(R, string.format("%s%s|r %s(%s)|r  %s%s|r%s", col, name, GREY, NAMES[ab], col, Signed(bonus),
            flag == 3 and (GREY .. "  half|r") or ""))
    end

    -- defences
    Head(R, "Resistances")
    if details and #details.resists > 0 then
        Add(R, WHITE .. table.concat(details.resists, ", ") .. "|r" .. GREY .. "  (half damage)|r")
    else
        Add(R, GREY .. "none, for now|r")
    end

    -- race, feats, picks
    Head(R, "Traits and Feats")
    if raceKey and DnD_RACE_TRAITS and DnD_RACE_TRAITS[raceKey] then Add(R, GREY .. (race or "Race") .. ":|r " .. DnD_RACE_TRAITS[raceKey]) end
    for _, pick in ipairs(picks) do
        local kind, what = pick:match("^(%w+):(.+)$")
        if kind == "subrace" then Add(R, GREY .. what .. ":|r " .. (DnD_SubraceText and DnD_SubraceText(what) or ""))
        elseif kind == "feat" or kind == "feat1" then
            local name, variant = what:match("^([^:]+):(.+)$")
            name = name or what
            Add(R, string.format("%s%s:|r %s%s", GREY, kind == "feat1" and "Starting feat" or "Feat",
                name .. (variant and (" (" .. variant .. ")") or ""), FeatText(name) and (GREY .. " - " .. FeatText(name) .. "|r") or ""))
        elseif kind == "asi" then Add(R, GREY .. "Ability Score Improvement:|r " .. what .. " +2")
        elseif kind == "asi2" then Add(R, GREY .. "Ability Score Improvement:|r " .. what:gsub("%+", " +1, ") .. " +1")
        elseif kind == "style" then Add(R, GREY .. "Fighting Style:|r " .. what)
        elseif kind == "skill" then Add(R, GREY .. "Learned in the world:|r " .. what .. " proficiency")
        elseif kind == "boon" then
            local res = what:match("^resist:(.+)$")
            Add(R, GREY .. "A find's gift:|r " .. (res and ("resistance to " .. string.lower(res)) or
                ("+1 " .. (LONG[AbilityIndex(what) or 0] or what))) .. ", for good")
        elseif kind then Add(R, GREY .. kind:gsub("^%l", string.upper) .. ":|r " .. what) end
    end

    -- what's on you right now: weather, buffs and conditions, magic worn (DnDEffects.lua)
    if DnD_EffectLines then DnD_EffectLines(R) end

    -- background
    Head(R, "Background")
    Add(R, (d.background or "?") .. (d.created and "" or ("  " .. GREY .. "(not built yet: /bg3 create)|r")))
    return L, R
end

-- ---------------------------------------------------------------- the SAVES column on the character screen
local col
local function BuildColumn()
    if col or not PaperDollFrame then return end
    col = CreateFrame("Frame", "DnDSavesColumn", PaperDollFrame)
    col:SetWidth(62)
    col:SetHeight(18 + 6 * 16 + 6)
    if MagicResFrame1 then
        col:SetPoint("TOPRIGHT", MagicResFrame1, "TOPRIGHT", 2, 2)
    else
        col:SetPoint("TOPRIGHT", PaperDollFrame, "TOPRIGHT", -42, -76)
    end
    col:SetFrameLevel(PaperDollFrame:GetFrameLevel() + 5)
    col:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
        tile = true, tileSize = 16, edgeSize = 10, insets = { left = 2, right = 2, top = 2, bottom = 2 } })
    col:SetBackdropColor(0.05, 0.04, 0.03, 0.78)
    col:SetBackdropBorderColor(0.55, 0.42, 0.22, 0.9)
    local head = col:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    head:SetPoint("TOP", 0, -5)
    head:SetText("SAVES")
    col.rows = {}
    for i = 1, 6 do
        local r = CreateFrame("Button", nil, col)
        r:SetWidth(56)
        r:SetHeight(16)
        r:SetPoint("TOP", 0, -18 - (i - 1) * 16)
        r.name = r:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        r.name:SetPoint("LEFT", 4, 0)
        r.name:SetText(NAMES[i])
        r.value = r:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        r.value:SetPoint("RIGHT", -4, 0)
        r:SetScript("OnEnter", function(self)
            if not saves then return end
            GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
            GameTooltip:AddLine(string.format("%s saving throw  %s", LONG[i], Signed(saves.bonus[i])), 1, 0.82, 0)
            GameTooltip:AddLine(saves.prof[i] and "Proficient: your proficiency bonus is included."
                or "Not proficient: just your " .. NAMES[i] .. " modifier (and any bonuses).", 1, 1, 1, true)
            for _, n in ipairs(saves.notes[i] or {}) do GameTooltip:AddLine(n, 0.6, 0.82, 1, true) end
            for _, n in ipairs(saves.notes[0] or {}) do GameTooltip:AddLine(n, 0.6, 0.82, 1, true) end
            GameTooltip:AddLine("d20 + this against the effect's DC.", 0.6, 0.6, 0.6, true)
            GameTooltip:Show()
        end)
        r:SetScript("OnLeave", function() GameTooltip:Hide() end)
        col.rows[i] = r
    end
    col:Hide()
end

function DnD_RefreshSaves()
    BuildColumn()
    if not col then return end
    if not saves then col:Hide() return end
    for i = 1, 6 do
        local r = col.rows[i]
        r.value:SetText(Signed(saves.bonus[i]))
        if saves.prof[i] then
            r.name:SetTextColor(1, 0.82, 0)
            r.value:SetTextColor(1, 0.82, 0)
        else
            r.name:SetTextColor(0.85, 0.82, 0.75)
            r.value:SetTextColor(1, 1, 1)
        end
    end
    col:Show()
end

if PaperDollFrame then PaperDollFrame:HookScript("OnShow", DnD_RefreshSaves) end
