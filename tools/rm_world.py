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
     "Kolkar, crocolisks and the Warchief's tithe-men work the Gold Road. It is no place for a quillboar who is not "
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
assert len(PROPS) < 300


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
-- the story's Winter Veil props
DELETE FROM `gameobject` WHERE `guid` BETWEEN {PROP_BASE + 1} AND {PROP_BASE + 299};
INSERT INTO `gameobject` (`guid`, `id`, `map`, `spawnMask`, `phaseMask`, `position_x`, `position_y`, `position_z`,
  `orientation`, `rotation0`, `rotation1`, `rotation2`, `rotation3`, `spawntimesecs`, `animprogress`, `state`) VALUES
{props};"""
