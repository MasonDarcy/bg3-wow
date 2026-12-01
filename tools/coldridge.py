"""Coldridge Valley content: custom NPCs, their stat blocks, conversations and the zone's encounters.

tools/make_world_sql.py turns this into SQL. Nine encounters worth 300 XP in total: clearing the valley is level 2,
and level 2 is what Mountaineer Thalos wants before he lets anyone through Coldridge Pass.
"""

CUSTOM_GUID = 9000000
CAMERA_ENTRY = 9100099        # invisible far-sight marker for the cinematic dialogue camera

from dialogue_defs import *  # noqa: E402,F401,F403  (FIGHT, PEACE, END, emotes)
import dialogue_claim  # noqa: E402
import dialogue_frostmane  # noqa: E402
import dialogue_tinker  # noqa: E402
import dialogue_wilds  # noqa: E402

# custom NPCs: entry -> (cloned from, name, subname, display ids, (main hand, off hand, ranged))
# Talkers spawn friendly (faction 35) with a talk cursor; a fight turns them hostile for its duration.
NPCS = {
    9100001: (713, "Grumbold Coppervein", "Prospector", [1355], (2182, 0, 0)),
    9100002: (853, "Coppervein Digger", None, [1598, 1608], (2023, 0, 2552)),
    9100003: (6782, "Fizzik Sparkwrench", "Tinker", [9211], (2715, 0, 0)),
    9100004: (8416, "Nim", "Apprentice", [7852], (2715, 0, 0)),
    9100005: (658, "Brakk Ironsides", "Hired Muscle", [1362], (2182, 0, 0)),
}
from story import STORY_NPCS  # noqa: E402  (the story's own people, tools/story.py)
NPCS.update(STORY_NPCS)

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    705: ("Ragged Young Wolf - wolf pup", 12, 6, 12, 10, 14, 11, 3, 12, 6, "Bite", 3, "1d4+1", "Piercing", "", 0, "", "Piercing", 0, 25, ""),
    707: ("Rockjaw Trogg - brute", 12, 9, 9, 13, 10, 12, 6, 8, 6, "Club", 3, "1d6+1", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 50, ""),
    724: ("Burly Rockjaw Trogg - rock thrower", 13, 13, 7.5, 15, 8, 14, 6, 8, 6, "Club", 4, "1d6+2", "Bludgeoning",
          "Thrown Rock", 3, "1d4+2", "Bludgeoning", 18, 100, ""),
    706: ("Frostmane Troll Whelp - skirmisher", 12, 8, 9, 12, 12, 12, 7, 10, 7, "Spear", 3, "1d6+1", "Piercing",
          "Thrown Spear", 3, "1d6", "Piercing", 12, 50, ""),
    808: ("Grik'nir the Cold - boss", 13, 22, 9, 14, 12, 14, 10, 12, 10, "Icy Claws", 4, "1d8+2", "Cold",
          "Frost Bolt", 4, "1d8", "Cold", 18, 200, "Cold"),
    708: ("Small Crag Boar - beast", 11, 9, 12, 13, 11, 12, 2, 9, 5, "Tusk", 3, "1d6+1", "Slashing", "", 0, "", "Piercing", 0, 25, ""),
    704: ("Ragged Timber Wolf - pack alpha", 13, 13, 12, 13, 15, 12, 3, 12, 6, "Bite", 4, "1d6+2", "Piercing",
          "", 0, "", "Piercing", 0, 50, ""),
    946: ("Frostmane Novice - caster", 11, 9, 9, 9, 12, 11, 12, 13, 8, "Dagger", 2, "1d4", "Piercing",
          "Frostbolt", 4, "1d8", "Cold", 18, 50, "Cold"),
    9100001: ("Grumbold Coppervein - dwarf prospector", 15, 18, 7.5, 15, 10, 15, 10, 11, 9, "Pick", 4, "1d8+2", "Piercing",
              "Thrown Hammer", 4, "1d4+2", "Bludgeoning", 9, 50, "Poison"),
    9100002: ("Coppervein Digger - dwarf gunner", 13, 11, 7.5, 13, 12, 14, 9, 10, 8, "Mattock", 3, "1d6+1", "Bludgeoning",
              "Blunderbuss", 3, "1d8", "Piercing", 15, 25, "Poison"),
    9100003: ("Fizzik Sparkwrench - gnome tinker", 12, 12, 7.5, 8, 14, 12, 15, 10, 11, "Wrench", 2, "1d4+1", "Bludgeoning",
              "Spark Bolt", 4, "1d8", "Lightning", 18, 50, ""),
    9100004: ("Nim - gnome apprentice", 11, 7, 7.5, 8, 13, 10, 13, 9, 10, "Wrench", 2, "1d4", "Bludgeoning",
              "Fizzling Bolt", 3, "1d6", "Lightning", 15, 25, ""),
    9100005: ("Brakk Ironsides - dwarf bruiser", 14, 13, 7.5, 16, 10, 14, 8, 10, 8, "Warhammer", 4, "1d8+2", "Bludgeoning",
              "", 0, "", "Bludgeoning", 0, 25, "Poison"),
}

