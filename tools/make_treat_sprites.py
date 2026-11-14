"""Renders the treat minigames' sprite sheets (addon/DnD/games/*.tga), in the dice's style: flat-shaded low-poly
solids, rendered at 4x and downsampled.

  geode.tga   1024x512, 256 px cells: 0-5 the stone cracking (intact -> about to split, light leaking from the cracks),
              6 / 7 the two split halves (rind, chalcedony band, amethyst teeth)
  ice.tga     1024x512, 256 px cells: 0-5 a block of old ice cracking, 6 / 7 the two broken chunks. Clear in the
              middle, so the addon draws the frozen find behind it
  runes.tga   1024x1024, 256 px cells: 0-4 five runestones, dark; 5-9 the same stones lit
  lock.tga    512x512: the lock plate (0,0 512x256), a pin (0,256 64x256), the pick (64,256 448x64),
              the shear-line glint (64,320 448x64), a spring (64,384 64x128)
  dig.tga     512x512: frozen ground with old bones (0,0 512x256); four snow clumps (128 px, row 2)
  tune.tga    1024x512, 256 px cells: four singing crystals (root, fifth, octave, third) dark 0-3, ringing 4-7
  bits.tga    512x512, 128 px cells: row 0 rock chips, row 1 ice shards, row 2 amethyst chips, row 3 snow puff,
              star sparkle, soft glow, chip glint

Run: python tools/make_treat_sprites.py   (then copy addon/DnD to the client; new files need a client restart)
"""
import math
import random
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "addon" / "DnD" / "games"
SS = 4
LIGHT = np.array([-0.45, 0.6, 0.75])
LIGHT /= np.linalg.norm(LIGHT)


# ---------------------------------------------------------------- output
def save_tga(img, path):
    """32-bit uncompressed TGA, origin top-left (what WoW 3.3.5 reads)"""
    img = img.convert("RGBA")
    w, h = img.size
    a = np.asarray(img)[:, :, [2, 1, 0, 3]]
    with open(path, "wb") as f:
        f.write(struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 0x28))
        f.write(a.tobytes())


def down(img, size):
    return img.resize((size, size) if isinstance(size, int) else size, Image.LANCZOS)


# ---------------------------------------------------------------- meshes
def icosphere(level):
    t = (1 + 5 ** 0.5) / 2
    V = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
         (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    V = [np.array(v, float) / np.linalg.norm(v) for v in V]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6),
         (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10),
         (8, 6, 7), (9, 8, 1)]
    for _ in range(level):
        cache, nf = {}, []

        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in cache:
                m = V[a] + V[b]
                V.append(m / np.linalg.norm(m))
                cache[k] = len(V) - 1
            return cache[k]
        for a, b, c in F:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            nf += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        F = nf
    return np.array(V), F


def lumpy(V, seed, amount=0.13, squash=(1.0, 0.86, 0.95)):
    """a rough stone: the sphere pushed in and out by a few random waves"""
    rnd = np.random.RandomState(seed)
    r = np.ones(len(V))
    for _ in range(9):
        d = rnd.normal(size=3)
        d /= np.linalg.norm(d)
        r += amount * rnd.uniform(0.3, 1.0) * np.sin(V @ d * rnd.uniform(2, 5) + rnd.uniform(0, 6.3)) / 3
    return V * r[:, None] * np.array(squash)


def rot(ax, ay, az=0.0):
    cx, sx, cy, sy, cz, sz = math.cos(ax), math.sin(ax), math.cos(ay), math.sin(ay), math.cos(az), math.sin(az)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Z @ Y @ X


def shade(rgb, n, ambient=0.38, diffuse=0.7, spec=0.0, power=24):
    lam = max(0.0, float(np.dot(n, LIGHT)))
    h = LIGHT + np.array([0, 0, 1.0])
    h /= np.linalg.norm(h)
    sp = spec * max(0.0, float(np.dot(n, h))) ** power
    return tuple(int(min(255, c * (ambient + diffuse * lam) + 255 * sp)) for c in rgb)


