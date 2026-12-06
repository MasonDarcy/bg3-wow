"""Razorman Christmas's snow: the client patch that lays Winterspring's snow over the Barrens, Durotar and Orgrimmar
(data/patch-build/patch-R.MPQ). Only scripts/play-razorman.ps1 (Play-Razorman.cmd) puts it in the client, and
scripts/start.ps1 takes it out again: the main campaign's Orgrimmar is never snowed on. The server needs nothing from
it (the ground's height and shape don't change).

    py tools/make_snow_patch.py            the prototype: the Crossroads and the land around it (3 x 3 map tiles)
    py tools/make_snow_patch.py --all      all three zones

What it changes:
  - the ground: every map chunk in the three zones (and their subzones) has its ground textures swapped for
    Winterspring's, kind for kind (SNOW below) - grass and dirt to snow, rock to snowy rock, the roads to trodden snow
    - so the stock blend between them stays and the snow lies the way the land does. The chunks just outside the zones
    stay as they are. Winterspring's textures are appended to each tile's texture list (tools/adt.py).
  - the ground clutter: each swapped layer takes its new texture's Winterspring ground effect, so the grass tufts
    become Winterspring's snowy ones.
  - the sky: the zones' lights (Light.dbc) take Winterspring's light settings - its grey winter sky, fog and colours -
    and where none of them reaches (the map's default light, the desert's, would show) new ones are added.

Reads the stock client MPQs (never writes them); slow-ish: a couple of seconds a tile.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import adt  # noqa: E402
import mpq  # noqa: E402
from dbc import Dbc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "data" / "patch-build" / "snow"
OUT = ROOT / "data" / "patch-build" / "patch-R.MPQ"
MAPNAME = "Kalimdor"
MAP_ID = 1
ZONES = {14, 17, 1637}                         # Durotar, the Barrens, Orgrimmar
REGION = [(tx, ty) for tx in range(32, 44) for ty in range(26, 43)]
PROTOTYPE = [(tx, ty) for tx in (35, 36, 37) for ty in (31, 32, 33)]      # the Crossroads is on 36_32
WINTERSPRING_LIGHT = 259                       # Light.dbc: Winterspring's own (over Everlook)
LIGHT_INNER, LIGHT_OUTER = 380.0, 620.0        # the added lights: full strength out to, fading out by (yards)

W = "Tileset\\Winterspring Grove\\"
SNOW = W.replace("Winterspring Grove\\", "IronForge\\") + "IronForgeSnow01solid.blp"
RIPPLE = W + "WinterspringSnowRipple.blp"
SNOWROCK = W + "WinterspringRockSnow.blp"
TRODDEN = "Tileset\\IronForge\\IronForgeSnow05ScrapeBrown.blp"
# each Winterspring texture's ground effect (GroundEffectTexture), as Winterspring's own tiles pair them
EFFECT = {SNOW: 5057, RIPPLE: 4436, SNOWROCK: 4431, TRODDEN: 6984}

# the zones' own textures, by name; anything else in them (a neighbour's texture at the edges) goes by what it looks like
EXACT = {
    "Tileset\\Barrens\\BarrensBaseDirt.blp": RIPPLE,
    "Tileset\\Barrens\\BarrensBaseGrassGrey.blp": SNOW,
    "Tileset\\Barrens\\BarrensBaseGrass.blp": SNOW,
    "Tileset\\Barrens\\BarrensBaseGrassDead.blp": RIPPLE,
    "Tileset\\Barrens\\BarrensBaseBush.blp": TRODDEN,
    "Tileset\\Barrens\\BarrensRockLighter.blp": SNOWROCK,
    "Tileset\\Barrens\\BarrensRock01.blp": SNOWROCK,
    "Tileset\\The Badlands\\BadlandsRock.blp": SNOWROCK,      # the hills' rock: Razorfen Downs is mostly this
    "Tileset\\Durotar\\DurotarDirt.blp": RIPPLE,
    "Tileset\\Durotar\\DurotarDirtSmooth.blp": SNOW,
    "Tileset\\Durotar\\DurotarRock.blp": SNOWROCK,
    "Tileset\\Westwood\\WestFallRockBase.blp": SNOWROCK,
    "Tileset\\Barrens\\BarrensRoad01.blp": TRODDEN,
    "Tileset\\Durotar\\DurotarRoad.blp": TRODDEN,
}
KEEP = ("underwater", "black.blp", "cobrapillar")       # under the water, the void, carved stone: as they are

# Orgrimmar's streets and cliffs aren't terrain: the city is one WMO (World\wmo\Kalimdor\Ogrimmar\Ogrimmar.wmo) with the
# real ground metres under its floor, so the chunk swap never reaches them (playtest 2026-12-05: "Orgrimmar is not
# snow-covered"). Its outdoor ground, roads and canyon rock are these five textures: the patch carries Winterspring's
# under their names (a patch file wins over the stock one). Buildings, interiors and rugs keep their own.
WMO_SNOW = {
    "DUNGEONS\\TEXTURES\\FLOOR\\MM_OGRMR_GROUND_01.BLP": SNOW,
    "DUNGEONS\\TEXTURES\\FLOOR\\MM_OGRMR_ROAD_01.BLP": TRODDEN,
    "DUNGEONS\\TEXTURES\\TRIM\\MM_OGRMR_ROAD_TRIM_01.BLP": TRODDEN,
    "DUNGEONS\\TEXTURES\\ROCK\\MM_OGRMR_ROCK_01.BLP": SNOWROCK,
    "DUNGEONS\\TEXTURES\\ROCK\\MM_OGRMR_ROCK_02.BLP": SNOWROCK,
}


def snow_for(name):
    if name in EXACT:
        return EXACT[name]
    low = name.lower()
    if any(k in low for k in KEEP):
        return None
    if "road" in low:
        return TRODDEN
    if any(k in low for k in ("rock", "stone", "cliff", "pillar")):
        return SNOWROCK
    if any(k in low for k in ("brush", "bush", "vine", "root", "plant", "fern", "leaf", "moss")):
        return TRODDEN
    return SNOW


def zone_of():
    at = Dbc("AreaTable")
    parent = {rid: at.get(rid, 2) for rid, _ in at.rows()}

    def zone(a):
        for _ in range(5):
            if not parent.get(a):
                break
            a = parent[a]
        return a
    return zone


def main():
    everything = "--all" in sys.argv
    scope = REGION if everything else PROTOTYPE
    zone = zone_of()
    chain = mpq.Chain()
    have = set(adt.tiles(chain, MAPNAME))
    if WORK.exists():
        shutil.rmtree(WORK)
    files = []
    snowed_tiles = snowed_chunks = 0
    centres = {}                                   # (tx, ty) -> tile, for the lights below
    for tx, ty in scope:
        if (tx, ty) not in have:
            continue
        name = adt.tile_name(MAPNAME, tx, ty)
        t = adt.Adt(chain.read(name), tx, ty)
        centres[(tx, ty)] = t
        ours = [ch for ch in t.chunks if zone(ch.area) in ZONES]
        if not ours:
            continue
        names = t.textures()
        swaps = {i: snow_for(n) for i, n in enumerate(names)}
        wanted = sorted({s for s in swaps.values() if s})
        index = dict(zip(wanted, t.add_textures(wanted)))
        for ch in ours:
            for li, (ti, _flags, _aoff, _eff) in enumerate(ch.layers()):
                s = swaps.get(ti)
                if s:
                    ch.set_layer(li, texture=index[s], effect=EFFECT[s])
            snowed_chunks += 1
        t.check()
        local = WORK / name.replace("\\", "/")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_bytes(bytes(t.data))
        files.append((local, name))
        snowed_tiles += 1
        print(f"  {tx}_{ty}: {len(ours)} chunks", flush=True)

    # the sky: every light whose centre is on the snowed ground takes Winterspring's settings
    light = Dbc("Light")
    winter = [light.get(WINTERSPRING_LIGHT, i) for i in range(7, 15)]
    lit = []
    for rid, _rec in light.rows():
        if light.get(rid, 1) != MAP_ID or rid == WINTERSPRING_LIGHT:
            continue
        a, b = light.get(rid, 2, "f") / 36, light.get(rid, 4, "f") / 36
        if a == 0 and b == 0:
            continue                               # the map's default light: everywhere else on Kalimdor
        x, y = 17066.666 - b, 17066.666 - a
        t = centres.get(adt.tile_of(x, y))
        ch = t.chunk_at(x, y) if t else None
        if ch and zone(ch.area) in ZONES:
            for i, p in enumerate(winter):
                light.set(rid, 7 + i, p)
            lit.append(rid)
    # where no light of the zones reaches, the sky is Kalimdor's default (the desert's): new lights there, Winterspring's,
    # one every LIGHT_STEP across the snowed ground until every part of it is inside one
    centres_xy = []
    for rid in lit:
        a, b = light.get(rid, 2, "f") / 36, light.get(rid, 4, "f") / 36
        centres_xy.append((17066.666 - b, 17066.666 - a, light.get(rid, 5, "f") / 36))
    added = []
    next_id = max(light.records) + 1
    for t in centres.values():
        for ch in t.chunks:
            if zone(ch.area) not in ZONES or ch.row % 4 or ch.col % 4:
                continue
            x, y = ch.x - adt.CHUNK / 2, ch.y - adt.CHUNK / 2
            if any((x - cx) ** 2 + (y - cy) ** 2 < max(r, 1) ** 2 for cx, cy, r in centres_xy):
                continue
            light.clone(WINTERSPRING_LIGHT, next_id)
            light.set(next_id, 2, (17066.666 - y) * 36, "f")
            light.set(next_id, 3, ch.z * 36, "f")
            light.set(next_id, 4, (17066.666 - x) * 36, "f")
            light.set(next_id, 5, LIGHT_INNER * 36, "f")
            light.set(next_id, 6, LIGHT_OUTER * 36, "f")
            centres_xy.append((x, y, LIGHT_INNER))
            added.append(next_id)
            next_id += 1
    lit += added
    dbc_local = WORK / "DBFilesClient" / "Light.dbc"
    dbc_local.parent.mkdir(parents=True, exist_ok=True)
    light.write(dbc_local)
    files.append((dbc_local, "DBFilesClient\\Light.dbc"))
    if everything:
        for target, source in WMO_SNOW.items():
            local = WORK / "wmo" / target.replace("\\", "/")
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_bytes(chain.read(source))
            files.append((local, target))
    chain.close()

    mpq.write_mpq(OUT, files)
    print(f"snow: {snowed_chunks} chunks on {snowed_tiles} tiles, {len(lit)} lights {lit} -> {OUT} "
          f"({OUT.stat().st_size // 1024} KB){'' if everything else '  [prototype: the Crossroads; --all for every zone]'}")


if __name__ == "__main__":
    main()
