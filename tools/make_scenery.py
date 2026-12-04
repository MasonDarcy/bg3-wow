"""Razorman Christmas's snow scenery: snow piles, drifts, snowy bushes, rocks and pines on the Barrens, Durotar and
Orgrimmar - the server's half of the snowed-in look (the client's is the ground itself: tools/make_snow_patch.py).
Decoration only, no story in it.

    py tools/make_scenery.py            choose the spots (reads the client's map tiles: a few minutes) -> tools/rm_scenery.json
    py tools/make_scenery.py reject     after `.dnd scenerycheck 9006001 <last>` on the Razorman test realm (the range
                                        this prints: past it are the server's own runtime spawns): drop the spots it failed
                                        and lift the ones it found a street above (logs/dnd_scenery_check.json); the
                                        dropped are remembered, so the next choosing skips them

tools/rm_world.py turns tools/rm_scenery.json into gameobject spawns (guids 9006001-9006999) of the templates below, so
the world SQL never needs the client. Spots are picked from the map tiles (tools/adt.py): on open ground near the towns
and beside the roads - never on a road, a steep slope, a cliff, in a building's footprint, next to a tree or rock the
map already has, or near anyone the story puts in the world (fights and conversations keep their sight lines). What
the tiles can't tell (inside Orgrimmar's walls, under a roof or a bridge, in water) the server's collision data does:
`.dnd scenerycheck`.
"""
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "rm_scenery.json"
CHECK = ROOT / "server-razorman-test" / "logs" / "dnd_scenery_check.json"
MAPNAME = "Kalimdor"
ZONES = {14, 17, 1637}                     # Durotar, the Barrens, Orgrimmar (and their subzones)
SPAWN_BASE = 9006000                       # rm_world.py: guid = SPAWN_BASE + n
MAX_SPOTS = 999

# what goes where: (template key, weight, scale range). Templates: tools/rm_world.py SCENERY_TEMPLATES
# ("gift" is any of the six wrapped presents)
WILD = [("snowpile", 6, (0.7, 1.5)), ("mound", 4, (0.9, 1.4)), ("snowbush", 3, (0.8, 1.3)),
        ("gift", 0.5, (0.7, 1.3))]
TOWN = [("snowpile", 5, (0.6, 1.2)), ("mound", 4, (0.9, 1.3)), ("snowbush", 2, (0.8, 1.2)), ("snowpine", 1, (0.7, 0.9)),
        ("gift", 3, (0.7, 1.3)), ("lantern", 1.5, (0.9, 1.1))]
# a Winter Veil group: a tree with presents heaped round it
GROUP_TREES = [("xmastree", 2, (0.6, 1.0)), ("xmastree_m", 3, (0.8, 1.2)), ("snowpine", 1, (0.8, 1.1))]
GIFTS = [("gift", 1, (0.7, 1.4))]

# the towns: (name, x, y, radius, spots, Winter Veil groups)
TOWNS = [
    ("the Crossroads", -440.0, -2640.0, 130.0, 70, 5),
    ("Camp Taurajo", -2350.0, -1940.0, 110.0, 45, 3),
    ("Razor Hill", 310.0, -4710.0, 120.0, 55, 4),
    ("Orgrimmar", 1650.0, -4380.0, 330.0, 150, 8),
    ("Sen'jin Village", -820.0, -4920.0, 90.0, 25, 2),
]
ROAD_GROUP_CHANCE = 0.07                   # a roadside spot that becomes a Winter Veil group instead
ROAD_LANTERN_CHANCE = 0.12                 # or a lantern
ROAD_SPOTS_PER_CHUNK = 0.55                # beside the roads: the chance a road chunk gets one
WILD_SPOTS_PER_CHUNK = 0.012               # and now and then out on the open plain
SPACING = 7.0                              # between two pieces of scenery
CLEAR_OF_STORY = 22.0                      # from anyone the story places (encounters, contacts, townsfolk)
CLEAR_OF_PEOPLE = 6.0                      # from any other creature
CLEAR_OF_OBJECTS = 4.0                     # from any other gameobject
CLEAR_OF_DOODADS = 3.0                     # from the map's own trees and rocks (times their scale)
WMO_MARGIN = 3.0
HUGE_WMO = 150.0                           # a WMO bigger than this (Orgrimmar itself) is left to the server's check
MAX_SLOPE = 0.45
ROAD_ALPHA = 0.2                           # a road's own texture this strong or more: on the road


def _zone_of():
    from dbc import Dbc
    at = Dbc("AreaTable")
    parent = {rid: at.get(rid, 2) for rid, _ in at.rows()}

    def zone(a):
        for _ in range(5):
            if not parent.get(a):
                break
            a = parent[a]
        return a
    return zone