def render(V, F, size, scale, colour, alpha=255, centre=(0.5, 0.5), spec=0.0, ambient=0.38, diffuse=0.7):
    """orthographic, painter's order, back faces culled. colour: rgb or fn(face index, normal) -> rgb"""
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    polys = []
    for i, f in enumerate(F):
        P = V[list(f)]
        n = np.cross(P[1] - P[0], P[2] - P[0])
        ln = np.linalg.norm(n)
        if ln == 0:
            continue
        n /= ln
        if n[2] <= 0:
            continue
        polys.append((P[:, 2].mean(), i, P, n))
    polys.sort(key=lambda p: p[0])
    for _, i, P, n in polys:
        base = colour(i, n) if callable(colour) else colour
        c = shade(base, n, ambient, diffuse, spec)
        pts = [(S * centre[0] + p[0] * scale * SS, S * centre[1] - p[1] * scale * SS) for p in P]
        dr.polygon(pts, fill=c + (alpha,), outline=c + (alpha,))
    return img


def jitter_colour(base, seed, spread=14):
    rnd = random.Random(seed)

    def pick(i, n):
        d = rnd.randint(-spread, spread)            # brightness only: a per-channel jitter reads as a rainbow
        return tuple(max(0, min(255, c + d)) for c in base)
    return pick


# ---------------------------------------------------------------- cracks
def crack_paths(seed, S, radius):
    """a branching web of cracks from a strike point; returns the segments in the order they appear"""
    rnd = random.Random(seed)
    cx, cy = S / 2 + rnd.uniform(-0.1, 0.1) * radius, S / 2 + rnd.uniform(-0.15, 0.05) * radius
    segs = []
    stack = [(cx, cy, rnd.uniform(0, 6.28), 0) for _ in range(1)]
    for k in range(4):
        stack.append((cx, cy, k * 1.57 + rnd.uniform(-0.5, 0.5), 0))
    while stack and len(segs) < 90:
        x, y, a, depth = stack.pop(0)
        steps = rnd.randint(3, 6)
        for _ in range(steps):
            a += rnd.uniform(-0.55, 0.55)
            L = radius * rnd.uniform(0.07, 0.13)
            nx, ny = x + math.cos(a) * L, y + math.sin(a) * L
            if math.hypot(nx - S / 2, ny - S / 2) > radius * 0.92:
                break
            segs.append((x, y, nx, ny, depth))
            x, y = nx, ny
            if rnd.random() < 0.28 and depth < 3:
                stack.append((x, y, a + rnd.choice((-1, 1)) * rnd.uniform(0.6, 1.2), depth + 1))
    return segs


def draw_cracks(img, segs, upto, dark, light, glow=None):
    S = img.size[0]
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for x0, y0, x1, y1, depth in segs[:upto]:
        w = max(1, int(SS * (3.2 - depth * 0.7)))
        d.line((x0 + SS, y0 + SS, x1 + SS, y1 + SS), fill=light, width=w)
        d.line((x0, y0, x1, y1), fill=dark, width=w)
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        for x0, y0, x1, y1, depth in segs[:upto]:
            gd.line((x0, y0, x1, y1), fill=glow, width=int(SS * 5))
        g = g.filter(ImageFilter.GaussianBlur(SS * 4))
        layer = Image.alpha_composite(g, layer)
    # only on the stone
    mask = img.split()[3]
    layer.putalpha(Image.fromarray(np.minimum(np.asarray(layer.split()[3]), np.asarray(mask))))
    return Image.alpha_composite(img, layer)


