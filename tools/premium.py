"""The merchants' prize pieces: every shop keeps one good item behind the counter - dear enough that you save for it
(or win it at the tavern). Built into the world SQL with the magic items (tools/make_treats_sql.py magic_sql) and put at
the end of each vendor's list (tools/shops.py sql). Prices in gp (1 gp = 1 silver, 100 copper: 1000 gp is 10 gold).

Tiers by the town's level: 1 - 2 about 800 - 1000 gp, 3 about 1500, 4 about 2000 - 3000, 5 about 3000 - 6000. That's
their rank only (which zone's creatures may drop them: tools/loot.py): every one sells for PRICE_GP, 10 gold, flat.
What a shop sells says what it keeps: weaponsmiths a +1 weapon (later with a rider, at the top +2), armourers +1 armour,
leatherworkers and physicians gear, the general and alchemy stores a wand.

Wands are the spell-granting pieces: a spell with a few charges, cast like a scroll (no slot, the scroll's numbers: DC 13
and +5 for 1st and 2nd level, DC 15 and +7 for 3rd), and every charge back on a long rest (DndSpells.cpp LongRest).
Gear with effects needs attunement (three at once), as the found magic items do; a plain +N weapon or armour doesn't.

entry (a stock item, renamed and rewritten): (vendor, name, kind, numbers, description, effects, gp)
  kind "weapon": numbers = (dice, sides, +N)    "armor": numbers = Armour Class (a chest piece; light / medium / heavy by
  the stock item's cloth-leather / mail / plate)  "ac": numbers = the AC it adds (a shield's whole bonus)
  "gear": no numbers (effects only)               "wand": numbers = (spell id, spell level, charges)
"""

