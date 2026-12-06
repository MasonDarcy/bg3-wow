-- DnD: client half of mod-dnd (BG3-WoW).
-- Server -> client: CHAT_MSG_ADDON prefix "DND". Client -> server: addon whisper to ourselves, prefix "DNDC".
--
--   Turn order bar (top)         portraits, HP, initiative; click a portrait to target it
--   Action HUD (bottom)          Action / Bonus / Reaction, movement left, distance to target, End Turn
--   Status strip (above bars)    spell slots, AC, HP, short rests - always visible
--   Tactical map (right)         you, enemies and their threat zones, movement ring, hovered spell's range
--   Dice log                     every roll
--   Character panel (C)          WoW's stat rows show the D&D sheet instead
--   Action buttons               greyed out when the action economy or spell slots say no

local ADDON = "DnD"
local PREFIX_IN, PREFIX_OUT = "DND", "DNDC"
local MEDIA = "Interface\\AddOns\\DnD\\"
DnDSaved = DnDSaved or {}

local DnD = CreateFrame("Frame", "DnDFrame", UIParent)

local BACKDROP = {
    bgFile = "Interface\\Tooltips\\UI-Tooltip-Background",
    edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
    tile = true, tileSize = 16, edgeSize = 12,
    insets = { left = 3, right = 3, top = 3, bottom = 3 },
}
local GOLD = { 0.85, 0.68, 0.32 }

-- state from the server
local S = {
    sheet = nil,              -- parsed "S" message
    inCombat = false, myTurn = false, action = true, bonus = true, reaction = true, moved = 0, moveMax = 0,
    order = {},               -- [i] = combatant (server index order, 0-based in messages, 1-based here)
    building = nil,
    round = 0, cur = -1, title = "",
    pos = {},                 -- [i] = { x, y, reach }
    hoverRange = nil,         -- range of the spell under the mouse
    encounterNames = {},      -- [name] = true, from the map pins (narration speaks with these)
}

-- spell name -> rules the addon needs (greying and range rings). Ranges in yards (= metres here).
local SPELLS = {
    ["End Turn"]                 = { cost = "free",  combat = true },
    ["Attack"]                   = { cost = "action", range = 0 },
    ["Dash"]                     = { cost = "action", combat = true },
    ["Disengage"]                = { cost = "action", combat = true },
    ["Jump"]                     = { cost = "bonus",  range = 4, jump = true },
    ["Shove"]                    = { cost = "bonus",  range = 0 },
    ["Short Rest"]               = { cost = "free",   rest = true },
    ["Fire Bolt"]                = { cost = "action", range = 18 },
    ["Ray of Frost"]             = { cost = "action", range = 18 },
    ["Shocking Grasp"]           = { cost = "action", range = 0 },
    ["Magic Missile"]            = { cost = "action", slot = 1, range = 18 },
    ["Burning Hands"]            = { cost = "action", slot = 1, range = 5, cone = true },
    ["Chromatic Orb: Fire"]      = { cost = "action", slot = 1, range = 18 },
    ["Chromatic Orb: Cold"]      = { cost = "action", slot = 1, range = 18 },
    ["Chromatic Orb: Lightning"] = { cost = "action", slot = 1, range = 18 },
    ["Ice Knife"]                = { cost = "action", slot = 1, range = 18 },
    ["Mage Armor"]               = { cost = "action", slot = 1 },
    ["False Life"]               = { cost = "action", slot = 1 },
    ["Grease"]                   = { cost = "action", slot = 1, range = 18 },
    ["Enhanced Leap"]            = { cost = "action", slot = 1, range = 0 },
    ["Scorching Ray"]            = { cost = "action", slot = 2, range = 18 },
    ["Misty Step"]               = { cost = "bonus",  slot = 2, range = 18 },
    ["Shatter"]                  = { cost = "action", slot = 2, range = 18 },
    ["Hold Person"]              = { cost = "action", slot = 2, range = 18 },
    ["Fireball"]                 = { cost = "action", slot = 3, range = 18 },
    ["Lightning Bolt"]           = { cost = "action", slot = 3, range = 30 },
    ["Ranged Attack"]            = { cost = "action", range = 30 },
    ["Throw"]                    = { cost = "action", range = 18 },
    ["Second Wind"]              = { cost = "bonus", res = "Second Wind" },
    ["Action Surge"]             = { cost = "free",   combat = true, res = "Action Surge" },
    ["Trip Attack"]              = { cost = "action", range = 0, res = "Superiority" },
    ["Pushing Attack"]           = { cost = "action", range = 0, res = "Superiority" },
    ["Menacing Attack"]          = { cost = "action", range = 0, res = "Superiority" },
    -- barbarian, rogue, monk, sorcerer (resCost: how many of the resource it takes)
    ["Rage"]                     = { cost = "bonus",  combat = true, res = "Rage" },
    ["Reckless Attack"]          = { cost = "free",   combat = true },
    ["Frenzied Strike"]          = { cost = "bonus",  combat = true, range = 0 },
    ["Hide"]                     = { cost = "hide" },                    -- out of combat: sneak
    ["Cunning Action: Dash"]     = { cost = "bonus",  combat = true },
    ["Cunning Action: Disengage"] = { cost = "bonus", combat = true },
    ["Martial Arts: Unarmed Strike"] = { cost = "bonus", range = 0 },
    ["Flurry of Blows"]          = { cost = "bonus",  range = 0, res = "Ki" },
    ["Patient Defense"]          = { cost = "bonus",  combat = true, res = "Ki" },
    ["Step of the Wind"]         = { cost = "bonus",  combat = true, res = "Ki" },
    ["Stunning Strike"]          = { cost = "action", range = 0, res = "Ki" },
    ["Wholeness of Body"]        = { cost = "action", res = "Wholeness of Body" },
    ["Cloak of Shadows"]         = { cost = "bonus",  combat = true, res = "Ki", resCost = 2 },
    ["Shadow Step"]              = { cost = "bonus",  range = 18 },
    ["Quickened Spell"]          = { cost = "free",   res = "Sorcery", resCost = 2 },
    ["Twinned Spell"]            = { cost = "free",   res = "Sorcery" },
    ["Heightened Spell"]         = { cost = "free",   res = "Sorcery", resCost = 3 },
    ["Empowered Spell"]          = { cost = "free",   res = "Sorcery" },
    ["Bend Luck"]                = { cost = "free",   res = "Sorcery", resCost = 2 },
    ["Font of Magic: Create Slot"] = { cost = "bonus" },
    ["Font of Magic: Gather Points"] = { cost = "bonus" },
    ["Tides of Chaos"]           = { cost = "free",   res = "Tides of Chaos" },
    -- warlock: Pact Magic spells take a pact slot whatever their level (SlotsLeft(level, true))
    ["Off-Hand Attack"]          = { cost = "bonus",  range = 0 },          -- after the Attack action, a weapon in each hand
    ["Eldritch Blast"]           = { cost = "action", range = 27 },
    ["Hex"]                      = { cost = "bonus",  slot = 1, range = 18, combat = true },
    ["Armor of Agathys"]         = { cost = "action", slot = 1 },
    ["Hellish Rebuke"]           = { cost = "free",   slot = 1, combat = true },
    ["Arms of Hadar"]            = { cost = "action", slot = 1, aoe = 3 },
    ["Dissonant Whispers"]       = { cost = "action", slot = 1, range = 18 },
    ["Faerie Fire"]              = { cost = "action", slot = 1, range = 18 },
    ["Vampiric Touch"]           = { cost = "action", slot = 3, range = 0 },
    ["Fey Presence"]             = { cost = "action", res = "Fey Presence", aoe = 3 },
    ["Dark One's Own Luck"]      = { cost = "free",   combat = true, res = "Dark One's Own Luck" },
    -- bard
    ["Vicious Mockery"]          = { cost = "action", range = 18 },
    ["Bardic Inspiration"]       = { cost = "bonus",  range = 18, res = "Bardic Inspiration" },
    ["Healing Word"]             = { cost = "bonus",  slot = 1, range = 18 },
    ["Cure Wounds"]              = { cost = "action", slot = 1, range = 0 },
    ["Thunderwave"]              = { cost = "action", slot = 1, aoe = 4.5 },
    ["Hypnotic Pattern"]         = { cost = "action", slot = 3, range = 18 },
    -- druid
    ["Produce Flame"]            = { cost = "action", range = 18 },
    ["Shillelagh"]               = { cost = "bonus",  combat = true },
    ["Entangle"]                 = { cost = "action", slot = 1, range = 18 },
    ["Moonbeam"]                 = { cost = "action", slot = 2, range = 18 },
    ["Call Lightning"]           = { cost = "action", slot = 3, range = 27 },
    ["Barkskin"]                 = { cost = "action", slot = 2 },
    ["Wild Shape: Wolf"]         = { cost = "action", res = "Wild Shape" },
    ["Wild Shape: Brown Bear"]   = { cost = "action", res = "Wild Shape" },
    ["Wild Shape: Dire Wolf"]    = { cost = "action", res = "Wild Shape" },
    ["Wild Shape: Sabre-tooth"]  = { cost = "action", res = "Wild Shape" },
    ["Revert"]                   = { cost = "bonus" },
    -- more spells
    ["Chill Touch"]              = { cost = "action", range = 27 },
    ["Acid Splash"]              = { cost = "action", range = 18 },
    ["Poison Spray"]             = { cost = "action", range = 3 },
    ["Ray of Sickness"]          = { cost = "action", slot = 1, range = 18 },
    ["Witch Bolt"]               = { cost = "action", slot = 1, range = 18 },
    ["Sleep"]                    = { cost = "action", slot = 1, range = 27 },
    ["Heroism"]                  = { cost = "action", slot = 1, range = 0 },
    ["Cloud of Daggers"]         = { cost = "action", slot = 2, range = 18 },
    ["Web"]                      = { cost = "action", slot = 2, range = 18 },
    ["Blur"]                     = { cost = "action", slot = 2 },
    ["Fear"]                     = { cost = "action", slot = 3, range = 9, cone = true },
    ["Stinking Cloud"]           = { cost = "action", slot = 3, range = 27 },
    ["Hunger of Hadar"]          = { cost = "action", slot = 3, range = 27 },
    ["Sleet Storm"]              = { cost = "action", slot = 3, range = 27 },
    -- cleric
    ["Sacred Flame"]             = { cost = "action", range = 18 },
    ["Toll the Dead"]            = { cost = "action", range = 18 },
    ["Bless"]                    = { cost = "action", slot = 1, range = 18 },
    ["Guiding Bolt"]             = { cost = "action", slot = 1, range = 27 },
    ["Inflict Wounds"]           = { cost = "action", slot = 1, range = 0 },
    ["Shield of Faith"]          = { cost = "bonus",  slot = 1, range = 18 },
    ["Aid"]                      = { cost = "action", slot = 2, range = 18 },
    ["Lesser Restoration"]       = { cost = "action", slot = 2, range = 0 },
    ["Prayer of Healing"]        = { cost = "action", slot = 2, rest = true, aoe = 9 },
    ["Spirit Guardians"]         = { cost = "action", slot = 3, aoe = 4.5 },
    ["Mass Healing Word"]        = { cost = "bonus",  slot = 3, aoe = 18 },
    ["Channel Divinity: Turn Undead"] = { cost = "action", combat = true, res = "Channel Divinity", aoe = 9 },
    ["Channel Divinity: Preserve Life"] = { cost = "action", res = "Channel Divinity", aoe = 9 },
    ["Channel Divinity: Destructive Wrath"] = { cost = "free", combat = true, res = "Channel Divinity" },
    -- the third batch of 5e spells
    ["Thorn Whip"]               = { cost = "action", range = 9 },
    ["Frostbite"]                = { cost = "action", range = 18 },
    ["Mind Sliver"]              = { cost = "action", range = 18 },
    ["Word of Radiance"]         = { cost = "action", aoe = 2 },
    ["Thunderclap"]              = { cost = "action", aoe = 2 },
    ["Infestation"]              = { cost = "action", range = 9 },
    ["Primal Savagery"]          = { cost = "action", range = 0 },
    ["Blade Ward"]               = { cost = "action", combat = true },
    ["Create Bonfire"]           = { cost = "action", range = 18 },
    ["Command"]                  = { cost = "action", slot = 1, range = 18 },
    ["Hideous Laughter"]         = { cost = "action", slot = 1, range = 18 },
    ["Bane"]                     = { cost = "action", slot = 1, range = 18 },
    ["Earth Tremor"]             = { cost = "action", slot = 1, aoe = 3 },
    ["Catapult"]                 = { cost = "action", slot = 1, range = 18 },
    ["Chaos Bolt"]               = { cost = "action", slot = 1, range = 18 },
    ["Sanctuary"]                = { cost = "bonus",  slot = 1, range = 9, combat = true },
    ["Color Spray"]              = { cost = "action", slot = 1, range = 4.5, cone = true },
    ["Spiritual Weapon"]         = { cost = "bonus",  slot = 2, range = 18 },
    ["Acid Arrow"]               = { cost = "action", slot = 2, range = 27 },
    ["Blindness"]                = { cost = "action", slot = 2, range = 18 },
    ["Mirror Image"]             = { cost = "action", slot = 2, combat = true },
    ["Mind Spike"]               = { cost = "action", slot = 2, range = 18 },
    ["Snowball Swarm"]           = { cost = "action", slot = 2, range = 18 },
    ["Flaming Sphere"]           = { cost = "action", slot = 2, range = 18 },
    ["Ray of Enfeeblement"]      = { cost = "action", slot = 2, range = 18 },
    ["Haste"]                    = { cost = "action", slot = 3, range = 9, combat = true },
    ["Slow"]                     = { cost = "action", slot = 3, range = 18 },
    ["Dispel Magic"]             = { cost = "action", slot = 3, range = 18 },
    ["Thunder Step"]             = { cost = "action", slot = 3, range = 27 },
    ["Tidal Wave"]               = { cost = "action", slot = 3, range = 18 },
    ["Aura of Vitality"]         = { cost = "bonus",  slot = 3, range = 9 },
    ["Revivify"]                 = { cost = "action", slot = 3, range = 0, combat = true },
    -- 4th level (scrolls)
    ["Ice Storm"]                = { cost = "action", slot = 4, range = 27 },
    ["Blight"]                   = { cost = "action", slot = 4, range = 18 },
    ["Vitriolic Sphere"]         = { cost = "action", slot = 4, range = 27 },
    ["Banishment"]               = { cost = "action", slot = 4, range = 18 },
    ["Greater Invisibility"]     = { cost = "action", slot = 4, range = 0, combat = true },
    ["Stoneskin"]                = { cost = "action", slot = 4, range = 0, combat = true },
    ["Death Ward"]               = { cost = "action", slot = 4, range = 0, combat = true },
    ["Dimension Door"]           = { cost = "action", slot = 4, range = 45 },
    ["Black Tentacles"]          = { cost = "action", slot = 4, range = 18 },
    ["Phantasmal Killer"]        = { cost = "action", slot = 4, range = 18 },
    ["Fire Shield"]              = { cost = "action", slot = 4, combat = true },
}
local MELEE = 5

local function Send(msg)
    SendAddonMessage(PREFIX_OUT, msg, "WHISPER", UnitName("player"))
end

local function ModStr(score)
    local m = math.floor((score - 10) / 2)
    return (m >= 0 and "+" or "") .. m
end

local function Shown(f, on) if on then f:Show() else f:Hide() end end

local function Tex(parent, layer, path, w, h)
    local t = parent:CreateTexture(nil, layer or "ARTWORK")
    if path then t:SetTexture(path) end
    if w then t:SetWidth(w) end
    if h then t:SetHeight(h) end
    return t
end

local function MakePanel(name, w, h, title)
    local f = CreateFrame("Frame", name, UIParent)
    f:SetWidth(w)
    f:SetHeight(h)
    f:SetBackdrop(BACKDROP)
    f:SetBackdropColor(0.06, 0.05, 0.04, 0.9)
    f:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
    f:SetMovable(true)
    f:EnableMouse(true)
    f:RegisterForDrag("LeftButton")
    f:SetScript("OnDragStart", function(self) if IsAltKeyDown() or self.freeDrag then self:StartMoving() end end)
    f:SetScript("OnDragStop", function(self)
        self:StopMovingOrSizing()
        local p, _, rp, x, y = self:GetPoint()
        DnDSaved[name] = { p, rp, x, y, self:GetWidth(), self:GetHeight() }
    end)
    f:SetClampedToScreen(true)
    if title then
        local t = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
        t:SetPoint("TOP", 0, -6)
        t:SetText(title)
        f.title = t
    end
    return f
end

local function RestorePos(f, default)
    local s = DnDSaved[f:GetName()]
    f:ClearAllPoints()
    if s then
        f:SetPoint(s[1], UIParent, s[2], s[3], s[4])
        if s[5] and f.resizable then f:SetWidth(s[5]) f:SetHeight(s[6]) end
    else
        f:SetPoint(unpack(default))
    end
    if f.ApplyFold then f:ApplyFold() end
end

local function SlotsLeft(level, forSpell)
    local sh = S.sheet
    if not sh then return 0, 0, level end
    if forSpell and sh.class == "Warlock" then
        for l = 6, 1, -1 do                          -- Pact Magic: every spell up to the pact level uses its slots
            if sh.slots[l] and sh.slots[l][2] > 0 then
                if level > l then return 0, 0, level end
                level = l
                break
            end
        end
    end
    return sh.slots[level] and sh.slots[level][1] or 0, sh.slots[level] and sh.slots[level][2] or 0, level
end

---------------------------------------------------------------------------- sounds
-- The sound bank (tools/make_sounds.py): sounds/<cue>_<n>.ogg, DnDSounds[cue] = n. Sfx picks a variant at random,
-- never the same one twice running; gap = minimum seconds between two plays of that cue. Returns false if the cue
-- is missing, so callers can fall back to a stock sound. The sound menu (minimap speaker button, /dnd sound) turns
-- everything off (DnDSaved.mute) or a category at a time (DnDSaved.sfxOff[category]); force plays regardless (preview).
local Sfx, After, Bark
do
local SFX = MEDIA .. "sounds\\"
local sfxLast, sfxPick = {}, {}
-- the sound menu's categories, in its order: key, label, a cue to preview
DnD_SFX_CATEGORIES = {
    { "dice", "Dice rolls", "d20_roll" },
    { "stings", "Success & failure stings", "check_success" },
    { "impacts", "Hits, misses & dodges", "hit_fire" },
    { "combat", "Combat cues (start, turns, warnings)", "combat_start" },
    { "fanfare", "Fanfares (victory, cleared, clues)", "cleared" },
    { "voices", "Character voices", "dwarf_what" },
    { "dialogue", "Dialogue clicks", "talk_open" },
    { "heartbeat", "Low-health heartbeat", "heartbeat" },
    { "games", "Treat minigames", "game_rock_break" },
    { "spells", "Class action sounds", "spell_power" },
}
local CAT = { heartbeat = "heartbeat", level_up = "fanfare", tav_bet = "games", d20_roll = "dice", dice_small = "dice", dmg_dice = "dice",
    save_ok = "stings", save_fail = "stings", crit_hit = "stings", crit_miss = "stings", evade_sting = "stings",
    evade = "impacts", knocked_prone = "impacts", enemy_down = "impacts", loot = "impacts",
    combat_start = "combat", combat_drums = "combat", your_turn = "combat", enemy_turn = "combat", threatened = "combat",
    victory = "fanfare", defeat = "fanfare", resolved = "fanfare", cleared = "fanfare", clue = "fanfare",
    talk_open = "dialogue", talk_pick = "dialogue", patience_drop = "dialogue" }
local function Category(cue)
    if CAT[cue] then return CAT[cue] end
    if cue:find("^check_") then return "stings" end
    if cue:find("^hit_") then return "impacts" end
    if cue:find("babble$") then return "babble" end
    if cue:find("^game_") then return "games" end
    if cue:find("^spell_") then return "spells" end
    if cue:find("^sting_") or cue:find("^motif_") then return "fanfare" end
    return "voices"                                 -- <voice>_what / _pissed / _attack / _yes, me_pissed
end
function Sfx(cue, gap, force)
    local n = DnDSounds and DnDSounds[cue]
    if not n or n == 0 then return false end
    if not force and (DnDSaved.mute or (DnDSaved.sfxOff and DnDSaved.sfxOff[Category(cue)])) then return true end
    local now = GetTime()
    if gap and sfxLast[cue] and now - sfxLast[cue] < gap then return true end
    sfxLast[cue] = now
    local i = math.random(n)
    if n > 1 and i == sfxPick[cue] then i = i % n + 1 end
    sfxPick[cue] = i
    PlaySoundFile(SFX .. cue .. "_" .. i .. ".ogg")
    return true
end

-- run fn after delay seconds
local timers = {}
local timerFrame = CreateFrame("Frame")
timerFrame:Hide()
timerFrame:SetScript("OnUpdate", function(self)
    local now = GetTime()
    for i = #timers, 1, -1 do
        if now >= timers[i][1] then
            local fn = tremove(timers, i)[2]
            pcall(fn)
        end
    end
    if #timers == 0 then self:Hide() end
end)
function After(delay, fn)
    tinsert(timers, { GetTime() + delay, fn })
    timerFrame:Show()
end

-- who sounds like what: Lua patterns on the creature's name -> voice (cues <voice>_what / _pissed / _attack / _yes)
local VOICES = {
    { "Grik'nir", "trollboss" }, { "Vejrek", "trollboss" }, { "Frostmane Novice", "trollcaster" },
    { "Frostmane Seer", "trollcaster" }, { "Frostmane", "troll" }, { "Troll", "troll" },
    { "Leper", "gnome" },
    { "Rockjaw", "trogg" }, { "Trogg", "trogg" }, { "Stonesplinter", "trogg" }, { "Tunnel Rat", "trogg" },
    { "Coppervein", "dwarf" }, { "Grumbold", "dwarf" }, { "Brakk", "dwarf" }, { "Dwarf", "dwarf" }, { "Dark Iron", "dwarf" },
    { "Fizzik", "gnome" }, { "^Nim$", "gnome" }, { "Gnome", "gnome" },
    { "Wolf", "wolf" }, { "Boar", "boar" },
    { "Mo'grosh", "ogre" }, { "Chok'sul", "ogre" }, { "Ogre", "ogre" },
    { "Lurker", "spider" }, { "Shanda", "spider" }, { "Spider", "spider" },
    { "Bear", "bear" }, { "Wendigo", "wendigo" }, { "Icebeard", "wendigo" },
    -- the Wetlands
    { "Bluegill", "murloc" }, { "Gobbler", "murloc" }, { "Murloc", "murloc" },
    { "Dragonmaw", "orc" }, { "Ma'ruk", "orc" }, { "Nek'rosh", "orc" },
    { "Mosshide", "trogg" }, { "Gnawbone", "trogg" }, { "Gnoll", "trogg" },
    { "Cursed", "drowned" }, { "Halyndor", "drowned" }, { "Snellig", "drowned" },
    { "Whelp", "whelp" }, { "Balgaras", "dwarf" }, { "Leech", "spider" },
    -- the Badlands
    { "Dustbelcher", "ogre" }, { "Tho'grun", "ogre" }, { "Shadowforge", "dwarf" }, { "Magregan", "dwarf" },
    { "Stonevault", "trogg" }, { "Murdaloc", "trogg" }, { "Coyote", "wolf" }, { "Scorched Guardian", "whelp" },
    { "Rock Elemental", "elemental" }, { "Rumbler", "elemental" }, { "Anathemus", "elemental" },
    -- Ironforge
    { "Anvilrage", "dwarf" }, { "Moira", "dwarf" }, { "Stormpike", "dwarf" }, { "Patron", "dwarf" },
    { "Forsaken", "drowned" }, { "Orgrimmar", "orc" }, { "Voidwalker", "elemental" }, { "Leprous", "gnome" },
    { "Earthen", "elemental" }, { "Defias", "bandit" },
    -- the Searing Gorge
    { "Slave Master", "dwarf" }, { "Twilight", "bandit" }, { "Mastrogonde", "bandit" }, { "Elemental", "elemental" },
    { "Smoldar", "elemental" }, { "Obsidion", "elemental" }, { "Rekk'tilac", "spider" },
    -- the Arathi Highlands
    { "Witherbark Witch Doctor", "trollcaster" }, { "Witherbark", "troll" },
    { "Boulderfist", "ogre" }, { "Or'Kalar", "ogre" },
    { "Syndicate", "bandit" }, { "Drywhisker", "kobold" }, { "Exile", "elemental" }, { "Creeper", "spider" },
    -- Stormwind
    { "Blackwing", "whelp" }, { "Mountaineer", "dwarf" }, { "Bruegal", "dwarf" }, { "Sewer Beast", "bear" },
    { "Rift Spawn", "elemental" }, { "Lescovar", "bandit" }, { "Marzon", "bandit" }, { "Targorr", "bandit" },
    { "Bazil", "bandit" }, { "Hamhock", "bandit" }, { "Renzik", "bandit" }, { "Bartleby", "bandit" },
    { "Harry Burlguard", "bandit" },
    -- Elwynn Forest
    { "Kobold", "kobold" }, { "Narg", "kobold" }, { "Riverpaw", "trogg" }, { "Hogger", "trogg" },
    { "Gruff Swiftbite", "trogg" }, { "Fedfennel", "trogg" }, { "Morgaine", "bandit" }, { "Thuros", "bandit" },
    { "Garrick", "bandit" }, { "Prowler", "wolf" }, { "Mother Fang", "spider" }, { "Princess", "boar" },
    { "Porcine", "boar" },
    -- the Undercity
    { "Sylvanas", "queen" }, { "Varimathras", "dreadlord" }, { "Dark Ranger", "darkranger" }, { "Deathstalker", "darkranger" },
    { "Executor", "darkranger" }, { "Sharlindra", "banshee" }, { "Banshee", "banshee" }, { "Ghoul", "ghoul" },
    { "Abomination", "abomination" }, { "Monstrosity", "abomination" }, { "Gargoyle", "gargoyle" },
    { "Apothecary", "necro" }, { "Bethor", "necro" }, { "Luther Pickman", "necro" }, { "Dreadguard", "drowned" },
    { "Bauhaus", "drowned" }, { "Selina Pickman", "drowned" }, { "Davitt", "drowned" }, { "Reginald", "drowned" },
    { "Andron", "bandit" }, { "Michael Garrett", "drowned" },
    -- Thunder Bluff and Orgrimmar
    { "Cairne", "chieftain" }, { "Baine", "tauren" }, { "Bluffwatcher", "tauren" }, { "Honor Guard", "tauren" },
    { "Stonehoof", "tauren" }, { "Ragetotem", "tauren" }, { "Thunderhorn", "tauren" }, { "Pala", "tauren" },
    { "Hamuul", "farseer" }, { "Magatha", "farseer" }, { "Grimtotem Shaman", "farseer" }, { "Grimtotem", "tauren" },
    { "Zamah", "necro" }, { "^Tal$", "windrider" }, { "Wind Rider", "windrider" }, { "Doras", "windrider" },
    { "Thrall", "warchief" }, { "Garrosh", "grom" }, { "Vol'jin", "shadowhunter" }, { "Zor Lonetree", "farseer" },
    { "Eitrigg", "orc" }, { "Runthak", "orc" }, { "Kor'kron", "orc" }, { "Grunt", "orc" }, { "Neeru", "bandit" },
    { "Burning Blade", "bandit" }, { "Felhound", "felhound" }, { "Darkspear", "headhunter" }, { "Matron", "orc" },
}
local function VoiceOf(name)
    if not name or name == "" then return nil end
    for _, v in ipairs(VOICES) do
        if name:find(v[1]) then return v[2] end
    end
end
function Bark(name, what, gap)
    local v = VoiceOf(name)
    return v and Sfx(v .. "_" .. what, gap or 0.8)
end
-- Banjo-Kazooie style gibberish while a line types: the speaker's <voice>_babble syllables, else the shared "babble"
function DnD_Babble(name)
    local v = VoiceOf(name)
    return (v and Sfx(v .. "_babble")) or Sfx("babble")
end
end

local function Sound(kind)
    if kind == "combat" then
        if not Sfx("combat_start") then PlaySound("RaidWarning") end
        After(0.9, function() Sfx("combat_drums") end)
    elseif kind == "turn" then
        if not Sfx("your_turn") then PlaySound("ReadyCheck") end
    elseif kind == "victory" then
        if not Sfx("victory") then PlaySound("LEVELUPSOUND") end
    elseif kind == "resolved" then
        if not (DnD_ResolveMotif and DnD_ResolveMotif(S.resolvedBy)) and not Sfx("resolved") then PlaySound("LEVELUPSOUND") end
    elseif kind == "cleared" then
        if not Sfx("cleared") then PlaySound("LEVELUPSOUND") end
    elseif kind == "defeat" then
        if not Sfx("defeat") then PlaySound("igQuestFailed") end
    end
end

---------------------------------------------------------------------------- panel headers (folding)
-- A header strip for a panel: icon, title, a summary line (shown while folded) and a +/- button. Dragging the header
-- drags the panel. key = DnDSaved field that remembers the fold; apply(f, folded) lays the panel out.
local function PanelHeader(f, title, icon, key, apply)
    local h = CreateFrame("Button", nil, f)
    h:SetPoint("TOPLEFT", 4, -4)
    h:SetPoint("TOPRIGHT", -4, -4)
    h:SetHeight(20)
    h:RegisterForDrag("LeftButton")
    h:SetScript("OnDragStart", function() local fn = f:GetScript("OnDragStart") if fn then fn(f) end end)
    h:SetScript("OnDragStop", function() local fn = f:GetScript("OnDragStop") if fn then fn(f) end end)
    local bg = h:CreateTexture(nil, "BACKGROUND")
    bg:SetAllPoints()
    bg:SetTexture("Interface\\Buttons\\WHITE8X8")
    bg:SetGradientAlpha("VERTICAL", 0.10, 0.07, 0.03, 0.9, 0.32, 0.22, 0.09, 0.9)
    local line = h:CreateTexture(nil, "BORDER")
    line:SetTexture("Interface\\Buttons\\WHITE8X8")
    line:SetVertexColor(GOLD[1], GOLD[2], GOLD[3], 0.55)
    line:SetHeight(1)
    line:SetPoint("TOPLEFT", h, "BOTTOMLEFT", 0, 0)
    line:SetPoint("TOPRIGHT", h, "BOTTOMRIGHT", 0, 0)
    local ic = h:CreateTexture(nil, "ARTWORK")
    ic:SetWidth(16)
    ic:SetHeight(16)
    ic:SetPoint("LEFT", 3, 0)
    ic:SetTexture(icon)
    local t = h:CreateFontString(nil, "OVERLAY")
    t:SetFont("Fonts\\MORPHEUS.TTF", 14, "OUTLINE")
    t:SetTextColor(GOLD[1] + 0.1, GOLD[2] + 0.1, GOLD[3] + 0.1)
    t:SetPoint("LEFT", ic, "RIGHT", 5, 0)
    t:SetText(title)
    local sub = h:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    sub:SetPoint("LEFT", t, "RIGHT", 8, 0)
    sub:SetPoint("RIGHT", -24, 0)
    sub:SetJustifyH("LEFT")
    sub:SetHeight(12)
    local b = CreateFrame("Button", nil, h)
    b:SetWidth(16)
    b:SetHeight(16)
    b:SetPoint("RIGHT", -2, 0)
    b:SetHighlightTexture("Interface\\Buttons\\UI-PlusButton-Hilight", "ADD")
    f.header, f.headerTitle, f.headerSub = h, t, sub
    function f:ApplyFold()
        local folded = DnDSaved[key] and true or false
        local kind = folded and "Plus" or "Minus"
        b:SetNormalTexture("Interface\\Buttons\\UI-" .. kind .. "Button-Up")
        b:SetPushedTexture("Interface\\Buttons\\UI-" .. kind .. "Button-Down")
        apply(f, folded)
    end
    local function Toggle()
        DnDSaved[key] = not DnDSaved[key]
        PlaySound(DnDSaved[key] and "igMainMenuOptionCheckBoxOff" or "igMainMenuOptionCheckBoxOn")
        f:ApplyFold()
    end
    b:SetScript("OnClick", Toggle)
    h:SetScript("OnDoubleClick", Toggle)
    return h
end

