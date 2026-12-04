-- The character-creation screen's D&D card, on our own client build only (benilla-bg3 runs every .lua in the
-- install's Interface\BG3Glue\ after the stock glue screens; Wow.exe never reads that folder). Mason, 2026-12-02:
-- "make changes to the player creation screens so we can put DND stuff in there".
--
-- It follows the race and class picked and shows what they are in BG3-WoW's rules. The numbers are the server's:
-- mod-dnd DndClasses.cpp sClasses (die, saves, casting, subclasses, skills) and addon/DnD/DnDRaces.lua (traits,
-- subraces) - change them there first, then here. The 27-point buy, background and skills are picked in game on
-- the first login (the Character Builder), so this card only shows what's coming.
if not CharacterCreateFrame then return end

-- WoW class file -> the 5e class it plays as
local CLASSES = {
    MAGE    = { "Wizard",    6,  "Intelligence, Wisdom",   "Intelligence", 2, { "Abjuration", "Evocation" },
                "Arcana, History, Insight, Investigation, Medicine, Religion",
                "A scholar of the arcane: few hit points, a spellbook that grows with every level." },
    WARRIOR = { "Fighter",   10, "Strength, Constitution", nil, 3, { "Champion", "Battle Master" },
                "Acrobatics, Animal Handling, Athletics, History, Insight, Intimidation, Perception, Survival",
                "A master of arms and armour, with Second Wind and Action Surge to turn a fight." },
    SHAMAN  = { "Barbarian", 12, "Strength, Constitution", nil, 3, { "Berserker", "Bear Totem" },
                "Animal Handling, Athletics, Intimidation, Nature, Perception, Survival",
                "Rage, a d12 of hit points and Reckless Attack: the toughest in the party." },
    ROGUE   = { "Rogue",     8,  "Dexterity, Intelligence", nil, 3, { "Thief", "Assassin" },
                "Acrobatics, Athletics, Deception, Insight, Intimidation, Investigation, Perception, Performance, Persuasion, Sleight of Hand, Stealth",
                "Sneak Attack and Cunning Action: strike from the shadows, then vanish." },
    DRUID   = { "Monk",      8,  "Strength, Dexterity",    nil, 3, { "Open Hand", "Shadow" },
                "Acrobatics, Athletics, History, Insight, Religion, Stealth",
                "Martial Arts and ki: a flurry of blows, unarmoured and fast." },
    WARLOCK = { "Warlock",   8,  "Wisdom, Charisma",       "Charisma", 1, { "Fiend", "Great Old One", "Archfey" },
                "Arcana, Deception, History, Intimidation, Investigation, Nature, Religion",
                "Power bargained for: Eldritch Blast, pact magic that returns on a short rest." },
    PALADIN = { "Bard",      8,  "Dexterity, Charisma",    "Charisma", 3, { "Lore", "Valor" },
                "any three skills",
                "Bardic Inspiration, healing and enchantment: the party's voice and its luck." },
    HUNTER  = { "Druid",     8,  "Intelligence, Wisdom",   "Wisdom", 2, { "Land", "Moon" },
                "Arcana, Animal Handling, Insight, Medicine, Nature, Perception, Religion, Survival",
                "Wild Shape and the old magic of the land." },
    PRIEST  = { "Cleric",    8,  "Wisdom, Charisma",       "Wisdom", 1, { "Life", "Tempest" },
                "History, Insight, Medicine, Persuasion, Religion",
                "Channel Divinity, healing word and heavy armour: the Light given a sword arm." },
}

-- race file -> { traits, { subrace, text }, ... }  (addon/DnD/DnDRaces.lua)
local RACES = {
    Human = { "Civil Militia: proficient with spears and polearms.",
        { "Stormwind", "advantage on saves against fear, Persuasion" },
        { "Lordaeron", "necrotic resistance, advantage on saves against poison" },
        { "Kul Tiran", "advantage on Strength saves, Athletics" } },
    Dwarf = { "Dwarven Resilience (poison), Dwarven Combat Training (axes, hammers); heavy armour never slows you.",
        { "Hill Dwarf", "+1 hit point every level" },
        { "Mountain Dwarf", "+1 AC in medium or heavy armour" },
        { "Dark Iron Dwarf", "fire resistance, advantage against holds and charms" } },
    NightElf = { "Fey Ancestry (charms; magic can't put you to sleep), Keen Senses (Perception).",
        { "Sentinel", "+1.5 m of movement, Stealth" },
        { "Highborne", "advantage on concentration saves, Arcana" } },
    Gnome = { "Gnome Cunning: advantage on INT, WIS and CHA saves against magic.",
        { "Rock Gnome", "lightning resistance, Investigation" },
        { "Forest Gnome", "9 m of movement, Stealth and Nature" } },
    Draenei = { "Celestial Resistance: radiant and necrotic damage halved.",
        { "Vindicator", "advantage on saves against fear, Athletics" },
        { "Anchorite", "healing spells restore 2 more, Medicine" } },
}
-- Razorman Christmas's realm: every hero a quillboar (the look is the tribe's, whatever race is under it)
local QUILLBOAR = { "Quillboar: whatever race you pick, you play a quillboar, and look like one of your tribe.",
    { "Razormane", "+1 hit point every level, Intimidation" },
    { "Bristleback", "poison resistance, advantage on saves against poison, Survival" },
    { "Razorfen", "advantage on saves against fear, Nature" } }