# ---------------------------------------------------------------- geode
def geode_half(seed, flip):
    S = 256 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    cx, cy, R = S / 2, S / 2, S * 0.42

    def blob(r, wob, n=48):
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        pts = []
        for i in range(n):
            a = i / n * 6.283
            k = 1 + wob * (math.sin(3 * a + ph[0]) * 0.5 + math.sin(5 * a + ph[1]) * 0.3 + math.sin(7 * a + ph[2]) * 0.2)
            pts.append((cx + math.cos(a) * r * k * 0.82, cy + math.sin(a) * r * k))
        return pts
    # rind, with its rough lit edge
    outer = blob(R, 0.06)
    d.polygon(outer, fill=(92, 82, 74, 255))
    for i in range(len(outer)):
        a = i / len(outer) * 6.283
        lit = max(0, math.cos(a - 2.4))
        x0, y0 = outer[i]
        x1, y1 = outer[(i + 1) % len(outer)]
        d.line((x0, y0, x1, y1), fill=(int(120 + 70 * lit), int(108 + 60 * lit), int(96 + 50 * lit), 255), width=SS * 5)
    band = blob(R * 0.84, 0.05)
    d.polygon(band, fill=(214, 206, 214, 255))
    band2 = blob(R * 0.76, 0.05)
    d.polygon(band2, fill=(168, 150, 190, 255))
    hollow = blob(R * 0.7, 0.07)
    d.polygon(hollow, fill=(60, 26, 84, 255))
    # amethyst teeth growing in from the band
    teeth = []
    for i in range(70):
        a = rnd.uniform(0, 6.283)
        r0 = R * 0.7 * rnd.uniform(0.92, 1.0)
        L = R * rnd.uniform(0.18, 0.42)
        w = R * rnd.uniform(0.05, 0.1)
        teeth.append((r0 - L, a, r0, L, w))
    teeth.sort(key=lambda t: -t[0])
    for _, a, r0, L, w in teeth:
        bx, by = cx + math.cos(a) * r0 * 0.82, cy + math.sin(a) * r0
        tx, ty = cx + math.cos(a) * (r0 - L) * 0.82, cy + math.sin(a) * (r0 - L)
        px, py = -math.sin(a) * w, math.cos(a) * w
        lit = 0.5 + 0.5 * math.cos(a + 0.9)
        deep = 1 - (r0 - L) / (R * 0.7)
        c1 = (int(150 + 90 * lit), int(80 + 70 * lit), int(200 + 50 * lit), 255)
        c2 = (int(90 + 50 * lit * deep), int(40 + 30 * lit), int(140 + 50 * lit), 255)
        d.polygon([(bx + px, by + py), (tx, ty), (bx, by)], fill=c1)
        d.polygon([(bx - px, by - py), (tx, ty), (bx, by)], fill=c2)
    # small crystals pointing at you in the hollow's heart: hexagonal pyramids
    for _ in range(9):
        a, r = rnd.uniform(0, 6.283), rnd.uniform(0, R * 0.32)
        x, y, s = cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r, R * rnd.uniform(0.05, 0.09)
        for k in range(6):
            a0, a1 = k * 1.047, (k + 1) * 1.047
            n = np.array([math.cos(a0 + 0.52), math.sin(a0 + 0.52), 0.8])
            n /= np.linalg.norm(n)
            c = shade((190, 120, 235), np.array([n[0], -n[1], n[2]]), 0.35, 0.8, 0.4)
            d.polygon([(x, y), (x + math.cos(a0) * s, y + math.sin(a0) * s), (x + math.cos(a1) * s, y + math.sin(a1) * s)],
                      fill=c + (255,))
    # glints
    for _ in range(14):
        a, r = rnd.uniform(0, 6.283), rnd.uniform(R * 0.1, R * 0.65)
        x, y, s = cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r, SS * rnd.uniform(3, 7)
        d.line((x - s, y, x + s, y), fill=(255, 245, 255, 230), width=SS)
        d.line((x, y - s, x, y + s), fill=(255, 245, 255, 230), width=SS)
    img = img.filter(ImageFilter.SMOOTH)
    if flip:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return down(img, 256)


