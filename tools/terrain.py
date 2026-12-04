"""The client's terrain, read from the ADTs in the stock MPQ chain: ground height, slope, water and the placed doodads at
any spot on an Eastern Kingdoms / Kalimdor map - for laying out treats and their props without a server.

    import terrain
    t = terrain.Terrain()                  # map "Azeroth" (0); terrain.Terrain("Kalimdor") for map 1
    t.height(x, y)                         # ground z (None off the tiles); holes are not cut
    t.slope(x, y)                          # degrees, over a 2 m step
    t.water(x, y)                          # the water surface's z there, or None
    t.doodads(x, y, r)                     # [(name, x, y, z, scale)] within r metres

    python tools/terrain.py x y            prints all four for one spot
"""
import math
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mpq  # noqa: E402

TILE = 533.33333
CHUNK = TILE / 16
UNIT = CHUNK / 8


def _chunks(data):
    pos = 0
    while pos + 8 <= len(data):
        tag = data[pos:pos + 4][::-1].decode("latin1")
        size = struct.unpack_from("<I", data, pos + 4)[0]
        yield tag, pos + 8, size
        pos += 8 + size


MAPS = {0: "Azeroth", 1: "Kalimdor"}   # map id -> the WDT/ADT folder name

class Tile:
    def __init__(self, data):
        self.heights = {}          # (ix, iy) -> (corner x, corner y, base z, 145 floats)
        self.water = {}            # (ix, iy) -> [(x0, y0, x1, y1, level)]  (sub-rectangles, world coords)
        self.doodads = []
        names, offs = b"", ()
        mh2o = None
        for tag, at, size in _chunks(data):
            body = data[at:at + size]
            if tag == "MCNK":
                ix, iy = struct.unpack_from("<II", body, 4)
                ofs_h = struct.unpack_from("<I", body, 0x14)[0]
                px, py, pz = struct.unpack_from("<3f", body, 0x68)
                # the MCVT sub-chunk: at ofs_h from the MCNK's own header start (= at - 8)
                h_at = at - 8 + ofs_h + 8
                hs = struct.unpack_from("<145f", data, h_at)
                self.heights[(ix, iy)] = (px, py, pz, hs)
            elif tag == "MMDX":
                names = body
            elif tag == "MMID":
                offs = struct.unpack(f"<{size // 4}I", body)
            elif tag == "MDDF":
                for i in range(0, size, 36):
                    nid, _, ax, ah, az = struct.unpack_from("<II3f", body, i)
                    scale = struct.unpack_from("<H", body, i + 32)[0] / 1024
                    o = offs[nid]
                    self.doodads.append((names[o:names.index(b"\0", o)].decode("latin1"),
                                         32 * TILE - az, 32 * TILE - ax, ah, scale))
            elif tag == "MH2O":
                mh2o = (at, size)
        if mh2o:
            self._read_water(data, *mh2o)

    def _read_water(self, data, at, size):
        for c in range(256):
            ofs_inst, layers, _ = struct.unpack_from("<III", data, at + c * 12)
            if not layers or not ofs_inst:
                continue
            iy, ix = divmod(c, 16)           # MH2O's headers go row by row: 16 per row (y), x within
            key = (ix, iy)
            if key not in self.heights:
                continue
            px, py, _, _ = self.heights[key]
            for k in range(layers):
                i_at = at + ofs_inst + k * 24
                _, _, lo, hi, xo, yo, w, h, ofs_bits, _ = struct.unpack_from("<HHffBBBBII", data, i_at)
                bits = None
                if ofs_bits:
                    nbytes = (w * h + 7) // 8
                    bits = int.from_bytes(data[at + ofs_bits:at + ofs_bits + nbytes], "little")
                rects = []
                for r in range(h):
                    for col in range(w):
                        n = r * w + col
                        if bits is not None and not (bits >> n) & 1:
                            continue
                        # cell (yo + r, xo + col): rows run along world x (down), columns along world y (down)
                        x1 = px - (yo + r) * UNIT
                        y1 = py - (xo + col) * UNIT
                        rects.append((x1 - UNIT, y1 - UNIT, x1, y1, max(lo, hi)))
                self.water.setdefault(key, []).extend(rects)