---------------------------------------------------------------------------- dice log
local log = MakePanel("DnDLog", 440, 220, nil)
log:SetFrameStrata("HIGH")                  -- above the action bars, so it can't get lost behind them
log.freeDrag = true
log.resizable = true
log:SetResizable(true)
log:SetMinResize(260, 120)
log:SetBackdropColor(0.035, 0.03, 0.025, 0.88)
log:SetBackdropBorderColor(GOLD[1] * 0.8, GOLD[2] * 0.8, GOLD[3] * 0.8, 1)
local logText = CreateFrame("ScrollingMessageFrame", nil, log)
local AddLog
do
    local body = log:CreateTexture(nil, "BACKGROUND")      -- a faint warm glow behind the text
    body:SetPoint("TOPLEFT", 4, -25)
    body:SetPoint("BOTTOMRIGHT", -4, 4)
    body:SetTexture("Interface\\Buttons\\WHITE8X8")
    body:SetGradientAlpha("VERTICAL", 0.06, 0.045, 0.03, 0.6, 0.12, 0.085, 0.04, 0.35)
    logText:SetPoint("TOPLEFT", 10, -29)
    logText:SetPoint("BOTTOMRIGHT", -10, 8)
    logText:SetFontObject(GameFontHighlightSmall)
    logText:SetJustifyH("LEFT")
    logText:SetSpacing(2)
    logText:SetFading(false)
    logText:SetMaxLines(1000)
    logText:EnableMouseWheel(true)
    -- "newer lines below" arrow while scrolled up
    local down = CreateFrame("Button", nil, log)
    down:SetWidth(22)
    down:SetHeight(22)
    down:SetPoint("BOTTOMRIGHT", -16, 4)
    down:SetNormalTexture("Interface\\ChatFrame\\UI-ChatIcon-ScrollEnd-Up")
    down:SetPushedTexture("Interface\\ChatFrame\\UI-ChatIcon-ScrollEnd-Down")
    down:SetHighlightTexture("Interface\\Buttons\\UI-Common-MouseHilight", "ADD")
    down:Hide()
    local function Arrow() if logText:AtBottom() then down:Hide() elseif logText:IsShown() then down:Show() end end
    down:SetScript("OnClick", function() logText:ScrollToBottom() Arrow() end)
    logText:SetScript("OnMouseWheel", function(self, delta)
        if delta > 0 then
            if IsShiftKeyDown() then self:ScrollToTop() else self:ScrollUp() self:ScrollUp() end
        else
            if IsShiftKeyDown() then self:ScrollToBottom() else self:ScrollDown() self:ScrollDown() end
        end
        Arrow()
    end)
    local grip = CreateFrame("Button", nil, log)
    grip:SetWidth(14)
    grip:SetHeight(14)
    grip:SetPoint("BOTTOMRIGHT", -2, 2)
    grip:SetNormalTexture("Interface\\ChatFrame\\UI-ChatIM-SizeGrabber-Up")
    grip:SetHighlightTexture("Interface\\ChatFrame\\UI-ChatIM-SizeGrabber-Highlight")
    grip:SetScript("OnMouseDown", function() log:StartSizing("BOTTOMRIGHT") end)
    grip:SetScript("OnMouseUp", function()
        log:StopMovingOrSizing()
        local p, _, rp, x, y = log:GetPoint()
        DnDSaved.DnDLog = { p, rp, x, y, log:GetWidth(), log:GetHeight() }
        DnDSaved.logOpenH = log:GetHeight()
    end)
    PanelHeader(log, "Log", "Interface\\Buttons\\UI-GroupLoot-Dice-Up", "logFolded", function(f, folded)
        if folded then
            if f:GetHeight() > 40 then DnDSaved.logOpenH = f:GetHeight() end
            f:SetHeight(28)
            logText:Hide() grip:Hide() down:Hide() body:Hide()
            for _, t in pairs(log.tabs or {}) do t:Hide() end
            f.headerSub:Show()
        else
            f:SetHeight(math.max(120, DnDSaved.logOpenH or (DnDSaved.DnDLog and DnDSaved.DnDLog[6]) or 220))
            logText:Show() grip:Show() body:Show()
            for _, t in pairs(log.tabs or {}) do t:Show() end
            f.headerSub:Hide()
            if log.Refill then log.Refill() end
            Arrow()
        end
    end)
    -- tabs: All, Finds (what treats taught you, by zone - kept between sessions). The roll cards have their own panel
    -- (top left: the feed)
    local entries, tab, lastLog, lastCat = {}, "all", nil, nil
    local function Shows(e)
        return tab == "all" or (tab == "rolls" and e.cat == "roll") or (tab == "finds" and e.cat == "find")
    end
    local function Line(e)
        if e.cont then return "        " .. e.text end      -- the rest of a long line, under its start
        local icon = e.cat == "roll" and "|TInterface\\Buttons\\UI-GroupLoot-Dice-Up:13|t " or ""
        return "|cff4a4a4a" .. e.time .. "|r " .. icon .. e.text
    end
    local function FindsPage()
        logText:Clear()
        local finds = DnDSaved.finds or {}
        local here = GetRealZoneText() or ""
        local zones = {}
        for zone in pairs(finds) do table.insert(zones, zone) end
        table.sort(zones, function(a, b) if a == here then return true elseif b == here then return false end return a < b end)
        if #zones == 0 then logText:AddMessage("|cff9a8a70Nothing found yet. What you learn from treats is kept here, by zone.|r") end
        for _, zone in ipairs(zones) do
            logText:AddMessage("|cffffd100" .. zone .. "|r")
            for _, f in ipairs(finds[zone]) do
                for i, part in ipairs(f) do logText:AddMessage((i == 1 and "  - " or "     ") .. part) end
            end
            logText:AddMessage(" ")
        end
    end
    local function Refill()
        logText:Show()
        if tab == "finds" then FindsPage() return end
        logText:Clear()
        for _, e in ipairs(entries) do if Shows(e) then logText:AddMessage(Line(e)) end end
        logText:ScrollToBottom()
    end
    local tabs = {}
    local function Tab(key, label, x)
        local b = CreateFrame("Button", nil, log)
        b:SetWidth(52)
        b:SetHeight(16)
        b:SetPoint("TOPRIGHT", log, "TOPRIGHT", x, -6)
        b:SetFrameLevel(log:GetFrameLevel() + 6)
        b.text = b:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
        b.text:SetPoint("CENTER")
        b.text:SetText(label)
        b:SetHighlightTexture("Interface\\Buttons\\UI-Common-MouseHilight", "ADD")
        b:SetScript("OnClick", function()
            tab = key
            for k, t in pairs(tabs) do t.text:SetTextColor(k == key and 1 or 0.6, k == key and 0.82 or 0.55, k == key and 0 or 0.45) end
            Refill()
            Arrow()
        end)
        tabs[key] = b
        return b
    end
    log.tabs = tabs
    log.Refill = function() Refill() end
    Tab("finds", "Finds", -26)
    Tab("all", "All", -78)
    for k, t in pairs(tabs) do
        t.text:SetTextColor(k == "all" and 1 or 0.6, k == "all" and 0.82 or 0.55, k == "all" and 0 or 0.45)
        if DnDSaved and DnDSaved.logFolded then t:Hide() end
    end
    function AddLog(text, cat, cont)
        if not cont and text == lastLog then return end      -- the server sometimes repeats an error twice in a row
        if not cont then lastLog = text end
        cat = cat or (cont and lastCat) or (text:find("d20") and "roll") or "text"
        lastCat = cat
        local e = { text = text, cat = cat, cont = cont, time = date("%H:%M") }
        table.insert(entries, e)
        if #entries > 1000 then table.remove(entries, 1) end
        if cat == "find" then
            DnDSaved.finds = DnDSaved.finds or {}
            local zone = GetRealZoneText() or "Somewhere"
            local list = DnDSaved.finds[zone] or {}
            DnDSaved.finds[zone] = list
            if cont and #list > 0 then table.insert(list[#list], text) else table.insert(list, { text }) end
        end
        if tab == "finds" then
            if cat == "find" then FindsPage() end
        elseif Shows(e) then
            logText:AddMessage(Line(e))
        end
        if not cont then log.headerSub:SetText(text) end
        Arrow()
    end
end

-- Lua errors go to the dice log (once each) instead of failing silently
local reported = {}
function ReportError(err, context)
    err = tostring(err)
    if reported[err] then return end
    reported[err] = true
    AddLog("|cffff2020DnD addon error:|r " .. err .. " |cff888888(" .. tostring(context):sub(1, 40) .. ")|r")
end

---------------------------------------------------------------------------- banner
local banner = UIParent:CreateFontString(nil, "OVERLAY")
banner:SetFont("Fonts\\MORPHEUS.TTF", 38, "THICKOUTLINE")
banner:SetPoint("CENTER", 0, 190)
banner:SetTextColor(1, 0.82, 0.2)
banner:Hide()
local bannerUntil = 0
local bannerNext
local function Banner(text)
    if text == "VICTORY" or text == "RESOLVED" then banner:SetTextColor(0.4, 1, 0.4)
    elseif text == "DEFEAT" then banner:SetTextColor(1, 0.25, 0.2)
    else banner:SetTextColor(1, 0.82, 0.2) end
    banner:SetText(text)
    banner:SetAlpha(1)
    banner:Show()
    bannerUntil = GetTime() + 2.4
end

---------------------------------------------------------------------------- zone objectives
-- "Q^zone^done^total^name|cleared^..." from the server; every encounter in the zone, ticked off once won
local quest = MakePanel("DnDQuest", 240, 60, nil)
quest:SetBackdropColor(0.035, 0.03, 0.025, 0.82)
quest:SetBackdropBorderColor(GOLD[1] * 0.8, GOLD[2] * 0.8, GOLD[3] * 0.8, 1)
quest.freeDrag = true
quest:Hide()
local RenderQuest
do
    local rows, Q = {}, { n = 0 }
    local bar = CreateFrame("StatusBar", nil, quest)
    bar:SetStatusBarTexture("Interface\\TargetingFrame\\UI-StatusBar")
    bar:SetStatusBarColor(0.95, 0.72, 0.25)
    bar:SetHeight(7)
    bar:SetPoint("TOPLEFT", 10, -30)
    bar:SetPoint("TOPRIGHT", -10, -30)
    local barBg = bar:CreateTexture(nil, "BACKGROUND")
    barBg:SetAllPoints()
    barBg:SetTexture("Interface\\Buttons\\WHITE8X8")
    barBg:SetVertexColor(0.12, 0.09, 0.05, 0.9)
    local function Row(i)
        local r = rows[i]
        if r then return r end
        r = CreateFrame("Frame", nil, quest)
        r:SetHeight(17)
        r:SetPoint("TOPLEFT", 8, -42 - (i - 1) * 18)
        r:SetPoint("TOPRIGHT", -8, -42 - (i - 1) * 18)
        r.bg = r:CreateTexture(nil, "BACKGROUND")
        r.bg:SetAllPoints()
        r.bg:SetTexture("Interface\\Buttons\\WHITE8X8")
        r.icon = r:CreateTexture(nil, "ARTWORK")
        r.icon:SetWidth(14)
        r.icon:SetHeight(14)
        r.icon:SetPoint("LEFT", 3, 0)
        r.text = r:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        r.text:SetPoint("LEFT", r.icon, "RIGHT", 5, 0)
        r.text:SetPoint("RIGHT", -2, 0)
        r.text:SetJustifyH("LEFT")
        rows[i] = r
        return r
    end
    local function Layout(f, folded)
        local n = Q.n
        Shown(bar, not folded and n > 0)
        for i, r in ipairs(rows) do Shown(r, not folded and i <= n) end
        f:SetHeight(folded and 28 or (48 + n * 18))
    end
    PanelHeader(quest, "Objectives", "Interface\\GossipFrame\\AvailableQuestIcon", "questFolded", Layout)
    quest.headerSub:Show()

    -- "Q^zone^done^total^name|cleared^..." from the server; every encounter in the zone, ticked off once won. A list
    -- too long for one message runs on in "QC^name|cleared^..." (OnMessage sends those here too: kind is "Q")
    function RenderQuest(parts)
        if parts[1] == "QB" then
            -- a note under the list: an earlier zone left unfinished, or "you're outside it" (DndProgress.cpp PushProgress)
            local n = (Q.n or 0) + 1
            local r = Row(n)
            r.icon:SetTexture("Interface\\GossipFrame\\AvailableQuestIcon")
            r.text:SetText(table.concat(parts, "^", 2))
            r.bg:SetVertexColor(0.55, 0.3, 0.1, 0.22)
            Q.n = n
            quest:ApplyFold()
            return
        end
        local first, n, all = 5, Q.enc or 0, Q.all
        if parts[1] == "QC" then
            first = 2
        else
            if not parts[2] or parts[2] == "" then quest:Hide() return end
            local zone, done, total = parts[2], tonumber(parts[3]) or 0, tonumber(parts[4]) or 0
            quest.headerTitle:SetText(zone)
            all = done >= total and total > 0
            quest.headerSub:SetText(string.format("%s%d / %d|r", all and "|cff60ff60" or "|cffffffff", done, total))
            bar:SetMinMaxValues(0, math.max(1, total))
            bar:SetValue(done)
            if all then bar:SetStatusBarColor(0.4, 0.9, 0.35) else bar:SetStatusBarColor(0.95, 0.72, 0.25) end
            n, Q.all = 0, all
        end
        for i = first, #parts do
            local name, cleared = strsplit("|", parts[i])
            n = n + 1
            local r = Row(n)
            if cleared == "1" then
                r.icon:SetTexture("Interface\\RaidFrame\\ReadyCheck-Ready")
                r.text:SetText("|cff6f9a62" .. name .. "|r")
                r.bg:SetVertexColor(0.2, 0.45, 0.15, 0.18)
            else
                r.icon:SetTexture("Interface\\RaidFrame\\ReadyCheck-Waiting")
                r.text:SetText("|cffeadcbc" .. name .. "|r")
                r.bg:SetVertexColor(0.5, 0.38, 0.18, n % 2 == 0 and 0.10 or 0.18)
            end
        end
        Q.enc = n                            -- (a continuation's rows go after these, over the banner below)
        if all then
            n = n + 1
            local r = Row(n)
            r.icon:SetTexture("Interface\\GossipFrame\\ActiveQuestIcon")
            r.text:SetText("|cffffd100The way onward is open.|r")
            r.bg:SetVertexColor(0.8, 0.6, 0.1, 0.22)
        end
        Q.n = n
        quest:Show()
        quest:ApplyFold()
    end
end

---------------------------------------------------------------------------- turn order bar
local order = CreateFrame("Frame", "DnDOrder", UIParent)
order:SetWidth(10)
order:SetHeight(84)
order:SetPoint("TOP", 0, -10)
order:Hide()
local orderTitle = order:CreateFontString(nil, "OVERLAY", "GameFontNormal")
orderTitle:SetPoint("TOP", order, "BOTTOM", 0, -2)
local slotByGuid = {}
-- until a creature has been targeted or moused over (when its real portrait loads), guess an icon from its name
-- (first match wins: the quillboar before "Boar". The Barrens' foes, playtest 2026-12-05: Wow.exe shows real portraits
-- only for the target, the mouseover and four "boss" units, and the new client for the target alone - the rest is this)
local NAME_ICONS = {
    { "Razormane", "Interface\\Icons\\INV_Misc_Head_Quillboar_01" },
    { "Bristleback", "Interface\\Icons\\INV_Misc_Head_Quillboar_01" },
    { "Razorfen", "Interface\\Icons\\INV_Misc_Head_Quillboar_01" },
    { "Quillboar", "Interface\\Icons\\INV_Misc_Head_Quillboar_01" },
    { "Boar", "Interface\\Icons\\Ability_Hunter_Pet_Boar" },
    { "Hyena", "Interface\\Icons\\Ability_Hunter_Pet_Hyena" },
    { "Raptor", "Interface\\Icons\\Ability_Hunter_Pet_Raptor" },
    { "Scorpid", "Interface\\Icons\\Ability_Hunter_Pet_Scorpid" },
    { "Kodo", "Interface\\Icons\\Ability_Mount_Kodo_01" },
    { "strider", "Interface\\Icons\\Ability_Hunter_Pet_TallStrider" },
    { "Turtle", "Interface\\Icons\\Ability_Hunter_Pet_Turtle" },
    { "Snapjaw", "Interface\\Icons\\Ability_Hunter_Pet_Turtle" },
    { "Crocolisk", "Interface\\Icons\\Ability_Hunter_Pet_Crocolisk" },
    { "Lion", "Interface\\Icons\\Ability_Hunter_Pet_Cat" },
    { "Spider", "Interface\\Icons\\Ability_Hunter_Pet_Spider" },
    { "Bear", "Interface\\Icons\\Ability_Hunter_Pet_Bear" },
    { "Vulture", "Interface\\Icons\\Ability_Hunter_Pet_Vulture" },
    { "Harpy", "Interface\\Icons\\INV_Misc_MonsterClaw_04" },
    { "Witchwing", "Interface\\Icons\\INV_Misc_MonsterClaw_04" },
    { "Centaur", "Interface\\Icons\\INV_Misc_Head_Centaur_01" },
    { "Kolkar", "Interface\\Icons\\INV_Misc_Head_Centaur_01" },
    { "Koldkar", "Interface\\Icons\\INV_Misc_Head_Centaur_01" },
    { "Kor'kron", "Interface\\Icons\\INV_Misc_Head_Orc_01" },
    { "Grunt", "Interface\\Icons\\INV_Misc_Head_Orc_01" },
    { "Burning Blade", "Interface\\Icons\\INV_Misc_Head_Orc_01" },
    { "Orc", "Interface\\Icons\\INV_Misc_Head_Orc_01" },
    { "Darkspear", "Interface\\Icons\\INV_Misc_Head_Troll_01" },
    { "Troll", "Interface\\Icons\\INV_Misc_Head_Troll_01" },
    { "Tauren", "Interface\\Icons\\INV_Misc_Head_Tauren_01" },
    { "Marine", "Interface\\Icons\\INV_Misc_Head_Human_01" },
    { "Gnoll", "Interface\\Icons\\INV_Misc_Head_Gnoll_01" },
    { "Kobold", "Interface\\Icons\\INV_Misc_Head_Kobold_01" },
    { "Murloc", "Interface\\Icons\\INV_Misc_Head_Murloc_01" },
    { "Wolf", "Interface\\Icons\\Ability_Hunter_Pet_Wolf" },
    { "Trogg", "Interface\\Icons\\Spell_Nature_EarthElemental_Totem" },
    { "Frostmane", "Interface\\Icons\\INV_Misc_Head_Troll_01" },
    { "Grik'nir", "Interface\\Icons\\Spell_Frost_FrostShock" },
    { "Nim", "Interface\\Icons\\INV_Misc_Head_Gnome_01" },
    { "Fizzik", "Interface\\Icons\\INV_Misc_Head_Gnome_01" },
    { "Coppervein", "Interface\\Icons\\INV_Misc_Head_Dwarf_01" },
    { "Brakk", "Interface\\Icons\\INV_Misc_Head_Dwarf_01" },
}
local function NameIcon(name)
    for _, e in ipairs(NAME_ICONS) do
        if name and name:find(e[1], 1, true) then return e[2] end
    end
end
local FALLBACK = {
    [1] = "Interface\\Icons\\Ability_Hunter_Pet_Wolf",       -- beast
    [2] = "Interface\\Icons\\INV_Misc_Head_Dragon_01",       -- dragonkin
    [3] = "Interface\\Icons\\Spell_Shadow_SummonImp",        -- demon
    [4] = "Interface\\Icons\\Spell_Frost_SummonWaterElemental", -- elemental
    [6] = "Interface\\Icons\\Spell_Shadow_RaiseDead",        -- undead
    [7] = "Interface\\Icons\\Ability_Warrior_Charge",        -- humanoid
    [8] = "Interface\\Icons\\Spell_Nature_Polymorph_Cow",    -- critter
    [9] = "Interface\\Icons\\INV_Gizmo_02",                  -- mechanical
}
local TOKENS = { "player", "target", "mouseover", "targettarget", "focus", "party1", "party2", "party3", "party4",
    "boss1", "boss2", "boss3", "boss4" }

local function NewSlot(guid)
    local s = CreateFrame("Frame", nil, order)
    s:SetWidth(64)
    s:SetHeight(80)
    s.ring = Tex(s, "BACKGROUND", "Interface\\Buttons\\WHITE8X8", 56, 56)
    s.ring:SetPoint("TOP", 0, 0)
    s.portrait = Tex(s, "ARTWORK", nil, 50, 50)
    s.portrait:SetPoint("CENTER", s.ring, "CENTER")
    s.skull = Tex(s, "OVERLAY", "Interface\\TargetingFrame\\UI-TargetingFrame-Skull", 26, 26)
    s.skull:SetPoint("CENTER", s.portrait, "CENTER")
    s.skull:Hide()
    s.init = s:CreateFontString(nil, "OVERLAY", "NumberFontNormal")
    s.init:SetPoint("TOPRIGHT", s.ring, "TOPRIGHT", 2, 2)
    s.prone = s:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    s.prone:SetPoint("BOTTOM", s.ring, "BOTTOM", 0, 2)
    s.bar = CreateFrame("StatusBar", nil, s)
    s.bar:SetStatusBarTexture("Interface\\TargetingFrame\\UI-StatusBar")
    s.bar:SetPoint("TOP", s.ring, "BOTTOM", 0, -2)
    s.bar:SetWidth(56)
    s.bar:SetHeight(8)
    local bg = Tex(s.bar, "BACKGROUND", "Interface\\Buttons\\WHITE8X8")
    bg:SetAllPoints()
    bg:SetVertexColor(0, 0, 0, 0.7)
    s.hp = s.bar:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    s.hp:SetPoint("CENTER", 0, 0)
    s.hp:SetFont(STANDARD_TEXT_FONT, 8, "OUTLINE")
    s.name = s:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    s.name:SetPoint("TOP", s.bar, "BOTTOM", 0, -1)
    s.name:SetWidth(70)
    s.name:SetHeight(11)
    s.arrow = Tex(s, "OVERLAY", "Interface\\Minimap\\MinimapArrow", 22, 22)
    s.arrow:SetPoint("BOTTOM", s.ring, "TOP", 0, -6)
    s.arrow:SetTexCoord(0, 1, 1, 0)        -- point down at the active combatant
    s.arrow:Hide()
    -- enemies that could make an Opportunity Attack on you
    s.threat = Tex(s, "OVERLAY", "Interface\\CURSOR\\Attack", 22, 22)
    s.threat:SetPoint("TOPLEFT", s.ring, "TOPLEFT", -6, 6)
    s.threat:SetVertexColor(1, 0.25, 0.2)
    s.threat:Hide()
    -- whoever's turn it is gets a pulsing glow around their portrait
    s.glow = s:CreateTexture(nil, "OVERLAY")
    s.glow:SetTexture("Interface\\Buttons\\UI-ActionButton-Border")
    s.glow:SetBlendMode("ADD")
    s.glow:SetPoint("CENTER", s.ring, "CENTER")
    s.glow:SetWidth(112)
    s.glow:SetHeight(112)
    s.glow:Hide()
    -- click to target (secure: attributes can only change outside WoW combat lockdown)
    s.click = CreateFrame("Button", nil, s, "SecureActionButtonTemplate")
    s.click:SetAllPoints(s)                  -- (the whole slot: anchored to the ring - a texture - it came out 0 x 0)
    s.click:EnableMouse(true)
    s.click:SetFrameLevel(s:GetFrameLevel() + 10)  -- above the slot's own bar and anything else in it
    s.click:RegisterForClicks("AnyUp")
    s.click:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_BOTTOM")
        GameTooltip:AddLine(s.data and s.data.name or "?")
        if s.data then
            GameTooltip:AddLine(string.format("HP %d / %d   Initiative %s", s.data.hp, s.data.max, s.data.init), 1, 1, 1)
            GameTooltip:AddLine("Click to target", 0.6, 0.6, 0.6)
            local same = 0
            for _, o in pairs(slotByGuid) do
                if o:IsShown() and o.data and o.data.name == s.data.name then same = same + 1 end
            end
            if same > 1 and not s.unit then
                GameTooltip:AddLine(string.format("%d share this name: a click takes the nearest - click again for the next.", same),
                    1, 0.82, 0.2, true)
            end
        end
        GameTooltip:Show()
    end)
    s.click:SetScript("OnLeave", function() GameTooltip:Hide() end)
    s.click:SetScript("PostClick", function(self, button)
        -- several with this name: the click took the nearest - if that isn't this one, say so (another click moves on)
        local tg = UnitGUID("target")
        if s.data and tg and s.guid and tg:upper() ~= s.guid:upper() and UnitName("target") == s.data.name then
            UIErrorsFrame:AddMessage("That's another " .. s.data.name .. " - click again for the next one.", 1, 0.82, 0.2)
        end
        if DnD_PortraitDebug then
            DEFAULT_CHAT_FRAME:AddMessage(string.format("|cffffd100[portrait]|r %s click; macro %q; lockdown %s; target now: %s",
                tostring(button), tostring(self:GetAttribute("macrotext")), tostring(InCombatLockdown()), tostring(UnitName("target"))))
        end
    end)
    -- lit while the creature it stands for is under the mouse in the world
    s.hover = s:CreateTexture(nil, "OVERLAY")
    s.hover:SetTexture("Interface\\Buttons\\ButtonHilight-Square")
    s.hover:SetBlendMode("ADD")
    s.hover:SetPoint("CENTER", s.ring, "CENTER")
    s.hover:SetWidth(66)
    s.hover:SetHeight(66)
    s.hover:Hide()
    s.guid = guid
    slotByGuid[guid] = s
    return s
end

local function TryPortraits()
    -- benilla (the open-source client, tried 2026-12-02): SetPortraitTexture binds the texture to the token LIVE and
    -- draws only a fixed list of tokens (no "mouseover"), where Wow.exe takes a snapshot - a slot bound once to the
    -- mouseover went blank, and one bound to "target" would follow every new target. There: the live portrait on the
    -- target's slot only, the name icon on the rest. (BenillaGetNumScriptErrors exists only in benilla.)
    if BenillaGetNumScriptErrors then
        local tg = UnitGUID("target")
        tg = tg and tg:upper()
        for g, s in pairs(slotByGuid) do
            if s.data and not s.data.me then
                if tg and g:upper() == tg then
                    SetPortraitTexture(s.portrait, "target")
                    s.portrait:SetTexCoord(0, 1, 0, 1)
                    s.live = true
                elseif s.live then
                    s.portrait:SetTexture(NameIcon(s.data.name) or FALLBACK[s.data.kind] or "Interface\\Icons\\INV_Misc_QuestionMark")
                    s.portrait:SetTexCoord(0.08, 0.92, 0.08, 0.92)
                    s.live = false
                end
            end
        end
        return
    end
    for _, token in ipairs(TOKENS) do
        local g = UnitGUID(token)
        local s = g and slotByGuid[g]
        if s and UnitExists(token) and not s.hasPortrait then
            SetPortraitTexture(s.portrait, token)
            s.portrait:SetTexCoord(0, 1, 0, 1)
            s.hasPortrait = true
        end
    end
end

