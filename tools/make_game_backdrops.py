"""Renders the treat minigames' backdrops: a scene behind each game's stage (DnDGames.lua BACKDROPS), so the pieces
sit on something - weathered planks, flagstones, a lake, a cliff face, a night sky - instead of a black void.

  backdrops1.tga ... backdrops4.tga   1024x1024, four 512x512 cells each (2 x 2). Each scene is painted at the stage's
                                      shape (4:3, 512x384) and stretched to the square cell: the stage squeezes it back.

Every scene is kept dark and low in contrast, with a vignette, so the game's own pieces stand out on it. Procedural:
layered value noise for grain, stone, water and bark.

Run: python tools/make_game_backdrops.py   (then copy addon/DnD to the client; new files need a client restart)
"""
import math
import random
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "addon" / "DnD" / "games"
SW, SH = 512, 384                     # a scene, at the stage's shape
CELL = 512

# the scenes, in sheet order: (sheet 1..4, cell 0..3) = divmod(index, 4)
SCENES = ["planks", "ironplate", "flagstones", "earth",
          "snow", "lake", "underwater", "nightsky",
          "cliff", "cellar", "leather", "forge",
          "bark", "hide", "carved", "workbench"]


# ---------------------------------------------------------------- noise
def value_noise(w, h, scale, seed):
    rng = np.random.default_rng(seed)
    gw, gh = int(w / scale) + 3, int(h / scale) + 3
    grid = rng.random((gh, gw))
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float64)
    x, y = xs / scale, ys / scale
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = grid[y0, x0], grid[y0, x0 + 1]
    c, d = grid[y0 + 1, x0], grid[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(w, h, scale, seed, octaves=5, gain=0.5):
    out, amp, total = np.zeros((h, w)), 1.0, 0.0
    for o in range(octaves):
        out += amp * value_noise(w, h, scale / (2 ** o), seed + o * 101)
        total += amp
        amp *= gain
    return out / total


def colorize(t, lo, hi):
    """t (0..1 array) -> an RGB array between two colours"""
    lo, hi = np.array(lo, float), np.array(hi, float)
    return lo + (hi - lo) * t[..., None]


def vignette(rgb, strength=0.55, dark=(6, 5, 4)):
    h, w = rgb.shape[:2]
    ys, xs = np.mgrid[0:h, 0:w]
    dx, dy = (xs - w / 2) / (w / 2), (ys - h / 2) / (h / 2)
    r = np.clip(np.sqrt(dx * dx * 0.9 + dy * dy * 1.1), 0, 1.6)
    k = np.clip((r - 0.45) / 1.0, 0, 1) ** 1.6 * strength
    return rgb * (1 - k[..., None]) + np.array(dark, float) * k[..., None]


def finish(rgb, dim=1.0):
    rgb = vignette(rgb * dim)
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")


# ---------------------------------------------------------------- the scenes
def planks():
    n = fbm(SW, SH, 90, 1)
    rgb = np.zeros((SH, SW, 3))
    ys, xs = np.mgrid[0:SH, 0:SW]
    rows = 5
    ph = SH / rows
    for i in range(rows):
        band = (ys >= i * ph) & (ys < (i + 1) * ph)
        # grain runs along the plank: long streaks, gently warped, stretched lengthwise
        stretch = np.asarray(Image.fromarray((fbm(SW // 8 + 2, SH, 40, 10 + i, 3) * 255).astype(np.uint8))
                             .resize((SW, SH), Image.BICUBIC)).astype(float) / 255
        grain = (np.sin(ys * 0.55 + stretch * 7 + i * 3) * 0.5 + 0.5) ** 4           # fine dark grain lines
        knots = np.clip((fbm(SW, SH, 22, 40 + i, 2) - 0.78) * 6, 0, 1)
        tone = 0.42 + 0.12 * n - 0.22 * grain - 0.18 * knots + (i % 2) * 0.05
        col = colorize(np.clip(tone, 0, 1), (38, 24, 14), (120, 82, 48))
        rgb[band] = col[band]
        edge = (np.abs(ys - (i + 1) * ph) < 1.6)
        rgb[edge] = (20, 12, 7)
    # nails at the plank ends
    img = finish(rgb, 0.78)
    d = ImageDraw.Draw(img)
    for i in range(rows):
        for x in (18, SW - 18):
            y = int((i + 0.5) * ph)
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(58, 54, 50))
    return img


def ironplate():
    n = fbm(SW, SH, 60, 2)
    rust = fbm(SW, SH, 40, 3, 4)
    t = 0.35 + 0.25 * n
    rgb = colorize(t, (28, 30, 32), (86, 90, 94))
    r = np.clip((rust - 0.55) * 3, 0, 1)
    rgb = rgb * (1 - r[..., None] * 0.6) + np.array([96, 50, 26]) * r[..., None] * 0.6
    img = finish(rgb, 0.85)
    d = ImageDraw.Draw(img)
    for x in range(24, SW, 116):                      # rivets along the plate's seams
        for y in (20, SH - 20):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(70, 72, 76), outline=(20, 20, 22))
    d.line([(0, SH // 2), (SW, SH // 2)], fill=(16, 16, 18), width=2)
    return img


def stone_tiles(seed, lo, hi, cols, rows, mortar):
    rgb = np.zeros((SH, SW, 3))
    rng = random.Random(seed)
    tw, th = SW / cols, SH / rows
    base = fbm(SW, SH, 70, seed)
    ys, xs = np.mgrid[0:SH, 0:SW]
    for r in range(rows):
        off = (r % 2) * tw / 2
        for c in range(-1, cols + 1):
            x0, y0 = c * tw + off, r * th
            m = (xs >= x0 + 2) & (xs < x0 + tw - 2) & (ys >= y0 + 2) & (ys < y0 + th - 2)
            shade = rng.uniform(-0.08, 0.08)
            col = colorize(np.clip(0.4 + 0.35 * base + shade, 0, 1), lo, hi)
            rgb[m] = col[m]
    gap = rgb.sum(axis=2) == 0
    rgb[gap] = mortar
    return rgb


def flagstones():
    return finish(stone_tiles(4, (34, 34, 36), (104, 102, 98), 5, 4, (14, 13, 12)), 0.8)


def earth():
    n = fbm(SW, SH, 80, 5)
    pebbles = fbm(SW, SH, 8, 6, 2)
    rgb = colorize(np.clip(0.3 + 0.4 * n, 0, 1), (34, 24, 15), (104, 78, 50))
    p = np.clip((pebbles - 0.72) * 6, 0, 1)
    rgb = rgb * (1 - p[..., None]) + np.array([120, 112, 100]) * p[..., None]
    return finish(rgb, 0.8)


def snow():
    n = fbm(SW, SH, 110, 7)
    sparkle = fbm(SW, SH, 4, 8, 1)
    rgb = colorize(np.clip(0.45 + 0.4 * n, 0, 1), (120, 132, 150), (220, 228, 240))
    s = np.clip((sparkle - 0.93) * 20, 0, 1)
    rgb = rgb + s[..., None] * 40
    return finish(rgb, 0.55)


def lake():
    ys, xs = np.mgrid[0:SH, 0:SW]
    n = fbm(SW, SH, 70, 9)
    ripple = np.sin(ys * 0.25 + fbm(SW, SH, 40, 10, 3) * 10) * 0.5 + 0.5
    t = np.clip(0.3 + 0.3 * n + 0.06 * ripple + ys / SH * 0.15, 0, 1)
    rgb = colorize(t, (8, 22, 34), (52, 98, 120))
    glint = np.clip((ripple - 0.97) * 20, 0, 1) * np.clip(1 - ys / SH * 1.3, 0, 1) * 0.6
    rgb = rgb + glint[..., None] * np.array([90, 110, 120])
    return finish(rgb, 0.85)


def underwater():
    ys, xs = np.mgrid[0:SH, 0:SW]
    n = fbm(SW, SH, 90, 11)
    caustic = np.abs(np.sin(xs * 0.06 + fbm(SW, SH, 30, 12, 3) * 8) * np.sin(ys * 0.05 + fbm(SW, SH, 30, 13, 3) * 8))
    depth = ys / SH
    t = np.clip(0.55 - depth * 0.45 + 0.2 * n, 0, 1)
    rgb = colorize(t, (2, 12, 20), (30, 92, 104))
    rgb = rgb + (caustic ** 6)[..., None] * np.array([40, 70, 70]) * (1 - depth)[..., None]
    sand = np.clip((depth - 0.8) * 5, 0, 1)
    rgb = rgb * (1 - sand[..., None]) + colorize(n, (40, 36, 24), (90, 80, 56)) * sand[..., None]
    return finish(rgb, 0.9)


def nightsky():
    ys, xs = np.mgrid[0:SH, 0:SW]
    t = ys / SH
    rgb = colorize(t, (4, 6, 18), (28, 22, 40))
    neb = fbm(SW, SH, 120, 14)
    rgb = rgb + np.clip(neb - 0.5, 0, 1)[..., None] * np.array([40, 26, 60])
    img = finish(rgb, 1.0)
    d = ImageDraw.Draw(img)
    rng = random.Random(15)
    for _ in range(160):                      # faint background stars (the game draws the real ones)
        x, y = rng.uniform(0, SW), rng.uniform(0, SH * 0.85)
        b = rng.randint(40, 110)
        d.point((x, y), fill=(b, b, b + 20))
    # the treeline
    pts = [(0, SH)] + [(x, SH - 30 - 18 * abs(math.sin(x * 0.05)) - rng.uniform(0, 14)) for x in range(0, SW + 8, 8)] + [(SW, SH)]
    d.polygon(pts, fill=(4, 5, 7))
    return img


def cliff():
    ys, xs = np.mgrid[0:SH, 0:SW]
    n = fbm(SW, SH, 60, 16)
    strata = np.sin(ys * 0.08 + fbm(SW, SH, 50, 17, 3) * 6) * 0.5 + 0.5
    rgb = colorize(np.clip(0.28 + 0.3 * n + 0.25 * strata, 0, 1), (30, 28, 26), (112, 104, 94))
    ledges = (np.sin(ys * 0.08 + fbm(SW, SH, 50, 17, 3) * 6) > 0.988)                 # thin dark ledge lines
    rgb[ledges] *= 0.7
    return finish(rgb, 0.8)


def cellar():
    rgb = stone_tiles(19, (22, 22, 24), (70, 66, 62), 6, 5, (8, 7, 6))
    grime = fbm(SW, SH, 50, 20)
    rgb = rgb * (0.6 + 0.5 * grime[..., None])
    img = finish(rgb, 0.7)
    d = ImageDraw.Draw(img)
    for cx, cy, s in ((0, 0, 1), (SW, 0, -1)):          # cobwebs in the top corners
        for k in range(6):
            a = math.radians(10 + k * 14)
            d.line([(cx, cy), (cx + s * math.cos(a) * 90, cy + math.sin(a) * 90)], fill=(70, 70, 72), width=1)
        for r in (25, 45, 65, 85):
            pts = [(cx + s * math.cos(math.radians(10 + k * 14)) * r, cy + math.sin(math.radians(10 + k * 14)) * r) for k in range(6)]
            d.line(pts, fill=(60, 60, 62), width=1)
    return img


def leather():
    n = fbm(SW, SH, 50, 21)
    pores = fbm(SW, SH, 3, 22, 1)
    rgb = colorize(np.clip(0.35 + 0.35 * n + (pores - 0.5) * 0.08, 0, 1), (40, 20, 12), (112, 64, 36))
    img = finish(rgb, 0.85)
    d = ImageDraw.Draw(img)
    for i in range(0, SW, 10):                           # a stitched border
        d.line([(i, 14), (i + 5, 14)], fill=(150, 120, 80), width=2)
        d.line([(i, SH - 14), (i + 5, SH - 14)], fill=(150, 120, 80), width=2)
    return img


def forge():
    rgb = stone_tiles(23, (36, 22, 18), (96, 50, 34), 7, 6, (10, 6, 4))
    ys, xs = np.mgrid[0:SH, 0:SW]
    glow = np.clip(1 - np.sqrt(((xs - SW / 2) / SW) ** 2 + ((ys - SH) / SH * 1.3) ** 2) * 1.6, 0, 1)
    rgb = rgb + glow[..., None] * np.array([150, 70, 20])
    return finish(rgb, 0.85)


def bark():
    ys, xs = np.mgrid[0:SH, 0:SW]
    n = fbm(SW, SH, 40, 24)
    ridges = np.abs(np.sin(xs * 0.07 + fbm(SW, SH, 60, 25, 3) * 9))
    rgb = colorize(np.clip(0.25 + 0.35 * n + 0.3 * ridges, 0, 1), (22, 16, 10), (96, 74, 50))
    moss = np.clip((fbm(SW, SH, 70, 26) - 0.6) * 4, 0, 1)
    rgb = rgb * (1 - moss[..., None] * 0.5) + np.array([50, 70, 30]) * moss[..., None] * 0.5
    return finish(rgb, 0.8)


def hide():
    n = fbm(SW, SH, 90, 27)
    rgb = colorize(np.clip(0.4 + 0.35 * n, 0, 1), (60, 44, 30), (150, 124, 92))
    img = finish(rgb, 0.7)
    d = ImageDraw.Draw(img)
    for x in range(0, SW, 64):                           # painted tribal bands
        d.line([(x + 8, 30), (x + 40, 30)], fill=(110, 50, 30), width=4)
        d.line([(x + 8, SH - 30), (x + 40, SH - 30)], fill=(110, 50, 30), width=4)
    return img


def carved():
    rgb = stone_tiles(28, (40, 40, 44), (100, 100, 108), 3, 3, (12, 12, 14))
    img = finish(rgb, 0.8)
    d = ImageDraw.Draw(img)
    rng = random.Random(29)
    for _ in range(40):                                  # worn glyphs cut into the stone
        x, y = rng.uniform(20, SW - 20), rng.uniform(20, SH - 20)
        s = rng.uniform(5, 10)
        k = rng.randint(0, 3)
        c = (46, 46, 52)
        if k == 0:
            d.line([(x, y - s), (x, y + s)], fill=c, width=2)
            d.line([(x - s * 0.6, y), (x + s * 0.6, y - s * 0.5)], fill=c, width=2)
        elif k == 1:
            d.polygon([(x, y - s), (x + s, y + s), (x - s, y + s)], outline=c)
        elif k == 2:
            d.ellipse([x - s * 0.7, y - s * 0.7, x + s * 0.7, y + s * 0.7], outline=c, width=2)
        else:
            d.line([(x - s, y - s), (x + s, y + s)], fill=c, width=2)
            d.line([(x + s, y - s), (x - s, y + s)], fill=c, width=2)
    return img


def workbench():
    img = planks().convert("RGB")
    rgb = np.asarray(img).astype(float)
    n = fbm(SW, SH, 30, 30)
    stains = np.clip((n - 0.62) * 4, 0, 1)
    rgb = rgb * (1 - stains[..., None] * 0.35)
    img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(img)
    rng = random.Random(31)
    for _ in range(14):                                  # scratches and a stray tool-ring
        x, y = rng.uniform(0, SW), rng.uniform(0, SH)
        a = rng.uniform(0, math.pi)
        d.line([(x, y), (x + math.cos(a) * 30, y + math.sin(a) * 8)], fill=(60, 40, 24), width=1)
    d.ellipse([SW - 120, 40, SW - 70, 90], outline=(50, 32, 18), width=3)
    return img


# ---------------------------------------------------------------- output
def save_tga(img, path):
    """24-bit uncompressed TGA, origin top-left (WoW 3.3.5 reads it; no alpha needed for a backdrop)"""
    img = img.convert("RGB")
    w, h = img.size
    a = np.asarray(img)[:, :, [2, 1, 0]]
    with open(path, "wb") as f:
        f.write(struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 24, 0x20))
        f.write(a.tobytes())


def main():
    painters = globals()
    for sheet in range(4):
        big = Image.new("RGB", (CELL * 2, CELL * 2))
        for cell in range(4):
            name = SCENES[sheet * 4 + cell]
            scene = painters[name]().filter(ImageFilter.GaussianBlur(0.6))
            big.paste(scene.resize((CELL, CELL), Image.LANCZOS), ((cell % 2) * CELL, (cell // 2) * CELL))
        p = OUT / f"backdrops{sheet + 1}.tga"
        save_tga(big, p)
        print(p)


if __name__ == "__main__":
    main()
