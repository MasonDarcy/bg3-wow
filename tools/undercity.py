"""Undercity content (SPOILERS): stat blocks, the city's encounters, its lair, its rewards. Folded into
tools/coldridge.py's tables and turned into SQL by tools/make_world_sql.py (the endgame parts by tools/endgame.py).

The first endgame capital, for a level-6 party: past the last level, so its encounters pay no XP - they pay coin,
consumables and, from its lieutenants and its queen, rare magic items (REWARDS); the queen adds a title and a line to
the whole server. Reached by a portal keeper in Stormwind's Wizard's Sanctum (tools/endgame.py PORTALS), who sends a
party to a quiet room off the Magic Quarter; a second keeper there sends them home. Brother Marrow and a graveyard stand
in that room, so a death here is raised here.

The story: a mage of Dalaran, Archmage Malin's colleague, has learned that the Royal Apothecary Society is brewing a
new plague, to be loosed on Stormwind while the Lady Prestor's court tears the city apart. The Undercity is the Banshee
Queen's: Sylvanas Windrunner, who freed the Forsaken from the Lich King and answers to nobody. Her court is not one
thing - the Apothecaries brew in the Apothecarium and answer to nobody either; the Deathstalkers are her knives, and
some of them are tired of being the Apothecaries' test subjects; Varimathras, the dreadlord she enslaved, is "loyal"
and waiting for his moment; an old Kirin Tor mage, Bethor Iceshard, rots in the Magic Quarter remembering Dalaran;
Ravenholdt has a man in the city; the Royal Overseer counts the dead; and the common Forsaken mostly want to remember
being people. The way to the queen is easier for a party that has dealt with her lieutenants first: each one cleared
takes a piece of her lair away (LAIR `stop`), and one find takes another.

Seventeen encounters, eight of them conversations (tools/dialogue_undercity.py). The whole stock city is cleared out
(KEEP is empty: a Horde capital has nobody in it who would stand by an Alliance party). Treats sit where the cleared-out
NPCs stood ("gone:" anchors). Stat blocks are sized for one level-6 character, hard: rank and file about CR 2,
lieutenants CR 4, the queen CR 6 with a legendary action a round whatever the party, and her lair.
"""
import dialogue_undercity

G = 9000000                     # CUSTOM_GUID; Undercity spawns are G + 1401..1499

# the city's box (the Ruins of Lordaeron above it are Tirisfal's, a closed zone)
CITY_BOX = (1250, 1900, -50, 500)
KEEP = []                       # nobody stays
KEEP_GUARDS = []

