"""Elwynn Forest content (SPOILERS): stat blocks and encounters. Folded into tools/coldridge.py's tables and turned
into SQL by tools/make_world_sql.py.

The story: with the king away and the Lady's court rotten, Stormwind's own forest has gone wild. The Defias
Brotherhood - the unpaid stonemasons and everyone who has joined them since - rob the roads; Hogger's Riverpaw gnolls
raid the farms on the western edge; the kobolds dig in Fargodeep and Jasperlode and want their candles left alone; the
murlocs of Crystal Lake and Stone Cairn Lake have come up the streams; and the rogue wizards who left the Tower of
Azora sell their spells to anyone.

The second level-5 zone (like the Arathi Highlands and the Searing Gorge): it lies past Stormwind, and clearing it is
exactly one level from 5 (7500 XP: the encounters 6000, the quests 1500 - tools/quests_elwynn.py). Sixteen
encounters, eight of them conversations (tools/dialogue_elwynn.py). Leaders
stand on stock spawn points of their own kind, companions on theirs or a few metres off. Stat blocks are sized for a
solo level-5 character: rank and file about CR 1/2 - 1, the named ones CR 2 - 3. Goldshire is the town (townsfolk
ELWYNN_ROLES in tools/townsfolk.py); Northshire Abbey, the Eastvale camp and the Westbrook garrison talk too.
"""
import dialogue_elwynn

G = 9000000                     # CUSTOM_GUID; Elwynn spawns are G + 1301..1399

# the forest's box, for its treats (Stormwind City is cut out of it: make_treats_sql.py)
BOX = (-10120, -8650, -1350, 950)

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # kobolds
    475: ("Kobold Tunneler", 12, 16, 9, 10, 15, 12, 8, 9, 8, "Pick", 4, "1d6+2", "Piercing",
          "Thrown Rock", 4, "1d4+2", "Bludgeoning", 12, 50, ""),
    40: ("Kobold Miner", 12, 18, 9, 12, 14, 13, 8, 9, 8, "Mining Pick", 4, "1d8+2", "Piercing",
         "", 0, "", "Piercing", 0, 50, ""),
    476: ("Kobold Geomancer - a kobold hedge-mage", 11, 16, 9, 8, 13, 12, 13, 11, 9, "Candle-Staff", 2, "1d6",
          "Bludgeoning", "Fire Bolt", 4, "2d6", "Fire", 18, 75, ""),
    79: ("Narg the Taskmaster - Fargodeep's boss", 14, 34, 9, 15, 13, 14, 9, 10, 11, "Whip-Pick", 5, "1d10+3",
         "Piercing", "", 0, "", "Piercing", 0, 200, ""),
    # Riverpaw gnolls
    448: ("Hogger - the Riverpaw's chieftain", 14, 66, 9, 18, 12, 17, 7, 11, 9, "Claws", 6, "2d6+4", "Slashing",
          "", 0, "", "Slashing", 0, 450, ""),
    478: ("Riverpaw Outrunner", 13, 22, 9, 14, 14, 13, 8, 11, 8, "Spear", 4, "1d8+2", "Piercing",
          "Javelin", 4, "1d6+2", "Piercing", 18, 75, ""),
    97: ("Riverpaw Runt", 12, 13, 9, 11, 14, 11, 7, 10, 7, "Club", 3, "1d6+1", "Bludgeoning",
         "", 0, "", "Bludgeoning", 0, 25, ""),
    100: ("Gruff Swiftbite - a Riverpaw pack leader", 14, 40, 9, 16, 14, 15, 9, 12, 11, "Bone Axe", 5, "1d10+3",
          "Slashing", "Javelin", 5, "1d6+3", "Piercing", 18, 200, ""),
    472: ("Fedfennel - a Riverpaw raider", 13, 38, 9, 16, 13, 15, 8, 11, 9, "Great Club", 5, "1d10+3",
          "Bludgeoning", "", 0, "", "Bludgeoning", 0, 200, ""),
    # murlocs
    732: ("Murloc Lurker", 13, 18, 9, 12, 15, 12, 8, 10, 7, "Spear", 4, "1d6+2", "Piercing",
          "", 0, "", "Piercing", 0, 50, ""),
    46: ("Murloc Forager", 12, 16, 9, 11, 14, 12, 8, 10, 7, "Claw", 4, "1d6+2", "Slashing",
         "", 0, "", "Slashing", 0, 50, ""),
    735: ("Murloc Streamrunner - a tidecaller", 13, 22, 9, 10, 15, 12, 10, 13, 9, "Coral Knife", 4, "1d4+2",
          "Piercing", "Harpoon", 4, "1d8+2", "Piercing", 18, 100, "Cold"),
    285: ("Murloc", 12, 13, 9, 11, 14, 11, 7, 9, 7, "Claw", 3, "1d6+1", "Slashing",
          "", 0, "", "Slashing", 0, 25, ""),
    # the Defias
    99: ("Morgaine the Sly - a Defias spymistress", 15, 40, 9, 11, 17, 13, 14, 13, 15, "Stiletto", 6, "1d6+3",
         "Piercing", "Hand Crossbow", 6, "1d6+3", "Piercing", 24, 200, ""),
    94: ("Defias Cutpurse", 13, 18, 9, 11, 15, 12, 10, 10, 10, "Dagger", 4, "1d4+2", "Piercing",
         "", 0, "", "Piercing", 0, 50, ""),
    61: ("Thuros Lightfingers - a Defias road-captain", 15, 40, 9, 13, 16, 14, 11, 12, 12, "Twin Shortswords", 5,
         "1d6+3", "Slashing", "", 0, "", "Slashing", 0, 200, ""),
    474: ("Defias Rogue Wizard - a spell for hire", 12, 22, 9, 9, 13, 12, 16, 11, 12, "Staff", 2, "1d6",
          "Bludgeoning", "Frost Bolt", 5, "2d8", "Cold", 18, 100, ""),
    103: ("Garrick Padfoot - a Defias in the vineyards", 14, 36, 9, 14, 15, 14, 10, 11, 11, "Shortsword", 5, "1d6+3",
          "Piercing", "Thrown Knife", 5, "1d4+3", "Piercing", 12, 150, ""),
    38: ("Defias Thug", 12, 16, 9, 13, 12, 12, 8, 9, 8, "Cudgel", 3, "1d8+1", "Bludgeoning",
         "", 0, "", "Bludgeoning", 0, 50, ""),
    # beasts
    471: ("Mother Fang - the spider queen of Jasperlode", 13, 50, 9, 15, 16, 14, 2, 11, 4, "Bite", 5, "1d10+3",
          "Piercing", "Web", 5, "1d4", "Bludgeoning", 12, 300, "Poison"),
    43: ("Mine Spider", 13, 18, 9, 11, 15, 12, 2, 10, 3, "Bite", 4, "1d6+2", "Piercing",
         "", 0, "", "Piercing", 0, 50, "Poison"),
    330: ("Princess - the prize sow of Brackwell", 13, 50, 9, 18, 10, 17, 2, 10, 6, "Tusks", 6, "2d6+4", "Piercing",
          "", 0, "", "Piercing", 0, 250, ""),
    390: ("Porcine Entourage", 12, 18, 9, 14, 10, 13, 2, 9, 5, "Tusks", 4, "1d6+2", "Piercing",
          "", 0, "", "Piercing", 0, 50, ""),
    118: ("Prowler", 13, 22, 12, 13, 15, 12, 3, 12, 6, "Bite", 4, "1d8+2", "Piercing",
          "", 0, "", "Piercing", 0, 75, ""),
    1922: ("Gray Forest Wolf", 13, 18, 12, 12, 15, 12, 3, 12, 6, "Bite", 4, "1d6+2", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    822: ("Young Forest Bear", 12, 30, 9, 16, 10, 15, 2, 12, 6, "Claws", 5, "1d8+3", "Slashing",
          "", 0, "", "Slashing", 0, 100, ""),
}

