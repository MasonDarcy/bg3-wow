"""Thunder Bluff content (SPOILERS): stat blocks, the city's encounters, its lair, its rewards. Folded into
tools/coldridge.py's tables and turned into SQL by tools/make_world_sql.py (the endgame parts by tools/endgame.py).

The second endgame capital, for a level-6 party (no XP: REWARDS pay instead; see tools/undercity.py). On Kalimdor
(map 1): the portal keeper in Stormwind sends a party to the bank on the central rise, where a second keeper, a
graveyard and a Brother Marrow wait.

The story: the tauren are the most honourable of the Horde, and Cairne Bloodhoof, their High Chieftain, would sooner
talk than fight - but the Grimtotem clan, led by the crone Magatha on the Elder Rise, have been feeding him lies about
an Alliance war on Mulgore, and Cairne has called his braves to arms. Outsiders on the mesas are spies by definition.
The way to Cairne is easier for a party that has dealt with his son Baine (who keeps the war drums), with Magatha (who
has a poison in mind for the chieftain's enemies, and perhaps for the chieftain), and who finds the wind-totem that calms
the gales off the mesa (LAIR `stop`). Around them: the Bluffwatchers, the hunters of the Hunter Rise, the Stonehoof forge,
the Arch Druid on his lift, a Forsaken apothecary hiding in the Pools of Vision, and the wind rider roost.

Fourteen encounters, seven of them conversations (tools/dialogue_thunderbluff.py). The whole stock city is cleared out.
Stat blocks sized like the Undercity's: rank and file about CR 2, lieutenants CR 4, the chieftain CR 6 with a legendary
action a round whatever the party, and his lair.
"""
import dialogue_thunderbluff

G = 9000000                     # CUSTOM_GUID; Thunder Bluff spawns are G + 1501..1599
MAP = 1                         # Kalimdor

# the city's box: the four rises (the plains below are Mulgore's, a closed zone)
CITY_BOX = (-1500, -850, -200, 450)
KEEP = []
KEEP_GUARDS = []
UNDEAD = [3419]                 # the Forsaken apothecary

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    3057: ("Cairne Bloodhoof - High Chieftain of the tauren", 18, 110, 9, 22, 10, 20, 12, 16, 18, "Runespear", 9,
           "2d10+6", "Piercing", "", 0, "", "Piercing", 0, 1100, ""),
    3083: ("Honor Guard - the chieftain's own braves", 17, 45, 9, 18, 11, 16, 9, 12, 10, "Glaive", 7, "1d10+5",
           "Slashing", "", 0, "", "Slashing", 0, 250, ""),
    2993: ("Baine Bloodhoof - the chieftain's son", 17, 70, 9, 19, 11, 17, 11, 14, 15, "Runed Mace", 8, "2d8+4",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 500, ""),
    3084: ("Bluffwatcher - a tauren guard of the mesas", 16, 40, 9, 18, 11, 16, 9, 12, 10, "Halberd", 7, "1d12+6",
           "Slashing", "Throwing Axe", 7, "2d6+4", "Slashing", 12, 225, ""),
    6746: ("Innkeeper Pala - keeper of the rise's hearth", 11, 30, 9, 14, 10, 14, 11, 14, 14, "Ladle", 3, "1d6+2",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 100, ""),
    2998: ("Karn Stonehoof - master smith", 15, 63, 9, 19, 10, 17, 11, 12, 10, "Forge Hammer", 8, "3d6+6",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 400, "Fire"),
    3424: ("Thunderhawk Cloudscraper - a great storm bird", 13, 46, 12, 15, 15, 14, 2, 12, 6, "Talons", 6, "2d10+3",
           "Slashing", "Thunder Screech", 6, "3d6+1", "Thunder", 9, 250, "Lightning"),
    4117: ("Cloud Serpent - a winged serpent of the heights", 13, 34, 12, 13, 16, 12, 2, 12, 6, "Bite", 6, "2d8+3",
           "Piercing", "Lightning Breath", 6, "3d6+1", "Lightning", 12, 200, "Lightning"),
    10086: ("Hesuwa Thunderhorn - huntress of the Hunter Rise", 15, 63, 12, 13, 18, 14, 11, 16, 12, "Spear", 8,
            "2d8+5", "Piercing", "Longbow", 8, "2d8+5", "Piercing", 30, 400, ""),
    3042: ("Sark Ragetotem - a warrior of the Hunter Rise", 17, 52, 9, 18, 11, 16, 9, 11, 9, "Greataxe", 7, "1d12+6",
           "Slashing", "", 0, "", "Slashing", 0, 300, ""),
    3041: ("Torm Ragetotem - Sark's brother", 16, 45, 9, 18, 11, 15, 9, 11, 9, "Mace", 7, "1d8+6", "Bludgeoning",
           "Throwing Axe", 7, "1d6+5", "Slashing", 12, 250, ""),
    3419: ("Apothecary Zamah - a Forsaken among the tauren", 12, 52, 9, 9, 14, 12, 17, 13, 12, "Scalpel", 5, "2d4+2",
           "Piercing", "Plague Flask", 7, "5d6", "Poison", 15, 400, "Poison,Necrotic"),
    5769: ("Arch Druid Hamuul Runetotem - leader of the druids", 15, 69, 9, 14, 12, 15, 13, 18, 14, "Gnarled Staff", 6,
           "1d8+3", "Bludgeoning", "Moonfire", 7, "3d8", "Radiant", 18, 450, ""),
    11912: ("Grimtotem Brute - a clansman of Magatha's", 15, 45, 9, 18, 10, 16, 8, 10, 8, "Totem Club", 7, "2d8+4",
            "Bludgeoning", "", 0, "", "Bludgeoning", 0, 300, ""),
    7727: ("Grimtotem Shaman - a storm-caller of Magatha's", 13, 36, 9, 12, 12, 13, 11, 16, 12, "Staff", 5, "1d6+3",
           "Bludgeoning", "Lightning Bolt", 7, "3d6+2", "Lightning", 18, 250, ""),
    4046: ("Magatha Grimtotem - Elder Crone of the Grimtotem", 15, 75, 9, 12, 12, 14, 15, 18, 16, "Ritual Knife", 6,
           "1d6+4", "Piercing", "Earth Shock", 7, "3d8+2", "Thunder", 18, 500, "Poison"),
    2995: ("Tal - the wind rider master", 14, 45, 9, 15, 15, 14, 10, 14, 11, "Spear", 7, "2d8+5", "Piercing",
           "Javelin", 7, "2d6+5", "Piercing", 18, 300, ""),
    2224: ("Wind Rider - a winged, scorpion-tailed mount", 13, 34, 12, 16, 14, 14, 3, 12, 6, "Stinger", 6, "2d8+3",
           "Piercing", "", 0, "", "Piercing", 0, 225, ""),
}