# the Forsaken are undead (the stock data calls them humanoids): Turn Undead, holy water and the bane rings work on them
UNDEAD = [10181, 13839, 2055, 5204, 5731, 5734, 1498, 1515, 13155, 23776, 6522, 4551, 4564, 10781, 5701, 5706, 5707]

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # the court
    10181: ("Lady Sylvanas Windrunner - the Banshee Queen", 17, 90, 12, 12, 20, 14, 15, 16, 20, "Banshee's Blade", 8,
            "1d8+5", "Slashing", "Black Arrow", 9, "2d8+5", "Necrotic", 30, 1100, "Necrotic,Poison,Cold"),
    13839: ("Royal Dreadguard - the queen's own guard", 16, 38, 9, 16, 12, 15, 10, 12, 10, "Halberd", 6, "2d10+3",
            "Slashing", "", 0, "", "Slashing", 0, 200, "Necrotic,Poison"),
    2425: ("Varimathras - the dreadlord at the queen's side", 17, 75, 9, 19, 14, 18, 16, 14, 18, "Dreadlord's Claws",
           7, "2d8+4", "Slashing", "Shadow Bolt", 7, "2d8+1", "Necrotic", 18, 700, "Necrotic,Fire,Cold,Poison"),
    17906: ("Gargoyle - a stone-skinned servant of the dreadlords", 15, 34, 12, 15, 13, 16, 6, 11, 7, "Claws", 6,
            "2d8+3", "Slashing", "", 0, "", "Slashing", 0, 200, "Necrotic,Poison"),
    2227: ("Sharlindra - a banshee of the queen's household", 15, 63, 12, 8, 16, 12, 12, 14, 17, "Withering Touch", 7,
           "3d8", "Necrotic", "Wail", 7, "2d8", "Psychic", 12, 450, "Necrotic,Poison,Cold,Psychic"),
    17905: ("Banshee - a wailing spirit", 12, 26, 12, 6, 14, 10, 12, 11, 14, "Corrupting Touch", 5, "2d8+1", "Necrotic",
            "", 0, "", "Necrotic", 0, 150, "Necrotic,Poison,Cold"),
    # the Apothecarium
    2055: ("Master Apothecary Faranell - the plague's author", 13, 55, 9, 10, 14, 14, 18, 14, 12, "Poisoned Scalpel",
           6, "1d8+4", "Piercing", "Flask of Plague", 7, "4d6+2", "Poison", 15, 450, "Poison,Necrotic"),
    5204: ("Apothecary Zinge - Faranell's assistant", 12, 32, 9, 10, 14, 13, 15, 12, 10, "Dagger", 5, "2d4+2",
           "Piercing", "Acid Flask", 6, "3d6", "Acid", 15, 150, "Poison,Necrotic"),
    5731: ("Apothecary Vallia - a plague chemist", 12, 30, 9, 10, 14, 13, 15, 12, 10, "Bone Saw", 5, "1d8+4",
           "Slashing", "Plague Vial", 6, "3d6", "Poison", 15, 150, "Poison,Necrotic"),
    5734: ("Apothecary Keever - keeper of the cages", 12, 34, 9, 11, 14, 14, 14, 12, 9, "Scalpel", 5, "2d4+2",
           "Piercing", "Plague Vial", 6, "3d6+1", "Poison", 15, 150, "Poison,Necrotic"),
    8522: ("Plague Monstrosity - an Apothecarium experiment", 13, 70, 6, 19, 8, 18, 3, 8, 3, "Slam", 7, "3d10+4",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 450, "Poison,Necrotic"),
    # the Magic Quarter
    1498: ("Bethor Iceshard - a Kirin Tor mage, long dead", 13, 57, 9, 9, 14, 12, 18, 13, 11, "Staff", 4, "1d6",
           "Bludgeoning", "Ice Lance", 8, "3d8+2", "Cold", 18, 450, "Cold,Necrotic,Poison"),
    4564: ("Luther Pickman - a warlock of the Magic Quarter", 12, 40, 9, 9, 14, 13, 16, 12, 14, "Ritual Dagger", 5,
           "2d4+2", "Piercing", "Shadow Bolt", 7, "5d6", "Necrotic", 18, 250, "Necrotic,Poison"),
    # the Rogues' Quarter and the War Quarter
    1515: ("Executor Zygand - a Deathstalker captain", 16, 60, 9, 12, 18, 14, 13, 14, 14, "Twin Blades", 8, "3d6+6",
           "Slashing", "Throwing Knife", 8, "2d4+5", "Piercing", 12, 450, "Necrotic,Poison"),
    13155: ("Deathstalker Agent - one of the queen's knives", 15, 33, 9, 11, 16, 13, 12, 13, 10, "Shortsword", 6,
            "2d6+3", "Piercing", "Hand Crossbow", 6, "2d6+3", "Piercing", 24, 200, "Necrotic,Poison"),
    6522: ("Andron Gant - Ravenholdt's man in the city", 15, 57, 9, 11, 18, 13, 14, 14, 15, "Rapier", 7, "2d8+5",
           "Piercing", "Dagger", 7, "2d4+5", "Piercing", 12, 400, "Necrotic,Poison"),
    23776: ("Dark Ranger - a Quel'dorei ranger, risen", 15, 36, 12, 11, 18, 13, 12, 14, 12, "Shortsword", 7, "2d6+5",
            "Piercing", "Longbow", 7, "2d8+5", "Piercing", 30, 225, "Necrotic,Poison"),
    17898: ("Abomination - a stitched-together brute", 13, 86, 6, 20, 6, 20, 4, 8, 3, "Cleaver", 6, "2d12+4",
            "Slashing", "", 0, "", "Slashing", 0, 450, "Poison,Necrotic"),
    17895: ("Ghoul - a hungry corpse", 12, 26, 9, 14, 13, 12, 4, 8, 4, "Claws", 5, "3d4+2", "Slashing", "", 0, "",
            "Slashing", 0, 150, "Poison,Necrotic"),
    5687: ("Captive Abomination - a brute in training", 12, 63, 6, 18, 6, 18, 4, 7, 3, "Meat Hook", 6, "3d8+3",
           "Piercing", "", 0, "", "Piercing", 0, 300, "Poison,Necrotic"),
    5685: ("Captive Ghoul - a corpse in training", 12, 25, 9, 13, 13, 12, 3, 7, 3, "Claws", 5, "3d4+4", "Slashing",
           "", 0, "", "Slashing", 0, 100, "Poison,Necrotic"),
    # the Trade Quarter and the canals
    4551: ("Michael Garrett - the bat handler", 13, 44, 9, 14, 14, 13, 10, 13, 9, "Hooked Pole", 6, "2d8+3",
           "Piercing", "Crossbow", 6, "2d8+2", "Piercing", 24, 200, "Necrotic,Poison"),
    1554: ("Vampiric Duskbat - an Undercity riding bat", 13, 25, 12, 12, 16, 12, 2, 12, 5, "Bite", 6, "2d6+3",
           "Piercing", "", 0, "", "Piercing", 0, 100, ""),
    12387: ("Large Vile Slime - what the canals breed", 8, 70, 4.5, 16, 6, 18, 1, 6, 2, "Pseudopod", 6, "3d8+3",
            "Acid", "", 0, "", "Acid", 0, 400, "Acid,Poison,Lightning"),
    10697: ("Bile Slime - a lesser canal ooze", 8, 30, 4.5, 13, 6, 14, 1, 6, 2, "Pseudopod", 5, "2d8+2", "Acid", "", 0,
            "", "Acid", 0, 150, "Acid,Poison"),
    10781: ("Royal Overseer Bauhaus - the Undercity census", 11, 30, 9, 9, 12, 11, 15, 12, 13, "Ledger", 3, "1d4+1",
            "Bludgeoning", "", 0, "", "Bludgeoning", 0, 100, "Necrotic,Poison"),
    5701: ("Selina Pickman - a Forsaken who remembers", 11, 22, 9, 10, 12, 11, 11, 12, 12, "Rusted Knife", 3, "1d4+1",
           "Piercing", "", 0, "", "Piercing", 0, 75, "Necrotic,Poison"),
    5706: ("Davitt Hickson - a Forsaken who remembers", 11, 24, 9, 12, 11, 12, 10, 11, 10, "Shovel", 3, "1d6+1",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 75, "Necrotic,Poison"),
    5707: ("Reginald Grimsford - a Forsaken who remembers", 11, 22, 9, 10, 12, 11, 12, 13, 11, "Cane", 3, "1d4+1",
           "Bludgeoning", "", 0, "", "Bludgeoning", 0, 75, "Necrotic,Poison"),
}