VENOM = {471: (13, "2d6"), 43: (11, "1d6")}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (190, 13, "Fargodeep's Mouth", 13, 28, 320, 0, "", [
        (G + 1301, 475, -9834.0, 188.5, 22.7, 0.0),
        (G + 1302, 475, -9837.0, 191.5, 22.7, 0.0),
        (G + 1303, 40, -9838.0, 184.5, 22.7, 0.0),
    ]),
    (191, 13, "Narg the Taskmaster", 12, 28, 360, 0, "", [
        (G + 1306, 79, -9733.4, 114.8, 24.4, 0.0),
        (G + 1307, 40, -9737.8, 136.1, 19.2, 0.0),
        (G + 1308, 40, -9729.4, 118.8, 24.4, 0.0),
    ]),
    (192, 13, "Hogger", 14, 30, 640, 0, "", [
        (G + 1311, 448, -10107.2, 617.8, 38.1, 0.0),
        (G + 1312, 478, -10103.2, 621.8, 38.1, 0.0),
        (G + 1313, 478, -10111.2, 621.8, 38.1, 0.0),
    ]),
    (193, 13, "Gruff Swiftbite's Pack", 12, 28, 360, 0, "", [
        (G + 1316, 100, -10017.0, 654.1, 37.3, 0.0),
        (G + 1317, 97, -9996.7, 665.2, 36.6, 0.0),
        (G + 1318, 97, -10013.0, 658.1, 37.3, 0.0),
    ]),
    (194, 13, "Fedfennel's Raiders", 13, 28, 360, 0, "", [
        (G + 1321, 472, -8978.2, -829.3, 70.2, 0.0),
        (G + 1322, 478, -8996.4, -817.7, 69.6, 0.0),
        (G + 1323, 97, -8974.2, -833.3, 70.2, 0.0),
    ]),
    (195, 13, "The Stone Cairn Murlocs", 13, 28, 360, 0, "", [
        (G + 1326, 732, -9244.2, -1212.0, 72.5, 0.0),
        (G + 1327, 46, -9263.4, -1218.5, 71.9, 0.0),
        (G + 1328, 46, -9240.2, -1216.0, 72.5, 0.0),
    ]),
    (196, 13, "The Crystal Lake Tidecaller", 12, 28, 360, 0, "", [
        (G + 1331, 735, -9411.5, -324.3, 59.0, 0.0),
        (G + 1332, 285, -9415.5, -320.3, 59.0, 0.0),
        (G + 1333, 285, -9407.5, -328.3, 59.0, 0.0),
    ]),
    (197, 13, "Morgaine the Sly", 12, 28, 360, 0, "", [
        (G + 1336, 99, -9437.8, 466.2, 53.3, 0.0),
        (G + 1337, 94, -9436.6, 469.2, 53.3, 0.0),
        (G + 1338, 94, -9440.5, 464.1, 53.3, 0.0),
    ]),
    (198, 13, "Thuros's Ambush", 13, 28, 360, 0, "", [
        (G + 1341, 61, -9326.4, 543.3, 75.0, 0.0),
        (G + 1342, 94, -9322.4, 547.3, 75.0, 0.0),
        (G + 1343, 94, -9330.4, 539.3, 75.0, 0.0),
    ]),
    (199, 13, "The Rogue Wizards", 12, 28, 360, 0, "", [
        (G + 1346, 474, -9154.2, -1011.4, 70.6, 0.0),
        (G + 1347, 474, -9150.2, -1015.4, 70.6, 0.0),
    ]),
    (200, 13, "Mother Fang", 13, 28, 480, 0, "", [
        (G + 1351, 471, -9051.8, -621.3, 53.6, 0.0),
        (G + 1352, 43, -9048.8, -616.7, 53.0, 0.0),
        (G + 1353, 43, -9055.8, -617.3, 53.6, 0.0),
    ]),
    (201, 13, "The Jasperlode Geomancer", 13, 28, 320, 0, "", [
        (G + 1356, 476, -9257.2, -711.8, 66.3, 0.0),
        (G + 1357, 40, -9268.7, -703.3, 63.2, 0.0),
        (G + 1358, 40, -9252.5, -715.8, 62.9, 0.0),
    ]),
    (202, 13, "Princess", 13, 28, 360, 0, "", [
        (G + 1361, 330, -9785.2, -880.6, 39.7, 0.0),
        (G + 1362, 390, -9781.2, -881.6, 39.6, 0.0),
        (G + 1363, 390, -9789.2, -876.6, 39.7, 0.0),
    ]),
    (203, 13, "The Prowler Pack", 14, 28, 320, 0, "", [
        (G + 1366, 118, -9817.2, -1250.8, 36.3, 0.0),
        (G + 1367, 118, -9813.2, -1246.8, 36.3, 0.0),
        (G + 1368, 1922, -9821.2, -1254.8, 36.3, 0.0),
    ]),
    (204, 13, "Garrick Padfoot", 12, 28, 360, 0, "", [
        (G + 1371, 103, -9055.8, -460.9, 72.7, 0.0),
        (G + 1372, 38, -9052.5, -456.9, 72.8, 0.0),
        (G + 1373, 38, -9061.9, -464.4, 72.6, 0.0),
    ]),
    (205, 13, "The Bears of Brackwell", 13, 28, 320, 0, "", [
        (G + 1376, 822, -9780.6, -553.3, 33.6, 0.0),
        (G + 1377, 822, -9776.6, -549.3, 33.6, 0.0),
    ]),
]

