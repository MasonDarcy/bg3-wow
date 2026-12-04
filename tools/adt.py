"""Read and patch 3.3.5a map tiles (World\\Maps\\<map>\\<map>_<x>_<y>.adt), as far as the snow patch needs
(tools/make_snow_patch.py) and the scenery placement (tools/rm_scenery.py):

  heights      the terrain's height at a point (the 145 MCVT heights of each of the 256 chunks)
  areas        each chunk's area id (AreaTable)
  textures     the tile's texture list (MTEX) and each chunk's layers (MCLY: texture, flags, alpha offset, ground effect)
  alpha        a layer's 64 x 64 alpha map (MCAL; Kalimdor and the Eastern Kingdoms use 4-bit maps: WDT MPHD flags 0)
  models/wmos  the M2 and WMO placements (MDDF, MODF) - where the stock world has trees, rocks and buildings

Writing is limited to what keeps every chunk's own layout: texture names appended to MTEX (every later top-level chunk
moves by the same amount, so MHDR's and MCIN's offsets are shifted with it) and layer fields changed in place.

World coordinates are the server's: x north, y west. A tile is 533.33 yards; tile (tx, ty) in the file name covers
y from (32 - tx) * 533.33 down and x from (32 - ty) * 533.33 down; chunk (row, col) inside it is 33.33 yards.
"""
import struct

TILE = 533.33333
CHUNK = TILE / 16
UNIT = CHUNK / 8

# MHDR's offset fields (relative to MHDR's data), in MHDR order
MHDR_FIELDS = ["MCIN", "MTEX", "MMDX", "MMID", "MWMO", "MWID", "MDDF", "MODF", "MFBO", "MH2O", "MTXF"]


def tile_of(x, y):
    """(tx, ty) of the tile a world point is on"""
    return int(32 - y / TILE), int(32 - x / TILE)


def tile_name(mapname, tx, ty):
    return f"World\\Maps\\{mapname}\\{mapname}_{tx}_{ty}.adt"


