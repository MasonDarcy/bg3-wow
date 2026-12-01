"""Arathi Highlands content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's
tables and turned into SQL by tools/make_world_sql.py.

Eighteen encounters worth 6000 XP and the zone's quests 1500 (tools/quests_arathi.py): clearing Arathi is level 6 (the
D&D table: 14000 total). Nine are conversations (tools/dialogue_arathi.py). Every leader stands on a stock spawn point of its own kind. Refuge Pointe is the town;
Hammerfall, a Horde town whose guards would hound dwarves and gnomes, is cleared out (HORDE_TOWN below), and so are
Refuge Pointe's battleground and seasonal visitors (townsfolk.py PRUNE).
Stat blocks are sized for a solo level-5 character (Extra Attack, 3rd-level spells): rank and file about CR 1 - 2,
bosses CR 4.
"""
import dialogue_arathi

G = 9000000                     # CUSTOM_GUID; Arathi spawns are G + 701..899

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # the beasts of the highlands
    2559: ("Highland Strider - plains bird", 12, 26, 15, 16, 13, 14, 2, 10, 5, "Kick", 6, "1d12+5", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, ""),
    2563: ("Plains Creeper - giant spider", 13, 24, 12, 14, 16, 12, 2, 11, 4, "Bite", 6, "1d10+5", "Piercing",
           "Web", 6, "2d4+3", "Bludgeoning", 9, 100, "Poison"),
    2565: ("Giant Plains Creeper - brood mother", 14, 44, 12, 17, 15, 15, 2, 11, 4, "Venomous Bite", 7, "2d10+4", "Piercing",
           "Web", 6, "1d8+5", "Bludgeoning", 9, 200, "Poison"),
    2560: ("Highland Thrasher - raptor", 14, 30, 15, 16, 16, 13, 3, 12, 5, "Claws", 6, "3d6+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, ""),
    2561: ("Highland Fleshstalker - old raptor", 14, 36, 15, 17, 16, 14, 3, 12, 5, "Rending Claws", 7, "3d6+6", "Slashing",
           "", 0, "", "Slashing", 0, 150, ""),
    2579: ("Mesa Buzzard - carrion bird", 13, 18, 18, 11, 16, 11, 2, 12, 4, "Beak", 6, "1d8+5", "Piercing",
           "", 0, "", "Piercing", 0, 75, ""),
    2580: ("Elder Mesa Buzzard - old carrion bird", 13, 28, 18, 13, 16, 13, 2, 13, 4, "Tearing Beak", 6, "1d12+5", "Piercing",
           "", 0, "", "Piercing", 0, 100, ""),
    # Witherbark trolls
    2556: ("Witherbark Headhunter - troll", 14, 32, 9, 16, 14, 14, 8, 11, 7, "Spear", 6, "1d10+5", "Piercing",
           "Thrown Spear", 6, "1d8+5", "Piercing", 15, 100, ""),
    2554: ("Witherbark Axe Thrower - troll", 13, 26, 9, 13, 16, 13, 8, 11, 7, "Hand Axe", 6, "1d10+5", "Slashing",
           "Throwing Axe", 7, "1d10+5", "Slashing", 15, 100, ""),
    2555: ("Witherbark Witch Doctor - Vol'mun, hexer", 13, 40, 9, 10, 14, 14, 12, 16, 12, "Gnarled Staff", 4, "1d6+2",
           "Bludgeoning", "Hex Bolt", 7, "2d10", "Necrotic", 18, 200, ""),
    2557: ("Witherbark Shadow Hunter - troll", 14, 34, 9, 12, 16, 13, 11, 14, 9, "Curved Blades", 6, "1d8+5", "Slashing",
           "Shadow Bolt", 6, "1d10+4", "Necrotic", 18, 150, ""),
    # Boulderfist ogres
    2566: ("Boulderfist Brute - ogre", 12, 45, 9, 19, 8, 17, 5, 7, 7, "Greatclub", 7, "3d8+6", "Bludgeoning",
           "Hurled Boulder", 6, "2d10+4", "Bludgeoning", 12, 150, ""),
    2567: ("Boulderfist Magus - ogre mage", 12, 36, 9, 15, 9, 15, 10, 12, 10, "Club", 5, "1d10+4", "Bludgeoning",
           "Fireball", 7, "3d8", "Fire", 18, 150, ""),
    2562: ("Boulderfist Ogre - the Outpost's gate-ogre", 12, 40, 9, 18, 8, 16, 5, 7, 7, "Club", 6, "2d6+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 150, ""),
    2564: ("Boulderfist Enforcer - the Outpost's boss", 13, 50, 9, 19, 8, 17, 6, 8, 8, "Spiked Club", 6, "2d8+4", "Bludgeoning",
           "Hurled Boulder", 5, "1d10+4", "Bludgeoning", 12, 200, ""),
    2773: ("Or'Kalar - lord of Boulderfist Hall", 16, 90, 9, 21, 9, 19, 9, 11, 12, "Great Maul", 7, "2d10+5", "Bludgeoning",
           "Hurled Boulder", 6, "2d6+5", "Bludgeoning", 12, 450, ""),
    2569: ("Boulderfist Mauler - Or'Kalar's guard", 13, 48, 9, 19, 8, 17, 5, 8, 7, "Maul", 6, "2d8+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 200, ""),
    2571: ("Boulderfist Lord - Or'Kalar's shaman", 13, 40, 9, 16, 9, 15, 9, 13, 10, "Totem Club", 5, "1d10+3", "Bludgeoning",
           "Lightning Bolt", 6, "2d8", "Lightning", 18, 200, ""),
    # the Syndicate
    2586: ("Syndicate Highwayman - Northfold bandit", 14, 30, 9, 13, 16, 13, 11, 11, 12, "Rapier", 6, "1d10+5", "Piercing",
           "Hand Crossbow", 6, "1d8+5", "Piercing", 18, 100, ""),
    2589: ("Syndicate Mercenary - hired sword", 16, 36, 9, 17, 12, 15, 10, 10, 9, "Longsword", 7, "2d8+4", "Slashing",
           "", 0, "", "Slashing", 0, 150, ""),
    2587: ("Syndicate Pathstalker - lookout", 14, 28, 12, 12, 17, 12, 11, 13, 9, "Shortsword", 6, "1d8+5", "Piercing",
           "Shortbow", 7, "1d8+5", "Piercing", 24, 100, ""),
    24477: ("Syndicate Thief - Stromgarde looter", 14, 26, 12, 11, 17, 12, 12, 11, 11, "Dagger", 6, "2d4+3", "Piercing",
            "Thrown Dagger", 6, "2d4+3", "Piercing", 12, 100, ""),
    2588: ("Syndicate Prowler - Stromgarde looter", 14, 30, 12, 14, 16, 13, 11, 12, 9, "Twin Daggers", 6, "1d8+5", "Piercing",
           "", 0, "", "Piercing", 0, 100, ""),
    2590: ("Syndicate Conjuror - hedge mage", 12, 26, 9, 9, 14, 12, 15, 11, 12, "Dagger", 5, "1d4+4", "Piercing",
           "Firebolt", 7, "3d6", "Fire", 18, 150, ""),
    2591: ("Syndicate Magus - Elysa, the Syndicate's sorceress", 13, 55, 9, 9, 15, 14, 17, 12, 15, "Rune-Knife", 6, "1d6+4",
           "Piercing", "Frost Lance", 8, "4d8+2", "Cold", 18, 300, ""),
    # Drywhisker kobolds
    2572: ("Drywhisker Kobold - tunneller", 13, 20, 9, 9, 15, 11, 8, 9, 7, "Pick", 6, "1d8+5", "Piercing",
           "Sling", 6, "2d4+3", "Bludgeoning", 15, 75, ""),
    2574: ("Drywhisker Digger - tunneller", 13, 24, 9, 12, 14, 12, 8, 9, 7, "Mattock", 6, "1d10+4", "Piercing",
           "", 0, "", "Piercing", 0, 75, ""),
    2573: ("Drywhisker Surveyor - kobold dig-boss", 13, 32, 9, 10, 15, 12, 12, 12, 10, "Measuring Rod", 5, "1d6+4",
           "Bludgeoning", "Spat Flame", 7, "3d6", "Fire", 15, 150, ""),
    # the bound elementals
    2592: ("Rumbling Exile - bound earth elemental", 15, 52, 6, 19, 8, 18, 5, 10, 5, "Stone Fist", 6, "2d8+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 200, "Poison,Piercing,Slashing"),
    2760: ("Burning Exile - bound fire elemental", 13, 44, 12, 12, 16, 15, 6, 10, 7, "Searing Touch", 7, "3d6+4", "Fire",
           "Flame Lash", 6, "3d6", "Fire", 12, 200, "Fire,Poison"),
    2761: ("Cresting Exile - bound water elemental", 14, 48, 9, 17, 13, 17, 5, 10, 8, "Crashing Wave", 6, "2d10+3",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 200, "Cold,Fire,Poison"),
    2762: ("Thundering Exile - bound air elemental", 14, 40, 18, 13, 18, 14, 6, 10, 6, "Thunderclap", 7, "3d6+4", "Thunder",
           "Lightning Lash", 7, "3d6+3", "Lightning", 18, 200, "Lightning,Poison"),
}

VENOM = {
    2563: (12, "1d10"),     # Plains Creeper
    2565: (13, "2d8"),      # Giant Plains Creeper
}

# (encounter id, zone, name, aggro (talk range for talkers), join, xp per player (first clear), dialogue node, after
#  line for a character who already resolved it, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (70, 7, "Strider Flock", 14, 30, 240, 0, "", [
        (G + 701, 2559, -1705.1, -2483.5, 61.3, 1.0),
        (G + 702, 2559, -1698.0, -2476.5, 61.3, 4.0),
        (G + 703, 2559, -1712.0, -2475.5, 61.3, 5.5),
    ]),
    (71, 7, "The Creeper Nest", 13, 30, 280, 0, "", [
        (G + 711, 2565, -1713.2, -2938.3, 37.0, 1.0),
        (G + 712, 2563, -1706.0, -2931.5, 37.0, 4.0),
        (G + 713, 2563, -1720.0, -2930.5, 37.0, 5.5),
    ]),
    (72, 7, "Thrasher Pack", 15, 32, 320, 0, "", [
        (G + 721, 2560, -1786.0, -2296.6, 37.3, 1.0),
        (G + 722, 2560, -1779.0, -2289.5, 37.3, 4.0),
        (G + 723, 2560, -1793.0, -2288.5, 37.3, 5.5),
    ]),
    (73, 7, "Mesa Buzzards", 15, 30, 200, 0, "", [
        (G + 731, 2580, -866.1, -2278.2, 55.2, 1.0),
        (G + 732, 2579, -859.0, -2271.5, 55.2, 4.0),
        (G + 733, 2579, -873.0, -2270.5, 55.2, 5.5),
    ]),
    (74, 7, "Witherbark Headhunters", 14, 32, 320, 0, "", [
        (G + 741, 2556, -1896.1, -3341.9, 61.4, 1.0),
        (G + 742, 2554, -1890.0, -3335.8, 65.1, 4.0),
        (G + 743, 2554, -1903.0, -3334.0, 64.4, 5.5),
    ]),
    (75, 7, "The Witch Doctor's Circle", 13, 32, 400, 0, "", [
        (G + 751, 2555, -2064.8, -3290.7, 67.6, 1.0),
        (G + 752, 2557, -2058.0, -3284.0, 67.6, 4.0),
        (G + 753, 2556, -2071.5, -3283.5, 67.6, 5.5),
    ]),
    (76, 7, "Boulderfist Brutes", 14, 32, 320, 0, "", [
        (G + 761, 2566, -1977.7, -2738.4, 79.7, 1.0),
        (G + 762, 2567, -1970.5, -2731.5, 79.7, 4.0),
    ]),
    (77, 7, "The Boulderfist Outpost", 13, 32, 360, 0, "", [
        (G + 771, 2564, -1220.4, -1982.4, 67.6, 1.0),
        (G + 772, 2562, -1213.5, -1975.5, 67.6, 4.0),
        (G + 773, 2562, -1227.5, -1975.0, 67.6, 5.5),
    ]),
    (78, 7, "Or'Kalar", 13, 35, 520, 0, "", [
        (G + 781, 2773, -1723.2, -1534.9, 56.0, 1.0),
        (G + 782, 2569, -1716.0, -1528.0, 56.0, 4.0),
        (G + 783, 2571, -1730.0, -1530.5, 55.7, 5.5),
    ]),
    (79, 7, "Highwaymen at Northfold", 13, 32, 360, 0, "", [
        (G + 791, 2586, -777.8, -1922.0, 43.7, 1.0),
        (G + 792, 2589, -770.5, -1915.0, 43.7, 4.0),
        (G + 793, 2587, -785.0, -1914.5, 43.7, 5.5),
    ]),
    (80, 7, "Looters of Stromgarde", 14, 32, 360, 0, "", [
        (G + 801, 24477, -1585.3, -1939.2, 68.2, 1.0),
        (G + 802, 2588, -1578.0, -1932.5, 68.2, 4.0),
        (G + 803, 2590, -1592.0, -1931.5, 68.1, 5.5),
    ]),
    (81, 7, "The Syndicate Magus", 13, 32, 400, 0, "", [
        (G + 811, 2591, -1680.8, -1820.7, 100.5, 1.0),
        (G + 812, 2590, -1675.7, -1812.5, 100.4, 4.0),
    ]),
    (82, 7, "The Drywhisker Dig", 12, 30, 320, 0, "", [
        (G + 821, 2573, -926.1, -3857.2, 145.8, 1.0),
        (G + 822, 2574, -919.0, -3850.5, 145.8, 4.0),
        (G + 823, 2572, -933.0, -3850.0, 145.8, 5.5),
    ]),
    (83, 7, "The Rumbling Exiles", 13, 30, 320, 0, "", [
        (G + 831, 2592, -1552.3, -2112.8, 19.3, 1.0),
        (G + 832, 2592, -1545.5, -2108.9, 18.6, 4.0),
    ]),
    (84, 7, "The Burning Exiles", 13, 30, 320, 0, "", [
        (G + 841, 2760, -886.8, -1854.2, 59.6, 1.0),
        (G + 842, 2760, -879.5, -1847.5, 59.6, 4.0),
    ]),
    (85, 7, "The Cresting Exile", 13, 30, 320, 0, "", [
        (G + 851, 2761, -877.6, -3219.7, 82.5, 1.0),
        (G + 852, 2761, -870.5, -3213.0, 82.5, 4.0),
    ]),
    (86, 7, "The Thundering Exiles", 13, 30, 320, 0, "", [
        (G + 861, 2762, -1353.3, -2680.8, 69.1, 1.0),
        (G + 862, 2762, -1346.0, -2674.0, 69.1, 4.0),
    ]),
    (87, 7, "Fleshstalker Ridge", 15, 32, 320, 0, "", [
        (G + 871, 2561, -1792.3, -2652.8, 51.3, 1.0),
        (G + 872, 2561, -1785.0, -2646.0, 51.3, 4.0),
    ]),
]

