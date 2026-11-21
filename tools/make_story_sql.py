"""Builds the story's world SQL (tools/story.py -> dnd_story_* tables, and the story's own spawns). Run by make_world_sql.py.
The story's state - which flags are set, standing, the lean - is the server's, in the characters database
(dnd_story_state, DndStory.cpp)."""
import re

import story

ONE = r"!?story:[a-z0-9_]+((>=|<=)-?\d+)?|rep:[a-z]+(>=|<=)-?\d+|lean(>=|<=)-?\d+|!?resolved:\d+|!?found:[a-z_]+|" \
      r"!?stage:[a-z0-9_]+\.[a-z0-9_]+|!?reached:[a-z0-9_]+"
COND = re.compile(rf"^({ONE}|count:({ONE})(\|({ONE}))*(>=\d+)?)$")
EFFECT = re.compile(r"^(!?[a-z0-9_]+(=-?\d+)?|rep:[a-z]+[+-]\d+|lean[+-]\d+|(take|give):\d+(x\d+)?)$")


def q(s):
    return str(s).replace("\\", "\\\\").replace("'", "\\'")


def check_cond(cond, where):
    for c in filter(None, (x.strip() for x in cond.split(","))):
        assert COND.match(c), f"{where}: bad condition '{c}'"
        if c.startswith("rep:"):
            fac = c[4:].split(">")[0].split("<")[0]
            assert fac in {f[0] for f in story.FACTIONS}, f"{where}: unknown faction '{fac}'"


def check_effects(effects, where):
    for e in filter(None, (x.strip() for x in effects.split(","))):
        assert EFFECT.match(e), f"{where}: bad effect '{e}'"
        if e.startswith("rep:"):
            fac = re.split(r"[+-]", e[4:])[0]
            assert fac in {f[0] for f in story.FACTIONS}, f"{where}: unknown faction '{fac}'"


