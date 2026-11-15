"""Renders kit5.tga: better art for the older minigames (the third polish pass). 1024x1024, 8 x 8 cells of 128 px,
painted at 4x and downsampled, with make_treat_sprites4.py's helpers.

  crates    0 a crate two long, lying   1 three long, lying   2 two long, standing   3 three long, standing
            4 the chest (two long, lying)   5 a floorboard square of the yard   6 the way out (a lit doorway, standing)
            - each crate is painted at its own proportions, then squeezed into the square cell, so that drawn at its
              real size (DnDGames3.lua) it comes out right
  floor     8 a stone not yet stepped on (raised, carved)   9 a stone stepped on, safe (sunk, worn)
            10 a sprung plate (cracked, spikes)   11 a chalk cross (a marked trap)
  mirror    12 a bronze mirror on a stand, turned "/" (flip it for "\\")   13 a carved floor tile
  pairs     14 a tile face down (carved wood, a knot)   15 a tile face up (linen in a wooden rim)
  pour      16 a glass vial, corked (clear inside: the liquid is drawn behind it)
  dye       17 a cloth swatch (white: tinted in the game)   18 a bowl (its rim and sides; the dye is 19 drawn under it)
            19 the dye in the bowl (white, a sheen: tinted)

Run: python tools/make_treat_sprites5.py   (a new file needs a client restart)
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import make_treat_sprites as base
from make_treat_sprites import OUT, down, save_tga
from make_treat_sprites4 import C, S, blur, canvas, lit, outline, over, shadow


# ---------------------------------------------------------------- crates
def planks(w, h, seed, base_col=(150, 108, 64), horizontal=True):
    """a crate face w x h (painted px): planks, a frame, corner irons and nails"""
    rnd = random.Random(seed)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n = max(2, round((h if horizontal else w) / 110))
    for k in range(n):
        v = rnd.randint(-14, 14)
        col = tuple(max(0, min(255, c + v)) for c in base_col) + (255,)
        if horizontal:
            y0, y1 = h * k / n, h * (k + 1) / n
            d.rectangle([0, y0, w, y1], fill=col)
            for _ in range(int(w / 30)):                                          # grain
                y = rnd.uniform(y0 + 6, y1 - 6)
                d.line([(rnd.uniform(0, w), y), (rnd.uniform(0, w), y + rnd.uniform(-3, 3))], fill=tuple(c - 22 for c in col[:3]) + (255,), width=3)
            d.line([(0, y1), (w, y1)], fill=(60, 40, 22, 255), width=6)
        else:
            x0, x1 = w * k / n, w * (k + 1) / n
            d.rectangle([x0, 0, x1, h], fill=col)
            for _ in range(int(h / 30)):
                x = rnd.uniform(x0 + 6, x1 - 6)
                d.line([(x, rnd.uniform(0, h)), (x + rnd.uniform(-3, 3), rnd.uniform(0, h))], fill=tuple(c - 22 for c in col[:3]) + (255,), width=3)
            d.line([(x1, 0), (x1, h)], fill=(60, 40, 22, 255), width=6)
    f = 30                                                                         # the frame
    frame = tuple(c - 30 for c in base_col) + (255,)
    for box in ([0, 0, w, f], [0, h - f, w, h], [0, 0, f, h], [w - f, 0, w, h]):
        d.rectangle(box, fill=frame)
    if horizontal:                                                                 # a brace across
        d.line([(f, h - f), (w - f, f)], fill=frame, width=26)
    else:
        d.line([(f, f), (w - f, h - f)], fill=frame, width=26)
    for (x, y) in ((0, 0), (w - 46, 0), (0, h - 46), (w - 46, h - 46)):          # corner irons
        d.rectangle([x, y, x + 46, y + 46], fill=(70, 70, 76, 255))
        d.ellipse([x + 16, y + 16, x + 30, y + 30], fill=(140, 140, 146, 255))
    d.rectangle([0, 0, w - 1, h - 1], outline=(36, 24, 14, 255), width=8)
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))                                   # top-left light, bottom-right shade
    ImageDraw.Draw(hl).rectangle([0, 0, w, 14], fill=(255, 240, 210, 70))
    ImageDraw.Draw(hl).rectangle([0, 0, 14, h], fill=(255, 240, 210, 50))
    ImageDraw.Draw(hl).rectangle([0, h - 14, w, h], fill=(0, 0, 0, 90))
    ImageDraw.Draw(hl).rectangle([w - 14, 0, w, h], fill=(0, 0, 0, 70))
    im.alpha_composite(hl)
    return im


def chest(w, h):
    im = planks(w, h, 4, (128, 70, 40))
    d = ImageDraw.Draw(im)
    for x in (w * 0.22, w * 0.78):                                                 # iron bands
        d.rectangle([x - 18, 0, x + 18, h], fill=(176, 140, 60, 255))
        d.line([(x - 18, 0), (x - 18, h)], fill=(110, 84, 30, 255), width=4)
    d.rectangle([w / 2 - 34, h / 2 - 40, w / 2 + 34, h / 2 + 40], fill=(200, 164, 70, 255), outline=(110, 84, 30, 255), width=6)
    d.ellipse([w / 2 - 10, h / 2 - 16, w / 2 + 10, h / 2 + 4], fill=(30, 20, 10, 255))
    d.rectangle([w / 2 - 4, h / 2, w / 2 + 4, h / 2 + 22], fill=(30, 20, 10, 255))
    return im


def squeeze(im):
    """painted at its own proportions -> the square cell (the game stretches it back)"""
    return im.resize((S, S), Image.LANCZOS)


def crate_cell(cw, ch, seed, horizontal):
    u = 128                                                                        # painted px per grid square
    return squeeze(planks(cw * u * 2, ch * u * 2, seed, horizontal=horizontal))


def yard():
    im = Image.new("RGBA", (S, S), (70, 52, 34, 255))
    d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    for k in range(4):
        y0 = S * k / 4
        v = rnd.randint(-8, 8)
        d.rectangle([0, y0, S, y0 + S / 4], fill=(70 + v, 52 + v, 34 + v, 255))
        d.line([(0, y0), (S, y0)], fill=(36, 26, 16, 255), width=8)
        for _ in range(12):
            y = y0 + rnd.uniform(8, S / 4 - 8)
            d.line([(rnd.uniform(0, S), y), (rnd.uniform(0, S), y)], fill=(60 + v, 44 + v, 28 + v, 255), width=3)
    for _ in range(40):                                                            # sawdust and grit
        x, y = rnd.uniform(0, S), rnd.uniform(0, S)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(150, 120, 80, 120))
    return im


def doorway():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rectangle([S * 0.3, 0, S * 0.7, S], fill=(255, 220, 140, 255))
    glow = canvas()
    ImageDraw.Draw(glow).rectangle([S * 0.1, 0, S * 0.9, S], fill=(255, 200, 100, 140))
    im = over(blur(glow, 40), im)
    d = ImageDraw.Draw(im)
    d.rectangle([S * 0.24, 0, S * 0.32, S], fill=(60, 40, 22, 255))               # the jambs
    d.rectangle([S * 0.68, 0, S * 0.76, S], fill=(60, 40, 22, 255))
    return im


# ---------------------------------------------------------------- the trapped floor
def stone(seed, raised=True, cracked=False):
    rnd = random.Random(seed)
    im = canvas()
    d = ImageDraw.Draw(im)
    m = S * 0.04
    base_col = (112, 106, 98) if raised else (156, 146, 128)
    d.rectangle([m, m, S - m, S - m], fill=base_col + (255,))
    for _ in range(260):                                                           # the stone's grain
        x, y = rnd.uniform(m, S - m), rnd.uniform(m, S - m)
        v = rnd.randint(-16, 16)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=tuple(c + v for c in base_col) + (255,))
    bev = 26 if raised else 14
    light, dark = (255, 250, 235, 90 if raised else 40), (0, 0, 0, 120 if raised else 70)
    if not raised:                                                                 # sunk: the shade falls the other way
        light, dark = (0, 0, 0, 90), (255, 250, 235, 50)
    d.polygon([(m, m), (S - m, m), (S - m - bev, m + bev), (m + bev, m + bev)], fill=light)
    d.polygon([(m, m), (m + bev, m + bev), (m + bev, S - m - bev), (m, S - m)], fill=light)
    d.polygon([(S - m, S - m), (m, S - m), (m + bev, S - m - bev), (S - m - bev, S - m - bev)], fill=dark)
    d.polygon([(S - m, S - m), (S - m - bev, S - m - bev), (S - m - bev, m + bev), (S - m, m)], fill=dark)
    if raised:                                                                     # a faint carved ring
        d.ellipse([S * 0.3, S * 0.3, S * 0.7, S * 0.7], outline=(90, 84, 78, 255), width=8)
    else:                                                                          # worn smooth in the middle
        wear = canvas()
        ImageDraw.Draw(wear).ellipse([S * 0.25, S * 0.25, S * 0.75, S * 0.75], fill=(255, 245, 220, 50))
        im.alpha_composite(blur(wear, 30))
    if cracked:
        d = ImageDraw.Draw(im)
        d.rectangle([m + bev, m + bev, S - m - bev, S - m - bev], fill=(40, 22, 18, 255))  # dropped away
        for k in range(9):                                                         # spikes, seen from above
            x, y = S * (0.3 + (k % 3) * 0.2), S * (0.3 + (k // 3) * 0.2)
            d.polygon([(x, y - 26), (x + 18, y + 14), (x - 18, y + 14)], fill=(170, 170, 176, 255))
            d.polygon([(x, y - 26), (x + 18, y + 14), (x, y + 4)], fill=(120, 120, 128, 255))
        for k in range(5):                                                         # cracks in the rim
            a = rnd.uniform(0, 2 * math.pi)
            d.line([(S / 2 + math.cos(a) * S * 0.3, S / 2 + math.sin(a) * S * 0.3),
                    (S / 2 + math.cos(a) * S * 0.48, S / 2 + math.sin(a) * S * 0.48)], fill=(30, 20, 16, 255), width=6)
    return im


def chalk_cross():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(11)
    for (a, b) in (((0.25, 0.25), (0.75, 0.75)), ((0.75, 0.25), (0.25, 0.75))):
        for k in range(4):                                                         # rough strokes
            o = [rnd.uniform(-12, 12) for _ in range(4)]
            d.line([(S * a[0] + o[0], S * a[1] + o[1]), (S * b[0] + o[2], S * b[1] + o[3])], fill=(250, 90, 70, 200), width=22)
    return blur(im, 3)


# ---------------------------------------------------------------- the sunbeam
def mirror():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.3, S * 0.3, S * 0.7, S * 0.7], fill=(70, 50, 30, 255))      # the stand's foot
    w = 40                                                                         # the glass, "/" - bottom left to top right
    a, b = (S * 0.14, S * 0.86), (S * 0.86, S * 0.14)
    nx, ny = 0.7071, 0.7071
    pts = [(a[0] - nx * w, a[1] - ny * w), (b[0] - nx * w, b[1] - ny * w), (b[0] + nx * w, b[1] + ny * w), (a[0] + nx * w, a[1] + ny * w)]
    d.polygon(pts, fill=(176, 130, 60, 255))                                       # bronze frame
    w2 = 24
    pts2 = [(a[0] + 20 - nx * w2, a[1] - 20 - ny * w2), (b[0] - 20 - nx * w2, b[1] + 20 - ny * w2),
            (b[0] - 20 + nx * w2, b[1] + 20 + ny * w2), (a[0] + 20 + nx * w2, a[1] - 20 + ny * w2)]
    d.polygon(pts2, fill=(210, 226, 236, 255))                                     # the glass
    d.line([(a[0] + 40, a[1] - 52), (b[0] - 52, b[1] + 40)], fill=(255, 255, 255, 255), width=8)   # a gleam
    return over(shadow(S * 0.7, S * 0.3, 110, (0.55, 0.6), 14), outline(im, (50, 34, 16), 5))


def carved_tile():
    im = stone(13, raised=True)
    d = ImageDraw.Draw(im)
    d.rectangle([S * 0.18, S * 0.18, S * 0.82, S * 0.82], outline=(92, 86, 80, 255), width=6)
    return im


# ---------------------------------------------------------------- the turned tiles
def tile_back():
    im = canvas()
    d = ImageDraw.Draw(im)
    m = S * 0.05
    d.rounded_rectangle([m, m, S - m, S - m], radius=40, fill=(122, 84, 46, 255), outline=(70, 46, 24, 255), width=12)
    rnd = random.Random(14)
    for _ in range(14):
        y = rnd.uniform(m + 20, S - m - 20)
        d.line([(m + 20, y), (S - m - 20, y + rnd.uniform(-8, 8))], fill=(108, 72, 38, 255), width=4)
    cx, cy, r = S / 2, S / 2, S * 0.24                                             # an interlaced knot, carved
    for k in range(4):
        a = k * math.pi / 2
        d.ellipse([cx + math.cos(a) * r * 0.55 - r * 0.55, cy + math.sin(a) * r * 0.55 - r * 0.55,
                   cx + math.cos(a) * r * 0.55 + r * 0.55, cy + math.sin(a) * r * 0.55 + r * 0.55], outline=(214, 170, 90, 255), width=12)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(214, 170, 90, 255))
    return over(shadow(S * 0.9, S * 0.9, 110, (0.53, 0.55), 16), lit(im))


def tile_face():
    im = canvas()
    d = ImageDraw.Draw(im)
    m = S * 0.05
    d.rounded_rectangle([m, m, S - m, S - m], radius=40, fill=(122, 84, 46, 255), outline=(70, 46, 24, 255), width=12)
    d.rounded_rectangle([m + 34, m + 34, S - m - 34, S - m - 34], radius=20, fill=(226, 214, 186, 255))
    rnd = random.Random(15)
    for _ in range(80):                                                            # the linen's weave
        x = rnd.uniform(m + 40, S - m - 40)
        d.line([(x, m + 40), (x, S - m - 40)], fill=(214, 200, 170, 255), width=2)
    return over(shadow(S * 0.9, S * 0.9, 110, (0.53, 0.55), 16), lit(im, (255, 255, 240, 40)))


# ---------------------------------------------------------------- the vial
def vial():
    im = canvas()
    d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = S * 0.36, S * 0.64, S * 0.14, S * 0.95
    d.rounded_rectangle([x0, y0, x1, y1], radius=(x1 - x0) / 2, outline=(220, 236, 244, 230), width=10)   # the glass
    d.rounded_rectangle([x0 + 10, y0 + 10, x1 - 10, y1 - 10], radius=(x1 - x0) / 2 - 10, fill=(200, 230, 255, 26))
    d.line([(x0 + 22, y0 + 60), (x0 + 22, y1 - 70)], fill=(255, 255, 255, 150), width=10)  # a long highlight
    d.line([(x1 - 20, y0 + 90), (x1 - 20, y0 + 200)], fill=(255, 255, 255, 90), width=6)
    d.rectangle([x0 - 10, y0 - 14, x1 + 10, y0 + 14], fill=(206, 226, 236, 240))   # the lip
    d.rounded_rectangle([x0 + 8, S * 0.04, x1 - 8, y0], radius=10, fill=(150, 104, 62, 255))   # the cork
    for k in range(4):                                                             # measure lines up the side
        y = y1 - (y1 - y0) * (k + 1) / 5
        d.line([(x1 - 30, y), (x1 - 10, y)], fill=(230, 240, 250, 140), width=4)
    return im


# ---------------------------------------------------------------- the dyer's box
def swatch():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(17)
    pts = []                                                                       # a frayed square of cloth
    for k in range(40):
        t = k / 40
        side = int(t * 4)
        f = t * 4 - side
        x, y = [(f, 0), (1, f), (1 - f, 1), (0, 1 - f)][side]
        pts.append((S * (0.08 + 0.84 * x) + rnd.uniform(-8, 8), S * (0.12 + 0.76 * y) + rnd.uniform(-8, 8)))
    d.polygon(pts, fill=(250, 250, 250, 255))
    for k in range(0, S, 14):                                                      # the weave
        d.line([(k, 0), (k, S)], fill=(228, 228, 228, 255), width=3)
        d.line([(0, k), (S, k)], fill=(236, 236, 236, 255), width=2)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    im.putalpha(mask)
    fold = canvas()
    ImageDraw.Draw(fold).polygon([(S * 0.6, S * 0.12), (S * 0.92, S * 0.12), (S * 0.92, S * 0.44)], fill=(0, 0, 0, 60))
    im.alpha_composite(Image.composite(blur(fold, 10), canvas(), mask))
    return over(shadow(S * 0.86, S * 0.8, 110, (0.53, 0.55), 18), im)


def bowl():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx = S / 2
    d.chord([S * 0.06, S * 0.2, S * 0.94, S * 0.98], 0, 180, fill=(196, 176, 150, 255))   # the bowl's side
    d.ellipse([S * 0.06, S * 0.2, S * 0.94, S * 0.6], fill=(0, 0, 0, 0))
    hole = Image.new("L", (S, S), 255)
    ImageDraw.Draw(hole).ellipse([S * 0.1, S * 0.24, S * 0.9, S * 0.56], fill=0)     # (the dye shows through here)
    d.ellipse([S * 0.06, S * 0.2, S * 0.94, S * 0.6], outline=(226, 210, 186, 255), width=20)  # the rim
    im.putalpha(Image.fromarray(np.minimum(np.array(im.split()[3]), np.array(hole))))
    band = canvas()
    ImageDraw.Draw(band).chord([S * 0.06, S * 0.3, S * 0.94, S * 0.98], 20, 160, outline=(90, 110, 160, 255), width=10)
    im.alpha_composite(Image.composite(band, canvas(), im.split()[3]))
    return over(shadow(S * 0.8, S * 0.2, 120, (0.5, 0.92), 12), lit(im))


def dye():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.1, S * 0.24, S * 0.9, S * 0.56], fill=(255, 255, 255, 255))
    sh = canvas()
    ImageDraw.Draw(sh).ellipse([S * 0.1, S * 0.24, S * 0.9, S * 0.42], fill=(0, 0, 0, 70))       # the rim's shadow on it
    im.alpha_composite(Image.composite(blur(sh, 12), canvas(), im.split()[3]))
    gl = canvas()
    ImageDraw.Draw(gl).ellipse([S * 0.5, S * 0.42, S * 0.74, S * 0.5], fill=(255, 255, 255, 160))  # a sheen
    im.alpha_composite(blur(gl, 8))
    return im


def main():
    cells = {
        0: lambda: crate_cell(2, 1, 1, True), 1: lambda: crate_cell(3, 1, 2, True),
        2: lambda: crate_cell(1, 2, 3, False), 3: lambda: crate_cell(1, 3, 6, False),
        4: lambda: squeeze(chest(2 * 256, 256)), 5: yard, 6: doorway,
        8: lambda: stone(8), 9: lambda: stone(9, raised=False), 10: lambda: stone(10, cracked=True), 11: chalk_cross,
        12: mirror, 13: carved_tile, 14: tile_back, 15: tile_face, 16: vial, 17: swatch, 18: bowl, 19: dye,
    }
    sheet = Image.new("RGBA", (C * 8, C * 8), (0, 0, 0, 0))
    for k, fn in cells.items():
        sheet.alpha_composite(down(fn(), C), ((k % 8) * C, (k // 8) * C))
    p = OUT / "kit5.tga"
    save_tga(sheet, p)
    print(p)


if __name__ == "__main__":
    main()
