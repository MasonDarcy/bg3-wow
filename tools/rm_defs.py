"""Razorman Christmas's shared bits for its act files (tools/rm_act*.py, SPOILERS): ids and the small helpers the scenes
use. The dialogue format itself is the main campaign's (tools/dialogue_defs.py).

Ids (one world of its own - the Razorman realm's databases - but kept clear of the main campaign's anyway, so the two
can never be confused in a log):
  encounters      301-399      (dialogue nodes <id>01..<id>99)
  spawns          G + 1..699   (act I 1-99, act II 101-299, act III 301-499, act IV 501-599, act V 601-699)
  custom NPCs     9100001-9100098 (CAMERA_ENTRY 9100099)
  contacts        9102011-9102030 (tools/rm_endgame.py)
  camp innkeepers 9102031-9102040 (tools/rm_endgame.py INNS), spawned 9003071-9003080 (tools/endgame.py)
  story spawns    9004001-9004099 (tools/rm_story.py)
  props           9005001-9005299 (Winter Veil gameobjects: tools/rm_world.py PROPS 9005001-9005199, CAMPS' fires
                  and lean-tos 9005201-9005299, templates 9106101-9106199)
  snow scenery    9006001-9006999 (gameobjects: tools/make_scenery.py), templates 9106001-9106099 (tools/rm_world.py)
  treats          601-699
  cinematics      scene 1 (tools/rm_prologue.py); the cast's body 9103001 and the creature looks 32801-32809 (models
                  3501-3509, in the client patch) are the engine's (tools/cinema.py), the same in both campaigns
"""
from dialogue_defs import TALK  # noqa: F401

G = 9000000
MAP = 1                         # Kalimdor: the whole campaign

N = {"speaker": 0}


def narr(**kw):
    """the narrator's line (scene text), with any extras"""
    d = dict(N)
    d.update(kw)
    return d


def say(**kw):
    """the scene's leader speaks"""
    d = {"speaker": 1}
    d.update(kw)
    return d


# the Horde races' missing race/class pairs (the realm is Horde-only: tools/razorman_realm.py's disabled race mask), so
# a quillboar can be any of the nine classes whatever the race under the look. The server's half is the playercreateinfo
# rows tools/rm_world.py strip_sql writes; the client's, tools/make_patch.py EXTRA_PAIRS (CharBaseInfo)
HORDE_PAIRS = [(2, 2), (2, 5), (2, 8), (2, 11), (5, 2), (5, 3), (5, 7), (5, 11), (6, 2), (6, 4), (6, 5), (6, 8), (6, 9),
               (8, 2), (8, 9), (8, 11), (10, 1), (10, 7), (10, 11)]