local function Font(parent, template, size)
    local fs = parent:CreateFontString(nil, "OVERLAY", _G[template] and template or nil)
    if not _G[template] then fs:SetFont("Fonts\\FRIZQT__.TTF", size) end
    fs:SetJustifyH("LEFT")
    fs:SetJustifyV("TOP")
    return fs
end

-- the card takes the place of the stock race and class blurbs (CharacterCreate.xml): they say what WoW's classes do,
-- which isn't how they play here
local card = CreateFrame("Frame", "BG3CharCreateCard", CharacterCreateFrame)
local stock = { CharacterCreateCharacterRace, CharacterCreateCharacterClass }
if stock[1] and stock[2] then
    card:SetPoint("TOPLEFT", stock[1], "TOPLEFT", 0, 0)
    card:SetPoint("BOTTOMRIGHT", stock[2], "BOTTOMRIGHT", 0, 0)
    for _, f in ipairs(stock) do
        f:Hide()
        f:HookScript("OnShow", function(self) self:Hide() end)
    end
else
    card:SetWidth(340)
    card:SetHeight(470)
    card:SetPoint("TOPRIGHT", CharacterCreateFrame, "TOPRIGHT", -24, -96)
end
card:SetFrameStrata("HIGH")
card:SetBackdrop({ bgFile = "Interface\\Tooltips\\UI-Tooltip-Background", edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
                   tile = true, tileSize = 16, edgeSize = 16, insets = { left = 4, right = 4, top = 4, bottom = 4 } })
card:SetBackdropColor(0.04, 0.025, 0.015, 0.97)
card:SetBackdropBorderColor(0.85, 0.65, 0.25, 1)

local head = Font(card, "GlueFontNormalSmall", 11)
head:SetPoint("TOPLEFT", 16, -14)
head:SetText("DUNGEONS & DRAGONS  -  5th edition")
head:SetTextColor(0.85, 0.65, 0.25)

local cls = Font(card, "GlueFontNormalLarge", 18)
cls:SetPoint("TOPLEFT", head, "BOTTOMLEFT", 0, -8)
cls:SetPoint("RIGHT", card, "RIGHT", -16, 0)

local body = Font(card, "GlueFontHighlightSmall", 12)
body:SetPoint("TOPLEFT", cls, "BOTTOMLEFT", 0, -8)
body:SetPoint("RIGHT", card, "RIGHT", -16, 0)
body:SetSpacing(3)

local foot = Font(card, "GlueFontDisableSmall", 11)
foot:SetPoint("BOTTOMLEFT", 16, 14)
foot:SetPoint("RIGHT", card, "RIGHT", -16, 0)
foot:SetText("Ability scores (27-point buy), background and skills are chosen on your first step into the world.")

local GOLD, WHITE = "|cffd9a640", "|cffffffff"
local shown
card:SetScript("OnUpdate", function()
    local _, classFile = GetSelectedClass()
    local _, raceFile = GetNameForRace()
    local key = tostring(classFile) .. "/" .. tostring(raceFile)
    if key == shown then return end
    shown = key
    local c, r = CLASSES[classFile or ""], RACES[raceFile or ""]
    if string.find(GetServerName and GetServerName() or "", "Razorman") then r = QUILLBOAR end
    if not c then
        cls:SetText("Not a BG3-WoW class")
        body:SetText("This class has no 5e rules yet - pick another to play in BG3-WoW.")
        return
    end
    cls:SetText(c[1] .. "  |cff999999(" .. tostring(classFile):sub(1, 1) .. tostring(classFile):sub(2):lower() .. " in WoW)|r")
    local subs = table.concat(c[6], " or ")
    local lines = {
        WHITE .. c[8] .. "|r",
        "",
        GOLD .. "Hit die|r  d" .. c[2] .. "        " .. GOLD .. "Saves|r  " .. c[3],
        GOLD .. "Spellcasting|r  " .. (c[4] or "none - a martial class"),
        GOLD .. "Subclass|r  " .. subs .. "  (level " .. c[5] .. ")",
        GOLD .. "Skills|r  pick two of: " .. c[7],
        "",
    }
    if r then
        table.insert(lines, GOLD .. "Race|r  " .. r[1])
        table.insert(lines, GOLD .. "Subrace|r  (chosen at level 1)")
        for i = 2, #r do
            table.insert(lines, "  |cffffd100" .. r[i][1] .. "|r - " .. r[i][2])
        end
    else
        table.insert(lines, GOLD .. "Race|r  no 5e traits for this race yet")
    end
    body:SetText(table.concat(lines, "\n"))
end)
