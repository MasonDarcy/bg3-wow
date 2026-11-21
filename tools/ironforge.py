"""Ironforge content (SPOILERS): stat blocks, the city's encounters, and who stays in the city. Folded into
tools/coldridge.py's tables and turned into SQL by tools/make_world_sql.py.

The story: King Magni is gone - turned to stone in a ritual beneath the Great Forge - and Moira Thaurissan, his
daughter and the Dark Iron emperor's widow, sits on the High Seat as "regent", with Anvilrage soldiers in the halls.
Everyone else in the city is choosing a side: Bronzebeard loyalists in the Military Ward, Mekkatorque's gnome
refugees in Tinker Town, the Explorers' League in their hall, a Forsaken spy cell in the Deeprun tunnel, a Twilight
cult in the Forlorn Cavern, and Defias stonemasons robbing the Stonecutters' hall while nobody's watching.

The second level-3 zone: like Loch Modan it branches off Dun Morogh, and clearing it is exactly one level from 3
(1800 XP: 1440 from its fourteen encounters, 360 from its quests in tools/quests_ironforge.py). Nine of the
encounters are conversations (tools/dialogue_ironforge.py) - a city, not a battlefield.
Most of the stock city is cleared out (KEEP below says who stays: the inns, a few merchants, the court, the League,
the gnomes, the gryphon master, a dozen sullen guards); the townsfolk system makes the rest talk (IRONFORGE_ROLES in
tools/townsfolk.py). Treats sit where the cleared-out NPCs used to stand (anchor kind "gone:", tools/treat_anchors.py).
Stat blocks are sized for a solo level-3 character, like Loch Modan's: rank and file about CR 1/4 - 1/2, the regent
CR 2.
"""
import dialogue_ironforge

G = 9000000                     # CUSTOM_GUID; Ironforge spawns are G + 1101..1199

# the city's box (the part of the map that is Ironforge's halls; the Gates' outer court stays Dun Morogh's)
CITY_BOX = (-5080, -4550, -1330, -845)

