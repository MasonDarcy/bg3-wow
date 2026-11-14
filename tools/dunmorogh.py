"""Dun Morogh content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's tables
and turned into SQL by tools/make_world_sql.py.

Fifteen encounters worth 600 XP: clearing Dun Morogh is level 3, which the road to Loch Modan asks for. Every spawn
stands on (or beside) a stock spawn point of the same kind of creature (tools/treat_anchors.py lists them), checked
against the collision data with tools/fix_spawns.py. Conversations: tools/dialogue_dunmorogh.py.
"""
import dialogue_dunmorogh

G = 9000000                     # CUSTOM_GUID (coldridge.py); Dun Morogh spawns are G + 101..199

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
# a lone creature's underlings when it fights a party (encounter id -> creature entry; see coldridge.MINIONS)
MINIONS = {13: 1134, 21: 1191, 24: 1186}

STATS = {
    1718: ("Rockjaw Raider - trogg raider", 12, 11, 9, 14, 11, 13, 6, 8, 6, "Club", 4, "1d6+2", "Bludgeoning",
           "Thrown Rock", 3, "1d4+2", "Bludgeoning", 15, 50, ""),
    1397: ("Frostmane Seer - caster", 11, 13, 9, 9, 12, 12, 11, 15, 10, "Bone Staff", 2, "1d6", "Bludgeoning",
           "Frost Bolt", 4, "1d8", "Cold", 18, 50, "Cold"),
    1137: ("Edan the Howler - lame wendigo alpha", 13, 30, 7.5, 17, 10, 15, 5, 11, 7, "Claws", 5, "1d10+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, "Cold"),
    1135: ("Wendigo - brute", 12, 15, 9, 15, 11, 13, 5, 10, 6, "Claws", 4, "1d6+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, "Cold"),
    1134: ("Young Wendigo - pup", 11, 9, 9, 13, 12, 11, 4, 10, 6, "Claws", 3, "1d4+2", "Slashing",
           "", 0, "", "Slashing", 0, 25, "Cold"),
    1271: ("Old Icebeard - yeti boss", 13, 40, 9, 18, 10, 16, 6, 12, 7, "Crushing Claws", 5, "2d6+3", "Slashing",
           "Hurled Ice", 4, "1d8+2", "Cold", 15, 200, "Cold"),
    6221: ("Addled Leper - irradiated tinker", 12, 18, 7.5, 10, 14, 12, 14, 6, 8, "Wrench", 3, "1d6+1", "Bludgeoning",
           "Sparking Gadget", 4, "1d8", "Lightning", 15, 50, "Poison"),
    1211: ("Leper Gnome - irradiated", 11, 10, 7.5, 8, 13, 11, 10, 7, 6, "Rusty Knife", 3, "1d4+1", "Piercing",
           "", 0, "", "Piercing", 0, 25, "Poison"),
    1115: ("Rockjaw Skullthumper - quarry brute", 13, 16, 9, 15, 10, 14, 6, 8, 6, "Club", 4, "1d8+2", "Bludgeoning",
           "Thrown Rock", 3, "1d4+2", "Bludgeoning", 15, 50, ""),
    1117: ("Rockjaw Bonesnapper - quick trogg", 12, 13, 9, 13, 14, 12, 6, 9, 6, "Bone Knife", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    6113: ("Vejrek - Frostmane warlord", 14, 38, 9, 16, 14, 15, 11, 12, 13, "Frost-bitten Axe", 5, "1d10+3", "Slashing",
           "Throwing Axe", 5, "1d6+3", "Slashing", 12, 200, "Cold"),
    1122: ("Frostmane Hideskinner - guard", 12, 14, 9, 14, 13, 13, 8, 10, 7, "Skinning Knife", 4, "1d6+2", "Slashing",
           "Thrown Spear", 3, "1d6+1", "Piercing", 12, 50, ""),
    1196: ("Ice Claw Bear - she-bear", 11, 19, 12, 16, 10, 14, 2, 12, 6, "Claws", 5, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1121: ("Frostmane Snowstrider - tracker", 12, 12, 12, 12, 15, 12, 9, 13, 7, "Spear", 4, "1d6+2", "Piercing",
           "Thrown Spear", 4, "1d6+2", "Piercing", 15, 50, ""),
    1131: ("Winter Wolf - pack hunter", 12, 13, 15, 13, 15, 12, 3, 12, 6, "Bite", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, "Cold"),
    1201: ("Snow Leopard - stalker", 13, 14, 15, 14, 16, 12, 3, 13, 6, "Claws", 5, "1d6+3", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1127: ("Elder Crag Boar - rampaging", 12, 22, 12, 16, 10, 15, 2, 9, 5, "Tusks", 5, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, ""),
    1116: ("Rockjaw Ambusher - lurker", 13, 12, 9, 12, 15, 12, 6, 10, 6, "Bone Knife", 4, "1d6+2", "Piercing",
           "Thrown Rock", 4, "1d4+2", "Bludgeoning", 15, 50, ""),
    1120: ("Frostmane Troll - outrider", 12, 14, 9, 14, 12, 13, 8, 10, 7, "Spear", 4, "1d6+2", "Piercing",
           "Thrown Spear", 3, "1d6+1", "Piercing", 12, 50, ""),
    1128: ("Young Black Bear - forager", 11, 16, 12, 15, 10, 14, 2, 11, 6, "Claws", 4, "1d6+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1123: ("Frostmane Headhunter - hunter", 12, 13, 9, 13, 14, 12, 8, 11, 7, "Hand Axe", 4, "1d6+2", "Slashing",
           "Throwing Axe", 4, "1d6+2", "Slashing", 12, 50, ""),
}

# (encounter id, zone, name, aggro (talk range for talkers), join, xp per player (first clear), dialogue node,
#  line for a character who already resolved it, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (10, 2, "Raiders at the Pass", 13, 30, 35, 0, "", [
        (G + 101, 1718, -6168.0, 135.9, 423.2, 0.0),
        (G + 102, 1718, -6166.2, 136.8, 423.1, 5.4),
        (G + 103, 1718, -6163.5, 130.5, 422.5, 0.8),
    ]),
    (11, 2, "Shimmer Ridge Vigil", 14, 30, 45, 0, "", [
        (G + 111, 1397, -5350.4, -221.8, 443.9, 5.8),
        (G + 112, 1397, -5337.2, -225.2, 440.5, 3.4),
        (G + 113, 1397, -5344.0, -233.0, 442.0, 1.6),
    ]),
    (12, 2, "The Grizzled Den", 14, 32, 50, 0, "", [
        (G + 121, 1137, -5436.1, -117.8, 347.8, 4.7),
        (G + 122, 1135, -5432.3, -134.6, 350.6, 1.9),
        (G + 123, 1134, -5444.0, -128.0, 348.5, 0.5),
    ]),
    (13, 2, "Old Icebeard", 14, 35, 60, 0, "", [
        (G + 131, 1271, -5656.0, -96.0, 419.2, 0.0),
    ]),
    (14, 2, "Fimble's Folk", 12, 30, 40, 0, "", [
        (G + 141, 6221, -5215.3, 519.8, 387.4, 3.1),
        (G + 142, 1211, -5220.0, 526.0, 387.5, 4.0),
        (G + 143, 1211, -5220.5, 514.5, 388.9, 2.3),
    ]),
    (15, 2, "Gol'Bolar Quarry", 14, 32, 45, 0, "", [
        (G + 151, 1115, -5648.4, -1685.1, 360.9, 3.1),
        (G + 152, 1117, -5670.2, -1676.5, 360.9, 0.2),
        (G + 153, 1117, -5670.0, -1693.0, 360.9, 0.6),
    ]),
    (16, 2, "Vejrek's War Camp", 12, 35, 65, 0, "", [
        (G + 161, 6113, -5782.5, 428.6, 426.6, 0.0),
        (G + 162, 1122, -5774.0, 437.0, 426.5, 5.5),
        (G + 163, 1122, -5773.2, 427.4, 426.6, 0.8),
    ]),
    (17, 2, "Ice Claw Den", 14, 30, 30, 0, "", [
        (G + 171, 1196, -5285.8, -75.1, 401.9, 3.9),
        (G + 172, 1196, -5291.0, -80.5, 401.5, 0.8),
    ]),
    (18, 2, "Snowstrider Hunt", 14, 32, 35, 0, "", [
        (G + 181, 1121, -5538.9, 517.2, 387.4, 1.6),
        (G + 182, 1121, -5563.0, 513.0, 381.9, 0.4),
        (G + 183, 1123, -5552.0, 522.0, 384.0, 4.7),
    ]),
]

ENCOUNTERS += [
    (19, 2, "Winter Wolves", 14, 30, 30, 0, "", [
        (G + 191, 1131, -5474.6, -761.8, 398.0, 2.0),
        (G + 192, 1131, -5479.0, -767.0, 398.0, 1.2),
    ]),
    (20, 2, "Stalked", 14, 30, 30, 0, "", [
        (G + 201, 1201, -5812.8, -917.8, 396.3, 0.4),
        (G + 202, 1201, -5807.0, -923.0, 396.3, 1.4),
    ]),
    (21, 2, "The Rampaging Boar", 15, 30, 35, 0, "", [
        (G + 211, 1127, -5657.9, -922.1, 414.2, 3.1),
    ]),
    (22, 2, "Trogg Trail", 13, 30, 30, 0, "", [
        (G + 221, 1116, -5736.8, -1888.8, 400.2, 1.5),
        (G + 222, 1116, -5731.0, -1882.0, 400.0, 2.5),
    ]),
    (23, 2, "Frostmane Outriders", 12, 30, 35, 0, "", [
        (G + 231, 1123, -5665.8, 755.5, 389.7, 4.7),
        (G + 232, 1120, -5660.0, 750.0, 389.5, 4.0),
    ]),
    (24, 2, "The Honey Thief", 13, 30, 35, 0, "", [
        (G + 241, 1128, -6070.2, -261.3, 430.0, 1.0),
    ]),
]

START = dialogue_dunmorogh.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_dunmorogh.DIALOGUE
DIALOGUE_SETTINGS = dialogue_dunmorogh.SETTINGS

CLEAR_TEXT = ("Dun Morogh is quiet at last. Two roads lead on: east through the North Gate pass to Loch Modan, and up "
              "the mountain to the Gates of Ironforge, where Dark Iron banners hang.")