def sql(dialogue, encounters):
    """dialogue: every node id; encounters: every encounter id"""
    import quests
    stage_rows, place_rows = quests.compile_into(story)      # (the quests: Journal threads and hint rumours, then stages)
    out = ["-- the story (tools/story.py, make_story_sql.py): what carries over between encounters, server-wide"]
    out.append("""DROP TABLE IF EXISTS `dnd_story_faction`;
CREATE TABLE `dnd_story_faction` (`id` VARCHAR(16) NOT NULL, `name` VARCHAR(64) NOT NULL, `description` VARCHAR(255) NOT NULL,
  `sort` TINYINT UNSIGNED NOT NULL, PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_thread`;
CREATE TABLE `dnd_story_thread` (`id` VARCHAR(32) NOT NULL, `title` VARCHAR(64) NOT NULL, `sort` SMALLINT UNSIGNED NOT NULL,
  PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_entry`;
CREATE TABLE `dnd_story_entry` (`thread` VARCHAR(32) NOT NULL, `idx` TINYINT UNSIGNED NOT NULL, `cond` VARCHAR(255) NOT NULL,
  `text` VARCHAR(1000) NOT NULL, PRIMARY KEY (`thread`, `idx`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_outcome`;
CREATE TABLE `dnd_story_outcome` (`encounter_id` INT UNSIGNED NOT NULL, `how` VARCHAR(8) NOT NULL, `effects` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`encounter_id`, `how`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_start`;
CREATE TABLE `dnd_story_start` (`encounter_id` INT UNSIGNED NOT NULL, `idx` TINYINT UNSIGNED NOT NULL, `cond` VARCHAR(255) NOT NULL,
  `node` INT UNSIGNED NOT NULL, PRIMARY KEY (`encounter_id`, `idx`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_absent`;
CREATE TABLE `dnd_story_absent` (`encounter_id` INT UNSIGNED NOT NULL, `cond` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`encounter_id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_world`;
CREATE TABLE `dnd_story_world` (`guid` INT UNSIGNED NOT NULL, `cond` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`guid`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_rumor`;
CREATE TABLE `dnd_story_rumor` (`id` INT UNSIGNED NOT NULL, `zone` INT UNSIGNED NOT NULL, `cond` VARCHAR(255) NOT NULL,
  `text` VARCHAR(500) NOT NULL, PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_milestone`;
CREATE TABLE `dnd_story_milestone` (`id` VARCHAR(32) NOT NULL, `cond` VARCHAR(255) NOT NULL, `title` VARCHAR(64) NOT NULL,
  `headline` VARCHAR(255) NOT NULL, `sender` INT UNSIGNED NOT NULL, `subject` VARCHAR(64) NOT NULL, `letter` VARCHAR(1000) NOT NULL,
  `money` INT UNSIGNED NOT NULL, `item` INT UNSIGNED NOT NULL, `sort` SMALLINT UNSIGNED NOT NULL,
  PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;""")

    def insert(table, cols, rows):
        if rows:
            out.append(f"INSERT INTO `{table}` ({', '.join(f'`{c}`' for c in cols)}) VALUES\n" + ",\n".join(rows) + ";")

    insert("dnd_story_faction", ["id", "name", "description", "sort"],
           [f"('{fid}', '{q(name)}', '{q(desc)}', {i})" for i, (fid, name, desc) in enumerate(story.FACTIONS)])
    threads, entries = [], []
    for i, (tid, title, items) in enumerate(story.THREADS):
        assert re.match(r"^[a-z0-9_]+$", tid), f"thread id '{tid}'"
        threads.append(f"('{tid}', '{q(title)}', {i})")
        for k, (cond, text) in enumerate(items):
            check_cond(cond, f"thread {tid} entry {k}")
            entries.append(f"('{tid}', {k}, '{q(cond)}', '{q(text)}')")
    insert("dnd_story_thread", ["id", "title", "sort"], threads)
    insert("dnd_story_entry", ["thread", "idx", "cond", "text"], entries)
    rows = []
    for eid, hows in story.OUTCOMES.items():
        assert eid in encounters, f"outcome for unknown encounter {eid}"
        for how, effects in hows.items():
            assert how in ("peace", "sour", "fight"), f"encounter {eid}: outcome '{how}'"
            check_effects(effects, f"encounter {eid} {how}")
            rows.append(f"({eid}, '{how}', '{q(effects)}')")
    insert("dnd_story_outcome", ["encounter_id", "how", "effects"], rows)
    rows = []
    for eid, alts in story.STARTS.items():
        assert eid in encounters, f"start for unknown encounter {eid}"
        for k, (cond, node) in enumerate(alts):
            check_cond(cond, f"encounter {eid} start {k}")
            assert node in dialogue, f"encounter {eid}: start node {node} missing"
            rows.append(f"({eid}, {k}, '{q(cond)}', {node})")
    insert("dnd_story_start", ["encounter_id", "idx", "cond", "node"], rows)
    rows = []
    for eid, cond in story.ABSENT.items():
        assert eid in encounters, f"absent: unknown encounter {eid}"
        check_cond(cond, f"absent {eid}")
        rows.append(f"({eid}, '{q(cond)}')")
    insert("dnd_story_absent", ["encounter_id", "cond"], rows)
    rows = []
    for guid, cond in story.WORLD:
        check_cond(cond, f"world spawn {guid}")
        rows.append(f"({guid}, '{q(cond)}')")
    insert("dnd_story_world", ["guid", "cond"], rows)
    rows = []
    for i, (zone, cond, text) in enumerate(story.RUMORS, 1):
        check_cond(cond, f"rumor {i}")
        assert len(text) <= 500, f"rumor {i} is too long"
        rows.append(f"({i}, {zone}, '{q(cond)}', '{q(text)}')")
    insert("dnd_story_rumor", ["id", "zone", "cond", "text"], rows)
    rows = []
    ids = set()
    for i, (mid, cond, title, headline, sender, subject, letter, money, item) in enumerate(getattr(story, "MILESTONES", []), 1):
        check_cond(cond, f"milestone {mid}")
        assert mid not in ids and len(title) <= 64 and len(subject) <= 64 and len(letter) <= 1000 and len(headline) <= 255, mid
        ids.add(mid)
        rows.append(f"('{q(mid)}', '{q(cond)}', '{q(title)}', '{q(headline)}', {sender}, '{q(subject)}', '{q(letter)}', "
                    f"{money}, {item}, {i})")
    insert("dnd_story_milestone", ["id", "cond", "title", "headline", "sender", "subject", "letter", "money", "item", "sort"], rows)
    # the quests' stages and places (tools/quests.py; DndStory.cpp CheckStages, UpdatePlaces)
    out.append("""DROP TABLE IF EXISTS `dnd_story_stage`;
CREATE TABLE `dnd_story_stage` (`id` VARCHAR(64) NOT NULL, `sort` SMALLINT UNSIGNED NOT NULL, `quest` VARCHAR(64) NOT NULL,
  `cond` VARCHAR(500) NOT NULL, `effects` VARCHAR(255) NOT NULL, `xp` INT UNSIGNED NOT NULL, `items` VARCHAR(128) NOT NULL,
  `zone` INT UNSIGNED NOT NULL, PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_story_place`;
CREATE TABLE `dnd_story_place` (`id` VARCHAR(32) NOT NULL, `cond` VARCHAR(255) NOT NULL, `text` VARCHAR(255) NOT NULL,
  `map` INT UNSIGNED NOT NULL, `x` FLOAT NOT NULL, `y` FLOAT NOT NULL, `z` FLOAT NOT NULL, `radius` FLOAT NOT NULL,
  PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;""")
    rows = []
    for sort, sid, title, cond, effects, xp, items, zone in stage_rows:
        check_cond(cond, f"stage {sid}")
        check_effects(effects, f"stage {sid}")
        assert len(sid) <= 64 and len(title) <= 64, sid
        rows.append(f"('{sid}', {sort}, '{q(title)}', '{q(cond)}', '{q(effects)}', {xp}, '{items}', {zone})")
    insert("dnd_story_stage", ["id", "sort", "quest", "cond", "effects", "xp", "items", "zone"], rows)
    rows = []
    for pid, mp, x, y, z, radius, cond, text in place_rows:
        check_cond(cond, f"place {pid}")
        assert len(text) <= 255, pid
        rows.append(f"('{pid}', '{q(cond)}', '{q(text)}', {mp}, {x}, {y}, {z}, {radius})")
    insert("dnd_story_place", ["id", "cond", "text", "map", "x", "y", "z", "radius"], rows)
    # the bodies: a stock creature's look, lying dead (stand state 7, the dead flag), not selectable, not attackable,
    # no script and nothing to say
    clo, chi = story.CORPSE_RANGE
    out.append(f"DELETE FROM `creature_template` WHERE `entry` BETWEEN {clo} AND {chi};")
    out.append(f"DELETE FROM `creature_template_model` WHERE `CreatureID` BETWEEN {clo} AND {chi};")
    out.append(f"DELETE FROM `creature_template_addon` WHERE `entry` BETWEEN {clo} AND {chi};")
    for entry, (src, name, display) in story.CORPSES.items():
        assert clo <= entry <= chi, f"corpse {entry} outside {clo}..{chi}"
        out.append(f"""CREATE TEMPORARY TABLE `dnd_tmp_corpse` SELECT * FROM `creature_template` WHERE `entry` = {src};
UPDATE `dnd_tmp_corpse` SET `entry` = {entry}, `name` = '{q(name)}', `subname` = NULL, `faction` = 35, `npcflag` = 0,
  `unit_flags` = 33554434, `dynamicflags` = 32, `gossip_menu_id` = 0, `minlevel` = 1, `maxlevel` = 1, `AIName` = '',
  `ScriptName` = '', `MovementType` = 0, `lootid` = 0, `mingold` = 0, `maxgold` = 0, `RegenHealth` = 0;
INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_corpse`;
DROP TEMPORARY TABLE `dnd_tmp_corpse`;
INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, `VerifiedBuild`)
  VALUES ({entry}, 0, {display}, 1, 1, 0);
INSERT INTO `creature_template_addon` (`entry`, `bytes1`) VALUES ({entry}, 7);""")
    lo, hi = story.STORY_GUID_BASE + 1, story.STORY_GUID_BASE + story.STORY_GUID_SPAN
    out.append(f"DELETE FROM `creature` WHERE `guid` BETWEEN {lo} AND {hi};")
    rows = []
    for guid, entry, mp, x, y, z, o in story.WORLD_SPAWNS:
        assert lo <= guid <= hi, f"story spawn {guid} outside {lo}..{hi}"
        assert guid in {g for g, _ in story.WORLD}, f"story spawn {guid} has no WORLD condition"
        rows.append(f"({guid}, {entry}, {mp}, 1, 1, 0, {x}, {y}, {z}, {o}, 300, 0, 0, 0)")
    insert("creature", ["guid", "id", "map", "spawnMask", "phaseMask", "equipment_id", "position_x", "position_y", "position_z",
                        "orientation", "spawntimesecs", "wander_distance", "currentwaypoint", "MovementType"], rows)
    return "\n".join(out) + "\n"


def check_dialogue(dialogue):
    """every story effect on a line and every story condition on an option parses"""
    for nid, node in dialogue.items():
        extra = node[2] if len(node) > 2 else {}
        if extra.get("story"):
            check_effects(extra["story"], f"node {nid}")
        for i, opt in enumerate(node[1], 1):
            o = opt[6] if len(opt) > 6 else {}
            for c in filter(None, (x.strip() for x in o.get("need", "").split(","))):
                if c.lstrip("!").split(":")[0] in ("story", "rep", "resolved", "stage", "reached", "count") or c.startswith("lean"):
                    check_cond(c, f"node {nid} option {i}")
                elif c.lstrip("!").startswith("has:"):
                    assert re.match(r"^!?has:\d+(x\d+)?$", c), f"node {nid} option {i}: bad '{c}'"
