"""SPOILERS. Razorman Christmas's folded tables: what tools/coldridge.py is to the main campaign. With --campaign razorman
this module stands in under the name `coldridge` (tools/campaign.py), so every generator and check reads the five acts
(tools/rm_act1.py .. rm_act5.py) through the same tables.

The campaign runs north up the Barrens from the Razorfen to Orgrimmar, one zone a level, 1 to 8:
  40 Razorfen Downs (1)   41 the Thorn Road (2)   42 Camp Taurajo (3)   43 the Gold Road (4)   44 the Crossroads (5)
  45 Razor Hill (6)       46 Orgrimmar (7)        - and level 8 when the Warchief's business is done.
All on Kalimdor (map 1). Act I is zone 40 and the Thorn Road (41); Act II, Camp Taurajo (42); Act III the Gold Road and
the Crossroads (43, 44); Act IV Razor Hill (45); Act V Orgrimmar (46).
"""
from dialogue_defs import *  # noqa: F401,F403  (FIGHT, PEACE, END, emotes - as coldridge offers them)
import rm_act1
import rm_act2
import rm_act3
import rm_act4
import rm_act5
from rm_defs import G, HORDE_PAIRS, MAP

CUSTOM_GUID = G
CAMERA_ENTRY = 9100099        # invisible far-sight marker for the cinematic dialogue camera (as the main campaign's)

ACTS = (rm_act1, rm_act2, rm_act3, rm_act4, rm_act5)

NPCS, STATS, VENOM, DIALOGUE, DIALOGUE_SETTINGS = {}, {}, {}, {}, {}
ENCOUNTERS = []
for _act in ACTS:
    assert not set(_act.NPCS) & set(NPCS), f"{_act.__name__}: an NPC entry is used twice"
    NPCS.update(_act.NPCS)
    for _e, _s in _act.STATS.items():
        assert _e not in STATS or STATS[_e] == _s, f"{_act.__name__}: stat block {_e} defined twice, differently"
        STATS[_e] = _s
    assert not set(_act.DIALOGUE) & set(DIALOGUE), f"{_act.__name__}: dialogue node ids clash"
    DIALOGUE.update(_act.DIALOGUE)
    DIALOGUE_SETTINGS.update(_act.SETTINGS)
    # an encounter's opening and its after-line (START) - tuples written with (0, "") until here
    ENCOUNTERS += [e[:6] + _act.START.get(e[0], (e[0] * 100 + 1 if e[0] * 100 + 1 in _act.DIALOGUE else 0, ""))
                   + e[8:] for e in _act.ENCOUNTERS]
from story import STORY_NPCS  # noqa: E402  (the story's own people, tools/rm_story.py)
NPCS.update(STORY_NPCS)
# the townsfolk's talk, the contacts' and their quest talk (tools/townsfolk.py with tools/rm_townsfolk.py,
# rm_villagers.py and rm_quests_*.py): the same tables as the encounters' talk
import townsfolk  # noqa: E402
assert not set(townsfolk.DIALOGUE) & set(DIALOGUE), "townsfolk node ids clash"
DIALOGUE.update(townsfolk.DIALOGUE)

# the scenes' tells: laid over the dialogue once it's all folded together
for _act in ACTS:
    _act.tells(DIALOGUE, DIALOGUE_SETTINGS)

