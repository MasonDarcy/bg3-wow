"""The Searing Gorge content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's
tables and turned into SQL by tools/make_world_sql.py.

The level-5 zone past the Badlands (a branch beside Arathi, which leads off the Wetlands): clearing it is worth
exactly one level from level 5 (7500 XP: the encounters 6000, the quests 1500 - tools/quests_searinggorge.py).
Eighteen encounters, nine of them conversations
(tools/dialogue_searinggorge.py). Every leader stands on a stock spawn point of its own kind. The Cauldron - the great
Dark Iron quarry - has floors at several heights; companions stand at their leader's height and fix_spawns grounds
them. Thorium Point is the town (the Thorium Brotherhood: neutral smiths, glad of an outsider); the Horde's wind rider
there goes (HORDE_TOWN). West of about x -7150 is Blackrock Mountain, the way into the Burning Steppes: closed.
Stat blocks are sized for a solo level-5 character, like Arathi's: rank and file about CR 1 - 2, bosses CR 4.
"""
import dialogue_searinggorge

G = 9000000                     # CUSTOM_GUID; Searing Gorge spawns are G + 1001..1099 (numbered in order)

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # spiders of the glass webs and the lava flows
    5856: ("Glassweb Spider - crystal-spinner", 14, 26, 12, 14, 16, 13, 2, 11, 4, "Bite", 6, "1d12+5", "Piercing",
           "Glass Web", 6, "1d8+5", "Slashing", 9, 100, "Poison"),
    5857: ("Searing Lava Spider", 14, 28, 12, 15, 16, 13, 2, 11, 4, "Burning Bite", 6, "1d10+5", "Fire",
           "", 0, "", "Fire", 0, 100, "Fire,Poison"),
    5858: ("Greater Lava Spider", 14, 36, 12, 16, 15, 14, 2, 11, 4, "Burning Bite", 7, "1d12+6", "Fire",
           "Magma Spit", 6, "1d10+5", "Fire", 9, 150, "Fire,Poison"),
    8277: ("Rekk'tilac - the old queen of the lava spiders", 15, 64, 12, 18, 16, 16, 3, 12, 5, "Searing Fangs", 8,
           "3d8+4", "Fire", "Magma Spit", 7, "3d6+3", "Fire", 9, 450, "Fire,Poison"),
    9318: ("Incendosaur - fire lizard", 14, 34, 12, 17, 13, 15, 2, 10, 5, "Bite", 7, "2d12+3", "Piercing",
           "Fire Spit", 6, "1d10+4", "Fire", 12, 150, "Fire"),
    # fire and magma
    5855: ("Magma Elemental", 14, 38, 9, 17, 11, 16, 5, 10, 6, "Molten Slam", 7, "3d6+4", "Fire",
           "", 0, "", "Fire", 0, 150, "Fire,Poison"),
    5850: ("Blazing Elemental", 13, 30, 15, 12, 17, 14, 6, 10, 7, "Searing Touch", 6, "2d6+3", "Fire",
           "", 0, "", "Fire", 0, 150, "Fire,Poison"),
    5852: ("Inferno Elemental", 14, 40, 15, 14, 17, 15, 6, 10, 7, "Searing Touch", 6, "2d8+3", "Fire",
           "Flame Lash", 5, "2d6+1", "Fire", 12, 200, "Fire,Poison"),
    8278: ("Smoldar - the fire the Dark Irons chained", 15, 70, 15, 16, 18, 17, 10, 12, 12, "Burning Grip", 7,
           "2d10+4", "Fire", "Fire Lash", 7, "2d10+3", "Fire", 15, 500, "Fire,Poison"),
    # Dark Iron golems
    5854: ("Heavy War Golem - Dark Iron", 16, 44, 6, 19, 8, 17, 3, 8, 1, "Iron Fist", 6, "2d8+5", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 200, "Poison,Psychic"),
    5853: ("Tempered War Golem - Dark Iron", 16, 36, 6, 18, 8, 16, 3, 8, 1, "Iron Fist", 7, "3d6+6", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 150, "Poison,Psychic"),
    8400: ("Obsidion - the obsidian golem", 17, 72, 6, 20, 8, 18, 3, 10, 1, "Obsidian Fist", 7, "2d8+5", "Bludgeoning",
           "Shard Burst", 6, "2d6+3", "Slashing", 12, 500, "Fire,Poison,Psychic"),
    # the Dark Iron dwarves
    8283: ("Slave Master Blackheart - Dark Iron overseer", 16, 62, 9, 17, 12, 16, 12, 12, 14, "Barbed Whip", 7, "2d6+4",
           "Slashing", "Fire Bolt", 6, "2d8", "Fire", 18, 450, "Fire"),
    5844: ("Dark Iron Slaver", 15, 30, 9, 16, 12, 15, 10, 11, 9, "Whip", 5, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, "Fire"),
    5846: ("Dark Iron Taskmaster", 16, 34, 9, 17, 11, 15, 10, 11, 10, "Mace", 6, "1d10+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 150, "Fire"),
    8566: ("Dark Iron Lookout", 14, 26, 9, 13, 16, 13, 10, 13, 9, "Shortsword", 6, "1d8+5", "Piercing",
           "Rifle", 7, "1d12+5", "Piercing", 30, 100, "Fire"),
    5839: ("Dark Iron Geologist", 13, 24, 9, 12, 12, 13, 15, 13, 10, "Rock Hammer", 5, "1d6+3", "Bludgeoning",
           "Fire Bolt", 6, "3d8", "Fire", 18, 100, "Fire"),
    8637: ("Dark Iron Watchman", 16, 32, 9, 16, 11, 15, 10, 12, 9, "Halberd", 7, "1d12+5", "Slashing",
           "", 0, "", "Slashing", 0, 150, "Fire"),
    5840: ("Dark Iron Steamsmith - golem-wright", 15, 34, 9, 15, 12, 15, 15, 12, 11, "Forge Hammer", 5, "1d10+3",
           "Bludgeoning", "Steam Blast", 5, "2d6", "Fire", 12, 150, "Fire"),
    # the Twilight's Hammer
    8282: ("Highlord Mastrogonde - Twilight's Hammer", 15, 66, 9, 14, 12, 16, 14, 13, 17, "Ritual Blade", 6, "1d8+3",
           "Slashing", "Twilight Flame", 7, "3d8", "Fire", 18, 500, ""),
    5861: ("Twilight Fire Guard - cultist", 15, 32, 9, 16, 12, 15, 9, 10, 10, "Flaming Mace", 6, "1d8+3", "Fire",
           "", 0, "", "Fire", 0, 150, "Fire"),
    5862: ("Twilight Geomancer - cultist", 12, 26, 9, 9, 12, 13, 13, 15, 11, "Staff", 3, "1d6", "Bludgeoning",
           "Stone Shard", 6, "2d8", "Bludgeoning", 18, 150, ""),
    5860: ("Twilight Dark Shaman - cultist", 12, 28, 9, 10, 12, 14, 12, 15, 13, "Staff", 4, "1d6+2", "Bludgeoning",
           "Shadow Bolt", 7, "3d8", "Necrotic", 18, 150, ""),
    8419: ("Twilight Idolater - a new convert", 11, 22, 9, 10, 11, 12, 11, 10, 12, "Knife", 3, "1d4+1", "Piercing",
           "Fire Bolt", 4, "2d6", "Fire", 18, 100, ""),
}