# zones: (id, name, min level, AreaTable ids, gate text, clear text)
ZONES = [
    (1, "Coldridge Valley", 1, "132,77,800", "",
     "Coldridge Valley is safe. Coldridge Pass leads on into Dun Morogh."),
    (2, "Dun Morogh", 2, "1",
     'A notice is nailed at the tunnel mouth: "By order of the Mountaineers - greenhorns past this point do so at '
     'their own risk."', ""),
]

# dialogue: node id -> (text, [(option text, skill, dc, next on success, next on failure, requirement)], direction)
#   next: a node id, END = close the talk (they wait for you), FIGHT = roll initiative, PEACE = resolved (full XP)
#   requirement: "" or a race / class ("Dwarf", "Gnome", "Wizard"): BG3-style special options
#   direction (optional): {"emote": (member, emote)}: that member (encounter spawns, 1 = leader) plays the emote
DIALOGUE = {}
for _m in (dialogue_tinker, dialogue_claim, dialogue_wilds, dialogue_frostmane):
    DIALOGUE.update(_m.DIALOGUE)

# talkers with a patience meter: encounter id -> {"patience": n, "snap": node shown when it runs out}
DIALOGUE_SETTINGS = {8: dialogue_tinker.SETTINGS, **dialogue_claim.SETTINGS, **dialogue_wilds.SETTINGS,
                     **dialogue_frostmane.SETTINGS}

