"""Orgrimmar content (SPOILERS): stat blocks, the city's encounters, its lair, its rewards. Folded into
tools/coldridge.py's tables and turned into SQL by tools/make_world_sql.py (the endgame parts by tools/endgame.py).

The third endgame capital and the finale, for a level-6 party (no XP: REWARDS pay instead; see tools/undercity.py).
On Kalimdor (map 1): the portal keeper in Stormwind sends a party to the bank in the Valley of Strength, where a second
keeper, a graveyard and a Brother Marrow wait.

The story: Thrall, Warchief of the Horde, has built a city and a peace of sorts - and the Burning Blade, the demon cult
his people were freed from, has come back inside his walls. Its leader hides in plain sight in the Cleft of Shadow,
selling reagents, and its thugs rule the Drag. The Horde is on edge, Garrosh Hellscream wants a war, and outsiders who
come through a portal into the Valley of Strength are the war he has been waiting for. The way to Thrall is easier for a
party that has dealt with the cult's leader (whose fel fire waits in Grommash Hold), with old Eitrigg (who commands the
Warchief's guard), with the Far Seer (whose spirits answer Thrall's call), and who finds the stone that quiets the earth
under the hold (LAIR `stop`). Around them: the gate, an overlord, the orphanage, the Darkspear and their raptors, the Valley
of Honor, the wind rider tower.

Fifteen encounters, seven of them conversations (tools/dialogue_orgrimmar.py). The whole stock city is cleared out. Stat
blocks sized like the Undercity's: rank and file about CR 2, lieutenants CR 4, the Warchief CR 6-7 with a legendary
action a round whatever the party, and his lair.
"""
import dialogue_orgrimmar

G = 9000000                     # CUSTOM_GUID; Orgrimmar spawns are G + 1601..1699
MAP = 1                         # Kalimdor

# the city's box: the valleys inside the walls (Durotar outside them is a closed zone)
CITY_BOX = (1350, 2100, -4900, -4050)
KEEP = []
KEEP_GUARDS = []

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    4949: ("Thrall - Warchief of the Horde", 18, 115, 9, 20, 12, 18, 14, 18, 20, "Doomhammer", 9, "2d8+6",
           "Bludgeoning", "Lightning Bolt", 9, "3d8", "Lightning", 18, 1200, "Lightning"),
    14304: ("Kor'kron Elite - the Warchief's guard", 17, 45, 9, 18, 11, 16, 9, 11, 9, "Greataxe", 6, "1d12+6",
            "Slashing", "", 0, "", "Slashing", 0, 275, ""),
    31416: ("Orgrimmar Grunt - a soldier of the city", 16, 40, 9, 17, 11, 15, 9, 10, 9, "Battle Axe", 7, "1d12+5",
            "Slashing", "Throwing Axe", 7, "1d6+5", "Slashing", 12, 225, ""),
    14392: ("Overlord Runthak - an officer of the Valley of Strength", 17, 60, 9, 18, 11, 16, 11, 12, 13, "Greatsword", 8,
            "3d6+4", "Slashing", "", 0, "", "Slashing", 0, 400, ""),
    14451: ("Orphan Matron Battlewail - keeper of the orphanage", 12, 30, 9, 14, 10, 13, 11, 14, 14, "Rolling Pin", 3,
            "1d6+2", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 100, ""),
    3216: ("Neeru Fireblade - a reagent seller of the Cleft of Shadow", 13, 69, 9, 10, 14, 14, 18, 13, 16, "Fel Dagger",
           6, "1d4+4", "Piercing", "Fel Fire", 7, "3d8+1", "Fire", 18, 500, "Fire"),
    4668: ("Burning Blade Summoner - a caller of demons", 12, 38, 9, 10, 13, 13, 16, 12, 13, "Dagger", 5, "2d4+2",
           "Piercing", "Shadow Bolt", 7, "5d6", "Necrotic", 18, 250, "Fire"),
    6010: ("Felhound - a demon hound", 14, 40, 12, 16, 14, 15, 4, 12, 6, "Bite", 7, "2d10+3", "Piercing", "", 0, "",
           "Piercing", 0, 250, "Fire"),
    3199: ("Burning Blade Cultist - a fire-cultist", 13, 32, 9, 13, 13, 13, 13, 11, 12, "Curved Blade", 6, "2d8+3",
           "Slashing", "Fire Bolt", 6, "3d8+1", "Fire", 18, 200, "Fire"),
    3195: ("Burning Blade Thug - the Drag's muscle", 14, 36, 9, 16, 12, 14, 8, 10, 8, "Spiked Club", 6, "2d8+3",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 200, ""),
    3379: ("Burning Blade Bruiser - a bigger thug", 15, 48, 9, 18, 11, 16, 8, 10, 8, "Maul", 7, "3d8+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 300, ""),
    10540: ("Vol'jin - chieftain of the Darkspear", 16, 70, 9, 14, 18, 15, 14, 16, 16, "Glaive", 8, "1d12+6",
            "Slashing", "Voodoo Bolt", 8, "4d6", "Necrotic", 18, 550, ""),
    33299: ("Darkspear Raptor - a troll's mount", 14, 34, 12, 15, 16, 13, 3, 12, 5, "Bite", 6, "2d10+3", "Piercing",
            "", 0, "", "Piercing", 0, 200, ""),
    3123: ("Bloodtalon Scythemaw - a raptor of the Echo Isles", 14, 45, 12, 16, 15, 14, 3, 12, 5, "Scything Claws", 7,
           "3d8+3", "Slashing", "", 0, "", "Slashing", 0, 300, ""),
    3144: ("Eitrigg - an old warrior, the Warchief's friend", 18, 65, 9, 18, 10, 16, 12, 15, 13, "Old Axe", 8,
           "1d12+6", "Slashing", "", 0, "", "Slashing", 0, 450, ""),
    3310: ("Doras - the wind rider master", 14, 40, 9, 15, 15, 14, 10, 13, 10, "Spear", 7, "2d8+5", "Piercing",
           "Javelin", 7, "2d6+5", "Piercing", 18, 250, ""),
    4047: ("Zor Lonetree - Elder Far Seer", 13, 63, 9, 12, 12, 14, 14, 18, 14, "Totem Staff", 5, "1d6+4",
           "Bludgeoning", "Lightning Bolt", 7, "3d8+2", "Lightning", 18, 450, "Lightning"),
    39372: ("Garrosh Hellscream - son of Grom", 17, 85, 9, 20, 12, 18, 9, 10, 15, "Gorehowl", 8, "2d6+5", "Slashing",
            "", 0, "", "Slashing", 0, 700, ""),
}