def tiles(chain, mapname):
    """the (tx, ty) tiles the map has (its WDT's MAIN table: 64 x 64 entries of flags, async id; row = ty)"""
    w = chain.read(f"World\\Maps\\{mapname}\\{mapname}.wdt")
    i = 0
    while i < len(w):
        tag = w[i:i + 4][::-1]
        size = struct.unpack_from("<I", w, i + 4)[0]
        if tag == b"MAIN":
            return [(k % 64, k // 64) for k in range(4096) if struct.unpack_from("<I", w, i + 8 + 8 * k)[0] & 1]
        i += 8 + size
    return []


class Chunk:
    """one MCNK: its file offset and the bits of its header and sub-chunks we use"""

    def __init__(self, adt, off):
        self.adt = adt
        self.off = off
        d = adt.data
        h = off + 8
        (self.flags, self.col, self.row, self.nlayers, _nrefs, self.ofs_height, _ofs_normal, self.ofs_layer, _ofs_refs,
         self.ofs_alpha, self.size_alpha, _ofs_shadow, _size_shadow, self.area, _nobj) = struct.unpack_from("<15I", d, h)
        self.holes = struct.unpack_from("<H", d, h + 0x3C)[0]
        self.x, self.y, self.z = struct.unpack_from("<3f", d, h + 0x68)

    # ---- layers
    def layer_at(self, i):
        """the file offset of layer i's 16-byte MCLY entry"""
        return self.off + self.ofs_layer + 8 + 16 * i

    def layers(self):
        """[(texture index, flags, alpha offset, ground effect id)]"""
        return [struct.unpack_from("<4I", self.adt.data, self.layer_at(i)) for i in range(self.nlayers)]

    def set_layer(self, i, texture=None, effect=None):
        o = self.layer_at(i)
        if texture is not None:
            struct.pack_into("<I", self.adt.data, o, texture)
        if effect is not None:
            struct.pack_into("<I", self.adt.data, o + 12, effect)

    def alpha(self, i):
        """layer i's alpha as 64 rows of 64 values 0..255 (layer 0 has none: it's the base)"""
        if i == 0:
            return None
        _t, flags, aoff, _e = self.layers()[i]
        if not flags & 0x100:
            return None
        base = self.off + self.ofs_alpha + 8 + aoff
        raw = self.adt.data[base:base + 2048]
        rows = []
        for r in range(64):
            row = []
            for b in raw[r * 32:(r + 1) * 32]:
                row += [(b & 0x0F) * 17, (b >> 4) * 17]
            rows.append(row)
        return rows

    # ---- heights
    def heights(self):
        """the 145 heights (absolute): 9 outer rows of 9 interleaved with 8 inner rows of 8"""
        base = self.off + self.ofs_height + 8
        return [self.z + v for v in struct.unpack_from("<145f", self.adt.data, base)]

    def height(self, x, y):
        """terrain height at a world point inside this chunk: the outer grid's bilinear blend, good to a few inches"""
        hs = self.heights()
        fr = (self.x - x) / UNIT
        fc = (self.y - y) / UNIT
        r = min(max(int(fr), 0), 7)
        c = min(max(int(fc), 0), 7)
        tr, tc = fr - r, fc - c

        def outer(rr, cc):
            return hs[rr * 17 + cc]
        top = outer(r, c) * (1 - tc) + outer(r, c + 1) * tc
        bot = outer(r + 1, c) * (1 - tc) + outer(r + 1, c + 1) * tc
        return top * (1 - tr) + bot * tr

    def slope(self, x, y, step=1.5):
        """rise over run at a point (0 flat, 1 = 45 degrees)"""
        h = self.adt.height
        dx = (h(x + step, y) or 0) - (h(x - step, y) or 0)
        dy = (h(x, y + step) or 0) - (h(x, y - step) or 0)
        return ((dx / (2 * step)) ** 2 + (dy / (2 * step)) ** 2) ** 0.5

    def hole(self, x, y):
        """inside one of the chunk's terrain holes (a cave mouth, a building's footing)"""
        if not self.holes:
            return False
        r = min(int((self.x - x) / (CHUNK / 4)), 3)
        c = min(int((self.y - y) / (CHUNK / 4)), 3)
        return bool(self.holes & (1 << (r * 4 + c)))


class Adt:
    def __init__(self, data, tx, ty):
        self.data = bytearray(data)
        self.tx, self.ty = tx, ty
        self.top = {}                 # tag -> offset of its 8-byte header (one of each, MCNK aside)
        self.chunks = []
        i = 0
        while i < len(self.data):
            tag = self.data[i:i + 4][::-1].decode("ascii")
            size = struct.unpack_from("<I", self.data, i + 4)[0]
            if tag == "MCNK":
                self.chunks.append(Chunk(self, i))
            else:
                self.top[tag] = i
            i += 8 + size
        self.grid = {(ch.row, ch.col): ch for ch in self.chunks}

    def _payload(self, tag):
        o = self.top.get(tag)
        if o is None:
            return b""
        size = struct.unpack_from("<I", self.data, o + 4)[0]
        return bytes(self.data[o + 8:o + 8 + size])

    # ---- names
    def textures(self):
        return [s.decode("latin-1") for s in self._payload("MTEX").split(b"\0")[:-1]]

    def models(self):
        """M2 placements: [(model path, x, y, z, scale)]"""
        names = self._payload("MMDX")
        ids = struct.unpack(f"<{len(self._payload('MMID')) // 4}I", self._payload("MMID"))
        out = []
        p = self._payload("MDDF")
        for k in range(len(p) // 36):
            nameid, _uid, px, py, pz, _rx, _ry, _rz, scale, _flags = struct.unpack_from("<2I6f2H", p, k * 36)
            path = names[ids[nameid]:names.index(b"\0", ids[nameid])].decode("latin-1")
            # placement coords: x = 17066.66 - world y... (wowdev's MDDF: position is (Y?, Z, X?) from the map's corner)
            out.append((path, 17066.666 - pz, 17066.666 - px, py, scale / 1024))
        return out

    def wmos(self):
        """WMO placements: [(wmo path, (x1, y1, z1), (x2, y2, z2)) world-space bounding boxes]"""
        names = self._payload("MWMO")
        ids = struct.unpack(f"<{len(self._payload('MWID')) // 4}I", self._payload("MWID"))
        out = []
        p = self._payload("MODF")
        for k in range(len(p) // 64):
            f = struct.unpack_from("<2I3f3f3f3f4H", p, k * 64)
            nameid = f[0]
            lo, hi = f[8:11], f[11:14]
            path = names[ids[nameid]:names.index(b"\0", ids[nameid])].decode("latin-1")
            xs = sorted((17066.666 - lo[2], 17066.666 - hi[2]))
            ys = sorted((17066.666 - lo[0], 17066.666 - hi[0]))
            zs = sorted((lo[1], hi[1]))
            out.append((path, (xs[0], ys[0], zs[0]), (xs[1], ys[1], zs[1])))
        return out

    # ---- where
    def chunk_at(self, x, y):
        x0 = (32 - self.ty) * TILE
        y0 = (32 - self.tx) * TILE
        r, c = int((x0 - x) / CHUNK), int((y0 - y) / CHUNK)
        return self.grid.get((r, c)) if 0 <= r < 16 and 0 <= c < 16 else None

    def height(self, x, y):
        ch = self.chunk_at(x, y)
        return ch.height(x, y) if ch else None

    # ---- writing
    def add_textures(self, names):
        """append texture names to MTEX; returns their indices. Shifts everything after MTEX (offsets fixed up)."""
        have = self.textures()
        idx, new = [], []
        for n in names:
            if n in have:
                idx.append(have.index(n))
            elif n in new:
                idx.append(len(have) + new.index(n))
            else:
                idx.append(len(have) + len(new))
                new.append(n)
        if not new:
            return idx
        add = b"".join(n.encode("latin-1") + b"\0" for n in new)
        mt = self.top["MTEX"]
        size = struct.unpack_from("<I", self.data, mt + 4)[0]
        at = mt + 8 + size
        self.data[at:at] = add
        struct.pack_into("<I", self.data, mt + 4, size + len(add))
        delta = len(add)
        # MHDR's offsets are relative to its data (MHDR header + 8); everything past MTEX moved
        mh = self.top["MHDR"] + 8
        for k, tag in enumerate(MHDR_FIELDS):
            v = struct.unpack_from("<I", self.data, mh + 4 + 4 * k)[0]
            if v and mh + v >= at:
                struct.pack_into("<I", self.data, mh + 4 + 4 * k, v + delta)
        # MCIN: absolute offsets of the 256 MCNKs
        mc = self.top["MCIN"] + 8
        for k in range(256):
            v = struct.unpack_from("<I", self.data, mc + 16 * k)[0]
            if v >= at:
                struct.pack_into("<I", self.data, mc + 16 * k, v + delta)
        for tag, o in list(self.top.items()):
            if o >= at:
                self.top[tag] = o + delta
        for ch in self.chunks:
            if ch.off >= at:
                ch.off += delta
        # MTXF (texture flags, one per MTEX name) grows with it, if the tile has one
        if "MTXF" in self.top:
            o = self.top["MTXF"]
            size = struct.unpack_from("<I", self.data, o + 4)[0]
            self.data[o + 8 + size:o + 8 + size] = b"\0" * (4 * len(new))
            struct.pack_into("<I", self.data, o + 4, size + 4 * len(new))
        return idx

    def check(self):
        """re-read the patched bytes and make sure every chunk is where MCIN and MHDR say"""
        again = Adt(bytes(self.data), self.tx, self.ty)
        mc = again.top["MCIN"] + 8
        offs = [struct.unpack_from("<I", again.data, mc + 16 * k)[0] for k in range(256)]
        assert offs == [ch.off for ch in again.chunks], "MCIN out of step"
        mh = again.top["MHDR"] + 8
        for k, tag in enumerate(MHDR_FIELDS):
            v = struct.unpack_from("<I", again.data, mh + 4 + 4 * k)[0]
            if v:
                assert again.data[mh + v:mh + v + 4][::-1].decode() == tag, f"MHDR {tag} out of step"
        return again