PREMIUM = {
    # ---------------------------------------------------------------- Coldridge Valley and Dun Morogh (levels 1 - 2)
    33791: (945, "Anvilmar Longsword +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Slashing. +1 to attack and damage "
            "rolls. Rybrad's best, kept for someone who can pay.", [], 1000),
    2300:  (1104, "Frostbound Studded Leather +1", "armor", 13, "Light armour: Armour Class 13 + Dexterity modifier.", [], 900),
    5235:  (829, "Wand of Cure Wounds", "wand", (201004, 1, 3), "Use: Cure Wounds (a touch heals 1d8 + 3). 3 charges; they come "
            "back on a long rest.", [], 800),
    2073:  (1273, "Kharanos Battleaxe +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Slashing. +1 to attack and damage "
            "rolls.", [], 1000),
    24138: (1243, "Rumbleshot Crossbow +1", "weapon", (1, 8, 1), "Simple ranged weapon. 1d8 Piercing. +1 to attack and damage "
            "rolls. Range 30 m.", [], 1000),
    3330:  (1240, "Ironclink Scale Mail +1", "armor", 15, "Medium armour: Armour Class 15 + Dexterity modifier (max 2).", [], 1000),
    2310:  (1238, "Frosthide Mantle", "gear", None, "Cloak. Resistance to Cold damage, and +1 to Constitution saving throws.",
            [("resist", "Cold"), ("save", "CON 1")], 900),
    11287: (1691, "Wand of Magic Missiles", "wand", (200111, 1, 3), "Use: Magic Missile (three darts, 1d4 + 1 Force each, never "
            "miss). 3 charges; they come back on a long rest.", [], 1000),
    3217:  (2326, "Chirurgeon's Salve Belt", "gear", None, "Belt. 5 temporary hit points when a fight starts.",
            [("temp_hp", "5")], 800),
    4569:  (3177, "Amberstill Warhammer +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Bludgeoning. +1 to attack and "
            "damage rolls.", [], 1000),
    # ---------------------------------------------------------------- Loch Modan and Ironforge (level 3)
    5604:  (1682, "Wand of Guiding Bolt", "wand", (201312, 1, 3), "Use: Guiding Bolt (+5 to hit, 4d6 Radiant, and the next attack "
            "on it has advantage). 3 charges; they come back on a long rest.", [], 1500),
    3586:  (167, "Thelsamar Greataxe +1", "weapon", (1, 12, 1), "Martial melee weapon, two-handed. 1d12 Slashing. +1 to attack "
            "and damage rolls.", [], 1500),
    27402: (1469, "Blunderblast Heavy Crossbow +1", "weapon", (1, 10, 1), "Martial ranged weapon. 1d10 Piercing. +1 to attack "
            "and damage rolls. Range 30 m.", [], 1600),
    5069:  (5101, "Wand of Thunderwave", "wand", (201005, 1, 3), "Use: Thunderwave (everything within 4.5 m: DC 13 Constitution, "
            "2d8 Thunder and thrown back). 3 charges; they come back on a long rest.", [], 1500),
    4939:  (5102, "Steelfury Greatsword +1", "weapon", (2, 6, 1), "Martial melee weapon, two-handed. 2d6 Slashing. +1 to attack "
            "and damage rolls.", [], 1600),
    7930:  (5106, "Ormsen Chain Mail +1", "armor", 17, "Heavy armour: Armour Class 17.", [], 1600),
    11304: (5123, "Goldfury Longbow +1", "weapon", (1, 8, 1), "Martial ranged weapon. 1d8 Piercing. +1 to attack and damage "
            "rolls. Range 30 m.", [], 1500),
    2572:  (5129, "Finespindle Spellweave Robe", "armor", 12, "Light armour: Armour Class 12 + Dexterity modifier, and +1 to "
            "Constitution saving throws (concentration too).", [("save", "CON 1")], 1500),
    # ---------------------------------------------------------------- the Wetlands, the Badlands, Stormwind (level 4)
    4765:  (1441, "Tidecutter Scimitar +1", "weapon", (1, 6, 1), "Martial melee weapon, finesse. 1d6 Slashing. +1 to attack and "
            "damage rolls; a hit deals +1d4 Cold.", [("on_hit", "1d4 Cold")], 2500),
    3283:  (1450, "Menethil Half Plate +1", "armor", 16, "Medium armour: Armour Class 16 + Dexterity modifier (max 2).", [], 2800),
    5748:  (1461, "Derth's Longbow +1", "weapon", (1, 8, 1), "Martial ranged weapon. 1d8 Piercing. +1 to attack and damage rolls. "
            "Range 30 m.", [], 2200),
    6556:  (1459, "Trance-strung Bracers", "gear", None, "Bracers. Your weapon hits deal +1d4 Piercing.",
            [("on_hit", "1d4 Piercing")], 2400),
    5071:  (1453, "Wand of Web", "wand", (201222, 2, 2), "Use: Web (a 3 m radius, DC 13 Dexterity or restrained). 2 charges; "
            "they come back on a long rest.", [], 2500),
    25438: (1452, "Bosun's Lucky Pendant", "gear", None, "Amulet. 8 temporary hit points when a fight starts.",
            [("temp_hp", "8")], 2000),
    10775: (1362, "Algaz Splint +1", "armor", 18, "Heavy armour: Armour Class 18.", [], 2800),
    4777:  (222, "Andemar Maul +1", "weapon", (2, 6, 1), "Martial melee weapon, two-handed. 2d6 Bludgeoning. +1 to attack and "
            "damage rolls.", [], 2400),
    2309:  (954, "Farstrider Boots", "gear", None, "Boots. +1.5 m movement and +1 to initiative.",
            [("speed", "1.5"), ("init", "1")], 2200),
    5242:  (1685, "Wand of Healing Word", "wand", (201003, 1, 3), "Use: Healing Word (a Bonus Action: an ally within 18 m heals "
            "1d4 + 3). 3 charges; they come back on a long rest.", [], 2000),
    22982: (1687, "Farstrider Longbow +1", "weapon", (1, 8, 1), "Martial ranged weapon. 1d8 Piercing. +1 to attack and damage "
            "rolls, and +1 to initiative. Range 30 m.", [("init", "1")], 2500),
    3474:  (9179, "Goblin Shock Gauntlets", "gear", None, "Gauntlets. Your weapon hits deal +1d6 Lightning. Mostly safe.",
            [("on_hit", "1d6 Lightning")], 2800),
    21931: (1285, "Mullby's Lucky Ring", "gear", None, "Ring. +1 to all saving throws.", [("save_all", "1")], 2500),
    6967:  (1287, "Lion's Pride Longsword +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Slashing. +1 to attack and "
            "damage rolls; a hit deals +1d4 Radiant.", [("on_hit", "1d4 Radiant")], 2600),
    6968:  (1289, "Weller Warhammer +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Bludgeoning. +1 to attack and damage "
            "rolls; a hit deals +1d4 Thunder.", [("on_hit", "1d4 Thunder")], 2600),
    14939: (1323, "Strang Plate +1", "armor", 19, "Heavy armour: Armour Class 19.", [], 3500),
    2965:  (1341, "Strang Breastplate +1", "armor", 15, "Medium armour: Armour Class 15 + Dexterity modifier (max 2).", [], 2600),
    27640: (1297, "Stover Heavy Crossbow +1", "weapon", (1, 10, 1), "Martial ranged weapon. 1d10 Piercing. +1 to attack and "
            "damage rolls. Range 30 m.", [], 2400),
    7281:  (1298, "Huntsman's Bracers", "gear", None, "Bracers. Your weapon hits deal +1d6 Piercing to beasts.",
            [("bane", "1 1d6 Piercing")], 2200),
    2817:  (1314, "Cullen's Elven Leather +2", "armor", 14, "Light armour: Armour Class 14 + Dexterity modifier.", [], 3000),
    9764:  (1319, "Lionguard Shield +1", "ac", 3, "Shield: +3 Armour Class.", [], 2500),
    1270:  (1320, "Cloak of Protection", "ac", 1, "Cloak. +1 Armour Class.", [], 2500),
    5212:  (1313, "Wand of Scorching Ray", "wand", (200121, 2, 2), "Use: Scorching Ray (three rays, +5 to hit, 2d6 Fire each). "
            "2 charges; they come back on a long rest.", [], 2800),
    3195:  (5509, "Axehand Greataxe +1", "weapon", (1, 12, 1), "Martial melee weapon, two-handed. 1d12 Slashing. +1 to attack "
            "and damage rolls; a hit deals +1d4 Fire.", [("on_hit", "1d4 Fire")], 2800),
    4576:  (5510, "Flintcrag Thunderbow +1", "weapon", (1, 8, 1), "Martial ranged weapon. 1d8 Piercing. +1 to attack and damage "
            "rolls; a hit deals +1d4 Thunder. Range 30 m.", [("on_hit", "1d4 Thunder")], 2800),
    # ---------------------------------------------------------------- Elwynn Forest, the Searing Gorge, Arathi (level 5)
    6984:  (54, "Goldshire Longsword +2", "weapon", (1, 8, 2), "Martial melee weapon. 1d8 Slashing. +2 to attack and damage "
            "rolls.", [], 4000),
    3166:  (2046, "Krighton Half Plate +1", "armor", 16, "Medium armour: Armour Class 16 + Dexterity modifier (max 2).", [], 3500),
    5968:  (74, "Boots of Striding", "gear", None, "Boots. +3 m movement.", [("speed", "3")], 3500),
    15204: (151, "Wand of Hold Person", "wand", (200124, 2, 2), "Use: Hold Person (a humanoid, DC 13 Wisdom or paralysed). "
            "2 charges; they come back on a long rest.", [], 3500),
    21933: (2329, "Physician's Periapt", "gear", None, "Amulet. 8 temporary hit points when a fight starts, and +1 to "
            "Constitution saving throws.", [("temp_hp", "8"), ("save", "CON 1")], 3500),
    2075:  (78, "Northshire Mace +1", "weapon", (1, 6, 1), "Simple melee weapon. 1d6 Bludgeoning. +1 to attack and damage "
            "rolls; a hit deals +1d6 Radiant to undead.", [("bane", "6 1d6 Radiant")], 3000),
    6336:  (1213, "Rothgar Chain Shirt +1", "armor", 14, "Medium armour: Armour Class 14 + Dexterity modifier (max 2).", [], 3000),
    5207:  (152, "Wand of Bless", "wand", (201311, 1, 3), "Use: Bless (you and the two allies nearest add 1d4 to attacks and "
            "saves). 3 charges; they come back on a long rest.", [], 3000),
    23409: (1198, "Eastvale Longbow +2", "weapon", (1, 8, 2), "Martial ranged weapon. 1d8 Piercing. +2 to attack and damage "
            "rolls. Range 30 m.", [], 4000),
    22997: (1250, "Wand of Mind Spike", "wand", (201725, 2, 2), "Use: Mind Spike (DC 13 Wisdom, 3d8 Psychic, half on a success). "
            "2 charges; they come back on a long rest.", [], 3000),
    5200:  (1645, "Westbrook Glaive +2", "weapon", (1, 10, 2), "Martial melee weapon, two-handed. 1d10 Slashing. +2 to attack "
            "and damage rolls.", [], 4200),
    8138:  (1249, "Westbrook Splint +1", "armor", 18, "Heavy armour: Armour Class 18.", [], 3800),
    23432: (14624, "Thorium Greatsword +2", "weapon", (2, 6, 2), "Martial melee weapon, two-handed. 2d6 Slashing. +2 to attack "
            "and damage rolls.", [], 4500),
    12405: (14627, "Thorium Plate +1", "armor", 19, "Heavy armour: Armour Class 19. The Brotherhood's own work.", [], 6000),
    6315:  (14626, "Scrange's Heavy Crossbow +2", "weapon", (1, 10, 2), "Martial ranged weapon. 1d10 Piercing. +2 to attack and "
            "damage rolls. Range 30 m.", [], 4500),
    5243:  (14628, "Wand of Fireball", "wand", (200131, 3, 1), "Use: Fireball (a 6 m blast, DC 15 Dexterity, 8d6 Fire, half on a "
            "success). 1 charge; it comes back on a long rest.", [], 5500),
    6982:  (1471, "Ironwill Warhammer +2", "weapon", (1, 8, 2), "Martial melee weapon. 1d8 Bludgeoning. +2 to attack and damage "
            "rolls.", [], 4500),
    20437: (2810, "Karwn's Stormbow +1", "weapon", (1, 8, 1), "Martial ranged weapon. 1d8 Piercing. +1 to attack and damage "
            "rolls; a hit deals +1d6 Lightning. Range 30 m.", [("on_hit", "1d6 Lightning")], 4500),
    11288: (2808, "Wand of Misty Step", "wand", (200122, 2, 3), "Use: Misty Step (a Bonus Action teleport up to 18 m). "
            "3 charges; they come back on a long rest.", [], 3500),
    13062: (2812, "Wand of Lightning Bolt", "wand", (200132, 3, 1), "Use: Lightning Bolt (a 30 m line, DC 15 Dexterity, 8d6 "
            "Lightning, half on a success). 1 charge; it comes back on a long rest.", [], 5500),
    1355:  (2816, "Highland Wanderer's Cloak", "ac", 1, "Cloak. +1 Armour Class, and +1 to Dexterity saving throws.",
            [("save", "DEX 1")], 4000),
}