VENOM = {4046: (14, "2d6"), 2224: (12, "1d6")}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    # ---- the central rise
    (223, 19, "The Bluffwatchers' Post", 13, 28, 0, 0, "", [
        (G + 1501, 3084, -1289.0, 144.0, 130.3, 4.70),
        (G + 1502, 3084, -1283.0, 139.0, 130.3, 4.20),
        (G + 1503, 3084, -1293.0, 137.0, 130.3, 5.20),
    ]),
    (224, 19, "Pala's Hearth", 12, 28, 0, 0, "", [
        (G + 1506, 6746, -1300.2, 38.1, 129.0, 0.30),
    ]),
    (225, 19, "The Stonehoof Forge", 12, 28, 0, 0, "", [
        (G + 1511, 2998, -1233.4, 106.2, 129.4, 2.30),
    ]),
    # ---- the Hunter Rise
    (226, 19, "The Cloud Serpent Roost", 13, 28, 0, 0, "", [
        (G + 1516, 3424, -1342.0, -128.0, 160.3, 1.60),
        (G + 1517, 4117, -1338.5, -125.7, 160.3, 1.90),
        (G + 1518, 4117, -1348.3, -127.1, 159.0, 1.20),
    ]),
    (227, 19, "Hesuwa's Challenge", 12, 28, 0, 0, "", [
        (G + 1521, 10086, -1434.1, -48.2, 157.4, 5.80),
    ]),
    (228, 19, "The Training Grounds", 13, 28, 0, 0, "", [
        (G + 1526, 3042, -1413.1, -126.3, 159.4, 0.80),
        (G + 1527, 3041, -1405.0, -118.0, 159.4, 4.10),
        (G + 1528, 3041, -1417.2, -134.0, 158.9, 1.80),
    ]),
    # ---- the Spirit Rise and the Elder Rise
    (229, 19, "The Pools of Vision", 12, 28, 0, 0, "", [
        (G + 1531, 3419, -995.2, 279.1, 112.0, 3.90),
    ]),
    (230, 19, "The Arch Druid's Lift", 12, 28, 0, 0, "", [
        (G + 1536, 5769, -1060.0, 196.0, 108.4, 0.60),
    ]),
    (231, 19, "The Grimtotem Plotters", 13, 28, 0, 0, "", [
        (G + 1541, 7727, -1043.0, 295.0, 136.0, 4.50),
        (G + 1542, 11912, -1049.0, 302.0, 135.5, 4.80),
        (G + 1543, 11912, -1037.0, 300.0, 136.0, 4.20),
    ]),
    (232, 19, "The Elder Crone", 12, 28, 0, 0, "", [
        (G + 1546, 4046, -1039.2, 248.1, 135.6, 5.20),
    ]),
    # ---- the high rise: the roost, the lodge and the chieftain
    (233, 19, "The Wind Rider Roost", 13, 28, 0, 0, "", [
        (G + 1551, 2995, -1197.1, 26.2, 177.5, 3.10),
        (G + 1552, 2224, -1192.2, 30.0, 176.9, 3.10),
        (G + 1553, 2224, -1201.8, 30.0, 176.9, 3.10),
    ]),
    (234, 19, "The Chieftain's Son", 12, 28, 0, 0, "", [
        (G + 1556, 2993, -1177.2, -48.1, 163.0, 3.00),
    ]),
    (235, 19, "The Honor Guard's Muster", 13, 28, 0, 0, "", [
        (G + 1561, 3083, -1256.1, -39.2, 164.0, 5.50),
        (G + 1562, 3083, -1250.2, -35.1, 164.0, 5.50),
        (G + 1563, 3083, -1248.0, -47.2, 164.3, 5.50),
    ]),
    (236, 19, "The High Chieftain", 14, 32, 0, 0, "", [
        (G + 1566, 3057, -1210.0, -113.0, 164.0, 1.20),         # in his lodge on the high rise
    ]),
]