# stock NPCs who stay (entries): everyone else in CITY_BOX goes (make_world_sql.py ironforge_sql)
KEEP = [
    5111, 5112, 5570, 5140,                 # Innkeeper Firebrew and Gwenna; Bruuk and Edris at the Stonefire Tavern
    5101, 5102, 5106, 5123, 5129,           # general goods, weapons, heavy armour, guns, light armour
    2460, 2461, 5099,                       # the bankers
    5387, 8256,                             # High Explorer Magellas, Curator Thorius (the Explorers' League)
    1274, 8879,                             # Senator Barin Redstone, Royal Historian Archesonus (the court)
    7937, 7950, 6169, 39623,                # Mekkatorque, Castpipe, Klockmort, the gnome citizens (refugees)
    1573,                                   # Gryth Thurden, gryphon master
    5169,                                   # Tynnus Venomsprout, the shady dealer
]
# Ironforge guards who stay (guids): a dozen, at their posts, under the regency's eye
KEEP_GUARDS = [44, 46, 57, 101, 106, 114, 121, 1750, 1759, 1817, 1893, 2009, 2024, 2081]

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # the regency
    8929: ("Moira Thaurissan - the regent on the High Seat", 15, 44, 9, 12, 14, 14, 15, 13, 17, "Jewelled Dagger", 5,
           "1d4+3", "Piercing", "Shadow Bolt", 5, "2d8", "Necrotic", 18, 250, "Fire"),
    8890: ("Anvilrage Warden - the regent's guard", 16, 22, 9, 15, 10, 14, 9, 11, 8, "Warhammer", 4, "1d8+2",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 75, "Fire"),
    8889: ("Anvilrage Overseer - master of the Great Forge", 15, 30, 9, 16, 10, 15, 10, 11, 11, "Forge Hammer", 5,
           "1d10+3", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 100, "Fire"),
    8893: ("Anvilrage Soldier", 15, 16, 9, 14, 10, 13, 9, 10, 8, "Axe", 4, "1d8+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, "Fire"),
    8891: ("Anvilrage Guardsman", 16, 18, 9, 14, 10, 14, 9, 10, 8, "Halberd", 4, "1d10+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, "Fire"),
    8894: ("Anvilrage Medic", 13, 14, 9, 10, 11, 13, 12, 14, 10, "Mace", 2, "1d6", "Bludgeoning",
           "Searing Light", 4, "1d8+2", "Radiant", 18, 50, "Fire"),
    6228: ("Dark Iron Ambassador - the regency's mouthpiece", 14, 30, 9, 11, 12, 14, 14, 12, 16, "Ornate Mace", 3,
           "1d6+1", "Bludgeoning", "Fire Bolt", 5, "2d6", "Fire", 18, 100, "Fire"),
    8904: ("Shadowforge Senator - a Dark Iron forger of deeds", 12, 20, 9, 10, 11, 12, 15, 12, 15, "Cane", 2, "1d4",
           "Bludgeoning", "Fire Bolt", 4, "1d10", "Fire", 18, 75, "Fire"),
    8902: ("Shadowforge Citizen - a senator's clerk", 11, 11, 9, 10, 11, 11, 12, 10, 10, "Knife", 2, "1d4", "Piercing",
           "", 0, "", "Piercing", 0, 25, "Fire"),
    # the factions
    12050: ("Stormpike Defender - loyalist captain", 15, 30, 9, 15, 11, 14, 10, 12, 13, "Warhammer", 4, "1d8+2",
            "Bludgeoning", "Rifle", 4, "1d10+1", "Piercing", 30, 100, ""),
    12047: ("Stormpike Mountaineer - Bronzebeard loyalist", 13, 16, 9, 13, 13, 13, 10, 12, 9, "Axe", 3, "1d6+1",
            "Slashing", "Rifle", 4, "1d10+1", "Piercing", 30, 50, ""),
    3806: ("Forsaken Infiltrator - Horde spymaster", 14, 26, 9, 11, 16, 12, 13, 12, 13, "Poisoned Blade", 5, "1d6+3",
           "Piercing", "Throwing Knife", 5, "1d4+3", "Piercing", 12, 100, "Necrotic,Poison"),
    24286: ("Forsaken Spy", 13, 15, 9, 10, 15, 12, 11, 11, 10, "Dagger", 4, "1d4+2", "Piercing",
            "Throwing Knife", 4, "1d4+2", "Piercing", 12, 50, "Necrotic,Poison"),
    3296: ("Orgrimmar Grunt - a Horde soldier in hiding", 14, 20, 9, 16, 11, 14, 8, 10, 8, "Axe", 5, "1d10+3",
           "Slashing", "", 0, "", "Slashing", 0, 50, ""),
    4812: ("Twilight Loreseeker - cult leader", 12, 22, 9, 10, 12, 13, 14, 13, 14, "Staff", 2, "1d6", "Bludgeoning",
           "Twilight Flame", 4, "2d6", "Fire", 18, 75, ""),
    4809: ("Twilight Acolyte - cultist", 12, 13, 9, 11, 12, 12, 10, 10, 10, "Knife", 3, "1d4+1", "Piercing",
           "", 0, "", "Piercing", 0, 25, ""),
    4813: ("Twilight Shadowmage - summoner", 12, 20, 9, 9, 13, 12, 15, 12, 12, "Dagger", 3, "1d4+1", "Piercing",
           "Shadow Bolt", 4, "2d6", "Necrotic", 18, 75, ""),
    8996: ("Voidwalker Minion - bound void", 13, 22, 6, 15, 10, 15, 6, 10, 6, "Void Slam", 4, "1d8+2", "Necrotic",
           "", 0, "", "Necrotic", 0, 50, "Necrotic"),
    7603: ("Leprous Assistant - a Gnomeregan refugee", 11, 12, 9, 9, 13, 10, 13, 9, 9, "Wrench", 2, "1d6", "Bludgeoning",
           "Spark Gun", 3, "1d6+1", "Lightning", 18, 25, "Poison"),
    7076: ("Earthen Guardian - the League's stone watcher", 15, 40, 6, 17, 8, 16, 7, 12, 7, "Stone Fist", 5, "2d6+3",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 150, "Poison,Piercing"),
    116: ("Defias Bandit - stonemason turned thief", 12, 13, 9, 12, 14, 12, 10, 10, 10, "Shortsword", 3, "1d6+2",
          "Piercing", "", 0, "", "Piercing", 0, 25, ""),
    589: ("Defias Pillager - stonemason turned thief", 12, 14, 9, 13, 13, 12, 10, 10, 10, "Mason's Hammer", 3, "1d8+1",
          "Bludgeoning", "Thrown Chisel", 3, "1d4+1", "Piercing", 12, 25, ""),
    590: ("Defias Looter - the ringleader", 13, 22, 9, 13, 15, 13, 11, 11, 12, "Shortsword", 4, "1d6+2", "Piercing",
          "Hand Crossbow", 4, "1d6+2", "Piercing", 24, 50, ""),
    9545: ("Grim Patron - a Dark Iron drinker", 12, 16, 9, 14, 9, 15, 8, 8, 9, "Tankard", 3, "1d6+2", "Bludgeoning",
           "Thrown Bottle", 3, "1d4+2", "Bludgeoning", 12, 25, "Fire"),
    9547: ("Guzzling Patron - a Dark Iron drinker", 12, 18, 9, 15, 8, 16, 8, 8, 9, "Fists", 3, "1d6+2", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 25, "Fire"),
    9554: ("Hammered Patron - the loudest one", 12, 20, 9, 15, 8, 16, 8, 7, 11, "Stool", 4, "1d8+2", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, "Fire"),
}

VENOM = {3806: (12, "1d8")}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (150, 4, "The High Seat", 12, 30, 200, 0, "", [
        (G + 1101, 8929, -4865.7, -1022.7, 505.8, 0.00),
        (G + 1102, 8890, -4858.0, -1030.0, 505.8, 0.0),
        (G + 1103, 8890, -4859.4, -1015.5, 505.7, 0.0),
    ]),
    (151, 4, "The Great Forge", 12, 28, 120, 0, "", [
        (G + 1111, 8889, -4799.1, -1111.5, 498.9, 5.59),
        (G + 1112, 8893, -4795.1, -1108.6, 498.9, 5.29),
    ]),
    (152, 4, "Regency Patrol", 13, 28, 96, 0, "", [
        (G + 1121, 8891, -4927.7, -1037.5, 501.7, 1.0),
        (G + 1122, 8891, -4925.9, -1038.0, 501.7, 1.0),
        (G + 1123, 8893, -4934.8, -1033.5, 501.6, 1.0),
    ]),
    (153, 4, "The Deeprun Spies", 12, 28, 120, 0, "", [
        (G + 1131, 3806, -4850.7, -1295.2, 502.0, 1.40),
        (G + 1132, 24286, -4843.0, -1283.5, 502.0, 1.55),
        (G + 1133, 3296, -4856.4, -1298.4, 501.9, 0.2),
    ]),
    (154, 4, "The Forlorn Cavern", 12, 28, 120, 0, "", [
        (G + 1141, 4812, -4609.7, -1125.5, 501.3, 3.0),
        (G + 1142, 4809, -4604.5, -1116.0, 504.9, 3.6),
        (G + 1143, 4809, -4601.8, -1131.0, 501.9, 2.4),
    ]),
    (155, 4, "Tinker Town Refugees", 12, 28, 80, 0, "", [
        (G + 1151, 7603, -4760.0, -1250.0, 502.0, 3.0),
        (G + 1152, 7603, -4754.0, -1244.0, 502.0, 3.6),
        (G + 1153, 7603, -4753.2, -1256.0, 501.7, 2.4),
    ]),
    (156, 4, "The League's Watcher", 12, 30, 96, 0, "", [
        (G + 1161, 7076, -4640.0, -1265.0, 503.4, 3.6),
    ]),
    (157, 4, "The Vault Robbers", 13, 28, 96, 0, "", [
        (G + 1171, 590, -5033.1, -1022.2, 508.9, 3.76),
        (G + 1172, 116, -5027.0, -1016.0, 509.0, 0.6),
        (G + 1173, 589, -5021.1, -1027.0, 507.5, 5.6),
    ]),
    (158, 4, "The Loyalist Cell", 12, 28, 104, 0, "", [
        (G + 1181, 12050, -5045.5, -1273.1, 510.4, 0.84),
        (G + 1182, 12047, -5043.0, -1274.7, 510.4, 1.52),
        (G + 1183, 12047, -5047.5, -1269.7, 510.4, 6.25),
    ]),
    (159, 4, "The Hall of Mysteries", 13, 28, 88, 0, "", [
        (G + 1191, 4813, -4613.0, -899.7, 524.8, 3.18),
        (G + 1192, 8996, -4613.6, -904.0, 524.8, 2.22),
        (G + 1193, 8996, -4612.2, -903.0, 524.7, 2.4),
    ]),
    (160, 4, "The Anvilrage Checkpoint", 13, 28, 80, 0, "", [
        (G + 1196, 8891, -4981.2, -1218.4, 501.8, 3.80),
        (G + 1197, 8894, -4982.5, -1216.8, 501.8, 3.87),
    ]),
    (161, 4, "The Stonefire Brawl", 12, 28, 80, 0, "", [
        (G + 1105, 9554, -4965.5, -1278.5, 502.0, 3.0),
        (G + 1106, 9545, -4959.0, -1272.0, 502.1, 3.6),
        (G + 1107, 9547, -4959.0, -1284.0, 502.1, 2.4),
    ]),
    (162, 4, "The Forger in the Vault", 12, 28, 80, 0, "", [
        (G + 1115, 8904, -4882.0, -982.0, 503.9, 3.83),
        (G + 1116, 8902, -4874.2, -972.0, 506.1, 3.63),
    ]),
    (163, 4, "The Ambassador's Escort", 13, 28, 80, 0, "", [
        (G + 1125, 6228, -4980.2, -904.5, 501.6, 2.4),
        (G + 1126, 8893, -4968.5, -908.0, 504.3, 2.4),
        (G + 1127, 8893, -4982.7, -897.5, 501.6, 2.4),
    ]),
]

START = dialogue_ironforge.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_ironforge.DIALOGUE
DIALOGUE_SETTINGS = dialogue_ironforge.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text) - it replaces the closed placeholder
ZONE = (4, "Ironforge", 3, "1537", "The Gates of Ironforge stand open, and the guards in them wear Dark Iron black. "
        "One looks you over and laughs: \"In you come, little one. The regent's city has room for everyone - in "
        "chains, if need be.\"")
CLEAR_TEXT = ("Ironforge has settled, one way or another - the factions have had their say, and the halls are quieter. "
              "Whatever happens to the High Seat now, you had a hand in it. The Deeprun Tram still runs south, to "
              "Stormwind.")
CLOSED = []