def _road_alpha(ch, names, x, y):
    """how strongly a road texture shows at a point (0..1)"""
    layers = ch.layers()
    r = min(int((ch.x - x) / (533.33333 / 16) * 64), 63)
    c = min(int((ch.y - y) / (533.33333 / 16) * 64), 63)
    best = 0.0
    for i, (ti, _f, _a, _e) in enumerate(layers):
        if "road" not in names[ti].lower():
            continue
        if i == 0:
            best = 1.0        # the base layer is road; anything over it shows through only where its alpha is
            for j in range(1, len(layers)):
                a = ch.alpha(j)
                if a:
                    best = min(best, 1.0 - a[r][c] / 255.0)
        else:
            a = ch.alpha(i)
            if a:
                best = max(best, a[r][c] / 255.0)
    return best


def choose():
    import adt
    import hostctl
    import mpq
    rng = random.Random(1225)
    zone = _zone_of()
    rejected = set()
    if OUT.exists():
        rejected = {tuple(s) for s in json.loads(OUT.read_text()).get("rejected", [])}

    # who's in the world already (the Razorman test realm's world: the story's spawns and the stock ones it kept)
    db = "bg3_world_razorman_test"
    people = [(float(x), float(y), int(g)) for g, x, y in
              hostctl.sql("SELECT guid, position_x, position_y FROM creature WHERE map = 1", db=db)]
    objects = [(float(x), float(y)) for x, y in
               hostctl.sql(f"SELECT position_x, position_y FROM gameobject WHERE map = 1 AND guid NOT BETWEEN "
                           f"{SPAWN_BASE + 1} AND {SPAWN_BASE + 999}", db=db)]
    story = [(x, y) for x, y, g in people if g > 9000000]
    others = [(x, y) for x, y, g in people if g <= 9000000]

    class Grid:
        """points bucketed by 32 m cells, for the near-anything tests"""
        def __init__(self, pts=()):
            self.cells = {}
            for p in pts:
                self.add(p)

        def add(self, p):
            self.cells.setdefault((int(p[0] // 32), int(p[1] // 32)), []).append(p)

        def near(self, x, y, d):
            cx, cy = int(x // 32), int(y // 32)
            for i in range(cx - 1, cx + 2):
                for j in range(cy - 1, cy + 2):
                    for p in self.cells.get((i, j), ()):
                        if (p[0] - x) ** 2 + (p[1] - y) ** 2 < d * d:
                            return True
            return False

    g_story, g_people, g_objects, g_placed = Grid(story), Grid(others), Grid(objects), Grid()

    chain = mpq.Chain()
    have = set(adt.tiles(chain, MAPNAME))
    tiles = {}

    def tile(tx, ty):
        if (tx, ty) not in tiles:
            tiles[(tx, ty)] = adt.Adt(chain.read(adt.tile_name(MAPNAME, tx, ty)), tx, ty) if (tx, ty) in have else None
        return tiles[(tx, ty)]

    # the tiles the three zones are on
    print("reading the map tiles...", flush=True)
    region = [(tx, ty) for tx in range(32, 44) for ty in range(26, 43) if (tx, ty) in have]
    zone_tiles = []
    for tx, ty in region:
        t = tile(tx, ty)
        if any(zone(ch.area) in ZONES for ch in t.chunks):
            zone_tiles.append(t)
        else:
            tiles[(tx, ty)] = None
    print(f"  {len(zone_tiles)} tiles", flush=True)
    blockers = []          # (x1, y1, x2, y2) building footprints
    doodads = Grid()
    for t in zone_tiles:
        for _path, lo, hi in t.wmos():
            if max(hi[0] - lo[0], hi[1] - lo[1]) < HUGE_WMO:
                blockers.append((lo[0] - WMO_MARGIN, lo[1] - WMO_MARGIN, hi[0] + WMO_MARGIN, hi[1] + WMO_MARGIN))
        for _path, x, y, _z, scale in t.models():
            doodads.add((x, y, scale))

    def doodad_near(x, y):
        cx, cy = int(x // 32), int(y // 32)
        for i in range(cx - 1, cx + 2):
            for j in range(cy - 1, cy + 2):
                for dx, dy, s in doodads.cells.get((i, j), ()):
                    if (dx - x) ** 2 + (dy - y) ** 2 < (CLEAR_OF_DOODADS * max(s, 0.5)) ** 2:
                        return True
        return False

    def spot_ok(x, y, spacing=SPACING):
        t = tile(*adt.tile_of(x, y))
        if not t:
            return None
        ch = t.chunk_at(x, y)
        if not ch or zone(ch.area) not in ZONES or ch.hole(x, y):
            return None
        z = ch.height(x, y)
        if z < 1.5 and zone(ch.area) == 14:          # Durotar's beaches: the tide line
            return None
        if ch.slope(x, y) > MAX_SLOPE:
            return None
        if _road_alpha(ch, t.textures(), x, y) >= ROAD_ALPHA:
            return None
        if any(a <= x <= c and b <= y <= d for a, b, c, d in blockers):
            return None
        if (g_story.near(x, y, CLEAR_OF_STORY) or g_people.near(x, y, CLEAR_OF_PEOPLE)
                or g_objects.near(x, y, CLEAR_OF_OBJECTS) or g_placed.near(x, y, spacing) or doodad_near(x, y)):
            return None
        if (round(x), round(y)) in rejected:
            return None
        return z

    def pick(palette):
        total = sum(w for _k, w, _s in palette)
        r = rng.uniform(0, total)
        for key, w, (lo, hi) in palette:
            r -= w
            if r <= 0:
                if key == "gift":
                    key = f"gift{rng.randint(1, 6)}"
                return key, round(rng.uniform(lo, hi), 2)
        return palette[0][0], 1.0

    spots = []

    def place(x, y, palette, spacing=SPACING):
        z = spot_ok(x, y, spacing)
        if z is None:
            return False
        key, scale = pick(palette)
        spots.append([key, round(x, 1), round(y, 1), round(z - 0.15, 2), round(rng.uniform(0, 2 * math.pi), 2), scale])
        g_placed.add((x, y))
        return True

    def group(x, y):
        """a Winter Veil tree, and two to four presents round it (each spot checked like any other, but close)"""
        if spot_ok(x, y) is None or spot_ok(x, y, SPACING + 4) is None:
            return 0
        place(x, y, GROUP_TREES)
        n = 1
        for k in range(rng.randint(2, 4)):
            for _ in range(6):
                a, d = rng.uniform(0, 2 * math.pi), rng.uniform(2.0, 3.5)
                if place(x + math.cos(a) * d, y + math.sin(a) * d, GIFTS, spacing=1.4):
                    n += 1
                    break
        return n

    # the towns first, then beside the roads, then the odd one out on the plain
    for name, cx, cy, radius, want, groups in TOWNS:
        got = made = tries = 0
        while made < groups and tries < groups * 200:
            tries += 1
            a, d = rng.uniform(0, 2 * math.pi), radius * 0.8 * math.sqrt(rng.random())
            n = group(cx + math.cos(a) * d, cy + math.sin(a) * d)
            made += n > 0
            got += n
        tries = 0
        while got < want and tries < want * 60:
            tries += 1
            a, d = rng.uniform(0, 2 * math.pi), radius * math.sqrt(rng.random())
            got += place(cx + math.cos(a) * d, cy + math.sin(a) * d, TOWN)
        print(f"  {name}: {got} ({made} Winter Veil groups)", flush=True)
    road = wild = road_groups = 0
    # every chunk of the zones, in a shuffled order: if the spots run out, they run out evenly, not in the last tiles
    chunks = [(t, ch) for t in zone_tiles for ch in t.chunks if zone(ch.area) in ZONES]
    rng.shuffle(chunks)
    for t, ch in chunks:
        names = t.textures()
        if len(spots) >= MAX_SPOTS:
            break
        has_road = any("road" in names[ti].lower() for ti, _f, _a, _e in ch.layers())
        chance = ROAD_SPOTS_PER_CHUNK if has_road else WILD_SPOTS_PER_CHUNK
        if rng.random() >= chance:
            continue
        for _ in range(12):
            x = ch.x - rng.uniform(0, 533.33333 / 16)
            y = ch.y - rng.uniform(0, 533.33333 / 16)
            if has_road and rng.random() < ROAD_GROUP_CHANCE:
                if group(x, y):
                    road_groups += 1
                    break
                continue
            if place(x, y, [("lantern", 1, (0.9, 1.1))] if has_road and rng.random() < ROAD_LANTERN_CHANCE else WILD):
                if has_road:
                    road += 1
                else:
                    wild += 1
                break
    print(f"  beside the roads: {road} and {road_groups} Winter Veil groups, on the plain: {wild}", flush=True)
    chain.close()
    spots = spots[:MAX_SPOTS]
    OUT.write_text(json.dumps({"rejected": sorted(map(list, rejected)), "spots": spots}, indent=0) + "\n")
    print(f"{len(spots)} spots -> {OUT}. Then py tools/make_world_sql.py, restart the Razorman test realm, and "
          f".dnd scenerycheck {SPAWN_BASE + 1} {SPAWN_BASE + len(spots)}")


def reject():
    data = json.loads(OUT.read_text())
    check = json.loads(CHECK.read_text())
    bad = set(check["bad"])
    lift = {int(g): z for g, z in check["moved"].items()}
    keep, gone = [], []
    for n, s in enumerate(data["spots"], 1):
        if SPAWN_BASE + n in bad:
            gone.append(s)
            continue
        if SPAWN_BASE + n in lift:
            s[3] = round(lift[SPAWN_BASE + n] - 0.15, 2)
        keep.append(s)
    rejected = {tuple(r) for r in data.get("rejected", [])} | {(round(s[1]), round(s[2])) for s in gone}
    OUT.write_text(json.dumps({"rejected": sorted(map(list, rejected)), "spots": keep}, indent=0) + "\n")
    print(f"dropped {len(gone)} spots the server's check failed, lifted {len(lift)} onto the surface above; {len(keep)} "
          f"left. Now: py tools/make_world_sql.py, restart the Razorman realms, and check again "
          f"(.dnd scenerycheck {SPAWN_BASE + 1} {SPAWN_BASE + len(keep)})")

if __name__ == "__main__":
    reject() if sys.argv[1:] == ["reject"] else choose()
