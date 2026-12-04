"""Our own props as WoW models: a textured mesh (a .glb, e.g. from Meshy) -> a static WotLK M2 (v264) with one .skin
and a BLP2 texture, which both clients load like any stock doodad. tools/props.py lists them (CUSTOM) and make_patch.py
packs them into patch-D.

    python tools/make_m2.py in.glb World\\BG3\\Props\\Sledge\\Sledge.m2 out_dir --size 2.4 [--yaw 90]

writes out_dir/Sledge.m2, Sledge00.skin and Sledge.blp (the in-MPQ path decides the names the model refers to).
--size: the model's longest side in metres; --yaw: degrees to turn it (WoW faces +x).

The model: one bone, one Stand sequence (no keys), one submesh, one opaque texture; a box for collision, so players
bump into it; bounds from the mesh. No animation, no particles.
"""
import argparse
import io
import math
import struct
from pathlib import Path

import numpy as np
from PIL import Image


# ------------------------------------------------------------------ BLP2 (palettized: what every 3.3.5 client reads)
def blp(img, max_side=512):
    img = img.convert("RGBA")
    side = 1 << int(math.log2(min(max_side, max(img.size))))
    img = img.resize((side, side), Image.LANCZOS)
    has_alpha = img.getchannel("A").getextrema()[0] < 250
    rgb = img.convert("RGB")
    pal_img = rgb.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
    palette = pal_img.getpalette()[:768]
    palette += [0] * (768 - len(palette))
    mips = []
    w = side
    level = pal_img
    alpha = img.getchannel("A")
    while w >= 1 and len(mips) < 16:
        idx = np.asarray(level, dtype=np.uint8).tobytes()
        if has_alpha:
            a = np.asarray(alpha.resize((w, w), Image.LANCZOS), dtype=np.uint8)
            idx += a.tobytes()
        mips.append(idx)
        if w == 1:
            break
        w //= 2
        level = rgb.resize((w, w), Image.LANCZOS).quantize(palette=pal_img, dither=Image.NONE)
    header = bytearray(b"BLP2" + struct.pack("<I", 1) + bytes([1, 8 if has_alpha else 0, 8 if has_alpha else 0, 1])
                       + struct.pack("<II", side, side))
    offs, sizes = [0] * 16, [0] * 16
    at = len(header) + 64 + 64 + 1024
    for i, m in enumerate(mips):
        offs[i], sizes[i] = at, len(m)
        at += len(m)
    header += struct.pack("<16I", *offs) + struct.pack("<16I", *sizes)
    pal = bytearray()
    for i in range(256):
        r, g, b = palette[i * 3:i * 3 + 3]
        pal += bytes([b, g, r, 255])
    return bytes(header + pal + b"".join(mips))


# ------------------------------------------------------------------ the mesh
def load_mesh(path):
    import trimesh
    scene = trimesh.load(path, force="scene")
    meshes = []
    for name, geom in scene.geometry.items():
        node = [n for n in scene.graph.nodes_geometry if scene.graph[n][1] == name]
        tf = scene.graph[node[0]][0] if node else np.eye(4)
        g = geom.copy()
        g.apply_transform(tf)
        meshes.append(g)
    assert meshes, f"{path}: no mesh"
    m = meshes[0] if len(meshes) == 1 else trimesh.util.concatenate(meshes)
    uv = getattr(m.visual, "uv", None)
    assert uv is not None, f"{path}: no texture coordinates"
    tex = None
    mat = getattr(m.visual, "material", None)
    for attr in ("baseColorTexture", "image"):
        t = getattr(mat, attr, None)
        if t is not None:
            tex = t
            break
    assert tex is not None, f"{path}: no base colour texture"
    return m, np.asarray(uv, dtype=np.float32), tex


class Blob:
    """The M2's data area: arrays appended after the header, 16-byte aligned like Blizzard's."""

    def __init__(self, start):
        self.data = bytearray()
        self.start = start

    def add(self, raw):
        while (self.start + len(self.data)) % 16:
            self.data += b"\0"
        at = self.start + len(self.data)
        self.data += raw
        return at


