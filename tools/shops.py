"""Shops: 5e weapons, armour and potions, sold by villagers (tools/townsfolk.py talks; "Browse their wares").

Stock WoW items are rewritten into the 5e list (the look stays, the numbers become D&D): weapon dice are stored as
dmg_min = count, dmg_max = count * sides; body armour 'armor' >= 10 is its base AC (cloth / leather: + DEX, mail
(medium): + DEX max 2, plate (heavy): no DEX); a shield's armor 2 is +2 AC. Prices are the 5e price at
1 gp = 1 silver (100 copper); vendors buy back at half. Built into the world SQL by tools/make_world_sql.py.
"""

GP = 100   # copper per gold piece

# entry: (name, kind, numbers, price in gp, description)
#   kind "weapon": numbers = (dice count, sides);  "armor": numbers = AC;  "potion": numbers unused
ITEMS = {
    # simple melee
    2139:  ("Dagger", "weapon", (1, 4), 2, "Simple melee weapon, finesse. 1d4 Piercing."),
    35:    ("Quarterstaff", "weapon", (1, 6), 1, "Simple melee weapon. 1d6 Bludgeoning."),
    2134:  ("Handaxe", "weapon", (1, 6), 5, "Simple melee weapon. 1d6 Slashing."),
    2130:  ("Mace", "weapon", (1, 6), 5, "Simple melee weapon. 1d6 Bludgeoning."),
    # martial melee
    3455:  ("Shortsword", "weapon", (1, 6), 10, "Martial melee weapon. 1d6 Slashing."),
    2027:  ("Scimitar", "weapon", (1, 6), 25, "Martial melee weapon. 1d6 Slashing."),
    2488:  ("Longsword", "weapon", (1, 8), 15, "Martial melee weapon. 1d8 Slashing."),
    20850: ("Battleaxe", "weapon", (1, 8), 10, "Martial melee weapon. 1d8 Slashing."),
    2048:  ("Warhammer", "weapon", (1, 8), 15, "Martial melee weapon. 1d8 Bludgeoning."),
    12282: ("Greataxe", "weapon", (1, 12), 30, "Martial melee weapon, two-handed. 1d12 Slashing."),
    49778: ("Greatsword", "weapon", (2, 6), 50, "Martial melee weapon, two-handed. 2d6 Slashing."),
    5579:  ("Maul", "weapon", (2, 6), 10, "Martial melee weapon, two-handed. 2d6 Bludgeoning."),
    15810: ("Glaive", "weapon", (1, 10), 20, "Martial melee weapon, two-handed. 1d10 Slashing."),
    # ranged
    2504:  ("Shortbow", "weapon", (1, 6), 25, "Simple ranged weapon. 1d6 Piercing. Range 30 m."),
    15807: ("Light Crossbow", "weapon", (1, 8), 25, "Simple ranged weapon. 1d8 Piercing. Range 30 m."),
    2506:  ("Longbow", "weapon", (1, 8), 50, "Martial ranged weapon. 1d8 Piercing. Range 30 m."),
    15808: ("Heavy Crossbow", "weapon", (1, 10), 50, "Martial ranged weapon. 1d10 Piercing. Range 30 m."),
    # the stock starting outfits' weapons (make_world_sql.starter_armour lists them): their own names, 5e numbers
    36:    ("Worn Mace", "weapon", (1, 6), 5, "Simple melee weapon. 1d6 Bludgeoning."),
    2092:  ("Worn Dagger", "weapon", (1, 4), 2, "Simple melee weapon, finesse. 1d4 Piercing."),
    20982: ("Sharp Dagger", "weapon", (1, 4), 2, "Simple melee weapon, finesse. 1d4 Piercing."),
    50055: ("Worn Dirk", "weapon", (1, 4), 2, "Simple melee weapon, finesse. 1d4 Piercing."),
    50057: ("Sharp Dirk", "weapon", (1, 4), 2, "Simple melee weapon, finesse. 1d4 Piercing."),
    3661:  ("Handcrafted Staff", "weapon", (1, 6), 1, "Simple melee weapon. 1d6 Bludgeoning."),
    20978: ("Apprentice's Staff", "weapon", (1, 6), 1, "Simple melee weapon. 1d6 Bludgeoning."),
    2361:  ("Battleworn Hammer", "weapon", (2, 6), 10, "Martial melee weapon, two-handed (a maul). 2d6 Bludgeoning."),
    23346: ("Battleworn Claymore", "weapon", (2, 6), 50, "Martial melee weapon, two-handed (a greatsword). 2d6 Slashing."),
    20980: ("Warder's Shortbow", "weapon", (1, 6), 25, "Simple ranged weapon. 1d6 Piercing. Range 30 m."),
    23347: ("Weathered Crossbow", "weapon", (1, 8), 25, "Simple ranged weapon (a light crossbow). 1d8 Piercing. Range 30 m."),
    2508:  ("Old Blunderbuss", "weapon", (1, 10), 50, "Martial ranged weapon (a firearm). 1d10 Piercing. Range 30 m."),
    25861: ("Crude Throwing Axe", "weapon", (1, 6), 5, "Simple weapon, thrown (a handaxe). 1d6 Slashing."),
    28979: ("Light Throwing Knife", "weapon", (1, 4), 2, "Simple weapon, finesse, thrown (a dagger). 1d4 Piercing."),
    # armour
    56:    ("Padded Robe", "armor", 11, 5, "Light armour: Armour Class 11 + Dexterity modifier."),
    799:   ("Leather Armor", "armor", 11, 10, "Light armour: Armour Class 11 + Dexterity modifier."),
    6524:  ("Studded Leather", "armor", 12, 45, "Light armour: Armour Class 12 + Dexterity modifier."),
    22953: ("Chain Shirt", "armor", 13, 50, "Medium armour: Armour Class 13 + Dexterity modifier (max 2)."),
    285:   ("Scale Mail", "armor", 14, 50, "Medium armour: Armour Class 14 + Dexterity modifier (max 2)."),
    7418:  ("Breastplate", "armor", 14, 400, "Medium armour: Armour Class 14 + Dexterity modifier (max 2)."),
    9928:  ("Half Plate", "armor", 15, 750, "Medium armour: Armour Class 15 + Dexterity modifier (max 2)."),
    8157:  ("Ring Mail", "armor", 14, 30, "Heavy armour: Armour Class 14."),
    9286:  ("Chain Mail", "armor", 16, 75, "Heavy armour: Armour Class 16."),
    14821: ("Splint", "armor", 17, 200, "Heavy armour: Armour Class 17."),
    9966:  ("Plate Armor", "armor", 18, 1500, "Heavy armour: Armour Class 18."),
    2362:  ("Shield", "armor", 2, 10, "Shield: +2 Armour Class."),
    # potions (their spells heal 2d4+2 and 4d4+4: tools/make_patch.py)
    118:   ("Potion of Healing", "potion", None, 50, "Drink to regain 2d4+2 hit points."),
    858:   ("Potion of Greater Healing", "potion", None, 150, "Drink to regain 4d4+4 hit points."),
    1710:  ("Potion of Superior Healing", "potion", None, 450, "Drink to regain 8d4+8 hit points."),
    # spell scrolls: anyone can read one - no slot, and it goes off with the scroll's own numbers (DC 13 / +5 to hit for 1st
    # and 2nd level, DC 15 / +7 for 3rd and 4th). numbers = (spell id, spell level). 3rd level: 500 gp at the level 4 - 5
    # towns' alchemists; 4th level: 1200 gp at two of them, and in finds and on the creatures that carry them
    954:   ("Scroll of Healing Word", "scroll", (201003, 1), 50, "Read it to cast Healing Word (an ally within 18 m heals 1d4 + 3)."),
    955:   ("Scroll of Cure Wounds", "scroll", (201004, 1), 50, "Read it to cast Cure Wounds (a touch heals 1d8 + 3)."),
    1180:  ("Scroll of Bless", "scroll", (201311, 1), 60, "Read it to cast Bless (three allies add 1d4 to attacks and saves)."),
    1181:  ("Scroll of Sleep", "scroll", (201213, 1), 60, "Read it to cast Sleep (5d8 hit points' worth of creatures doze off)."),
    3012:  ("Scroll of Misty Step", "scroll", (200122, 2), 120, "Read it to cast Misty Step (a Bonus Action teleport of 9 m)."),
    3013:  ("Scroll of Hold Person", "scroll", (200124, 2), 120, "Read it to cast Hold Person (DC 13 Wisdom save or paralysed)."),
    1477:  ("Scroll of Web", "scroll", (201222, 2), 120, "Read it to cast Web (DC 13 Dexterity save or restrained)."),
    1478:  ("Scroll of Fireball", "scroll", (200131, 3), 500, "Read it to cast Fireball (8d6 Fire in a 6 m blast, DC 15)."),
    1711:  ("Scroll of Hypnotic Pattern", "scroll", (201006, 3), 500, "Read it to cast Hypnotic Pattern (DC 15 Wisdom save or "
            "entranced)."),
    1712:  ("Scroll of Spirit Guardians", "scroll", (201331, 3), 500, "Read it to cast Spirit Guardians (3d8 Radiant around you, "
            "DC 15)."),
    # more of the lower levels (the stock stat scrolls, rewritten)
    2290:  ("Scroll of Magic Missile", "scroll", (200111, 1), 50, "Read it to cast Magic Missile (three darts, 1d4 + 1 Force "
            "each)."),
    2289:  ("Scroll of Shatter", "scroll", (200123, 2), 120, "Read it to cast Shatter (3d8 Thunder in a 3 m blast, DC 13)."),
    4424:  ("Scroll of Mirror Image", "scroll", (201724, 2), 120, "Read it to cast Mirror Image (three doubles take attacks "
            "meant for you)."),
    4426:  ("Scroll of Blindness", "scroll", (201723, 2), 120, "Read it to cast Blindness (DC 13 Constitution or blinded)."),
    4419:  ("Scroll of Lightning Bolt", "scroll", (200132, 3), 500, "Read it to cast Lightning Bolt (8d6 Lightning in a 30 m "
            "line, DC 15)."),
    4421:  ("Scroll of Revivify", "scroll", (201737, 3), 500, "Read it to cast Revivify (a friend who fell in this fight comes "
            "back with 1 hit point)."),
    4422:  ("Scroll of Haste", "scroll", (201731, 3), 500, "Read it to cast Haste (+2 AC, double speed, one more swing; "
            "a turn lost when it ends)."),
    4425:  ("Scroll of Dispel Magic", "scroll", (201733, 3), 500, "Read it to cast Dispel Magic (a friend's spell conditions "
            "end, or a foe's own spells)."),
    # 4th level: no character has the slots for these yet - only scrolls (DC 15, +7)
    10305: ("Scroll of Ice Storm", "scroll", (201741, 4), 1200, "Read it to cast Ice Storm (2d8 Bludgeoning and 4d6 Cold in a "
            "6 m radius, DC 15)."),
    10306: ("Scroll of Blight", "scroll", (201742, 4), 1200, "Read it to cast Blight (8d8 Necrotic, DC 15 Constitution, half "
            "on a success)."),
    10307: ("Scroll of Vitriolic Sphere", "scroll", (201743, 4), 1200, "Read it to cast Vitriolic Sphere (10d4 Acid in a 6 m "
            "burst, DC 15; 5d4 more on a failure)."),
    10308: ("Scroll of Banishment", "scroll", (201744, 4), 1200, "Read it to cast Banishment (DC 15 Charisma or gone while you "
            "hold the spell)."),
    10309: ("Scroll of Greater Invisibility", "scroll", (201745, 4), 1200, "Read it to cast Greater Invisibility (attacks "
            "with advantage, attacked at disadvantage)."),
    10310: ("Scroll of Stoneskin", "scroll", (201746, 4), 1200, "Read it to cast Stoneskin (weapon damage halved while you "
            "hold the spell)."),
    27498: ("Scroll of Death Ward", "scroll", (201747, 4), 1200, "Read it to cast Death Ward (the first blow that would drop "
            "you leaves 1 hit point)."),
    27499: ("Scroll of Dimension Door", "scroll", (201748, 4), 1200, "Read it to cast Dimension Door (teleport up to 45 m)."),
    27500: ("Scroll of Black Tentacles", "scroll", (201749, 4), 1200, "Read it to cast Black Tentacles (a 6 m radius: DC 15 "
            "Dexterity or 3d6 and restrained, each turn)."),
    27501: ("Scroll of Phantasmal Killer", "scroll", (201750, 4), 1200, "Read it to cast Phantasmal Killer (DC 15 Wisdom or "
            "terrified, 4d10 Psychic each turn it fails)."),
    27502: ("Scroll of Fire Shield", "scroll", (201751, 4), 1200, "Read it to cast Fire Shield (cold halved; melee attackers "
            "take 2d8 Fire)."),
    # special arrows (an Action with a bow or crossbow equipped: the shot, and the arrow's effect on a hit). Rare and dear:
    # stock deprecated arrows made consumables (their class and icon are in Item.dbc: ITEM_DBC in make_patch.py).
    # numbers = (spell id, quality)
    2514:  ("Arrow of Fire", "arrow", (201401, 2), 40, "Fire it from a bow or crossbow: on a hit, +1d6 Fire and the target "
            "catches fire."),
    2517:  ("Arrow of Ice", "arrow", (201402, 2), 40, "Fire it from a bow or crossbow: on a hit, +1d6 Cold and the target is "
            "slowed."),
    3029:  ("Arrow of Acid", "arrow", (201403, 2), 40, "Fire it from a bow or crossbow: on a hit, +1d6 Acid and -2 Armour Class "
            "for two rounds."),
    3031:  ("Arrow of Lightning", "arrow", (201404, 3), 80, "Fire it from a bow or crossbow: on a hit, +1d6 Lightning, and it "
            "leaps to another foe."),
    2103:  ("Arrow of Slaying", "arrow", (201405, 3), 100, "Fire it from a bow or crossbow: on a hit, +2d8 against anything that "
            "isn't a humanoid."),
    # grenades (an Action, anyone: a 3 m burst at up to 18 m, Dexterity save DC 13). Stock engineering bombs, already throwable
    16005: ("Alchemist's Fire", "grenade", (201411, 1), 50, "Throw it: 2d4 Fire in a 3 m burst, and whatever fails its save "
            "catches fire."),
    18512: ("Acid Vial", "grenade", (201412, 1), 50, "Throw it: 2d6 Acid in a 3 m burst, and whatever fails its save loses 2 "
            "Armour Class for two rounds."),
    10562: ("Smokepowder Bomb", "grenade", (201413, 2), 100, "Throw it: 3d6 Fire in a 3 m burst."),
    13180: ("Holy Water", "grenade", (201414, 1), 25, "Throw it: 2d6 Radiant to the undead and demons in a 3 m burst."),
    32413: ("Frost Bomb", "grenade", (201415, 2), 75, "Throw it: 2d4 Cold in a 3 m burst, and whatever fails its save is "
            "knocked prone."),
}