START = dialogue_elwynn.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_elwynn.DIALOGUE
DIALOGUE_SETTINGS = dialogue_elwynn.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text)
ZONE = (13, "Elwynn Forest", 5, "12", "A farmer is nailing boards over his windows by the road. He looks up as you pass: "
        "\"Elwynn's not the safe old forest it was, friend. Defias on the roads, gnolls at the farms. You look a bit "
        "green for it.\"")
CLEAR_TEXT = ("Elwynn Forest is quieter. The roads are walkable again, and Goldshire sleeps with its shutters open. "
              "Beyond the forest, the roads to Westfall, Redridge and Duskwood are still closed.")
CLOSED = [
    (14, "Westfall", 99, "40", "A Stormwind soldier at the bridge shakes her head: \"Westfall's closed. Defias country "
     "now, all of it. Nobody goes over till the Marshal says.\""),
    (15, "Redridge Mountains", 99, "44", "The road to Lakeshire is barred by a wagon and two nervous militiamen. "
     "\"Orcs in the hills, friend. Lakeshire's shut till they're dealt with.\""),
    (16, "Duskwood", 99, "10", "Where the road enters the dark trees, a Night Watch sign: DUSKWOOD - CLOSED. "
     "Someone has scratched underneath it: 'and for good reason'."),
]