VENOM = {}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    # ---- the Valley of Strength
    (237, 20, "The Gate Watch", 13, 28, 0, 0, "", [
        (G + 1601, 31416, 1517.0, -4419.0, 18.0, 0.30),
        (G + 1602, 31416, 1514.0, -4428.0, 20.0, 0.30),
        (G + 1603, 31416, 1522.0, -4436.0, 18.0, 0.60),
    ]),
    (238, 20, "The Overlord's Hall", 12, 28, 0, 0, "", [
        (G + 1606, 14392, 1576.1, -4293.2, 26.0, 4.70),
    ]),
    (239, 20, "The Orphanage", 12, 28, 0, 0, "", [
        (G + 1611, 14451, 2038.2, -4673.1, 25.0, 3.80),
    ]),
    # ---- the Drag and the Cleft of Shadow
    (240, 20, "The Reagent Seller", 12, 28, 0, 0, "", [
        (G + 1616, 3216, 1801.3, -4375.2, -17.2, 1.20),
    ]),
    (241, 20, "The Burning Blade Coven", 13, 28, 0, 0, "", [
        (G + 1621, 4668, 1837.1, -4347.2, -15.1, 3.40),
        (G + 1622, 6010, 1840.5, -4338.9, -15.5, 3.40),
        (G + 1623, 3199, 1847.0, -4326.0, -15.1, 3.90),
    ]),
    (242, 20, "The Drag's Thugs", 13, 28, 0, 0, "", [
        (G + 1626, 3379, 1773.1, -4280.2, 7.9, 0.10),
        (G + 1627, 3195, 1779.2, -4280.1, 7.9, 3.10),
        (G + 1628, 3195, 1776.3, -4274.2, 7.9, 4.70),
    ]),
    # ---- the Valley of Spirits
    (243, 20, "The Darkspear Chieftain", 12, 28, 0, 0, "", [
        (G + 1631, 10540, 1718.1, -4200.2, 52.0, 3.80),
    ]),
    (244, 20, "The Raptor Pens", 13, 28, 0, 0, "", [
        (G + 1636, 3123, 1528.1, -4155.2, 41.0, 5.60),
        (G + 1637, 33299, 1533.0, -4150.0, 41.0, 5.60),
        (G + 1638, 33299, 1524.0, -4160.0, 41.0, 5.60),
    ]),
    (245, 20, "The Wind Rider Tower", 13, 28, 0, 0, "", [
        (G + 1641, 3310, 1676.2, -4313.1, 61.9, 1.90),
        (G + 1642, 2224, 1690.1, -4335.2, 61.9, 2.20),
        (G + 1643, 2224, 1693.0, -4335.0, 61.9, 2.20),
    ]),
    # ---- the Valley of Honor
    (246, 20, "The Old Warrior", 12, 28, 0, 0, "", [
        (G + 1646, 3144, 2003.1, -4840.2, 52.0, 1.60),
    ]),
    (247, 20, "The Valley of Honor", 13, 28, 0, 0, "", [
        (G + 1651, 14304, 2049.1, -4800.2, 23.0, 2.80),
        (G + 1652, 14304, 2051.2, -4808.0, 22.7, 2.80),
        (G + 1653, 31416, 2048.5, -4806.0, 22.8, 2.80),
    ]),
    (248, 20, "Hellscream's Challenge", 12, 28, 0, 0, "", [
        (G + 1656, 39372, 1879.1, -4708.2, 40.1, 3.20),
    ]),
    # ---- the Valley of Wisdom and Grommash Hold
    (249, 20, "The Far Seer", 12, 28, 0, 0, "", [
        (G + 1661, 4047, 1892.0, -4322.1, 23.4, 1.60),
    ]),
    (250, 20, "The Kor'kron Wall", 13, 28, 0, 0, "", [
        (G + 1666, 14304, 1925.8, -4238.0, 42.1, 1.60),
        (G + 1667, 14304, 1929.5, -4237.5, 42.1, 1.60),
        (G + 1668, 14304, 1927.0, -4245.0, 42.0, 1.60),
    ]),
    (251, 20, "The Warchief", 14, 32, 0, 0, "", [
        (G + 1671, 4949, 1919.8, -4124.7, 43.6, 4.70),          # on his throne in Grommash Hold
    ]),
]

