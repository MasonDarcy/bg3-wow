"""The endgame's world SQL (2026_11_15_00_dnd_endgame.sql; run by tools/make_world_sql.py): what the Horde capitals add
on top of an ordinary zone. Engine side: DndEndgame.cpp.

  dnd_lair              the bosses' lair actions (LAIR in each capital's file)
  dnd_encounter_reward  what endgame encounters pay instead of XP (REWARDS in each capital's file)
  dnd_portal            the portal keepers' destinations (PORTALS below)
  dnd_elixir            stock elixirs drunk as D&D ones (ELIXIRS below; their effects go into dnd_item_effect with the
                        magic items - tools/make_treats_sql.py)
Also the portal keepers themselves (their templates and spawns), each capital's graveyard with its Brother Marrow, and
the Forsaken made undead.
"""
import undercity
import thunderbluff
import orgrimmar

KEEPER_BASE = 9102001           # portal keeper creature templates
SPAWN_BASE = 9003001            # endgame creature spawns (keepers, Marrows): 9003001..9003099
GRAVEYARD_BASE = 1800           # game_graveyard ids for the capitals

# spells a reward teaches (the sixth field of a REWARDS entry), each with its own spell script (the D&D actions,
# 200001-201999, go through spell_dnd_generic; these are ordinary WoW spells with a check of their own)
SPIRIT_OF_THE_WIND = 202001     # tools/make_patch.py; DndRazorman.cpp spell_dnd_spirit_of_the_wind
LEARNT_SPELLS = {SPIRIT_OF_THE_WIND: "spell_dnd_spirit_of_the_wind"}

CAPITALS = [undercity, thunderbluff, orgrimmar]

# portal keepers: entry -> (cloned from, name, subname, map, x, y, z, o)
KEEPERS = {
    9102001: (5694, "Magister Halloran", "Portal Keeper", 0, -9006.0, 843.0, 105.95, 0.80),   # beside Archmage Malin
    9102002: (1309, "Tessaly Vane", "Portal Keeper", 0, 1786.9, 132.6, -63.76, 5.85),        # the Undercity's portal room
    9102003: (1312, "Corwin Ashdale", "Portal Keeper", 1, -1258.3, 20.2, 128.3, 1.60),       # by Thunder Bluff's bank
    9102004: (2708, "Merrisande Vale", "Portal Keeper", 1, 1627.2, -4376.1, 12.2, 2.30),     # by Orgrimmar's bank
}
# where they send you: entry -> [(label, what they say, map, x, y, z, o, zone, level)]
PORTALS = {
    9102001: [
        ("The Undercity", "Lordaeron's capital, under the ruins - the Banshee Queen's city. Mind your breath down "
         "there; they notice it.", 0, 1791.0, 127.5, -63.76, 1.10, undercity.ZONE[0], 6),
        ("Thunder Bluff", "The tauren's mesas, high over Mulgore. Their chieftain is an honourable bull - but someone "
         "has been telling him lies about you.", 1, -1255.5, 28.0, 128.3, 1.60, thunderbluff.ZONE[0], 6),
        ("Orgrimmar", "The Warchief's city. If you go there, go ready - it's the heart of the Horde, and it will fight "
         "like one.", 1, 1624.8, -4371.5, 12.2, 2.30, orgrimmar.ZONE[0], 6),
    ],
    9102002: [
        ("Stormwind", "Home, then. Try not to bring anything back with you.", 0, -9003.0, 846.0, 105.95, 0.8, 0, 1),
    ],
    9102003: [
        ("Stormwind", "Home. Mind the step - the mesa's a long way down.", 0, -9003.0, 846.0, 105.95, 0.8, 0, 1),
    ],
    9102004: [
        ("Stormwind", "Home, and quickly. The grunts have started noticing me.", 0, -9003.0, 846.0, 105.95, 0.8, 0, 1),
    ],
}
# the party's contacts in each capital: the only villagers there (their talk and quests: tools/villagers_capitals.py,
# tools/quests_<capital>.py), standing by the portal keeper, out of every encounter's way. A friendly look-alike of a
# stock humanoid: entry -> (cloned from, name, subname, map, x, y, z, o)
CONTACT_BASE = 9102011
CONTACTS = {
    9102011: (5497, "Magus Ilsabet Crane", "Kirin Tor", 0, 1783.4, 136.0, -63.76, 5.60),
    9102012: (1570, "Tobin Ashgrave", "Deathguard Deserter", 0, 1795.6, 121.2, -63.76, 2.20),
    9102013: (4944, "Envoy Garrel Thane", "Theramore", 1, -1261.6, 23.6, 128.3, 0.80),
    9102014: (3036, "Talo Mistrunner", "Cenarion Circle", 1, -1250.2, 21.4, 128.3, 2.40),
    9102015: (12336, "Brother Aldous Venn", "Argent Dawn", 1, 1623.4, -4380.0, 12.2, 1.60),
    9102016: (3497, "Fizzlecog Brightwire", "Steamwheedle Cartel", 1, 1631.0, -4372.4, 12.2, 3.60),
}
# innkeepers of the campaign's own (Razorman's camps: tools/rm_endgame.py INNS): a contact's tuple, spawned as a villager
# that keeps an inn (npcflag gossip + innkeeper) - its hearth, its tavern games and its role's talk (DndDialogue.cpp
# TownRoleOf takes them outside the town zones too)
INN_BASE = 9102031
INNS = {}