KINDS = {"weapon", "armor", "ac", "gear", "wand"}
# what every prize piece costs in the shop, whatever its tier (the user's call, 2026-11-30: 10 gold, flat); the gp in each
# row still ranks them (tools/loot.py picks the drops of a zone's level by it)
PRICE_GP = 1000


def by_vendor():
    out = {}
    for entry, row in PREMIUM.items():
        assert row[0] not in out, f"vendor {row[0]} has two prize pieces"
        assert row[2] in KINDS, f"item {entry}: no kind {row[2]}"
        out[row[0]] = entry
    return out


def wands():
    return [e for e, r in PREMIUM.items() if r[2] == "wand"]


def q(t):
    return t.replace("\\", "\\\\").replace("'", "\\'")


def item_sql(effects_ok):
    """the item_template rewrites, and the dnd_item_effect rows (effects_ok: the known effect names)"""
    out, effect_rows = [], []
    for entry, (vendor, name, kind, nums, desc, effects, gp) in PREMIUM.items():
        for key, value in effects:
            assert key in effects_ok, f"premium item {entry}: unknown effect {key}"
            effect_rows.append(f"({entry}, '{key}', '{q(value)}')")
        if effects:
            desc += " Requires attunement (three at once)."
        sets = [f"`name` = '{q(name)}'", f"`description` = '{q(desc)}'", f"`Quality` = {2 if kind == 'gear' else 3}",
                "`RequiredLevel` = 0", "`AllowableClass` = -1", "`AllowableRace` = -1", "`MaxDurability` = 0", "`bonding` = 0",
                f"`BuyPrice` = {PRICE_GP * 100}", f"`SellPrice` = {PRICE_GP * 100 // 20}", "`BuyCount` = 1", "`RequiredSkill` = 0",
                "`RequiredSkillRank` = 0", "`RequiredReputationFaction` = 0", "`RequiredReputationRank` = 0"]
        sets += [f"`stat_type{i}` = 0, `stat_value{i}` = 0" for i in range(2, 11)]
        sets += ["`holy_res` = 0", "`fire_res` = 0", "`nature_res` = 0", "`frost_res` = 0", "`shadow_res` = 0",
                 "`arcane_res` = 0", "`block` = 0"]
        if kind == "wand":
            spell, _level, charges = nums
            sets += ["`class` = 0", "`subclass` = 8", "`InventoryType` = 0", "`stackable` = 1", "`dmg_min1` = 0",
                     "`dmg_max1` = 0", "`delay` = 0", "`armor` = 0", "`stat_type1` = 0", "`stat_value1` = 0",
                     f"`spellid_1` = {spell}", "`spelltrigger_1` = 0", f"`spellcharges_1` = {charges}",
                     "`spellcooldown_1` = 0", "`spellcategory_1` = 0", "`spellcategorycooldown_1` = 0", "`Flags` = 0"]
            sets += [f"`spellid_{i}` = 0" for i in range(2, 6)]
        else:
            sets += [f"`spellid_{i}` = 0" for i in range(1, 6)]
        if kind == "weapon":
            sets += [f"`dmg_min1` = {nums[0]}", f"`dmg_max1` = {nums[0] * nums[1]}", "`dmg_min2` = 0", "`dmg_max2` = 0",
                     "`delay` = 2000", "`armor` = 0", "`stat_type1` = 31", f"`stat_value1` = {nums[2]}"]
        elif kind in ("armor", "ac"):
            sets += [f"`armor` = {nums}", "`stat_type1` = 0", "`stat_value1` = 0"]
        elif kind == "gear":
            sets += ["`armor` = 0", "`stat_type1` = 0", "`stat_value1` = 0"]
        out.append(f"UPDATE `item_template` SET {', '.join(sets)} WHERE `entry` = {entry};")
    return out, effect_rows
