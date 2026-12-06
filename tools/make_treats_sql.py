"""Treats -> world SQL (azerothcore/modules/mod-dnd/data/sql/db-world/2026_11_10_01_dnd_treats.sql).

Run by tools/make_world_sql.py (or on its own). Content lives in tools/treats_<zone>.py; positions come from stock
spawn points (tools/treat_anchors.py) - or, for a zone laid out with props (Coldridge since 2026-12-04), a spot picked
on the terrain (`at`: x, y, facing; the ground height comes from the client's terrain, tools/terrain.py).

Props (tools/props.py): a treat's `tell` may be a prop key (its hover name in `tell_name`, its longest side in metres in
`tell_m`), and `props` dresses the spot - [(prop key, dx, dy, facing, metres), ...]: dx metres in front of the find
(towards whoever walks up; negative behind), dy to the find's own left (the visitor's right), facing turned from the
find's, the prop's longest side in metres (props.place); each one seated on the ground. The dressing is plain scenery
for everyone (it stays when the find is taken); only the tell is the find.
"""
import math
from pathlib import Path

import treat_anchors
import props
import treats_coldridge
import treats_dunmorogh
import treats_lochmodan
import treats_wetlands
import treats_arathi
import treats_badlands
import treats_searinggorge
import treats_ironforge
import ironforge
import treats_stormwind
import stormwind
import treats_elwynn
import elwynn
import treats_undercity
import undercity
import treats_thunderbluff
import thunderbluff
import treats_orgrimmar
import orgrimmar

import campaign  # noqa: E402  (--campaign razorman: Razorman Christmas's treats, below)

ROOT = Path(__file__).resolve().parent.parent
OUT = campaign.WORLD_SQL / "2026_11_10_01_dnd_treats.sql"
COLDRIDGE_BOX = (-6700, -5950, 150, 800)
# (box, map, content, anchor options): a zone's anchors leave out towns and any smaller zone inside it
ZONES = [
    (COLDRIDGE_BOX, 0, treats_coldridge, {}),
    ((-6200, -4850, -1900, 1000), 0, treats_dunmorogh, {"town_radius": 50, "exclude": [COLDRIDGE_BOX]}),
    ((-5960, -4600, -4450, -2400), 0, treats_lochmodan, {"town_radius": 50}),
    ((-4400, -2250, -3700, -450), 0, treats_wetlands, {"town_radius": 50}),
    ((-2300, -550, -4000, -1450), 0, treats_arathi, {"town_radius": 50}),
    ((-7350, -6200, -4300, -1950), 0, treats_badlands, {"town_radius": 50}),
    ((-7150, -6300, -2050, -450), 0, treats_searinggorge, {"town_radius": 50}),
    (ironforge.CITY_BOX, 0, treats_ironforge, {"pruned": (tuple(ironforge.KEEP), tuple(ironforge.KEEP_GUARDS))}),
    (stormwind.CITY_BOX, 0, treats_stormwind, {"pruned": (tuple(stormwind.KEEP), tuple(stormwind.KEEP_GUARDS))}),
    (elwynn.BOX, 0, treats_elwynn, {"town_radius": 50, "exclude": [stormwind.CITY_BOX]}),
    (undercity.CITY_BOX, 0, treats_undercity, {"pruned": (tuple(undercity.KEEP), tuple(undercity.KEEP_GUARDS))}),
    (thunderbluff.CITY_BOX, 1, treats_thunderbluff, {"pruned": ((), ())}),
    (orgrimmar.CITY_BOX, 1, treats_orgrimmar, {"pruned": ((), ())}),
]
if campaign.RAZORMAN:               # Razorman Christmas's zones and finds instead (tools/rm_treats.py)
    import rm_treats
    ZONES = rm_treats.ZONES

