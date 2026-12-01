"""Stormwind content (SPOILERS): stat blocks, the city's encounters, and who stays in the city. Folded into
tools/coldridge.py's tables and turned into SQL by tools/make_world_sql.py.

The story: King Varian has sailed north to the war, and Prince Anduin has been sent to Theramore "for his safety".
Stormwind is held by Lady Katrana Prestor, who has made herself Lord Protector - and who is not what she seems: the
Royal Guard has been dismissed and the Keep is full of black-clad "Blackwing" soldiers who are not quite human
either. The city is coming apart under her: the Stonemasons' Guild, never paid for rebuilding the city, picket the
Cathedral; Lord Lescovar sells the Defias the Keep's secrets; the Stockade has been broken open; warlocks deal in the
cellar of the Slaughtered Lamb; SI:7 works against the Lady from Old Town; dwarves who fled Ironforge's regency camp
in the Dwarven District; and a Dark Iron envoy has come from Moira Thaurissan to make the two regencies friends.

The level-4 city, after Ironforge (the Deeprun Tram joins them): clearing it is exactly one level from 4 (3800 XP:
the encounters 3040, the quests 760 - tools/quests_stormwind.py).
Fourteen encounters, nine of them conversations (tools/dialogue_stormwind.py). Most of the stock city is cleared out
(KEEP says who stays: the inns, the bankers, the merchants who have a shop, the clergy, a few nobles and scholars, the
Dwarven District, SI:7's master, the gryphon master, a dozen City Guards); the townsfolk system makes the rest talk
(STORMWIND_ROLES in tools/townsfolk.py). Treats sit where the cleared-out NPCs stood ("gone:" anchors). Spawns stand
where stock NPCs stood, or a few metres off. Stat blocks are sized for a solo level-4 character: rank and file about
CR 1/2 - 1, the Lady CR 3.
"""
import dialogue_stormwind

G = 9000000                     # CUSTOM_GUID; Stormwind spawns are G + 1201..1299

# the city's box: the walls, the canals, the Keep and the harbour (the road outside the gate is Elwynn's)
CITY_BOX = (-9120, -8250, 260, 1450)

