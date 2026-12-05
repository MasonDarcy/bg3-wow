"""Suggests places for treats in a box (SPOILERS in what it prints only by implication): flat, dry ground tucked against
something - the foot of a cliff, a boulder, a stand of trees - away from the mod's fights, the stock creatures still
standing (towns), and the paths' fences; the best spot in each cell of a coarse grid, scored.

    python tools/find_spots.py X1 X2 Y1 Y2 [cell=60] [min_gap_to_fights=28] [map=1] [campaign=razorman]   (map=1: Kalimdor)

campaign=razorman keeps clear of Razorman Christmas's fights (read from its generated world SQL) instead of the main
campaign's. Each spot also says which way to face it: toward the most open ground round it (away from the cliff,
boulders and trees it's tucked against).
"""
import re
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terrain  # noqa: E402
from zone_map import sql  # noqa: E402


def main():
    mapid = next((int(a[4:]) for a in sys.argv if a.startswith("map=")), 0)
    args = [a for a in sys.argv if not a.startswith("map=") and not a.startswith("campaign=")]
    x1, x2, y1, y2 = map(float, args[1:5])
    cell = float(args[5]) if len(args) > 5 else 60.0
    gap = float(args[6]) if len(args) > 6 else 28.0
    t = terrain.Terrain(terrain.MAPS[mapid])
    box = f"map={mapid} AND position_x BETWEEN {x1 - 60} AND {x2 + 60} AND position_y BETWEEN {y1 - 60} AND {y2 + 60}"
    if "campaign=razorman" in sys.argv:

        sqldir = Path(__file__).resolve().parent.parent / "azerothcore/modules/mod-dnd/data/campaigns/razorman/sql/db-world"
        fights = []
        for f in sqldir.glob("*.sql"):
            for m in re.finditer(r"\((9\d{6}), \d+, (\d+), \d+, \d+, -?\d+, (-?[\d.]+), (-?[\d.]+),", f.read_text(encoding="utf-8")):
                if int(m[2]) == mapid:
                    fx, fy = float(m[3]), float(m[4])
                    if x1 - 60 <= fx <= x2 + 60 and y1 - 60 <= fy <= y2 + 60:
                        fights.append((fx, fy))
    else:
        fights = [(float(x), float(y)) for x, y in sql(f"SELECT position_x, position_y FROM creature WHERE {box} AND guid >= 9000000")]
    folk = [(float(x), float(y)) for x, y in sql(f"SELECT position_x, position_y FROM creature WHERE {box} AND guid < 9000000")]
    dood = t.doodads((x1 + x2) / 2, (y1 + y2) / 2, max(x2 - x1, y2 - y1))
    rocks = [(d[1], d[2]) for d in dood if any(k in d[0].lower() for k in ("rock", "boulder", "stone", "cliff"))]
    trees = [(d[1], d[2]) for d in dood if "tree" in d[0].lower() or "pine" in d[0].lower()]
    fences = [(d[1], d[2]) for d in dood if any(k in d[0].lower() for k in ("fence", "post", "rail", "road", "sign"))]

    def near(pts, x, y, r):
        return [p for p in pts if abs(p[0] - x) < r and abs(p[1] - y) < r and math.hypot(p[0] - x, p[1] - y) < r]
    best = {}
    step = 4.0
    x = x1
    while x <= x2:
        y = y1
        while y <= y2:
            h = t.height(x, y)
            if h is None:
                y += step
                continue
            sl = t.slope(x, y, 1.5)
            w = t.water(x, y)
            ok = sl is not None and sl < 20 and (w is None or w < h) and not near(fights, x, y, gap) \
                and not near(folk, x, y, 45) and not near(fences, x, y, 12)
            if ok:
                score = 0.0
                # steep ground close by: against a cliff or a bank (sampled on a ring)
                steep = 0
                for k in range(12):
                    a = k * math.pi / 6
                    for r in (4, 7):
                        s2 = t.slope(x + r * math.cos(a), y + r * math.sin(a), 1.5)
                        if s2 and s2 > 38:
                            steep += 1
                score += min(steep, 8) * 1.0
                if steep >= 20:
                    score -= 6                 # walled in all round: a pit
                rk = near(rocks, x, y, 7)
                score += min(len(rk), 3) * 2.0
                if near(rocks, x, y, 1.8):
                    score -= 5                 # inside the boulder
                tr = near(trees, x, y, 9)
                score += min(len(tr), 4) * 1.0
                if near(trees, x, y, 2.2):
                    score -= 4                 # in the trunk
                # the way to face it: toward the open side (away from the steep ground and what it's tucked against)
                vx = vy = 0.0
                for k in range(16):
                    a = k * math.pi / 8
                    s2 = t.slope(x + 6 * math.cos(a), y + 6 * math.sin(a), 1.5) or 0
                    blocked = (s2 > 30) + len(near(rocks, x + 4 * math.cos(a), y + 4 * math.sin(a), 3)) + \
                        len(near(trees, x + 4 * math.cos(a), y + 4 * math.sin(a), 3))
                    w = 1.0 / (1 + blocked)
                    vx += w * math.cos(a)
                    vy += w * math.sin(a)
                face = math.atan2(vy, vx) % (2 * math.pi)
                key = (int((x - x1) // cell), int((y - y1) // cell))
                if score > best.get(key, (0,))[0]:
                    best[key] = (score, x, y, h, sl, steep, len(rk), len(tr), face)
            y += step
        x += step
    for key in sorted(best, key=lambda k: -best[k][0]):
        sc, x, y, h, sl, steep, nr, nt, face = best[key]
        print(f"({x:8.1f}, {y:7.1f}, {face:4.2f})  z {h:6.1f}  score {sc:4.1f}  slope {sl:4.1f}  cliff {steep:2d}  "
              f"rocks {nr} trees {nt}")


if __name__ == "__main__":
    main()
