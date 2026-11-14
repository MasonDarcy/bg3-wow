"""Where to hide treats: stock spawn points read from the core's base SQL (azerothcore/data/sql/base/db_world), which
still has everything the world strip deleted from bg3_world.

    python tools/treat_anchors.py X1 X2 Y1 Y2 [map]      list candidate anchors inside a box (map 0 by default)

Anchor kinds, each named so tools/treats_*.py can refer to it ("go:<guid>", "npc:<guid>"):
  go   herb, ore vein and treasure-chest spawns (gameobject type 3) - stripped, so the spot is free
  npc  quest givers standing alone in the wild (nobody friendly within 25 m) - free once treats claim them
  camp monster spawns the strip deleted (the old camps) - the first spawn of each cluster stands for it
  gone where the NPCs of a cleared-out town stood (anchors(..., pruned=...): Ironforge)
Treat positions are copied from the anchor (snapped to the ground by the server), never typed in by hand.
"""
import functools
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "azerothcore" / "data" / "sql" / "base" / "db_world"
ROW = re.compile(r"^\((.*)\),?;?\s*$")


def _split(row):
    """split one VALUES tuple body on top-level commas (strings may contain commas)"""
    out, cur, q = [], [], False
    i = 0
    while i < len(row):
        ch = row[i]
        if q:
            if ch == "\\":
                cur.append(row[i:i + 2])
                i += 2
                continue
            if ch == "'":
                q = False
            cur.append(ch)
        elif ch == "'":
            q = True
            cur.append(ch)
        elif ch == ",":
            out.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
        i += 1
    out.append("".join(cur))
    return [v.strip("'") for v in out]


@functools.lru_cache(maxsize=None)
def table(name):
    """[{column: value}] for a base SQL table"""
    text = (BASE / f"{name}.sql").read_text(encoding="utf-8", errors="replace")
    create = text[text.index(f"CREATE TABLE `{name}`"):]
    cols = re.findall(r"^\s+`(\w+)`", create[:create.index("PRIMARY KEY")], re.M)
    rows = []
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            vals = _split(m.group(1))
            if len(vals) == len(cols):
                rows.append(dict(zip(cols, vals)))
    return rows


@functools.lru_cache(maxsize=None)
def by_entry(name):
    return {int(r["entry"]): r for r in table(name)}


def in_box(r, box, mapid):
    x, y = float(r["position_x"]), float(r["position_y"])
    return int(r["map"]) == mapid and box[0] <= x <= box[1] and box[2] <= y <= box[3]


def anchors(box, mapid=0, town_radius=0, exclude=None, pruned=None):
    """{name: (x, y, z, o, what)}; town_radius > 0 drops anything that close to a friendly NPC (towns, camps),
    exclude = boxes to leave out (e.g. a smaller zone inside this one), pruned = (keep entries, keep guids) for a
    town cleared of most NPCs: adds "gone:<guid>" anchors where the others stood"""
    out = _anchors(box, mapid)
    if exclude:
        out = {k: v for k, v in out.items()
               if not any(b[0] <= v[0] <= b[1] and b[2] <= v[1] <= b[3] for b in exclude)}
    if town_radius:
        friendly = _friendly(box, mapid)
        out = {k: v for k, v in out.items() if not any(math.dist(v[:2], f[:2]) <= town_radius for f in friendly)}
    if pruned:
        out.update(gone(box, mapid, *pruned))
    return out


def gone(box, mapid, keep_entries, keep_guids, clear=8.0):
    """{"gone:<guid>": (x, y, z, o, what)}: where the stock NPCs a cleared-out town loses used to stand (every creature
    in the box except keep_entries / keep_guids), at least `clear` metres from anyone who stays"""
    ct = by_entry("creature_template")
    keep_e, keep_g = set(keep_entries), {str(g) for g in keep_guids}
    rows = [r for r in table("creature") if in_box(r, box, mapid)]
    stay = [(float(r["position_x"]), float(r["position_y"])) for r in rows
            if int(r["id1"]) in keep_e or r["guid"] in keep_g]
    out = {}
    for r in rows:
        if int(r["id1"]) in keep_e or r["guid"] in keep_g:
            continue
        p = (float(r["position_x"]), float(r["position_y"]), float(r["position_z"]), float(r["orientation"]))
        if any(math.dist(p[:2], s) < clear for s in stay):
            continue
        t = ct.get(int(r["id1"]))
        out[f"gone:{r['guid']}"] = p + (f"where {t['name'] if t else '?'} stood",)
    return out


@functools.lru_cache(maxsize=None)
def _friendly(box, mapid):
    ct = by_entry("creature_template")
    out = []
    for r in table("creature"):
        if in_box(r, box, mapid):
            t = ct.get(int(r["id1"]))
            if t and (int(t["npcflag"]) or int(t["faction"]) in (11, 12, 55, 57, 64, 875, 1078)):
                out.append((float(r["position_x"]), float(r["position_y"])))
    return out


@functools.lru_cache(maxsize=None)
def _anchors(box, mapid):
    out = {}
    got = by_entry("gameobject_template")
    for r in table("gameobject"):
        t = got.get(int(r["id"]))
        if t and int(t["type"]) == 3 and in_box(r, box, mapid):
            out[f"go:{r['guid']}"] = (float(r["position_x"]), float(r["position_y"]), float(r["position_z"]),
                                      float(r["orientation"]), t["name"])
    ct = by_entry("creature_template")
    friendly, quest, monsters = [], [], []
    for r in table("creature"):
        if not in_box(r, box, mapid):
            continue
        t = ct.get(int(r["id1"]))
        if not t:
            continue
        p = (float(r["position_x"]), float(r["position_y"]), float(r["position_z"]), float(r["orientation"]))
        if int(t["npcflag"]) & 2:
            quest.append((r, t, p))
        if int(t["npcflag"]) or int(t["faction"]) in (11, 12, 55, 57, 64, 875, 1078):
            friendly.append(p)
        elif int(t["faction"]) not in (31, 35, 188):       # (critters / neutrals stay)
            monsters.append((r, t, p))
    for r, t, p in quest:
        if not any(0 < math.dist(p[:2], f[:2]) <= 25 for f in friendly):
            out[f"npc:{r['guid']}"] = p + (f"{t['name']} (quest giver)",)
    seen = []
    for r, t, p in monsters:
        if any(math.dist(p[:2], s[:2]) < 30 for s in seen):
            continue
        seen.append(p)
        out[f"camp:{r['guid']}"] = p + (f"{t['name']} camp",)
    return out


if __name__ == "__main__":
    x1, x2, y1, y2 = map(float, sys.argv[1:5])
    m = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    for k, (x, y, z, o, what) in sorted(anchors((x1, x2, y1, y2), m).items(), key=lambda kv: kv[1][4]):
        print(f"{k:14s} {x:9.1f} {y:8.1f} {z:7.1f}  {what}")
