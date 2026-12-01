"""Wetlands content (SPOILERS): stat blocks and the zone's encounters. Folded into tools/coldridge.py's tables and
turned into SQL by tools/make_world_sql.py.

Eighteen encounters worth 3040 XP and the zone's quests 760 (tools/quests_wetlands.py): clearing the Wetlands is level
5 (the D&D table: 6500 total). Nine are conversations (tools/dialogue_wetlands.py). Every leader stands on a stock spawn point of its own kind, companions on
(or beside) theirs, checked against the collision data with tools/fix_spawns.py and tools/check_trees.py. Nothing
stands in the water: the drowned crew have come ashore.
Stat blocks are sized for a solo level-4 character: CR 1/2 - 1 rank and file, bosses CR 2 - 3.
"""
import dialogue_wetlands

G = 9000000                     # CUSTOM_GUID; Wetlands spawns are G + 501..699

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    # Bluegill murlocs
    1024: ("Bluegill Murloc - reed-lurker", 12, 13, 9, 12, 13, 12, 7, 10, 7, "Claws", 5, "1d6+4", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1025: ("Bluegill Puddlejumper - spear-fisher", 12, 11, 12, 11, 15, 11, 7, 10, 7, "Fishing Spear", 5, "1d6+4", "Piercing",
           "Thrown Spear", 5, "1d6+4", "Piercing", 12, 50, ""),
    1026: ("Bluegill Forager - fish-carrier", 12, 13, 9, 12, 13, 12, 7, 10, 7, "Claws", 5, "1d6+4", "Slashing",
           "Slung Shell", 4, "1d4+3", "Bludgeoning", 12, 50, ""),
    1259: ("Gobbler - a murloc that eats everything", 13, 36, 9, 16, 12, 16, 6, 10, 8, "Gulping Bite", 6, "3d6+4", "Piercing",
           "", 0, "", "Piercing", 0, 150, ""),
    # beasts of the marsh
    1400: ("Wetlands Crocolisk - mud ambusher", 13, 24, 9, 16, 10, 14, 2, 10, 5, "Bite", 6, "1d12+5", "Piercing",
           "", 0, "", "Piercing", 0, 75, ""),
    1417: ("Young Wetlands Crocolisk", 12, 15, 9, 14, 10, 13, 2, 10, 5, "Bite", 5, "1d10+4", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    1032: ("Black Ooze - bog slime", 8, 26, 6, 14, 6, 14, 1, 6, 1, "Pseudopod", 5, "1d6+4", "Acid",
           "", 0, "", "Acid", 0, 50, "Acid,Slashing"),
    1031: ("Crimson Ooze - tomb slime", 8, 32, 6, 15, 6, 15, 1, 6, 1, "Pseudopod", 5, "1d10+4", "Acid",
           "", 0, "", "Acid", 0, 75, "Acid,Slashing"),
    1020: ("Mottled Raptor - pack hunter", 13, 16, 12, 14, 15, 12, 3, 12, 5, "Claws", 5, "1d10+4", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1021: ("Mottled Screecher - pack caller", 13, 13, 12, 12, 16, 11, 3, 12, 5, "Bite", 5, "1d6+4", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    1022: ("Mottled Scytheclaw - Sarltooth's mate", 13, 20, 12, 15, 15, 13, 3, 12, 5, "Scything Claws", 6, "1d12+4", "Slashing",
           "", 0, "", "Slashing", 0, 75, ""),
    1353: ("Sarltooth - the old raptor of the dig", 14, 46, 12, 17, 15, 15, 3, 13, 6, "Scything Claws", 7, "3d6+4", "Slashing",
           "", 0, "", "Slashing", 0, 200, ""),
    1015: ("Highland Raptor - pack hunter", 13, 18, 12, 14, 15, 12, 3, 12, 5, "Claws", 5, "1d10+4", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    1016: ("Highland Lashtail", 13, 16, 12, 13, 15, 12, 3, 12, 5, "Tail Lash", 5, "1d6+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, ""),
    1017: ("Highland Scytheclaw - pack leader", 13, 23, 12, 16, 15, 13, 3, 12, 5, "Scything Claws", 6, "1d12+5", "Slashing",
           "", 0, "", "Slashing", 0, 75, ""),
    1112: ("Leech Widow - blood-drinking spider", 14, 40, 12, 15, 16, 13, 2, 12, 4, "Draining Bite", 6, "1d12+5", "Piercing",
           "Web", 6, "2d4+3", "Bludgeoning", 9, 200, "Poison"),
    1111: ("Leech Stalker - spider", 13, 13, 12, 12, 15, 11, 2, 10, 4, "Bite", 5, "1d6+4", "Piercing",
           "", 0, "", "Piercing", 0, 50, "Poison"),
    1041: ("Fen Lord - the walking bog", 13, 48, 6, 18, 8, 16, 5, 12, 6, "Slam", 5, "2d6+5", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 200, "Cold,Lightning"),
    1040: ("Fen Creeper - lashing reeds", 12, 16, 6, 14, 10, 13, 3, 10, 4, "Lash", 4, "1d8+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 50, "Cold"),
    1043: ("Lost Whelp - red dragonling", 13, 14, 12, 10, 14, 12, 6, 10, 8, "Bite", 5, "1d6+4", "Piercing",
           "Fire Spit", 5, "1d8+2", "Fire", 15, 50, "Fire"),
    1042: ("Red Whelp - dragonling", 13, 16, 12, 11, 14, 12, 6, 10, 8, "Bite", 5, "1d6+4", "Piercing",
           "Fire Spit", 5, "1d10+2", "Fire", 15, 75, "Fire"),
    1044: ("Flamesnorting Whelp - dragonling", 13, 18, 12, 11, 14, 13, 6, 10, 8, "Bite", 5, "1d6+4", "Piercing",
           "Flame Snort", 6, "3d6", "Fire", 12, 75, "Fire"),
    # Mosshide gnolls
    1007: ("Mosshide Gnoll - spear", 13, 16, 9, 14, 12, 12, 7, 10, 7, "Spear", 5, "1d6+4", "Piercing",
           "Thrown Spear", 5, "1d6+4", "Piercing", 12, 50, ""),
    1008: ("Mosshide Mongrel - runt", 12, 14, 9, 13, 13, 12, 6, 10, 6, "Bite", 5, "1d6+4", "Piercing",
           "", 0, "", "Piercing", 0, 50, ""),
    1012: ("Mosshide Brute - Gnawbone's muscle", 12, 25, 9, 17, 10, 15, 6, 9, 7, "Club", 5, "1d10+3", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 75, ""),
    1011: ("Mosshide Trapper - Gnawbone's eyes", 13, 16, 9, 12, 15, 12, 8, 12, 7, "Hatchet", 4, "1d6+2", "Slashing",
           "Thrown Hatchet", 4, "1d6+2", "Slashing", 12, 50, ""),
    14425: ("Gnawbone - gnoll toll-keeper", 14, 46, 9, 17, 13, 15, 8, 12, 9, "Bone Flail", 5, "2d6+3", "Bludgeoning",
            "", 0, "", "Bludgeoning", 0, 200, ""),
    # Dragonmaw orcs
    2103: ("Dragonmaw Scout - pass picket", 13, 15, 9, 12, 15, 12, 9, 12, 8, "Shortsword", 4, "1d6+3", "Slashing",
           "Shortbow", 4, "1d6+3", "Piercing", 24, 50, ""),
    2102: ("Dragonmaw Grunt - pass picket", 14, 19, 9, 15, 11, 14, 8, 9, 8, "Axe", 4, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 75, ""),
    2090: ("Ma'ruk Wyrmscale - warden of the pass", 15, 42, 9, 17, 12, 15, 10, 11, 12, "Battleaxe", 5, "1d10+5", "Slashing",
           "Throwing Axe", 4, "1d6+4", "Slashing", 12, 200, ""),
    1034: ("Dragonmaw Raider - Angerfang warrior", 14, 20, 9, 16, 12, 14, 8, 9, 8, "Axe", 6, "1d10+5", "Slashing",
           "Throwing Axe", 5, "1d8+5", "Slashing", 12, 75, ""),
    1057: ("Dragonmaw Bonewarder - death-speaker", 12, 16, 9, 9, 12, 12, 12, 13, 10, "Bone Staff", 3, "1d6+2", "Bludgeoning",
           "Shadow Bolt", 6, "1d10+2", "Necrotic", 18, 75, ""),
    1035: ("Dragonmaw Swamprunner - skirmisher", 13, 16, 12, 13, 16, 12, 9, 12, 8, "Hand Axes", 6, "1d8+5", "Slashing",
           "Throwing Axe", 6, "1d8+5", "Slashing", 12, 75, ""),
    1036: ("Dragonmaw Centurion - the chieftain's sword", 16, 26, 9, 16, 12, 15, 10, 10, 11, "Longsword", 5, "1d8+3", "Slashing",
           "", 0, "", "Slashing", 0, 100, ""),
    1038: ("Dragonmaw Shadowwarder - the chieftain's seer", 12, 20, 9, 9, 13, 13, 14, 13, 11, "Staff", 2, "1d6", "Bludgeoning",
           "Shadow Bolt", 5, "2d6", "Necrotic", 18, 100, ""),
    2091: ("Chieftain Nek'rosh - lord of the Dragonmaw", 16, 65, 9, 18, 12, 16, 11, 12, 14, "Great Axe", 6, "1d12+4", "Slashing",
           "Hurled Spear", 5, "1d8+4", "Piercing", 12, 350, ""),
    # the drowned crew of the Intrepid
    1157: ("Cursed Sailor - drowned deckhand", 12, 18, 9, 14, 10, 14, 6, 9, 5, "Cutlass", 5, "1d10+4", "Slashing",
           "", 0, "", "Slashing", 0, 50, "Poison,Necrotic"),
    1158: ("Cursed Marine - drowned marine", 14, 22, 9, 15, 11, 14, 7, 10, 6, "Boarding Axe", 5, "1d10+4", "Slashing",
           "Sodden Pistol", 4, "1d8+2", "Piercing", 15, 75, "Poison,Necrotic"),
    1159: ("First Mate Snellig - drowned", 14, 30, 9, 16, 11, 15, 9, 11, 9, "Belaying Pin", 5, "1d8+4", "Bludgeoning",
           "", 0, "", "Bludgeoning", 0, 100, "Poison,Necrotic"),
    1160: ("Captain Halyndor - drowned, still calling the roll", 15, 52, 9, 16, 14, 15, 12, 13, 14, "Cursed Sabre", 6, "2d8+3",
           "Slashing", "Drowning Glare", 5, "1d10+3", "Necrotic", 15, 250, "Poison,Necrotic"),
    # Dark Iron dwarves
    1052: ("Dark Iron Saboteur - cask-bearer", 14, 20, 7.5, 15, 11, 14, 11, 10, 9, "Hammer", 4, "1d8+2", "Bludgeoning",
           "Pistol", 4, "1d8+1", "Piercing", 15, 75, "Fire"),
    1054: ("Dark Iron Demolitionist - cask-bearer", 12, 18, 7.5, 12, 14, 13, 13, 10, 8, "Hammer", 3, "1d6+1", "Bludgeoning",
           "Blasting Charge", 4, "2d6", "Fire", 10, 75, "Fire"),
    1364: ("Balgaras the Foul - blasting-oil brewer", 15, 55, 7.5, 16, 12, 16, 14, 11, 12, "Ladle and Hammer", 5, "2d6+3",
           "Bludgeoning", "Flask of Blasting Oil", 5, "2d6+2", "Fire", 12, 300, "Fire"),
}

# venomous bites: entry -> (CON save DC, poison dice)
VENOM = {
    1112: (12, "2d6"),      # Leech Widow
    1111: (10, "1d6"),      # Leech Stalker
}

# (encounter id, zone, name, aggro (talk range for talkers), join, xp per player (first clear), dialogue node, after
#  line for a character who already resolved it, [(guid, entry, x, y, z, o)])
ENCOUNTERS = [
    (50, 5, "Bluegill Shallows", 13, 30, 104, 0, "", [
        (G + 501, 1024, -3274.9, -968.8, 8.1, 1.0),
        (G + 502, 1025, -3279.5, -973.0, 8.1, 4.0),
        (G + 503, 1025, -3277.5, -960.0, 8.0, 5.5),
    ]),
    (51, 5, "The Gobbler", 12, 30, 160, 0, "", [
        (G + 511, 1259, -3245.9, -1136.7, 9.2, 2.0),
        (G + 512, 1026, -3239.5, -1130.5, 9.2, 4.0),
        (G + 513, 1026, -3252.0, -1129.5, 9.2, 5.3),
    ]),
    (52, 5, "Crocolisk Wallow", 13, 30, 96, 0, "", [
        (G + 521, 1400, -3102.2, -1932.4, 9.4, 1.5),
        (G + 522, 1417, -3095.5, -1926.0, 9.4, 4.2),
    ]),
    (53, 5, "The Slime Pools", 12, 30, 104, 0, "", [
        (G + 531, 1031, -2913.9, -2211.1, 21.7, 2.0),
        (G + 532, 1032, -2906.5, -2205.0, 21.7, 3.5),
        (G + 533, 1032, -2920.5, -2204.0, 21.7, 5.0),
    ]),
    (54, 5, "Mottled Raptors", 14, 30, 144, 0, "", [
        (G + 541, 1020, -3558.4, -1355.2, 9.7, 1.0),
        (G + 542, 1020, -3551.0, -1348.5, 9.7, 4.0),
        (G + 543, 1021, -3565.5, -1347.5, 9.7, 5.5),
    ]),
    (55, 5, "Sarltooth", 15, 32, 192, 0, "", [
        (G + 551, 1353, -3567.6, -1765.0, 80.9, 1.0),
        (G + 552, 1022, -3554.1, -1746.7, 78.8, 4.0),
    ]),
    (56, 5, "Mosshide Camp", 12, 30, 144, 0, "", [
        (G + 561, 1007, -4052.1, -3002.1, 13.3, 1.0),
        (G + 562, 1008, -4045.5, -2996.0, 13.3, 3.8),
        (G + 563, 1008, -4058.5, -2995.0, 13.3, 5.4),
    ]),
    (57, 5, "The Leech Widow", 14, 30, 176, 0, "", [
        (G + 571, 1112, -3780.0, -2344.5, 34.5, 1.0),
        (G + 572, 1111, -3773.5, -2337.2, 35.2, 4.0),
        (G + 573, 1111, -3787.0, -2337.5, 34.5, 5.5),
    ]),
    (58, 5, "Ma'ruk's Patrol", 13, 32, 192, 0, "", [
        (G + 581, 2090, -4206.8, -2377.1, 216.9, 0.0),
        (G + 582, 2103, -4198.8, -2380.0, 209.7, 3.1),
        (G + 583, 2102, -4215.2, -2375.7, 217.2, 0.0),
    ]),
    (59, 5, "The Drowned Crew", 14, 30, 160, 0, "", [
        (G + 591, 1158, -3086.7, -948.3, 7.5, 1.0),
        (G + 592, 1157, -3080.0, -942.0, 7.5, 4.0),
        (G + 593, 1157, -3093.5, -941.5, 7.5, 5.5),
    ]),
    (60, 5, "Captain Halyndor", 13, 32, 240, 0, "", [
        (G + 601, 1160, -2994.9, -1073.9, 9.2, 1.0),
        (G + 602, 1159, -2990.3, -1069.4, 7.9, 4.0),
    ]),
    (61, 5, "Gnawbone's Pack", 13, 32, 192, 0, "", [
        (G + 611, 14425, -3055.3, -1688.9, 9.6, 1.0),
        (G + 612, 1012, -3061.5, -1681.0, 9.5, 5.0),
        (G + 613, 1011, -3063.0, -1695.5, 10.5, 0.5),
    ]),
    (62, 5, "The Fen Lord", 14, 32, 160, 0, "", [
        (G + 621, 1041, -2881.3, -1723.1, 7.8, 1.0),
        (G + 622, 1040, -2878.0, -1716.5, 7.0, 4.0),
        (G + 623, 1040, -2882.3, -1714.5, 7.8, 5.5),
    ]),
    (63, 5, "Angerfang Raiders", 14, 32, 176, 0, "", [
        (G + 631, 1034, -3399.8, -2284.9, 51.9, 1.0),
        (G + 632, 1057, -3399.5, -2274.1, 51.9, 4.7),
        (G + 633, 1035, -3409.5, -2284.1, 51.9, 0.0),
    ]),
    (64, 5, "Chieftain Nek'rosh", 13, 35, 280, 0, "", [
        (G + 641, 2091, -3654.3, -2600.7, 52.0, 0.0),
        (G + 642, 1036, -3639.6, -2599.1, 52.0, 3.1),
        (G + 643, 1038, -3646.2, -2607.0, 51.9, 2.0),
    ]),
    (65, 5, "Highland Pack", 14, 30, 120, 0, "", [
        (G + 651, 1017, -2985.2, -2586.0, 15.5, 1.0),
        (G + 652, 1015, -2978.0, -2579.5, 15.5, 4.0),
        (G + 653, 1016, -2992.0, -2578.5, 15.5, 5.5),
    ]),
    (66, 5, "The Lost Whelps", 14, 30, 160, 0, "", [
        (G + 661, 1042, -3485.0, -3139.5, 22.3, 1.0),
        (G + 662, 1043, -3478.0, -3133.0, 22.3, 4.0),
        (G + 663, 1044, -3492.0, -3132.0, 22.3, 5.5),
    ]),
    (67, 5, "Balgaras the Foul", 13, 32, 240, 0, "", [
        (G + 671, 1364, -2929.6, -2973.8, 30.6, 3.0),
        (G + 672, 1052, -2937.5, -2982.0, 31.5, 1.2),
        (G + 673, 1054, -2935.5, -2966.5, 30.8, 0.0),
    ]),
]

START = dialogue_wetlands.START
ENCOUNTERS = [e[:6] + START.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]
DIALOGUE = dialogue_wetlands.DIALOGUE
DIALOGUE_SETTINGS = dialogue_wetlands.SETTINGS

# the zone itself: (zone id, name, level, AreaTable ids, gate text) - it replaces Loch Modan's "closed" placeholder
ZONE = (5, "Wetlands", 4, "11", 'A mountaineer at Algaz Station calls after you: "The Wetlands? With Loch Modan still '
        'crawling? The Dragonmaw will have you for breakfast, friend."')
CLEAR_TEXT = ("The Wetlands are safe again - Menethil's road is open from the harbour to the pass. North, over the "
              "Thandol Span, lie the Arathi Highlands.")

# the zones past the Wetlands: Arathi (tools/arathi.py) is built, so nothing is closed from here
CLOSED = []
