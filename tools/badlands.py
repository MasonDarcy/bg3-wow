"""The Badlands content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's tables and
turned into SQL by tools/make_world_sql.py.

The second level-4 zone: like the Wetlands it branches off Loch Modan (the pass south, past the Uldaman dig), and like
the Wetlands clearing it is worth exactly one level from level 4 (3800 XP: the encounters 3040, the zone's quests 760 -
tools/quests_badlands.py). A character who clears both arrives in Arathi half-way to level 6. Eighteen encounters,
nine of them conversations (tools/dialogue_badlands.py). Every leader stands on a stock spawn point of its own kind.
There is no Alliance town: Kargath, the Horde's outpost, is cleared out (HORDE_TOWN below); the camps - the lookout
at the pass, Hammertoe's, the League's, Lotwil's, the old trading post - are what's left of company out here, and they
talk (tools/villagers_badlands.py; the Badlands is a townsfolk zone for them).
Stat blocks are sized for a solo level-4 character, like the Wetlands': rank and file about CR 1/2 - 1, bosses CR 2 - 3.
"""
import dialogue_badlands

G = 9000000                     # CUSTOM_GUID; Badlands spawns are G + 901..999 (numbered in order, not by encounter)

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
# a lone creature's underlings when it fights a party (encounter id -> creature entry; see coldridge.MINIONS)
MINIONS = {124: 2735}