VENOM = {8522: (13, "2d6"), 17898: (13, "1d10"), 13155: (12, "1d6")}

# (id, zone, name, aggro range, join range, xp, dialogue node, after-text, [(guid, entry, x, y, z, o)])
# Endgame: no XP (the levels stop at 6) - REWARDS pay instead. Spawns stand where the city's stock NPCs stood.
ENCOUNTERS = [
    # ---- the Magic Quarter (the portal room is just off it)
    (206, 17, "Bethor's Balcony", 12, 28, 0, 0, "", [
        (G + 1401, 1498, 1767.2, 67.4, -46.3, 3.80),            # where Bethor always stood
    ]),
    (207, 17, "The Summoning Circle", 13, 28, 0, 0, "", [
        (G + 1406, 4564, 1776.5, 46.2, -61.0, 1.40),
        (G + 1407, 17906, 1780.4, 44.1, -61.0, 2.10),
        (G + 1408, 17906, 1775.2, 51.0, -61.0, 0.60),
    ]),
    # ---- the Rogues' Quarter
    (208, 17, "The Deathstalkers' Hall", 12, 28, 0, 0, "", [
        (G + 1411, 1515, 1417.2, 69.1, -62.3, 4.64),
        (G + 1412, 13155, 1407.4, 59.3, -62.3, 0.45),
        (G + 1413, 13155, 1420.2, 56.2, -62.3, 2.18),
    ]),
    (209, 17, "Ravenholdt's Man", 12, 28, 0, 0, "", [
        (G + 1416, 6522, 1468.3, 341.9, -62.1, 2.57),          # by the Apothecarium's doors
    ]),
    (210, 17, "The Bone Workshop", 13, 28, 0, 0, "", [
        (G + 1418, 17898, 1402.3, 149.8, -62.5, 5.60),
    ]),
    # ---- the War Quarter
    (211, 17, "The Abomination Pens", 13, 28, 0, 0, "", [
        (G + 1421, 5687, 1771.0, 350.2, -62.3, 3.10),
        (G + 1422, 5685, 1765.1, 351.3, -62.3, 3.10),
        (G + 1423, 5685, 1782.0, 338.4, -62.3, 2.50),
    ]),
    (212, 17, "The Dreadlord's Offer", 12, 28, 0, 0, "", [
        (G + 1426, 2425, 1767.2, 418.1, -57.1, 4.40),
    ]),
    (213, 17, "The Dark Rangers' Range", 13, 28, 0, 0, "", [
        (G + 1431, 23776, 1726.2, 379.4, -61.0, 5.80),
        (G + 1432, 23776, 1734.1, 375.2, -61.6, 5.80),
        (G + 1433, 13155, 1739.0, 385.0, -61.6, 4.80),
    ]),
    # ---- the Trade Quarter and the canals
    (214, 17, "The Census", 12, 28, 0, 0, "", [
        (G + 1436, 10781, 1602.3, 204.4, -55.1, 1.60),
    ]),
    (215, 17, "The Bat Roost", 13, 28, 0, 0, "", [
        (G + 1441, 4551, 1567.4, 266.2, -43.1, 3.20),
        (G + 1442, 1554, 1567.2, 275.0, -43.1, 3.20),
        (G + 1443, 1554, 1573.1, 266.0, -43.1, 3.20),
    ]),
    (216, 17, "The Canal Slimes", 13, 28, 0, 0, "", [
        (G + 1446, 12387, 1597.3, 340.1, -62.2, 4.70),
        (G + 1447, 10697, 1601.0, 344.0, -62.2, 4.70),
        (G + 1448, 10697, 1593.0, 344.0, -62.2, 4.70),
    ]),
    (217, 17, "The Mourners' Corner", 12, 28, 0, 0, "", [
        (G + 1451, 5701, 1595.3, 129.1, -62.2, 1.60),
        (G + 1452, 5706, 1596.3, 130.4, -62.2, 2.40),
        (G + 1453, 5707, 1597.4, 129.2, -62.2, 1.00),
    ]),
    # ---- the Apothecarium
    (218, 17, "The New Plague", 12, 28, 0, 0, "", [
        (G + 1456, 2055, 1434.1, 405.2, -85.0, 2.27),
        (G + 1457, 5204, 1443.2, 392.1, -85.0, 2.39),
        (G + 1458, 5731, 1420.6, 406.8, -85.2, 6.07),
    ]),
    (219, 17, "The Cages", 13, 28, 0, 0, "", [
        (G + 1461, 5734, 1403.9, 365.2, -85.0, 4.03),
        (G + 1462, 8522, 1408.5, 364.6, -85.0, 3.50),
    ]),
    # ---- the Royal Quarter
    (220, 17, "The Dreadguard Gate", 13, 28, 0, 0, "", [
        (G + 1466, 13839, 1348.0, 438.0, -55.8, 0.03),
        (G + 1467, 13839, 1350.1, 428.2, -56.2, 0.44),
        (G + 1468, 13839, 1353.0, 436.0, -56.0, 0.20),
    ]),
    (221, 17, "Sharlindra's Watch", 12, 28, 0, 0, "", [
        (G + 1471, 2227, 1317.2, 415.1, -61.0, 0.58),
    ]),
    (222, 17, "The Banshee Queen", 14, 32, 0, 0, "", [
        (G + 1476, 10181, 1290.4, 316.2, -57.2, 1.31),         # on the dais in the Royal Quarter
    ]),
]