local secureDirty = false
local function RenderOrder()
    for _, s in pairs(slotByGuid) do s:Hide() end
    local list = {}
    for _, c in ipairs(S.order) do if c and not c.gone then table.insert(list, c) end end
    if DnD_OnOrder then DnD_OnOrder(list) end      -- the benilla client's tactical camera (DnDBenilla.lua)
    local w = 70
    order:SetWidth(math.max(10, #list * w))
    secureDirty = false
    for n, c in ipairs(list) do
        local s = slotByGuid[c.guid] or NewSlot(c.guid)
        s.data = c
        s:ClearAllPoints()
        s:SetPoint("TOPLEFT", order, "TOPLEFT", (n - 1) * w, c.cur and 0 or -6)
        if not s.hasPortrait then
            if c.me then
                SetPortraitTexture(s.portrait, "player")
                s.portrait:SetTexCoord(0, 1, 0, 1)
                s.hasPortrait = true
            else
                s.portrait:SetTexture(NameIcon(c.name) or FALLBACK[c.kind] or "Interface\\Icons\\INV_Misc_QuestionMark")
                s.portrait:SetTexCoord(0.08, 0.92, 0.08, 0.92)
            end
        end
        local r, g, b = 0.75, 0.22, 0.18
        if c.player then r, g, b = 0.25, 0.55, 1 end
        if c.cur then r, g, b = 1, 0.82, 0.2 end
        s.ring:SetVertexColor(r, g, b, 1)
        s.ring:SetWidth(c.cur and 60 or 54)
        s.ring:SetHeight(c.cur and 60 or 54)
        Shown(s.arrow, c.cur)
        Shown(s.glow, c.cur)
        Shown(s.threat, S.threat and S.threat[c.idx])
        if c.me then s.glow:SetVertexColor(0.45, 0.85, 1) else s.glow:SetVertexColor(1, 0.8, 0.25) end
        s.portrait:SetDesaturated(not c.alive)
        Shown(s.skull, not c.alive)
        s.init:SetText(c.init)
        -- PRONE, and CONC for a caster holding a concentration spell (break it by hitting them)
        if c.down == "S" then
            s.prone:SetText("|cffff4040DOWN|r\n|cffffd100stable|r")
        elseif c.down and c.down:sub(1, 1) == "D" then
            -- death saves: successes in green, failures in red
            s.prone:SetText("|cffff4040DOWN|r\n|cff40ff40" .. c.down:sub(2, 2) .. "|r/|cffff4040" .. c.down:sub(3, 3) .. "|r")
        else
            -- PRONE, CONC, and the first of its conditions (Held, Asleep...) - two lines at most
            local tags = {}
            if c.prone then tags[#tags + 1] = "|cffff8000PRONE|r" end
            if c.conc then tags[#tags + 1] = "|cffb48cffCONC|r" end
            local colour = { Held = "ffd100", Asleep = "9ad0ff", Stunned = "ffd100", Restrained = "c8a060", Entranced = "d080ff",
                Turned = "fff0c0", Frightened = "ff80ff", Poisoned = "60e060", Burning = "ff8040", Blessed = "fff080",
                Shielded = "80c0ff", Hexed = "b060ff", Raging = "ff4040" }
            for cond in (c.conds or ""):gmatch("[^,]+") do
                if #tags < 2 then tags[#tags + 1] = "|cff" .. (colour[cond] or "e0e0e0") .. cond:upper() .. "|r" end
            end
            s.prone:SetText(table.concat(tags, "\n"))
        end
        s.bar:SetMinMaxValues(0, math.max(1, c.max))
        s.bar:SetValue(c.hp)
        if c.player then s.bar:SetStatusBarColor(0.2, 0.8, 0.3) else s.bar:SetStatusBarColor(0.85, 0.2, 0.15) end
        s.hp:SetText(c.alive and (c.hp .. "/" .. c.max) or "")
        local tg = UnitGUID("target")
        if not c.me and tg and c.guid and tg:upper() == c.guid:upper() then
            s.name:SetText("|cff40ff40> " .. c.name .. " <|r")    -- your target
        else
            s.name:SetText(c.me and "|cff80c0ffYou|r" or c.name)
        end
        s:SetAlpha(c.alive and 1 or 0.55)
        if not InCombatLockdown() then
            -- the server engages the fight's creatures as "boss1".."boss4" (SyncBossUnits in DndCombat.cpp): a unit id
            -- targets exactly that creature, where a name takes the nearest of the ones that share it
            s.unit = nil
            for b = 1, 4 do
                local bg = UnitGUID("boss" .. b)
                if bg and c.guid and bg:upper() == c.guid:upper() then s.unit = "boss" .. b end
            end
            if s.unit then
                s.click:SetAttribute("type", "target")
                s.click:SetAttribute("unit", s.unit)
            else
                s.click:SetAttribute("type", "macro")
                s.click:SetAttribute("macrotext", "/targetexact " .. c.name)
            end
        else
            secureDirty = true
        end
        s:Show()
    end
    TryPortraits()
    orderTitle:SetText("|cffffd100" .. (S.title or "") .. "|r   Round " .. (S.round or 0))
    order:Show()
end

---------------------------------------------------------------------------- action HUD
local hud = MakePanel("DnDHud", 420, 74)
hud:Hide()
local turnText = hud:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
hud.conc = hud:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
turnText:SetPoint("TOPLEFT", 12, -9)
hud.conc:SetPoint("LEFT", turnText, "RIGHT", 14, -1)       -- "Concentrating: Bless" (RenderHud)

local function Pip(label, x)
    local t = Tex(hud, "ARTWORK", MEDIA .. "disc", 18, 18)
    t:SetPoint("TOPLEFT", x, -34)
    local fs = hud:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    fs:SetPoint("LEFT", t, "RIGHT", 3, 0)
    fs:SetText(label)
    return t, fs
end
local pipAction, pipActionText = Pip("Action", 12)
local pipBonus, pipBonusText = Pip("Bonus", 86)
local pipReact, pipReactText = Pip("Reaction", 152)

local moveBar = CreateFrame("StatusBar", nil, hud)
moveBar:SetStatusBarTexture("Interface\\TargetingFrame\\UI-StatusBar")
moveBar:SetStatusBarColor(0.95, 0.78, 0.25)
moveBar:SetPoint("BOTTOMLEFT", 12, 9)
moveBar:SetWidth(240)
moveBar:SetHeight(12)
local moveBg = Tex(moveBar, "BACKGROUND", "Interface\\Buttons\\WHITE8X8")
moveBg:SetAllPoints()
moveBg:SetVertexColor(0, 0, 0, 0.6)
local moveText = moveBar:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
moveText:SetPoint("CENTER")
local distText = hud:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
distText:SetPoint("TOPLEFT", 236, -38)

local endBtn = CreateFrame("Button", "DnDEndTurn", hud, "UIPanelButtonTemplate")
endBtn:SetWidth(120)
endBtn:SetHeight(44)
endBtn:SetPoint("RIGHT", -12, 0)
endBtn:SetText("End Turn")
endBtn:SetScript("OnClick", function() Send("endturn") end)
local endKey = endBtn:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
endKey:SetPoint("TOP", endBtn, "BOTTOM", 0, 1)

local glow = Tex(hud, "BACKGROUND", "Interface\\Buttons\\WHITE8X8")
glow:SetPoint("TOPLEFT", -3, 3)
glow:SetPoint("BOTTOMRIGHT", 3, -3)
glow:SetVertexColor(1, 0.8, 0.2, 0)

-- Opportunity Attack warning: who threatens you and what moving away costs
local threatBox = CreateFrame("Frame", nil, hud)
threatBox:SetPoint("TOPLEFT", hud, "BOTTOMLEFT", 0, -2)
threatBox:SetPoint("TOPRIGHT", hud, "BOTTOMRIGHT", 0, -2)
threatBox:SetHeight(22)
threatBox:SetBackdrop(BACKDROP)
threatBox:SetBackdropColor(0.35, 0.03, 0.02, 0.85)
threatBox:SetBackdropBorderColor(1, 0.25, 0.2, 1)
threatBox:Hide()
local threatText = threatBox:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
threatText:SetPoint("CENTER")
threatText:SetTextColor(1, 0.85, 0.8)

local function RenderThreat()
    local names = {}
    for i in pairs(S.threat or {}) do
        local c = S.order[i]
        if c and c.alive then table.insert(names, c.name) end
    end
    if not S.inCombat or #names == 0 then threatBox:Hide() return end
    local who = #names == 1 and names[1] or (#names .. " enemies")
    threatText:SetText("|TInterface\\CURSOR\\Attack:14|t  " .. who .. (#names == 1 and " threatens" or " threaten") ..
        " you - moving away provokes an |cffff6040Opportunity Attack|r")
    -- the card grows with the text (a long creature name), centred under the turn bar
    threatBox:ClearAllPoints()
    threatBox:SetPoint("TOP", hud, "BOTTOM", 0, -2)
    threatBox:SetWidth(math.max(hud:GetWidth(), threatText:GetStringWidth() + 28))
    threatBox:Show()
end

local function SetPip(t, fs, on, r, g, b)
    if on then t:SetVertexColor(r, g, b, 1) fs:SetTextColor(1, 1, 1) else t:SetVertexColor(0.25, 0.25, 0.25, 1) fs:SetTextColor(0.4, 0.4, 0.4) end
end

local function CurrentName()
    for _, c in ipairs(S.order) do if c and c.cur then return c.name end end
    return "..."
end

local function RenderHud()
    if not S.inCombat then hud:Hide() return end
    hud:Show()
    turnText:SetText(S.myTurn and (S.sphereTurn and "|cffff8000Your Flaming Sphere's turn|r" or "|cffffd100Your turn|r") or ("|cff999999Waiting for " .. CurrentName() .. "...|r"))
    SetPip(pipAction, pipActionText, S.action, 0.25, 0.9, 0.3)
    SetPip(pipBonus, pipBonusText, S.bonus, 1, 0.6, 0.15)
    SetPip(pipReact, pipReactText, S.reaction, 0.75, 0.45, 1)
    local left = math.max(0, S.moveMax - S.moved)
    moveBar:SetMinMaxValues(0, math.max(0.1, S.moveMax))
    moveBar:SetValue(left)
    moveText:SetText(string.format("Movement  %.1f / %.1f m", left, S.moveMax))
    if S.myTurn then endBtn:Enable() else endBtn:Disable() end
    if hud.conc then hud.conc:SetText(S.concName and S.concName ~= "" and ("|cffb48cffConcentrating:|r " .. S.concName) or "") end
    local key = GetBindingKey("DND_ENDTURN")
    endKey:SetText(key and ("[" .. key .. "]") or "")
end

---------------------------------------------------------------------------- status bar (always on)
-- Above the action bars: level and class, a health bar (temporary HP and the Arcane Ward shown on top of it), armour
-- class on a shield, spell slots per level as pips, and the short rests left.
local strip = CreateFrame("Frame", "DnDStrip", UIParent)
local RenderStrip
do
    strip:SetWidth(470)
    strip:SetHeight(40)
    strip:SetPoint("BOTTOM", MainMenuBar, "TOP", 0, 44)
    strip:SetBackdrop(BACKDROP)
    strip:SetBackdropColor(0.05, 0.04, 0.03, 0.85)
    strip:SetBackdropBorderColor(GOLD[1] * 0.8, GOLD[2] * 0.8, GOLD[3] * 0.8, 1)
    local who = strip:CreateFontString(nil, "OVERLAY")
    who:SetFont("Fonts\\MORPHEUS.TTF", 13, "OUTLINE")
    who:SetTextColor(GOLD[1] + 0.1, GOLD[2] + 0.1, GOLD[3] + 0.1)
    who:SetPoint("TOPLEFT", 10, -6)
    who:SetWidth(90)
    who:SetJustifyH("LEFT")
    local sub = strip:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    sub:SetPoint("TOPLEFT", who, "BOTTOMLEFT", 0, -1)
    sub:SetWidth(90)
    sub:SetJustifyH("LEFT")
    -- health
    local hpBg = strip:CreateTexture(nil, "BORDER")
    hpBg:SetTexture("Interface\\Buttons\\WHITE8X8")
    hpBg:SetVertexColor(0.12, 0.03, 0.03, 0.9)
    hpBg:SetPoint("TOPLEFT", 104, -9)
    hpBg:SetWidth(150)
    hpBg:SetHeight(22)
    local hpBar = strip:CreateTexture(nil, "ARTWORK")
    hpBar:SetTexture("Interface\\TargetingFrame\\UI-StatusBar")
    hpBar:SetVertexColor(0.75, 0.12, 0.1)
    hpBar:SetPoint("TOPLEFT", hpBg, "TOPLEFT")
    hpBar:SetHeight(22)
    local extraBar = strip:CreateTexture(nil, "ARTWORK")
    extraBar:SetTexture("Interface\\TargetingFrame\\UI-StatusBar")
    extraBar:SetPoint("TOPLEFT", hpBar, "TOPRIGHT")
    extraBar:SetHeight(22)
    local hpText = strip:CreateFontString(nil, "OVERLAY")
    hpText:SetFont("Fonts\\FRIZQT__.TTF", 12, "OUTLINE")
    hpText:SetPoint("CENTER", hpBg, "CENTER")
    -- armour class
    local shield = strip:CreateTexture(nil, "ARTWORK")
    shield:SetTexture("Interface\\Icons\\INV_Shield_06")
    shield:SetTexCoord(0.08, 0.92, 0.08, 0.92)
    shield:SetWidth(24)
    shield:SetHeight(24)
    shield:SetPoint("LEFT", hpBg, "RIGHT", 10, 5)
    local acText = strip:CreateFontString(nil, "OVERLAY")
    acText:SetFont("Fonts\\FRIZQT__.TTF", 14, "THICKOUTLINE")
    acText:SetPoint("CENTER", shield, "CENTER", 0, -1)
    local acLabel = strip:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    acLabel:SetPoint("TOP", shield, "BOTTOM", 0, 2)
    acLabel:SetText("AC")
    -- spell slots: a row of pips per level
    local ROMAN = { "I", "II", "III", "IV", "V", "VI" }
    local slotRow = CreateFrame("Frame", nil, strip)
    slotRow:SetPoint("LEFT", hpBg, "RIGHT", 46, 0)
    slotRow:SetWidth(120)
    slotRow:SetHeight(30)
    local slotLabels, pips = {}, {}
    for l = 1, 4 do                                  -- (4th-level slots: Razorman Christmas's levels 7 - 8)
        local lab = slotRow:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
        lab:SetWidth(18)
        lab:SetJustifyH("RIGHT")
        slotLabels[l] = lab
        pips[l] = {}
        for i = 1, 4 do pips[l][i] = Tex(slotRow, "ARTWORK", MEDIA .. "disc", 10, 10) end
    end
    -- short rests
    local rests = {}
    for i = 1, 2 do
        local t = strip:CreateTexture(nil, "ARTWORK")
        t:SetTexture("Interface\\Icons\\Spell_Nature_Sleep")
        t:SetTexCoord(0.08, 0.92, 0.08, 0.92)
        t:SetWidth(16)
        t:SetHeight(16)
        t:SetPoint("RIGHT", strip, "RIGHT", -10 - (2 - i) * 19, 4)
        rests[i] = t
    end
    local restLabel = strip:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    restLabel:SetPoint("TOPRIGHT", rests[2], "BOTTOMRIGHT", 0, -1)
    restLabel:SetText("Rests")
    do  -- the Journal (DnDJournal.lua): the campaign's story so far
        local jb = CreateFrame("Button", nil, strip)
        jb:SetWidth(20)
        jb:SetHeight(20)
        jb:SetPoint("RIGHT", rests[1], "LEFT", -10, 0)
        jb:SetNormalTexture("Interface\\Icons\\INV_Misc_Book_09")
        jb:GetNormalTexture():SetTexCoord(0.08, 0.92, 0.08, 0.92)
        jb:SetHighlightTexture("Interface\\Buttons\\ButtonHilight-Square", "ADD")
        jb:SetScript("OnClick", function() if DnD_ToggleJournal then DnD_ToggleJournal() end end)
        jb:SetScript("OnEnter", function(self)
            GameTooltip:SetOwner(self, "ANCHOR_TOP")
            GameTooltip:AddLine("Journal")
            GameTooltip:AddLine("The story so far, your standing, and what you've found. (/journal)", 1, 1, 1, true)
            GameTooltip:Show()
        end)
        jb:SetScript("OnLeave", function() GameTooltip:Hide() end)
    end

    function RenderStrip()
        local sh = S.sheet
        if not sh then strip:Hide() return end
        strip:Show()
        who:SetText(string.format("Level %d", sh.level))
        sub:SetText((sh.subclass or "") ~= "" and (sh.class .. " - " .. sh.subclass) or sh.class)
        -- in Wild Shape: the beast's hit points are the bar (blows take them first), your own beside them
        if sh.beast then
            local bmax = math.max(1, sh.beastMax)
            hpBar:SetWidth(math.max(1, 150 * math.max(0, sh.temp or 0) / bmax))
            extraBar:Hide()
            hpText:SetText(string.format("|cffd8b070%s|r %d / %d  |cffa0a0a0(you %d / %d)|r", sh.beast, sh.temp or 0, bmax, sh.hp, sh.maxhp))
        else
        -- health, with temporary HP / the ward drawn after it
        local max = math.max(1, sh.maxhp)
        local extra = (sh.temp or 0) + (sh.ward or 0)
        local total = math.max(max, sh.hp + extra)
        hpBar:SetWidth(math.max(1, 150 * sh.hp / total))
        if extra > 0 then
            extraBar:Show()
            extraBar:SetWidth(math.max(1, 150 * extra / total))
            if (sh.ward or 0) > 0 then extraBar:SetVertexColor(0.35, 0.85, 1) else extraBar:SetVertexColor(0.5, 0.65, 1) end
        else
            extraBar:Hide()
        end
        hpText:SetText(string.format("%d / %d%s%s", sh.hp, sh.maxhp, (sh.temp or 0) > 0 and (" |cff9ab8ff+" .. sh.temp .. "|r") or "",
            (sh.ward or 0) > 0 and (" |cff70e0ff(ward " .. sh.ward .. ")|r") or ""))
        end
        acText:SetText(sh.ac)
        -- slots: only the levels this character has
        local rows = {}
        for l = 1, 4 do
            local left, maxs = SlotsLeft(l)
            if maxs > 0 then table.insert(rows, l) end
            slotLabels[l]:Hide()
            for i = 1, 4 do pips[l][i]:Hide() end
        end
        if #rows == 0 and #(sh.res or {}) > 0 then
            local RES = { ["Second Wind"] = { "SW", 0.4, 0.95, 0.45 }, ["Action Surge"] = { "AS", 1, 0.8, 0.25 },
                Superiority = { "SD", 1, 0.45, 0.3 }, Rage = { "RG", 1, 0.3, 0.2 }, Ki = { "KI", 0.4, 0.9, 1 },
                ["Wholeness of Body"] = { "WB", 0.5, 1, 0.6 } }
            local n = #sh.res
            local rowH = 30 / math.max(1, n)
            for r, res in ipairs(sh.res) do
                if r > 3 then break end
                local look = RES[res.name] or { "?", 1, 1, 1 }
                local y = -(r - 0.5) * rowH
                slotLabels[r]:ClearAllPoints()
                slotLabels[r]:SetPoint("LEFT", slotRow, "TOPLEFT", 0, y)
                slotLabels[r]:SetText(res.max > 4 and string.format("%s %d/%d", look[1], res.left, res.max) or look[1])
                slotLabels[r]:Show()
                for i = 1, (res.max > 4 and 0 or res.max) do
                    local t = pips[r][i]
                    t:ClearAllPoints()
                    t:SetPoint("LEFT", slotRow, "TOPLEFT", 22 + (i - 1) * 13, y)
                    if i <= res.left then t:SetVertexColor(look[2], look[3], look[4], 1) else t:SetVertexColor(0.18, 0.18, 0.22, 1) end
                    t:Show()
                end
            end
            rows = {}
        end
        local rowH = 30 / math.max(1, #rows)
        for n, l in ipairs(rows) do
            local left, maxs = SlotsLeft(l)
            local y = -(n - 0.5) * rowH
            slotLabels[l]:ClearAllPoints()
            slotLabels[l]:SetPoint("LEFT", slotRow, "TOPLEFT", 0, y)
            slotLabels[l]:SetText(ROMAN[l])
            slotLabels[l]:Show()
            for i = 1, math.min(4, maxs) do
                local t = pips[l][i]
                t:ClearAllPoints()
                t:SetPoint("LEFT", slotRow, "TOPLEFT", 22 + (i - 1) * 13, y)
                t:SetWidth(math.min(10, rowH))               -- (four rows: the pips shrink to fit)
                t:SetHeight(math.min(10, rowH))
                if i <= left then t:SetVertexColor(0.5, 0.6, 1, 1) else t:SetVertexColor(0.18, 0.18, 0.22, 1) end
                t:Show()
            end
        end
        for i = 1, 2 do
            if i <= (sh.rests or 0) then rests[i]:SetVertexColor(1, 1, 1) rests[i]:SetDesaturated(false)
            else rests[i]:SetDesaturated(true) rests[i]:SetVertexColor(0.4, 0.4, 0.4) end
        end
    end
end

---------------------------------------------------------------------------- tactical map
local MAP_R = 110         -- pixel radius
local VIEW = 26           -- yards shown from the centre to the edge
local map = MakePanel("DnDMap", MAP_R * 2 + 12, MAP_R * 2 + 30, "Tactical Map")
map.freeDrag = true
map:Hide()
local mapArea = CreateFrame("Frame", nil, map)
mapArea:SetWidth(MAP_R * 2)
mapArea:SetHeight(MAP_R * 2)
mapArea:SetPoint("BOTTOM", 0, 6)
local mapBg = Tex(mapArea, "BACKGROUND", MEDIA .. "disc")
mapBg:SetAllPoints()
mapBg:SetVertexColor(0.1, 0.12, 0.1, 0.85)
local scaleText = map:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
scaleText:SetPoint("TOPLEFT", 8, -8)
scaleText:SetText("edge " .. VIEW .. " m")
local function Ring(layer, path)
    local t = Tex(mapArea, layer or "ARTWORK", MEDIA .. (path or "ring"))
    t:Hide()
    return t
end
local moveFill = Ring("BORDER", "fill")
local moveRing = Ring("ARTWORK")
local rangeRing = Ring("ARTWORK")
local me = Tex(mapArea, "OVERLAY", "Interface\\Minimap\\MinimapArrow", 24, 24)
me:SetPoint("CENTER")
local north = mapArea:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
north:SetText("N")
local blips = {}

local function Blip(i)
    if blips[i] then return blips[i] end
    local b = {}
    b.zone = Ring("BORDER")
    b.dot = Tex(mapArea, "OVERLAY", MEDIA .. "disc", 12, 12)
    b.sel = Tex(mapArea, "OVERLAY", MEDIA .. "ring", 18, 18)
    b.label = mapArea:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    b.label:SetFont(STANDARD_TEXT_FONT, 8, "OUTLINE")
    blips[i] = b
    return b
end

local function PlaceRing(t, px)
    if px <= 1 then t:Hide() return end
    t:ClearAllPoints()
    t:SetPoint("CENTER", mapArea, "CENTER", 0, 0)
    t:SetWidth(px * 2)
    t:SetHeight(px * 2)
    t:Show()
end

local function MyIndex()
    for i, c in ipairs(S.order) do if c and c.me then return i end end
end

local function TargetDistance()
    local mi = MyIndex()
    local tg = UnitGUID("target")
    if not mi or not tg or not S.pos[mi] then return nil end
    for i, c in ipairs(S.order) do
        if c and c.guid == tg and S.pos[i] then
            local a, b = S.pos[mi], S.pos[i]
            local d = math.sqrt((a[1] - b[1]) ^ 2 + (a[2] - b[2]) ^ 2) - b[3]
            return math.max(0, d), c
        end
    end
end

local function UpdateMap()
    if not S.inCombat then map:Hide() return end
    map:Show()
    local mi = MyIndex()
    local mp = mi and S.pos[mi]
    if not mp then return end
    local scale = MAP_R / VIEW
    local f = GetPlayerFacing() or 0
    local cf, sf = math.cos(f), math.sin(f)

    local left = math.max(0, S.moveMax - S.moved)
    PlaceRing(moveRing, math.min(MAP_R, left * scale))
    moveRing:SetVertexColor(1, 0.85, 0.25, S.myTurn and 0.95 or 0.35)
    PlaceRing(moveFill, math.min(MAP_R, left * scale))
    moveFill:SetVertexColor(1, 0.85, 0.25, S.myTurn and 1 or 0.4)
    if S.hoverRange then
        PlaceRing(rangeRing, math.min(MAP_R, S.hoverRange * scale))
        rangeRing:SetVertexColor(0.35, 0.65, 1, 0.95)
    else
        rangeRing:Hide()
    end
    -- north marker on the rim
    -- north (dx = 1, dy = 0) lands at (right, fwd) = (sin f, cos f)
    north:ClearAllPoints()
    north:SetPoint("CENTER", mapArea, "CENTER", sf * (MAP_R - 8), cf * (MAP_R - 8))

    local tg = UnitGUID("target")
    for i, c in ipairs(S.order) do
        local b = Blip(i)
        local p = S.pos[i]
        if c and p and not c.me then
            local dx, dy = p[1] - mp[1], p[2] - mp[2]
            local fwd = dx * cf + dy * sf
            local right = dx * sf - dy * cf
            local sx, sy = right * scale, fwd * scale
            local dist = math.sqrt(sx * sx + sy * sy)
            if dist <= MAP_R - 4 then
                b.dot:ClearAllPoints()
                b.dot:SetPoint("CENTER", mapArea, "CENTER", sx, sy)
                if not c.alive then b.dot:SetVertexColor(0.4, 0.4, 0.4, 0.8)
                elseif c.player then b.dot:SetVertexColor(0.3, 0.6, 1, 1)
                else b.dot:SetVertexColor(1, 0.25, 0.2, 1) end
                if c.cur then b.dot:SetWidth(16) b.dot:SetHeight(16) else b.dot:SetWidth(11) b.dot:SetHeight(11) end
                b.dot:Show()
                b.label:ClearAllPoints()
                b.label:SetPoint("TOP", b.dot, "BOTTOM", 0, -1)
                b.label:SetText(c.alive and c.name or "")
                b.label:Show()
                -- threat zone: leaving it provokes an opportunity attack
                if c.alive and not c.player then
                    local zr = (MELEE + p[3]) * scale
                    b.zone:ClearAllPoints()
                    b.zone:SetPoint("CENTER", mapArea, "CENTER", sx, sy)
                    b.zone:SetWidth(zr * 2)
                    b.zone:SetHeight(zr * 2)
                    if S.threat and S.threat[i] then
                        b.zone:SetVertexColor(1, 0.1, 0.05, 0.6 + 0.35 * math.sin(GetTime() * 6))
                    else
                        b.zone:SetVertexColor(1, 0.2, 0.15, 0.35)
                    end
                    b.zone:Show()
                else
                    b.zone:Hide()
                end
                if tg and c.guid == tg then
                    b.sel:ClearAllPoints()
                    b.sel:SetPoint("CENTER", b.dot, "CENTER")
                    b.sel:Show()
                else
                    b.sel:Hide()
                end
            else
                b.dot:Hide() b.label:Hide() b.zone:Hide() b.sel:Hide()
            end
        else
            b.dot:Hide() b.label:Hide() b.zone:Hide() b.sel:Hide()
        end
    end
    for i = #S.order + 1, #blips do
        local b = blips[i]
        b.dot:Hide() b.label:Hide() b.zone:Hide() b.sel:Hide()
    end

    local d, c = TargetDistance()
    if d then
        local col = "|cffffffff"
        if S.hoverRange then col = (d <= S.hoverRange) and "|cff40ff40" or "|cffff4040" end
        distText:SetText(string.format("Target: %s%.1f m|r", col, d))
    else
        distText:SetText("|cff777777No target|r")
    end
end

---------------------------------------------------------------------------- hovered spell -> range ring
local function HoveredSpellRange()
    if not GameTooltip:IsShown() then return nil end
    local name = GameTooltip:GetSpell()
    local sp = name and SPELLS[name]
    if not sp or (sp.range == nil and sp.aoe == nil) then return nil end
    local r = sp.range or sp.aoe                  -- (a spell all round you: its reach, centred on you)
    if r == 0 then r = MELEE end
    if sp.jump then
        -- the leap itself (DndRules.cpp JumpDistance): Strength x 0.75 m, at least 4.5; Enhanced Leap triples it
        -- (Athlete, a gale or Step of the Wind add more than the ring shows)
        local str = S.sheet and S.sheet.abil and S.sheet.abil[1] or 10
        r = math.max(4.5, str * 0.75) * (UnitBuff("player", "Enhanced Leap") and 3 or 1)
    end
    return r
end

---------------------------------------------------------------------------- greyed-out action buttons
local BAR_PREFIXES = { "ActionButton", "MultiBarBottomLeftButton", "MultiBarBottomRightButton", "MultiBarRightButton",
    "MultiBarLeftButton", "BonusActionButton" }

local function ActionSpellName(action)
    local kind, id, _, spellId = GetActionInfo(action)
    if kind ~= "spell" then return nil end
    if spellId then return (GetSpellInfo(spellId)) end
    return (GetSpellName(id, BOOKTYPE_SPELL))
end

if DnD_UpcastSetup then DnD_UpcastSetup(SPELLS, function() return S.sheet end) end
local function Blocked(name)
    local sp = SPELLS[name]
    if not sp then return false end
    if S.sphereTurn and S.inCombat and S.myTurn then return name ~= "Flaming Sphere" and name ~= "End Turn" end
    if name == S.dartSpell and S.inCombat and S.myTurn and (S.darts or 0) > 0 then return false end   -- a dart/ray still to send
    if sp.combat and not S.inCombat then return true end
    if sp.rest and (S.inCombat or (S.sheet and S.sheet.rests <= 0)) then return true end
    local picks = S.sheet and S.sheet.picks or ""
    local atWill = (name == "Mage Armor" and picks:find("inv:Armor of Shadows", 1, true)) or
        (name == "False Life" and picks:find("inv:Fiendish Vigour", 1, true))
    if sp.slot and not atWill and SlotsLeft(DnD_UpcastLevel and DnD_UpcastLevel(name) or sp.slot, true) <= 0 then return true end
    if sp.res and S.sheet then                       -- Second Wind / Action Surge spent, out of dice, rage, ki, points
        for _, r in ipairs(S.sheet.res or {}) do
            if r.name == sp.res and (r.left or 0) < (sp.resCost or 1) then return true end
        end
    end
    if S.inCombat then
        if not S.myTurn then return true end
        if sp.cost == "action" and not S.action then return true end
        if sp.cost == "bonus" and not S.bonus then return true end
        if sp.cost == "hide" then                    -- Cunning Action (rogue 2+) makes Hide a Bonus Action
            local cunning = S.sheet and S.sheet.class == "Rogue" and (S.sheet.level or 1) >= 2
            if (cunning and not S.bonus) or (not cunning and not S.action) then return true end
        end
    end
    return false
end

local function GreyButton(button)
    if not button or not button.action then return end
    local icon = _G[button:GetName() .. "Icon"]
    if not icon then return end
    local name = ActionSpellName(button.action)
    if name and Blocked(name) then
        icon:SetDesaturated(1)
        icon:SetVertexColor(0.45, 0.45, 0.45)
        button.dndGrey = true
    elseif button.dndGrey then
        icon:SetDesaturated(nil)
        button.dndGrey = nil
        icon:SetVertexColor(1, 1, 1)
    end
end
hooksecurefunc("ActionButton_UpdateUsable", GreyButton)

local function RefreshButtons()
    for _, prefix in ipairs(BAR_PREFIXES) do
        for i = 1, 12 do
            local b = _G[prefix .. i]
            if b and b:IsVisible() and b.action then ActionButton_UpdateUsable(b) end
        end
    end
end

---------------------------------------------------------------------------- character panel (C)
local STAT_INFO = {
    { "Strength", "STR", "Melee attack and damage rolls, Athletics (Shove), jump distance (Strength x 0.75 m)." },
    { "Dexterity", "DEX", "Armour Class, initiative, finesse and ranged attacks, Dexterity saves (Burning Hands, Grease)." },
    { "Constitution", "CON", "Hit points per level and Constitution saves." },
    { "Intelligence", "INT", "Wizard spellcasting: spell attack bonus and spell save DC. History, Arcana, Investigation." },
    { "Wisdom", "WIS", "Perception, insight and Wisdom saves." },
    { "Charisma", "CHA", "Persuasion, deception and intimidation in dialogue." },
}

local function SetStatRow(frame, label, value, tip1, tip2)
    if not frame then return end
    local l = _G[frame:GetName() .. "Label"]
    local v = _G[frame:GetName() .. "StatText"]
    if l then l:SetText(label .. ":") end
    if v then v:SetText(value) end
    frame.tooltip = HIGHLIGHT_FONT_COLOR_CODE .. tip1 .. FONT_COLOR_CODE_CLOSE
    frame.tooltip2 = tip2
    frame:Show()
end

local leftHeader, rightHeader
local function ApplyCharacterPanel()
    local sh = S.sheet
    if not sh or not PlayerStatFrameLeft1 then return end
    if PlayerStatFrameLeftDropDown then PlayerStatFrameLeftDropDown:Hide() end
    if PlayerStatFrameRightDropDown then PlayerStatFrameRightDropDown:Hide() end
    for i = 1, 5 do local m = _G["MagicResFrame" .. i] if m then m:Hide() end end
    if not leftHeader then
        leftHeader = PlayerStatFrameLeft1:GetParent():CreateFontString(nil, "OVERLAY", "GameFontNormal")
        leftHeader:SetPoint("BOTTOMLEFT", PlayerStatFrameLeft1, "TOPLEFT", 2, 4)
        leftHeader:SetText("Ability Scores")
        rightHeader = PlayerStatFrameRight1:GetParent():CreateFontString(nil, "OVERLAY", "GameFontNormal")
        rightHeader:SetPoint("BOTTOMLEFT", PlayerStatFrameRight1, "TOPLEFT", 2, 4)
        rightHeader:SetText(string.format("Level %d %s", sh.level, (DnD_ClassSplitText and DnD_ClassSplitText() ~= "" and DnD_ClassSplitText()) or sh.class))
    end
    rightHeader:SetText(string.format("Level %d %s", sh.level, (DnD_ClassSplitText and DnD_ClassSplitText() ~= "" and DnD_ClassSplitText()) or sh.class))
    for i = 1, 6 do
        local info = STAT_INFO[i]
        local v = sh.abil[i]
        SetStatRow(_G["PlayerStatFrameLeft" .. i], info[2], string.format("|cffffffff%d|r  (%s)", v, ModStr(v)),
            string.format("%s %d (%s)", info[1], v, ModStr(v)), info[3] .. (DnD_SaveTip and DnD_SaveTip(i) or ""))
    end
    local dexMod = ModStr(sh.abil[2])
    SetStatRow(PlayerStatFrameRight1, "Armour Class", "|cffffffff" .. sh.ac .. "|r", "Armour Class " .. sh.ac,
        "Attack rolls must meet or beat this to hit you. 10 + DEX, or your armour's base, or Mage Armor (13 + DEX).")
    SetStatRow(PlayerStatFrameRight2, "Hit Points", string.format("|cffffffff%d/%d|r%s", sh.hp, sh.maxhp,
        sh.temp > 0 and ("|cff80c0ff+" .. sh.temp .. "|r") or ""), "Hit Points",
        sh.hpText)
    SetStatRow(PlayerStatFrameRight3, "Initiative", "|cffffffff" .. dexMod .. "|r", "Initiative " .. dexMod,
        "d20 + DEX modifier when combat starts. Movement: " .. sh.speed .. " m per turn.")
    SetStatRow(PlayerStatFrameRight4, "Proficiency", "|cffffffff+" .. sh.prof .. "|r", "Proficiency Bonus +" .. sh.prof,
        "Added to attacks with proficient weapons and spells, and to proficient saving throws (" ..
        sh.class .. ": " .. sh.saveText .. ").")
    if sh.fighter then
        SetStatRow(PlayerStatFrameRight5, sh.dcName, "|cffffffff" .. sh.dc .. "|r", sh.dcName .. " " .. sh.dc,
            sh.dcText)
        SetStatRow(PlayerStatFrameRight6, "Weapon Attack", "|cffffffff+" .. sh.atk .. "|r", "Weapon Attack +" .. sh.atk,
            "d20 + proficiency + STR (or DEX with a finesse weapon) against the target's Armour Class.")
    else
        SetStatRow(PlayerStatFrameRight5, "Spell Save DC", "|cffffffff" .. sh.dc .. "|r", "Spell Save DC " .. sh.dc,
            "8 + proficiency + " .. sh.castAbil .. " modifier. Enemies roll a saving throw against this.")
        SetStatRow(PlayerStatFrameRight6, "Spell Attack", "|cffffffff+" .. sh.atk .. "|r", "Spell Attack +" .. sh.atk,
            "d20 + proficiency + " .. sh.castAbil .. " modifier against the target's Armour Class.")
    end
end
if PaperDollFrame_UpdateStats then hooksecurefunc("PaperDollFrame_UpdateStats", ApplyCharacterPanel) end
if UpdatePaperdollStats then hooksecurefunc("UpdatePaperdollStats", ApplyCharacterPanel) end

---------------------------------------------------------------------------- the old floating sheet (/dnd sheet)
local sheet = MakePanel("DnDSheet", 250, 440, "Character Sheet")
sheet.freeDrag = true
sheet:SetFrameStrata("DIALOG")             -- above the roll feed and the log it can overlap
sheet:Hide()
local sheetText = sheet:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
sheetText:SetPoint("TOPLEFT", 14, -30)
sheetText:SetWidth(222)                    -- long lines (racial traits) wrap inside the panel
sheetText:SetJustifyH("LEFT")
local close = CreateFrame("Button", nil, sheet, "UIPanelCloseButton")
close:SetPoint("TOPRIGHT", 0, 0)

local function RenderSheet()
    local sh = S.sheet
    if not sh or not DnD_SheetColumns then return end
    -- everything the server knows, in two columns (DnDSaves.lua lays it out)
    local left, right = DnD_SheetColumns({ sh = sh, skills = S.skills, background = S.background, created = S.created, build = S.build })
    if not sheet.right then
        sheet:SetWidth(600)
        sheetText:SetFontObject(GameFontHighlightSmall)
        sheetText:SetWidth(282)
        sheetText:SetJustifyH("LEFT")
        sheet.right = sheet:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        sheet.right:SetPoint("TOPLEFT", 306, -30)
        sheet.right:SetWidth(280)
        sheet.right:SetJustifyH("LEFT")
    end
    sheetText:SetText(table.concat(left, "\n"))
    sheet.right:SetText(table.concat(right, "\n"))
    sheet:SetHeight(math.max(120, math.max(sheetText:GetHeight(), sheet.right:GetHeight()) + 44))
end
DnD_RenderSheet = RenderSheet             -- (DnDEffects.lua redraws an open sheet as buffs change)

---------------------------------------------------------------------------- hide what D&D doesn't use
local function StripWowUi()
    if PlayerFrameManaBar then
        PlayerFrameManaBar:Hide()
        PlayerFrameManaBar:SetScript("OnShow", PlayerFrameManaBar.Hide)
    end
    -- (the Talents button opens the Classes window now: DnDClasses.lua)
    if SetActionBarToggles and not InCombatLockdown() then
        -- the bottom left bar always; the others as the player has them - and the bottom right once anything is on it
        local _, br, r1, r2 = GetActionBarToggles()
        for slot = 49, 60 do if HasAction(slot) then br = 1 break end end
        SetActionBarToggles(1, br, r1, r2, 1)
        if MultiActionBar_Update then MultiActionBar_Update() end
    end
    if not InCombatLockdown() and not GetBindingKey("DND_ENDTURN") and (GetBindingAction("SHIFT-SPACE") or "") == "" then
        SetBinding("SHIFT-SPACE", "DND_ENDTURN")
        SaveBindings(GetCurrentBindingSet())
    end
end

---------------------------------------------------------------------------- character creation (5e / BG3)
do
-- 27-point buy (8-15), +2 and +1 to two different abilities, a background (two skills), two wizard skills.
-- The server validates and saves it: "build^str,dex,con,int,wis,cha^plus2^plus1^background^skill,skill" (0-based).
local ABIL = { "STR", "DEX", "CON", "INT", "WIS", "CHA" }
local ABIL_LONG = { "Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma" }
local POINT_COST = { [8] = 0, [9] = 1, [10] = 2, [11] = 3, [12] = 4, [13] = 5, [14] = 7, [15] = 9 }
local BACKGROUNDS = {
    { "Acolyte", "Insight", "Religion" }, { "Charlatan", "Deception", "Sleight of Hand" }, { "Criminal", "Deception", "Stealth" },
    { "Entertainer", "Acrobatics", "Performance" }, { "Folk Hero", "Animal Handling", "Survival" },
    { "Guild Artisan", "Insight", "Persuasion" }, { "Noble", "History", "Persuasion" }, { "Outlander", "Athletics", "Survival" },
    { "Sage", "Arcana", "History" }, { "Soldier", "Athletics", "Intimidation" }, { "Urchin", "Sleight of Hand", "Stealth" },
}
-- each class's skill list (the server's ClassDef in DndClasses.cpp) and its recommended build
local CLASS_SKILLS = {
    Wizard = { "Arcana", "History", "Insight", "Investigation", "Medicine", "Religion" },
    Fighter = { "Acrobatics", "Animal Handling", "Athletics", "History", "Insight", "Intimidation", "Perception", "Survival" },
    Barbarian = { "Animal Handling", "Athletics", "Intimidation", "Nature", "Perception", "Survival" },
    Rogue = { "Acrobatics", "Athletics", "Deception", "Insight", "Intimidation", "Investigation", "Perception", "Performance",
        "Persuasion", "Sleight of Hand", "Stealth" },
    Monk = { "Acrobatics", "Athletics", "History", "Insight", "Religion", "Stealth" },
    Sorcerer = { "Arcana", "Deception", "Insight", "Intimidation", "Persuasion", "Religion" },
    Warlock = { "Arcana", "Deception", "History", "Intimidation", "Investigation", "Nature", "Religion" },
    Bard = { "Acrobatics", "Animal Handling", "Arcana", "Athletics", "Deception", "History", "Insight", "Intimidation",
        "Investigation", "Medicine", "Nature", "Perception", "Performance", "Persuasion", "Religion", "Sleight of Hand",
        "Stealth", "Survival" },
    Druid = { "Arcana", "Animal Handling", "Insight", "Medicine", "Nature", "Perception", "Religion", "Survival" },
    Cleric = { "History", "Insight", "Medicine", "Persuasion", "Religion" },
}
local RECOMMENDED = {   -- base scores (27 points), +2, +1, background index, two class skills
    Wizard = { { 8, 14, 13, 15, 12, 10 }, 4, 3, 9, { "Insight", "Investigation" } },
    Fighter = { { 15, 13, 14, 8, 12, 10 }, 1, 3, 10, { "Perception", "Survival" } },
    Barbarian = { { 15, 13, 14, 8, 12, 10 }, 1, 3, 8, { "Intimidation", "Perception" } },
    Rogue = { { 8, 15, 14, 13, 12, 10 }, 2, 3, 3, { "Sleight of Hand", "Perception" } },
    Monk = { { 10, 15, 14, 8, 15, 8 }, 2, 5, 1, { "Acrobatics", "Stealth" } },
    Sorcerer = { { 8, 13, 14, 10, 12, 15 }, 6, 3, 2, { "Arcana", "Persuasion" } },
    Warlock = { { 8, 13, 14, 10, 12, 15 }, 6, 3, 2, { "Arcana", "Intimidation" } },
    Bard = { { 8, 14, 13, 10, 12, 15 }, 6, 2, 4, { "Persuasion", "Insight" } },
    Druid = { { 8, 13, 14, 10, 15, 10 }, 5, 3, 8, { "Perception", "Medicine" } },
    Cleric = { { 14, 8, 13, 10, 15, 10 }, 5, 1, 1, { "Medicine", "Insight" } },
}
local function BuildClass() return (S.sheet and CLASS_SKILLS[S.sheet.class or ""]) and S.sheet.class or "Wizard" end
DnDSkillAbility = {
    Athletics = 1, Acrobatics = 2, ["Sleight of Hand"] = 2, Stealth = 2, Arcana = 4, History = 4, Investigation = 4, Nature = 4,
    Religion = 4, ["Animal Handling"] = 5, Insight = 5, Medicine = 5, Perception = 5, Survival = 5, Deception = 6,
    Intimidation = 6, Performance = 6, Persuasion = 6,
}
DnDSkillOrder = { "Athletics", "Acrobatics", "Sleight of Hand", "Stealth", "Arcana", "History", "Investigation", "Nature",
    "Religion", "Animal Handling", "Insight", "Medicine", "Perception", "Survival", "Deception", "Intimidation", "Performance",
    "Persuasion" }

local C = {}
local function Recommended()
    local r = RECOMMENDED[BuildClass()]
    C.base = { unpack(r[1]) }
    C.plus2, C.plus1, C.bg = r[2], r[3], r[4]
    C.picks = {}
    for _, k in ipairs(r[5]) do C.picks[k] = true end
end
Recommended()

local create = MakePanel("DnDCreate", 480, 530, "Character Builder")
create:SetPoint("CENTER", UIParent, "CENTER", 0, 40)
create:SetFrameStrata("DIALOG")
create.freeDrag = true
create:Hide()
tinsert(UISpecialFrames, "DnDCreate")

local function Label(parent, text, x, y, template)
    local fs = parent:CreateFontString(nil, "OVERLAY", template or "GameFontHighlight")
    fs:SetPoint("TOPLEFT", x, y)
    fs:SetJustifyH("LEFT")
    if text then fs:SetText(text) end
    return fs
end

local function Button(parent, text, w, h, x, y, onClick)
    local b = CreateFrame("Button", nil, parent, "UIPanelButtonTemplate")
    b:SetWidth(w)
    b:SetHeight(h)
    b:SetPoint("TOPLEFT", x, y)
    b:SetText(text)
    b:SetScript("OnClick", onClick)
    return b
end

local RenderCreate
Label(create, "|cffffd100Ability scores|r  (27-point buy)", 18, -34, "GameFontNormal")
local pointsText = Label(create, "", 330, -34, "GameFontNormal")
Label(create, "|cff9a8a70Base         +2    +1    Score|r", 120, -54, "GameFontNormalSmall")
local rows = {}
for i = 1, 6 do
    local y = -72 - (i - 1) * 26
    local r = {}
    r.name = Label(create, ABIL_LONG[i], 18, y - 4)
    r.minus = Button(create, "-", 22, 20, 112, y, function() if C.base[i] > 8 then C.base[i] = C.base[i] - 1 RenderCreate() end end)
    r.value = Label(create, "", 140, y - 4, "GameFontHighlightLarge")
    r.plus = Button(create, "+", 22, 20, 166, y, function() if C.base[i] < 15 then C.base[i] = C.base[i] + 1 RenderCreate() end end)
    r.p2 = CreateFrame("CheckButton", nil, create, "UIRadioButtonTemplate")
    r.p2:SetPoint("TOPLEFT", 206, y - 3)
    r.p2:SetScript("OnClick", function() if C.plus1 == i then C.plus1 = C.plus2 end C.plus2 = i RenderCreate() end)
    r.p1 = CreateFrame("CheckButton", nil, create, "UIRadioButtonTemplate")
    r.p1:SetPoint("TOPLEFT", 240, y - 3)
    r.p1:SetScript("OnClick", function() if C.plus2 == i then C.plus2 = C.plus1 end C.plus1 = i RenderCreate() end)
    r.score = Label(create, "", 278, y - 4, "GameFontHighlightLarge")
    rows[i] = r
end

Label(create, "|cffffd100Background|r", 18, -238, "GameFontNormal")
local bgName = Label(create, "", 150, -238, "GameFontHighlight")
local bgSkills = Label(create, "", 18, -258, "GameFontNormalSmall")
Button(create, "<", 24, 20, 118, -234, function() C.bg = (C.bg - 2) % #BACKGROUNDS + 1 RenderCreate() end)
Button(create, ">", 24, 20, 290, -234, function() C.bg = C.bg % #BACKGROUNDS + 1 RenderCreate() end)

local skillHeader = Label(create, "|cffffd100Class skills|r  (pick two)", 18, -284, "GameFontNormal")
local skillChecks = {}
local skillSets = {}
local function MakeSkillCheck(n, name)
    local col, row = (n - 1) % 3, math.floor((n - 1) / 3)
    local cb = CreateFrame("CheckButton", nil, create, "UICheckButtonTemplate")
    cb:SetWidth(24)
    cb:SetHeight(24)
    cb:SetPoint("TOPLEFT", 16 + col * 150, -302 - row * 24)
    cb.label = cb:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    cb.label:SetPoint("LEFT", cb, "RIGHT", 2, 0)
    cb.label:SetText(name)
    cb:SetScript("OnClick", function(self)
        if C.picks[name] then C.picks[name] = nil
        else
            local count = 0
            for _ in pairs(C.picks) do count = count + 1 end
            if count < 2 then C.picks[name] = true end
        end
        RenderCreate()
    end)
    return cb
end
for cls, list in pairs(CLASS_SKILLS) do
    skillSets[cls] = {}
    for n, name in ipairs(list) do skillSets[cls][name] = MakeSkillCheck(n, name) end
end

local summary = Label(create, "", 18, -404, "GameFontHighlightSmall")
summary:SetWidth(444)
local confirm = Button(create, "Confirm", 120, 26, 340, -488, function()
    local picks = {}
    for k in pairs(C.picks) do picks[#picks + 1] = k end
    Send(string.format("build^%s^%d^%d^%s^%s", table.concat(C.base, ","), C.plus2 - 1, C.plus1 - 1, BACKGROUNDS[C.bg][1],
        table.concat(picks, ",")))
end)
Button(create, "Recommended", 120, 26, 210, -488, function() Recommended() RenderCreate() end)
local createHint = Label(create, "", 18, -494, "GameFontNormalSmall")

RenderCreate = function()
    local spent = 0
    for i = 1, 6 do spent = spent + POINT_COST[C.base[i]] end
    local left = 27 - spent
    pointsText:SetText(string.format("Points left: %s%d|r", left < 0 and "|cffff4040" or (left == 0 and "|cff40ff40" or "|cffffffff"), left))
    local final = {}
    for i = 1, 6 do
        local r = rows[i]
        final[i] = C.base[i] + (C.plus2 == i and 2 or 0) + (C.plus1 == i and 1 or 0)
        r.value:SetText(C.base[i])
        r.p2:SetChecked(C.plus2 == i)
        r.p1:SetChecked(C.plus1 == i)
        r.score:SetText(string.format("%d  |cff9a8a70(%s)|r", final[i], ModStr(final[i])))
        if C.base[i] <= 8 then r.minus:Disable() else r.minus:Enable() end
        local nextCost = C.base[i] < 15 and (POINT_COST[C.base[i] + 1] - POINT_COST[C.base[i]]) or 99
        if C.base[i] >= 15 or nextCost > left then r.plus:Disable() else r.plus:Enable() end
    end
    local bg = BACKGROUNDS[C.bg]
    bgName:SetText("|cffffffff" .. bg[1] .. "|r")
    bgSkills:SetText("Proficient in |cffffffff" .. bg[2] .. "|r and |cffffffff" .. bg[3] .. "|r")
    -- this class's skill list (the other class's boxes stay hidden)
    local cls = BuildClass()
    skillChecks = skillSets[cls]
    for other, set in pairs(skillSets) do
        if other ~= cls then for _, cb in pairs(set) do cb:Hide() end end
    end
    for _, cb in pairs(skillChecks) do cb:Show() end
    skillHeader:SetText("|cffffd100" .. cls .. " skills|r  (pick two)")
    for name in pairs(C.picks) do if not skillChecks[name] then C.picks[name] = nil end end
    -- a background skill can't also be a class pick
    for name, cb in pairs(skillChecks) do
        local fromBg = (name == bg[2] or name == bg[3])
        if fromBg then C.picks[name] = nil end
        cb:SetChecked(fromBg or C.picks[name])
        if fromBg then cb:Disable() cb.label:SetText(name .. " |cff9a8a70(background)|r")
        else cb:Enable() cb.label:SetText(name) end
    end
    local count = 0
    for _ in pairs(C.picks) do count = count + 1 end
    -- every skill the build would be proficient in, with its bonus at level 1 (+2 proficiency)
    local prof = { [bg[2]] = true, [bg[3]] = true }
    for k in pairs(C.picks) do prof[k] = true end
    local parts = {}
    for _, name in ipairs(DnDSkillOrder) do
        local m = math.floor((final[DnDSkillAbility[name]] - 10) / 2) + (prof[name] and 2 or 0)
        local s = string.format("%s %s%d", name, m >= 0 and "+" or "", m)
        parts[#parts + 1] = prof[name] and ("|cffffd100" .. s .. "|r") or ("|cff9a8a70" .. s .. "|r")
    end
    summary:SetText("|cffffd100Skills|r (gold = proficient):  " .. table.concat(parts, ",  "))
    local ok = left >= 0 and count == 2 and C.plus1 ~= C.plus2
    if ok then confirm:Enable() createHint:SetText("") else confirm:Disable()
        createHint:SetText(left < 0 and "|cffff6060Too many points spent.|r" or (count < 2 and "|cffff6060Pick two class skills.|r" or "")) end
end

function DnD_LoadBuild(build)
    local sc, p2, p1, bg, picks = strsplit("^", build or "")
    if not picks then return end
    local base = {}
    for v in string.gmatch(sc, "%d+") do base[#base + 1] = tonumber(v) end
    if #base ~= 6 then return end
    C.base, C.plus2, C.plus1 = base, (tonumber(p2) or 3) + 1, (tonumber(p1) or 2) + 1
    for i, b in ipairs(BACKGROUNDS) do if b[1] == bg then C.bg = i end end
    C.picks = {}
    for name in string.gmatch(picks, "[^,]+") do C.picks[name] = true end
end

function DnD_OpenCreate()
    if InCombatLockdown() then return end
    if S.build and S.build ~= "" then DnD_LoadBuild(S.build) elseif not S.created then Recommended() end
    RenderCreate()
    create:Show()
end
if DnD_StyleBuilder then DnD_StyleBuilder(create) end
end

---------------------------------------------------------------------------- minimap button
do
    local b = CreateFrame("Button", "DnDMinimapButton", Minimap)
    b:SetWidth(31)
    b:SetHeight(31)
    b:SetFrameStrata("MEDIUM")
    b:SetFrameLevel(8)
    b:RegisterForClicks("LeftButtonUp", "RightButtonUp")
    b:RegisterForDrag("LeftButton")
    b:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local bg = b:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetWidth(20)
    bg:SetHeight(20)
    bg:SetPoint("TOPLEFT", 7, -5)
    local icon = b:CreateTexture(nil, "ARTWORK")
    icon:SetTexture(MEDIA .. "dice2")                     -- the landed d20 (last cell of the second sheet)
    icon:SetTexCoord(0.75, 1, 0.75, 1)
    icon:SetWidth(24)
    icon:SetHeight(24)
    icon:SetPoint("TOPLEFT", 4, -3)
    local border = b:CreateTexture(nil, "OVERLAY")
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetWidth(53)
    border:SetHeight(53)
    border:SetPoint("TOPLEFT")
    local function Place()
        local a = math.rad(DnDSaved.minimapAngle or 200)
        b:ClearAllPoints()
        b:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * 80, math.sin(a) * 80)
    end
    b:SetScript("OnDragStart", function(self)
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local sc = Minimap:GetEffectiveScale()
            DnDSaved.minimapAngle = math.deg(math.atan2(cy / sc - my, cx / sc - mx))
            Place()
        end)
    end)
    b:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    b:SetScript("OnClick", function(self, button)
        if button == "RightButton" then
            DnD_ToggleSheet()
        elseif DnDCreate:IsShown() then
            DnDCreate:Hide()
        else
            DnD_OpenCreate()
        end
    end)
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:AddLine("D&D", 1, 0.82, 0)
        GameTooltip:AddLine("Left-click: character builder", 1, 1, 1)
        GameTooltip:AddLine("Right-click: character sheet", 1, 1, 1)
        GameTooltip:AddLine("Drag to move", 0.6, 0.6, 0.6)
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnShow", Place)
    DnDMinimapPlace = Place
end

---------------------------------------------------------------------------- sound menu (minimap speaker button)
-- A master switch and one checkbox per category (DnD_SFX_CATEGORIES, in the sound section); the play button
-- previews a category even while it's off. Saved per character in DnDSaved.mute / DnDSaved.sfxOff.
do
    local panel = MakePanel("DnDSound", 290, 60, nil)
    panel:SetFrameStrata("DIALOG")
    panel.freeDrag = true
    panel:Hide()
    tinsert(UISpecialFrames, "DnDSound")
    local title = panel:CreateFontString(nil, "OVERLAY")
    title:SetFont("Fonts\\MORPHEUS.TTF", 16, "OUTLINE")
    title:SetTextColor(GOLD[1] + 0.1, GOLD[2] + 0.1, GOLD[3] + 0.1)
    title:SetPoint("TOPLEFT", 12, -10)
    title:SetText("D&D Sounds")
    local close = CreateFrame("Button", nil, panel, "UIPanelCloseButton")
    close:SetPoint("TOPRIGHT", 2, 2)
    local rows, master = {}, nil
    local function Refresh()
        DnDSaved.sfxOff = DnDSaved.sfxOff or {}
        master:SetChecked(not DnDSaved.mute)
        for _, r in ipairs(rows) do
            r.check:SetChecked(not DnDSaved.sfxOff[r.key])
            local on = not DnDSaved.mute
            r.label:SetTextColor(on and 1 or 0.5, on and 1 or 0.5, on and 1 or 0.5)
            if on then r.check:Enable() else r.check:Disable() end
        end
        if DnDSoundButtonIcon then DnDSoundButtonIcon:SetDesaturated(DnDSaved.mute and true or false) end
    end
    local function Check(name, parent, x, y, text)
        local c = CreateFrame("CheckButton", name, parent, "UICheckButtonTemplate")
        c:SetWidth(24)
        c:SetHeight(24)
        c:SetPoint("TOPLEFT", x, y)
        local l = _G[name .. "Text"]
        l:SetText(text)
        l:SetFontObject(GameFontHighlight)
        return c, l
    end
    local ml
    master, ml = Check("DnDSoundMaster", panel, 10, -32, "All D&D sounds")
    ml:SetFontObject(GameFontNormal)
    master:SetScript("OnClick", function(self)
        DnDSaved.mute = not self:GetChecked()
        PlaySound(DnDSaved.mute and "igMainMenuOptionCheckBoxOff" or "igMainMenuOptionCheckBoxOn")
        Refresh()
    end)
    local y = -60
    for i, cat in ipairs(DnD_SFX_CATEGORIES) do
        local key, text, sample = cat[1], cat[2], cat[3]
        local c, l = Check("DnDSoundCat" .. i, panel, 26, y, text)
        c:SetScript("OnClick", function(self)
            DnDSaved.sfxOff = DnDSaved.sfxOff or {}
            DnDSaved.sfxOff[key] = not self:GetChecked() or nil
            PlaySound(self:GetChecked() and "igMainMenuOptionCheckBoxOn" or "igMainMenuOptionCheckBoxOff")
        end)
        local play = CreateFrame("Button", nil, panel)
        play:SetWidth(18)
        play:SetHeight(18)
        play:SetPoint("TOPRIGHT", -12, y - 3)
        play:SetNormalTexture("Interface\\Buttons\\UI-SpellbookIcon-NextPage-Up")
        play:SetPushedTexture("Interface\\Buttons\\UI-SpellbookIcon-NextPage-Down")
        play:SetHighlightTexture("Interface\\Buttons\\UI-Common-MouseHilight", "ADD")
        play:SetScript("OnClick", function() Sfx(sample, nil, true) end)
        play:SetScript("OnEnter", function(self)
            GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
            GameTooltip:AddLine("Preview", 1, 1, 1)
            GameTooltip:Show()
        end)
        play:SetScript("OnLeave", function() GameTooltip:Hide() end)
        rows[i] = { key = key, check = c, label = l }
        y = y - 24
    end
    panel:SetHeight(-y + 12)
    panel:SetScript("OnShow", Refresh)
    function DnD_ToggleSoundMenu()
        if panel:IsShown() then panel:Hide() else panel:Show() end
    end

    -- the speaker button, beside the D&D button on the minimap (drag to move, right-click to mute)
    local b = CreateFrame("Button", "DnDSoundButton", Minimap)
    b:SetWidth(31)
    b:SetHeight(31)
    b:SetFrameStrata("MEDIUM")
    b:SetFrameLevel(8)
    b:RegisterForClicks("LeftButtonUp", "RightButtonUp")
    b:RegisterForDrag("LeftButton")
    b:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local bg = b:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetWidth(20)
    bg:SetHeight(20)
    bg:SetPoint("TOPLEFT", 7, -5)
    local icon = b:CreateTexture("DnDSoundButtonIcon", "ARTWORK")
    icon:SetTexture("Interface\\Common\\VoiceChat-Speaker")
    icon:SetWidth(18)
    icon:SetHeight(18)
    icon:SetPoint("TOPLEFT", 7, -6)
    local border = b:CreateTexture(nil, "OVERLAY")
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetWidth(53)
    border:SetHeight(53)
    border:SetPoint("TOPLEFT")
    local function Place()
        local a = math.rad(DnDSaved.soundButtonAngle or 225)
        b:ClearAllPoints()
        b:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * 80, math.sin(a) * 80)
        icon:SetDesaturated(DnDSaved.mute and true or false)
    end
    b:SetScript("OnDragStart", function(self)
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local sc = Minimap:GetEffectiveScale()
            DnDSaved.soundButtonAngle = math.deg(math.atan2(cy / sc - my, cx / sc - mx))
            Place()
        end)
    end)
    b:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    b:SetScript("OnClick", function(self, button)
        if button == "RightButton" then
            DnDSaved.mute = not DnDSaved.mute
            PlaySound("igMainMenuOptionCheckBoxOn")
            if panel:IsShown() then Refresh() else icon:SetDesaturated(DnDSaved.mute and true or false) end
        else
            DnD_ToggleSoundMenu()
        end
    end)
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:AddLine("D&D Sounds" .. (DnDSaved.mute and "  |cffff6060(muted)|r" or ""), 1, 0.82, 0)
        GameTooltip:AddLine("Left-click: sound menu", 1, 1, 1)
        GameTooltip:AddLine("Right-click: mute / unmute", 1, 1, 1)
        GameTooltip:AddLine("Drag to move", 0.6, 0.6, 0.6)
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnShow", Place)
    DnDSoundButtonPlace = Place
end

-- the dice log's own minimap button: left-click shows / hides it, right-click puts it back where it started
-- (it can end up behind the action bars or half off screen after a resize)
do
    local DEFAULT = { "BOTTOMRIGHT", UIParent, "BOTTOMRIGHT", -20, 140 }
    local b = CreateFrame("Button", "DnDLogButton", Minimap)
    b:SetWidth(31)
    b:SetHeight(31)
    b:SetFrameStrata("MEDIUM")
    b:SetFrameLevel(8)
    b:RegisterForClicks("LeftButtonUp", "RightButtonUp")
    b:RegisterForDrag("LeftButton")
    b:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
    local bg = b:CreateTexture(nil, "BACKGROUND")
    bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
    bg:SetWidth(20)
    bg:SetHeight(20)
    bg:SetPoint("TOPLEFT", 7, -5)
    local icon = b:CreateTexture(nil, "ARTWORK")
    icon:SetTexture("Interface\\Icons\\INV_Misc_Note_01")
    icon:SetTexCoord(0.08, 0.92, 0.08, 0.92)
    icon:SetWidth(18)
    icon:SetHeight(18)
    icon:SetPoint("TOPLEFT", 7, -6)
    local border = b:CreateTexture(nil, "OVERLAY")
    border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
    border:SetWidth(53)
    border:SetHeight(53)
    border:SetPoint("TOPLEFT")
    local function Place()
        local a = math.rad(DnDSaved.logButtonAngle or 250)
        b:ClearAllPoints()
        b:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * 80, math.sin(a) * 80)
    end
    b:SetScript("OnDragStart", function(self)
        self:SetScript("OnUpdate", function()
            local mx, my = Minimap:GetCenter()
            local cx, cy = GetCursorPosition()
            local sc = Minimap:GetEffectiveScale()
            DnDSaved.logButtonAngle = math.deg(math.atan2(cy / sc - my, cx / sc - mx))
            Place()
        end)
    end)
    b:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
    b:SetScript("OnClick", function(self, button)
        PlaySound("igMainMenuOptionCheckBoxOn")
        if button == "RightButton" then
            DnDSaved.DnDLog, DnDSaved.logOpenH, DnDSaved.logFolded = nil, nil, nil
            log:SetWidth(440)
            log:SetHeight(220)
            RestorePos(log, DEFAULT)
            log:Show()
        elseif log:IsShown() then
            log:Hide()
        else
            log:Show()
        end
    end)
    b:SetScript("OnEnter", function(self)
        GameTooltip:SetOwner(self, "ANCHOR_LEFT")
        GameTooltip:AddLine("Log", 1, 0.82, 0)
        GameTooltip:AddLine("Left-click: show / hide", 1, 1, 1)
        GameTooltip:AddLine("Right-click: reset its position and size", 1, 1, 1)
        GameTooltip:AddLine("Drag to move", 0.6, 0.6, 0.6)
        GameTooltip:Show()
    end)
    b:SetScript("OnLeave", function() GameTooltip:Hide() end)
    b:SetScript("OnShow", Place)
    DnDLogButtonPlace = Place
end

---------------------------------------------------------------------------- messages
local function ParseSheet(f)
    local sh = { level = tonumber(f[2]), class = f[3], abil = {}, slots = {} }
    for i = 1, 6 do sh.abil[i] = tonumber(f[3 + i]) end
    sh.ac, sh.hp, sh.maxhp, sh.temp = tonumber(f[10]), tonumber(f[11]), tonumber(f[12]), tonumber(f[13])
    sh.prof, sh.dc, sh.atk, sh.speed, sh.rests = tonumber(f[14]), tonumber(f[15]), tonumber(f[16]), f[17], tonumber(f[18])
    sh.ward, sh.subclass, sh.picks = tonumber(f[31]) or 0, f[32] or "", f[33] or ""
    do  -- Wild Shape: "<beast>:<its hit points>" (empty: yourself)
        local bn, bmax = strsplit(":", f[35] or "")
        if bn and bn ~= "" then sh.beast, sh.beastMax = bn, tonumber(bmax) or 1 end
    end
    sh.res = {}
    for name, left, max in string.gmatch(f[34] or "", "([^:,]+):(%d+):(%d+)") do
        table.insert(sh.res, { name = name, left = tonumber(left), max = tonumber(max) })
    end
    -- sh.fighter: any martial class (no spell slots); the sheet's per-class wording
    sh.fighter = sh.class ~= "Wizard" and sh.class ~= "Sorcerer" and sh.class ~= "Warlock" and sh.class ~= "Bard" and sh.class ~= "Druid" and sh.class ~= "Cleric"
    local T = ({
        Wizard = { 6, "INT, WIS", "INT", "Temporary hit points (False Life) are lost first." },
        Sorcerer = { 6, "CON, CHA", "CHA", "Draconic sorcerers gain +1 per level. Temporary hit points are lost first." },
        Warlock = { 8, "WIS, CHA", "CHA", "Fiend warlocks gain temporary hit points from kills; Armor of Agathys too." },
        Bard = { 8, "DEX, CHA", "CHA", "Healing Word and Cure Wounds heal you and your friends; Song of Rest adds to short rests." },
        Druid = { 8, "INT, WIS", "WIS", "In Wild Shape the beast's hit points (shown as temporary) take blows before yours." },
        Cleric = { 8, "WIS, CHA", "WIS", "Your healing spells mend you and your friends; Life clerics heal more." },
        Fighter = { 10, "STR, CON", nil, "Second Wind and rests heal you.", "Maneuver DC",
            "8 + proficiency + STR or DEX modifier. Targets of your maneuvers save against this." },
        Barbarian = { 12, "STR, CON", nil, "Rage halves weapon damage. Rests heal you.", "Save DC",
            "8 + proficiency + STR modifier." },
        Rogue = { 8, "DEX, INT", nil, "Uncanny Dodge (5) halves a hit. Rests heal you.", "Save DC",
            "8 + proficiency + DEX modifier." },
        Monk = { 8, "STR, DEX", nil, "Wholeness of Body (Open Hand 6) and rests heal you.", "Ki Save DC",
            "8 + proficiency + WIS modifier. Stunning Strike and Open Hand Technique save against this." },
    })[sh.class] or { 6, "INT, WIS", "INT", "" }
    sh.hpText = string.format("d%d per %s level + CON modifier. %s No regeneration.", T[1], string.lower(sh.class or ""), T[4])
    sh.saveText, sh.castAbil, sh.dcName, sh.dcText = T[2], T[3] or "INT", T[5] or "Save DC", T[6] or ""
    for lvl = 1, 6 do sh.slots[lvl] = { tonumber(f[17 + lvl * 2]) or 0, tonumber(f[18 + lvl * 2]) or 0 } end
    return sh
end

---------------------------------------------------------------------------- dialogue (BG3 style)
-- DS^speaker, DT^text (repeated), DO^idx^req^skill^dc^bonus^attack^text, DE = show; DR^skill^d20^bonus^dc^ok; DX = close
local talk = MakePanel("DnDTalk", 600, 200, nil)
talk:SetFrameStrata("DIALOG")
talk:SetBackdropColor(0.04, 0.03, 0.02, 0.94)
talk:Hide()
tinsert(UISpecialFrames, "DnDTalk")          -- Escape closes it
local talkName = talk:CreateFontString(nil, "OVERLAY")
talkName:SetFont("Fonts\\MORPHEUS.TTF", 20, "OUTLINE")
talkName:SetTextColor(GOLD[1], GOLD[2], GOLD[3])
talkName:SetPoint("TOPLEFT", 18, -14)
local talkPatience = talk:CreateFontString(nil, "OVERLAY", "GameFontNormal")
talkPatience:SetPoint("LEFT", talkName, "RIGHT", 14, -1)
talkPatience:Hide()
local talkResult = talk:CreateFontString(nil, "OVERLAY", "GameFontNormal")
talkResult:SetPoint("TOPRIGHT", -18, -18)
talkResult:SetJustifyH("RIGHT")
local talkBody = talk:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
talkBody:SetPoint("TOPLEFT", 20, -44)
talkBody:SetWidth(560)
talkBody:SetJustifyH("LEFT")
talkBody:SetSpacing(3)
local talkButtons = {}
local T = { text = "", options = {}, result = nil, serverClosed = false }

local SKILL_COLOR = "|cff7fb8ff"
-- specialist skills (keep in step with sSkills in DndDialogue.cpp): only offered to characters trained in them
DnD_TRAINED_ONLY = { ["Sleight of Hand"] = true, Arcana = true, History = true, Nature = true, Religion = true,
    ["Animal Handling"] = true, Medicine = true, Survival = true, Performance = true }
local function OptionLabel(i, o)
    local tag = ""
    local spell = o.req:match("^spell:(.+)$")            -- "spell:Grease" -> a purple [CAST GREASE]
    local wgame, wstake = o.req:match("^wager:(%a+):(%d+)$")   -- "wager:dice:300" -> [WAGER: HIGHROLL, 3s]
    local price = o.req:match("^coin:(%d+)$")            -- "coin:500" -> [PAY 5s]
    local function coins(c)
        c = tonumber(c) or 0
        local g, sv, k = math.floor(c / 10000), math.floor(c / 100) % 100, c % 100
        local out = (g > 0 and (g .. "|TInterface\\MoneyFrame\\UI-GoldIcon:0:0:2:0|t ") or "")
            .. (sv > 0 and (sv .. "|TInterface\\MoneyFrame\\UI-SilverIcon:0:0:2:0|t ") or "")
            .. (k > 0 and (k .. "|TInterface\\MoneyFrame\\UI-CopperIcon:0:0:2:0|t ") or "")
        return (out:gsub(" $", ""))
    end
    if wgame then
        local games = { dice = "HIGHROLL", cards = "TWENTY-ONE", drink = "DRINKING CONTEST" }
        tag = tag .. "|cffffd100[WAGER: " .. (games[wgame] or wgame:upper()) .. ", " .. coins(wstake) .. "|cffffd100]|r "
    elseif price then
        tag = tag .. "|cffffd100[PAY " .. coins(price) .. "|cffffd100]|r "
    elseif spell then
        tag = tag .. "|cffb48cff[CAST " .. spell:upper() .. "]|r "
    elseif o.req ~= "" then
        local ab, n = o.req:match("^(%a+)>=(%d+)$")      -- "INT>=14" -> [INT 14]
        tag = tag .. "|cffd9a35a[" .. (ab and (ab:upper() .. " " .. n) or o.req:upper()) .. "]|r "
    end
    if o.skill ~= "" then
        -- specialist skills only show up for characters trained in them (DndDialogue.cpp): say so
        local trained = DnD_TRAINED_ONLY[o.skill] and ", |cffc8a0ffTRAINED|r" .. SKILL_COLOR or ""
        tag = tag .. string.format("%s[%s DC %d, %s%d%s%s]|r ", SKILL_COLOR, o.skill:upper(), o.dc, o.bonus >= 0 and "+" or "",
            o.bonus, trained, o.adv and ", |cff80ff80ADVANTAGE|r" .. SKILL_COLOR or "")
    end
    if o.attack then tag = tag .. "|cffff6a4a[ATTACK]|r " end
    return string.format("|cffb0a080%d.|r %s%s", i, tag, o.text)
end

local function TalkButton(i)
    local b = talkButtons[i]
    if b then return b end
    b = CreateFrame("Button", "DnDTalkOpt" .. i, talk)
    b:SetHeight(20)
    b:SetWidth(560)
    local fs = b:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    fs:SetPoint("LEFT", 4, 0)
    fs:SetWidth(552)
    fs:SetJustifyH("LEFT")
    b.label = fs
    local hl = b:CreateTexture(nil, "HIGHLIGHT")
    hl:SetAllPoints()
    hl:SetTexture(1, 0.82, 0.3, 0.12)
    -- an onlooker's view of the talker's mouse: a lit row and a pointing hand (T.Mark)
    local peer = b:CreateTexture(nil, "BACKGROUND")
    peer:SetAllPoints()
    peer:Hide()
    b.peer = peer
    local hand = b:CreateTexture(nil, "OVERLAY")
    hand:SetTexture("Interface\\CURSOR\\Point")
    hand:SetWidth(16)
    hand:SetHeight(16)
    hand:SetPoint("RIGHT", b, "LEFT", 2, 0)
    hand:Hide()
    b.hand = hand
    b:SetScript("OnEnter", function(self) if self.idx and not T.watch then Send("hover^" .. self.idx) end end)
    b:SetScript("OnLeave", function(self) if self.idx and not T.watch then Send("hover^0") end end)
    b:SetScript("OnClick", function(self)
        if self.idx and not T.holdUntil then
            if not Sfx("talk_pick") then PlaySound("igMainMenuOptionCheckBoxOn") end
            T.Mark(self.idx, true, true)             -- your pick strobes, and the answer waits a beat, as for onlookers
            T.Hold()
            Send("say^" .. self.idx)
        end
    end)
    talkButtons[i] = b
    return b
end

-- watching someone's talk: light the option they're pointing at (idx 0: none); once picked it strobes (on the
-- talker's panel too, without the hand) while the panel holds it a moment
function T.Mark(idx, picked, noHand)
    T.strobe = nil
    for _, b in ipairs(talkButtons) do
        local on = idx ~= 0 and b.idx == idx and b:IsShown()
        if on then
            b.peer:SetTexture(1, 0.82, 0.3, picked and 0.5 or 0.16)
            b.peer:SetAlpha(1)
            if picked then T.strobe = { b = b, t0 = GetTime() } end
        end
        if on then b.peer:Show() else b.peer:Hide() end
        if on and not noHand then b.hand:Show() else b.hand:Hide() end
    end
end

---------------------------------------------------------------------------- the d20 (skill checks)
-- A pre-rendered tumbling die (tools/make_dice.py: 31 tumble frames + the landed die on two sprite sheets).
-- The DC comes up, the die tumbles in and lands on the server's roll, the modifier is added, then the verdict.
local DICE_SIZE = 210
local dice = CreateFrame("Frame", "DnDDice", UIParent)
dice:SetFrameStrata("FULLSCREEN_DIALOG")
dice:SetWidth(DICE_SIZE)
dice:SetHeight(DICE_SIZE)
dice:SetPoint("CENTER", UIParent, "CENTER", 0, 130)
dice:Hide()
local diceGlow = dice:CreateTexture(nil, "BACKGROUND")
diceGlow:SetTexture(MEDIA .. "disc")
diceGlow:SetBlendMode("ADD")
diceGlow:SetPoint("CENTER")
diceGlow:SetWidth(DICE_SIZE * 1.5)
diceGlow:SetHeight(DICE_SIZE * 1.5)
local diceTex = dice:CreateTexture(nil, "ARTWORK")
diceTex:SetPoint("CENTER")
diceTex:SetWidth(DICE_SIZE)
diceTex:SetHeight(DICE_SIZE)
local diceNum = dice:CreateFontString(nil, "OVERLAY")
diceNum:SetFont("Fonts\\MORPHEUS.TTF", 46, "THICKOUTLINE")
diceNum:SetPoint("CENTER", dice, "CENTER", 0, DICE_SIZE * 0.045)
diceNum:SetTextColor(1, 0.86, 0.5)
local diceSkill = dice:CreateFontString(nil, "OVERLAY", "GameFontNormal")
diceSkill:SetPoint("BOTTOM", dice, "TOP", 0, 34)
local diceDC = dice:CreateFontString(nil, "OVERLAY")
diceDC:SetFont("Fonts\\MORPHEUS.TTF", 26, "OUTLINE")
diceDC:SetPoint("BOTTOM", dice, "TOP", 0, 4)
diceDC:SetTextColor(1, 0.86, 0.5)
local diceMath = dice:CreateFontString(nil, "OVERLAY")
diceMath:SetFont("Fonts\\FRIZQT__.TTF", 18, "OUTLINE")
diceMath:SetPoint("TOP", dice, "BOTTOM", 0, -2)
local diceVerdict = dice:CreateFontString(nil, "OVERLAY")
diceVerdict:SetFont("Fonts\\MORPHEUS.TTF", 34, "THICKOUTLINE")
diceVerdict:SetPoint("TOP", diceMath, "BOTTOM", 0, -6)

local D = { playing = false }
local DICE = {
    intro = 0.35,       -- the DC alone
    tumble = 1.35,      -- frames 0-30
    tally = 0.45,       -- after landing, before the modifier
    verdict = 0.45,     -- after the modifier, before SUCCESS / FAILURE
    hold = 1.1,
    fade = 0.4,
}
local DICE_TOTAL = DICE.intro + DICE.tumble + DICE.tally + DICE.verdict + DICE.hold
DICE.lead = 0.6         -- the d20_roll sounds land (the boom) this long after they start: started this early

local function DiceFrame(i)
    local sheet = math.floor(i / 16) + 1
    local cell = i % 16
    local col, row = cell % 4, math.floor(cell / 4)
    diceTex:SetTexture(MEDIA .. "dice" .. sheet)
    diceTex:SetTexCoord(col / 4, (col + 1) / 4, row / 4, (row + 1) / 4)
end

local function DiceSound(kind)
    if kind == "clack" then
        PlaySoundFile("Sound\\Interface\\PickUp\\PutDownGems.wav")
    elseif kind == "land" then
        PlaySoundFile("Sound\\Interface\\PickUp\\PutDownRing.wav")
    end
end

local function PlayDice(skill, d20, bonus, dc, ok)
    D.playing = true
    D.t0 = GetTime()
    D.d20, D.bonus, D.dc, D.ok = d20, bonus, dc, ok
    D.stage = 0
    D.clacks = 0
    D.rolled = false
    D.bank = nil
    diceSkill:SetText(string.upper(skill) .. " CHECK")
    diceDC:SetText("Difficulty Class " .. dc)
    diceNum:SetText("")
    diceMath:SetText("")
    diceVerdict:SetText("")
    diceGlow:SetVertexColor(1, 0.8, 0.4, 0)
    diceTex:SetAlpha(0)
    DiceFrame(0)
    dice:SetAlpha(1)
    dice:Show()
end

local function FinishDice()
    if D.playing then D.t0 = GetTime() - (DICE_TOTAL - 0.25) end    -- jump to the verdict, then fade
end
-- (for DnDTrials.lua: the next rung waits until this roll's verdict has been seen)
function DnD_DiceBusy() return D.playing and GetTime() - D.t0 < DICE_TOTAL end

dice:EnableMouse(true)
dice:SetScript("OnMouseUp", FinishDice)
dice:SetScript("OnUpdate", function()
    if not D.playing then return end
    local t = GetTime() - D.t0
    local tLand = DICE.intro + DICE.tumble
    local tTally = tLand + DICE.tally
    local tVerdict = tTally + DICE.verdict
    if t < DICE.intro then
        diceTex:SetAlpha(0)
    elseif t < tLand then
        -- tumbling in: drops from above and settles, spinning down (the spin's slowdown is in the frames)
        local u = (t - DICE.intro) / DICE.tumble
        DiceFrame(math.min(30, math.floor(u * 31)))
        diceTex:SetAlpha(math.min(1, u * 6))
        local drop = (1 - u) ^ 3
        local bounce = math.abs(math.sin(u * math.pi * 3)) * (1 - u) * 0.35
        diceTex:SetPoint("CENTER", dice, "CENTER", 0, DICE_SIZE * (drop * 0.9 + bounce))
        local sc = DICE_SIZE * (1 + 0.25 * drop)
        diceTex:SetWidth(sc)
        diceTex:SetHeight(sc)
        if D.bank == nil then D.bank = DnDSounds and (DnDSounds.d20_roll or 0) > 0 or false end
        if D.bank then
            if not D.rolled and t >= tLand - DICE.lead then D.rolled = true Sfx("d20_roll") end
        else
            local clacks = math.floor(u * 4)
            if clacks > D.clacks then D.clacks = clacks DiceSound("clack") end
        end
    else
        if D.stage < 1 then
            D.stage = 1
            DiceFrame(31)
            diceTex:SetAlpha(1)
            diceTex:SetPoint("CENTER")
            diceTex:SetWidth(DICE_SIZE)
            diceTex:SetHeight(DICE_SIZE)
            diceNum:SetText(D.d20)
            if not D.bank then DiceSound("land") end
        end
        -- landing flash
        local f = math.max(0, 1 - (t - tLand) / 0.35)
        if D.stage < 3 then diceGlow:SetVertexColor(1, 0.9, 0.6, 0.8 * f) end
        if t >= tTally and D.stage < 2 then
            D.stage = 2
            local b = D.bonus
            diceMath:SetText(string.format("|cffffffff%d|r  %s  |cff7fb8ff%d|r  =  |cffffffff%d|r", D.d20, b >= 0 and "+" or "-", math.abs(b), D.d20 + b))
            diceNum:SetText(D.d20 + b)
        end
        if t >= tVerdict and D.stage < 3 then
            D.stage = 3
            local crit = D.d20 == 20 and "CRITICAL SUCCESS" or (D.d20 == 1 and "CRITICAL FAILURE" or nil)
            diceVerdict:SetText(crit or (D.ok and "SUCCESS" or "FAILURE"))
            if D.ok then
                if D.d20 == 20 then diceVerdict:SetTextColor(1, 0.82, 0.25) diceGlow:SetVertexColor(1, 0.8, 0.2, 0.9)
                else diceVerdict:SetTextColor(0.35, 1, 0.4) diceGlow:SetVertexColor(0.3, 1, 0.35, 0.8) end
                if not Sfx(D.d20 == 20 and "check_crit_success" or "check_success") then PlaySound("QUESTCOMPLETED") end
            else
                diceVerdict:SetTextColor(1, 0.3, 0.25)
                diceGlow:SetVertexColor(1, 0.2, 0.15, 0.8)
                if not Sfx(D.d20 == 1 and "check_crit_failure" or "check_failure") then PlaySound("igQuestFailed") end
                if D.d20 == 1 then After(1.3, function() Sfx("me_pissed") end) end   -- your wizard is not amused
            end
        end
        if t >= DICE_TOTAL then
            local a = 1 - (t - DICE_TOTAL) / DICE.fade
            if a <= 0 then
                D.playing = false
                dice:Hide()
            else
                dice:SetAlpha(a)
            end
        end
    end
end)

---------------------------------------------------------------------------- getting hurt
local hurt = CreateFrame("Frame", nil, UIParent)
hurt:SetAllPoints(UIParent)
hurt:SetFrameStrata("BACKGROUND")
local hurtTex = hurt:CreateTexture(nil, "ARTWORK")
hurtTex:SetAllPoints()
hurtTex:SetTexture(MEDIA .. "hurt")
hurt:SetAlpha(0)
hurt:Show()
local hurtAt, hurtPeak, lastHp = 0, 0, nil
hurt:RegisterEvent("UNIT_HEALTH")
hurt:RegisterEvent("PLAYER_ENTERING_WORLD")
hurt:SetScript("OnEvent", function(self, event, unit)
    if event == "PLAYER_ENTERING_WORLD" then lastHp = UnitHealth("player") return end
    if unit ~= "player" then return end
    local hp, max = UnitHealth("player"), math.max(1, UnitHealthMax("player"))
    if lastHp and hp < lastHp then
        local frac = (lastHp - hp) / max
        hurtPeak = math.min(1, 0.45 + frac * 1.6)
        hurtAt = GetTime()
    end
    lastHp = hp
    -- the strip's HP is the sheet's, and the sheet's HP is WoW health: keep it live between sheets (death, revives)
    if S.sheet and (S.sheet.hp ~= hp or S.sheet.maxhp ~= UnitHealthMax("player")) then
        S.sheet.hp, S.sheet.maxhp = hp, UnitHealthMax("player")
        RenderStrip()
    end
end)
hurt:RegisterEvent("UNIT_MAXHEALTH")
hurt:SetScript("OnUpdate", function(self)
    local t = GetTime() - hurtAt
    local a
    if t < 0.08 then a = hurtPeak * t / 0.08 else a = hurtPeak * math.max(0, 1 - (t - 0.08) / 1.1) end
    -- a lingering faint edge while badly wounded
    local hp, max = UnitHealth("player"), math.max(1, UnitHealthMax("player"))
    if hp > 0 and hp / max <= 0.35 then
        a = math.max(a, 0.18 + 0.06 * math.sin(GetTime() * 3))
        -- a heartbeat while badly wounded in a fight, a little quicker near death (and while down). Always the full
        -- lub-dub (0.9 s), with room between beats: the short "fast" clip, every half second, was a choppy drone
        if S.inCombat then
            Sfx("heartbeat", hp / max <= 0.15 and 1.5 or 2.4)
        end
    end
    self:SetAlpha(a)
end)

---------------------------------------------------------------------------- roll feed
-- Every attack roll, saving throw and damage roll as a card, newest on top: a little tumbling d20, and on a hit the
-- actual damage dice (d4 ... d12, tinted by damage type) tumbling after it.
-- RA^attacker^target^what^d20^bonus^ac^outcome^damage^type^adv^attackerIsPlayer^sides^dmgBonus^r1,r2,...
--    outcome 2 crit, 1 hit, 0 miss, -1 natural 1
-- RS^target^ability^what^d20^bonus^dc^saved^adv^targetIsPlayer
-- RD^caster^target^what^sides^bonus^r1,r2,...^total^type^halved^targetIsPlayer     (damage after a saving throw)
-- Enemy attacks are rolled before the blow lands, so their card plays out while the enemy winds up.
local FEED_W, FEED_MAX = 300, 40   -- (the history the wheel goes back through)
local CARD_H, DMG_ROW = 46, 28  -- a card, and the damage dice row under it
local FEED_TUMBLE = 0.75        -- seconds of tumbling before the d20 shows its number
local FEED_VERDICT = 0.95       -- when the total and HIT / MISS appear
local DMG_TUMBLE = 0.55         -- damage dice tumble this long once the hit is in
local DMG_MAX = 6               -- dice drawn; more are summarised as "+n"
local DMG_COLORS = {
    Fire = { 1, 0.55, 0.25 }, Cold = { 0.55, 0.85, 1 }, Lightning = { 0.75, 0.6, 1 }, Thunder = { 0.6, 0.65, 1 },
    Acid = { 0.6, 1, 0.35 }, Poison = { 0.55, 0.9, 0.35 }, Force = { 0.85, 0.55, 1 }, Necrotic = { 0.6, 0.75, 0.55 },
    Radiant = { 1, 0.95, 0.6 }, Psychic = { 1, 0.6, 0.85 },
    Piercing = { 0.85, 0.85, 0.85 }, Slashing = { 0.85, 0.85, 0.85 }, Bludgeoning = { 0.85, 0.85, 0.85 },
}
local SMALL_DICE = { [4] = true, [6] = true, [8] = true, [10] = true, [12] = true }

local feed = MakePanel("DnDRolls", FEED_W, 26, nil)
feed:SetBackdropColor(0.05, 0.04, 0.03, 0.96)   -- (nearly opaque: the player frame behind it showed through)
feed.freeDrag = false
feed:Hide()
local feedTitle = feed:CreateFontString(nil, "OVERLAY", "GameFontNormal")
feedTitle:SetPoint("TOPLEFT", 10, -7)
feedTitle:SetText("Rolls")
local feedLast = feed:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
feedLast:SetPoint("LEFT", feedTitle, "RIGHT", 10, 0)
feedLast:SetWidth(FEED_W - 90)
feedLast:SetHeight(12)
feedLast:SetJustifyH("LEFT")
local feedFold = CreateFrame("Button", nil, feed)
feedFold:SetWidth(18)
feedFold:SetHeight(18)
feedFold:SetPoint("TOPRIGHT", -5, -4)
feedFold:SetNormalTexture("Interface\\Buttons\\UI-MinusButton-Up")
feedFold:SetPushedTexture("Interface\\Buttons\\UI-MinusButton-Down")
feedFold:SetHighlightTexture("Interface\\Buttons\\UI-PlusButton-Hilight", "ADD")

local cards, cardPool = {}, {}

local function NewCard()
    local c = tremove(cardPool)
    if c then return c end
    c = CreateFrame("Frame", nil, feed)
    c:SetWidth(FEED_W - 12)
    c:SetBackdrop(BACKDROP)
    c:SetBackdropColor(0.09, 0.07, 0.05, 0.95)
    c.stripe = Tex(c, "ARTWORK", "Interface\\Buttons\\WHITE8X8", 3, 10)
    c.stripe:SetPoint("TOPLEFT", 4, -5)
    c.stripe:SetPoint("BOTTOMLEFT", 4, 5)
    c.die = Tex(c, "ARTWORK", nil, 40, 40)
    c.die:SetPoint("TOPLEFT", 9, -2)
    c.num = c:CreateFontString(nil, "OVERLAY")
    c.num:SetFont("Fonts\\MORPHEUS.TTF", 15, "OUTLINE")
    c.line1 = c:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    c.line1:SetWidth(FEED_W - 70)
    c.line1:SetHeight(12)                         -- one line: a long attack name ends in "..." instead of wrapping onto line 2
    c.line1:SetJustifyH("LEFT")
    c.line2 = c:CreateFontString(nil, "OVERLAY", "GameFontNormalSmall")
    c.line2:SetWidth(FEED_W - 70)
    c.line2:SetHeight(12)
    c.line2:SetJustifyH("LEFT")
    -- damage dice row
    c.dmg = {}
    for i = 1, DMG_MAX do
        local t = Tex(c, "ARTWORK", nil, 26, 26)
        t:SetPoint("BOTTOMLEFT", 52 + (i - 1) * 25, 3)
        local fs = c:CreateFontString(nil, "OVERLAY")
        fs:SetFont("Fonts\\FRIZQT__.TTF", 12, "THICKOUTLINE")      -- white on black outline: readable on any tint
        fs:SetPoint("CENTER", t, "CENTER", 0, 0)
        c.dmg[i] = { tex = t, num = fs }
    end
    c.dmgText = c:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    c.dmgText:SetJustifyH("LEFT")
    -- the mouseover: where an attack's numbers come from ("Why +4 and not +6?") - the server's RW^ breakdown
    c:EnableMouse(true)
    c:RegisterForDrag("LeftButton")
    c:SetScript("OnDragStart", function() local f = feed:GetScript("OnDragStart") if f then f(feed) end end)
    c:SetScript("OnDragStop", function() local f = feed:GetScript("OnDragStop") if f then f(feed) end end)
    c:SetScript("OnEnter", function(self)
        local r = self.r
        if not r then return end
        GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
        GameTooltip:AddLine(r.what or "Roll", 1, 0.82, 0)
        if r.kind == "A" then
            GameTooltip:AddLine(string.format("To hit: d20 %d %s %d = %d   vs AC %d", r.d20, r.bonus < 0 and "-" or "+",
                math.abs(r.bonus), r.d20 + r.bonus, r.ac), 1, 1, 1)
            for part in string.gmatch(r.why or "", "[^,]+") do
                GameTooltip:AddLine("   " .. part:gsub("^%s+", ""), 0.6, 0.82, 1)
            end
            if r.adv ~= 0 then GameTooltip:AddLine(r.adv > 0 and "   (advantage: the better of two d20s)" or
                "   (disadvantage: the worse of two d20s)", 0.75, 0.75, 0.75) end
            if r.outcome > 0 then
                GameTooltip:AddLine(string.format("Damage: %d %s%s", r.damage, r.dtype, r.outcome == 2 and "  (critical: dice doubled)" or ""), 1, 1, 1)
                for part in string.gmatch(r.dwhy or "", "[^,]+") do
                    GameTooltip:AddLine("   " .. part:gsub("^%s+", ""), 0.6, 0.82, 1)
                end
            end
        elseif r.kind == "S" then
            GameTooltip:AddLine(string.format("%s save: d20 %d %s %d = %d   vs DC %d", r.ability or "", r.d20,
                r.bonus < 0 and "-" or "+", math.abs(r.bonus), r.d20 + r.bonus, r.dc), 1, 1, 1)
        elseif r.kind == "D" then
            GameTooltip:AddLine(string.format("%d %s%s", r.damage, r.dtype, r.halved and " (halved by a save)" or ""), 1, 1, 1)
        end
        GameTooltip:Show()
    end)
    c:SetScript("OnLeave", function() GameTooltip:Hide() end)
    return c
end

local function CardDie(c, i)
    local sheet = math.floor(i / 16) + 1
    local cell = i % 16
    local col, row = cell % 4, math.floor(cell / 4)
    c.die:SetTexture(MEDIA .. "dice" .. sheet)
    c.die:SetTexCoord(col / 4, (col + 1) / 4, row / 4, (row + 1) / 4)
end

local function SmallDie(t, sides, i)
    local col, row = i % 8, math.floor(i / 8)
    t:SetTexture(MEDIA .. "d" .. sides)
    t:SetTexCoord(col / 8, (col + 1) / 8, row / 4, (row + 1) / 4)
end

local function LayoutFeed()
    local folded = DnDSaved.rollsFolded
    if folded then
        feedFold:SetNormalTexture("Interface\\Buttons\\UI-PlusButton-Up")
        feedFold:SetPushedTexture("Interface\\Buttons\\UI-PlusButton-Down")
    else
        feedFold:SetNormalTexture("Interface\\Buttons\\UI-MinusButton-Up")
        feedFold:SetPushedTexture("Interface\\Buttons\\UI-MinusButton-Down")
    end
    -- a panel of its own height (drag the grip): the newest card on top, the wheel to go back through older ones
    local h = math.max(100, DnDSaved.feedH or 250)
    feed.scroll = math.max(0, math.min(feed.scroll or 0, #cards - 1))
    local y, full = -24, false
    for i, c in ipairs(cards) do
        c:ClearAllPoints()
        local fits = not folded and not full and i > feed.scroll and (-y + c.h) <= h - 4
        if not folded and i > feed.scroll and not fits then full = true end
        if fits then
            c:SetPoint("TOPLEFT", feed, "TOPLEFT", 6, y)
            c:SetHeight(c.h - 4)
            y = y - c.h
        end
        Shown(c, fits)
    end
    feedTitle:SetText(feed.scroll > 0 and string.format("Rolls  |cff9a8a70(+%d newer - wheel up)|r", feed.scroll) or "Rolls")
    if not feed.sizing then feed:SetHeight(folded and 26 or h) end
    Shown(feedLast, folded)
    if feed.grip then Shown(feed.grip, not folded) end
end

-- the wheel goes back through older rolls (and forward again); the grip at the bottom right sets the panel's height
feed:EnableMouseWheel(true)
feed:SetScript("OnMouseWheel", function(_, delta)
    feed.scroll = math.max(0, (feed.scroll or 0) - delta)
    LayoutFeed()
end)
feed:SetResizable(true)
feed:SetMinResize(FEED_W, 100)
feed:SetMaxResize(FEED_W, 900)
feed.grip = CreateFrame("Button", nil, feed)
feed.grip:SetWidth(16)
feed.grip:SetHeight(16)
feed.grip:SetPoint("BOTTOMRIGHT", -3, 3)
feed.grip:SetNormalTexture("Interface\\ChatFrame\\UI-ChatIM-SizeGrabber-Up")
feed.grip:SetHighlightTexture("Interface\\ChatFrame\\UI-ChatIM-SizeGrabber-Highlight")
feed.grip:SetPushedTexture("Interface\\ChatFrame\\UI-ChatIM-SizeGrabber-Down")
feed.grip:SetScript("OnMouseDown", function()
    feed.sizing = true
    feed:StartSizing("BOTTOM")
end)
feed.grip:SetScript("OnMouseUp", function()
    feed:StopMovingOrSizing()
    feed.sizing = false
    DnDSaved.feedH = math.floor(feed:GetHeight())
    LayoutFeed()
end)
feed:SetScript("OnSizeChanged", function()
    if feed.sizing then
        DnDSaved.feedH = math.floor(feed:GetHeight())
        LayoutFeed()
    end
end)

feedFold:SetScript("OnClick", function()
    DnDSaved.rollsFolded = not DnDSaved.rollsFolded
    LayoutFeed()
end)

local function Signed(n) return (n >= 0 and "+ " or "- ") .. math.abs(n) end

local function AddRollCard(r)
    local c = NewCard()
    c.r = r
    c.t0 = GetTime()
    c.stage = 0
    c.dstage = 0
    c.rolled, c.banked, c.dsound = false, false, false
    c.num:SetText("")
    c.line2:SetText("")
    c.dmgText:SetText("")
    for _, d in ipairs(c.dmg) do d.tex:Hide() d.num:SetText("") end
    -- damage dice to show, if any
    c.dice = nil
    if r.rolls and #r.rolls > 0 and SMALL_DICE[r.sides] then c.dice = r.rolls end
    local hasDamage = (r.kind == "D") or (r.kind == "A" and r.outcome > 0)
    c.h = CARD_H + (hasDamage and DMG_ROW or 0)
    -- the d20 (attacks and saves) or none (a damage roll after a save)
    c.line1:ClearAllPoints()
    c.line2:ClearAllPoints()
    if r.kind == "D" then
        c.die:Hide()
        c.num:Hide()
        c.line1:SetPoint("TOPLEFT", c, "TOPLEFT", 14, -7)
        c.line2:SetPoint("TOPLEFT", c.line1, "BOTTOMLEFT", 0, -3)
        c.dstart = 0.15
    else
        c.die:Show()
        c.num:Show()
        CardDie(c, 0)
        c.num:ClearAllPoints()
        c.num:SetPoint("CENTER", c.die, "CENTER", 0, 40 * (DnDDice and DnDDice[20] and DnDDice[20].y or 0.045))
        c.line1:SetPoint("TOPLEFT", c.die, "TOPRIGHT", 6, -3)
        c.line2:SetPoint("TOPLEFT", c.die, "TOPRIGHT", 6, -21)
        c.dstart = FEED_VERDICT + 0.1
    end
    c.dmgText:ClearAllPoints()
    local shown = c.dice and math.min(#c.dice, DMG_MAX) or 0
    c.dmgText:SetPoint("LEFT", c.dmg[1].tex, "LEFT", shown * 25 + 4, 0)
    local col = r.byPlayer and "|cff40c0ff" or "|cffff6060"
    local tcol = r.byPlayer and "|cffff6060" or "|cff40c0ff"
    if r.kind == "A" then
        c.line1:SetText(string.format("%s%s|r  >  %s%s|r   |cffb0a080%s|r", col, r.attacker, tcol, r.target, r.what))
        if r.byPlayer then c.stripe:SetVertexColor(0.25, 0.6, 1) else c.stripe:SetVertexColor(1, 0.3, 0.2) end
    elseif r.kind == "S" and r.ability == "Perception" then      -- a creature looking for the sneaking rogue
        c.line1:SetText(string.format("|cffff6060%s|r   |cffb0a080Perception vs %s|r", r.target, r.what))
        c.stripe:SetVertexColor(0.45, 0.75, 1)
    elseif r.kind == "S" then
        c.line1:SetText(string.format("%s%s|r   |cffb0a080%s save vs %s|r", col, r.target, r.ability, r.what))
        c.stripe:SetVertexColor(0.8, 0.6, 1)
    else
        local ccol = r.byPlayer and "|cffff6060" or "|cff40c0ff"     -- byPlayer = the target is a player
        c.line1:SetText(string.format("%s%s|r  >  %s%s|r   |cffb0a080%s|r", ccol, r.caster, col, r.target, r.what))
        c.line2:SetText(r.halved and "|cff80ff80Saved - half damage|r" or "|cffff8060Failed the save - full damage|r")
        c.stripe:SetVertexColor(1, 0.6, 0.2)
    end
    table.insert(cards, 1, c)
    if (feed.scroll or 0) > 0 then feed.scroll = feed.scroll + 1 end
    while #cards > FEED_MAX do
        local old = table.remove(cards)
        old:Hide()
        tinsert(cardPool, old)
    end
    feed:Show()                                  -- (the roll cards' own panel, top left)
    LayoutFeed()
end

local WHOOSH = { "Sound\\Item\\Weapons\\MissSwings\\MissWhoosh1Handed.wav",
    "Sound\\Item\\Weapons\\MissSwings\\MissWhoosh2Handed.wav",
    "Sound\\Item\\Weapons\\WeaponSwings\\mWooshMedium1.wav", "Sound\\Item\\Weapons\\WeaponSwings\\mWooshMedium2.wav",
    "Sound\\Item\\Weapons\\WeaponSwings\\mWooshMedium3.wav" }
local WHOOSH_SMALL = { "Sound\\Item\\Weapons\\WeaponSwings\\mWooshSmall1.wav", "Sound\\Item\\Weapons\\WeaponSwings\\mWooshSmall2.wav",
    "Sound\\Item\\Weapons\\WeaponSwings\\mWooshSmall3.wav" }
-- an enemy's attack misses you: make it a moment. A "MISSED!" toast pops, the screen edge breathes cool green and a
-- deflect + a little fanfare play (cues evade / evade_sting). Plays even with the feed folded.
local Evade
do
    local box = CreateFrame("Frame", nil, UIParent)
    box:SetFrameStrata("FULLSCREEN_DIALOG")
    box:SetWidth(400)
    box:SetHeight(80)
    box:SetPoint("CENTER", UIParent, "CENTER", 0, 40)
    box:Hide()
    local big = box:CreateFontString(nil, "OVERLAY")
    big:SetFont("Fonts\\MORPHEUS.TTF", 42, "THICKOUTLINE")
    big:SetPoint("CENTER", 0, 8)
    local small = box:CreateFontString(nil, "OVERLAY")
    small:SetFont("Fonts\\FRIZQT__.TTF", 14, "OUTLINE")
    small:SetPoint("TOP", big, "BOTTOM", 0, -2)
    small:SetTextColor(0.85, 0.95, 0.9)
    local edge = CreateFrame("Frame", nil, UIParent)
    edge:SetAllPoints(UIParent)
    edge:SetFrameStrata("BACKGROUND")
    local edgeTex = edge:CreateTexture(nil, "ARTWORK")
    edgeTex:SetAllPoints()
    edgeTex:SetTexture(MEDIA .. "hurt")
    edgeTex:SetBlendMode("ADD")
    edgeTex:SetVertexColor(0.35, 1, 0.7)
    edge:Hide()
    local t0 = 0
    box:SetScript("OnUpdate", function(self)
        local t = GetTime() - t0
        if t > 1.6 then self:Hide() edge:Hide() return end
        local pop = t < 0.14 and (1.7 - 0.7 * t / 0.14) or (t < 0.24 and (1 - 0.08 * math.sin((t - 0.14) / 0.1 * math.pi)) or 1)
        self:SetScale(pop)
        self:SetAlpha(t < 1.15 and 1 or math.max(0, 1 - (t - 1.15) / 0.45))
        big:SetPoint("CENTER", 0, 8 + t * 14)
        edgeTex:SetAlpha(math.max(0, 0.55 * (1 - t / 0.8)))
    end)
    -- a passive check found something (TR^skill^d20^bonus^dc; d20 0 = no roll needed): the same toast, in blue
    function DnD_Discover(skill, d20, bonus, dc, ok)
        if ok == false then                          -- nothing caught your eye: the same toast, grey, the DC kept hidden
            t0 = GetTime()
            big:SetText("Nothing catches your eye")
            big:SetTextColor(0.62, 0.6, 0.56)
            small:SetText(string.format("%s: %d %s %d = %d", skill, d20, bonus >= 0 and "+" or "-", math.abs(bonus), d20 + bonus))
            edgeTex:SetVertexColor(0.5, 0.48, 0.45)
            box:Show()
            edge:Show()
            Sfx("dice_small", 0.2)
            if not Sfx("save_fail", 0.5) then PlaySound("igMainMenuOptionCheckBoxOff") end
            return
        end
        t0 = GetTime()
        big:SetText("You notice something...")
        big:SetTextColor(0.6, 0.85, 1)
        if d20 > 0 then
            small:SetText(string.format("%s: %d %s %d = %d vs DC %d", skill, d20, bonus >= 0 and "+" or "-", math.abs(bonus),
                d20 + bonus, dc))
        else
            small:SetText(skill)
        end
        edgeTex:SetVertexColor(0.45, 0.7, 1)
        box:Show()
        edge:Show()
        Sfx("dice_small", 0.2)
        After(0.35, function() Sfx("clue", 1) end)
    end

    function Evade(r)
        t0 = GetTime()
        edgeTex:SetVertexColor(0.35, 1, 0.7)
        if r.d20 == 1 then
            big:SetText("CRITICAL MISS!")
            big:SetTextColor(1, 0.85, 0.3)
        else
            big:SetText(r.outcome == -1 and "CRITICAL MISS!" or "MISSED!")
            big:SetTextColor(0.45, 1, 0.75)
        end
        small:SetText(string.format("%s's %s goes wide", r.attacker, r.what))
        box:Show()
        edge:Show()
        Sfx("evade", 0.3)
        After(0.18, function() Sfx("evade_sting", 0.3) end)
    end
end

-- treat outcomes: a card in the middle of the screen (TB, TT^text..., TE^kind^title^reward from DndTreats.cpp),
-- shown once the d20 (if any) has settled. Click or Escape to close; it goes on its own after a while.
do
    local card = CreateFrame("Frame", "DnDTreatCard", UIParent)
    card:SetFrameStrata("FULLSCREEN_DIALOG")
    card:SetWidth(490)
    card:SetHeight(160)
    card:SetPoint("CENTER", UIParent, "CENTER", 0, 90)
    card:SetBackdrop(BACKDROP)
    card:SetBackdropColor(0.05, 0.04, 0.03, 0.96)
    card:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
    if DnD_DragonFrame then                              -- the gold dragon frame (DnDSkin.lua) instead of the thin border
        -- the background stops under the gold rail (the dragon art has see-through margins outside it)
        card:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", tile = true, tileSize = 16,
            insets = { left = 18, right = 18, top = 18, bottom = 18 } })
        card:SetBackdropColor(0.05, 0.04, 0.03, 0.96)
        DnD_DragonFrame(card, 0.4)
    end
    card:EnableMouse(true)
    card:Hide()
    tinsert(UISpecialFrames, "DnDTreatCard")
    local icon = card:CreateTexture(nil, "ARTWORK")
    icon:SetWidth(40)
    icon:SetHeight(40)
    icon:SetPoint("TOPLEFT", 28, -26)
    local title = card:CreateFontString(nil, "OVERLAY")
    title:SetFont("Fonts\\MORPHEUS.TTF", 20, "OUTLINE")
    title:SetPoint("LEFT", icon, "RIGHT", 12, 0)
    local body = card:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
    body:SetPoint("TOPLEFT", 30, -76)
    body:SetWidth(430)
    body:SetJustifyH("LEFT")
    body:SetSpacing(3)
    local reward = card:CreateFontString(nil, "OVERLAY", "GameFontNormal")
    reward:SetPoint("TOPLEFT", body, "BOTTOMLEFT", 0, -10)
    reward:SetWidth(430)
    reward:SetJustifyH("LEFT")
    local hint = card:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
    hint:SetPoint("BOTTOM", 0, 26)                      -- above the dragon curled along the bottom rail
    hint:SetText("click to close")
    local buf, shownAt = "", 0
    card:SetScript("OnMouseUp", function(self) self:Hide() end)
    card:SetScript("OnUpdate", function(self)
        local t = GetTime() - shownAt
        self:SetAlpha(math.min(1, t / 0.25))
        self:SetScale(t < 0.12 and (1.12 - t) or 1)
        if t > 30 then self:Hide() end
    end)
    local ICON = { found = "Interface\\Icons\\INV_Misc_Bag_10", success = "Interface\\Icons\\INV_Misc_Spyglass_02",
        known = "Interface\\Icons\\INV_Misc_Book_09", fail = "Interface\\Icons\\INV_Misc_QuestionMark",
        town = "Interface\\Icons\\INV_Misc_Coin_02" }
    function DnD_TreatCardBegin() buf = "" end
    function DnD_TreatCardText(s) buf = buf .. s end
    function DnD_TreatCardEnd(kind, ttl, rew)
        local text = buf
        local function show()
            icon:SetTexture(ICON[kind] or ICON.found)
            if kind == "fail" then
                title:SetTextColor(0.8, 0.55, 0.5)
                title:SetText((ttl ~= "" and ttl .. ": " or "") .. "nothing found")
            else
                title:SetTextColor(GOLD[1] + 0.1, GOLD[2] + 0.1, GOLD[3] + 0.1)
                title:SetText(ttl ~= "" and ttl or "A Discovery")
            end
            body:SetText(text)
            if rew and rew ~= "" then reward:SetText("|cffffd100You take:|r  " .. rew) reward:Show()
            else reward:SetText("") reward:Hide() end
            card:SetHeight(76 + body:GetHeight() + (reward:IsShown() and (reward:GetHeight() + 10) or 0) + 44)
            shownAt = GetTime()
            card:Show()
            if kind == "fail" then Sfx("patience_drop") else Sfx("loot") end
        end
        -- after the d20 has landed, and after a treat minigame's reveal has finished (its panel closes on its own)
        local function whenFree()
            if DnDGame and DnDGame:IsShown() then After(0.15, whenFree) else show() end
        end
        if D and D.playing then After(math.max(0.2, DICE_TOTAL - (GetTime() - D.t0) + 0.3), whenFree) else whenFree() end
    end
end

-- level-up: a card with what the level brings (LU) and, when a choice is due (LP^subclass / LP^asi), its buttons
do
    local up = CreateFrame("Frame", "DnDLevelUp", UIParent)
    up:SetFrameStrata("FULLSCREEN_DIALOG")
    up:SetWidth(520)
    up:SetHeight(200)
    up:SetPoint("CENTER", UIParent, "CENTER", 0, 60)
    if DnD_BlizzDialog then DnD_BlizzDialog(up, "Level Up") else
        up:SetBackdrop(BACKDROP)
        up:SetBackdropColor(0.05, 0.04, 0.03, 0.97)
        up:SetBackdropBorderColor(GOLD[1], GOLD[2], GOLD[3], 1)
    end
    up:EnableMouse(true)
    up:SetMovable(true)
    up:RegisterForDrag("LeftButton")
    up:SetScript("OnDragStart", up.StartMoving)
    up:SetScript("OnDragStop", up.StopMovingOrSizing)
    up:Hide()
    tinsert(UISpecialFrames, "DnDLevelUp")
    local title = up:CreateFontString(nil, "OVERLAY")
    title:SetFont("Fonts\\MORPHEUS.TTF", 26)
    title:SetTextColor(1, 0.85, 0.35)
    title:SetShadowColor(0, 0, 0, 1)
    title:SetShadowOffset(1, -1)
    title:SetPoint("TOP", 0, -30)
    local body = up:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
    body:SetPoint("TOPLEFT", 32, -70)
    body:SetWidth(476)
    body:SetJustifyH("LEFT")
    body:SetSpacing(4)
    local ask = up:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
    ask:SetPoint("TOPLEFT", body, "BOTTOMLEFT", 0, -14)
    local close = CreateFrame("Button", nil, up, "UIPanelButtonTemplate")
    close:SetWidth(120)
    close:SetHeight(24)
    close:SetPoint("BOTTOM", 0, 26)
    close:SetText("Continue")
    close:SetScript("OnClick", function() up:Hide() end)
    up:HookScript("OnHide", function() up.levelCard = nil end)   -- (the next card starts as choices only)
    local buttons = {}
    local function Button(i)
        local b = buttons[i]
        if b then return b end
        b = CreateFrame("Button", "DnDLevelUpChoice" .. i, up, "UIPanelButtonTemplate")
        b:SetHeight(26)
        b.desc = up:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
        b.desc:SetJustifyH("LEFT")
        buttons[i] = b
        return b
    end
    local CHOICES = {
        subclass = { "Choose your Arcane Tradition:", {
            { "Abjuration", "pick^subclass^Abjuration",
              "Arcane Ward: Mage Armor raises a magical ward (2 x level + INT) that soaks damage first. At 6, short rests restore it." },
            { "Evocation", "pick^subclass^Evocation",
              "Empowered Evocation: + INT to the damage of evocation spells. At 6, damage cantrips that miss still deal half." },
        } },
        asi = { "Ability Score Improvement - choose one:", {
            { "+2 Intelligence", "pick^asi^INT", "Spell attacks, save DCs and Arcane Ward all improve." },
            { "+2 Constitution", "pick^asi^CON", "More hit points every level." },
            { "+2 Dexterity", "pick^asi^DEX", "Better Armour Class and initiative." },
            { "+1 / +1", "page:split", "+1 to two different abilities." },
            { "A feat...", "page:feats", "Take a feat instead: Alert, Tough, Mobile, Resilient, Elemental Adept and more." },
        } },
    }
    local FIGHTER_CHOICES = {
        style = { "Choose your Fighting Style:", {
            { "Archery", "pick^style^Archery", "+2 to attack rolls with ranged weapons (your crossbow)." },
            { "Defense", "pick^style^Defense", "+1 Armour Class while you wear armour." },
            { "Dueling", "pick^style^Dueling", "+2 damage with a one-handed melee weapon and no second weapon (a shield is fine)." },
            { "Great Weapon", "pick^style^Great Weapon Fighting",
              "Two-handed weapons: damage dice that roll a 1 or 2 are rolled again." },
            { "Two-Weapon", "pick^style^Two-Weapon Fighting",
              "A weapon in each hand: your off-hand strike adds your ability modifier to its damage." },
        } },
        subclass = { "Choose your Martial Archetype:", {
            { "Champion", "pick^subclass^Champion", "Improved Critical: your weapon attacks score a critical hit on a 19 or 20." },
            { "Battle Master", "pick^subclass^Battle Master",
              "4 superiority dice (d8, back on a short rest) and three maneuvers: Trip, Pushing and Menacing Attack." },
        } },
        asi = { "Ability Score Improvement - choose one:", {
            { "+2 Strength", "pick^asi^STR", "Hit more often and harder with your weapons; Athletics." },
            { "+2 Constitution", "pick^asi^CON", "More hit points every level." },
            { "+2 Dexterity", "pick^asi^DEX", "Initiative, and Armour Class in light or medium armour." },
            { "+1 / +1", "page:split", "+1 to two different abilities." },
            { "A feat...", "page:feats", "Take a feat instead: Great Weapon Master, Savage Attacker, Mobile, Tough and more." },
        } },
    }
    -- the ability improvement buttons: the class's three most useful abilities, the split, and the feat page
    local function AsiFor(a, b, c)
        local LONG = { STR = "Strength", DEX = "Dexterity", CON = "Constitution", INT = "Intelligence", WIS = "Wisdom", CHA = "Charisma" }
        return { "Ability Score Improvement - choose one:", {
            { "+2 " .. LONG[a[1]], "pick^asi^" .. a[1], a[2] },
            { "+2 " .. LONG[b[1]], "pick^asi^" .. b[1], b[2] },
            { "+2 " .. LONG[c[1]], "pick^asi^" .. c[1], c[2] },
            { "+1 / +1", "page:split", "+1 to two different abilities." },
            { "A feat...", "page:feats", "Take a feat instead: Alert, Tough, Mobile, Resilient and more." },
        } }
    end
    local CLASS_CHOICES = {
        Wizard = CHOICES,
        Fighter = FIGHTER_CHOICES,
        Barbarian = {
            subclass = { "Choose your Primal Path:", {
                { "Berserker", "pick^subclass^Berserker", "Frenzy: while raging, a melee attack as a Bonus Action each turn. At 6, you can't be frightened while raging." },
                { "Bear Totem", "pick^subclass^Bear Totem", "While raging, resistant to every kind of damage but psychic. At 6, advantage on Strength checks." },
            } },
            asi = AsiFor({ "STR", "Hit harder and more often; Athletics." }, { "CON", "More hit points, and better Unarmored Defense." },
                { "DEX", "Initiative, and Unarmored Defense." }),
        },
        Rogue = {
            subclass = { "Choose your Roguish Archetype:", {
                { "Thief", "pick^subclass^Thief", "Fast Hands: a second Bonus Action every turn - Hide and strike, Dash twice." },
                { "Assassin", "pick^subclass^Assassin", "Assassinate: advantage against anyone who hasn't acted yet; surprised foes take critical hits." },
            } },
            asi = AsiFor({ "DEX", "Attacks, damage, Stealth and Armour Class." }, { "CON", "More hit points." },
                { "WIS", "Perception and Insight." }),
        },
        Monk = {
            subclass = { "Choose your Monastic Tradition:", {
                { "Open Hand", "pick^subclass^Open Hand", "Each Flurry of Blows hit can knock the foe prone. At 6, Wholeness of Body heals you." },
                { "Shadow", "pick^subclass^Shadow", "Cloak of Shadows: hide for 2 ki. At 6, Shadow Step: teleport and strike with advantage." },
            } },
            asi = AsiFor({ "DEX", "Martial Arts attacks, damage and Armour Class." }, { "WIS", "Armour Class and your ki DC." },
                { "CON", "More hit points." }),
        },
        Sorcerer = {
            subclass = { "Choose your Sorcerous Origin:", {
                { "Red Dragon", "pick^subclass^Draconic Red", "Draconic Bloodline (fire): +1 HP per level, AC 13 + DEX without armour; at 6, + CHA to fire damage." },
                { "White Dragon", "pick^subclass^Draconic White", "Draconic Bloodline (cold): +1 HP per level, AC 13 + DEX; at 6, + CHA to cold damage." },
                { "Blue Dragon", "pick^subclass^Draconic Blue", "Draconic Bloodline (lightning): +1 HP per level, AC 13 + DEX; at 6, + CHA to lightning damage." },
                { "Wild Magic", "pick^subclass^Wild Magic", "Your spells may surge with wild effects; Tides of Chaos gives advantage once a rest. At 6, Bend Luck." },
            } },
            meta = { "Metamagic - choose two (one at a time):", {
                { "Quickened", "pick^meta^Quickened", "2 points: an Action spell takes a Bonus Action instead - two spells in one turn." },
                { "Twinned", "pick^meta^Twinned", "1 point: a single-target spell strikes a second foe too." },
                { "Heightened", "pick^meta^Heightened", "3 points: the first save against your spell is at disadvantage." },
                { "Empowered", "pick^meta^Empowered", "1 point: your spell's 1s and 2s on damage dice are rolled again." },
            } },
            asi = AsiFor({ "CHA", "Spell attacks and save DCs." }, { "CON", "More hit points." }, { "DEX", "Initiative and Armour Class." }),
        },
        Cleric = {
            subclass = { "Choose your Divine Domain:", {
                { "Life Domain", "pick^subclass^Life", "Disciple of Life: your healing spells heal 2 + their level more; Preserve Life (Channel Divinity); at 6, Blessed Healer." },
                { "Tempest Domain", "pick^subclass^Tempest", "Martial weapons; Wrath of the Storm answers hits with lightning; Thunderwave, Shatter, Call Lightning, Sleet Storm; Destructive Wrath; at 6, Thunderbolt Strike." },
            } },
            asi = AsiFor({ "WIS", "Spell attacks, save DCs and more healing." }, { "CON", "More hit points, and steadier concentration." },
                { "STR", "Weapon attacks in heavy armour." }),
        },
        Bard = {
            subclass = { "Choose your Bard College:", {
                { "College of Lore", "pick^subclass^Lore", "Three more skills (Perception, Insight, Investigation); Cutting Words - your reaction and a Bardic Inspiration die spoil a foe's hit. At 6, Magical Secrets: Fireball and Misty Step." },
                { "College of Valor", "pick^subclass^Valor", "Martial weapons; at 6, Extra Attack - the Attack action swings twice." },
            } },
            asi = AsiFor({ "CHA", "Spell attacks, save DCs, and more Bardic Inspiration." }, { "DEX", "Armour Class, initiative and finesse weapons." },
                { "CON", "More hit points, and steadier concentration." }),
        },
        Druid = {
            subclass = { "Choose your Druid Circle:", {
                { "Circle of the Land", "pick^subclass^Land", "Natural Recovery - spell slots back on a short rest, once a day; Barkskin at 3; at 6, Land's Stride." },
                { "Circle of the Moon", "pick^subclass^Moon", "Combat Wild Shape - a Bonus Action; brown bear and dire wolf forms; at 6, the sabre-tooth." },
            } },
            asi = AsiFor({ "WIS", "Spell attacks, save DCs and Shillelagh." }, { "CON", "More hit points, and steadier concentration." },
                { "DEX", "Armour Class and initiative." }),
        },
        Warlock = {
            subclass = { "Choose your Otherworldly Patron:", {
                { "The Fiend", "pick^subclass^Fiend", "Kills give temporary hit points (Dark One's Blessing); fire spells - Burning Hands, Scorching Ray, Fireball. At 6, +1d10 on a save." },
                { "The Great Old One", "pick^subclass^Great Old One", "Dissonant Whispers: psychic damage that frightens. At 6, Entropic Ward turns a foe's attack aside." },
                { "The Archfey", "pick^subclass^Archfey", "Faerie Fire, and Fey Presence: frighten everything next to you. At 6, Misty Escape: vanish when hurt." },
            } },
            inv = { "Eldritch Invocation - choose one:", {
                { "Agonizing Blast", "pick^inv^Agonizing Blast", "+ your Charisma to each Eldritch Blast beam." },
                { "Searing Blast", "pick^inv^Searing Blast", "+2 damage to each Eldritch Blast beam (with Agonizing Blast too)." },
                { "Armor of Shadows", "pick^inv^Armor of Shadows", "Mage Armor at will, no slot: AC 13 + DEX." },
                { "Fiendish Vigour", "pick^inv^Fiendish Vigour", "False Life at will, no slot: 1d4+4 temporary hit points." },
                { "Beguiling Influence", "pick^inv^Beguiling Influence", "Proficiency in Deception and Persuasion." },
                { "Thirsting Blade", "pick^inv^Thirsting Blade", "Pact of the Blade, level 5: the Attack action swings twice." },
            } },
            pact = { "Choose your Pact Boon:", {
                { "Pact of the Blade", "pick^pact^Blade", "Any melee weapon is your pact weapon: proficient, and Charisma for attack and damage." },
                { "Pact of the Tome", "pick^pact^Tome", "Your Book of Shadows: three cantrips - Fire Bolt, Ray of Frost, Shocking Grasp." },
            } },
            asi = AsiFor({ "CHA", "Spell attacks, save DCs and Agonizing Blast." }, { "CON", "More hit points." },
                { "DEX", "Initiative and Armour Class." }),
        },
    }
    -- a choice list without what's already been taken (metamagic comes back until both are picked)
    local function FilterChoices(list)
        local out, picks = {}, (S.sheet and S.sheet.picks) or ""
        local level = S.sheet and S.sheet.level or 1
        for _, opt in ipairs(list) do
            local kind, name = opt[2]:match("^pick%^(%a+)%^(.+)$")
            local taken = (kind == "meta" or kind == "inv") and picks:find(kind .. ":" .. name, 1, true)
            -- Thirsting Blade: the Blade's, from level 5
            local lockLevel = DnD_ClassLevel and DnD_ClassLevel("Warlock") or level
            local barred = kind == "inv" and name == "Thirsting Blade" and not (lockLevel >= 5 and picks:find("pact:Blade", 1, true))
            if not taken and not barred then table.insert(out, opt) end
        end
        return out
    end
    -- which feats a class may take (the server's FeatAllowed): heavy armour fighters, medium armour fighters and
    -- barbarians, spell feats the casters
    local function FeatAllowed(who)
        local function has(name)
            if DnD_ClassLevel then return DnD_ClassLevel(name) > 0 end
            return (S.sheet and S.sheet.class) == name
        end
        if who == "fighter" then return has("Fighter") end
        if who == "medium" then return has("Fighter") or has("Barbarian") end
        if who == "wizard" then return has("Wizard") or has("Sorcerer") or has("Warlock") or has("Bard") or has("Druid") or has("Cleric") end
        return true
    end
    local ABIL = { STR = "Strength", DEX = "Dexterity", CON = "Constitution", INT = "Intelligence", WIS = "Wisdom", CHA = "Charisma" }
    local ABIL_ORDER = { "STR", "DEX", "CON", "INT", "WIS", "CHA" }
    -- the feats (sFeatDefs in DndLevels.cpp): name, what it does, variants to choose from, only for "fighter" / "wizard"
    local FEATS = {
        { "Alert", "+5 to initiative, and you can't be surprised." },
        { "Athlete", "+1 Strength or Dexterity. Your Jump goes 50% further.", { "STR", "DEX" } },
        { "Crossbow Expert", "No disadvantage on crossbow shots with an enemy next to you." },
        { "Durable", "+1 Constitution. A short rest restores all your hit points." },
        { "Elemental Adept", "Choose an element. Your spells and attacks ignore resistance to it, and your spell damage "
          .. "dice of that element treat a 1 as a 2.", { "Fire", "Cold", "Lightning", "Thunder", "Acid" } },
        { "Great Weapon Master", "A critical hit or a kill with a melee weapon lets you attack once more as a Bonus Action." },
        { "Heavy Armour Master", "+1 Strength. In heavy armour, bludgeoning, piercing and slashing damage you take is "
          .. "reduced by 3.", nil, "fighter" },
        { "Martial Adept", "One more superiority die (d8, back on a short rest). Not a Battle Master? You learn Trip, "
          .. "Pushing and Menacing Attack, with one die." },
        { "Medium Armour Master", "Medium armour adds up to +3 Dexterity to your Armour Class instead of +2.", nil, "medium" },
        { "Mobile", "+3 m movement. After a Dash, difficult terrain doesn't slow you. Enemies you attack in melee "
          .. "can't make Opportunity Attacks against you that turn." },
        { "Resilient", "+1 to an ability, and proficiency in its saving throws.", ABIL_ORDER },
        { "Savage Attacker", "Melee weapon damage is rolled twice and you keep the better roll." },
        { "Shield Master", "+2 to Dexterity saving throws while you carry a shield." },
        { "Spell Sniper", "Your spell attacks score a critical hit on a 19 or 20.", nil, "wizard" },
        { "Tavern Brawler", "+1 Strength or Constitution. Unarmed strikes and thrown weapons add your Strength "
          .. "modifier twice, to hit and to damage.", { "STR", "CON" } },
        { "Tough", "+2 hit points per level (now and later)." },
        { "War Caster", "Advantage on the Constitution saves that keep your concentration when you take damage.", nil, "wizard" },
        { "Weapon Master", "+1 Strength or Dexterity, and proficiency with every weapon.", { "STR", "DEX" } },
    }
    DnD_FEATS = FEATS                              -- (the full sheet shows what each feat does: DnDSaves.lua)
    local hint = up:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
    hint:SetJustifyH("LEFT")
    hint:SetWidth(476)
    local back = CreateFrame("Button", nil, up, "UIPanelButtonTemplate")
    back:SetWidth(100)
    back:SetHeight(22)
    back:SetText("Back")
    local page, featSel, split = nil, nil, {}
    local pending = ""
    local Layout
    local function Choose(msg)
        PlaySound("igMainMenuOptionCheckBoxOn")
        SendAddonMessage(PREFIX_OUT, msg, "WHISPER", UnitName("player"))
        page, featSel, split = nil, nil, {}
    end
    local function Go(p)
        PlaySound("igMainMenuOptionCheckBoxOn")
        page = p
        Layout()
    end
    -- a grid of plain buttons (no side text): label, on click, hover text
    local function Grid(items, y, cols, width)
        for i, it in ipairs(items) do
            local b = Button(i)
            b:SetText(it[1])
            b:SetWidth(width)
            b:ClearAllPoints()
            b:SetPoint("TOPLEFT", up, "TOPLEFT", 32 + ((i - 1) % cols) * (width + 6), y - math.floor((i - 1) / cols) * 30)
            b:SetScript("OnClick", it[2])
            b:SetScript("OnEnter", it[3] and function() hint:SetText(it[3]) end or nil)
            b:Show()
        end
        return y - math.ceil(#items / cols) * 30
    end
    local function FeatPage(y)
        if page == "feats" then
            ask:SetText(pending == "feat1" and "Choose your starting feat:" or "Choose a feat:")
            local items = {}
            for _, f in ipairs(FEATS) do
                if not f[4] or FeatAllowed(f[4]) then
                    table.insert(items, { f[1], function()
                        if f[3] then featSel = f Go("variant") else Choose("pick^" .. (pending == "feat1" and "feat1" or "feat") .. "^" .. f[1]) end
                    end, "|cffffd100" .. f[1] .. "|r  " .. f[2] })
                end
            end
            y = Grid(items, y, 3, 152)
            hint:SetText("|cff9a8a70Point at a feat to read what it does.|r")
        elseif page == "variant" and featSel then
            ask:SetText(featSel[1] .. ": choose one")
            local items = {}
            for _, v in ipairs(featSel[3]) do
                table.insert(items, { ABIL[v] or v, function() Choose("pick^" .. (pending == "feat1" and "feat1" or "feat") .. "^" .. featSel[1] .. "^" .. v) end })
            end
            y = Grid(items, y, 3, 152)
            hint:SetText(featSel[2])
        elseif page == "split" then
            ask:SetText("+1 to two different abilities:")
            local items = {}
            for _, a in ipairs(ABIL_ORDER) do
                table.insert(items, { (split[a] and "|cff40ff40" or "") .. ABIL[a], function()
                    split[a] = not split[a] or nil
                    local chosen = {}
                    for _, k in ipairs(ABIL_ORDER) do if split[k] then table.insert(chosen, k) end end
                    if #chosen == 2 then Choose("pick^asi2^" .. chosen[1] .. "^" .. chosen[2]) else Go("split") end
                end })
            end
            y = Grid(items, y, 3, 152)
            hint:SetText("|cff9a8a70Pick two (scores stop at 20).|r")
        end
        hint:ClearAllPoints()
        hint:SetPoint("TOPLEFT", up, "TOPLEFT", 32, y - 6)
        hint:Show()
        y = y - 12 - math.max(14, hint:GetHeight())
        back:ClearAllPoints()
        back:SetPoint("TOPLEFT", up, "TOPLEFT", 32, y)
        back:SetScript("OnClick", function() Go(page == "variant" and "feats" or nil) end)
        if pending == "feat1" and page == "feats" then back:Hide() else back:Show() end
        return y - 26
    end
    Layout = function()
        local kind, forClass = pending:match("^([^%^]*)%^?(.*)$")
        local cls = (forClass ~= "" and forClass) or (S.sheet and S.sheet.class) or "Wizard"
        local c = (CLASS_CHOICES[cls] or CHOICES)[kind]
        for _, b in ipairs(buttons) do b:Hide() b.desc:Hide() b:SetScript("OnEnter", nil) end
        hint:Hide()
        back:Hide()
        local y = -(70 + body:GetHeight() + 14)
        if DnD_HideChoiceRows then DnD_HideChoiceRows(up) end
        if kind == "subclass" and forClass ~= "" and forClass ~= (S.sheet and S.sheet.class) then
            ask:SetText("")                         -- (a second class's: which class it's for goes in the question)
        end
        if pending == "subrace" then
            local _, race = UnitRace("player")
            c = { "Choose your people:", {} }
            for _, sr in ipairs(DnD_SUBRACES[race] or {}) do
                table.insert(c[2], { sr[1], "pick^subrace^" .. sr[1], sr[2] })
            end
        end
        if pending == "feat1" then                      -- every character's free feat at level 1: straight to the list
            page = page or "feats"
            ask:Show()
            y = FeatPage(y - 26)
            close:Hide()
        elseif c and pending == "asi" and page then
            ask:Show()
            y = FeatPage(y - 26)
            close:Hide()
        elseif c then
            ask:SetText(kind == "subclass" and forClass ~= "" and (forClass .. " - " .. c[1]) or c[1])
            ask:Show()
            y = y - 26
            for i, opt in ipairs(FilterChoices(c[2])) do
                local b = DnD_ChoiceRow and DnD_ChoiceRow(up, i, 460) or Button(i)
                if DnD_ChoiceRow then
                    b:Set(opt[1], opt[3], DnD_ChoiceIcon(opt[2]))
                    b:SetPoint("TOPLEFT", up, "TOPLEFT", 30, y)
                else
                    b:SetText(opt[1])
                    b:SetWidth(150)
                    b:ClearAllPoints()
                    b:SetPoint("TOPLEFT", up, "TOPLEFT", 32, y)
                    b.desc:ClearAllPoints()
                    b.desc:SetPoint("LEFT", b, "RIGHT", 10, 0)
                    b.desc:SetWidth(310)
                    b.desc:SetText(opt[3])
                    b.desc:Show()
                end
                b:SetScript("OnClick", function()
                    if opt[2]:find("^page:") then Go(opt[2]:sub(6)) else Choose(opt[2]) end
                end)
                b:Show()
                y = y - (DnD_ChoiceRow and (b:GetHeight() + 5) or math.max(30, b.desc:GetHeight() + 10))
            end
            close:Hide()
        else
            ask:Hide()
            close:Show()
            y = y - 10
        end
        up:SetHeight(-y + 62)
    end
    function DnD_LevelUp(level, hp, maxhp, slots, spells, features, cls)
        Sfx("level_up")
        title:SetText("Level " .. level .. "!" .. ((cls and cls ~= "") and ("  |cffffffff" .. cls .. "|r") or ""))
        if up.banner then up.banner:SetText("Level Up") end
        local lines = { string.format("|cff80ff80+%d hit points|r  (now %d)", hp, maxhp) }
        if slots ~= "" then table.insert(lines, "|cffc8a0ffSpell slots|r  " .. slots) end
        if spells ~= "" then table.insert(lines, "|cffffd100New spells|r  " .. spells .. "  |cff9a8a70(on your lower bars)|r") end
        for f in string.gmatch(features, "[^|]+") do table.insert(lines, "- " .. f) end
        body:SetText(table.concat(lines, "\n"))
        up.levelCard = true                  -- (a level's news: it stays up for Continue after its choices)
        Layout()
        up:Show()
        Sfx("cleared", 1)
    end
    function DnD_PendingChoice(choice)
        if DnD_ClassChoice then DnD_ClassChoice(choice or "") end      -- (DnDClasses.lua: the class picker, the button's glow)
        if (choice or ""):find("^class") then
            if up:IsShown() and not up.levelCard then up:Hide() end
            return                                  -- (the Classes window asks it)
        end
        if (choice or "") ~= pending then page, featSel, split = nil, nil, {} end
        pending = choice or ""
        if pending ~= "" then
            -- a card that is only choices (a new character's subrace, then feat) is retitled for each one; a level's card
            -- keeps its news
            if not up:IsShown() or not up.levelCard then
                title:SetText(pending == "feat1" and "A Talent" or (pending == "subrace" and "Your Blood" or "A choice awaits"))
                if up.banner then up.banner:SetText(pending == "feat1" and "Starting Feat" or (pending == "subrace" and "Heritage" or "A Choice")) end
                body:SetText(pending == "feat1" and "Every adventurer has a knack of their own. Choose a feat to start with - it's yours on top of your race's gifts."
                    or (pending == "subrace" and "Where do your people come from? Your race gives you its gifts; your kin add their own."
                    or "Your training has reached a turning point."))
            end
            Layout()
            up:Show()
        elseif up:IsShown() then
            if up.levelCard then
                Layout()                     -- the level's news, with Continue
            else
                up:Hide()                    -- nothing more to choose and nothing to read: no empty card
            end
        end
    end
end

local function RollSound(r)
    -- (folding the feed only saves screen space: the sounds still play; /dnd sound is the mute)
    if r.kind == "A" and not r.byPlayer and r.outcome <= 0 then Evade(r) end
    if r.kind == "A" then
        if r.outcome <= 0 then
            PlaySoundFile(WHOOSH[math.random(#WHOOSH)])                      -- a clean miss
            if r.outcome == -1 and not Sfx("crit_miss") then PlaySound("igQuestFailed") end
        elseif r.outcome == 2 then
            PlaySoundFile("Sound\\Item\\Weapons\\WeaponSwings\\mWooshLargeCrit.wav")
            Sfx("crit_hit")
        else
            PlaySoundFile(WHOOSH_SMALL[math.random(#WHOOSH_SMALL)])
        end
    elseif r.kind == "S" and r.ability == "Perception" then
        if not Sfx(r.saved and "save_fail" or "save_ok") then              -- spotted is bad news here
            PlaySound(r.saved and "igMainMenuOptionCheckBoxOff" or "igMainMenuOptionCheckBoxOn")
        end
    elseif r.kind == "S" then
        if not Sfx(r.saved and "save_ok" or "save_fail") then
            PlaySound(r.saved and "igMainMenuOptionCheckBoxOn" or "igMainMenuOptionCheckBoxOff")
        end
    end
end



local function Verdict(r)
    if r.kind == "A" then
        local total = r.d20 + r.bonus
        local tag
        if r.outcome == 2 then tag = "|cffffd100CRITICAL HIT|r"
        elseif r.outcome == 1 then tag = "|cff40ff40HIT|r"
        elseif r.outcome == -1 then tag = "|cffff4040CRITICAL MISS|r"
        else tag = "|cffaaaaaaMISS|r" end
        local adv = r.adv > 0 and " |cff80ff80(adv)|r" or (r.adv < 0 and " |cffff8080(dis)|r" or "")
        return string.format("%d %s = |cffffffff%d|r vs AC %d%s   %s", r.d20, Signed(r.bonus), total, r.ac, adv, tag),
            string.format("%s > %s: %s", r.attacker, r.target, r.outcome > 0 and ("HIT " .. r.damage) or "MISS")
    end
    local total = r.d20 + r.bonus
    if r.ability == "Perception" then
        return string.format("%d %s = |cffffffff%d|r vs Stealth %d   %s", r.d20, Signed(r.bonus), total, r.dc,
            r.saved and "|cffff4040SPOTS YOU|r" or "|cff40ff40UNNOTICED|r"),
            string.format("%s Perception: %s", r.target, r.saved and "spots you" or "doesn't notice you")
    end
    return string.format("%d %s = |cffffffff%d|r vs DC %d   %s", r.d20, Signed(r.bonus), total, r.dc,
        r.saved and "|cff40ff40SAVED|r" or "|cffff4040FAILED|r"),
        string.format("%s %s save: %s", r.target, r.ability, r.saved and "SAVED" or "FAILED")
end

local function DamageLine(r)
    local col = DMG_COLORS[r.dtype] or { 1, 1, 1 }
    local hex = string.format("|cff%02x%02x%02x", col[1] * 255, col[2] * 255, col[3] * 255)
    local extra = ""
    if r.rolls and #r.rolls > DMG_MAX then extra = "|cffaaaaaa+" .. (#r.rolls - DMG_MAX) .. "|r " end
    local bonus = (r.dbonus or 0) ~= 0 and (" " .. Signed(r.dbonus)) or ""
    return string.format("%s%s =  |cffffffff%d|r %s%s|r%s", extra, bonus, r.damage, hex, r.dtype,
        r.halved and " |cffaaaaaa(halved)|r" or (r.outcome == 2 and " |cffffd100(crit)|r" or ""))
end

CreateFrame("Frame"):SetScript("OnUpdate", function()
    local now = GetTime()
    for _, c in ipairs(cards) do
        local t = now - c.t0
        local r = c.r
        -- the d20
        if r.kind ~= "D" and c.stage < 2 then
            if not c.rolled and t >= FEED_TUMBLE - 0.45 then
                c.rolled = true
                c.banked = Sfx("dice_small", 0.12)
            end
            if t < FEED_TUMBLE then
                CardDie(c, math.min(30, math.floor(t / FEED_TUMBLE * 31)))
            elseif c.stage < 1 then
                c.stage = 1
                CardDie(c, 31)
                c.num:SetText(r.d20)
                if r.d20 == 20 then c.num:SetTextColor(1, 0.82, 0.2)
                elseif r.d20 == 1 then c.num:SetTextColor(1, 0.3, 0.25)
                else c.num:SetTextColor(1, 0.92, 0.75) end
                if not c.banked then PlaySound("igMainMenuOptionCheckBoxOn") end
            end
            if t >= FEED_VERDICT and c.stage < 2 then
                c.stage = 2
                local full, short = Verdict(r)
                c.line2:SetText(full)
                feedLast:SetText(short)
                RollSound(r)
            end
        end
        -- the damage dice, once the hit is in
        local hasDamage = (r.kind == "D") or (r.kind == "A" and r.outcome > 0)
        if hasDamage and c.dstage < 2 and t >= c.dstart then
            local dt = t - c.dstart
            local col = DMG_COLORS[r.dtype] or { 1, 1, 1 }
            if c.dstage < 1 and not c.dsound then
                c.dsound = true
                if c.dice then Sfx("dmg_dice", 0.1) end
            end
            if c.dice then
                for i = 1, math.min(#c.dice, DMG_MAX) do
                    local d = c.dmg[i]
                    -- each die lands a beat after the previous one
                    local mine = dt - (i - 1) * 0.08
                    if mine >= 0 then
                        d.tex:Show()
                        d.tex:SetVertexColor(col[1], col[2], col[3])
                        if mine < DMG_TUMBLE then
                            SmallDie(d.tex, r.sides, (math.floor(mine / DMG_TUMBLE * 31) + i * 7) % 31)
                        else
                            SmallDie(d.tex, r.sides, 31)
                            local off = DnDDice and DnDDice[r.sides] or { y = 0 }
                            d.num:ClearAllPoints()
                            d.num:SetPoint("CENTER", d.tex, "CENTER", 0, 26 * off.y)
                            d.num:SetText(c.dice[i])
                            local top = c.dice[i] == r.sides
                            d.num:SetTextColor(1, top and 0.85 or 1, top and 0.2 or 1)   -- gold on a max roll
                        end
                    end
                end
            end
            local doneAt = (c.dice and (math.min(#c.dice, DMG_MAX) - 1) * 0.08 or 0) + DMG_TUMBLE
            if c.dstage < 1 and dt >= doneAt then
                c.dstage = 2
                c.dmgText:SetText(DamageLine(r))
                -- the blow lands: an impact by damage type
                if (r.dtype or "") ~= "" then Sfx("hit_" .. r.dtype:lower(), 0.1) end
                if r.kind == "D" then
                    feedLast:SetText(string.format("%s: %d %s%s", r.target, r.damage, r.dtype, r.halved and " (halved)" or ""))
                end
            end
        end
    end
end)

local function OnRollMessage(msg)
    local p = { strsplit("^", msg) }
    local function Rolls(s)
        local out = {}
        for v in string.gmatch(s or "", "%d+") do out[#out + 1] = tonumber(v) end
        return out
    end
    if p[1] == "RW" then
        S.rollWhy = { p[2] or "", p[3] or "" }        -- where the next attack's numbers come from (its card's mouseover)
    elseif p[1] == "RA" then
        local why = S.rollWhy or {}
        S.rollWhy = nil
        AddRollCard({ kind = "A", attacker = p[2], target = p[3], what = p[4], d20 = tonumber(p[5]) or 0, bonus = tonumber(p[6]) or 0,
            ac = tonumber(p[7]) or 0, outcome = tonumber(p[8]) or 0, damage = tonumber(p[9]) or 0, dtype = p[10] or "",
            adv = tonumber(p[11]) or 0, byPlayer = p[12] == "1", sides = tonumber(p[13]) or 0, dbonus = tonumber(p[14]) or 0,
            rolls = Rolls(p[15]), why = why[1], dwhy = why[2] })
    elseif p[1] == "RS" then
        AddRollCard({ kind = "S", target = p[2], ability = p[3], what = p[4], d20 = tonumber(p[5]) or 0, bonus = tonumber(p[6]) or 0,
            dc = tonumber(p[7]) or 0, saved = p[8] == "1", adv = tonumber(p[9]) or 0, byPlayer = p[10] == "1" })
    elseif p[1] == "RD" then
        AddRollCard({ kind = "D", caster = p[2], target = p[3], what = p[4], sides = tonumber(p[5]) or 0, dbonus = tonumber(p[6]) or 0,
            rolls = Rolls(p[7]), damage = tonumber(p[8]) or 0, dtype = p[9] or "", halved = p[10] == "1", byPlayer = p[11] == "1",
            outcome = 1 })
    end
end

---------------------------------------------------------------------------- spell tooltips: the live D&D numbers
-- Appended under every D&D spell's tooltip (action bars, spellbook), worked out from the current sheet: attack bonus or
-- save DC, damage dice with averages (cantrips scale at levels 5 and 11, like the server), cost and slots left, range,
-- and the tactical notes. Keep in step with DndSpells.cpp.
do
    -- kind: "attack" (spell attack vs AC), "save" (target saves vs your DC), "auto" (always hits), "self", "area"
    -- dice: { count, sides, bonus } (count = "cantrip" scales); per = per-dart/per-target note
    local INFO = {
        ["Fire Bolt"] = { kind = "attack", dice = { "cantrip", 10 }, dtype = "Fire", range = "18 m",
            notes = { "Ranged: disadvantage with an enemy next to you." } },
        ["Ray of Frost"] = { kind = "attack", dice = { "cantrip", 8 }, dtype = "Cold", range = "18 m",
            notes = { "On a hit: the target loses 3 m of movement next turn (Chilled)." } },
        ["Shocking Grasp"] = { kind = "attack", dice = { "cantrip", 8 }, dtype = "Lightning", range = "Melee",
            notes = { "On a hit: no reactions until its turn - walk away without an Opportunity Attack." } },
        ["Magic Missile"] = { kind = "auto", dice = { 3, 4, 3 }, dtype = "Force", range = "18 m",
            notes = { "Three darts of 1d4+1, each one always hits.", "In a fight one flies a cast: target the next foe and cast again (free) to split them." } },
        ["Burning Hands"] = { kind = "save", save = "DEX", dice = { 3, 6 }, dtype = "Fire", range = "5 m cone",
            notes = { "Every creature in the cone; half damage on a successful save.", "Mind your allies." } },
        ["Chromatic Orb: Fire"] = { kind = "attack", dice = { 3, 8 }, dtype = "Fire", range = "18 m" },
        ["Chromatic Orb: Cold"] = { kind = "attack", dice = { 3, 8 }, dtype = "Cold", range = "18 m" },
        ["Chromatic Orb: Lightning"] = { kind = "attack", dice = { 3, 8 }, dtype = "Lightning", range = "18 m" },
        ["Ice Knife"] = { kind = "attack", dice = { 1, 10 }, dtype = "Piercing", range = "18 m",
            extra = { save = "DEX", dice = { 2, 6 }, dtype = "Cold", what = "Explosion (3 m, hit or miss)" } },
        ["Grease"] = { kind = "save", save = "DEX", range = "18 m, 3.6 m radius",
            notes = { "Fail: knocked Prone - loses its next turn getting up.", "Attacks vs Prone: advantage in melee.",
                "The ground stays greased (difficult terrain) for 1 minute." } },
        ["Mage Armor"] = { kind = "self", notes = { "Base AC becomes 13 + DEX until your next long rest." } },
        ["False Life"] = { kind = "self", dice = { 1, 4, 4 }, dtype = "temporary HP",
            notes = { "Absorbs damage first; lasts until your next long rest." } },
        ["Enhanced Leap"] = { kind = "self", range = "Touch", notes = { "Jump distance tripled for 1 minute." } },
        ["Scorching Ray"] = { kind = "attack", dice = { 2, 6 }, dtype = "Fire", range = "18 m",
            notes = { "Three rays, each its own attack roll and 2d6.", "In a fight one flies a cast: target the next foe and cast again (free) to split them." } },
        ["Eldritch Blast"] = { kind = "attack", dice = { "cantrip", 10 }, dtype = "Force", range = "27 m",
            notes = { "Each beam is its own attack (two from level 5).", "Agonizing Blast: + CHA per beam; Searing Blast: +2 per beam." } },
        ["Hex"] = { kind = "self", range = "18 m", notes = { "+1d6 Necrotic on each of your hits against it, all fight.",
            "If it dies, cast Hex again to move it - no slot." } },
        ["Armor of Agathys"] = { kind = "self", notes = { "5 temporary HP per slot level; melee attackers take that much Cold while they last." } },
        ["Hellish Rebuke"] = { kind = "self", notes = { "Readied: the next creature to hurt you saves (DEX) against 2d10 Fire + 1d10 per slot level above 1st.",
            "Uses your reaction, and the slot when it fires." } },
        ["Arms of Hadar"] = { kind = "save", save = "STR", dice = { 2, 6 }, dtype = "Necrotic", range = "3 m around you",
            notes = { "+1d6 per slot level above 1st. A failed save: no reactions until its turn." } },
        ["Dissonant Whispers"] = { kind = "save", save = "WIS", dice = { 3, 6 }, dtype = "Psychic", range = "18 m",
            notes = { "+1d6 per slot level above 1st. A failed save: Frightened until your next turn." } },
        ["Faerie Fire"] = { kind = "save", save = "DEX", range = "18 m", notes = { "A failed save: attacks against it have advantage all fight." } },
        ["Vampiric Touch"] = { kind = "attack", dice = { 3, 6 }, dtype = "Necrotic", range = "melee", notes = { "You heal half the damage dealt." } },
        ["Misty Step"] = { kind = "self", range = "18 m",
            notes = { "Bonus action teleport. Doesn't use movement or provoke Opportunity Attacks." } },
        ["Shatter"] = { kind = "save", save = "CON", dice = { 3, 8 }, dtype = "Thunder", range = "18 m, 3 m radius",
            notes = { "Ground-targeted: everyone in the blast saves." } },
        ["Hold Person"] = { kind = "save", save = "WIS", range = "18 m",
            notes = { "Humanoids only. Fail: paralysed - loses its turns until it saves (once a turn).",
                "Attacks against it have advantage; melee hits from close by are critical." } },
        ["Fireball"] = { kind = "save", save = "DEX", dice = { 8, 6 }, dtype = "Fire", range = "18 m, 6 m radius",
            notes = { "Ground-targeted: everyone in the blast saves. Mind where you put it." } },
        ["Lightning Bolt"] = { kind = "save", save = "DEX", dice = { 8, 6 }, dtype = "Lightning", range = "30 m line",
            notes = { "Hits everything in a line from you through your target." } },
        ["Shove"] = { kind = "contest", range = "Melee", notes = { "Your Athletics vs their Athletics or Acrobatics.",
            "Success: pushed 4.5 m - into hazards, off ledges." } },
        ["Jump"] = { kind = "self", notes = { "Doesn't use movement or provoke Opportunity Attacks." } },
        ["Disengage"] = { kind = "self", notes = { "Move away this turn without provoking Opportunity Attacks." } },
        ["Dash"] = { kind = "self", notes = { "Double movement this turn." } },
        ["Throw"] = { kind = "attack", range = "18 m", notes = { "Throws your main-hand weapon: dagger, handaxe, spear, light hammer or javelin.",
            "Its own dice and damage, with the ability you swing it with (a dagger: Strength or Dexterity, the better).",
            "Disadvantage with an enemy next to you. Tavern Brawler: Strength again. It comes back to hand." } },
        ["Ranged Attack"] = { kind = "attack", range = "30 m", notes = { "Uses the weapon in your ranged slot: bow, crossbow, gun or thrown.",
            "Dexterity to hit and to damage (thrown: Strength if better). No ammunition needed.",
            "Disadvantage with an enemy next to you. Archery style: +2 to hit." } },
        ["Second Wind"] = { kind = "self", notes = { "Regain 1d10 + your fighter level in hit points.",
            "Once per short rest - Short Rest restores it." } },
        ["Action Surge"] = { kind = "self", notes = { "After using your Action, take one more Action this turn.",
            "Once per short rest. With Extra Attack, the new Action swings twice too." } },
        ["Trip Attack"] = { kind = "attack", range = "Melee", notes = { "A weapon attack with your main-hand weapon.",
            "On a hit: + a d8 superiority die of damage, and a Strength save or the target is knocked Prone.",
            "The die is only spent if you hit." } },
        ["Pushing Attack"] = { kind = "attack", range = "Melee", notes = { "A weapon attack with your main-hand weapon.",
            "On a hit: + a d8 superiority die of damage, and a Strength save or the target is driven 4.5 m away.",
            "The die is only spent if you hit." } },
        ["Menacing Attack"] = { kind = "attack", range = "Melee", notes = { "A weapon attack with your main-hand weapon.",
            "On a hit: + a d8 superiority die of damage, and a Wisdom save or the target is Frightened - disadvantage on its attacks until your next turn.",
            "The die is only spent if you hit." } },
    }
    local COST = { action = "|cff40ff40Action|r", bonus = "|cffffb030Bonus Action|r", free = "|cffaaaaaaFree|r" }
    local ABIL = { STR = 1, DEX = 2, CON = 3, INT = 4, WIS = 5, CHA = 6 }

    local function Dice(d, level)
        local n = d[1] == "cantrip" and (level >= 11 and 3 or (level >= 5 and 2 or 1)) or d[1]
        local b = d[3] or 0
        local avg = n * (d[2] + 1) / 2 + b
        local txt = n .. "d" .. d[2] .. (b ~= 0 and ("+" .. b) or "")
        return txt, avg, n * 1 + b, n * d[2] + b
    end
    local function Hex(dtype)
        local c = DMG_COLORS[dtype] or { 0.9, 0.9, 0.9 }
        return string.format("|cff%02x%02x%02x", c[1] * 255, c[2] * 255, c[3] * 255)
    end
    local function DamageLine(d, dtype, level)
        local txt, avg, lo, hi = Dice(d, level)
        return string.format("%s%s %s|r  |cffaaaaaa(%d-%d, avg %.1f)|r", Hex(dtype), txt, dtype, lo, hi, avg)
    end

    GameTooltip:HookScript("OnHide", function()
        if S.aoe then Send("aoe^") S.aoe = nil end
    end)
    GameTooltip:HookScript("OnUpdate", function(tt)
        if S.aoe and GetTime() - (S.aoeT or 0) > 0.4 then
            S.aoeT = GetTime()
            if tt:GetSpell() == S.aoe then Send("aoe^" .. S.aoe) else Send("aoe^") S.aoe = nil end
        end
    end)
    GameTooltip:HookScript("OnTooltipSetSpell", function(tt)
        local name, rank = tt:GetSpell()
        if S.inCombat and name and name ~= S.aoe then
            S.aoe, S.aoeT = name, GetTime()
            Send("aoe^" .. name)
        end
        -- the spell's own text, when the client left it out (DnDSpellText.lua, generated by make_patch.py)
        local text = name and DnD_SPELL_TEXT and DnD_SPELL_TEXT[name .. "|" .. (rank or "")]
        if text then
            local first, shown = text:match("^[^\n]+"), false
            for i = 2, tt:NumLines() do
                local l = _G[tt:GetName() .. "TextLeft" .. i]
                if l and l:GetText() and l:GetText():find(first, 1, true) then shown = true break end
            end
            if not shown then
                for line in (text .. "\n"):gmatch("(.-)\n") do tt:AddLine(line, 1, 0.82, 0, true) end
            end
        end
        local info = name and INFO[name]
        local sp = name and SPELLS[name]
        if not info and not sp then return end
        local sh = S.sheet
        local level = sh and sh.level or 1
        tt:AddLine(" ")
        tt:AddLine("D&D", GOLD[1] + 0.1, GOLD[2] + 0.1, GOLD[3] + 0.1)
        -- cost
        if sp then
            local cost = COST[sp.cost] or sp.cost
            if sp.slot then
                local left, max, at = SlotsLeft(DnD_UpcastLevel and DnD_UpcastLevel(name) or sp.slot, true)
                cost = string.format("%s  +  level %d slot %s(%d/%d left)|r", cost, at,
                    left > 0 and "|cff80c0ff" or "|cffff4040", left, max)
            elseif info and info.dice and info.dice[1] == "cantrip" then
                cost = cost .. "  |cffaaaaaa- cantrip, no slot|r"
            end
            tt:AddDoubleLine("Cost", cost, 0.7, 0.7, 0.7, 1, 1, 1)
        end
        if info then
            if info.range then tt:AddDoubleLine("Range", info.range, 0.7, 0.7, 0.7, 1, 1, 1) end
            -- to hit / save
            if info.kind == "attack" and sh and sh.atk then
                tt:AddDoubleLine("To hit", string.format("d20 + %d vs Armour Class", sh.atk), 0.7, 0.7, 0.7, 1, 1, 1)
                local need = math.max(2, math.min(20, 13 - sh.atk))
                tt:AddLine(string.format("    vs AC 13: hits on a %d+ (%d%%), a natural 20 crits (double dice)", need,
                    (21 - need) * 5), 0.6, 0.6, 0.6)
            elseif info.kind == "save" and sh and sh.dc then
                tt:AddDoubleLine("Save", string.format("%s save vs your DC %d", info.save, sh.dc), 0.7, 0.7, 0.7, 1, 1, 1)
            elseif info.kind == "auto" then
                tt:AddDoubleLine("To hit", "|cff40ff40Always hits|r", 0.7, 0.7, 0.7, 1, 1, 1)
            elseif info.kind == "contest" and sh then
                local str = sh.abil[ABIL.STR] or 10
                tt:AddDoubleLine("Roll", string.format("Athletics d20 %+d", math.floor((str - 10) / 2)), 0.7, 0.7, 0.7, 1, 1, 1)
            end
            -- damage / healing
            if info.dice then
                tt:AddDoubleLine(info.kind == "self" and "Gain" or "Damage", DamageLine(info.dice, info.dtype, level),
                    0.7, 0.7, 0.7, 1, 1, 1)
                if info.kind == "save" then tt:AddLine("    half damage on a successful save", 0.6, 0.6, 0.6) end
                if info.dice[1] == "cantrip" then
                    tt:AddLine(string.format("    cantrip: %s at level 5, %s at level 11", "2d" .. info.dice[2],
                        "3d" .. info.dice[2]), 0.6, 0.6, 0.6)
                end
            end
            if info.extra then
                local e = info.extra
                tt:AddDoubleLine(e.what, DamageLine(e.dice, e.dtype, level), 0.7, 0.7, 0.7, 1, 1, 1)
                if sh and sh.dc then tt:AddLine(string.format("    %s save vs DC %d, none on a success", e.save, sh.dc), 0.6, 0.6, 0.6) end
            end
            for _, n in ipairs(info.notes or {}) do tt:AddLine("- " .. n, 0.85, 0.8, 0.65, true) end
        end
        tt:Show()
    end)
end

-- easing into each line: the panel fades in, a skill check's result gets a beat of its own, the text types out
-- and the options fade in one after another. A click on the panel (or Space) skips to the end.
local REVEAL = {
    fadeIn = 0.35,          -- panel fade when a conversation opens
    firstDelay = 0.45,      -- before the first line starts typing
    lineDelay = 0.2,        -- before later lines start typing
    resultDelay = 0.9,      -- a roll's SUCCESS / FAILURE sits alone this long (longer while the die plays)
    charsPerSec = 75,
    optionGap = 0.14,       -- between options
    optionFade = 0.25,
}
local HIDDEN_TEXT = "|cff0b0906"            -- the panel's own colour: unrevealed text keeps its place in the layout
local R = { active = false }

local function BindOption(i, b)
    if T.watch then return end                   -- watching someone else's conversation: you see it, they choose
    b:EnableMouse(true)
    if i <= 9 then SetOverrideBindingClick(talk, true, tostring(i), b:GetName()) end
end

local function RevealAll()
    if D and D.playing then FinishDice() end
    if not R.active then return end
    R.active = false
    talkBody:SetText(T.text)
    ClearOverrideBindings(talk)
    for i = 1, #T.options do
        local b = talkButtons[i]
        b:SetAlpha(1)
        BindOption(i, b)
    end
    talk:SetAlpha(1)
end

CreateFrame("Button", "DnDTalkSkip", talk):SetScript("OnClick", RevealAll)
talk:SetScript("OnMouseUp", RevealAll)

local function RenderTalk()
    -- lay everything out with the full text so nothing jumps while it types
    talkBody:SetText(T.text)
    if T.result then talkResult:SetText(T.result) talkResult:Show() else talkResult:Hide() end
    local y = -52 - talkBody:GetHeight()
    ClearOverrideBindings(talk)
    for i, o in ipairs(T.options) do
        local b = TalkButton(i)
        b.idx = o.idx
        b.label:SetText(OptionLabel(i, o))
        b:SetHeight(math.max(20, b.label:GetHeight() + 6))
        b:ClearAllPoints()
        b:SetPoint("TOPLEFT", 16, y)
        y = y - b:GetHeight() - 2
        b:SetAlpha(0)
        b:EnableMouse(false)
        b:Show()
    end
    for i = #T.options + 1, #talkButtons do talkButtons[i]:Hide() end
    talk:SetHeight(-y + 14)
    T.serverClosed = false

    local now = GetTime()
    local opening = not talk:IsShown()
    R.active = true
    R.opened = now
    R.fade = opening
    local rollDelay = T.result and (D and D.playing and math.max(REVEAL.resultDelay, DICE_TOTAL - (now - D.t0) - 0.2)
        or REVEAL.resultDelay) or 0
    R.start = now + (opening and REVEAL.firstDelay or REVEAL.lineDelay) + rollDelay
    R.typedUntil = R.start + #T.text / REVEAL.charsPerSec
    R.shownChars = -1
    R.bound = 0
    talkBody:SetText(HIDDEN_TEXT .. T.text .. "|r")
    SetOverrideBindingClick(talk, true, "SPACE", "DnDTalkSkip")
    if opening then
        talk:SetAlpha(0)
        if not Sfx("talk_open") then PlaySound("igQuestListOpen") end
        talk:Show()
    end
end

CreateFrame("Frame", nil, talk):SetScript("OnUpdate", function()
    if talkPatience.flash then
        local f = GetTime() - talkPatience.flash
        if f > 1.2 then talkPatience.flash = nil talkPatience:SetAlpha(1)
        else talkPatience:SetAlpha(0.35 + 0.65 * math.abs(math.cos(f * 8))) end
    end
    if T.strobe then                             -- a picked option pulses, slow enough to read
        T.strobe.b.peer:SetAlpha(0.25 + 0.75 * math.abs(math.cos((GetTime() - T.strobe.t0) * 5)))
    end
    if not R.active then return end
    local now = GetTime()
    if R.fade then
        local a = math.min(1, (now - R.opened) / REVEAL.fadeIn)
        talk:SetAlpha(a)
        if a >= 1 then R.fade = false end
    end
    -- typing
    local n = math.max(0, math.min(#T.text, math.floor((now - R.start) * REVEAL.charsPerSec)))
    -- babble: a syllable every ~0.12 s while a character's line types (not narration)
    if n < #T.text and now >= R.start and now >= (R.nextBlip or 0) then
        R.nextBlip = now + 0.1 + math.random() * 0.07
        local who = T.speaker
        if who and who ~= "" and not S.encounterNames[who] then DnD_Babble(who) end
    end
    if n ~= R.shownChars then
        R.shownChars = n
        if n >= #T.text then
            talkBody:SetText(T.text)
        else
            talkBody:SetText(T.text:sub(1, n) .. HIDDEN_TEXT .. T.text:sub(n + 1) .. "|r")
        end
    end
    -- options, one by one
    local allIn = true
    for i = 1, #T.options do
        local appear = R.typedUntil + 0.15 + (i - 1) * REVEAL.optionGap
        local a = math.max(0, math.min(1, (now - appear) / REVEAL.optionFade))
        local b = talkButtons[i]
        b:SetAlpha(a)
        if a > 0 and i > R.bound then
            R.bound = i
            BindOption(i, b)
        end
        if a < 1 then allIn = false end
    end
    if allIn and n >= #T.text and not R.fade then
        R.active = false
        SetOverrideBinding(talk, true, "SPACE", nil)
    end
end)

talk:SetScript("OnHide", function()
    ClearOverrideBindings(talk)
    if not T.serverClosed then Send("bye") end    -- Escape / walked away from the panel
end)

-- conversations: letterbox bars while you talk (DC = start, DCX = done)
local cine = { active = false }
local bars = {}
for i, point in ipairs({ "TOP", "BOTTOM" }) do
    local b = CreateFrame("Frame", nil, UIParent)
    b:SetFrameStrata("LOW")
    b:SetPoint(point .. "LEFT", UIParent, point .. "LEFT")
    b:SetPoint(point .. "RIGHT", UIParent, point .. "RIGHT")
    b:SetHeight(1)
    local tx = b:CreateTexture(nil, "BACKGROUND")
    tx:SetAllPoints()
    tx:SetTexture(0, 0, 0, 1)
    b:Hide()
    bars[i] = b
end
local barHeight, barTarget = 0, 0

-- (No client-side movement lock here: rebinding the movement keys mid-press loses the key-up, and WoW then thinks
-- W is still held - you'd run off on your own the moment the root lifts. The server's root holds you instead.)
local function StartCine()
    if cine.active then return end
    cine.active = true
    barTarget = math.floor(UIParent:GetHeight() * 0.09)
    for _, b in ipairs(bars) do b:Show() end
end

local function EndCine()
    if not cine.active then return end
    cine.active = false
    barTarget = 0
end

CreateFrame("Frame"):SetScript("OnUpdate", function(self, elapsed)
    if barHeight ~= barTarget then
        local step = elapsed * 400
        if barHeight < barTarget then barHeight = math.min(barTarget, barHeight + step)
        else barHeight = math.max(barTarget, barHeight - step) end
        for _, b in ipairs(bars) do b:SetHeight(math.max(1, barHeight)) end
        if barHeight == 0 then for _, b in ipairs(bars) do b:Hide() end end
    end
end)

local function OnTalkMessage(msg)
    -- "Listen in" offers for a nearby player's villager chat (DnDListen.lua): not part of any panel, never held
    if msg:sub(1, 3) == "DL^" or msg:sub(1, 4) == "DLX^" or msg:sub(1, 4) == "DLG^" or msg:sub(1, 5) == "DLGX^" then
        if DnD_Listen then DnD_Listen(msg) end
        return
    end
    if (msg == "DC" or msg:sub(1, 3) == "DW^") and DnD_ListenClear then DnD_ListenClear() end
    -- the scene's tell, pinned above the panel for the whole talk (DnDTell.lua); the talk's close clears it
    if msg == "DTLX" or msg:sub(1, 4) == "DTL^" then
        if DnD_TellPin then DnD_TellPin(msg) end
        return
    end
    if msg == "DX" and DnD_TellPin then DnD_TellPin("DX") end
    -- an onlooker's panel holds the talker's pick a moment: what follows waits, then plays in order
    if T.holdUntil and GetTime() < T.holdUntil then
        tinsert(T.held, msg)
        return
    end
    local parts = { strsplit("^", msg) }
    local k = parts[1]
    if k == "DH" then
        if T.watch and talk:IsShown() then
            local picked = parts[3] == "1"
            T.Mark(tonumber(parts[2]) or 0, picked)
            if picked then
                if not Sfx("talk_pick") then PlaySound("igMainMenuOptionCheckBoxOn") end
                T.Hold()
            end
        end
        return
    end
    if k == "DS" then
        T.Mark(0)
        T.speaker = parts[2] or ""
        talkName:SetText((parts[2] or "") .. (T.watch and ("  |cff9a8a70(" .. T.watch .. " is talking)|r") or ""))
        if not talk:IsShown() then T.patience = nil talkPatience:Hide() end
        T.text, T.options = "", {}
    elseif k == "DT" then
        T.text = T.text .. msg:sub(4)
    elseif k == "DO" then
        local text = table.concat(parts, "^", 9)
        tinsert(T.options, { idx = tonumber(parts[2]), req = parts[3] or "", skill = parts[4] or "", dc = tonumber(parts[5]) or 0,
            bonus = tonumber(parts[6]) or 0, attack = parts[7] == "1", adv = parts[8] == "1", text = text })
    elseif k == "DP" then
        -- the talker's patience: pips beside the name, a red flash when it drops
        local cur, max = tonumber(parts[2]) or 0, tonumber(parts[3]) or 0
        local pips = ""
        for i = 1, max do pips = pips .. (i <= cur and "|TInterface\\COMMON\\Indicator-Yellow:14|t" or "|TInterface\\COMMON\\Indicator-Gray:14|t") end
        talkPatience:SetText("|cff9a8a70Patience|r " .. pips)
        if T.patience and cur < T.patience then
            talkPatience.flash = GetTime()
            local who = T.speaker
            T.pissed = true          -- this line gets the annoyed bark instead of the usual one
            After(0.25, function() if not Bark(who, "pissed", 0.3) then Sfx("patience_drop") end end)
        end
        T.patience = cur
        talkPatience:Show()
    elseif k == "DE" then
        T.text = T.text:gsub(" / ", "\n\n")         -- " / " separates beats in the writing
        local first = not talk:IsShown()
        RenderTalk()
        T.result = nil
        -- this line taught you something (DK): the secret jingle as it starts typing
        if T.clue then
            T.clue = nil
            After(math.max(0, R.start - GetTime()) + 0.15, function() Sfx("clue", 1) end)
        end
        -- the speaker grunts as their line starts typing: always when the voice changes, now and then otherwise.
        -- Narration speaks with the encounter's name, which the map pins told us (S.encounterNames).
        local who = T.speaker
        if who and who ~= "" and not S.encounterNames[who] then
            if not T.pissed and (first or who ~= T.lastSpeaker or math.random() < 0.35) then
                After(math.max(0, R.start - GetTime()), function() Bark(who, "what") end)
            end
            T.lastSpeaker = who
            S.lastTalker = who
        end
        T.pissed = nil
    elseif k == "DR" then
        local skill, d20, bonus, dc, ok = parts[2], tonumber(parts[3]), tonumber(parts[4]), tonumber(parts[5]), parts[6] == "1"
        T.result = string.format("%s: d20 |cffffffff%d|r %s%d = |cffffffff%d|r vs DC %d  %s", skill, d20, bonus >= 0 and "+" or "-",
            math.abs(bonus), d20 + bonus, dc, ok and "|cff40ff40SUCCESS|r" or "|cffff4040FAILURE|r")
        if d20 == 20 then T.result = T.result .. " |cffffd100(natural 20)|r" elseif d20 == 1 then T.result = T.result .. " |cffff4040(natural 1)|r" end
        PlayDice(skill, d20, bonus, dc, ok)
    elseif k == "DK" then
        T.clue = true                                -- a clue learned on the line that's coming (DE plays it)
    elseif k == "DC" then
        T.watch = nil
        StartCine()
    elseif k == "DW" then
        T.watch = parts[2] or "someone"              -- an onlooker's panel: read-only, no letterbox (you can still move)
    elseif k == "DCX" then
        EndCine()
    elseif k == "DX" then
        T.watch = nil
        T.serverClosed = true
        talk:Hide()
        T.result = nil
        T.lastSpeaker = nil
        S.talkEnded = GetTime()
    end
end

-- a pick holds the panel 1.2 s (strobing, T.Mark) before whatever the server sends next plays, in order
function T.Hold()
    T.holdUntil, T.held = GetTime() + 1.2, {}
    After(1.2, function()
        local q = T.held or {}
        T.holdUntil, T.held = nil, nil
        T.Mark(0)
        for _, m in ipairs(q) do OnTalkMessage(m) end
    end)
end

---------------------------------------------------------------------------- map pins (world map + minimap)
-- MC = clear, M^id^x^y^cleared^kind^map^name (kind 0 fight, 1 talk, 2 boss), ME = done
local markers, building = {}, nil
local PIN_TEX = {
    [0] = "Interface\\TargetingFrame\\UI-RaidTargetingIcon_7",
    [1] = "Interface\\GossipFrame\\GossipGossipIcon",
    [2] = "Interface\\TargetingFrame\\UI-RaidTargetingIcon_8",
}
local KIND_TEXT = { [0] = "Fight", [1] = "Conversation", [2] = "Boss fight" }

local function PinTooltip(self)
    local m = self.marker
    if not m then return end
    GameTooltip:SetOwner(self, "ANCHOR_RIGHT")
    GameTooltip:AddLine(m.name, GOLD[1], GOLD[2], GOLD[3])
    if m.cleared then
        GameTooltip:AddLine("Cleared", 0.4, 1, 0.4)
    else
        GameTooltip:AddLine(KIND_TEXT[m.kind] or "Encounter", 1, 1, 1)
    end
    GameTooltip:Show()
end

local function MakePin(parent, size)
    local f = CreateFrame("Frame", nil, parent)
    f:SetWidth(size)
    f:SetHeight(size)
    f.tex = f:CreateTexture(nil, "OVERLAY")
    f.tex:SetAllPoints()
    f:EnableMouse(true)
    f:SetScript("OnEnter", PinTooltip)
    f:SetScript("OnLeave", function() GameTooltip:Hide() end)
    return f
end

local function StylePin(f, m)
    f.marker = m
    if m.cleared then
        f.tex:SetTexture("Interface\\RaidFrame\\ReadyCheck-Ready")
        f:SetAlpha(0.7)
    else
        f.tex:SetTexture(PIN_TEX[m.kind] or PIN_TEX[0])
        f:SetAlpha(1)
    end
end

-- world coordinates -> 0..1 on a map; nil when that map does not show them
local function ToMap(b, x, y)
    local nx = (b[2] - y) / (b[2] - b[3])
    local ny = (b[4] - x) / (b[4] - b[5])
    if nx < 0 or nx > 1 or ny < 0 or ny > 1 then return nil end
    return nx, ny
end

local worldPins = {}
local function UpdateWorldPins()
    for _, f in ipairs(worldPins) do f:Hide() end
    if not WorldMapFrame:IsShown() or not WorldMapButton then return end
    local b = DnDMaps and DnDMaps[GetMapInfo() or ""]
    if not b then return end
    local w, h = WorldMapButton:GetWidth(), WorldMapButton:GetHeight()
    local n = 0
    for _, m in ipairs(markers) do
        if m.map == b[1] then
            local nx, ny = ToMap(b, m.x, m.y)
            if nx then
                n = n + 1
                local f = worldPins[n] or MakePin(WorldMapButton, 22)
                worldPins[n] = f
                f:SetFrameLevel(WorldMapButton:GetFrameLevel() + 5)
                StylePin(f, m)
                f:ClearAllPoints()
                f:SetPoint("CENTER", WorldMapButton, "TOPLEFT", nx * w, -ny * h)
                f:Show()
            end
        end
    end
end

local MINIMAP_SIZE = { [0] = 466.6667, 400, 333.3333, 266.6667, 200, 133.3333 }  -- outdoor diameter in yards per zoom
-- indoors (caves, buildings) the minimap draws closer: the same zoom covers less ground. The client says which only
-- through its two zoom CVars (Astrolabe's test); the answer is kept a second, since the test may nudge the zoom
MINIMAP_SIZE.indoor = { [0] = 300, 240, 180, 120, 80, 50 }
function MINIMAP_SIZE.Diameter()
    local S, zoom = MINIMAP_SIZE, Minimap:GetZoom()
    if not S.checked or GetTime() - S.checked > 1 then
        S.checked = GetTime()
        if GetCVar("minimapZoom") == GetCVar("minimapInsideZoom") then
            Minimap:SetZoom(zoom < 2 and zoom + 1 or zoom - 1)
        end
        S.inside = tonumber(GetCVar("minimapZoom")) ~= Minimap:GetZoom()
        Minimap:SetZoom(zoom)
    end
    return (S.inside and S.indoor[zoom] or S[zoom]) or S[0]
end
local miniPins = {}
local lastZoneFix = 0
local function PlayerWorldPos()
    local px, py = GetPlayerMapPosition("player")
    if (not px or (px == 0 and py == 0)) and not WorldMapFrame:IsShown() and GetTime() - lastZoneFix > 2 then
        lastZoneFix = GetTime()
        SetMapToCurrentZone()
        px, py = GetPlayerMapPosition("player")
    end
    if not px or (px == 0 and py == 0) then return nil end
    local b = DnDMaps and DnDMaps[GetMapInfo() or ""]
    if not b then return nil end
    return b[4] - py * (b[4] - b[5]), b[2] - px * (b[2] - b[3]), b[1]
end

local function UpdateMiniPins()
    local wx, wy, mapId = PlayerWorldPos()
    local n = 0
    if wx then
        local radiusYd = MINIMAP_SIZE.Diameter() / 2
        local radiusPx = Minimap:GetWidth() / 2
        local scale = radiusPx / radiusYd
        local rotate = GetCVar("rotateMinimap") == "1"
        local f0 = rotate and GetPlayerFacing() or 0
        local cf, sf = math.cos(f0), math.sin(f0)
        for _, m in ipairs(markers) do
            if m.map == mapId then
                -- north-up minimap: right = west is negative, up = north
                local rx, ry = -(m.y - wy), (m.x - wx)
                if rotate then rx, ry = rx * cf + ry * sf, -rx * sf + ry * cf end
                local px, py = rx * scale, ry * scale
                local d = math.sqrt(px * px + py * py)
                local edge = d > radiusPx - 7
                if edge then px, py = px / d * (radiusPx - 7), py / d * (radiusPx - 7) end
                n = n + 1
                local f = miniPins[n] or MakePin(Minimap, 14)
                miniPins[n] = f
                StylePin(f, m)
                if edge then f:SetAlpha(m.cleared and 0.35 or 0.6) end
                f:ClearAllPoints()
                f:SetPoint("CENTER", Minimap, "CENTER", px, py)
                f:Show()
            end
        end
    end
    for i = n + 1, #miniPins do miniPins[i]:Hide() end
end

local function OnMarkerMessage(msg)
    if msg == "MC" then
        building = {}
    elseif msg == "ME" then
        markers = building or {}
        building = nil
        for _, m in ipairs(markers) do S.encounterNames[m.name] = true end
        UpdateWorldPins()
    else
        local _, id, x, y, cleared, kind, map = strsplit("^", msg)
        local name = table.concat({ strsplit("^", msg) }, "^", 8)
        building = building or {}
        tinsert(building, { id = tonumber(id), x = tonumber(x), y = tonumber(y), cleared = cleared == "1", kind = tonumber(kind) or 0,
            map = tonumber(map) or 0, name = name })
    end
end

WorldMapFrame:HookScript("OnShow", function() local ok, err = pcall(UpdateWorldPins) if not ok then ReportError(err, "worldmap") end end)
local pinFrame = CreateFrame("Frame")
pinFrame:RegisterEvent("WORLD_MAP_UPDATE")
pinFrame:SetScript("OnEvent", function() local ok, err = pcall(UpdateWorldPins) if not ok then ReportError(err, "worldmap") end end)
local pinAcc = 0
pinFrame:SetScript("OnUpdate", function(self, elapsed)
    pinAcc = pinAcc + elapsed
    if pinAcc < 0.1 then return end
    pinAcc = 0
    if #markers == 0 and #miniPins == 0 then return end
    local ok, err = pcall(UpdateMiniPins)
    if not ok then ReportError(err, "minimap") end
end)

-- a new turn order came in (old = the previous one by guid): war cries, enemy turns, kills
local function CombatSounds(old)
    local curC, firstFoe
    if DnD_AskInstrument then                -- (whoever fights beside you: what they play, if not known yet)
        for _, c in ipairs(S.order) do if c.player and not c.me and c.name then DnD_AskInstrument(c.name) end end
    end
    for _, c in ipairs(S.order) do
        if c.cur then curC = c end
        if not c.player and c.alive and not firstFoe then firstFoe = c end
        local o = c.guid and old[c.guid]
        if o and o.alive and not c.alive and not c.player then
            After(0.35, function() Sfx("enemy_down", 0.4) end)
            -- it fell on your turn: your instrument's sting (DnDInstruments.lua)
            -- it fell on a player's turn (the one who had it before this update, or has it now): their instrument's
            -- sting, on every client in the fight (DnDInstruments.lua shares who plays what)
            if DnD_KillSting then
                local killer
                for _, m in ipairs(S.order) do
                    if m.guid and old[m.guid] and old[m.guid].cur then killer = m end
                end
                if not killer then for _, m in ipairs(S.order) do if m.cur then killer = m end end end
                if killer and killer.player then
                    local who = killer.me and UnitName("player") or killer.name
                    After(0.6, function() DnD_KillSting(who) end)
                end
            end
            After(0.85, function() Sfx("loot", 0.4) end)              -- a rupee for your trouble
        end
        if o and not o.prone and c.prone and c.alive then Sfx("knocked_prone", 0.3) end
    end
    if S.warcryPending then
        -- the fight just started: whoever you were talking to (or the first enemy in line) yells
        S.warcryPending = nil
        local who = (S.talkEnded and GetTime() - S.talkEnded < 6 and S.lastTalker) or (firstFoe and firstFoe.name)
        After(1.4, function() Bark(who, "attack") end)
        S.curGuid = curC and curC.guid
        return
    end
    if curC and curC.guid ~= S.curGuid then
        S.curGuid = curC.guid
        if not curC.player then Sfx("enemy_turn", 0.5) end
    end
end

local function OnMessage(msg)
    local kind = msg:sub(1, 1)
    -- a trial's ladder (DnDTrials.lua): TT^<id>^<nonce>^... - a treat card's text is TT^<prose> too (handled further
    -- down), so only the numeric id and nonce tell them apart
    if msg == "UB" or msg:sub(1, 3) == "UT^" or msg:match("^TT%^%d+%^%d+%^") or msg == "TTX" then
        if DnD_Trial then DnD_Trial(msg) end
        return
    end
    if msg == "SG" or msg:sub(1, 3) == "SG^" then
        if DnD_MagicGear then DnD_MagicGear(msg) end      -- the magic worn (DnDEffects.lua)
        if msg ~= "SG" then RenderSheet() end
        return
    end
    if msg == "UC" or msg:sub(1, 3) == "UC^" then
        if DnD_Upcast then DnD_Upcast(msg) RefreshButtons() end   -- a higher slot picked / used (DnDUpcast.lua)
        return
    end
    if msg == "TO" then
        if DnD_OpenThrow then DnD_OpenThrow() end           -- Throw with nothing throwable in hand: the bar instead
        return
    end
    if msg:sub(1, 3) == "KI^" then
        if DnD_Cinema then DnD_Cinema(msg) end              -- a cinematic (DnDCinema.lua)
        return
    end
    if msg == "TL" or msg:sub(1, 3) == "TL^" or msg:sub(1, 4) == "TL+^" then
        if DnD_ThrowList then DnD_ThrowList(msg) end      -- what you could throw (DnDThrow.lua)
        return
    end
    if msg:sub(1, 3) == "RV^" then
        if DnD_Review then DnD_Review(msg) end            -- the host's placement review (DnDReview.lua)
        return
    end
    if msg == "IE" or msg:sub(1, 3) == "IH^" or msg:sub(1, 3) == "IL^" then
        if DnD_Inspect then DnD_Inspect(msg) end           -- what you can tell about your target (DnDInspect.lua)
        return
    end
    if msg:sub(1, 2) == "W^" then
        if DnD_Weather then DnD_Weather(msg:sub(3)) end   -- the zone's weather (DnDEffects.lua)
        RenderSheet()
        return
    end
    if msg:sub(1, 3) == "SX^" or msg:sub(1, 3) == "SD^" then
        if DnD_SetDetails then DnD_SetDetails(msg) end   -- the sheet's skills and details (DnDSaves.lua)
        RenderSheet()
        return
    end
    if msg:sub(1, 3) == "SV^" then
        if DnD_SetSaves then DnD_SetSaves(msg) end   -- saving throws (DnDSaves.lua), sent after each sheet
        RenderSheet()
        if PaperDollFrame and PaperDollFrame:IsVisible() then ApplyCharacterPanel() end
        return
    end
    if msg:sub(1, 3) == "RZ^" then
        S.resolvedBy = msg:sub(4)            -- who settled the talk (their instrument plays with the RESOLVED banner)
        -- (not grouped with them, their instrument may not be known yet: ask, so the next one plays it - this one
        -- falls back to the fanfare)
        if DnD_AskInstrument then DnD_AskInstrument(S.resolvedBy) end
        return
    end
    if msg:sub(1, 3) == "CL^" or msg:sub(1, 3) == "CF^" or msg:sub(1, 3) == "CN^" or msg == "CE" then
        if DnD_Classes then DnD_Classes(msg) end           -- the class split, the Classes window (DnDClasses.lua)
        return
    end
    -- levelling (before "L", the log): LU = the level-up popup, LP = a choice still to make
    if msg:sub(1, 3) == "LU^" then
        local _, lvl, hp, maxhp, slots, spells, features, cls = strsplit("^", msg)
        DnD_LevelUp(tonumber(lvl) or 0, tonumber(hp) or 0, tonumber(maxhp) or 0, slots or "", spells or "", features or "", cls)
        return
    elseif msg:sub(1, 3) == "LP^" then
        DnD_PendingChoice(msg:sub(4))
        return
    end
    -- treats (before "T", the threat list): TR = a passive check noticed something, TC = a find picked up
    if msg:sub(1, 3) == "TR^" then
        local _, skill, d20, bonus, dc, ok = strsplit("^", msg)
        DnD_Discover(skill or "Perception", tonumber(d20) or 0, tonumber(bonus) or 0, tonumber(dc) or 0, ok ~= "0")
        return
    elseif msg == "TC" then
        Sfx("loot", 0.3)
        return
    elseif msg:sub(1, 3) == "TD^" then
        -- a treat's skill roll: just the big d20 (not DR - that one also becomes the conversation's result line)
        local _, skill, d20, bonus, dc, ok = strsplit("^", msg)
        PlayDice(skill or "", tonumber(d20) or 0, tonumber(bonus) or 0, tonumber(dc) or 0, ok == "1")
        DnD_LastTreatDice = GetTime()                -- a minigame that follows waits for the die to land
        return
    elseif msg:sub(1, 3) == "GO^" or msg:sub(1, 3) == "GS^" or msg:sub(1, 3) == "GV^" or msg == "GX" then
        if DnD_Tavern then DnD_Tavern(msg) end          -- the tavern table (DnDTavern.lua)
        return
    elseif msg:sub(1, 3) == "TG^" then
        -- a treat's minigame (DnDGames.lua): TG^id^game^level^nonce^item
        local _, id, game, level, nonce, item = strsplit("^", msg)
        if DnD_TreatGame then
            DnD_TreatGame(tonumber(id) or 0, game or "", tonumber(level) or 0, tonumber(nonce) or 0, tonumber(item) or 0)
        end
        return
    elseif msg == "TB" then
        DnD_TreatCardBegin()
        return
    elseif msg == "YO" or msg == "YD" or msg == "YK" or msg:sub(1, 3) == "YC^" or msg:sub(1, 3) == "YF^" or msg:sub(1, 3) == "YL^" or msg:sub(1, 3) == "YT^"
        or msg:sub(1, 3) == "YE^" or msg:sub(1, 3) == "Y+^" or msg:sub(1, 3) == "YN^" or msg:sub(1, 3) == "YM^" then
        if DnD_Journal then DnD_Journal(msg) end        -- the Journal (DnDJournal.lua)
        return
    elseif msg == "JO" or msg == "JD" or msg == "JX" or msg:sub(1, 3) == "JE^" or msg:sub(1, 3) == "JS^" or msg:sub(1, 3) == "JV^" then
        if DnD_Jig then DnD_Jig(msg) end                -- the spell jig's panel (DnDJig.lua)
        return
    elseif msg:sub(1, 3) == "TT^" then
        DnD_TreatCardText(msg:sub(4))
        return
    elseif msg:sub(1, 3) == "TE^" then
        local _, k, ttl, rew = strsplit("^", msg)
        DnD_TreatCardEnd(k or "found", ttl or "", rew or "")
        return
    end
    if msg:sub(1, 3) == "CN^" then
        S.concName = msg:sub(4)                      -- what you're concentrating on ("" = nothing)
        RenderHud()
        return
    elseif msg:sub(1, 3) == "CB^" then
        -- your concentration broke: a toast, a line in the log, a sound
        local _, spell, why = strsplit("^", msg)
        UIErrorsFrame:AddMessage("Concentration broken: " .. (spell or "") .. (why or ""), 0.75, 0.55, 1, 1, 4)
        AddLog("|cffb48cffYour concentration breaks: " .. (spell or "") .. " ends" .. (why or "") .. ".|r")
        PlaySound("igQuestFailed")
        S.concName = nil
        RenderHud()
        return
    end
    if msg == "OC" then
        S.building = {}
    elseif msg:sub(1, 2) == "OE" then
        local _, round, cur, title = strsplit("^", msg)
        S.round, S.cur, S.title = tonumber(round), tonumber(cur), title
        local old = {}
        for _, c in ipairs(S.order or {}) do if c.guid then old[c.guid] = c end end
        S.order = S.building or {}
        S.building = nil
        -- someone who left (fled, logged out) keeps their place in the server's numbering but isn't sent: a stand-in
        -- keeps the list whole, or everything after the gap would vanish (ipairs stops at the first hole)
        local top = 0
        for i in pairs(S.order) do if i > top then top = i end end
        for i = 1, top do if not S.order[i] then S.order[i] = { idx = i, gone = true } end end
        CombatSounds(old)
        RenderOrder()
        RenderHud()
    elseif kind == "O" then
        local _, i, name, hp, max, isPlayer, alive, init, isCur, isMe, prone, guid, ckind, conc, down, conds = strsplit("^", msg)
        S.building = S.building or {}
        S.building[tonumber(i) + 1] = { idx = tonumber(i) + 1, name = name, hp = tonumber(hp), max = tonumber(max), player = isPlayer == "1",
            alive = alive == "1", init = init, cur = isCur == "1", me = isMe == "1", prone = prone == "1",
            guid = guid, kind = tonumber(ckind), conc = conc == "1", down = down, conds = conds or "" }
    elseif kind == "P" then
        local parts = { strsplit("^", msg) }
        S.pos = {}
        for i = 2, #parts do
            local x, y, r = strsplit(",", parts[i])
            if x and y then S.pos[i - 1] = { tonumber(x), tonumber(y), tonumber(r) or 0.5 } end
        end
    elseif msg:sub(1, 3) == "L+^" then
        AddLog(msg:sub(4), nil, true)                -- the rest of a long line
    elseif msg:sub(1, 3) == "LF^" then
        AddLog(msg:sub(4), "find")                   -- what a treat taught you (the Finds tab keeps it)
    elseif msg:sub(1, 4) == "LF+^" then
        AddLog(msg:sub(5), "find", true)
    elseif kind == "L" then
        AddLog(msg:sub(3))
    elseif kind == "X" then
        UIErrorsFrame:AddMessage(msg:sub(3), 1, 0.2, 0.2, 1, 3)
        AddLog("|cffff4040" .. msg:sub(3) .. "|r")
    elseif kind == "V" then
        local text = msg:sub(3)
        if banner:IsShown() and text:find("cleared$") then
            bannerNext = text            -- after the VICTORY banner
            return
        end
        Banner(text)
        if text == "VICTORY" then Sound("victory")
        elseif text == "RESOLVED" then
            Sound("resolved")
            local who = S.lastTalker
            After(0.4, function() Bark(who, "yes") end)
        elseif text == "DEFEAT" then Sound("defeat")
        elseif text == "YOUR TURN" then Sound("turn")
        elseif text:find("^COMBAT") then
            Sound("combat")
            S.warcryPending = true
        end
    elseif kind == "Z" then
        S.threat = {}
        threatBox:Hide()
        S.inCombat, S.myTurn = false, false
        S.curGuid, S.warcryPending = nil, nil
        S.order, S.pos = {}, {}
        order:Hide()
        hud:Hide()
        map:Hide()
        RefreshButtons()
    elseif kind == "E" then
        local _, inCombat, myTurn, a, b, r, moved, max, darts, sphere, volley = strsplit("^", msg)
        S.darts = tonumber(darts) or 0           -- Magic Missile darts / Scorching Ray rays still to send this turn (each recast free)
        S.dartSpell = (tonumber(volley) or 0) > 0 and GetSpellInfo(tonumber(volley)) or nil
        if DnD_OnVolley then DnD_OnVolley(S.darts, S.dartSpell, inCombat == "1" and myTurn == "1") end
        S.sphereTurn = sphere == "1"             -- your Flaming Sphere's turn: moved/max are its roll, only it can act
        S.inCombat = inCombat == "1"
        S.myTurn, S.action, S.bonus, S.reaction = myTurn == "1", a == "1", b == "1", r == "1"
        S.moved, S.moveMax = tonumber(moved) or 0, tonumber(max) or 0
        RenderHud()
        RefreshButtons()
    elseif kind == "D" then
        OnTalkMessage(msg)
    elseif kind == "M" then
        OnMarkerMessage(msg)
    elseif kind == "C" then
        if msg == "C^open" then DnD_OpenCreate() elseif msg == "C^done" then DnDCreate:Hide() end
    elseif kind == "K" then
        local _, bg, created, list = strsplit("^", msg)
        S.build = msg:match("^K%^[^%^]*%^[^%^]*%^[^%^]*%^(.*)$")
        S.background, S.created, S.skills = bg, created == "1", {}
        for name in string.gmatch(list or "", "[^,]+") do S.skills[name] = true end
        DnD_BuildData = { background = bg, created = S.created, skills = S.skills, build = S.build }
        RenderSheet()
    elseif kind == "R" then
        OnRollMessage(msg)
    elseif kind == "T" then
        local was = S.threat and next(S.threat)
        S.threat = {}
        local list = msg:sub(3)
        for idx in string.gmatch(list, "%d+") do S.threat[tonumber(idx) + 1] = true end
        for _, sl in pairs(slotByGuid) do
            if sl.data then Shown(sl.threat, S.threat[sl.data.idx]) end
        end
        RenderThreat()
        if next(S.threat) and not was and S.myTurn and not Sfx("threatened", 1) then PlaySound("igQuestLogAbandonQuest") end
    elseif kind == "Q" then
        RenderQuest({ strsplit("^", msg) })
    elseif kind == "S" then
        S.sheet = ParseSheet({ strsplit("^", msg) })
        DnD_SheetData = S.sheet
        if DnD_OnSheet then DnD_OnSheet() end
        RenderSheet()
        RenderStrip()
        RefreshButtons()
        if PaperDollFrame and PaperDollFrame:IsVisible() then ApplyCharacterPanel() end
    end
end

---------------------------------------------------------------------------- events
DnD:RegisterEvent("CHAT_MSG_ADDON")
DnD:RegisterEvent("PLAYER_ENTERING_WORLD")
DnD:RegisterEvent("ADDON_LOADED")
DnD:RegisterEvent("PLAYER_TARGET_CHANGED")
DnD:RegisterEvent("UPDATE_MOUSEOVER_UNIT")
DnD:RegisterEvent("PLAYER_REGEN_ENABLED")
DnD:RegisterEvent("INSTANCE_ENCOUNTER_ENGAGE_UNIT")
DnD:SetScript("OnEvent", function(self, event, prefix, msg)
    if event == "CHAT_MSG_ADDON" then
        if prefix == PREFIX_IN then
            local ok, err = pcall(OnMessage, msg)
            if not ok then ReportError(err, msg) end
        end
    elseif event == "ADDON_LOADED" and prefix == ADDON then
        RestorePos(log, { "BOTTOMRIGHT", UIParent, "BOTTOMRIGHT", -20, 140 })
        RestorePos(hud, { "BOTTOM", UIParent, "BOTTOM", 0, 160 })
        RestorePos(sheet, { "LEFT", UIParent, "LEFT", 40, 60 })
        RestorePos(map, { "RIGHT", UIParent, "RIGHT", -20, 110 })
        RestorePos(quest, { "TOPRIGHT", UIParent, "TOPRIGHT", -20, -210 })
        RestorePos(talk, { "BOTTOM", UIParent, "BOTTOM", 0, 210 })
        RestorePos(feed, { "TOPLEFT", UIParent, "TOPLEFT", 20, -150 })
        DnDMinimapPlace()
        DnDSoundButtonPlace()
        DnDLogButtonPlace()
        RestorePos(DnDSound, { "TOPRIGHT", Minimap, "BOTTOMLEFT", 0, -10 })
        if DnDSaved.camSaved then                -- a scene was cut off by a reload: give the camera back
            for k, v in pairs(DnDSaved.camSaved) do SetCVar(k, v) end
            DnDSaved.camSaved = nil
        end
        log:Show()
    elseif event == "PLAYER_ENTERING_WORLD" then
        StripWowUi()
        Send("hello")
    elseif event == "PLAYER_TARGET_CHANGED" or event == "UPDATE_MOUSEOVER_UNIT" then
        TryPortraits()
        if event == "PLAYER_TARGET_CHANGED" and S.inCombat then RenderOrder() end   -- (the target's portrait is marked)
    elseif event == "INSTANCE_ENCOUNTER_ENGAGE_UNIT" then
        if order:IsShown() then RenderOrder() end
    elseif event == "PLAYER_REGEN_ENABLED" then
        if secureDirty then RenderOrder() end
    end
end)

local acc = 0
DnD:SetScript("OnUpdate", function(self, elapsed)
    if banner:IsShown() then
        local left = bannerUntil - GetTime()
        if left <= 0 then
            banner:Hide()
            if bannerNext then
                Banner(bannerNext)
                bannerNext = nil
                Sound("cleared")
            end
        elseif left < 0.6 then banner:SetAlpha(left / 0.6) end
    end
    acc = acc + elapsed
    if acc < 0.05 then return end
    acc = 0
    S.hoverRange = HoveredSpellRange()
    if threatBox:IsShown() then
        threatBox:SetAlpha(S.myTurn and (0.7 + 0.3 * math.sin(GetTime() * 6)) or 0.6)
    end
    if order:IsShown() then
        local a = 0.55 + 0.45 * math.sin(GetTime() * 5)
        local mg = UnitGUID("mouseover")
        mg = mg and mg:upper()
        for g, sl in pairs(slotByGuid) do
            if sl.glow:IsShown() then sl.glow:SetAlpha(a) end
            if sl.hover then Shown(sl.hover, mg ~= nil and g:upper() == mg) end
        end
    end
    if S.inCombat then
        local ok, err = pcall(UpdateMap)
        if not ok then ReportError(err, "map") end
        if S.myTurn then
            glow:SetVertexColor(1, 0.8, 0.2, 0.25 + 0.2 * math.sin(GetTime() * 4))
        else
            glow:SetVertexColor(1, 0.8, 0.2, 0)
        end
    end
end)

---------------------------------------------------------------------------- bindings and slash commands
BINDING_HEADER_DND = "D&D"
BINDING_NAME_DND_ENDTURN = "End Turn"
BINDING_NAME_DND_SHEET = "Character Sheet"
function DnD_EndTurn() Send("endturn") end
function DnD_ToggleSheet()
    Send("sheet")
    if DnD_OpenSheetTab then DnD_OpenSheetTab() elseif sheet:IsShown() then sheet:Hide() else sheet:Show() end
end

-- (not "DND": that key is WoW's own Do Not Disturb - the chat box sets you Busy for anything registered under it, and
-- /dnd itself belongs to it)
SLASH_BGTHREE1 = "/bg3"
SLASH_BGTHREE2 = "/d20"
SlashCmdList["BGTHREE"] = function(arg)
    arg = (arg or ""):lower()
    if arg == "log" then
        if log:IsShown() then log:Hide() else log:Show() end
    elseif arg == "end" or arg == "endturn" then
        Send("endturn")
    elseif arg == "instrument" then
        if DnD_InstrumentPicker then DnD_InstrumentPicker() end
    elseif arg == "map" then
        if map:IsShown() then map:Hide() else map:Show() end
    elseif arg == "portraits" then
        -- what each turn-bar portrait's click-to-target button holds (and, from now on, what each click did)
        DnD_PortraitDebug = not DnD_PortraitDebug
        AddLog("Portrait click reports " .. (DnD_PortraitDebug and "|cff60ff60on|r" or "|cffff6060off|r") ..
            string.format(" - combat lockdown: %s", tostring(InCombatLockdown())))
        for g, sl in pairs(slotByGuid) do
            local c = sl.click
            local focus = GetMouseFocus()
            DEFAULT_CHAT_FRAME:AddMessage(string.format("|cffffd100[portrait]|r %s: shown %s visible %s mouse %s type %s unit %s macro %q w %d h %d",
                sl.data and sl.data.name or g, tostring(c:IsShown()), tostring(c:IsVisible()), tostring(c:IsMouseEnabled()),
                tostring(c:GetAttribute("type")), tostring(c:GetAttribute("unit")), tostring(c:GetAttribute("macrotext")),
                math.floor(c:GetWidth()), math.floor(c:GetHeight())))
        end
    elseif arg == "create" then
        DnD_OpenCreate()
    elseif arg == "hp" then
        -- what this client shows for hit points, from every source, here and to the server's log beside its own numbers
        -- (a report for when someone's HP looks wrong on one screen and not another)
        local parts = {}
        local function add(who, unit)
            if UnitExists(unit) then
                table.insert(parts, string.format("%s wow %d/%d", who, UnitHealth(unit), UnitHealthMax(unit)))
            end
        end
        add(UnitName("player") or "me", "player")
        for i = 1, 4 do add(UnitName("party" .. i) or ("party" .. i), "party" .. i) end
        if S.sheet then table.insert(parts, string.format("sheet %s/%s+%s", tostring(S.sheet.hp), tostring(S.sheet.maxhp),
            tostring(S.sheet.temp or 0))) end
        for _, c in ipairs(S.order or {}) do
            if c and c.player then table.insert(parts, string.format("bar %s %s/%s", tostring(c.name), tostring(c.hp), tostring(c.max))) end
        end
        local line = table.concat(parts, "; ")
        DEFAULT_CHAT_FRAME:AddMessage("|cffffd100[D&D HP]|r " .. line)
        Send("hpreport^" .. line:sub(1, 230))
    elseif arg == "throw" then
        if DnD_ToggleThrow then DnD_ToggleThrow() end
    elseif arg:sub(1, 6) == "review" then
        if DnD_ReviewSlash then DnD_ReviewSlash(arg) end
    elseif arg == "inspect" then
        if DnD_InspectTarget then DnD_InspectTarget() end
    elseif arg == "sound" or arg == "sounds" then
        DnD_ToggleSoundMenu()
    elseif arg == "mute" then
        DnDSaved.mute = not DnDSaved.mute
        DnDSoundButtonPlace()
        AddLog("D&D sounds " .. (DnDSaved.mute and "|cffff6060off|r" or "|cff60ff60on|r"))
    elseif arg == "rolls" then
        DnDSaved.rollsFolded = not DnDSaved.rollsFolded
        LayoutFeed()
    elseif arg == "reset" then
        DnDSaved = {}
        RestorePos(log, { "BOTTOMRIGHT", UIParent, "BOTTOMRIGHT", -20, 140 })
        RestorePos(hud, { "BOTTOM", UIParent, "BOTTOM", 0, 160 })
        RestorePos(sheet, { "LEFT", UIParent, "LEFT", 40, 60 })
        RestorePos(map, { "RIGHT", UIParent, "RIGHT", -20, 110 })
        RestorePos(quest, { "TOPRIGHT", UIParent, "TOPRIGHT", -20, -210 })
        RestorePos(talk, { "BOTTOM", UIParent, "BOTTOM", 0, 210 })
        RestorePos(feed, { "TOPLEFT", UIParent, "TOPLEFT", 20, -150 })
    elseif arg == "help" then
        AddLog("/bg3  sheet  |  /bg3 inspect (your target)  |  /bg3 log  |  /bg3 map  |  /bg3 rolls (fold the roll feed)  |  /bg3 sound (sound menu)  |  /bg3 mute  |  /bg3 create  |  /bg3 portraits  |  /bg3 reset (window positions)  |  /endturn")
        AddLog("Drag the log and tactical map anywhere; Alt-drag the action HUD.")
    else
        DnD_ToggleSheet()
    end
end
SLASH_DNDEND1 = "/endturn"
SlashCmdList["DNDEND"] = function() Send("endturn") end

-- class actions with no sound of their own (generic self-cast clones) get one from the bank when they go off
do
    local SPELL_SOUNDS = {
        ["Rage"] = "spell_power", ["Reckless Attack"] = "spell_power", ["Action Surge"] = "spell_power",
        ["Patient Defense"] = "spell_guard", ["Second Wind"] = "spell_heal", ["Wholeness of Body"] = "spell_heal",
        ["Quickened Spell"] = "spell_charge", ["Twinned Spell"] = "spell_charge", ["Heightened Spell"] = "spell_charge",
        ["Empowered Spell"] = "spell_charge", ["Font of Magic: Create Slot"] = "spell_charge",
        ["Font of Magic: Gather Points"] = "spell_charge", ["Cloak of Shadows"] = "spell_poof", ["Shadow Step"] = "spell_poof",
        ["Step of the Wind"] = "spell_wind", ["Cunning Action: Dash"] = "act_dash", ["Tides of Chaos"] = "spell_dark",
        ["Dash"] = "act_dash", ["Disengage"] = "act_disengage", ["Cunning Action: Disengage"] = "act_disengage",
        ["Jump"] = "act_jump", ["Shove"] = "act_shove", ["Help"] = "act_help", ["Hide"] = "act_hide",
        ["Cunning Action: Hide"] = "act_hide", ["Throw"] = "act_throw", ["Short Rest"] = "act_rest",
        ["End Turn"] = "act_end_turn",
        ["Dark One's Own Luck"] = "spell_dark", ["Bend Luck"] = "spell_luck",
    }
    local f = CreateFrame("Frame")
    f:RegisterEvent("UNIT_SPELLCAST_SUCCEEDED")
    f:SetScript("OnEvent", function(_, _, unit, name)
        if unit == "player" and name and SPELL_SOUNDS[name] then Sfx(SPELL_SOUNDS[name], 0.3) end
    end)
end

-- for DnDGames.lua (its own file: this chunk is at Lua's 200-local limit)
DnD_API = { Sfx = function(cue) return Sfx(cue, 0.04) end, SfxAny = function(cue, gap, force) return Sfx(cue, gap, force) end,
    Banner = function(text) Banner(text) end,
    Muted = function() return DnDSaved and (DnDSaved.mute or (DnDSaved.sfxOff and DnDSaved.sfxOff.games)) end }