TELL_BASE = 9100100        # gameobject_template entries for the tells, one per model
GLINT_ENTRY = 9100190      # the find that appears on a passive success (keep in step with DndTreats.cpp)
GUID_BASE = 9001000        # gameobject spawn guids for the tells
PROP_ENTRY_BASE = 9100200  # gameobject_template entries for props (a tell or dressing, one per model and size): ..9100799
PROP_GUID_BASE = 9005000   # gameobject spawn guids for the dressing: 9005000..9005999
# what the props' delete clears: Razorman's finds are 601-699 (tools/rm_defs.py), so its dressing is 9011000-9011999 and
# nothing else - the rest of the range is its Winter Veil props (tools/rm_world.py, 9005001-9005299) and its snow
# scenery (tools/make_scenery.py, 9006001-9006999), which the whole-range delete wiped (found 2026-12-05)
PROP_DELETE = (PROP_GUID_BASE + 6000, PROP_GUID_BASE + 6999) if campaign.RAZORMAN else (PROP_GUID_BASE, PROP_GUID_BASE + 9999)
# tell kind -> (display id, name shown on hover, size)
TELLS = {
    "skulls": (293, "Pile of Skulls", 0.8),
    "cart": (6961, "Broken Cart", 0.7),
    "crate": (335, "Broken Crate", 1.0),
    "mound": (315, "Snow-Heaped Stones", 0.6),   # a stone pile, not the flat-bottomed snow mound: it sits on any slope
    "rune": (6714, "Frosted Runestone", 0.7),
    "bones": (6998, "Weathered Bones", 0.8),
    "campfire": (192, "Cold Campfire", 1.0),
    "chest": (259, "Battered Chest", 0.9),
    "rocks": (315, "Frost-Split Stones", 0.6),
    "ice": (6752, "Block of Old Ice", 0.4),
    "crystal": (2971, "Humming Crystals", 0.35),
    # (new kinds go at the end: a tell's template entry is TELL_BASE + its place in this list)
    "mossrocks": (315, "Moss-Grown Stones", 0.6),       # the snowless lands' stone heap
    "moss_rune": (6714, "Weathered Runestone", 0.7),
    "dustrocks": (315, "Sun-Cracked Stones", 0.6),        # the dry lands' stone heap
    "dust_rune": (6714, "Sand-Scoured Runestone", 0.7),
    "rubble": (315, "Fallen Masonry", 0.6),               # a city's tells (Ironforge)
    "plaque": (6714, "Carved Dwarven Tablet", 0.6),
    "memorial": (6714, "Carved Memorial Stone", 0.6),     # Stormwind's
}
GAMES = {"", "geode", "ice", "dig", "runes", "lock", "tune", "song",                   # the addon's minigames: DnDGames.lua
         "pry", "pan", "sift", "shards", "dial", "slide", "pipes", "wards", "pairs", "sticks",  # and DnDGames2.lua
         "wire", "pour", "fish", "cipher", "tracks", "shells", "forge",
         "mirror", "knots", "scales", "drum", "stack", "maze", "rats", "mosaic", "dive",       # and DnDGames3.lua
         "climb", "smoke", "floor", "dye", "crates", "sneak", "sling", "stars"}
SKILLS = {"Athletics", "Acrobatics", "Sleight of Hand", "Stealth", "Arcana", "History", "Investigation", "Nature",
          "Religion", "Animal Handling", "Insight", "Medicine", "Perception", "Survival", "Deception", "Intimidation",
          "Performance", "Persuasion"}