def write_m2(mesh, uv, tex_path_in_mpq, m2_path_in_mpq, size, yaw):
    # glTF (y up, the model facing +z) -> WoW (z up, facing +x, y to the left)
    v = np.asarray(mesh.vertices, dtype=np.float64)
    n = np.asarray(mesh.vertex_normals, dtype=np.float64)
    conv = lambda a: np.stack([a[:, 2], a[:, 0], a[:, 1]], axis=1)
    v, n = conv(v), conv(n)
    if yaw:
        c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        v, n = v @ R.T, n @ R.T
    lo, hi = v.min(0), v.max(0)
    scale = size / max(hi - lo)
    v = (v - [(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]) * scale      # centred, standing on z = 0
    n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    faces = np.asarray(mesh.faces, dtype=np.int64)
    assert len(v) < 65536 and len(faces) * 3 < 65536 * 4, "too many vertices for one submesh"
    lo, hi = v.min(0), v.max(0)
    radius = float(np.linalg.norm(v - (lo + hi) / 2, axis=1).max())

    HEADER = 0x130
    b = Blob(HEADER)
    name = Path(m2_path_in_mpq).stem.encode() + b"\0"
    name_at = b.add(name)
    # vertices: pos, weights (255,0,0,0), bones (0,0,0,0), normal, uv, uv2
    vert = bytearray()
    for p, nn, t in zip(v, n, uv):
        vert += struct.pack("<3f4B4B3f2f2f", *p, 255, 0, 0, 0, 0, 0, 0, 0, *nn, float(t[0]), float(t[1]), 0.0, 0.0)
    verts_at = b.add(bytes(vert))

    def bounds_bytes():
        return struct.pack("<6f", *lo, *hi)
    # one sequence: Stand, its data in this file (flag 0x20)
    seq = struct.pack("<HHIfIhHIII", 0, 0, 3000, 0.0, 0x20, 0x7FFF, 0, 0, 0, 150) + bounds_bytes() + \
        struct.pack("<f", radius) + struct.pack("<hH", -1, 0)
    assert len(seq) == 64
    seq_at = b.add(seq)
    seq_lookup_at = b.add(struct.pack("<h", 0))
    # one bone, no keys
    empty_track = struct.pack("<Hh", 0, -1) + struct.pack("<II", 0, 0) + struct.pack("<II", 0, 0)
    bone = struct.pack("<iIhHI", -1, 0, -1, 0, 0) + empty_track * 3 + struct.pack("<3f", 0, 0, 0)
    assert len(bone) == 88
    bone_at = b.add(bone)
    bone_lookup_at = b.add(struct.pack("<h", 0))
    key_bone_at = b.add(struct.pack("<h", -1))
    # the texture
    tname = tex_path_in_mpq.encode() + b"\0"
    tname_at = b.add(tname)
    tex_at = b.add(struct.pack("<III", 0, 3, len(tname)) + struct.pack("<I", tname_at))
    # transparency: one track, a single key of full opacity
    ts_at = b.add(struct.pack("<I", 0))
    tv_at = b.add(struct.pack("<h", 0x7FFF))
    ts_arr = b.add(struct.pack("<II", 1, ts_at))
    tv_arr = b.add(struct.pack("<II", 1, tv_at))
    tw_at = b.add(struct.pack("<Hh", 0, -1) + struct.pack("<II", 1, ts_arr) + struct.pack("<II", 1, tv_arr))
    material_at = b.add(struct.pack("<HH", 0, 0))                # lit, fogged, culled; opaque
    tex_lookup_at = b.add(struct.pack("<h", 0))
    texunit_lookup_at = b.add(struct.pack("<h", 0))
    transp_lookup_at = b.add(struct.pack("<h", 0))
    textr_lookup_at = b.add(struct.pack("<h", -1))
    repl_lookup_at = b.add(struct.pack("<h", -1))
    # collision: the bounding box as 12 triangles
    cv = [(x, y, z) for z in (lo[2], hi[2]) for y in (lo[1], hi[1]) for x in (lo[0], hi[0])]
    quads = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    tris = [t for a, bb, c, d in quads for t in ((a, bb, c), (a, c, d))]
    norms = []
    for a, bb, c in tris:
        e1 = np.subtract(cv[bb], cv[a])
        e2 = np.subtract(cv[c], cv[a])
        nn = np.cross(e1, e2)
        norms.append(nn / max(np.linalg.norm(nn), 1e-9))
    cvert_at = b.add(b"".join(struct.pack("<3f", *p) for p in cv))
    ctri_at = b.add(b"".join(struct.pack("<3H", *t) for t in tris))
    cnorm_at = b.add(b"".join(struct.pack("<3f", *nn) for nn in norms))

    def arr(count, at):
        return struct.pack("<II", count, at if count else 0)
    h = bytearray(b"MD20" + struct.pack("<I", 264))
    h += arr(len(name), name_at)
    h += struct.pack("<I", 0)                      # global flags
    h += arr(0, 0)                                 # global loops
    h += arr(1, seq_at) + arr(1, seq_lookup_at)
    h += arr(1, bone_at) + arr(1, key_bone_at)
    h += arr(len(v), verts_at)
    h += struct.pack("<I", 1)                      # skin profiles
    h += arr(0, 0)                                 # colors
    h += arr(1, tex_at)
    h += arr(1, tw_at)                             # texture weights (transparency)
    h += arr(0, 0)                                 # texture transforms
    h += arr(1, repl_lookup_at)
    h += arr(1, material_at)
    h += arr(1, bone_lookup_at)
    h += arr(1, tex_lookup_at)
    h += arr(1, texunit_lookup_at)
    h += arr(1, transp_lookup_at)
    h += arr(1, textr_lookup_at)
    h += struct.pack("<6f", *lo, *hi) + struct.pack("<f", radius)
    h += struct.pack("<6f", *lo, *hi) + struct.pack("<f", radius)
    h += arr(len(tris) * 3, ctri_at) + arr(len(cv), cvert_at) + arr(len(norms), cnorm_at)
    h += arr(0, 0) * 8                             # attachments, their lookup, events, lights, cameras, lookup, ribbons, particles
    assert len(h) == HEADER, hex(len(h))
    m2 = bytes(h) + bytes(b.data)

    # the skin: every vertex in order, the triangles, one submesh, one batch
    s = Blob(48)
    sv_at = s.add(struct.pack(f"<{len(v)}H", *range(len(v))))
    idx = faces.reshape(-1)
    si_at = s.add(struct.pack(f"<{len(idx)}H", *idx.tolist()))
    sb_at = s.add(b"\0\0\0\0" * len(v))
    centre = (lo + hi) / 2
    sub = struct.pack("<10H", 0, len(idx) >> 16, 0, len(v), len(idx) & 0xFFFF, len(idx) & 0xFFFF, 1, 0, 1, 0) + \
        struct.pack("<3f", *centre) + struct.pack("<3f", *centre) + struct.pack("<f", radius)
    # (indexStart 0; indexCount's low 16 bits, Level its high bits: the client adds Level * 65536)
    sub = struct.pack("<10H", 0, 0, 0, len(v), 0, len(idx) & 0xFFFF, 1, 0, 1, 0) + sub[20:]
    assert len(idx) < 65536, "one submesh holds up to 65535 indices"
    assert len(sub) == 48
    ss_at = s.add(sub)
    batch = struct.pack("<bbHHHhHHHHHHH", 16, 0, 0, 0, 0, -1, 0, 0, 1, 0, 0, 0, 0)
    assert len(batch) == 24
    bt_at = s.add(batch)
    sh = b"SKIN" + struct.pack("<II", len(v), sv_at) + struct.pack("<II", len(idx), si_at) + \
        struct.pack("<II", len(v), sb_at) + struct.pack("<II", 1, ss_at) + struct.pack("<II", 1, bt_at) + \
        struct.pack("<I", 21)
    assert len(sh) == 48
    skin = sh + bytes(s.data)
    return m2, skin, (lo, hi)


def convert(glb, m2_path_in_mpq, out_dir, size, yaw=0.0, tex_side=512):
    mesh, uv, tex = load_mesh(glb)
    base = m2_path_in_mpq[:m2_path_in_mpq.rfind(".")]
    tex_in_mpq = base + ".blp"
    m2, skin, bounds = write_m2(mesh, uv, tex_in_mpq, m2_path_in_mpq, size, yaw)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    stem = Path(base.replace("\\", "/")).name
    (out / f"{stem}.m2").write_bytes(m2)
    (out / f"{stem}00.skin").write_bytes(skin)
    (out / f"{stem}.blp").write_bytes(blp(tex if isinstance(tex, Image.Image) else Image.open(io.BytesIO(tex)), tex_side))
    return {f"{base}.m2": out / f"{stem}.m2", f"{base}00.skin": out / f"{stem}00.skin", f"{base}.blp": out / f"{stem}.blp"}, bounds


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("glb")
    ap.add_argument("path_in_mpq")
    ap.add_argument("out_dir")
    ap.add_argument("--size", type=float, required=True)
    ap.add_argument("--yaw", type=float, default=0.0)
    ap.add_argument("--tex", type=int, default=512)
    a = ap.parse_args()
    files, (lo, hi) = convert(a.glb, a.path_in_mpq, a.out_dir, a.size, a.yaw, a.tex)
    for k, f in files.items():
        print(f"{k} <- {f} ({f.stat().st_size} bytes)")
    print("bounds", [round(x, 2) for x in lo], [round(x, 2) for x in hi])
