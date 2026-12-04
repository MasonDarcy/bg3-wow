"""An overhead picture of a stretch of the world for laying out treats (SPOILERS: it marks where the finds are):
hill-shaded terrain, water, the placed trees / rocks / other doodads, buildings (WMO bounds), the mod's encounter
spawns (red), stock creatures still standing (white: villagers), treats (yellow) and a 50 m grid with labels.

    python tools/zone_map.py X1 X2 Y1 Y2 out.png [px_per_m]
"""
import math
import struct
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terrain  # noqa: E402
from hostenv import MYSQL_EXE  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def sql(q, db="bg3_world"):
    pw = dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]
    out = subprocess.run([str(MYSQL_EXE), "-uacore", f"-p{pw}", "-P3308", "-h127.0.0.1", "-N", "-e", q, db],
                         capture_output=True, text=True).stdout
    return [r.split("\t") for r in out.splitlines() if r.strip()]


def wmos(t, x1, x2, y1, y2):
    out = []
    for key, tile in list(t.tiles.items()):
        pass
    a0, a1 = int(32 - y2 / terrain.TILE), int(32 - y1 / terrain.TILE)
    b0, b1 = int(32 - x2 / terrain.TILE), int(32 - x1 / terrain.TILE)
    for a in range(a0, a1 + 1):
        for b in range(b0, b1 + 1):
            data = t.chain.read(f"World\\Maps\\Azeroth\\Azeroth_{a}_{b}.adt")
            if not data:
                continue
            names, offs = b"", ()
            for tag, at, size in terrain._chunks(data):
                body = data[at:at + size]
                if tag == "MWMO":
                    names = body
                elif tag == "MWID":
                    offs = struct.unpack(f"<{size // 4}I", body)
                elif tag == "MODF":
                    for i in range(0, size, 64):
                        nid = struct.unpack_from("<I", body, i)[0]
                        lo = struct.unpack_from("<3f", body, i + 32)
                        hi = struct.unpack_from("<3f", body, i + 44)
                        o = offs[nid]
                        nm = names[o:names.index(b"\0", o)].decode("latin1").split("\\")[-1]
                        # extents in ADT space (x, height, z) -> world
                        xs = (32 * terrain.TILE - lo[2], 32 * terrain.TILE - hi[2])
                        ys = (32 * terrain.TILE - lo[0], 32 * terrain.TILE - hi[0])
                        out.append((nm, min(xs), max(xs), min(ys), max(ys), lo[1], hi[1]))
    return out


def main():
    mapid = next((int(a[4:]) for a in sys.argv if a.startswith("map=")), 0)
    args = [a for a in sys.argv if not a.startswith("map=")]
    x1, x2, y1, y2 = map(float, args[1:5])
    out = args[5]
    s = float(args[6]) if len(args) > 6 else 1.0
    t = terrain.Terrain(terrain.MAPS[mapid])
    W, H = int((y2 - y1) * s), int((x2 - x1) * s)
    img = Image.new("RGB", (W, H))
    px = img.load()
    hts = {}
    for j in range(H):
        for i in range(W):
            x, y = x2 - j / s, y2 - i / s           # north up (x), west left (y grows to the west)
            hts[(i, j)] = t.height(x, y)
    lo = min(h for h in hts.values() if h is not None)
    hi = max(h for h in hts.values() if h is not None)
    for j in range(H):
        for i in range(W):
            h = hts[(i, j)]
            if h is None:
                continue
            hn = hts.get((i + 1, j)) or h
            hs = hts.get((i, j + 1)) or h
            slope = math.degrees(math.atan(math.hypot(hn - h, hs - h) * s))
            f = (h - lo) / max(1, hi - lo)
            # hypsometric: low green-grey, middle tan, high white
            stops = [(0.0, (70, 90, 70)), (0.25, (110, 120, 90)), (0.5, (150, 140, 110)), (0.75, (190, 185, 175)),
                     (1.0, (245, 245, 250))]
            for (f0, c0), (f1, c1) in zip(stops, stops[1:]):
                if f <= f1:
                    k = (f - f0) / (f1 - f0)
                    col = [int(a + (b - a) * k) for a, b in zip(c0, c1)]
                    break
            light = max(0.55, min(1.25, 1.0 + (h - hn) * 0.25 - (hs - h) * 0.25))
            col = [min(255, int(c * light)) for c in col]
            if slope > 50:
                col = [min(255, int(col[0] * 0.6 + 100)), int(col[1] * 0.5), int(col[2] * 0.5)]
            x, y = x2 - j / s, y2 - i / s
            w = t.water(x, y)
            if w is not None and w > h:
                px[i, j] = (40, 70, 150)
            else:
                px[i, j] = tuple(col)
    d = ImageDraw.Draw(img)

    def to(x, y):
        return (y2 - y) * s, (x2 - x) * s
    for nm, ax1, ax2, ay1, ay2, _, _ in wmos(t, x1, x2, y1, y2):
        a, b = to(ax2, ay2), to(ax1, ay1)
        d.rectangle([a, b], outline=(200, 120, 60))
        d.text((a[0] + 2, a[1] + 2), nm[:18], fill=(230, 150, 80))
    for nm, dx, dy, dz, sc in t.doodads((x1 + x2) / 2, (y1 + y2) / 2, max(x2 - x1, y2 - y1)):
        if not (x1 <= dx <= x2 and y1 <= dy <= y2):
            continue
        n = nm.lower()
        col = (40, 160, 60) if "tree" in n or "pine" in n else (150, 150, 150) if "rock" in n or "boulder" in n \
            else (200, 200, 255) if "snow" in n or "ice" in n else (190, 120, 200)
        p = to(dx, dy)
        r = 1.5 if col != (190, 120, 200) else 2
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)
    for gx in range(int(x1 // 50 * 50), int(x2) + 1, 50):
        a = to(gx, y2)[1]
        d.line([(0, a), (W, a)], fill=(80, 80, 90))
        d.text((2, a + 1), str(gx), fill=(180, 180, 200))
    for gy in range(int(y1 // 50 * 50), int(y2) + 1, 50):
        a = to(x2, gy)[0]
        d.line([(a, 0), (a, H)], fill=(80, 80, 90))
        d.text((a + 1, 2), str(gy), fill=(180, 180, 200))
    box = f"map={mapid} AND position_x BETWEEN {x1} AND {x2} AND position_y BETWEEN {y1} AND {y2}"
    for x, y, g in sql(f"SELECT position_x, position_y, guid FROM creature WHERE {box}"):
        p = to(float(x), float(y))
        col = (255, 60, 60) if int(g) >= 9000000 else (255, 255, 255)
        d.ellipse([p[0] - 2.5, p[1] - 2.5, p[0] + 2.5, p[1] + 2.5], fill=col)
    for x, y, i in sql(f"SELECT x, y, id FROM dnd_treat WHERE map={mapid} AND x BETWEEN {x1} AND {x2} AND y BETWEEN {y1} AND {y2}"):
        p = to(float(x), float(y))
        d.rectangle([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], outline=(255, 230, 0))
        d.text((p[0] + 4, p[1] - 4), i, fill=(255, 230, 0))
    img.save(out)
    print(out, W, H, f"z {lo:.0f}..{hi:.0f}")


if __name__ == "__main__":
    main()