# Magic items the harder treats give: stock items rewritten (the look stays). A weapon's +N to attack and damage is
# stored as hit rating N (DndSpells.cpp MagicOf); a ring's or cloak's `armor` is a flat bonus to Armour Class.
#   entry: (name, kind, numbers, description)   kind "weapon": (dice count, sides, plus);  "ac": the bonus
MAGIC = {
    3039:  ("Short Ash Bow +1", "weapon", (1, 6, 1), "Simple ranged weapon. 1d6 Piercing. +1 to attack and damage rolls."),
    3103:  ("Coldridge Hammer +1", "weapon", (2, 6, 1), "Martial melee weapon, two-handed. 2d6 Bludgeoning. +1 to attack "
            "and damage rolls."),
    12259: ("Stormpike Skinning Knife +1", "weapon", (1, 4, 1), "Simple melee weapon, finesse. 1d4 Piercing. +1 to attack "
            "and damage rolls."),
    1116:  ("Ring of Protection", "ac", 1, "+1 Armour Class."),
    935:   ("Night Watch Blade +1", "weapon", (1, 6, 1), "Martial melee weapon, finesse. 1d6 Slashing. +1 to attack and "
            "damage rolls."),
    1190:  ("Cloak of Protection", "ac", 1, "+1 Armour Class."),
    1265:  ("Stromgarde Longsword +1", "weapon", (1, 8, 1), "Martial melee weapon, versatile. 1d8 Slashing. +1 to "
            "attack and damage rolls."),
    1462:  ("Highland Ring of Protection", "ac", 1, "+1 Armour Class."),
    2244:  ("Ironforge Guard's Longsword +1", "weapon", (1, 8, 1), "Martial melee weapon, versatile. 1d8 Slashing. +1 to "
            "attack and damage rolls."),
    2256:  ("Thorium Mace +1", "weapon", (1, 6, 1), "Simple melee weapon. 1d6 Bludgeoning. +1 to attack and damage "
            "rolls."),
    3740:  ("Shadowforge Greatsword +1", "weapon", (2, 6, 1), "Martial melee weapon, two-handed. 2d6 Slashing. +1 to "
            "attack and damage rolls."),
    7466:  ("Lady's Vermilion Band", "ac", 1, "+1 Armour Class. Red gold, from the Keep."),
    1214:  ("Gnoll Punisher +1", "weapon", (1, 6, 1), "Simple melee weapon. 1d6 Bludgeoning. +1 to attack and damage "
            "rolls."),
    778:   ("Kobold Excavation Pick +1", "weapon", (1, 8, 1), "Martial melee weapon. 1d8 Piercing. +1 to attack and "
            "damage rolls."),
    # gear with effects (the 5th field: dnd_item_effect rows, read by DndRules.cpp)
    4307: ("Trapper's Grip", 'gear', None, 'Gloves. Advantage on Athletics checks.',
            [('skill_adv', 'Athletics')]),
    2580: ('Hearthwool Cape', 'gear', None, 'Cloak. Resistance to Cold damage.',
            [('resist', 'Cold')]),
    2569: ('Snowtreader Boots', 'gear', None, 'Boots. +1.5 m movement.',
            [('speed', '1.5')]),
    20906: ('Band of Steady Breath', 'gear', None, 'Ring. +2 to Constitution saving throws (concentration too).',
            [('save', 'CON 2')]),
    21934: ("Prospector's Lucky Stone", 'gear', None, 'Amulet. +2 to initiative.',
            [('init', '2')]),
    7108: ('Lochwarden Shield', 'ac', 2, "Shield: +2 Armour Class. You can't be knocked prone.",
            [('immune', 'prone')]),
    4368: ("Tunneller's Lenses", 'gear', None, 'Goggles. +2 to Perception checks.',
            [('skill', 'Perception 2')]),
    3472: ('Forgeheart Gauntlets', 'gear', None, 'Gauntlets. Your weapon hits deal +1d4 Fire damage.',
            [('on_hit', '1d4 Fire')]),
    3556: ("Scholar's Circlet", 'gear', None, "Headwear. Your Intelligence is 17 while you wear it (if it isn't higher already).",
            [('set_abil', 'INT 17')]),
    22992: ('Bogstrider Boots', 'gear', None, "Boots. You can't be Poisoned.",
            [('immune', 'poisoned')]),
    2899: ('Wendigo-hide Belt', 'gear', None, 'Belt. 5 temporary hit points when a fight starts.',
            [('temp_hp', '5')]),
    6543: ('Fenwarden Bracers', 'gear', None, 'Bracers. Damage from enemies is reduced by 1.',
            [('dr', '1')]),
    12053: ('Ring of Banked Embers', 'gear', None, 'Ring. Resistance to Fire damage.',
            [('resist', 'Fire')]),
    5002: ('Amulet of the Dust Wardens', 'gear', None, 'Amulet. +1 to all saving throws.',
            [('save_all', '1')]),
    3314: ('Gloves of the Silver Tongue', 'gear', None, 'Gloves. +2 to Persuasion and Deception checks.',
            [('skill', 'Persuasion 2'), ('skill', 'Deception 2')]),
    10638: ('Cloak of the Quiet Step', 'gear', None, 'Cloak. +2 to Stealth checks, advantage on Stealth - but -1 to Persuasion: people find you shifty.',
            [('skill', 'Stealth 2'), ('skill_adv', 'Stealth'), ('skill', 'Persuasion -1')]),
    4947: ('Venomfang Dirk', 'weapon', (1, 4, 0), 'Simple melee weapon, finesse. 1d4 Piercing. A hit can poison: CON save DC 12 or Poisoned.',
            [('on_hit_cond', 'poisoned 12 CON')]),
    3392: ('Warhelm of the Highlands', 'gear', None, 'Helm. 8 temporary hit points when a fight starts, and +1 to initiative.',
            [('temp_hp', '8'), ('init', '1')]),
    6550: ('Spiked Wristguards', 'gear', None, 'Bracers. A creature that hits you from close by takes 1d4 Piercing.',
            [('thorns', '1d4 Piercing')]),
    11965: ("Huntsman's Ring", 'gear', None, 'Ring. Your weapon hits deal +1d6 Piercing to beasts.',
            [('bane', '1 1d6 Piercing')]),
    4948: ('Dreadknell Mace', 'weapon', (1, 6, 0), 'Simple melee weapon. 1d6 Bludgeoning. A hit can terrify: WIS save DC 12 or Frightened until your next turn.',
            [('on_hit_cond', 'frightened 12 WIS')]),
    4385: ('Smokeglass Goggles', 'gear', None, 'Goggles. Resistance to Fire damage, and +1 to Perception checks.',
            [('resist', 'Fire'), ('skill', 'Perception 1')]),
    22979: ('Band of the Last Breath', 'gear', None, 'Ring. When your weapon kills, you regain 3 hit points.',
            [('heal_kill', '3')]),
    6214: ('Cinderstrike Maul', 'weapon', (2, 6, 0), 'Martial melee weapon, two-handed. 2d6 Bludgeoning, +1d6 Fire.',
            [('on_hit', '1d6 Fire')]),
    6558: ('Girdle of the Ox', 'gear', None, "Belt. Your Strength is 17 while you wear it (if it isn't higher already).",
            [('set_abil', 'STR 17')]),
    1406: ('Hookblade Glaive', 'weapon', (1, 10, 0), 'Martial melee weapon, two-handed. 1d10 Slashing. A hit can trip: DEX save DC 12 or knocked Prone.',
            [('on_hit_cond', 'prone 12 DEX')]),
    6537: ('Fleetfoot Boots', 'gear', None, 'Boots. +1.5 m movement and +1 to initiative.',
            [('speed', '1.5'), ('init', '1')]),
    # the Undercity's finds (tools/treats_undercity.py)
    18500: ('Silvered Elven Ring', 'gear', None, 'Ring. Resistance to Necrotic damage.', [('resist', 'Necrotic')]),
    13209: ('Seal of the Silver Hand', 'gear', None, 'Trinket. Your weapon hits deal +1d6 Radiant to undead.',
            [('bane', '6 1d6 Radiant')]),
    11925: ("Gravedigger's Hood", 'gear', None, 'Headwear. +2 to Perception and Investigation checks.',
            [('skill', 'Perception 2'), ('skill', 'Investigation 2')]),
    6832: ("Fumewarden's Cloak", 'gear', None, 'Cloak. Resistance to Poison damage, and +1 to Constitution saving throws.',
           [('resist', 'Poison'), ('save', 'CON 1')]),
    # the endgame's rare rewards (tools/undercity.py REWARDS): what its lieutenants and its queen carried
    18713: ('Windrunner Longbow +2', 'weapon', (1, 8, 2), 'Martial ranged weapon. 1d8 Piercing. +2 to attack and '
            'damage rolls; a hit deals +1d6 Necrotic. The Banshee Queen\'s own.', [('on_hit', '1d6 Necrotic')]),
    13966: ('Mark of the Dreadlord', 'gear', None, 'Trinket. +1 to all saving throws, and resistance to Fire damage.',
            [('save_all', '1'), ('resist', 'Fire')]),
    10763: ("Apothecary's Plague Mask", 'gear', None, "Headwear. You can't be Poisoned, and you resist Poison damage.",
            [('immune', 'poisoned'), ('resist', 'Poison')]),
    12929: ('Iceshard Pendant', 'gear', None, 'Amulet. Resistance to Cold damage, and +2 to Constitution saving throws '
            '(concentration too).', [('resist', 'Cold'), ('save', 'CON 2')]),
    13340: ("Deathstalker's Shroud", 'gear', None, 'Cloak. +3 to Stealth checks and +2 to initiative.',
            [('skill', 'Stealth 3'), ('init', '2')]),
    18404: ("Banshee's Lament", 'gear', None, 'Amulet. +2 to Wisdom saving throws, and resistance to Psychic damage.',
            [('save', 'WIS 2'), ('resist', 'Psychic')]),
    11815: ('Ravenholdt Token', 'gear', None, 'Trinket. +2 to Sleight of Hand and Deception checks, +1 to initiative.',
            [('skill', 'Sleight of Hand 2'), ('skill', 'Deception 2'), ('init', '1')]),
    19120: ('Stitched Heart', 'gear', None, 'Trinket. 10 temporary hit points when a fight starts.', [('temp_hp', '10')]),
    13003: ('Plaguecleaver +1', 'weapon', (1, 12, 1), 'Martial melee weapon, two-handed. 1d12 Slashing. +1 to attack '
            'and damage rolls; a hit deals +1d6 Poison.', [('on_hit', '1d6 Poison')]),
    # Thunder Bluff's rewards (tools/thunderbluff.py REWARDS) and finds (treats_thunderbluff.py)
    13959: ('Stonehoof Girdle', 'gear', None, "Belt. Your Strength is 21 while you wear it (if it isn't higher already), "
            "and +2 to Strength saving throws.", [('set_abil', 'STR 21'), ('save', 'STR 2')]),
    13210: ('Mesa-Runner Boots', 'gear', None, "Boots. +3 m movement, +2 to initiative, and you can't be knocked prone.",
            [('speed', '3'), ('init', '2'), ('immune', 'prone')]),
    18728: ("Zamah's Phylactery", 'gear', None, "Amulet. +2 to Wisdom and Constitution saving throws; resistance to Necrotic "
            "and Poison damage, and you can't be Poisoned.", [('save', 'WIS 2'), ('save', 'CON 2'), ('resist', 'Necrotic'),
                                                               ('resist', 'Poison'), ('immune', 'poisoned')]),
    19621: ("Runetotem's Charm", 'gear', None, 'Amulet. 10 temporary hit points when a fight starts; a kill heals you 8; '
            '+1 to all saving throws.', [('temp_hp', '10'), ('heal_kill', '8'), ('save_all', '1')]),
    19615: ('Grimtotem Fetish', 'gear', None, 'Amulet. Your weapon hits deal +1d8 Poison, and the struck make a DC 14 '
            'Constitution save or are Poisoned.', [('on_hit', '1d8 Poison'), ('on_hit_cond', 'poisoned 14 CON')]),
    16864: ('Bloodhoof War Belt', 'gear', None, 'Belt. 12 temporary hit points when a fight starts; damage from enemies '
            'is reduced by 2.', [('temp_hp', '12'), ('dr', '2')]),
    17223: ('Bloodhoof Runespear +3', 'weapon', (1, 10, 3), 'Martial melee weapon, two-handed. 1d10 Piercing. +3 to '
            'attack and damage rolls; a hit deals +2d6 Thunder, and the struck make a DC 15 Strength save or are knocked '
            'prone. The High Chieftain\'s own.', [('on_hit', '2d6 Thunder'), ('on_hit_cond', 'prone 15 STR')]),
    19535: ("Plainsrunner's Medallion", 'gear', None, 'Amulet. +3 to Survival and Perception checks, advantage on '
            'Perception, and +2 to initiative.', [('skill', 'Survival 3'), ('skill', 'Perception 3'),
                                                  ('skill_adv', 'Perception'), ('init', '2')]),
    19089: ('Kodo-hide Belt', 'gear', None, 'Belt. 10 temporary hit points when a fight starts, and +2 to Constitution '
            'saving throws (concentration too).', [('temp_hp', '10'), ('save', 'CON 2')]),
    10786: ('Windwalker Moccasins', 'gear', None, "Boots. +3 m movement, +1 to Dexterity saving throws, and you can't be "
            "knocked prone.", [('speed', '3'), ('save', 'DEX 1'), ('immune', 'prone')]),
    19588: ('Stillwind Talisman', 'gear', None, 'Amulet. Resistance to Thunder and Lightning damage, and +1 to all saving '
            'throws.', [('resist', 'Thunder'), ('resist', 'Lightning'), ('save_all', '1')]),
    # Orgrimmar's rewards (tools/orgrimmar.py REWARDS) and finds (treats_orgrimmar.py)
    16411: ("Overlord's Warbelt", 'gear', None, 'Belt. +2 to initiative, and 5 temporary hit points when a fight starts.',
            [('init', '2'), ('temp_hp', '5')]),
    18397: ("Orphan's Token", 'gear', None, 'Amulet. +1 to all saving throws. A child drew the wolf on it.',
            [('save_all', '1')]),
    22070: ('Fireblade Sash', 'gear', None, 'Belt. Resistance to Fire damage, and +1 to Wisdom saving throws.',
            [('resist', 'Fire'), ('save', 'WIS 1')]),
    19592: ('Voodoo Charm of the Darkspear', 'gear', None, 'Amulet. +2 to Insight checks and Wisdom saving throws.',
            [('skill', 'Insight 2'), ('save', 'WIS 2')]),
    13259: ("Eitrigg's Old Warboots", 'gear', None, "Boots. +1.5 m movement, and you can't be knocked prone.",
            [('speed', '1.5'), ('immune', 'prone')]),
    15856: ("Far Seer's Talisman", 'gear', None, 'Amulet. Resistance to Lightning damage, and +2 to Constitution saving '
            'throws (concentration too).', [('resist', 'Lightning'), ('save', 'CON 2')]),
    20124: ('Warsong Girdle', 'gear', None, 'Belt. Damage from enemies is reduced by 1; 5 temporary hit points when a '
            'fight starts.', [('dr', '1'), ('temp_hp', '5')]),
    17073: ('Stormcaller\'s Maul +2', 'weapon', (2, 6, 2), 'Martial melee weapon, two-handed. 2d6 Bludgeoning. +2 to '
            'attack and damage rolls; a hit deals +1d6 Lightning. The Warchief\'s own.', [('on_hit', '1d6 Lightning')]),
    18505: ("Cutpurse's Belt", 'gear', None, 'Belt. +2 to Sleight of Hand and +1 to Stealth checks.',
            [('skill', 'Sleight of Hand 2'), ('skill', 'Stealth 1')]),
    20261: ('Raptor-hide Belt', 'gear', None, 'Belt. +1.5 m movement and +1 to initiative.', [('speed', '1.5'), ('init', '1')]),
    19096: ('Frostwolf Pendant', 'gear', None, 'Amulet. Resistance to Cold damage.', [('resist', 'Cold')]),
    19539: ('Spirit-Bound Fetish', 'gear', None, 'Amulet. Your weapon hits deal +1d6 Radiant to fiends.',
            [('bane', '3 1d6 Radiant')]),
}
if campaign.RAZORMAN:               # Razorman Christmas's own magic finds and rewards (the main ones stay, unused)
    assert not set(rm_treats.MAGIC) & set(MAGIC), "a Razorman magic item rewrites one the main campaign already has"
    MAGIC.update(rm_treats.MAGIC)