SIMPLE = [2139, 35, 2134, 2130]
MARTIAL = [3455, 2027, 2488, 20850, 2048, 12282, 49778, 5579, 15810]
RANGED = [2504, 15807, 2506, 15808]
LIGHT_MEDIUM = [56, 799, 6524, 22953, 285, 2362]
ALL_ARMOR = [56, 799, 6524, 22953, 285, 7418, 9928, 8157, 9286, 14821, 9966, 2362]
POTIONS = [118, 858]
SCROLLS1 = [954, 955, 1180, 1181, 2290]    # 1st level: the early towns' supply sellers
SCROLLS2 = [3012, 3013, 1477, 2289, 4424, 4426]   # 2nd level: the later towns'
ARROWS1 = [2514, 2517, 3029]               # the archers of the bigger towns
ARROWS2 = ARROWS1 + [3031, 2103]           # and the rare ones, later on
SCROLLS3 = [1478, 1711, 1712, 4419, 4421, 4422, 4425]   # 3rd level: the alchemists of the level 4 - 5 towns, dear
SCROLLS4A = [10305, 27502, 10310, 27499]   # 4th level (dearer still): Thorium Point's alchemist...
SCROLLS4B = [10308, 27498, 10309, 27500]   # ...and Refuge Pointe's. (Blight, Vitriolic Sphere, Phantasmal Killer: finds only)
GRENADES1 = [16005, 18512, 13180]          # alchemists and general goods
GRENADES2 = GRENADES1 + [10562, 32413]     # the engineers' towns