# (encounter id, zone, name, aggro (talk range for talkers), join, xp per player (first clear), dialogue node,
#  line for a character who already resolved it, [(guid, entry, x, y, z, o)])
# Heights are snapped to the ground by the server, so spawn z only has to be close.
ENCOUNTERS = [
    (1, 1, "Hungry Wolves", 12, 30, 20, 0, "", [
        (CUSTOM_GUID + 1, 705, -6287.2, 328.1, 376.7, 2.41),
        (CUSTOM_GUID + 2, 705, -6290.0, 332.0, 377.0, 2.10),
    ]),
    (2, 1, "Rockjaw Ambush", 12, 30, 25, 0, "", [
        (CUSTOM_GUID + 11, 707, -6322.9, 320.9, 378.4, 2.59),
        (CUSTOM_GUID + 12, 724, -6325.5, 315.5, 378.7, 2.71),
    ]),
    (3, 1, "Boar Wallow", 12, 30, 15, 0, "", [
        (CUSTOM_GUID + 31, 708, -6275.4, 412.5, 383.9, 4.71),
        (CUSTOM_GUID + 32, 708, -6276.2, 422.8, 384.8, 4.20),
        (CUSTOM_GUID + 33, 708, -6268.0, 418.0, 384.5, 3.60),
    ]),
    (4, 1, "Timber Wolf Pack", 14, 30, 25, 0, "", [
        (CUSTOM_GUID + 41, 704, -6375.0, 425.0, 376.6, 5.50),
        (CUSTOM_GUID + 42, 705, -6370.0, 431.0, 377.0, 5.20),
        (CUSTOM_GUID + 43, 705, -6381.0, 419.0, 377.0, 5.80),
    ]),
    (5, 1, "Rockjaw Dig Site", 13, 30, 30, 0, "", [
        (CUSTOM_GUID + 51, 724, -6248.4, 513.6, 386.5, 4.71),
        (CUSTOM_GUID + 52, 707, -6237.9, 512.0, 386.2, 4.40),
        (CUSTOM_GUID + 53, 707, -6263.6, 516.6, 386.2, 5.00),
    ]),
    (6, 1, "Frostmane Scouts", 14, 32, 30, 0, "", [
        (CUSTOM_GUID + 61, 946, -6522.2, 422.7, 386.2, 5.80),
        (CUSTOM_GUID + 62, 706, -6511.9, 418.9, 386.5, 5.50),
        (CUSTOM_GUID + 63, 706, -6538.7, 424.2, 385.9, 6.00),
    ]),
    (7, 1, "Claim Jumpers", 10, 30, 30, 701, 'Grumbold grunts without looking up. "Still here? Go on, I\'ve diggin\' to do."', [
        (CUSTOM_GUID + 71, 9100001, -6172.5, 684.0, 388.4, 3.14),   # by his diggers (was inside a tree; tools/check_trees.py)
        (CUSTOM_GUID + 72, 9100002, -6180.3, 688.4, 386.3, 3.60),
        (CUSTOM_GUID + 73, 9100002, -6175.0, 678.0, 387.0, 2.80),
    ]),
    (8, 1, "The Tinker's Grudge", 10, 30, 25, 801, "Fizzik waves you off without looking up from his notes.", [
        (CUSTOM_GUID + 81, 9100003, -6158.2, 512.0, 387.9, 3.14),   # (was under a snowy tree)
        (CUSTOM_GUID + 82, 9100004, -6159.7, 508.5, 387.0, 3.00),   # between Fizzik and Brakk (was in a tree)
        (CUSTOM_GUID + 83, 9100005, -6161.0, 502.0, 388.4, 2.90),
    ]),
    (9, 1, "Grik'nir's Camp", 14, 35, 40, 0, "", [
        (CUSTOM_GUID + 21, 808, -6474.0, 352.0, 377.5, 0.0),
        (CUSTOM_GUID + 22, 706, -6474.8, 345.8, 377.6, 4.54),
        (CUSTOM_GUID + 23, 706, -6472.7, 358.1, 377.5, 3.48),
    ]),
]

# every encounter opens with a scene: (start node, line for characters who already resolved it) from dialogue_*.py
_STARTS = {**dialogue_claim.START, **dialogue_wilds.START, **dialogue_frostmane.START}
ENCOUNTERS = [e[:6] + _STARTS.get(e[0], (e[6], e[7])) + e[8:] for e in ENCOUNTERS]

# ---------------------------------------------------------------------------- Dun Morogh (tools/dunmorogh.py)
import dunmorogh  # noqa: E402

STATS.update(dunmorogh.STATS)
ENCOUNTERS += dunmorogh.ENCOUNTERS
DIALOGUE.update(dunmorogh.DIALOGUE)
import townsfolk  # noqa: E402
assert not set(townsfolk.DIALOGUE) & set(DIALOGUE), "townsfolk node ids clash"
DIALOGUE.update(townsfolk.DIALOGUE)
DIALOGUE_SETTINGS.update(dunmorogh.DIALOGUE_SETTINGS)
ZONES = [z if z[0] != 2 else z[:5] + (dunmorogh.CLEAR_TEXT,) for z in ZONES] + [
    (4, "Ironforge", 99, "1537",
     'The Gates of Ironforge are shut and barred. A guard calls down from the wall: "City\'s sealed, by order of the '
     'King. Nobody in or out till the trouble in the valleys is settled."', ""),
    (3, "Loch Modan", 3, "38",
     'A mountaineer at the North Gate pass shakes his head as you go by: "Loch Modan? You\'re green for it, friend. '
     'Don\'t say nobody warned you."', ""),
]