# venom: the glass-web spiders bite with it (CON save DC, poison dice)
VENOM = {5856: (13, "2d6"), 8277: (14, "2d8")}



# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (130, 10, "Glassweb Spiders", 13, 30, 280, 0, "", [
        (G + 1001, 5856, -6883.0, -1637.0, 244.0, 1.0),
        (G + 1002, 5856, -6876.5, -1631.0, 244.0, 4.0),
        (G + 1003, 5856, -6889.5, -1630.5, 244.0, 5.4),
    ]),
    (131, 10, "Searing Lava Spiders", 13, 30, 280, 0, "", [
        (G + 1004, 5857, -7076.0, -1578.0, 249.0, 2.0),
        (G + 1005, 5857, -7069.5, -1572.0, 249.0, 4.0),
        (G + 1006, 5857, -7082.5, -1571.5, 249.0, 5.4),
    ]),
    (132, 10, "Slave Master Blackheart", 13, 32, 440, 0, "", [
        (G + 1007, 8283, -6650.0, -1257.0, 254.0, 3.0),
        (G + 1008, 5844, -6643.5, -1251.0, 254.0, 3.6),
        (G + 1009, 5846, -6656.5, -1250.5, 254.0, 2.4),
    ]),
    (133, 10, "Dark Iron Slavers", 13, 30, 320, 0, "", [
        (G + 1010, 5844, -6844.0, -1379.0, 169.0, 1.0),
        (G + 1011, 5846, -6837.5, -1373.0, 169.0, 4.0),
    ]),
    (134, 10, "The Twilight Highlord", 13, 32, 480, 0, "", [
        (G + 1012, 8282, -6653.0, -647.0, 242.0, 3.0),
        (G + 1013, 5862, -6649.0, -649.0, 242.0, 2.4),
        (G + 1014, 5861, -6659.5, -641.0, 242.0, 3.6),
    ]),
    (135, 10, "Magma Elementals", 12, 28, 320, 0, "", [
        (G + 1015, 5855, -6780.0, -1479.0, 178.0, 1.0),
        (G + 1016, 5855, -6773.5, -1473.0, 178.0, 4.0),
    ]),
    (136, 10, "The Geologists' Camp", 13, 30, 360, 0, "", [
        (G + 1017, 5839, -6986.0, -1730.0, 242.0, 0.5),
        (G + 1018, 8637, -6973.0, -1730.0, 242.0, 3.0),
        (G + 1019, 5839, -6981.0, -1743.0, 243.0, 1.4),
    ]),
    (137, 10, "Heavy War Golems", 12, 28, 360, 0, "", [
        (G + 1020, 5854, -6882.0, -1047.0, 246.0, 2.0),
        (G + 1021, 5854, -6874.5, -1041.0, 246.0, 4.0),
    ]),
    (138, 10, "Obsidion", 12, 30, 400, 0, "", [
        (G + 1022, 8400, -6462.0, -1255.0, 181.0, 2.6),
    ]),
    (139, 10, "Incendosaurs", 13, 30, 280, 0, "", [
        (G + 1023, 9318, -6511.0, -1404.0, 148.0, 1.0),
        (G + 1024, 9318, -6494.0, -1404.0, 148.0, 4.0),
    ]),
    (140, 10, "The Lone Idolater", 12, 30, 280, 0, "", [
        (G + 1025, 8419, -6491.0, -964.0, 335.0, 3.0),
    ]),
    (141, 10, "Rekk'tilac", 13, 32, 360, 0, "", [
        (G + 1026, 8277, -6536.0, -1656.0, 288.0, 2.0),
        (G + 1027, 5858, -6529.5, -1650.0, 288.0, 4.0),
    ]),
    (142, 10, "The Steamsmith's Forge", 13, 30, 360, 0, "", [
        (G + 1028, 5840, -6839.8, -1162.7, 241.0, 1.0),
        (G + 1029, 5854, -6832.0, -1158.0, 241.0, 3.8),
        (G + 1030, 5840, -6847.0, -1170.0, 241.0, 0.4),
    ]),
    (143, 10, "Dark Iron Lookouts", 15, 32, 280, 0, "", [
        (G + 1031, 8566, -6976.0, -1505.0, 243.0, 1.0),
        (G + 1032, 8566, -6972.0, -1518.0, 246.0, 2.0),
        (G + 1033, 8566, -6966.0, -1496.0, 240.0, 4.0),
    ]),
    (144, 10, "Smoldar", 13, 32, 400, 0, "", [
        (G + 1034, 8278, -7029.0, -982.0, 250.0, 0.0),
        (G + 1035, 5852, -7022.0, -976.0, 250.0, 3.8),
    ]),
    (145, 10, "Inferno Elementals", 12, 28, 280, 0, "", [
        (G + 1036, 5852, -6971.0, -1209.0, 145.0, 1.0),
        (G + 1037, 5852, -6968.0, -1223.0, 145.0, 3.2),
    ]),
    (146, 10, "Twilight Geomancers", 13, 30, 280, 0, "", [
        (G + 1038, 5860, -6644.0, -848.0, 246.0, 1.0),
        (G + 1039, 5862, -6637.5, -842.0, 246.0, 4.0),
    ]),
    (147, 10, "Tempered War Golems", 12, 28, 240, 0, "", [
        (G + 1040, 5853, -6598.0, -1842.0, 244.0, 1.0),
        (G + 1041, 5853, -6590.0, -1852.0, 244.0, 2.0),
    ]),
]
assert max(s[0] for e in ENCOUNTERS for s in e[8]) <= G + 1099, "Searing Gorge spawns run past their guid block"