# vendor (creature entry) -> what it sells. Coldridge keeps to the basics; Kharanos has the full range.
SHOPS = {
    945:  SIMPLE + [3455, 2488, 2504, 15807],          # Rybrad Coldbank, Anvilmar weaponsmith
    1104: LIGHT_MEDIUM,                                 # Grundel Harkin, Anvilmar armourer
    829:  [118],                                        # Adlin Pridedrift, Anvilmar provisioner
    1273: SIMPLE + MARTIAL,                             # Grawn Thromwyn, Kharanos weaponsmith
    1243: RANGED,                                       # Hegnar Rumbleshot, gunsmith (bows and crossbows here)
    # (no special arrows or grenades in Dun Morogh: the first come in Loch Modan)
    1240: ALL_ARMOR,                                    # Boran Ironclink, Kharanos armourer
    1238: [56, 799, 6524],                              # Gamili Frosthide, cloth and leather
    1691: POTIONS + SCROLLS1,                           # Kreg Bilmn, Kharanos general supplies
    2326: POTIONS,                                      # Thamner Pol, chirurgeon
    3177: SIMPLE + [20850, 2048, 12282],                # Turuk Amberstill, dwarven weaponsmith (axes and hammers)
    # Loch Modan
    1682: POTIONS + SCROLLS1 + [13180],                 # Yanni Stoutheart, Thelsamar general supplies (and holy water)
    167:  SIMPLE + MARTIAL,                             # Morhan Coppertongue, Thelsamar metalsmith
    1469: RANGED + [16005],                             # Vrok Blunderblast, Thelsamar gunsmith (and a firebomb or two)
    # the Wetlands: Menethil Harbor
    1441: SIMPLE + MARTIAL,                             # Brak Durnad, weaponsmith
    1450: ALL_ARMOR,                                    # Brahnmar, armourer
    1461: RANGED,                                       # Murndan Derth, gunsmith
    1459: RANGED + ARROWS1,                             # Naela Trance, bowyer
    1453: POTIONS + SCROLLS1 + SCROLLS2 + SCROLLS3 + GRENADES1,   # Dewin Shimmerdawn, alchemy supplies
    1452: POTIONS,                                      # Gruham Rumdnul, general supplies
    1362: ALL_ARMOR,                                    # Gothor Brumn, Algaz Station armourer
    222:  [35, 2130, 2048, 5579],                       # Nillen Andemar, macecrafter
    954:  [56, 799, 6524],                              # Kat Sampson, Farstrider Lodge leather
    1685: POTIONS,                                      # Xandar Goodbeard, Farstrider Lodge supplies
    1687: RANGED,                                       # Cliff Hadin, Farstrider Lodge bowyer
    # the Badlands: Rigglefuzz's goblin camp
    9179: SIMPLE + MARTIAL + ALL_ARMOR + GRENADES2,     # Jazzrik, blacksmithing supplies (goblins: bombs)
    # Ironforge (what's left of its markets under the regency)
    5101: POTIONS + SCROLLS1 + SCROLLS2 + GRENADES1,    # Bryllia Ironbrand, general goods
    5102: SIMPLE + MARTIAL,                             # Dolman Steelfury, weapons
    5106: ALL_ARMOR,                                    # Bromiir Ormsen, heavy armour
    5123: RANGED + ARROWS1,                             # Bretta Goldfury, guns (and bows)
    5129: LIGHT_MEDIUM,                                 # Lissyphus Finespindle, light armour
    # Stormwind (its markets under the Lord Protector's tolls)
    1285: POTIONS,                                      # Thurman Mullby, general goods
    1287: SIMPLE + MARTIAL,                             # Marda Weller, weapons
    1289: SIMPLE + MARTIAL,                             # Gunther Weller, weapons
    1323: ALL_ARMOR,                                    # Osric Strang, heavy armour
    1341: ALL_ARMOR,                                    # Wilhelm Strang, mail armour
    1297: RANGED,                                       # Lina Stover, bows and guns
    1298: RANGED + ARROWS2,                             # Frederick Stover, bows and arrows
    1314: LIGHT_MEDIUM,                                 # Duncan Cullen, light armour
    1319: [2362],                                       # Bryan Cross, shields
    1320: [56, 799, 6524],                              # Seoman Griffith, leather armour
    1313: POTIONS + SCROLLS1 + SCROLLS2 + SCROLLS3 + GRENADES1,   # Maria Lumere, alchemy supplies
    5509: SIMPLE + [20850, 2048, 12282],                # Kathrum Axehand, axes (the Dwarven District)
    5510: RANGED,                                       # Thulman Flintcrag, guns
    # Elwynn Forest: Goldshire, Northshire, Eastvale, the Westbrook garrison
    54:   SIMPLE + MARTIAL,                             # Corina Steele, Goldshire weaponsmith
    2046: ALL_ARMOR,                                    # Andrew Krighton, Goldshire armourer
    74:   [56, 799, 6524],                              # Kurran Steele, cloth and leather
    151:  POTIONS + SCROLLS1,                           # Brog Hamfist, general supplies
    2329: POTIONS,                                      # Michelle Belle, physician
    78:   SIMPLE + [3455, 2488, 2504, 15807],           # Janos Hammerknuckle, Northshire weaponsmith
    1213: LIGHT_MEDIUM,                                 # Godric Rothgar, Northshire armourer
    152:  [118],                                        # Brother Danil, Northshire supplies
    1198: RANGED + ARROWS1,                             # Rallic Finn, Eastvale bowyer
    1250: POTIONS,                                      # Drake Lindgren, Eastvale supplies
    1645: SIMPLE + MARTIAL,                             # Quartermaster Hicks, Westbrook weaponsmith
    1249: ALL_ARMOR,                                    # Quartermaster Hudson, Westbrook armourer
    # the Searing Gorge: Thorium Point (the Thorium Brotherhood)
    14624: SIMPLE + MARTIAL,                            # Master Smith Burninate
    14627: ALL_ARMOR,                                   # Hansel Heavyhands
    14626: RANGED + ARROWS2,                            # Taskmaster Scrange
    14628: POTIONS + SCROLLS1 + SCROLLS2 + SCROLLS3 + SCROLLS4A + GRENADES2,   # Evonice Sootsmoker
    # Arathi Highlands: Refuge Pointe
    1471: SIMPLE + MARTIAL,                             # Jannos Ironwill, macecrafter
    2810: ALL_ARMOR + RANGED + ARROWS2,                 # Hammon Karwn, tradesman
    2808: POTIONS,                                      # Vikki Lonsav, general goods
    2812: POTIONS + SCROLLS1 + SCROLLS2 + SCROLLS3 + SCROLLS4B + GRENADES2,   # Drovnar Strongbrew, alchemy supplies
    2816: [56, 799, 6524],                              # Androd Fadran, leatherworking supplies
}