class Terrain:
    def __init__(self, name="Azeroth"):
        self.name = name
        self.chain = mpq.Chain()
        self.tiles = {}

    def tile(self, x, y):
        a, b = int(32 - y / TILE), int(32 - x / TILE)
        if (a, b) not in self.tiles:
            data = self.chain.read(f"World\\Maps\\{self.name}\\{self.name}_{a}_{b}.adt")
            self.tiles[(a, b)] = Tile(data) if data else None
        return self.tiles[(a, b)]

    def _chunk(self, x, y):
        t = self.tile(x, y)
        if not t:
            return None, None
        # chunk index within the tile: ix along -y, iy along -x
        tx0 = (32 - int(32 - x / TILE)) * TILE          # the tile's north edge (largest x)
        ty0 = (32 - int(32 - y / TILE)) * TILE          # the tile's west edge (largest y)
        iy = int((tx0 - x) / CHUNK)
        ix = int((ty0 - y) / CHUNK)
        return t, (min(15, max(0, ix)), min(15, max(0, iy)))

    def height(self, x, y):
        t, key = self._chunk(x, y)
        if not t or key not in t.heights:
            return None
        px, py, pz, hs = t.heights[key]
        fr = (px - x) / UNIT          # rows: along x
        fc = (py - y) / UNIT          # columns: along y
        r, c = min(7, max(0, int(fr))), min(7, max(0, int(fc)))
        dr, dc = fr - r, fc - c

        def outer(rr, cc):
            return hs[rr * 17 + cc]

        def inner(rr, cc):
            return hs[rr * 17 + 9 + cc]
        a, b, cc_, d = outer(r, c), outer(r, c + 1), outer(r + 1, c), outer(r + 1, c + 1)
        m = inner(r, c)
        # the four triangles round the cell's centre
        # a plain two-step: bilinear over the corners, pulled toward the centre height in the middle
        bil = a * (1 - dr) * (1 - dc) + b * (1 - dr) * dc + cc_ * dr * (1 - dc) + d * dr * dc
        cen = (a + b + cc_ + d) / 4
        w = max(0.0, 1 - 2 * max(abs(dr - 0.5), abs(dc - 0.5)))
        h = bil + (m - cen) * w
        return pz + h

    def slope(self, x, y, step=2.0):
        h = self.height(x, y)
        if h is None:
            return None
        gx = (self.height(x + step, y) - self.height(x - step, y)) / (2 * step)
        gy = (self.height(x, y + step) - self.height(x, y - step)) / (2 * step)
        return math.degrees(math.atan(math.hypot(gx, gy)))

    def water(self, x, y):
        t, key = self._chunk(x, y)
        if not t:
            return None
        for x0, y0, x1, y1, level in t.water.get(key, ()):
            if x0 <= x <= x1 and y0 <= y <= y1:
                return level
        return None

    def doodads(self, x, y, r):
        out, seen = [], set()
        for dx in (-r, 0, r):
            for dy in (-r, 0, r):
                t = self.tile(x + dx, y + dy)
                if t and id(t) not in seen:
                    seen.add(id(t))
                    out += [d for d in t.doodads if math.hypot(d[1] - x, d[2] - y) <= r]
        return out


if __name__ == "__main__":
    x, y = float(sys.argv[1]), float(sys.argv[2])
    t = Terrain()
    print("height", t.height(x, y), "slope", t.slope(x, y), "water", t.water(x, y))
    for d in sorted(t.doodads(x, y, 20), key=lambda d: math.hypot(d[1] - x, d[2] - y)):
        print(f"  {d[0].split(chr(92))[-1]:40s} {math.hypot(d[1] - x, d[2] - y):5.1f} m  z {d[3]:.1f}")