EFFECTS = {"save_all", "save", "skill", "skill_adv", "resist", "set_abil", "speed", "init", "temp_hp", "immune", "dr",
           "heal_kill", "on_hit", "bane", "on_hit_cond", "thorns"}


def magic_sql():
    out = ["-- magic items found in treats (tools/make_treats_sql.py MAGIC)"]
    effect_rows = []
    for entry, item in MAGIC.items():
        name, kind, nums, desc = item[:4]
        for key, value in (item[4] if len(item) > 4 else []):
            assert key in EFFECTS, f"item {entry}: unknown effect {key}"
            effect_rows.append(f"({entry}, '{key}', '{q(value)}')")
        if len(item) > 4 and item[4]:
            desc += " Requires attunement (three at once)."   # (DndEndgame.cpp)
        quality = 2 if kind == "gear" else 3
        sets = [f"`name` = '{q(name)}'", f"`description` = '{q(desc)}'", f"`Quality` = {quality}", "`RequiredLevel` = 0",
                "`AllowableClass` = -1", "`AllowableRace` = -1", "`MaxDurability` = 0", "`bonding` = 0"]
        sets += [f"`stat_type{i}` = 0, `stat_value{i}` = 0" for i in range(2, 11)]
        sets += [f"`spellid_{i}` = 0" for i in range(1, 6)]
        sets += ["`holy_res` = 0", "`fire_res` = 0", "`nature_res` = 0", "`frost_res` = 0", "`shadow_res` = 0",
                 "`arcane_res` = 0", "`block` = 0"]
        if kind == "weapon":
            sets += [f"`dmg_min1` = {nums[0]}", f"`dmg_max1` = {nums[0] * nums[1]}", "`dmg_min2` = 0", "`dmg_max2` = 0",
                     "`delay` = 2000", "`armor` = 0", "`stat_type1` = 31", f"`stat_value1` = {nums[2]}"]
        else:
            # gear: no armour value at all (anything with armour adds Armour Class); "ac": its armour is the bonus
            sets += [f"`armor` = {nums if kind == 'ac' else 0}", "`stat_type1` = 0", "`stat_value1` = 0"]
        out.append(f"UPDATE `item_template` SET {', '.join(sets)} WHERE `entry` = {entry};")
    import premium                                                             # the merchants' prize pieces
    for entry in premium.PREMIUM:
        assert entry not in MAGIC, f"prize piece {entry} is a found magic item too"
    rows, prem_effects = premium.item_sql(EFFECTS)
    out += rows
    effect_rows += prem_effects
    import endgame
    for entry, (spell, name, desc, gp, effects) in endgame.ELIXIRS.items():     # an elixir's effects, worn while it lasts
        assert entry not in MAGIC, f"elixir {entry} is a magic item too"
        for key, value in effects:
            assert key in EFFECTS, f"elixir {entry}: unknown effect {key}"
            effect_rows.append(f"({entry}, '{key}', '{q(value)}')")
    out.append("""CREATE TABLE IF NOT EXISTS `dnd_item_effect` (
  `entry` INT UNSIGNED NOT NULL,
  `effect` VARCHAR(16) NOT NULL,
  `value` VARCHAR(48) NOT NULL DEFAULT '',
  KEY `entry` (`entry`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DELETE FROM `dnd_item_effect`;""")
    if effect_rows:
        out.append("INSERT INTO `dnd_item_effect` (`entry`, `effect`, `value`) VALUES\n" + ",\n".join(effect_rows) + ";")
    return "\n".join(out) + "\n"