def q(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def _elixirs():
    import endgame
    return {e: (name, "elixir", spell, gp, desc) for e, (spell, name, desc, gp, _fx) in endgame.ELIXIRS.items()}


def sql():
    out = ["-- shops (tools/shops.py): 5e gear rewritten from stock items, and who sells it"]
    for entry, (name, kind, spell, gp, desc) in _elixirs().items():     # endgame elixirs (tools/endgame.py)
        assert entry not in ITEMS
        # (the effect is the item spell's own "Use:" text - make_patch.py consumable_text - so no description line)
        out.append(f"UPDATE `item_template` SET `name` = '{q(name)}', `description` = '', `BuyPrice` = {gp * GP}, "
                   f"`SellPrice` = {gp * GP // 2}, `Quality` = 2, `RequiredLevel` = 0, `spellid_1` = {spell}, "
                   f"`spelltrigger_1` = 0, `spellcharges_1` = -1, `spellcooldown_1` = 0, `spellcategory_1` = 0, "
                   f"`spellcategorycooldown_1` = 0, `stackable` = 20, `AllowableClass` = -1, `AllowableRace` = -1 "
                   f"WHERE `entry` = {entry};")
    for entry, (name, kind, nums, gp, desc) in ITEMS.items():
        sets = [f"`name` = '{q(name)}'", f"`description` = '{q(desc) if kind != 'potion' else ''}'", f"`BuyPrice` = {gp * GP}",
                f"`SellPrice` = {gp * GP // 2}", "`Quality` = 1", "`MaxDurability` = 0", "`RequiredLevel` = 0"]
        if kind in ("arrow", "grenade"):     # used once (the D&D action), consumed
            spell, quality = nums
            sets = [x for x in sets if not x.startswith("`Quality`")]
            sets += [f"`spellid_1` = {spell}", "`spelltrigger_1` = 0", "`spellcharges_1` = -1", "`spellcooldown_1` = 0",
                     "`spellcategory_1` = 0", "`spellcategorycooldown_1` = 0", f"`Quality` = {quality}", "`stackable` = 20",
                     "`bonding` = 0", "`startquest` = 0", "`Flags` = 0", "`AllowableClass` = -1", "`AllowableRace` = -1",
                     "`RequiredSkill` = 0", "`RequiredSkillRank` = 0", "`dmg_min1` = 0", "`dmg_max1` = 0", "`delay` = 0"]
            sets += [f"`spellid_{i}` = 0" for i in range(2, 6)]
            if kind == "arrow" or entry == 13180:    # (the server holds an item to Item.dbc's class: ITEM_DBC in make_patch.py)
                sets += ["`class` = 0", "`subclass` = 8", "`InventoryType` = 0", "`ammo_type` = 0"]
                from make_patch import ITEM_DBC
                if ITEM_DBC.get(entry):
                    sets += [f"`displayid` = {ITEM_DBC[entry]}"]
        if kind not in ("potion", "scroll", "arrow", "grenade"):
            sets += [f"`stat_type{i}` = 0, `stat_value{i}` = 0" for i in range(1, 11)]
            sets += [f"`spellid_{i}` = 0" for i in range(1, 6)]
        if kind == "scroll":     # read once: the D&D spell, consumed; no WoW cooldowns
            spell, level = nums
            sets = [x for x in sets if not x.startswith("`Quality`")]
            sets += [f"`spellid_1` = {spell}", "`spelltrigger_1` = 0", "`spellcharges_1` = -1", "`spellcooldown_1` = 0",
                     "`spellcategory_1` = 0", "`spellcategorycooldown_1` = 0", f"`Quality` = {min(4, level)}", "`stackable` = 20",
                     "`AllowableClass` = -1", "`AllowableRace` = -1"]
            sets += [f"`spellid_{i}` = 0" for i in range(2, 6)]
            sets += ["`holy_res` = 0", "`fire_res` = 0", "`nature_res` = 0", "`frost_res` = 0", "`shadow_res` = 0",
                     "`arcane_res` = 0", "`block` = 0"]
        if kind == "potion":     # one per turn (a Bonus Action), not WoW's two-minute potion cooldown
            sets += ["`spellcooldown_1` = 0", "`spellcategory_1` = 0", "`spellcategorycooldown_1` = 0"]
        if kind == "weapon":
            sets += [f"`dmg_min1` = {nums[0]}", f"`dmg_max1` = {nums[0] * nums[1]}", "`dmg_min2` = 0", "`dmg_max2` = 0",
                     "`delay` = 2000", "`armor` = 0"]
        elif kind == "armor":
            sets += [f"`armor` = {nums}"]
        out.append(f"UPDATE `item_template` SET {', '.join(sets)} WHERE `entry` = {entry};")
    import premium
    import campaign
    # who sells what: the main campaign's merchants, or Razorman Christmas's own (tools/rm_shops.py) - the items above
    # are the same 5e list in both
    shops = __import__("rm_shops").SHOPS if campaign.RAZORMAN else SHOPS
    prize = __import__("rm_shops").PRIZES if campaign.RAZORMAN else premium.by_vendor()
    assert set(prize) <= set(shops), "a prize piece for someone who isn't a shop"
    assert not set(premium.PREMIUM) & set(ITEMS), "a prize piece is a plain shop item too"
    entries = ",".join(map(str, shops))
    out.append(f"DELETE FROM `npc_vendor` WHERE `entry` IN ({entries});")
    rows = []
    for vendor, items in shops.items():
        for slot, item in enumerate(items + ([prize[vendor]] if vendor in prize else [])):
            assert item in ITEMS or item in premium.PREMIUM, item
            rows.append(f"({vendor}, {slot}, {item}, 0, 0, 0)")
    out.append("INSERT INTO `npc_vendor` (`entry`, `slot`, `item`, `maxcount`, `incrtime`, `ExtendedCost`) VALUES\n"
               + ",\n".join(rows) + ";")
    out.append(f"UPDATE `creature_template` SET `npcflag` = `npcflag` | 128 WHERE `entry` IN ({entries});")
    # the spell jig's items (DndJig.cpp, `.dnd jig`): every consumable a player can use in a fight, a stack of each
    jig = [(e, v[0], v[1]) for e, v in ITEMS.items() if v[1] in ("potion", "scroll", "arrow", "grenade")]
    jig += [(e, v[0], "elixir") for e, v in _elixirs().items()]
    out.append("DROP TABLE IF EXISTS `dnd_jig_item`;\nCREATE TABLE `dnd_jig_item` (\n  `entry` INT UNSIGNED NOT NULL,\n"
               "  `name` VARCHAR(64) NOT NULL,\n  `kind` VARCHAR(16) NOT NULL,\n  PRIMARY KEY (`entry`)\n"
               ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;")
    out.append("INSERT INTO `dnd_jig_item` (`entry`, `name`, `kind`) VALUES\n"
               + ",\n".join(f"({e}, '{q(n)}', '{k}')" for e, n, k in jig) + ";")
    return "\n".join(out) + "\n"