# the capitals the portal room lists that aren't built yet (level 99: the keeper says the way isn't open)
CLOSED_CAPITALS = []          # (zone, name, 99, areas, text): a capital the portal room lists before it is built

# graveyards inside the capitals (a death there is raised there): (zone area id, map, x, y, z, Brother Marrow's o)
GRAVEYARDS = [
    (1497, 0, 1800.1, 124.8, -63.76, 2.58),       # the Undercity's portal room
    (1638, 1, -1253.0, 25.0, 128.3, 3.30),        # Thunder Bluff's bank
    (1637, 1, 1632.0, -4382.0, 12.2, 2.30),       # Orgrimmar's bank
]

# elixirs: stock elixir item -> (its spell, name, description, gp, [(effect, value)]) - worn until the end of the next
# fight (or an hour), one at a time (DndEndgame.cpp)
ELIXIRS = {
    3825: (3593, "Elixir of Vigour", "Drink: 10 temporary hit points when your next fight starts (at once, if you're in "
           "one). Lasts until the end of your next fight, or an hour.", 120, [("temp_hp", "10")]),
    13445: (11348, "Elixir of Stoneskin", "Drink: damage from enemies is reduced by 2 until the end of your next fight "
            "(or an hour).", 200, [("dr", "2")]),
    3391: (3164, "Elixir of Hill Giant Strength", "Drink: your Strength is 21 until the end of your next fight (or an "
           "hour).", 200, [("set_abil", "STR 21")]),
    9088: (11371, "Elixir of the Grave Ward", "Drink: resistance to Necrotic and Poison damage until the end of your "
           "next fight (or an hour).", 150, [("resist", "Necrotic"), ("resist", "Poison")]),
    9187: (11334, "Elixir of Quickness", "Drink: +3 to initiative and +3 m movement until the end of your next fight "
           "(or an hour).", 150, [("init", "3"), ("speed", "3")]),
    13454: (17539, "Elixir of Clarity", "Drink: +3 to Constitution and Wisdom saving throws until the end of your next "
            "fight (or an hour).", 150, [("save", "CON 3"), ("save", "WIS 3")]),
    6373: (7844, "Elixir of Fire Ward", "Drink: resistance to Fire damage until the end of your next fight (or an "
           "hour).", 120, [("resist", "Fire")]),
}

# burst / grip / call: the lair acting at the top of a round. phase: the boss changes once, the first round it starts
# at or under `most` per cent of its hit points - `text` is told, `dice` it heals, `entry` its new display (0: keeps
# its look). A lair action's stop "before:<n>" / "after:<n>" waits for the lair's n-th action (a phase, from 1) or
# ends with it (DndCombat.cpp LairRound)
# aid / mend: the party's friends, come to help - `dice` damage to one of the boss's side (its people first), or healed
# by everyone in the party; give them a stop "if:<story flag>" so only the parties who made those friends meet them.
# A stop is a comma-separated list, off if any of it holds: "cleared:<id>", "found:<treat>", "story:<flag>" (set),
# "if:<flag>" (not set), "before:<n>", "after:<n>" (DndEndgame.cpp LairStopped)
LAIR_KINDS = {"burst", "grip", "call", "phase", "aid", "mend"}
TITLES = {178: ("%s the Queenslayer", 143), 179: ("%s the Mesa-Breaker", 144), 180: ("%s, Bane of the Warchief", 145)}      # CharTitles.dbc rows (tools/make_patch.py): id -> (name, bit index)