# stock NPCs who stay (entries): everyone else in CITY_BOX goes (make_world_sql.py city_sql)
KEEP = [
    6740, 1305, 1311, 1327, 1328,           # Innkeeper Allison; the Blue Recluse's barmen; the Pig and Whistle's Langstons
    2455, 2456, 2457,                       # the Burnsides, bankers
    1285, 1287, 1289, 1323, 1341, 1297, 1298, 1314, 1319, 1313, 1320,   # the merchants with a shop (tools/shops.py)
    1284, 1212, 7917, 1444, 5042,           # Archbishop Benedictus, Bishop Farthing, Brother Sarno, Brother Kristoff,
                                            # Nurse Lillian (the Cathedral)
    2285, 1440, 2504, 1646,                 # Count Ridgewell; the librarians Sheaf and Tovald; Baros Alexston, architect
    5413, 1416, 5384, 656, 5512, 5509, 5510,    # the Dwarven District (and the dwarves' smiths and gunsmith)
    332,                                    # Master Mathias Shaw, SI:7
    2708, 5694, 1309, 1312,                 # Archmage Malin, High Sorcerer Andromath; the Larsons' robes, Cailen's wands
    483, 482, 1302, 1303, 1432, 1301, 279, 2198,    # the Trade District's folk: cheese, flowers, wine, the crier
    352,                                    # Dungar Longdrink, gryphon master
    2795, 1325, 1395,                       # Old Town: Lenny "Fingers" McCoy, Jasper Fel, Ol' Beasley
    26548, 28650,                           # the harbour's dockmasters
]
# City Guards who stay (guids): a dozen, at the gate, the squares and the canals - the Lady's men, or so she thinks
KEEP_GUARDS = [79861, 79864, 79669, 79674, 79687, 79704, 79730, 79732, 189, 190, 19272, 2473, 79840]

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # the Lady's court
    1749: ("Lady Katrana Prestor - the Lord Protector (and something older)", 16, 60, 9, 16, 14, 16, 16, 15, 18,
           "Talon-Ringed Hand", 6, "1d8+4", "Slashing", "Shadowflame", 6, "2d8", "Fire", 18, 450, "Fire"),
    12416: ("Blackwing Legionnaire - the Lady's guard", 15, 26, 9, 16, 11, 15, 9, 11, 9, "Glaive", 5, "1d10+3",
            "Slashing", "", 0, "", "Slashing", 0, 100, "Fire"),
    12420: ("Blackwing Mage - the Lady's sorcerer", 12, 22, 9, 9, 13, 13, 16, 12, 12, "Staff", 2, "1d6", "Bludgeoning",
            "Fire Bolt", 5, "2d8", "Fire", 18, 100, "Fire"),
    1754: ("Lord Gregor Lescovar - a noble selling secrets", 12, 18, 9, 9, 13, 11, 14, 12, 15, "Rapier", 4, "1d8+3",
           "Piercing", "", 0, "", "Piercing", 0, 50, ""),
    1755: ("Marzon the Silent Blade - a Defias assassin", 15, 40, 9, 12, 17, 14, 12, 13, 10, "Poisoned Blades", 6,
           "1d8+5", "Piercing", "Throwing Knife", 6, "2d4+3", "Piercing", 12, 200, "Poison"),
    # the Stonemasons and the Stockade
    1715: ("Defias Insurgent - a stonemason with a grievance", 13, 24, 9, 15, 12, 14, 10, 11, 12, "Mason's Maul", 5,
           "1d12+4", "Bludgeoning", "Thrown Brick", 5, "1d4+4", "Bludgeoning", 12, 100, ""),
    1711: ("Defias Convict - a picketing labourer", 12, 16, 9, 13, 12, 13, 9, 10, 9, "Pickaxe", 4, "1d8+3",
           "Piercing", "", 0, "", "Piercing", 0, 50, ""),
    1696: ("Targorr the Dread - the Stockade's worst", 14, 45, 9, 17, 11, 16, 8, 10, 10, "Chained Axe", 6, "2d12+3",
           "Slashing", "", 0, "", "Slashing", 0, 200, ""),
    1708: ("Defias Inmate - a loose prisoner", 12, 16, 9, 13, 12, 12, 9, 9, 9, "Shiv", 4, "1d6+3", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    1707: ("Defias Captive - a loose prisoner", 11, 14, 9, 12, 12, 12, 9, 9, 9, "Manacles", 4, "1d6+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, ""),
    1716: ("Bazil Thredd - Defias ringleader in the canals", 14, 36, 9, 13, 16, 14, 13, 12, 14, "Shortsword", 6,
           "1d8+5", "Piercing", "Hand Crossbow", 6, "1d8+5", "Piercing", 24, 150, ""),
    1717: ("Hamhock - Bazil's muscle", 12, 34, 9, 17, 9, 16, 7, 9, 8, "Fists Like Hams", 6, "1d10+5", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, ""),
    # the Slaughtered Lamb
    1729: ("Defias Evoker - a shadow-dealer of the Lamb", 12, 24, 9, 9, 13, 13, 16, 12, 13, "Dagger", 4, "1d4+3",
           "Piercing", "Shadow Bolt", 6, "3d8", "Necrotic", 18, 125, ""),
    1726: ("Defias Magician - the Lamb's apprentice", 12, 20, 9, 9, 13, 12, 15, 11, 11, "Dagger", 4, "1d4+3",
           "Piercing", "Fire Bolt", 5, "3d6", "Fire", 18, 75, ""),
    # SI:7, the dwarves, the envoy
    6946: ("Renzik \"The Shiv\" - SI:7 operative", 16, 40, 9, 11, 18, 14, 13, 14, 12, "Twin Daggers", 6, "1d4+4",
           "Piercing", "Throwing Knife", 6, "1d4+4", "Piercing", 12, 200, ""),
    1091: ("Mountaineer Gravelgaw - a refugee from Ironforge", 15, 26, 9, 15, 12, 15, 10, 12, 10, "Axe", 5, "1d8+4",
           "Slashing", "Rifle", 5, "1d10+3", "Piercing", 30, 75, "Poison"),
    1090: ("Mountaineer Wallbang - a refugee from Ironforge", 14, 22, 9, 14, 12, 14, 9, 11, 9, "Hammer", 5, "1d8+4",
           "Bludgeoning", "Rifle", 5, "1d10+3", "Piercing", 30, 50, "Poison"),
    1089: ("Mountaineer Cobbleflint - a refugee from Ironforge", 14, 22, 9, 14, 12, 14, 9, 11, 9, "Axe", 5, "1d8+4",
           "Slashing", "Rifle", 5, "1d10+3", "Piercing", 30, 50, "Poison"),
    6212: ("Dark Iron Agent - Moira's envoy", 15, 30, 9, 14, 12, 15, 14, 12, 15, "Ornate Hammer", 5, "1d10+4",
           "Bludgeoning", "Fire Bolt", 5, "3d6", "Fire", 18, 150, "Fire"),
    1720: ("Bruegal Ironknuckle - the envoy's bodyguard", 15, 40, 9, 17, 10, 16, 8, 10, 8, "Iron Knuckles", 6,
           "1d12+5", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 150, "Fire"),
    # the harbour, the canals, the Mage Quarter, the Pig and Whistle
    1732: ("Defias Squallshaper - a sea-witch wrecking the harbour", 12, 26, 9, 9, 13, 13, 15, 14, 12, "Belaying Pin",
           3, "1d6+2", "Bludgeoning", "Frost Bolt", 5, "2d10", "Cold", 18, 100, "Cold"),
    1725: ("Defias Watchman - a harbour wrecker", 14, 22, 9, 14, 12, 13, 9, 11, 9, "Cutlass", 4, "1d6+3", "Slashing",
           "Crossbow", 4, "1d8+2", "Piercing", 24, 60, ""),
    3581: ("Sewer Beast - something big from the canals", 13, 60, 6, 18, 10, 16, 3, 10, 5, "Crushing Jaws", 6,
           "2d8+3", "Piercing", "", 0, "", "Piercing", 0, 300, ""),
    6492: ("Rift Spawn - a thing from the Mage Quarter's rift", 13, 30, 6, 12, 14, 14, 6, 10, 6, "Unmaking Touch", 5,
           "3d6+2", "Necrotic", "", 0, "", "Necrotic", 0, 110, "Necrotic,Poison,Psychic"),
    6090: ("Bartleby - a very large drunk", 11, 22, 9, 16, 8, 16, 8, 8, 10, "Haymaker", 5, "1d8+5", "Bludgeoning",
           "Thrown Tankard", 4, "2d4+3", "Bludgeoning", 12, 75, ""),
    6089: ("Harry Burlguard - an old soldier with a temper", 13, 30, 9, 15, 11, 14, 10, 12, 11, "Cudgel", 5, "1d10+4",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 100, ""),
}

VENOM = {1755: (13, "1d8")}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (170, 12, "The Lord Protector", 12, 30, 360, 0, "", [
        (G + 1201, 1749, -8441.4, 333.1, 122.7, 2.23),         # where the king stood
        (G + 1202, 12416, -8445.0, 348.2, 120.9, 4.91),
        (G + 1203, 12416, -8434.8, 321.0, 121.3, 1.89),
    ]),
    (171, 12, "The War Room", 13, 28, 240, 0, "", [
        (G + 1211, 12420, -8402.0, 276.8, 121.0, 0.43),
        (G + 1212, 12416, -8394.0, 281.8, 121.0, 3.73),
        (G + 1213, 12416, -8411.0, 302.3, 120.9, 2.22),
    ]),
    (172, 12, "Lescovar's Garden", 12, 30, 240, 0, "", [
        (G + 1221, 1754, -8334.0, 394.7, 122.4, 2.60),
        (G + 1222, 1755, -8338.2, 399.0, 122.3, 5.35),         # in the hedges
    ]),
    (173, 12, "The Stonemasons' Picket", 12, 28, 224, 0, "", [
        (G + 1231, 1715, -8549.7, 720.2, 101.7, 2.53),
        (G + 1232, 1711, -8554.5, 719.0, 102.2, 2.53),
        (G + 1233, 1711, -8546.8, 723.0, 101.7, 2.53),
    ]),
    (174, 12, "The Stockade Breakout", 13, 28, 240, 0, "", [
        (G + 1241, 1696, -8799.6, 828.4, 97.8, 0.97),
        (G + 1242, 1708, -8785.0, 826.6, 97.8, 0.82),
        (G + 1243, 1707, -8791.2, 836.4, 97.6, 6.11),
    ]),
    (175, 12, "Bazil's Canal Crew", 12, 28, 208, 0, "", [
        (G + 1251, 1716, -8615.0, 707.0, 97.0, 3.18),
        (G + 1252, 1717, -8612.0, 710.0, 97.0, 3.18),
    ]),
    (176, 12, "The Slaughtered Lamb", 12, 28, 224, 0, "", [
        (G + 1261, 1729, -8983.0, 1041.5, 101.5, 4.66),
        (G + 1262, 1726, -8984.0, 1025.5, 101.6, 0.28),
    ]),
    (177, 12, "SI:7's Offer", 12, 28, 160, 0, "", [
        (G + 1271, 6946, -8818.4, 362.5, 109.5, 5.27),
    ]),
    (178, 12, "The Ironforge Refugees", 12, 28, 160, 0, "", [
        (G + 1281, 1091, -8430.0, 695.1, 96.4, 5.06),
        (G + 1282, 1090, -8428.2, 695.1, 96.3, 4.5),
        (G + 1283, 1089, -8435.3, 694.7, 96.3, 5.5),
    ]),
    (179, 12, "Something in the Canals", 13, 28, 240, 0, "", [
        (G + 1286, 3581, -8714.2, 800.6, 97.8, 3.44),
    ]),
    (180, 12, "The Dark Iron Envoy", 12, 28, 216, 0, "", [
        (G + 1291, 6212, -8562.8, 369.7, 108.6, 0.47),
        (G + 1292, 1720, -8558.0, 374.0, 108.6, 0.47),
    ]),
    (181, 12, "The Harbour Wreckers", 13, 28, 176, 0, "", [
        (G + 1294, 1732, -8365.6, 1146.7, 18.3, 1.23),
        (G + 1295, 1725, -8361.0, 1150.0, 18.3, 1.23),
        (G + 1296, 1725, -8369.0, 1151.0, 18.3, 1.23),
    ]),
    (182, 12, "The Rift in the Mage Quarter", 13, 28, 176, 0, "", [
        (G + 1297, 6492, -9110.9, 830.7, 97.6, 3.32),
        (G + 1298, 6492, -9098.4, 832.9, 97.7, 6.14),
    ]),
    (183, 12, "The Pig and Whistle", 12, 28, 176, 0, "", [
        (G + 1206, 6090, -8604.5, 389.9, 102.9, 5.67),
        (G + 1207, 6089, -8612.8, 383.6, 102.9, 1.22),
    ]),
]

START = dialogue_stormwind.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_stormwind.DIALOGUE
DIALOGUE_SETTINGS = dialogue_stormwind.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text)
ZONE = (12, "Stormwind City", 4, "1519", "The gate guards wear the Lady's black and gold. \"The Lord Protector welcomes "
        "all visitors,\" one recites. Under his breath: \"Turn round, if you've any sense. This city eats the green "
        "ones.\"")
CLEAR_TEXT = ("Stormwind has had its reckoning. The Lady's court is broken or bargained with, and the city breathes "
              "again. Through the gate, the road runs on into Elwynn Forest.")
CLOSED = []
