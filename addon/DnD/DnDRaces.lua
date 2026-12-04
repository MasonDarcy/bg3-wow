-- Races and subraces (the server's rules: SubracesOf / RacialSaveAdvantage / RacialResists... in DndLevels.cpp).
-- Keyed by UnitRace's second value. Every character picks a subrace at level 1, before the starting feat.
DnD_RACE_TRAITS = {
    Human = "Civil Militia (proficient with spears and polearms)",
    Dwarf = "Dwarven Resilience (poison resistance, advantage on saves against poison), Dwarven Combat Training (axes, hammers), heavy armour never slows you",
    NightElf = "Fey Ancestry (advantage on saves against charms; magic can't put you to sleep), Keen Senses (Perception)",
    Gnome = "Gnome Cunning (advantage on INT, WIS and CHA saves against magic)",
    Draenei = "Celestial Resistance (radiant and necrotic damage halved)",
}

DnD_SUBRACES = {
    Human = {
        { "Stormwind", "Brave and well-spoken: advantage on saves against being frightened, and proficiency in Persuasion." },
        { "Lordaeron", "Hardened by the plague years: resistance to necrotic damage, and advantage on saves against poison." },
        { "Kul Tiran", "Broad-shouldered sailors: advantage on Strength saving throws, and proficiency in Athletics." },
    },
    Dwarf = {
        { "Hill Dwarf", "Dwarven Toughness: +1 hit point for every level." },
        { "Mountain Dwarf", "Dwarven Armour Training: +1 Armour Class while wearing medium or heavy armour." },
        { "Dark Iron Dwarf", "Born of the forge-fires: resistance to fire damage, and advantage on saves against holds and charms." },
    },
    NightElf = {
        { "Sentinel", "Fleet of foot: +1.5 m of movement, and proficiency in Stealth." },
        { "Highborne", "Steeped in the arcane: advantage on the saves that keep your concentration, and proficiency in Arcana." },
    },
    Gnome = {
        { "Rock Gnome", "A Gnomeregan tinker: resistance to lightning damage, and proficiency in Investigation." },
        { "Forest Gnome", "Quick and quiet: 9 m of movement (not 7.5), and proficiency in Stealth and Nature." },
    },
    Draenei = {
        { "Vindicator", "Sworn to the Light: advantage on saves against being frightened, and proficiency in Athletics." },
        { "Anchorite", "A healer's hands: your healing spells restore 2 more hit points, and proficiency in Medicine." },
    },
}

-- a subrace's description by its name (the sheet shows it)
function DnD_SubraceText(name)
    for _, list in pairs(DnD_SUBRACES) do
        for _, s in ipairs(list) do
            if s[1] == name then return s[2] end
        end
    end
    return ""
end

-- Razorman Christmas: every hero is a quillboar, whatever race is under the look, and picks a tribe (the server's
-- SubracesOf / RacialSaveAdvantage, DndLevels.cpp). The realm's name says which campaign it is.
if string.find(GetRealmName() or "", "Razorman") then
    local tribes = {
        { "Razormane", "Bristled Hide: +1 hit point for every level, and proficiency in Intimidation." },
        { "Bristleback", "Thornweaver's Blood: resistance to poison damage, advantage on saves against poison, and proficiency in Survival." },
        { "Razorfen", "Agamaggan's Chosen: advantage on saves against being frightened, and proficiency in Nature." },
    }
    for _, race in ipairs({ "Orc", "Scourge", "Tauren", "Troll", "BloodElf" }) do
        DnD_SUBRACES[race] = tribes
        DnD_RACE_TRAITS[race] = "Quillboar (your tribe's gifts are your people's)"
    end
end