# Razorman Christmas (tools/campaign.py) has no portal keepers or contacts: its own lairs, rewards, titles and graveyards
# (tools/rm_endgame.py). Its zones are levelled (LEVELLED in the zone's module): their encounters pay XP, and rewards on
# top where they have them. Every title of both campaigns goes into CharTitles.dbc (one client): ALL_TITLES.
import campaign  # noqa: E402
import rm_titles  # noqa: E402
ALL_TITLES = {**TITLES, **rm_titles.TITLES}
if campaign.RAZORMAN:
    from rm_endgame import CAPITALS, KEEPERS, PORTALS, CONTACTS, INNS, CLOSED_CAPITALS, GRAVEYARDS  # noqa: F811,E402
    TITLES = rm_titles.TITLES


SPAWN_HEAD = ("INSERT INTO `creature` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `equipment_id`, `position_x`, "
              "`position_y`,\n  `position_z`, `orientation`, `spawntimesecs`, `wander_distance`, `currentwaypoint`, "
              "`MovementType`) VALUES")


def q(t):
    return (t or "").replace("\\", "\\\\").replace("'", "''")


def sql():
    from coldridge import STATS, ENCOUNTERS as ALL_ENCOUNTERS
    every_id = {e[0] for e in ALL_ENCOUNTERS}
    lair_rows, reward_rows = [], []
    for cap in CAPITALS:
        enc_ids = {e[0] for e in cap.ENCOUNTERS}
        for eid, actions in cap.LAIR.items():
            assert eid in enc_ids, f"lair for unknown encounter {eid}"
            for i, (kind, name, text, dice, dtype, save, dc, radius, entry, most, stop) in enumerate(actions, 1):
                assert kind in LAIR_KINDS, f"encounter {eid}: unknown lair kind {kind}"
                assert kind != "call" or entry in STATS, f"encounter {eid}: lair call {entry} has no stat block"
                assert kind != "burst" or dice, f"encounter {eid}: a burst needs dice"
                for token in filter(None, stop.split(",")):
                    k, _, what = token.partition(":")
                    assert k in ("cleared", "found", "story", "if", "before", "after") and what, f"lair stop {stop}"
                    if k == "cleared":
                        assert int(what) in every_id, f"lair stop {stop}"
                assert kind not in ("aid", "mend") or dice, f"encounter {eid}: allies need dice"
                assert len(name) <= 64 and len(text) <= 255 and len(stop) <= 160, f"encounter {eid}: {name} too long"
                party_min = 2 if kind == "call" else 1      # (alone, no reinforcements: tools/balance.py)
                lair_rows.append(f"({eid}, {i}, '{kind}', '{q(name)}', '{q(text)}', '{dice}', '{dtype}', '{save}', {dc}, "
                                 f"{radius}, {entry}, {most}, '{q(stop)}', {party_min})")
        for eid, rewards in cap.REWARDS.items():
            assert eid in enc_ids, f"rewards for unknown encounter {eid}"
            for item, count, money, title, *more in rewards:
                # (item, count, copper, title[, story condition[, spell learnt]]): a reward may wait on how it went - a
                # title for the merciful ending, another for the hard one (DndEndgame.cpp GiveRewards)
                assert not title or title in TITLES, f"encounter {eid}: unknown title {title}"
                cond = more[0] if more else ""
                spell = more[1] if len(more) > 1 else 0
                assert not spell or spell in LEARNT_SPELLS, f"encounter {eid}: spell {spell} has no script"
                reward_rows.append(f"({eid}, {item}, {count}, {money}, {title}, '{q(cond)}', {spell})")
        if not getattr(cap, "LEVELLED", False):
            assert all(e[5] == 0 for e in cap.ENCOUNTERS), f"{cap.ZONE[1]}: endgame encounters pay no XP"
            assert set(cap.REWARDS) == enc_ids, f"{cap.ZONE[1]}: every endgame encounter pays something"
    # the zone bosses' lairs, for bigger parties (tools/balance.py)
    import balance
    from coldridge import ENCOUNTERS, ZONES
    # (a levelled zone's encounters keep the bigger-party lairs, all but the ones with a lair of their own)
    capital_ids = {e[0] for c in CAPITALS for e in c.ENCOUNTERS if not getattr(c, "LEVELLED", False) or e[0] in c.LAIR}
    for r in balance.lair_rows(ENCOUNTERS, STATS, {z[0]: z[2] for z in ZONES}, capital_ids):
        (eid, i, kind, name, text, dice, dtype, save, dc, radius, entry, most, stop, party_min) = r
        assert kind != "call" or entry in STATS, f"encounter {eid}: lair call {entry} has no stat block"
        lair_rows.append(f"({eid}, {i}, '{kind}', '{q(name)}', '{q(text)}', '{dice}', '{dtype}', '{save}', {dc}, "
                         f"{radius}, {entry}, {most}, '{q(stop)}', {party_min})")
    portal_rows = []
    for entry, dests in PORTALS.items():
        assert entry in KEEPERS
        for i, (label, say, mp, x, y, z, o, zone, level) in enumerate(dests, 1):
            portal_rows.append(f"({entry}, {i}, '{q(label)}', '{q(say)}', {mp}, {x}, {y}, {z}, {o}, {zone}, {level})")
    elixir_rows = [f"({spell}, {item})" for item, (spell, *_rest) in ELIXIRS.items()]
    keeper_sql, spawn_rows = [], []
    for n, (entry, (src, name, sub, mp, x, y, z, o)) in enumerate(KEEPERS.items()):
        keeper_sql.append(f"""CREATE TEMPORARY TABLE `dnd_tmp_ct` SELECT * FROM `creature_template` WHERE `entry` = {src};
UPDATE `dnd_tmp_ct` SET `entry` = {entry}, `name` = '{q(name)}', `subname` = '{q(sub)}', `faction` = 35, `npcflag` = 1,
  `gossip_menu_id` = 0, `minlevel` = 5, `maxlevel` = 5, `AIName` = '', `ScriptName` = 'npc_dnd_portal', `MovementType` = 0,
  `lootid` = 0, `mingold` = 0, `maxgold` = 0, `flags_extra` = 0;
INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_ct`;
DROP TEMPORARY TABLE `dnd_tmp_ct`;
INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, `VerifiedBuild`)
  SELECT {entry}, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, 0 FROM `creature_template_model` WHERE `CreatureID` = {src};""")
        spawn_rows.append(f"({SPAWN_BASE + n}, {entry}, {mp}, 1, 1, 0, {x}, {y}, {z}, {o}, 300, 0, 0, 0)")
    assert not set(CONTACTS) & set(KEEPERS) and all(CONTACT_BASE <= e < CONTACT_BASE + 20 for e in CONTACTS)
    for n, (entry, (src, name, sub, mp, x, y, z, o)) in enumerate(CONTACTS.items()):
        # a villager like any other (DndDialogue.cpp TownRoleOf): friendly, a humanoid, no script of its own
        keeper_sql.append(f"""CREATE TEMPORARY TABLE `dnd_tmp_ct` SELECT * FROM `creature_template` WHERE `entry` = {src};
UPDATE `dnd_tmp_ct` SET `entry` = {entry}, `name` = '{q(name)}', `subname` = '{q(sub)}', `faction` = 35, `npcflag` = 1,
  `type` = 7, `gossip_menu_id` = 0, `minlevel` = 5, `maxlevel` = 5, `AIName` = '', `ScriptName` = '', `MovementType` = 0,
  `lootid` = 0, `mingold` = 0, `maxgold` = 0, `flags_extra` = 0;
INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_ct`;
DROP TEMPORARY TABLE `dnd_tmp_ct`;
INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, `VerifiedBuild`)
  SELECT {entry}, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, 0 FROM `creature_template_model` WHERE `CreatureID` = {src};""")
        spawn_rows.append(f"({SPAWN_BASE + 20 + n}, {entry}, {mp}, 1, 1, 0, {x}, {y}, {z}, {o}, 300, 0, 0, 0)")
    assert all(INN_BASE <= e < INN_BASE + 10 for e in INNS) and not set(INNS) & (set(CONTACTS) | set(KEEPERS))
    for n, (entry, (src, name, sub, mp, x, y, z, o)) in enumerate(INNS.items()):
        keeper_sql.append(f"""CREATE TEMPORARY TABLE `dnd_tmp_ct` SELECT * FROM `creature_template` WHERE `entry` = {src};
UPDATE `dnd_tmp_ct` SET `entry` = {entry}, `name` = '{q(name)}', `subname` = '{q(sub)}', `faction` = 35, `npcflag` = 65537,
  `type` = 7, `gossip_menu_id` = 0, `minlevel` = 5, `maxlevel` = 5, `AIName` = '', `ScriptName` = '', `MovementType` = 0,
  `lootid` = 0, `mingold` = 0, `maxgold` = 0, `flags_extra` = 0;
INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_ct`;
DROP TEMPORARY TABLE `dnd_tmp_ct`;
INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, `VerifiedBuild`)
  SELECT {entry}, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, 0 FROM `creature_template_model` WHERE `CreatureID` = {src};""")
        spawn_rows.append(f"({SPAWN_BASE + 70 + n}, {entry}, {mp}, 1, 1, 0, {x}, {y}, {z}, {o}, 300, 0, 0, 0)")
    gy_rows, gyz_rows, gy_zones = [], [], []
    for n, (area, mp, x, y, z, o) in enumerate(GRAVEYARDS):
        gid = GRAVEYARD_BASE + n
        gy_rows.append(f"({gid}, {mp}, {x}, {y}, {z}, 'mod-dnd: an endgame capital')")
        gyz_rows.append(f"({gid}, {area}, 0, 'mod-dnd: an endgame capital')")
        gy_zones.append(str(area))
        spawn_rows.append(f"({SPAWN_BASE + 50 + n}, 6491, {mp}, 1, 1, 0, {x}, {y}, {z}, {o}, 300, 0, 0, 0)")
    undead = [e for cap in CAPITALS for e in getattr(cap, "UNDEAD", [])]
    nl = ",\n"
    lo, hi = KEEPER_BASE, KEEPER_BASE + 98

    def insert(head, rows):
        return f"{head}\n{nl.join(rows)};" if rows else "-- (none)"
    return f"""-- mod-dnd: the endgame (generated by tools/endgame.py)

-- lair actions: a boss's home acts at the top of each round (DndEndgame.cpp, DndCombat.cpp LairRound)
DROP TABLE IF EXISTS `dnd_lair`;
CREATE TABLE `dnd_lair` (
  `encounter_id` INT UNSIGNED NOT NULL,
  `idx` TINYINT UNSIGNED NOT NULL,
  `kind` VARCHAR(8) NOT NULL,
  `name` VARCHAR(64) NOT NULL,
  `text` VARCHAR(255) NOT NULL DEFAULT '',
  `dice` VARCHAR(16) NOT NULL DEFAULT '',
  `dmg_type` VARCHAR(16) NOT NULL DEFAULT 'Necrotic',
  `save_abil` VARCHAR(4) NOT NULL DEFAULT 'DEX',
  `dc` TINYINT NOT NULL DEFAULT 13,
  `radius` FLOAT NOT NULL DEFAULT 3,
  `entry` INT UNSIGNED NOT NULL DEFAULT 0,
  `most` TINYINT UNSIGNED NOT NULL DEFAULT 2,
  `stop` VARCHAR(160) NOT NULL DEFAULT '',
  `party_min` TINYINT UNSIGNED NOT NULL DEFAULT 1,
  PRIMARY KEY (`encounter_id`, `idx`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
{insert("INSERT INTO `dnd_lair` VALUES", lair_rows)}

-- what endgame encounters pay instead of XP (first clear): items, coin (copper), a title (CharTitles.dbc)
DROP TABLE IF EXISTS `dnd_encounter_reward`;
CREATE TABLE `dnd_encounter_reward` (
  `encounter_id` INT UNSIGNED NOT NULL,
  `item` INT UNSIGNED NOT NULL DEFAULT 0,
  `count` INT UNSIGNED NOT NULL DEFAULT 1,
  `money` INT UNSIGNED NOT NULL DEFAULT 0,
  `title` INT UNSIGNED NOT NULL DEFAULT 0,
  `cond` VARCHAR(128) NOT NULL DEFAULT '',
  `spell` INT UNSIGNED NOT NULL DEFAULT 0,
  KEY `encounter_id` (`encounter_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
{insert("INSERT INTO `dnd_encounter_reward` VALUES", reward_rows)}

-- portal keepers' destinations
DROP TABLE IF EXISTS `dnd_portal`;
CREATE TABLE `dnd_portal` (
  `entry` INT UNSIGNED NOT NULL,
  `idx` TINYINT UNSIGNED NOT NULL,
  `label` VARCHAR(64) NOT NULL,
  `say` VARCHAR(255) NOT NULL DEFAULT '',
  `map` INT UNSIGNED NOT NULL,
  `x` FLOAT NOT NULL, `y` FLOAT NOT NULL, `z` FLOAT NOT NULL, `o` FLOAT NOT NULL,
  `zone` INT UNSIGNED NOT NULL DEFAULT 0,
  `level` TINYINT UNSIGNED NOT NULL DEFAULT 1,
  PRIMARY KEY (`entry`, `idx`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
{insert("INSERT INTO `dnd_portal` VALUES", portal_rows)}

-- elixirs (their effects are dnd_item_effect rows, like the magic items')
DROP TABLE IF EXISTS `dnd_elixir`;
CREATE TABLE `dnd_elixir` (
  `spell` INT UNSIGNED NOT NULL,
  `item` INT UNSIGNED NOT NULL,
  PRIMARY KEY (`spell`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
{insert("INSERT INTO `dnd_elixir` VALUES", elixir_rows)}
DELETE FROM `spell_script_names` WHERE `ScriptName` IN ('spell_dnd_elixir', {", ".join(f"'{n}'" for n in LEARNT_SPELLS.values())});
INSERT INTO `spell_script_names` (`spell_id`, `ScriptName`) VALUES
{nl.join([f"({spell}, '{name}')" for spell, name in LEARNT_SPELLS.items()]
         + [f"({spell}, 'spell_dnd_elixir')" for spell, *_r in ELIXIRS.values()])};

-- the portal keepers
DELETE FROM `creature_template` WHERE `entry` BETWEEN {lo} AND {hi};
DELETE FROM `creature_template_model` WHERE `CreatureID` BETWEEN {lo} AND {hi};
{chr(10).join(keeper_sql)}

-- each capital's graveyard: a death there is raised there (Brother Marrow beside it), not in the Horde lands outside
DELETE FROM `graveyard_zone` WHERE `GhostZone` IN ({",".join(gy_zones) or "0"}) AND `Faction` <> 67;
DELETE FROM `graveyard_zone` WHERE `ID` BETWEEN {GRAVEYARD_BASE} AND {GRAVEYARD_BASE + 9};
DELETE FROM `game_graveyard` WHERE `ID` BETWEEN {GRAVEYARD_BASE} AND {GRAVEYARD_BASE + 9};
{insert("INSERT INTO `game_graveyard` (`ID`, `Map`, `x`, `y`, `z`, `Comment`) VALUES", gy_rows)}
{insert("INSERT INTO `graveyard_zone` (`ID`, `GhostZone`, `Faction`, `Comment`) VALUES", gyz_rows)}

DELETE FROM `creature` WHERE `guid` BETWEEN {SPAWN_BASE} AND {SPAWN_BASE + 98};
{insert(SPAWN_HEAD, spawn_rows)}

-- the Forsaken are undead (Turn Undead, holy water and the bane gear work on them)
UPDATE `creature_template` SET `type` = 6 WHERE `entry` IN ({",".join(map(str, undead)) or "0"});
"""