START = dialogue_orgrimmar.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_orgrimmar.DIALOGUE
DIALOGUE_SETTINGS = dialogue_orgrimmar.SETTINGS

MINIONS = {238: 31416, 239: 31416, 240: 3199, 243: 33299, 246: 14304, 248: 14304, 249: 31416, 251: 14304}
LEGENDARY = {248: 1, 251: 1}

# lair actions (format: tools/undercity.py LAIR)
LAIR = {
    251: [
        ("burst", "Doomhammer's Thunder", "The Warchief's hammer strikes the floor of the hold, and the thunder rolls "
         "outward.", "2d8", "Thunder", "DEX", 15, 4.0, 0, 0, ""),
        ("burst", "Chain Lightning", "The spirits of the storm answer the Warchief's call, and lightning leaps across "
         "the hold.", "3d6", "Lightning", "DEX", 15, 3.0, 0, 0, "cleared:249"),
        ("call", "The Kor'kron Answer", "Boots on the stair: a Kor'kron Elite runs in to stand by his Warchief.", "",
         "Slashing", "DEX", 0, 0.0, 14304, 2, "cleared:246"),
        ("burst", "Fel Fire", "Green fire licks up from a brazier no orc lit - the Burning Blade's gift to the hold.",
         "3d6", "Fire", "DEX", 15, 3.0, 0, 0, "cleared:240"),
        ("grip", "Earthquake", "The earth under Grommash Hold heaves and cracks, and holds whoever stands on it.", "",
         "Bludgeoning", "STR", 15, 4.0, 0, 0, "found:earthmother_stone"),
    ],
}

GP = 100     # copper
REWARDS = {
    237: [(1710, 2, 50 * GP, 0)],                       # Potions of Superior Healing
    238: [(16411, 1, 80 * GP, 0)],                      # Overlord's Warbelt
    239: [(18397, 1, 40 * GP, 0)],                      # Orphan's Token
    240: [(22070, 1, 100 * GP, 0)],                     # Fireblade Sash
    241: [(1711, 1, 60 * GP, 0), (6373, 2, 0, 0)],      # Scroll of Hypnotic Pattern, Elixirs of Fire Ward
    242: [(16005, 2, 50 * GP, 0), (13445, 1, 0, 0)],    # Alchemist's Fire, Elixir of Stoneskin
    243: [(19592, 1, 80 * GP, 0)],                      # Voodoo Charm of the Darkspear
    244: [(9187, 1, 50 * GP, 0), (2103, 3, 0, 0)],      # Elixir of Quickness, Arrows of Slaying
    245: [(3031, 5, 50 * GP, 0)],                       # Arrows of Lightning
    246: [(13259, 1, 80 * GP, 0)],                      # Eitrigg's Old Warboots
    247: [(1712, 1, 60 * GP, 0), (3391, 1, 0, 0)],      # Scroll of Spirit Guardians, Elixir of Hill Giant Strength
    248: [(20124, 1, 100 * GP, 0)],                     # Warsong Girdle
    249: [(15856, 1, 80 * GP, 0)],                      # Far Seer's Talisman
    250: [(1710, 2, 60 * GP, 0), (13454, 1, 0, 0)],     # Potions of Superior Healing, Elixir of Clarity
    251: [(17073, 1, 400 * GP, 180)],                   # Stormcaller's Maul +2; the title
}

ZONE = (20, "Orgrimmar", 6, "1637", "Red stone and iron spikes, smoke and drums. This is the Warchief's city, the heart "
        "of the Horde, and every grunt in it has wanted a war with your kind for years.")
CLEAR_TEXT = ("Orgrimmar has fallen silent. The Warchief's hold is broken, the Burning Blade is scattered, and the portal "
              "keeper by the bank in the Valley of Strength can send you home whenever you are ready.")
CLOSED = [
    (22, "Durotar", 99, "14", "The great gate opens onto the red land of Durotar - and an army camped across it. The "
     "only way out is the way you came."),
]