# ---------------------------------------------------------------------------- Loch Modan (tools/lochmodan.py)
import lochmodan  # noqa: E402

STATS.update(lochmodan.STATS)
VENOM = dict(lochmodan.VENOM)
assert set(VENOM) <= set(STATS), "venom for a creature without a stat block"
ENCOUNTERS += lochmodan.ENCOUNTERS
assert not set(lochmodan.DIALOGUE) & set(DIALOGUE), "Loch Modan node ids clash"
DIALOGUE.update(lochmodan.DIALOGUE)
DIALOGUE_SETTINGS.update(lochmodan.DIALOGUE_SETTINGS)
ZONES = [z if z[0] != 3 else z[:5] + (lochmodan.CLEAR_TEXT,) for z in ZONES] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in lochmodan.CLOSED]

# ---------------------------------------------------------------------------- the Wetlands (tools/wetlands.py)
import wetlands  # noqa: E402

assert not set(wetlands.STATS) & set(STATS), "the Wetlands re-define a stat block another zone uses"
STATS.update(wetlands.STATS)
VENOM.update(wetlands.VENOM)
assert set(VENOM) <= set(STATS), "venom for a creature without a stat block"
ENCOUNTERS += wetlands.ENCOUNTERS
assert not set(wetlands.DIALOGUE) & set(DIALOGUE), "Wetlands node ids clash"
DIALOGUE.update(wetlands.DIALOGUE)
DIALOGUE_SETTINGS.update(wetlands.DIALOGUE_SETTINGS)
ZONES = ZONES + [wetlands.ZONE + (wetlands.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in wetlands.CLOSED]

# ---------------------------------------------------------------------------- the Badlands (tools/badlands.py)
import badlands  # noqa: E402

assert not set(badlands.STATS) & set(STATS), "the Badlands re-define a stat block another zone uses"
STATS.update(badlands.STATS)
VENOM.update(badlands.VENOM)
ENCOUNTERS += badlands.ENCOUNTERS
assert not set(badlands.DIALOGUE) & set(DIALOGUE), "Badlands node ids clash"
DIALOGUE.update(badlands.DIALOGUE)
DIALOGUE_SETTINGS.update(badlands.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != badlands.ZONE[0]] + [badlands.ZONE + (badlands.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in badlands.CLOSED]

# ---------------------------------------------------------------------------- the Searing Gorge (tools/searinggorge.py)
import searinggorge  # noqa: E402

assert not set(searinggorge.STATS) & set(STATS), "the Searing Gorge re-defines a stat block another zone uses"
STATS.update(searinggorge.STATS)
VENOM.update(searinggorge.VENOM)
ENCOUNTERS += searinggorge.ENCOUNTERS
assert not set(searinggorge.DIALOGUE) & set(DIALOGUE), "Searing Gorge node ids clash"
DIALOGUE.update(searinggorge.DIALOGUE)
DIALOGUE_SETTINGS.update(searinggorge.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != searinggorge.ZONE[0]] + [searinggorge.ZONE + (searinggorge.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in searinggorge.CLOSED]

# ---------------------------------------------------------------------------- Ironforge (tools/ironforge.py)
import ironforge  # noqa: E402

assert not set(ironforge.STATS) & set(STATS), "Ironforge re-defines a stat block another zone uses"
STATS.update(ironforge.STATS)
VENOM.update(ironforge.VENOM)
ENCOUNTERS += ironforge.ENCOUNTERS
assert not set(ironforge.DIALOGUE) & set(DIALOGUE), "Ironforge node ids clash"
DIALOGUE.update(ironforge.DIALOGUE)
DIALOGUE_SETTINGS.update(ironforge.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != ironforge.ZONE[0]] + [ironforge.ZONE + (ironforge.CLEAR_TEXT,)]

# ---------------------------------------------------------------------------- Stormwind City (tools/stormwind.py)
import stormwind  # noqa: E402

assert not set(stormwind.STATS) & set(STATS), "Stormwind re-defines a stat block another zone uses"
STATS.update(stormwind.STATS)
VENOM.update(stormwind.VENOM)
ENCOUNTERS += stormwind.ENCOUNTERS
assert not set(stormwind.DIALOGUE) & set(DIALOGUE), "Stormwind node ids clash"
DIALOGUE.update(stormwind.DIALOGUE)
DIALOGUE_SETTINGS.update(stormwind.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != stormwind.ZONE[0]] + [stormwind.ZONE + (stormwind.CLEAR_TEXT,)]

# ---------------------------------------------------------------------------- Elwynn Forest (tools/elwynn.py)
import elwynn  # noqa: E402

assert not set(elwynn.STATS) & set(STATS), "Elwynn re-defines a stat block another zone uses"
STATS.update(elwynn.STATS)
VENOM.update(elwynn.VENOM)
ENCOUNTERS += elwynn.ENCOUNTERS
assert not set(elwynn.DIALOGUE) & set(DIALOGUE), "Elwynn node ids clash"
DIALOGUE.update(elwynn.DIALOGUE)
DIALOGUE_SETTINGS.update(elwynn.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != elwynn.ZONE[0]] + [elwynn.ZONE + (elwynn.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in elwynn.CLOSED]

# ---------------------------------------------------------------------------- Arathi Highlands (tools/arathi.py)
import arathi  # noqa: E402

assert not set(arathi.STATS) & set(STATS), "Arathi re-defines a stat block another zone uses"
STATS.update(arathi.STATS)
VENOM.update(arathi.VENOM)
assert set(VENOM) <= set(STATS), "venom for a creature without a stat block"
ENCOUNTERS += arathi.ENCOUNTERS
assert not set(arathi.DIALOGUE) & set(DIALOGUE), "Arathi node ids clash"
DIALOGUE.update(arathi.DIALOGUE)
DIALOGUE_SETTINGS.update(arathi.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != arathi.ZONE[0]] + [arathi.ZONE + (arathi.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in arathi.CLOSED]

# ---------------------------------------------------------------------------- the Undercity (tools/undercity.py; endgame)
import undercity  # noqa: E402
import endgame  # noqa: E402

assert not set(undercity.STATS) & set(STATS), "the Undercity re-defines a stat block another zone uses"
STATS.update(undercity.STATS)
VENOM.update(undercity.VENOM)
ENCOUNTERS += undercity.ENCOUNTERS
assert not set(undercity.DIALOGUE) & set(DIALOGUE), "Undercity node ids clash"
DIALOGUE.update(undercity.DIALOGUE)
DIALOGUE_SETTINGS.update(undercity.DIALOGUE_SETTINGS)
ZONES = [z for z in ZONES if z[0] != undercity.ZONE[0]] + [undercity.ZONE + (undercity.CLEAR_TEXT,)] + [
    (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in undercity.CLOSED + endgame.CLOSED_CAPITALS]

# ---------------------------------------------------------------------------- Thunder Bluff and Orgrimmar (endgame, Kalimdor)
import thunderbluff  # noqa: E402
import orgrimmar  # noqa: E402

for _cap in (thunderbluff, orgrimmar):
    assert not set(_cap.STATS) & set(STATS), f"{_cap.ZONE[1]} re-defines a stat block another zone uses"
    STATS.update(_cap.STATS)
    VENOM.update(_cap.VENOM)
    ENCOUNTERS += _cap.ENCOUNTERS
    assert not set(_cap.DIALOGUE) & set(DIALOGUE), f"{_cap.ZONE[1]} node ids clash"
    DIALOGUE.update(_cap.DIALOGUE)
    DIALOGUE_SETTINGS.update(_cap.DIALOGUE_SETTINGS)
    ZONES = [z for z in ZONES if z[0] != _cap.ZONE[0]] + [_cap.ZONE + (_cap.CLEAR_TEXT,)] + [
        (zid, name, lvl, areas, gate, "") for zid, name, lvl, areas, gate in _cap.CLOSED]

# the scenes' tells (tools/tells_<zone>.py, SPOILERS): what a passive look shows as a talk opens, and how the options
# answer to it - laid over every zone's dialogue once it's all folded together
import tells_coldridge  # noqa: E402
import tells_lochmodan  # noqa: E402
import tells_ironforge  # noqa: E402
import tells_wetlands  # noqa: E402
import tells_badlands  # noqa: E402
import tells_arathi  # noqa: E402
import tells_searinggorge  # noqa: E402
import tells_stormwind  # noqa: E402
import tells_elwynn  # noqa: E402
import tells_capitals  # noqa: E402
for _tells in (tells_coldridge, tells_lochmodan, tells_ironforge, tells_wetlands, tells_badlands, tells_arathi,
               tells_searinggorge, tells_stormwind, tells_elwynn, tells_capitals):
    _tells.apply(DIALOGUE, DIALOGUE_SETTINGS)

# the map each zone's encounters stand on (zone id -> map; 0, Eastern Kingdoms, if it isn't listed)
ZONE_MAPS = {thunderbluff.ZONE[0]: thunderbluff.MAP, orgrimmar.ZONE[0]: orgrimmar.MAP}
assert set(VENOM) <= set(STATS), "venom for a creature without a stat block"
assert len({z[0] for z in ZONES}) == len(ZONES), "a zone id is used twice"

# underlings: a lone creature that fights a party brings these (one a player beyond the first, three at most) instead of
# taking legendary actions. encounter id -> creature entry (it needs a stat block in some zone's STATS)
MINIONS = {}
for _zone in (dunmorogh, lochmodan, wetlands, badlands, searinggorge, ironforge, stormwind, elwynn, arathi, undercity,
              thunderbluff, orgrimmar):
    for _eid, _entry in getattr(_zone, "MINIONS", {}).items():
        assert _eid not in MINIONS, f"encounter {_eid} has underlings twice"
        MINIONS[_eid] = _entry
# endgame bosses: legendary actions a round whatever the party. encounter id -> count
LEGENDARY = {}
for _zone in (undercity, thunderbluff, orgrimmar):
    LEGENDARY.update(getattr(_zone, "LEGENDARY", {}))

# physical gates: a portcullis across the way into a zone that isn't built yet (level 99) - it stands in phase
# 1 << zone id, and the engine adds that phase to everyone below the zone's level (DndProgress.cpp UpdateGate).
# Built zones have no gate: the borders are open, and a character below a zone's level is only warned.
# Placed with `.dnd gateprobe` (the walking route, where it narrows, where the roof starts). Coldridge Pass (area 800)
# counts as Coldridge, so the old zone-line check only fires behind the gate. (zone, map, x, y, z, orientation, scale)
GATES = [
    # (from `.dnd gatefit`: square across the way, centred between the walls, scaled to the opening; the model is
    #  6.94 m wide and 9.39 m tall at scale 1)
    # (open borders: the Coldridge Pass gate (2, 0, -6224.2, 121.4, 431.7, 1.19, 0.72), the Dun Algaz one
    #  (5, 0, -4652.0, -2697.9, 319.3, 1.60, 1.20) and the Gates of Ironforge (4, 0, -5001.0, -858.6, 496.8, 0.72, 1.9)
    #  came out when their zones were built)
]