def q(t):
    return (t or "").replace("\\", "\\\\").replace("'", "''")


def build():
    if not campaign.RAZORMAN:                # (the main campaign's finds: Razorman's write their scrolls in)
        import scroll_finds                  # spell scrolls tucked into some finds (tools/scroll_finds.py)
        scroll_finds.apply([t for _, _, mod, _ in ZONES for t in mod.TREATS])
    import find_rewards                      # coin by the zone's level, and consumables in the empty-handed finds
    find_rewards.apply(ZONES)
    kinds = list(TELLS)
    tmpl = [f"({TELL_BASE + i}, 10, {TELLS[k][0]}, '{q(TELLS[k][1])}', {TELLS[k][2]}, 'go_dnd_treat')"
            for i, k in enumerate(kinds)]
    tmpl.append(f"({GLINT_ENTRY}, 10, 7554, 'Something Glinting', 0.6, 'go_dnd_treat')")
    treat_rows, spawn_rows, remove = [], [], []
    prop_tmpl, prop_addon, prop_spawns = {}, [], []    # (key, size, is a tell, name) -> entry

    def prop_entry(key, size, tell, name=""):
        k = (key, round(size, 3), tell, name)
        if k not in prop_tmpl:
            entry = PROP_ENTRY_BASE + len(prop_tmpl)
            assert entry < PROP_ENTRY_BASE + 600, "too many prop templates"
            prop_tmpl[k] = entry
            did = props.PROPS[key][0]
            # a tell: a goober the treat script answers; dressing: generic scenery, not selectable
            tmpl.append(f"({entry}, {10 if tell else 5}, {did}, '{q(name)}', {size}, '{'go_dnd_treat' if tell else ''}')")
            if not tell:
                prop_addon.append(f"({entry}, 0, 16)")
        return prop_tmpl[k]

    def rot(o):
        return f"0, 0, {math.sin(o / 2):.5f}, {math.cos(o / 2):.5f}"
    ground = None
    seen = set()
    for box, mapid, mod, opts in ZONES:
        anchors = treat_anchors.anchors(box, mapid, **opts)
        remove += getattr(mod, "REMOVE_CREATURES", [])
        for t in mod.TREATS:
            if "at" in t:
                if ground is None:
                    import terrain
                    ground = {0: terrain.Terrain("Azeroth"), 1: terrain.Terrain("Kalimdor")}
                ax, ay, ao = t["at"][0], t["at"][1], t["at"][-1]
                az = t["at"][2] if len(t["at"]) == 4 else ground[mapid].height(ax, ay)
                assert az is not None, f"treat {t['id']}: no ground at {t['at']}"
                anchors = dict(anchors)
                anchors[f"at:{t['id']}"] = (ax, ay, az, ao, "")
                t = dict(t, anchor=f"at:{t['id']}")
            assert t["anchor"] in anchors, f"treat {t['id']}: no anchor {t['anchor']}"
            assert t["id"] not in seen and t["id"] < 1000, f"treat id {t['id']} reused or too big"
            seen.add(t["id"])
            assert t.get("game", "") in GAMES, f"treat {t['id']}: unknown game {t.get('game')}"
            assert not t.get("grant") or t["grant"] in SKILLS, f"treat {t['id']}: unknown skill {t.get('grant')}"
            assert t["skill"] in SKILLS, f"treat {t['id']}: unknown skill {t['skill']}"
            assert t.get("game") != "song" or t.get("hint"), f"treat {t['id']}: a song needs the flag that teaches it"
            trial, trial_rewards, trial_texts = trial_columns(t)
            x, y, z, o, _ = anchors[t["anchor"]]
            guid = GUID_BASE + t["id"]
            if t.get("tell_m"):          # a prop tell (the stock tells' names overlap the props' keys)
                assert t["tell"] in props.PROPS, f"treat {t['id']}: no prop {t['tell']}"
                assert t.get("tell_name"), f"treat {t['id']}: a prop tell needs its hover name (tell_name)"
                entry = prop_entry(t["tell"], props.scale(t["tell"], t["tell_m"]), True, t["tell_name"])
            else:
                entry = TELL_BASE + kinds.index(t["tell"])
            for n, (key, dx, dy, po, metres) in enumerate(t.get("props", ())):
                assert key in props.PROPS, f"treat {t['id']}: no prop {key}"
                assert n < 10, f"treat {t['id']}: ten props at most"
                px, py, po = props.place(x, y, o, dx, dy, po)
                # seated on the terrain - or, in a city whose floors are buildings (`seat: tell`), at the find's own height
                pz = z if t.get("seat") == "tell" or not ground else ground[mapid].height(px, py)
                pguid = PROP_GUID_BASE + t["id"] * 10 + n
                assert PROP_DELETE[0] <= pguid <= PROP_DELETE[1], f"treat {t['id']}: its props' guids are outside {PROP_DELETE}"
                prop_spawns.append(f"({pguid}, {prop_entry(key, props.scale(key, metres), False)}, {mapid}, 1, 1, {px:.3f}, {py:.3f}, "
                                   f"{pz:.3f}, {po:.4f}, {rot(po)}, 0, 100, 1)")
            spawn_rows.append(f"({guid}, {entry}, {mapid}, 1, 1, {x:.3f}, {y:.3f}, {z:.3f}, {o:.4f}, 0, 0, "
                              f"{math.sin(o / 2):.5f}, {math.cos(o / 2):.5f}, 0, 100, 1)")
            treat_rows.append(
                f"({t['id']}, {mapid}, {x:.3f}, {y:.3f}, {z:.3f}, {o:.4f}, {1 if t['kind'] == 'passive' else 0}, "
                f"'{q(t['skill'])}', {t['dc']}, '{q(t.get('req', ''))}', '{q(t.get('free', ''))}', {guid}, "
                f"{t.get('radius', 10)}, {t.get('money', 0)}, {t.get('item', 0)}, {t.get('count', 1)}, "
                f"'{q(t.get('flag', ''))}', '{q(t.get('look', ''))}', '{q(t.get('found', ''))}', "
                f"'{q(t.get('success', ''))}', '{q(t.get('fail', ''))}', '{q(t.get('claim', ''))}', "
                f"'{q(t.get('free_text', ''))}', '{q(t.get('game', ''))}', '{q(t.get('hint', ''))}', "
                f"'{q(t.get('grant', ''))}', '{q(trial)}', '{q(trial_rewards)}', '{q(trial_texts)}')")
    # every hint is a flag some treat gives
    flags = {t.get("flag") for _, _, mod, _ in ZONES for t in mod.TREATS}
    for _, _, mod, _ in ZONES:
        for t in mod.TREATS:
            assert not t.get("hint") or t["hint"] in flags, f"treat {t['id']}: no treat gives the flag {t['hint']}"
    nl = ",\n"
    lf = "\n"
    return f"""-- mod-dnd: treats - small discoveries off the beaten path (generated by tools/make_treats_sql.py)
DROP TABLE IF EXISTS `dnd_treat`;
CREATE TABLE `dnd_treat` (
  `id` INT UNSIGNED NOT NULL,
  `map` INT UNSIGNED NOT NULL,
  `x` FLOAT NOT NULL, `y` FLOAT NOT NULL, `z` FLOAT NOT NULL, `o` FLOAT NOT NULL,
  `passive` TINYINT NOT NULL DEFAULT 0,
  `skill` VARCHAR(32) NOT NULL DEFAULT 'Perception',
  `dc` TINYINT NOT NULL DEFAULT 12,
  `req` VARCHAR(32) NOT NULL DEFAULT '',
  `free_for` VARCHAR(32) NOT NULL DEFAULT '',
  `tell_guid` INT UNSIGNED NOT NULL DEFAULT 0,
  `radius` FLOAT NOT NULL DEFAULT 10,
  `money` INT UNSIGNED NOT NULL DEFAULT 0,
  `item` INT UNSIGNED NOT NULL DEFAULT 0,
  `item_count` INT UNSIGNED NOT NULL DEFAULT 1,
  `flag` VARCHAR(32) NOT NULL DEFAULT '',
  `text_look` TEXT, `text_found` TEXT, `text_success` TEXT, `text_fail` TEXT, `text_claim` TEXT, `text_free` TEXT,
  `game` VARCHAR(16) NOT NULL DEFAULT '',
  `hint` VARCHAR(32) NOT NULL DEFAULT '',
  `grant_skill` VARCHAR(32) NOT NULL DEFAULT '',
  `trial` VARCHAR(64) NOT NULL DEFAULT '',
  `trial_rewards` VARCHAR(512) NOT NULL DEFAULT '',
  `trial_texts` TEXT,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
INSERT INTO `dnd_treat` VALUES
{nl.join(treat_rows)};

DELETE FROM `gameobject_template` WHERE `entry` BETWEEN {TELL_BASE} AND {GLINT_ENTRY};
DELETE FROM `gameobject_template` WHERE `entry` BETWEEN {PROP_ENTRY_BASE} AND {PROP_ENTRY_BASE + 599};
INSERT INTO `gameobject_template` (`entry`, `type`, `displayId`, `name`, `size`, `ScriptName`) VALUES
{nl.join(tmpl)};

DELETE FROM `gameobject` WHERE `guid` BETWEEN {GUID_BASE} AND {GUID_BASE + 999};
INSERT INTO `gameobject` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `position_x`, `position_y`, `position_z`,
  `orientation`, `rotation0`, `rotation1`, `rotation2`, `rotation3`, `spawntimesecs`, `animprogress`, `state`) VALUES
{nl.join(spawn_rows)};

-- the props: the dressing round the finds (tools/props.py), not selectable
DELETE FROM `gameobject_template_addon` WHERE `entry` BETWEEN {PROP_ENTRY_BASE} AND {PROP_ENTRY_BASE + 599};
{"INSERT INTO `gameobject_template_addon` (`entry`, `faction`, `flags`) VALUES" + lf + nl.join(prop_addon) + ";" if prop_addon else ""}
DELETE FROM `gameobject` WHERE `guid` BETWEEN {PROP_DELETE[0]} AND {PROP_DELETE[1]};
{"INSERT INTO `gameobject` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `position_x`, `position_y`, `position_z`," + lf + "  `orientation`, `rotation0`, `rotation1`, `rotation2`, `rotation3`, `spawntimesecs`, `animprogress`, `state`) VALUES" + lf + nl.join(prop_spawns) + ";" if prop_spawns else ""}

-- the stock quest givers whose spots the treats took
DELETE FROM `creature` WHERE `guid` IN ({", ".join(str(g) for g in remove) or "0"});
"""