START = dialogue_undercity.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_undercity.DIALOGUE
DIALOGUE_SETTINGS = dialogue_undercity.SETTINGS

# a lone creature against a party brings these instead of taking (more) legendary actions
MINIONS = {206: 17906, 209: 13155, 210: 17895, 212: 17906, 214: 13155, 221: 17905, 222: 13839}
# endgame bosses: legendary actions a round whatever the party (on top of any the party adds)
LEGENDARY = {212: 1, 222: 1}

# lair actions: encounter -> [(kind, name, text, dice, damage type, save, dc, radius, entry, most, stop)]
#   kind "burst" (damage around a player, half on a save), "grip" (save or restrained to the next round), "call"
#   (one more of `entry`, at most `most` at once). stop: "cleared:<encounter>" / "found:<flag>" turns it off.
LAIR = {
    222: [
        ("burst", "Banshee's Wail", "The queen's grief takes a voice of its own, and the dais rings with it.", "2d8",
         "Psychic", "WIS", 15, 4.0, 0, 0, ""),
        ("burst", "Plague Vents", "Grates in the floor cough green: the Apothecarium's breath, piped up to the throne.",
         "3d6", "Poison", "CON", 15, 3.0, 0, 0, "cleared:218"),
        ("grip", "Grasping Dead", "Cold hands come up through the flagstones, the city's unburied, and they hold on.",
         "", "Necrotic", "STR", 15, 3.0, 0, 0, "found:lordaeron_ash"),
        ("call", "The Queen's Guard", "A door in the dark opens, and a Royal Dreadguard steps through.", "", "Slashing",
         "DEX", 0, 0.0, 13839, 2, "cleared:212"),
    ],
    218: [
        ("burst", "Boiling Vats", "A vat of half-made plague boils over, and the floor runs green.", "2d6", "Poison",
         "CON", 13, 3.0, 0, 0, ""),
        ("call", "The Experiment", "Something lurches out of a cage at the back.", "", "Slashing", "DEX", 0, 0.0, 17895,
         1, ""),
    ],
}

