"""python tools/check_layout.py

Sanity checks on where things stand (no server needed): encounters apart from each other, from the treats and from
towns (friendly stock NPCs), and each encounter's members close together.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import campaign  # noqa: E402,F401  (--campaign razorman: Razorman Christmas's content)
import coldridge  # noqa: E402
import make_treats_sql  # noqa: E402
import treat_anchors  # noqa: E402

MIN_ENC, MIN_TREAT, MIN_TOWN, MAX_SPREAD = 80, 40, 45, 18

encs = []
for e in coldridge.ENCOUNTERS:
    pts = [(s[2], s[3]) for s in e[-1]]
    c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    spread = max(math.dist(p, c) for p in pts)
    encs.append((e[0], e[2], c, spread, coldridge.ZONE_MAPS.get(e[1], 0)))
treats = []
for box, m, mod, opts in make_treats_sql.ZONES:
    a = treat_anchors.anchors(box, m, **opts)
    treats += [(t["id"], a[t["anchor"]][:2], m) for t in mod.TREATS]
friendly = treat_anchors._friendly((-6800, -4800, -1950, 1050), 0)

bad = 0
for i, (eid, name, c, spread, mp) in enumerate(encs):     # (things on other maps are never close)
    issues = []
    if spread > MAX_SPREAD:
        issues.append(f"members spread {spread:.0f} m")
    for eid2, name2, c2, _, mp2 in encs[i + 1:]:
        if mp2 == mp and math.dist(c, c2) < MIN_ENC:
            issues.append(f"{math.dist(c, c2):.0f} m from {name2}")
    for tid, p, tm in treats:
        if tm == mp and math.dist(c, p) < MIN_TREAT:
            issues.append(f"{math.dist(c, p):.0f} m from treat {tid}")
    town = min((math.dist(c, f) for f in friendly), default=999) if mp == 0 else 999
    if town < MIN_TOWN:
        issues.append(f"{town:.0f} m from a friendly NPC")
    if issues:
        bad += 1
        print(f"{eid:3d} {name}: " + "; ".join(issues))
print("layout ok" if not bad else f"{bad} encounter(s) to look at")