ABILITIES = {"STR", "DEX", "CON", "INT", "WIS", "CHA"}
DAMAGE_TYPES = {"Slashing", "Piercing", "Bludgeoning", "Fire", "Cold", "Lightning", "Thunder", "Acid", "Poison", "Necrotic",
                "Radiant", "Psychic", "Force"}


def trial_columns(t):
    """A trial (a press-your-luck find, DndTreats.cpp): {"check": "Wisdom save" or a skill, "dcs": [...],
    "rungs": [(reward, text), ...]} - a reward is pieces joined by ',': gold:<copper>, item:<id>[x<n>], skill:<name>,
    abil:<STR..CHA> (+1 for good), resist:<type> (for good); the text is what you read on passing that rung."""
    tr = t.get("trial")
    if not tr:
        return "", "", ""
    tid = t["id"]
    check, dcs, rungs = tr["check"], tr["dcs"], tr["rungs"]
    assert check in SKILLS or (check.endswith(" save") and check[:3].upper() in ABILITIES), f"treat {tid}: trial check {check}"
    assert len(dcs) == len(rungs) >= 2, f"treat {tid}: a DC for every rung, two rungs at least"
    assert not t.get("game") and not t.get("money") and not t.get("item") and not t.get("grant"),         f"treat {tid}: a trial pays from its rungs (no game, money, item or grant of its own)"
    for reward, text in rungs:
        assert "|" not in text and "^" not in text and "|" not in reward and "^" not in reward, f"treat {tid}: '|' / '^' in a rung"
        for piece in reward.split(","):
            k, _, v = piece.partition(":")
            assert k in ("gold", "item", "skill", "abil", "resist"), f"treat {tid}: unknown reward {piece}"
            assert k != "abil" or v in ABILITIES, f"treat {tid}: unknown ability {v}"
            assert k != "resist" or v in DAMAGE_TYPES, f"treat {tid}: unknown damage type {v}"
            assert k != "skill" or v in SKILLS, f"treat {tid}: unknown skill {v}"
    return (f"{check}:{','.join(str(d) for d in dcs)}", "|".join(r for r, _ in rungs), "|".join(x for _, x in rungs))


def main():
    OUT.write_text(build() + magic_sql(), encoding="utf-8", newline="\n")
    print(f"treats: wrote {OUT.name}")


if __name__ == "__main__":
    main()