START = dialogue_arathi.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_arathi.DIALOGUE
DIALOGUE_SETTINGS = dialogue_arathi.SETTINGS

ZONE = (7, "Arathi Highlands", 5, "45", "A dwarf sentry at the north end of the Thandol Span watches you cross: "
        "\"Arathi's no place for the untried. Ogres, trolls, the Syndicate - take your pick of what kills you.\"")
CLEAR_TEXT = ("The Arathi Highlands are quiet again: the trolls are back in their hills, the ogres in their hall, and the "
              "Syndicate's hold on Stromgarde is broken. The roads beyond - west to Hillsbrad, north into Alterac - are "
              "still closed, for now.")

# the zones past Arathi: shut until they're built (they're empty - the world strip took everything there)
CLOSED = [
    (8, "Hillsbrad Foothills", 99, "267", 'A Refuge Pointe outrider shakes her head. "Hillsbrad? Not this season. The '
     'Syndicate hold every road west, and we\'ve no one to spare to escort you."'),
    (9, "Alterac Mountains", 99, "36", 'The pass into Alterac is choked with snow and worse. Whatever waits up there will '
     'have to keep.'),
]

# Hammerfall: a Horde town. Its orcs would hound dwarves and gnomes on sight, so its people go (spawns inside this box,
# with a Horde faction; the trolls and ogres of the zone are untouched)
HORDE_TOWN = {"box": (-1640, -1380, -3220, -2920), "factions": [29, 83, 85, 125, 126, 68, 71, 714, 775, 1734]}