GP = 100     # copper
# rewards, first clear only: encounter -> [(item, count, money, title)]. The rare items are in tools/make_treats_sql.py
# MAGIC (they need attunement), the elixirs in tools/endgame.py ELIXIRS, the rest in tools/shops.py.
REWARDS = {
    206: [(12929, 1, 80 * GP, 0)],                      # Iceshard Pendant
    207: [(1478, 1, 60 * GP, 0)],                       # Scroll of Fireball
    208: [(13340, 1, 80 * GP, 0)],                      # Deathstalker's Shroud
    209: [(11815, 1, 80 * GP, 0)],                      # Ravenholdt Token
    210: [(19120, 1, 60 * GP, 0)],                      # Stitched Heart
    211: [(1710, 2, 40 * GP, 0)],                       # Potions of Superior Healing
    212: [(13966, 1, 100 * GP, 0)],                     # Mark of the Dreadlord
    213: [(2103, 5, 50 * GP, 0)],                       # Arrows of Slaying
    214: [(9187, 1, 40 * GP, 0)],                       # Elixir of Quickness
    215: [(3825, 2, 40 * GP, 0)],                       # Elixirs of Vigour
    216: [(13445, 1, 50 * GP, 0)],                      # Elixir of Stoneskin
    217: [(13180, 3, 20 * GP, 0)],                      # Holy Water
    218: [(10763, 1, 100 * GP, 0)],                     # Apothecary's Plague Mask
    219: [(13003, 1, 60 * GP, 0)],                      # Plaguecleaver +1
    220: [(1712, 1, 60 * GP, 0), (9088, 2, 0, 0)],      # Scroll of Spirit Guardians, Elixirs of the Grave Ward
    221: [(18404, 1, 80 * GP, 0)],                      # Banshee's Lament
    222: [(18713, 1, 300 * GP, 178)],                   # Windrunner Longbow +2; the title "the Queenslayer"
}

# the zone itself: (zone id, name, level, AreaTable ids, gate text)
ZONE = (17, "Undercity", 6, "1497", "The air is cold and smells of the grave. Somewhere far off, something is "
        "screaming, and nobody is hurrying to see why. This is the Banshee Queen's city, and it was not built for the "
        "living.")
CLEAR_TEXT = ("The Undercity is broken. The queen's court is scattered, the Apothecarium's vats are cold, and the "
              "portal keeper in the Magic Quarter can send you home whenever you are ready.")
CLOSED = [
    (18, "Tirisfal Glades", 99, "85", "The lifts groan up toward the Ruins of Lordaeron - and stop. Up there is the "
     "Horde's country, and an army between you and home. The only way out is the way you came."),
]
