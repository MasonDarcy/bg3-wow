"""Loch Modan content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's tables
and turned into SQL by tools/make_world_sql.py.

Fourteen encounters worth 1800 XP: clearing Loch Modan is level 4 (the D&D table: 2700 total). Three are
conversations (tools/dialogue_lochmodan.py), one of them with a free way out. Every spawn stands on (or beside) a stock
spawn point of the same kind of creature, checked against the collision data with tools/fix_spawns.py.
Stat blocks are sized for a solo level-3 character: CR 1/4 - 1 rank and file, bosses about CR 2.
"""
import dialogue_lochmodan

G = 9000000                     # CUSTOM_GUID; Loch Modan spawns are G + 301..449

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
# a lone creature's underlings when it fights a party (encounter id -> creature entry; see coldridge.MINIONS)
MINIONS = {43: 1186}

STATS = {
    1161: ("Stonesplinter Trogg - ridge raider", 12, 13, 9, 14, 11, 13, 6, 8, 6, "Club", 4, "1d6+2", "Bludgeoning",
           "Thrown Rock", 3, "1d4+2", "Bludgeoning", 15, 50, ""),
    1197: ("Stonesplinter Shaman - storm-caller", 11, 18, 9, 10, 12, 13, 9, 14, 10, "Bone Staff", 2, "1d6", "Bludgeoning",
           "Lightning Bolt", 4, "1d10", "Lightning", 18, 75, "Lightning"),
    1166: ("Stonesplinter Seer - earth-caster", 11, 13, 9, 9, 12, 12, 9, 14, 9, "Bone Staff", 2, "1d6", "Bludgeoning",
           "Earth Shard", 4, "1d8", "Bludgeoning", 18, 50, ""),
    1174: ("Tunnel Rat Geomancer - candle-keeper", 12, 12, 9, 8, 14, 11, 9, 12, 8, "Little Knife", 4, "1d4+2", "Piercing",
           "Spat Flame", 4, "1d8", "Fire", 15, 50, ""),
    1202: ("Tunnel Rat Kobold - candle-guard", 12, 8, 9, 8, 15, 10, 8, 8, 7, "Knife", 4, "1d4+2", "Piercing",
           "Sling", 4, "1d4+2", "Bludgeoning", 15, 25, ""),
    1179: ("Mo'grosh Enforcer - Gor'mul, toll ogre", 11, 38, 9, 18, 8, 16, 5, 7, 7, "Greatclub", 5, "2d6+3", "Bludgeoning",
           "Hurled Boulder", 4, "1d10+3", "Bludgeoning", 12, 150, ""),
    1178: ("Mo'grosh Ogre - toll ogre", 11, 30, 9, 17, 8, 15, 5, 7, 7, "Club", 5, "1d10+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, ""),
    1210: ("Chok'sul - ogre chieftain", 13, 48, 9, 19, 8, 17, 7, 9, 9, "Spiked Maul", 5, "2d6+4", "Bludgeoning",
           "Hurled Boulder", 4, "1d10+4", "Bludgeoning", 12, 200, ""),
    1181: ("Mo'grosh Shaman - ogre shaman", 11, 22, 9, 15, 9, 14, 8, 12, 9, "Club", 4, "1d8+2", "Bludgeoning",
           "Lightning Bolt", 4, "1d10", "Lightning", 18, 75, ""),
    1169: ("Dark Iron Insurgent - saboteur", 15, 20, 7.5, 15, 11, 14, 11, 10, 9, "Warhammer", 4, "1d8+2", "Bludgeoning",
           "Pistol", 4, "1d8", "Piercing", 15, 75, "Fire"),
    1222: ("Dark Iron Sapper - powder-packer", 12, 16, 7.5, 12, 14, 13, 13, 10, 8, "Hammer", 3, "1d6+1", "Bludgeoning",
           "Blasting Charge", 4, "2d6", "Fire", 10, 75, "Fire"),
    14268: ("Lord Condar - great black bear", 12, 34, 12, 19, 10, 16, 2, 13, 7, "Maul and Bite", 5, "2d6+3", "Slashing",
            "", 0, "", "Slashing", 0, 200, ""),
    14266: ("Shanda the Spinner - giant spider", 14, 26, 12, 14, 16, 12, 2, 11, 4, "Venomous Bite", 5, "1d8+3", "Piercing",
            "Web", 5, "1d4+3", "Bludgeoning", 9, 150, "Poison"),
    1184: ("Cliff Lurker - spider", 13, 11, 12, 12, 15, 11, 2, 10, 4, "Bite", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, "Poison"),
    1693: ("Loch Crocolisk - shoreline ambusher", 12, 19, 9, 15, 10, 13, 2, 10, 5, "Bite", 4, "1d10+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    1188: ("Grizzled Black Bear - old male", 11, 19, 12, 16, 10, 14, 2, 12, 6, "Claws", 4, "1d8+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1186: ("Elder Black Bear - she-bear", 11, 16, 12, 15, 10, 14, 2, 12, 6, "Claws", 4, "1d6+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1192: ("Elder Mountain Boar - herd boar", 11, 22, 12, 16, 9, 15, 2, 9, 5, "Tusks", 4, "1d8+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1191: ("Mangy Mountain Boar - young boar", 11, 11, 12, 13, 10, 12, 2, 9, 5, "Tusks", 3, "1d6+1", "Slashing",
           "", 0, "", "Slashing", 0, 25, ""),
    1194: ("Mountain Buzzard - carrion bird", 12, 9, 15, 10, 15, 10, 2, 12, 4, "Beak", 4, "1d4+2", "Piercing",
           "", 0, "", "Piercing", 0, 25, ""),
    1195: ("Forest Lurker - spider", 12, 11, 12, 12, 14, 11, 2, 10, 4, "Bite", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 25, "Poison"),
    1185: ("Wood Lurker - old spider", 13, 16, 12, 14, 14, 12, 2, 10, 4, "Bite", 4, "1d8+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, "Poison"),
    1189: ("Black Bear Patriarch - old king of the bears", 12, 34, 12, 19, 10, 16, 2, 13, 7, "Claws", 5, "2d6+3",
           "Slashing", "", 0, "", "Slashing", 0, 100, ""),
}

# venomous bites: entry -> (CON save DC, poison dice). A failed save takes the dice and is Poisoned (disadvantage on
# attacks and checks through its next turn); a save halves the damage. Dwarves save with advantage.
VENOM = {
    14266: (11, "2d6"),     # Shanda the Spinner
    1184: (10, "1d6"),      # Cliff Lurker
    1185: (10, "1d6"),      # Wood Lurker
    1195: (10, "1d4"),      # Forest Lurker
}

# (encounter id, zone, name, aggro (talk range for talkers), join, xp per player (first clear), dialogue node, after
#  line for a character who already resolved it, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (30, 3, "Stonesplinter Lookouts", 14, 30, 150, 0, "", [
        (G + 301, 1161, -5389.6, -2715.1, 364.6, 4.5),
        (G + 302, 1161, -5389.2, -2726.9, 363.2, 1.6),
        (G + 303, 1161, -5378.1, -2718.7, 362.6, 3.1),
    ]),
    (31, 3, "Candlelight", 12, 30, 120, 0, "", [
        (G + 311, 1174, -4884.4, -2970.6, 316.9, 3.1),
        (G + 312, 1202, -4889.0, -2976.0, 317.0, 1.0),
        (G + 313, 1202, -4890.0, -2965.5, 317.0, 5.3),
    ]),
    (32, 3, "The Mo'grosh Toll", 14, 32, 150, 0, "", [
        (G + 321, 1179, -4914.5, -3852.2, 304.7, 2.0),
        (G + 322, 1178, -4906.0, -3846.0, 304.4, 2.4),
    ]),
    (33, 3, "Chok'sul's Court", 15, 35, 200, 0, "", [
        (G + 331, 1210, -4758.0, -4189.1, 303.1, 1.6),
        (G + 332, 1181, -4765.7, -4181.5, 302.6, 0.8),
    ]),
    (34, 3, "Powder by the Dam", 13, 30, 150, 0, "", [
        (G + 341, 1169, -4733.1, -3621.9, 305.9, 2.7),
        (G + 342, 1222, -4738.3, -3619.5, 306.1, 4.0),
    ]),
    (35, 3, "Lord of the Highlands", 15, 32, 130, 0, "", [
        (G + 351, 14268, -5718.1, -4055.4, 368.0, 0.0),
    ]),
    (36, 3, "The Spinner's Nest", 14, 30, 150, 0, "", [
        (G + 361, 14266, -5449.1, -4147.6, 391.8, 1.0),
        (G + 362, 1184, -5455.0, -4139.0, 392.0, 5.0),
    ]),
    (37, 3, "Lochside Crocolisks", 13, 30, 100, 0, "", [
        (G + 371, 1693, -5210.5, -3484.0, 297.8, 1.5),
        (G + 372, 1693, -5206.0, -3474.0, 298.4, 4.2),
    ]),
    (38, 3, "Bears in the Pines", 14, 30, 100, 0, "", [
        (G + 381, 1188, -5852.6, -3811.6, 345.7, 3.0),
        (G + 382, 1186, -5845.0, -3818.0, 345.5, 2.0),
    ]),
    (39, 3, "The Herd", 14, 30, 100, 0, "", [
        (G + 391, 1192, -5212.6, -3844.2, 324.7, 1.0),
        (G + 392, 1191, -5225.5, -3833.4, 322.0, 5.6),
        (G + 393, 1191, -5203.0, -3835.0, 325.0, 2.5),
    ]),
    (40, 3, "Carrion Birds", 14, 30, 90, 0, "", [
        (G + 401, 1194, -5560.3, -4120.3, 372.0, 0.0),
        (G + 402, 1194, -5552.0, -4126.0, 372.3, 2.0),
        (G + 403, 1194, -5566.0, -4112.0, 372.0, 4.0),
    ]),
    (41, 3, "Webs in the Woods", 13, 30, 100, 0, "", [
        (G + 411, 1185, -5348.8, -2809.8, 349.3, 1.0),
        (G + 412, 1195, -5341.0, -2816.0, 348.0, 2.0),
        (G + 413, 1195, -5355.0, -2817.0, 349.0, 0.5),
    ]),
    (42, 3, "The Storm Circle", 14, 32, 120, 0, "", [
        (G + 421, 1197, -4965.5, -3487.5, 306.4, 0.8),
        (G + 422, 1197, -4973.6, -3497.3, 305.4, 0.9),
        (G + 423, 1166, -4958.0, -3496.0, 306.0, 2.2),
    ]),
    (43, 3, "The Old King", 15, 32, 140, 0, "", [
        (G + 431, 1189, -5121.7, -3783.7, 316.9, 2.0),
    ]),
]

START = dialogue_lochmodan.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_lochmodan.DIALOGUE
DIALOGUE_SETTINGS = dialogue_lochmodan.SETTINGS

CLEAR_TEXT = ("Loch Modan is safe again. Two roads lead on: north through the tunnels of Dun Algaz, down into the "
              "Wetlands, and south over the pass past the Uldaman dig, into the Badlands.")

# the zones past Loch Modan: both built (the Wetlands, zone 5: tools/wetlands.py; the Badlands, zone 6:
# tools/badlands.py), so nothing is closed from here
CLOSED = []