# zones: (id, name, min level, AreaTable ids, gate text, clear text). The Barrens' own id (17) stands for every corner
# of it no other zone names; Durotar's (14) the same
ZONES = [
    (40, "Razorfen Downs", 1, "1316", "",
     "The Downs are quiet. The Thorn Road leads north out of the brambles toward Camp Taurajo."),
    (41, "The Thorn Road", 2, "1156,1157,1701,1698,1697,1702,390,359,1717,2157",
     "The brambles give way to the open Barrens. A Razorfen elder's warning comes back to you: nobody fresh out of "
     "the Downs walks this road alone.",
     "The Thorn Road is clear. Camp Taurajo's palisade rises on the plain to the north."),
    (42, "Camp Taurajo", 3, "378",
     "Tauren braves walk the palisade, and the gate is shut against quillboar. You are not ready for Camp Taurajo "
     "yet.", "Camp Taurajo is behind you. The Gold Road runs north toward the Crossroads."),
    (43, "The Gold Road", 4, "458,387,388,386,1700,1699,1704,379,384,2138",
     "Koldkar, crocolisks and the Warchief's tithe-men work the Gold Road. It is no place for a quillboar who is not "
     "ready for it.", "The Gold Road is safe to walk. The Crossroads' towers are close now."),
    (44, "The Crossroads", 5, "380,17,382,381,383,1703,1599,815,391,392,385",
     "The heart of the Barrens: Kor'kron on every road, harpies in the hills. You are not ready for the Crossroads "
     "yet.", "The Crossroads are singing. East, past the Southfury, lies Durotar."),
    (45, "Razor Hill", 6, "14",
     "The red land of Durotar, a stone's throw from the Warchief's city. You are not ready to come this close yet.",
     "Everything is ready. Orgrimmar's gate is waiting."),
    (46, "Orgrimmar", 7, "1637",
     "The great gate of Orgrimmar. Nobody walks into the Warchief's city on Winter Veil night unready.",
     "The bells of Orgrimmar are ringing. Whatever happens now, Thornfeast is coming home to the Downs."),
]
# the borders: every way out of the story's lands, on foot or by zeppelin, closed (level 99, as the main campaign's
# unbuilt zones) - the heroes are turned back the way they came
_BACK = " Thornfeast is the other way."
CLOSED = [
    (47, "Thousand Needles", 99, "400", "The ground drops away into the Needles, and the wind smells of nothing at all "
     "like a tree." + _BACK),
    (48, "Dustwallow Marsh", 99, "15", "The road turns to mud and the mud to marsh, and every track in it leads away "
     "from the north." + _BACK),
    (49, "Mulgore", 99, "215", "The grass of Mulgore rolls away west, quiet and empty of anything stolen." + _BACK),
    (50, "Thunder Bluff", 99, "1638", "The bluffs are a long way from the tree, and the tauren up there have their own "
     "winter to keep." + _BACK),
    (51, "Stonetalon Mountains", 99, "406", "The mountains climb into the clouds. Nothing on that road was ever "
     "carried by a Kor'kron wagon." + _BACK),
    (52, "Ashenvale", 99, "331", "The trees of Ashenvale crowd close and dark, and none of them is the Thornheart."
     + _BACK),
    (53, "Azshara", 99, "16", "Ruins and ghosts and the sea. Nobody here has seen a Winter Veil tree in ten thousand "
     "years." + _BACK),
    (54, "Tirisfal Glades", 99, "85", "The zeppelin's master takes one look at a quillboar with a mission and turns "
     "the airship round." + _BACK),
    (55, "The Undercity", 99, "1497", "The Forsaken don't keep Winter Veil, and they have nothing of yours." + _BACK),
    (56, "Stranglethorn Vale", 99, "33", "The jungle is hot and loud and a whole sea from home. The zeppelin goes back "
     "the way it came, and you with it." + _BACK),
]
ZONES += [(zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in CLOSED]
# ...but not the Shimmering Flats, out past the closed Needles: the self-test jig's ground (DndTest.cpp), unreachable on
# foot from the campaign's lands. Its own area outranks the Needles' zone (DndProgress.cpp ZoneFor), and with no
# encounters and level 1 it is as if no zone were there
ZONES.append((57, "The Shimmering Flats", 1, "439,479,2238,2239,2240,3038,3039", "", ""))   # the flats and their sites
for _z in ZONES:
    assert len(_z[4]) <= 255 and len(_z[5]) <= 255, f"zone {_z[0]}: gate and clear texts are at most 255 characters"
LEVELS = {40: 1, 41: 2, 42: 3, 43: 4, 44: 5, 45: 6, 46: 7}
ZONE_MAPS = {z: MAP for z in LEVELS}        # (the encounters' zones: all on Kalimdor; the closed borders have none)
GATES = []

MINIONS = {}
LEGENDARY = {}
for _act in ACTS:
    MINIONS.update(getattr(_act, "MINIONS", {}))
    LEGENDARY.update(getattr(_act, "LEGENDARY", {}))
assert set(VENOM) <= set(STATS)
assert len({z[0] for z in ZONES}) == len(ZONES), "a zone id is used twice"

# where a new character starts: the Razorfen camp below the Downs (map, zone, x, y, z, orientation)
START = (MAP, 17, -4590.0, -2280.0, 90.2, 2.2)

# ---------------------------------------------------------------------------- the world around the story
TAURAJO_BOX = (-2520, -2200, -2100, -1850)      # the camp itself: its stock garrison makes way for the Act II cast
CITY_BOX = (1350, 2100, -4900, -4050)            # Orgrimmar inside its walls (as tools/orgrimmar.py)
TAURAJO_KEEP = [6491]                            # the spirit healer
PRUNE = [3432, 3139]                             # stock Mankrik and Gar'Thok: the story has its own
WINTER_VEIL_EVENT = 2
HOLLY_PRESERVER = 180715                         # a quest object, not a decoration: it goes rather than staying up

PROP_BASE = 9005000
# Winter Veil things the story puts in the world (gameobject entry, x, y, z, orientation): the presents dropped on the
# sledgers' trail, the Taurajo stockade's confiscations, the Crossroads cart, Smokywood's wagon, the Drag stall, the
# quillboar's tree in its courtyard and the Warchief's heap of presents in the hold
PROPS = [
    (178428, -4751.5, -2289.0, 82.9, 0.4), (178430, -4744.0, -2291.5, 83.0, 1.9), (178432, -4752.8, -2281.0, 83.2, 3.1),
    (180798, -2322.0, -2008.0, 95.8, 0.6), (178429, -2314.5, -2008.5, 95.8, 2.2), (178431, -2320.5, -1999.0, 95.8, 4.0),
    (178433, -460.0, -2483.5, 93.8, 1.0), (178428, -452.5, -2483.0, 93.8, 2.6),
    (178746, 446.5, -4850.0, 27.9, 2.6), (178430, 438.5, -4850.5, 27.9, 0.8), (178432, 440.0, -4841.5, 27.9, 5.1),
    (178429, 1776.5, -4277.0, 7.9, 1.6), (178433, 1770.0, -4276.5, 7.9, 4.4),
    (178426, 1930.0, -4243.5, 42.1, 1.6),
    (180798, 1914.5, -4129.0, 43.6, 0.4), (180798, 1925.0, -4129.0, 43.6, 2.8), (178431, 1919.8, -4131.0, 43.6, 1.6),
]
assert len(PROPS) < 200

# stock creatures the campaign calls something else (playtest 2026-12-05: the Lushwater oasis is the Koldkar's hot spring)
RENAMES = {3461: "Hot Spring Snapjaw"}
# critters that don't belong in the snow, swapped in turn for Winterspring's (playtest 2026-12-05: Durotar's adders):
# (box x1, x2, y1, y2, stock entries) -> Winterspring's Rabbit, Squirrel and Deer, by spawn guid
DUROTAR_BOX = (-1100, 1400, -5600, -3950)
WINTER_CRITTERS = (721, 1412, 883)
CRITTER_SWAPS = [(DUROTAR_BOX, (3300,))]

# the Razorfen's camps on the road (tools/rm_endgame.py INNS: an innkeeper at each): a fire pit in front of the innkeeper and
# a lean-to behind, stock models (tools/props.py displays, in the client patch). Templates of their own
# (CAMP_TEMPLATES, after the scenery's); spawned after the story's props, in PROP_BASE's range (key, x, y, z, o)
CAMP_TEMPLATES = {"fire": (12100, "Camp Fire", 1.3), "leanto": (12074, "", 1.0)}      # key -> (display, name, size)
CAMP_ENTRY = 9106100
CAMPS = [
    ("fire", -4626.0, -2269.0, 83.9, 0.0), ("leanto", -4631.7, -2270.0, 83.9, 0.17),          # the Downs
    ("fire", -2626.5, -1926.9, 97.8, 0.0), ("leanto", -2630.6, -1931.0, 98.0, 0.79),          # by Camp Taurajo
    ("fire", 89.9, -4559.3, 54.6, 0.0), ("leanto", 84.8, -4562.2, 54.7, 0.52),                # by Razor Hill
]
assert len(CAMPS) < 100


# ---------------------------------------------------------------------------- the snow scenery (not story: decoration)
# tools/make_scenery.py picks the spots (tools/rm_scenery.json); each is a template key and a size, spawned here as
# guid SCENERY_GUID + n. Stock models with snow on them, as unselectable, nameless decorations of our own (the client
# draws any display its GameObjectDisplayInfo has: no client change). A spawn has no scale of its own in this core, so
# each model comes in three sizes and a spot takes the nearest.
SCENERY_GUID = 9006000
SCENERY_ENTRY = 9106000
SCENERY_TEMPLATES = {                       # key: (display, (small, medium, large) template sizes)
    "snowpile": (9037, (0.25, 0.35, 0.5)),      # Borean Tundra snow pile (models with collision: solid at any size)
    # (the mound and the bush have no collision in their models: kept small enough to wade through - a drift under a
    # metre high, a bush 3-5 m across. Winterspring's frost rock is left out: its model is 170 m across with no
    # collision, a cliff you walk into at any size that still looks like a rock)
    "mound": (5333, (0.8, 1.1, 1.4)),           # Winter Veil snow mound
    "snowbush": (7702, (0.25, 0.35, 0.45)),     # Howling Fjord snowy bush
    "snowpine": (5316, (0.8, 1.0, 1.2)),        # the white Christmas pine
    # the Feast of Winter Veil's own (new keys go at the end: a key's place in this list is its template entry)
    "xmastree": (5252, (0.6, 0.8, 1.0)),        # the Horde's great Winter Veil tree
    "xmastree_m": (5371, (0.8, 1.0, 1.2)),      # the Horde's smaller one
    "gift1": (5254, (0.8, 1.1, 1.5)),           # the wrapped presents, six papers
    "gift2": (5255, (0.8, 1.1, 1.5)),
    "gift3": (5256, (0.8, 1.1, 1.5)),
    "gift4": (5257, (0.8, 1.1, 1.5)),
    "gift5": (5258, (0.8, 1.1, 1.5)),
    "gift6": (5259, (0.8, 1.1, 1.5)),
    "lantern": (6540, (0.8, 1.0, 1.2)),         # a standing Horde lantern: light on the road at night
}
GO_FLAG_NOT_SELECTABLE = 0x10


def _scenery_entry(key, scale):
    k = list(SCENERY_TEMPLATES).index(key)
    size = 0 if scale < 0.85 else 1 if scale < 1.2 else 2
    return SCENERY_ENTRY + 1 + k * 3 + size


def scenery_sql():
    import json
    import math
    from pathlib import Path
    spots_file = Path(__file__).with_name("rm_scenery.json")
    spots = json.loads(spots_file.read_text())["spots"] if spots_file.exists() else []
    assert len(spots) < 1000
    tmpl, addon = [], []
    for k, (key, (display, sizes)) in enumerate(SCENERY_TEMPLATES.items()):
        for i, size in enumerate(sizes):
            entry = SCENERY_ENTRY + 1 + k * 3 + i
            tmpl.append(f"({entry}, 5, {display}, '', {size})")
            addon.append(f"({entry}, 0, {GO_FLAG_NOT_SELECTABLE})")
    sep = ",\n"
    rows = sep.join(f"({SCENERY_GUID + n}, {_scenery_entry(key, scale)}, {MAP}, 1, 1, {x}, {y}, {z}, {o}, 0, 0, "
                       f"{math.sin(o / 2):.5f}, {math.cos(o / 2):.5f}, 0, 100, 1)"
                       for n, (key, x, y, z, o, scale) in enumerate(spots, 1))
    sql = f"""-- the snow scenery (tools/make_scenery.py, tools/rm_scenery.json): decoration on the Barrens, Durotar and Orgrimmar
DELETE FROM `gameobject_template` WHERE `entry` BETWEEN {SCENERY_ENTRY + 1} AND {SCENERY_ENTRY + 99};
DELETE FROM `gameobject_template_addon` WHERE `entry` BETWEEN {SCENERY_ENTRY + 1} AND {SCENERY_ENTRY + 99};
INSERT INTO `gameobject_template` (`entry`, `type`, `displayId`, `name`, `size`) VALUES
{sep.join(tmpl)};
INSERT INTO `gameobject_template_addon` (`entry`, `faction`, `flags`) VALUES
{sep.join(addon)};
DELETE FROM `gameobject` WHERE `guid` BETWEEN {SCENERY_GUID + 1} AND {SCENERY_GUID + 999};"""
    if rows:
        sql += f"""
INSERT INTO `gameobject` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `position_x`, `position_y`, `position_z`,
  `orientation`, `rotation0`, `rotation1`, `rotation2`, `rotation3`, `spawntimesecs`, `animprogress`, `state`) VALUES
{rows};"""
    return sql

def strip_sql(custom_guid):
    """the Razorman world's own clearing (in place of the main campaign's cleared cities): Camp Taurajo's and Orgrimmar's
    stock people, the stock Mankrik and Gar'Thok; Orgrimmar's Winter Veil decorations up for good (the Warchief's
    hoard); the story's props"""
    import math
    tx1, tx2, ty1, ty2 = TAURAJO_BOX
    cx1, cx2, cy1, cy2 = CITY_BOX
    props = ",\n".join(f"({PROP_BASE + i}, {e}, {MAP}, 1, 1, {x}, {y}, {z}, {o}, 0, 0, {math.sin(o / 2):.5f}, "
                       f"{math.cos(o / 2):.5f}, 300, 100, 1)"
                       for i, (e, x, y, z, o) in enumerate(PROPS, 1))
    keys = list(CAMP_TEMPLATES)
    props += "".join(f",\n({PROP_BASE + 200 + i}, {CAMP_ENTRY + 1 + keys.index(k)}, {MAP}, 1, 1, {x}, {y}, {z}, {o}, 0, 0, "
                     f"{math.sin(o / 2):.5f}, {math.cos(o / 2):.5f}, 300, 100, 1)" for i, (k, x, y, z, o) in enumerate(CAMPS, 1))
    camp_tmpl = ",\n".join(f"({CAMP_ENTRY + 1 + i}, 5, {d}, '{n}', {sz})" for i, (d, n, sz) in enumerate(CAMP_TEMPLATES.values()))
    camp_addon = ",\n".join(f"({CAMP_ENTRY + 1 + i}, 0, {GO_FLAG_NOT_SELECTABLE})" for i in range(len(CAMP_TEMPLATES)))
    renames = "\n".join(f"UPDATE `creature_template` SET `name` = '{n}' WHERE `entry` = {e};" for e, n in RENAMES.items())
    w = WINTER_CRITTERS
    renames += "".join(
        f"\nUPDATE `creature` SET `id` = CASE `guid` % {len(w)} "
        + " ".join(f"WHEN {i} THEN {e}" for i, e in enumerate(w[:-1])) + f" ELSE {w[-1]} END, `equipment_id` = 0"
        f"\n WHERE `map` = {MAP} AND `id` IN ({','.join(map(str, ids))}) AND `position_x` BETWEEN {x1} AND {x2}"
        f" AND `position_y` BETWEEN {y1} AND {y2};"
        for (x1, x2, y1, y2), ids in CRITTER_SWAPS)
    _m, _zone, sx, sy, sz, so = START
    pairs = ", ".join(f"({r}, {c})" for r, c in HORDE_PAIRS)
    starts = ",\n".join(f"({r}, {c}, {_m}, {_zone}, {sx}, {sy}, {sz}, {so})" for r, c in HORDE_PAIRS)
    return f"""-- Razorman Christmas: the world around its story (tools/rm_world.py strip_sql)
-- every Horde race can be every class (the heroes are quillboar under the look)
DELETE FROM `playercreateinfo` WHERE (`race`, `class`) IN ({pairs});
INSERT INTO `playercreateinfo` (`race`, `class`, `map`, `zone`, `position_x`, `position_y`, `position_z`, `orientation`) VALUES
{starts};
-- Camp Taurajo's garrison makes way for the Act II cast (the spirit healer stays)
DELETE FROM `creature`
 WHERE `map` = {MAP} AND `guid` < {custom_guid}
   AND `position_x` BETWEEN {tx1} AND {tx2} AND `position_y` BETWEEN {ty1} AND {ty2}
   AND `id` NOT IN ({",".join(map(str, TAURAJO_KEEP))});
-- Orgrimmar, cleared out inside its walls: the city is the finale's
DELETE FROM `creature`
 WHERE `map` = {MAP} AND `guid` < {custom_guid}
   AND `position_x` BETWEEN {cx1} AND {cx2} AND `position_y` BETWEEN {cy1} AND {cy2};
-- the story's own Mankrik and Gar'Thok stand where it puts them
DELETE FROM `creature` WHERE `map` = {MAP} AND `guid` < {custom_guid} AND `id` IN ({",".join(map(str, PRUNE))});
-- Orgrimmar's Winter Veil stays up all year: the Warchief's hoard of the Horde's confiscated decorations
DELETE e FROM `game_event_gameobject` e
  JOIN `gameobject` g ON g.`guid` = e.`guid`
 WHERE e.`eventEntry` = {WINTER_VEIL_EVENT} AND g.`map` = {MAP} AND g.`id` <> {HOLLY_PRESERVER}
   AND g.`position_x` BETWEEN {cx1} AND {cx2} AND g.`position_y` BETWEEN {cy1} AND {cy2};
DELETE FROM `gameobject` WHERE `id` = {HOLLY_PRESERVER};
-- stock creatures renamed for the story (RENAMES), and critters swapped for the snow (CRITTER_SWAPS)
{renames}
-- the Razorfen camps' fires and lean-tos (CAMPS)
DELETE FROM `gameobject_template` WHERE `entry` BETWEEN {CAMP_ENTRY + 1} AND {CAMP_ENTRY + 19};
DELETE FROM `gameobject_template_addon` WHERE `entry` BETWEEN {CAMP_ENTRY + 1} AND {CAMP_ENTRY + 19};
INSERT INTO `gameobject_template` (`entry`, `type`, `displayId`, `name`, `size`) VALUES
{camp_tmpl};
INSERT INTO `gameobject_template_addon` (`entry`, `faction`, `flags`) VALUES
{camp_addon};
-- the story's Winter Veil props, and the camps'
DELETE FROM `gameobject` WHERE `guid` BETWEEN {PROP_BASE + 1} AND {PROP_BASE + 299};
INSERT INTO `gameobject` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `position_x`, `position_y`, `position_z`,
  `orientation`, `rotation0`, `rotation1`, `rotation2`, `rotation3`, `spawntimesecs`, `animprogress`, `state`) VALUES
{props};
""" + scenery_sql()