START = dialogue_searinggorge.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_searinggorge.DIALOGUE
DIALOGUE_SETTINGS = dialogue_searinggorge.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text) - it replaces the Badlands' "closed" placeholder
ZONE = (10, "Searing Gorge", 5, "51", "Past the slag-walls the air shimmers with heat, and somewhere below, iron rings "
        "on iron. A Thorium Brotherhood scout eyes you from a ledge: \"Turn back, if you've any sense. The Dark Irons "
        "down there eat adventurers your size.\"")
CLEAR_TEXT = ("The Searing Gorge is quiet - or as quiet as the Cauldron gets. South, past the Dark Iron gates, lies "
              "Blackrock Mountain and the Burning Steppes beyond it: still closed, for now.")

# the zones past the Gorge: shut until they're built (zone id, name, level, AreaTable ids, gate text). Blackrock
# Mountain (area 25) is the passage into the Burning Steppes (46), so it is shut with them.
CLOSED = [
    (11, "Burning Steppes", 99, "46,25", "Blackrock Mountain's gates stand shut, and the chain across the great bridge "
     "is drawn tight. No one goes south into the Burning Steppes. Not yet."),
]

# the Horde's wind rider at Thorium Point (make_world_sql.py horde_town_sql)
HORDE_TOWN = {"box": (-6600, -6450, -1250, -1050), "factions": [29]}