def make_geode():
    sheet = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    V, F = icosphere(2)
    V = lumpy(V, 7, 0.32, (1.0, 0.84, 0.92)) @ rot(0.25, 0.6).T
    stone = render(V, F, 256, 92, jitter_colour((132, 118, 104), 3, 16), ambient=0.42, diffuse=0.72)
    segs = crack_paths(11, 256 * SS, 92 * SS)
    stages = [0, 8, 18, 32, 50, 80]
    for k, n in enumerate(stages):
        glow = (200, 140, 255, 150) if k >= 4 else None
        img = draw_cracks(stone, segs, n, (34, 26, 30, 255), (178, 164, 150, 200), glow)
        sheet.paste(down(img, 256), ((k % 4) * 256, (k // 4) * 256))
    sheet.paste(geode_half(5, False), (2 * 256, 256))
    sheet.paste(geode_half(9, True), (3 * 256, 256))
    save_tga(sheet, OUT / "geode.tga")


# ---------------------------------------------------------------- ice
def make_ice():
    sheet = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    # a frost-rounded block: a cube's points pushed toward a sphere
    V, F = icosphere(2)
    cube = V / np.max(np.abs(V), axis=1, keepdims=True)
    V = (cube * 0.75 + V * 0.25) * np.array([1.0, 0.8, 0.7])
    V = lumpy(V, 21, 0.05, (1, 1, 1)) @ rot(0.35, 0.55).T
    base = render(V, F, 256, 78, jitter_colour((170, 215, 240), 5, 12), alpha=170, spec=0.55, ambient=0.55, diffuse=0.55)
    S = 256 * SS
    # clear in the middle (the find shows through), frosty at the rim
    yy, xx = np.mgrid[0:S, 0:S]
    rr = np.hypot((xx - S / 2) / (S * 0.32), (yy - S / 2) / (S * 0.26))
    a = np.asarray(base).copy()
    clear = np.clip((rr - 0.25) / 0.75, 0.25, 1.0)
    a[:, :, 3] = (a[:, :, 3] * clear).astype(np.uint8)
    base = Image.fromarray(a)
    hi = ImageDraw.Draw(base)
    gloss = Image.new("RGBA", (S, S), (0, 0, 0, 0))     # a soft gloss on the upper left
    ImageDraw.Draw(gloss).ellipse((S * 0.28, S * 0.3, S * 0.5, S * 0.4), fill=(255, 255, 255, 110))
    base = Image.alpha_composite(base, gloss.filter(ImageFilter.GaussianBlur(SS * 10)))
    hi = ImageDraw.Draw(base)
    segs = crack_paths(31, S, 72 * SS)
    for k, n in enumerate([0, 8, 18, 32, 50, 80]):
        img = draw_cracks(base, segs, n, (255, 255, 255, 235), (120, 170, 210, 160))
        sheet.paste(down(img, 256), ((k % 4) * 256, (k // 4) * 256))
    # the two chunks: split along a jagged line
    rnd = random.Random(4)
    pts = [(S / 2 + rnd.uniform(-1, 1) * S * 0.05, y) for y in np.linspace(0, S, 12)]
    left = Image.new("L", (S, S), 0)
    ImageDraw.Draw(left).polygon([(0, 0)] + pts + [(0, S)], fill=255)
    full = draw_cracks(base, segs, 80, (255, 255, 255, 235), (120, 170, 210, 160))
    for i, m in enumerate((left, Image.eval(left, lambda v: 255 - v))):
        chunk = full.copy()
        chunk.putalpha(Image.fromarray(np.minimum(np.asarray(full.split()[3]), np.asarray(m))))
        sheet.paste(down(chunk, 256), ((2 + i) * 256, 256))
    save_tga(sheet, OUT / "ice.tga")


# ---------------------------------------------------------------- runestones
RUNES = [  # simple carved glyphs, in a unit box (x right, y down)
    [((0.5, 0.0), (0.5, 1.0)), ((0.5, 0.25), (0.15, 0.5)), ((0.5, 0.25), (0.85, 0.5))],
    [((0.2, 0.0), (0.2, 1.0)), ((0.2, 0.0), (0.8, 0.35)), ((0.8, 0.35), (0.2, 0.6))],
    [((0.5, 0.0), (0.5, 1.0)), ((0.15, 0.3), (0.85, 0.7)), ((0.85, 0.3), (0.15, 0.7))],
    [((0.2, 1.0), (0.5, 0.0)), ((0.5, 0.0), (0.8, 1.0)), ((0.33, 0.55), (0.67, 0.55))],
    [((0.15, 0.15), (0.85, 0.15)), ((0.5, 0.15), (0.5, 1.0)), ((0.2, 0.6), (0.8, 0.85))],
]


def runestone(seed, glyph, lit):
    V, F = icosphere(2)
    cube = V / np.max(np.abs(V), axis=1, keepdims=True)
    V = (cube * 0.85 + V * 0.15) * np.array([0.62, 1.0, 0.28])
    V = lumpy(V, seed, 0.06, (1, 1, 1)) @ rot(-0.12, 0.35).T
    img = render(V, F, 256, 104, jitter_colour((96, 100, 108), seed, 12), ambient=0.4, diffuse=0.7)
    S = 256 * SS
    x0, y0, w, h = S * 0.36, S * 0.24, S * 0.26, S * 0.46
    carve = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(carve)
    for (ax, ay), (bx, by) in RUNES[glyph]:
        p0, p1 = (x0 + ax * w, y0 + ay * h), (x0 + bx * w, y0 + by * h)
        d.line((p0[0] + SS * 2, p0[1] + SS * 2, p1[0] + SS * 2, p1[1] + SS * 2), fill=(150, 156, 166, 220), width=SS * 6)
        d.line(p0 + p1, fill=(150, 240, 255, 255) if lit else (28, 28, 34, 255), width=SS * 6)
    if lit:
        glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for (ax, ay), (bx, by) in RUNES[glyph]:
            gd.line((x0 + ax * w, y0 + ay * h, x0 + bx * w, y0 + by * h), fill=(80, 210, 255, 210), width=SS * 22)
        glow = glow.filter(ImageFilter.GaussianBlur(SS * 9))
        img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, carve)
    return down(img, 256)


def make_runes():
    sheet = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    for g in range(5):
        for lit in (0, 1):
            k = g + 5 * lit
            sheet.paste(runestone(40 + g, g, lit), ((k % 4) * 256, (k // 4) * 256))
    save_tga(sheet, OUT / "runes.tga")


# ---------------------------------------------------------------- lock
def vgrad(w, h, top, bottom):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top, float) * (1 - t) + np.array(bottom, float) * t
    return Image.fromarray(np.repeat(a, w, axis=1).astype(np.uint8), "RGBA")


def make_lock():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    S = SS
    W, H = 512 * S, 256 * S
    plate = vgrad(W, H, (196, 150, 72, 255), (112, 78, 34, 255))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((8 * S, 8 * S, W - 8 * S, H - 8 * S), radius=34 * S, fill=255)
    plate.putalpha(m)
    d = ImageDraw.Draw(plate)
    d.rounded_rectangle((8 * S, 8 * S, W - 8 * S, H - 8 * S), radius=34 * S, outline=(240, 205, 130, 255), width=4 * S)
    for x in (34, 478):                                  # screws
        for y in (34, 222):
            d.ellipse(((x - 10) * S, (y - 10) * S, (x + 10) * S, (y + 10) * S), fill=(150, 112, 52, 255), outline=(90, 62, 26, 255), width=2 * S)
            d.line(((x - 7) * S, y * S, (x + 7) * S, y * S), fill=(80, 54, 22, 255), width=3 * S)
    for i in range(4):                                   # the four pin chambers
        x = (128 + i * 86) * S
        d.rounded_rectangle((x - 20 * S, 30 * S, x + 20 * S, 226 * S), radius=10 * S, fill=(30, 22, 16, 255))
        d.rounded_rectangle((x - 20 * S, 30 * S, x + 20 * S, 226 * S), radius=10 * S, outline=(70, 50, 26, 255), width=2 * S)
    d.rectangle((96 * S, 168 * S, 416 * S, 176 * S), fill=(60, 40, 18, 255))      # the plug's edge
    sheet.paste(down(plate, (512, 256)), (0, 0))
    # a pin: brass driver over a key pin, rounded ends
    pin = Image.new("RGBA", (64 * S, 256 * S), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pin)
    for x in range(14 * S, 50 * S):
        t = (x - 14 * S) / (36 * S)
        lit = math.sin(t * math.pi) * 0.8 + 0.2 * (1 - t)
        c = (int(150 + 100 * lit), int(110 + 90 * lit), int(40 + 60 * lit), 255)
        pd.line((x, 24 * S, x, 120 * S), fill=c)
        c2 = (int(130 + 110 * lit), int(130 + 110 * lit), int(140 + 105 * lit), 255)
        pd.line((x, 126 * S, x, 210 * S), fill=c2)
    pd.ellipse((14 * S, 196 * S, 50 * S, 226 * S), fill=(200, 200, 210, 255))
    sheet.paste(down(pin, (64, 256)), (0, 256))
    # the pick: a steel wire with a hook
    pick = Image.new("RGBA", (448 * S, 64 * S), (0, 0, 0, 0))
    kd = ImageDraw.Draw(pick)
    kd.rounded_rectangle((0, 26 * S, 330 * S, 38 * S), radius=6 * S, fill=(120, 80, 50, 255))   # wrapped handle
    for x in range(10, 330, 14):
        kd.line((x * S, 26 * S, (x + 7) * S, 38 * S), fill=(80, 50, 30, 255), width=2 * S)
    kd.line((330 * S, 32 * S, 430 * S, 32 * S), fill=(200, 205, 215, 255), width=5 * S)
    kd.line((430 * S, 32 * S, 440 * S, 16 * S), fill=(200, 205, 215, 255), width=5 * S)
    kd.line((330 * S, 30 * S, 430 * S, 30 * S), fill=(250, 250, 255, 255), width=1 * S)
    sheet.paste(down(pick, (448, 64)), (64, 256))
    # the shear-line glint: a soft gold band
    band = Image.new("RGBA", (448 * S, 64 * S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.rectangle((0, 26 * S, 448 * S, 38 * S), fill=(255, 220, 120, 255))
    band = band.filter(ImageFilter.GaussianBlur(7 * S))
    sheet.paste(down(band, (448, 64)), (64, 320))
    # a spring
    spring = Image.new("RGBA", (64 * S, 128 * S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(spring)
    pts = [((14 if i % 2 else 50) * S, (4 + i * 10) * S) for i in range(13)]
    sd.line(pts, fill=(180, 186, 196, 255), width=4 * S, joint="curve")
    sheet.paste(down(spring, (64, 128)), (64, 384))
    save_tga(sheet, OUT / "lock.tga")


# ---------------------------------------------------------------- the dig: frozen ground, bones, snow clumps
def bone(d, x0, y0, x1, y1, w, col):
    d.line((x0, y0, x1, y1), fill=col, width=int(w))
    a = math.atan2(y1 - y0, x1 - x0)
    px, py = -math.sin(a) * w * 0.45, math.cos(a) * w * 0.45
    for x, y in ((x0, y0), (x1, y1)):
        for s in (1, -1):
            d.ellipse((x + s * px - w * 0.55, y + s * py - w * 0.55, x + s * px + w * 0.55, y + s * py + w * 0.55), fill=col)


def make_dig():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    W, H = 512 * SS, 256 * SS
    rng = np.random.RandomState(3)
    n = rng.rand(H // 16 + 1, W // 16 + 1)
    n = np.array(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    fine = rng.rand(H, W) * 0.15
    v = n * 0.7 + fine
    ground = np.stack([58 + 40 * v, 50 + 34 * v, 46 + 30 * v, np.full_like(v, 255)], -1).astype(np.uint8)
    img = Image.fromarray(ground, "RGBA")
    d = ImageDraw.Draw(img)
    rnd = random.Random(8)
    for _ in range(70):                                  # pebbles and frost
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 11) * SS
        g = rnd.randint(80, 130)
        d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=(g, g - 6, g - 10, 255))
        d.ellipse((x - r * 0.6, y - r * 0.7, x, y - r * 0.1), fill=(g + 40, g + 36, g + 30, 255))
    for _ in range(9):                                   # old bones, sunk in the dirt (the find goes in the middle)
        cx = rnd.choice((rnd.uniform(0.08, 0.32), rnd.uniform(0.68, 0.92))) * W
        cy = rnd.uniform(0.15, 0.85) * H
        a, L = rnd.uniform(0, 3.14), rnd.uniform(40, 90) * SS
        bone(d, cx - math.cos(a) * L / 2 + 3 * SS, cy - math.sin(a) * L / 2 + 3 * SS, cx + math.cos(a) * L / 2 + 3 * SS,
             cy + math.sin(a) * L / 2 + 3 * SS, 12 * SS, (40, 34, 30, 200))
        bone(d, cx - math.cos(a) * L / 2, cy - math.sin(a) * L / 2, cx + math.cos(a) * L / 2, cy + math.sin(a) * L / 2,
             12 * SS, (222, 212, 188, 255))
    # a dark hollow where the find lies
    hol = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hol).ellipse((W * 0.38, H * 0.22, W * 0.62, H * 0.78), fill=(20, 14, 10, 200))
    img = Image.alpha_composite(img, hol.filter(ImageFilter.GaussianBlur(18 * SS)))
    sheet.paste(down(img, (512, 256)), (0, 0))
    # snow clumps: soft-edged, lumpy, lit from the top left
    for k in range(4):
        S = 128 * SS
        yy, xx = np.mgrid[0:S, 0:S] / S - 0.5
        rr = np.hypot(xx, yy)
        rng2 = np.random.RandomState(50 + k)
        lump = np.array(Image.fromarray((rng2.rand(9, 9) * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC)) / 255.0
        alpha = np.clip((0.5 - rr - (lump - 0.5) * 0.18) / 0.12, 0, 1)
        lit = np.clip(0.82 + (-xx - yy) * 0.35 + (lump - 0.5) * 0.2, 0.55, 1.05)
        rgb = np.stack([235 * lit, 242 * lit, 252 * lit], -1).clip(0, 255)
        clump = np.concatenate([rgb, (alpha * 255)[..., None]], -1).astype(np.uint8)
        sheet.paste(down(Image.fromarray(clump, "RGBA"), 128), (k * 128, 256))
    save_tga(sheet, OUT / "dig.tga")


# ---------------------------------------------------------------- bits: chips, shards, puffs, sparkles
# ---------------------------------------------------------------- singing crystals (the tuning puzzle)
def crystal_mesh(seed, sides=6, h=1.0, r=0.32, tip=0.34):
    """a hexagonal crystal: a prism with a pointed cap, a little irregular"""
    rnd = random.Random(seed)
    ring = [(math.cos(a) * r * rnd.uniform(0.85, 1.1), math.sin(a) * r * rnd.uniform(0.85, 1.1))
            for a in (i / sides * 6.283 + 0.3 for i in range(sides))]
    V = [(x, -h / 2, z) for x, z in ring] + [(x * 0.92, h / 2, z * 0.92) for x, z in ring] + [(0, h / 2 + tip, 0), (0, -h / 2, 0)]
    V = np.array(V, float)
    F = []
    n = sides
    for i in range(n):
        j = (i + 1) % n
        F.append((i, j, n + j))
        F.append((i, n + j, n + i))
        F.append((n + i, n + j, 2 * n))            # the cap
        F.append((j, i, 2 * n + 1))                # the base
    return V, F


def make_tune():
    sheet = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    colours = [(200, 225, 255), (170, 120, 245), (90, 215, 200), (250, 190, 90)]   # root, fifth, octave, third
    for k, col in enumerate(colours):
        for lit in (0, 1):
            S = 256 * SS
            img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
            # a cluster: one tall crystal and two small ones at its foot
            # (dx, dy, scale, seed, spin, lean): the small ones splay out from the foot of the big one
            for (dx, dy, sc, seed, ry, lean) in ((-0.16, 0.24, 0.55, 3, 0.5, 0.55), (0.17, 0.25, 0.6, 5, -0.4, -0.5),
                                                (-0.05, 0.3, 0.38, 7, 0.9, 0.2), (0.0, 0.02, 1.0, 1 + k, 0.35, 0.05)):
                V, F = crystal_mesh(seed + 10 * k)
                V = V @ rot(0.18, ry, lean).T
                base = tuple(int(c * (1.0 if lit else 0.55)) for c in col)
                part = render(V, F, 256, 150 * sc, jitter_colour(base, seed, 10), alpha=235, spec=0.6 if lit else 0.25,
                              ambient=0.5 if lit else 0.35, diffuse=0.7, centre=(0.5 + dx, 0.5 + dy))
                img = Image.alpha_composite(img, part)
            if lit:
                glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
                ImageDraw.Draw(glow).ellipse((S * 0.25, S * 0.1, S * 0.75, S * 0.9), fill=col + (120,))
                img = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(SS * 22)), img)
            c = k + 4 * lit
            sheet.paste(down(img, 256), ((c % 4) * 256, (c // 4) * 256))
    save_tga(sheet, OUT / "tune.tga")


def make_bits():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    rnd = random.Random(2)
    S = 128 * SS
    for row, col in enumerate(((128, 116, 104), (190, 228, 250), (170, 100, 220))):
        for k in range(4):
            V, F = icosphere(1)
            V = lumpy(V, 70 + row * 4 + k, 0.4, (1, 0.6 if row == 1 else 0.8, 0.7)) @ rot(rnd.uniform(0, 3), rnd.uniform(0, 3)).T
            img = render(V, F, 128, 34 if row != 1 else 40, jitter_colour(col, k, 10), alpha=255 if row != 1 else 200,
                         spec=0.4 if row else 0.0)
            sheet.paste(down(img, 128), (k * 128, row * 128))
    # row 3: snow puff, star, glow, glint
    yy, xx = np.mgrid[0:S, 0:S] / S - 0.5
    rr = np.hypot(xx, yy)
    puff = np.zeros((S, S, 4))
    puff[..., :3] = 245
    puff[..., 3] = np.clip(1 - rr / 0.45, 0, 1) ** 1.6 * 230
    sheet.paste(down(Image.fromarray(puff.astype(np.uint8), "RGBA"), 128), (0, 384))
    star = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(star)
    c = S / 2
    for a in (0, 1.5708):
        pts = [(c + math.cos(a) * S * 0.48, c + math.sin(a) * S * 0.48), (c + math.cos(a + 1.5708) * S * 0.05, c + math.sin(a + 1.5708) * S * 0.05),
               (c - math.cos(a) * S * 0.48, c - math.sin(a) * S * 0.48), (c - math.cos(a + 1.5708) * S * 0.05, c - math.sin(a + 1.5708) * S * 0.05)]
        sd.polygon(pts, fill=(255, 255, 255, 255))
    glow = star.filter(ImageFilter.GaussianBlur(SS * 6))
    sheet.paste(down(Image.alpha_composite(glow, star), 128), (128, 384))
    soft = np.zeros((S, S, 4))
    soft[..., :3] = 255
    soft[..., 3] = np.clip(1 - rr / 0.5, 0, 1) ** 2.2 * 255
    sheet.paste(down(Image.fromarray(soft.astype(np.uint8), "RGBA"), 128), (256, 384))
    glint = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glint).ellipse((c - S * 0.08, c - S * 0.08, c + S * 0.08, c + S * 0.08), fill=(255, 255, 255, 255))
    sheet.paste(down(glint.filter(ImageFilter.GaussianBlur(SS * 3)), 128), (384, 384))
    save_tga(sheet, OUT / "bits.tga")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    make_geode()
    make_ice()
    make_runes()
    make_lock()
    make_dig()
    make_bits()
    make_tune()
    # a contact sheet to look at (not shipped)
    prev = Image.new("RGBA", (1024, 1024 + 512 + 512), (40, 36, 32, 255))
    y = 0
    for name in ("geode", "ice", "runes"):
        im = Image.open(OUT / f"{name}.tga")
        prev.alpha_composite(im, (0, y))
        y += im.size[1]
    prev.save(ROOT / "data" / "treat_sprites_preview.png")
    print("sprites ->", OUT)


if __name__ == "__main__":
    main()