START = dialogue_thunderbluff.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_thunderbluff.DIALOGUE
DIALOGUE_SETTINGS = dialogue_thunderbluff.SETTINGS

MINIONS = {224: 3084, 225: 3084, 227: 4117, 229: 3084, 230: 3084, 232: 11912, 234: 3083, 236: 3083}
LEGENDARY = {236: 1}

# lair actions (format: tools/undercity.py LAIR)
LAIR = {
    236: [
        ("burst", "Thunder of Hooves", "The lodge floor shakes as if a herd were running under it, and the boards jump.",
         "2d8", "Thunder", "DEX", 15, 4.0, 0, 0, ""),
        ("burst", "Grimtotem Venom", "A clay pot of Magatha's brewing cracks in the fire, and the smoke is green.", "3d6",
         "Poison", "CON", 15, 3.0, 0, 0, "cleared:232"),
        ("call", "War Drums", "The war drums sound from the rise below, and an Honor Guard answers them.", "", "Slashing",
         "DEX", 0, 0.0, 3083, 2, "cleared:234"),
        ("grip", "Mesa Gale", "A gale comes howling off the edge of the mesa and pins whoever it catches.", "", "Thunder",
         "STR", 15, 3.0, 0, 0, "found:stillwind_totem"),
    ],
}

GP = 100     # copper
# rewards, first clear only: encounter -> [(item, count, money, title)] (rare items: MAGIC in make_treats_sql.py)
REWARDS = {
    223: [(1710, 3, 250 * GP, 0)],                      # Potions of Superior Healing
    224: [(3825, 3, 200 * GP, 0)],                      # Elixirs of Vigour
    225: [(13959, 1, 400 * GP, 0)],                     # Stonehoof Girdle
    226: [(9187, 2, 250 * GP, 0)],                      # Elixirs of Quickness
    227: [(13210, 1, 400 * GP, 0)],                     # Mesa-Runner Boots
    228: [(3391, 2, 300 * GP, 0), (32413, 3, 0, 0)],    # Elixirs of Hill Giant Strength, Frost Bombs
    229: [(18728, 1, 400 * GP, 0)],                     # Zamah's Phylactery
    230: [(19621, 1, 400 * GP, 0)],                     # Runetotem's Charm
    231: [(1478, 2, 300 * GP, 0), (13454, 2, 0, 0)],    # Scrolls of Fireball, Elixirs of Clarity
    232: [(19615, 1, 500 * GP, 0)],                     # Grimtotem Fetish
    233: [(3031, 8, 250 * GP, 0)],                      # Arrows of Lightning
    234: [(16864, 1, 500 * GP, 0)],                     # Bloodhoof War Belt
    235: [(1712, 2, 300 * GP, 0), (13445, 2, 0, 0)],    # Scrolls of Spirit Guardians, Elixirs of Stoneskin
    236: [(17223, 1, 1500 * GP, 179)],                  # Bloodhoof Runespear +3; the title
}

# the zone itself: (zone id, name, level, AreaTable ids, gate text)
ZONE = (19, "Thunder Bluff", 6, "1638", "Wind and drums. The mesas stand high over the plains, and every brave on them "
        "has been told the Alliance is coming to burn Mulgore. They will not be glad to see you.")
CLEAR_TEXT = ("Thunder Bluff has had its reckoning. The war drums are silent, and the portal keeper by the bank on the "
              "central rise can send you home whenever you are ready.")
CLOSED = [
    (21, "Mulgore", 99, "215", "The lift creaks down toward the plains of Mulgore - and stops. Down there are a "
     "thousand braves and nowhere to hide. The only way out is the way you came."),
]