STATS = {
    # beasts of the badlands
    2729: ("Elder Crag Coyote - pack leader", 13, 22, 15, 14, 15, 13, 3, 12, 6, "Bite", 4, "1d8+2", "Piercing",
           "", 0, "", "Piercing", 0, 75, ""),
    2728: ("Feral Crag Coyote", 13, 13, 15, 12, 15, 12, 3, 12, 6, "Bite", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    2734: ("Ridge Stalker Patriarch - old hill cat", 14, 30, 15, 16, 16, 13, 3, 12, 6, "Rake", 5, "1d10+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, ""),
    2732: ("Ridge Huntress - hill cat", 14, 18, 15, 14, 16, 12, 3, 12, 6, "Claws", 5, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 75, ""),
    2731: ("Ridge Stalker - hill cat", 13, 15, 15, 13, 15, 12, 3, 12, 6, "Claws", 4, "1d6+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    2850: ("Broken Tooth - the scarred lion of the ridges", 14, 52, 15, 18, 16, 15, 3, 13, 7, "Maul", 6, "2d6+4",
           "Slashing", "", 0, "", "Slashing", 0, 200, ""),
    2831: ("Giant Buzzard - carrion bird", 12, 19, 18, 12, 15, 12, 2, 12, 4, "Beak", 4, "1d8+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    2830: ("Buzzard - carrion bird", 12, 11, 18, 10, 15, 10, 2, 12, 4, "Beak", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 25, ""),
    2931: ("Zaricotl - the buzzard queen", 13, 40, 18, 14, 17, 14, 3, 14, 6, "Tearing Beak", 6, "2d6+3", "Piercing",
           "", 0, "", "Piercing", 0, 150, ""),
    # Lethlor Ravine's dragonkin
    2725: ("Scalding Whelp - black dragonling", 13, 15, 12, 11, 14, 12, 6, 10, 8, "Bite", 4, "1d6+2", "Piercing",
           "Scalding Spit", 4, "1d8", "Fire", 15, 50, "Fire"),
    2726: ("Scorched Guardian - drake of the ravine", 15, 52, 12, 17, 12, 16, 10, 12, 14, "Rend", 6, "2d6+3", "Slashing",
           "Fire Breath", 5, "2d8", "Fire", 15, 250, "Fire"),
    # rock and stone
    92:   ("Rock Elemental - walking boulder", 14, 30, 6, 17, 8, 16, 4, 10, 5, "Slam", 5, "1d10+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 75, "Poison,Piercing,Slashing"),
    2735: ("Lesser Rock Elemental", 13, 18, 6, 15, 8, 14, 4, 10, 5, "Slam", 4, "1d8+2", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, "Poison,Piercing,Slashing"),
    2736: ("Greater Rock Elemental", 14, 34, 6, 18, 8, 16, 4, 10, 5, "Slam", 5, "2d6+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, "Poison,Piercing,Slashing"),
    2752: ("Rumbler - the landslide that walks", 15, 58, 6, 19, 8, 18, 5, 11, 6, "Crushing Slam", 6, "2d8+4", "Bludgeoning",
           "Hurled Boulder", 5, "2d6+4", "Bludgeoning", 12, 250, "Poison,Piercing,Slashing"),
    2754: ("Anathemus - the mountain that wakes", 14, 60, 9, 20, 7, 18, 8, 12, 8, "Stone Fist", 6, "2d8+5", "Bludgeoning",
           "Hurled Rock", 5, "2d6+5", "Bludgeoning", 18, 300, "Poison,Piercing"),
    2749: ("Siege Golem - an engineer's runaway", 15, 50, 6, 18, 8, 16, 3, 8, 1, "Ram", 6, "2d6+4", "Bludgeoning",
           "Bolt Thrower", 5, "1d10+3", "Piercing", 18, 200, "Poison,Psychic"),
    # the Dustbelcher ogres
    2944: ("Boss Tho'grun - Dustbelcher chieftain", 13, 56, 12, 19, 9, 17, 7, 9, 10, "Spiked Club", 6, "2d8+4",
           "Bludgeoning", "Thrown Rock", 6, "1d10+4", "Bludgeoning", 12, 250, ""),
    2717: ("Dustbelcher Mauler - ogre", 11, 30, 12, 18, 8, 16, 5, 7, 6, "Greatclub", 6, "2d6+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, ""),
    2718: ("Dustbelcher Shaman - ogre", 11, 24, 12, 15, 8, 14, 7, 12, 8, "Club", 4, "1d8+2", "Bludgeoning",
           "Lightning Bolt", 5, "2d8", "Lightning", 18, 100, ""),
    2701: ("Dustbelcher Ogre", 11, 26, 12, 17, 8, 15, 5, 7, 6, "Club", 5, "1d10+3", "Bludgeoning",
           "Thrown Rock", 5, "1d6+3", "Bludgeoning", 12, 75, ""),
    2715: ("Dustbelcher Brute - ogre", 11, 30, 12, 18, 8, 16, 5, 7, 6, "Spiked Club", 6, "1d12+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, ""),
    # the Dark Iron dwarves of the Shadowforge
    2932: ("Magregan Deepshadow - Dark Iron digmaster", 15, 44, 9, 15, 11, 16, 13, 12, 12, "Warhammer", 5, "1d8+3",
           "Bludgeoning", "Shadow Bolt", 5, "2d8", "Necrotic", 18, 200, "Fire"),
    4846: ("Shadowforge Digger - Dark Iron", 14, 18, 9, 14, 10, 14, 9, 10, 8, "Pick", 4, "1d8+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, "Fire"),
    4844: ("Shadowforge Surveyor - Dark Iron", 13, 16, 9, 12, 12, 13, 12, 12, 9, "Hammer", 3, "1d6+1", "Bludgeoning",
           "Light Crossbow", 4, "1d8+2", "Piercing", 24, 50, "Fire"),
    2739: ("Shadowforge Tunneler - Dark Iron", 14, 18, 9, 14, 10, 14, 9, 10, 8, "Mattock", 4, "1d10+2", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, "Fire"),
    2740: ("Shadowforge Darkweaver - Dark Iron caster", 12, 16, 9, 9, 12, 13, 14, 12, 11, "Dagger", 3, "1d4+1",
           "Piercing", "Shadow Bolt", 5, "2d6", "Necrotic", 18, 75, "Fire"),
    2744: ("Shadowforge Commander - lord of Angor", 17, 50, 9, 17, 10, 16, 12, 12, 14, "Warhammer", 6, "1d8+4",
           "Bludgeoning", "Light Crossbow", 4, "1d8+2", "Piercing", 24, 250, "Fire"),
    2743: ("Shadowforge Warrior - Dark Iron", 16, 22, 9, 15, 10, 14, 9, 10, 8, "Axe", 4, "1d8+2", "Slashing",
           "", 0, "", "Slashing", 0, 75, "Fire"),
    2742: ("Shadowforge Chanter - Dark Iron caster", 12, 18, 9, 9, 12, 13, 13, 14, 11, "Staff", 3, "1d6+1",
           "Bludgeoning", "Fire Bolt", 5, "2d6", "Fire", 18, 75, "Fire"),
    # Stonevault troggs
    2945: ("Murdaloc - Stonevault war-chief", 13, 48, 9, 18, 10, 16, 6, 9, 7, "Bone Maul", 6, "2d6+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 200, ""),
    2893: ("Stonevault Bonesnapper - trogg", 12, 20, 9, 15, 11, 14, 5, 8, 5, "Club", 4, "1d8+2", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, ""),
    2894: ("Stonevault Shaman - trogg", 11, 16, 9, 11, 11, 13, 7, 12, 6, "Club", 3, "1d6+1", "Bludgeoning",
           "Lightning Bolt", 4, "2d6", "Lightning", 18, 75, ""),
    2892: ("Stonevault Seer - trogg", 11, 15, 9, 10, 11, 12, 8, 13, 6, "Staff", 3, "1d6", "Bludgeoning",
           "Earth Shock", 4, "2d6", "Bludgeoning", 18, 75, ""),
    6733: ("Stonevault Basher - trogg", 12, 24, 9, 16, 10, 15, 5, 8, 5, "Stone Maul", 5, "1d10+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 75, ""),
}

# venom: none here (the Badlands bite with heat and stone)
VENOM = {}



# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (110, 6, "Crag Coyote Pack", 14, 30, 120, 0, "", [
        (G + 901, 2729, -6956.0, -2950.0, 242.0, 1.0),
        (G + 902, 2728, -6949.5, -2944.0, 242.0, 4.0),
        (G + 903, 2728, -6962.5, -2943.5, 242.0, 5.5),
    ]),
    (111, 6, "Ridge Stalkers", 14, 30, 144, 0, "", [
        (G + 904, 2734, -6993.0, -2783.0, 242.0, 2.0),
        (G + 905, 2732, -6986.0, -2777.0, 242.0, 4.0),
        (G + 906, 2731, -7000.0, -2776.5, 242.0, 5.2),
    ]),
    (112, 6, "Boss Tho'grun", 13, 32, 240, 0, "", [
        (G + 907, 2944, -7142.0, -2393.0, 241.0, 0.5),
        (G + 908, 2717, -7141.0, -2415.0, 241.0, 1.4),
        (G + 909, 2718, -7131.0, -2385.0, 241.0, 3.6),
    ]),
    (113, 6, "The Dustbelcher Camp", 13, 30, 160, 0, "", [
        (G + 910, 2701, -7053.0, -3620.0, 242.0, 2.0),
        (G + 911, 2715, -7043.0, -3644.0, 242.0, 1.2),
    ]),
    (114, 6, "Hammertoe's Dig", 13, 30, 200, 0, "", [
        (G + 912, 2932, -6190.0, -3042.0, 220.0, 3.0),
        (G + 913, 4846, -6185.0, -3072.0, 220.0, 1.6),
        (G + 914, 4844, -6204.0, -3056.0, 220.0, 0.6),
    ]),
    (115, 6, "Shadowforge Tunnelers", 13, 30, 144, 0, "", [
        (G + 915, 2739, -6444.0, -3424.0, 230.0, 1.0),
        (G + 916, 2739, -6431.0, -3406.0, 230.0, 4.0),
        (G + 917, 2740, -6450.0, -3416.0, 230.0, 5.5),
    ]),
    (116, 6, "Murdaloc's Warren", 13, 30, 200, 0, "", [
        (G + 918, 2945, -6989.0, -3314.0, 245.0, 2.4),
        (G + 919, 2893, -6994.5, -3316.3, 245.0, 1.0),
        (G + 920, 2894, -6982.7, -3318.8, 244.1, 0.2),
    ]),
    (117, 6, "Walking Stones", 12, 28, 128, 0, "", [
        (G + 921, 92, -7109.0, -3036.0, 245.0, 1.0),
        (G + 922, 92, -7101.5, -3030.0, 245.0, 4.0),
    ]),
    (118, 6, "The Guardian of Lethlor", 14, 32, 240, 0, "", [
        (G + 923, 2726, -6778.0, -4080.0, 265.0, 1.5),
        (G + 924, 2725, -6771.0, -4073.0, 265.0, 4.0),
        (G + 925, 2725, -6785.5, -4073.5, 265.0, 5.5),
    ]),
    (119, 6, "Scalding Whelps", 14, 30, 144, 0, "", [
        (G + 926, 2725, -6463.0, -4129.0, 268.0, 1.0),
        (G + 927, 2725, -6456.0, -4123.0, 268.0, 4.0),
        (G + 928, 2725, -6470.0, -4122.5, 268.0, 5.4),
    ]),
    (120, 6, "The Runaway Golem", 12, 30, 176, 0, "", [
        (G + 929, 2749, -6721.0, -2689.0, 242.0, 0.3),
    ]),
    (121, 6, "Circling Buzzards", 15, 30, 104, 0, "", [
        (G + 930, 2831, -6913.0, -2481.0, 243.0, 1.0),
        (G + 931, 2830, -6906.5, -2475.0, 243.0, 4.0),
        (G + 932, 2830, -6919.5, -2474.5, 243.0, 5.4),
    ]),
    (122, 6, "Angor Fortress", 13, 30, 224, 0, "", [
        (G + 933, 2744, -6351.4, -3071.8, 310.8, 3.6),
        (G + 934, 2743, -6357.8, -3080.0, 310.8, 0.8),
        (G + 935, 2742, -6343.0, -3080.2, 310.8, 0.6),
    ]),
    (123, 6, "The Rumbler", 13, 32, 200, 0, "", [
        (G + 936, 2752, -7246.0, -2198.0, 292.0, 2.0),
        (G + 937, 2736, -7254.0, -2216.0, 285.0, 1.0),
    ]),
    (124, 6, "Anathemus", 14, 32, 240, 0, "", [
        (G + 938, 2754, -7119.0, -2669.0, 242.0, 0.8),
    ]),
    (125, 6, "Zaricotl's Roost", 15, 30, 120, 0, "", [
        (G + 939, 2931, -6913.0, -3475.0, 243.0, 2.0),
        (G + 940, 2830, -6906.5, -3469.0, 243.0, 4.0),
    ]),
    (126, 6, "The Stonevault Seers", 13, 30, 144, 0, "", [
        (G + 941, 2892, -6611.0, -3689.0, 266.0, 1.0),
        (G + 942, 6733, -6618.0, -3696.2, 266.4, 0.8),
        (G + 943, 2892, -6603.0, -3683.0, 264.0, 3.6),
    ]),
    (127, 6, "Broken Tooth", 14, 30, 112, 0, "", [
        (G + 944, 2850, -6380.1, -3562.0, 266.3, 1.5),
    ]),
]
assert max(s[0] for e in ENCOUNTERS for s in e[8]) <= G + 999, "Badlands spawns run past their guid block"

START = dialogue_badlands.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_badlands.DIALOGUE
DIALOGUE_SETTINGS = dialogue_badlands.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text) - it replaces Loch Modan's "closed" placeholder
ZONE = (6, "Badlands", 4, "3", "A dwarf of the Explorers' League, coming north up the pass, stops you: \"The Badlands? "
        "There's ogres down there, and Dark Irons, and the ravine's full of dragons. You look like you'd last an "
        "afternoon.\"")
CLEAR_TEXT = ("The Badlands are quiet again - as quiet as a land of dust and dragons gets. West, beyond the ogre hills, "
              "the road climbs into the Searing Gorge.")

# the zones past the Badlands: the Searing Gorge (zone 10, tools/searinggorge.py) is built, so nothing is closed
CLOSED = []

# Kargath, the Horde's outpost (the character is an Alliance adventurer; its guards would hound dwarves and gnomes):
# every stock creature in this box with a Horde faction goes (make_world_sql.py horde_town_sql)
HORDE_TOWN = {"box": (-6760, -6600, -2290, -2100), "factions": [29, 83, 85, 118, 125, 126, 1604, 68, 71, 714, 775]}
