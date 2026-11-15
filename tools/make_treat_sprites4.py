"""Renders kit4.tga: proper sprites for the minigames that were drawn with placeholders (the fishing float, the climb's
holds, the rats, the trail's prints). 1024x1024, 8 x 8 cells of 128 px, painted at 4x and downsampled, in the style of
make_treat_sprites.py (whose meshes and shading it borrows).

  fishing   0 the float (red over white, a quill stem)   1 a ripple ring   2 a fish's shadow   3 a lily pad
            4 a water lily   5 reeds and a cattail   6 the rod (butt bottom-left, tip top-right)   7 a glint on the water
  climb     8 9 10 three handholds (craggy rock that juts out, lit from the top left)   11 the climber's chalked hand
            12 a piton with its ring   13 rope, hanging (tiles top to bottom)   14 a puff of chalk
  rats      16 a burrow (the hole, an earth rim)   17 a rat, side on, facing right   18 a gold ring   19 straw
  trail     20 boot   21 bear   22 wolf   23 lynx   24 deer   25 boar   26 bird   27 kobold - each pressed into snow
            (DnDGames2.lua PRINT_FAMILY groups the look-alikes: paws, hooves, feet, the bird)

Run: python tools/make_treat_sprites4.py   (then copy addon/DnD to the client; a new file needs a client restart)
"""
import math
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import make_treat_sprites as base
from make_treat_sprites import OUT, down, icosphere, lumpy, render, rot, save_tga

C = 128                 # a cell
S = C * base.SS         # a cell, painted


def canvas():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def blur(img, r):
    return img.filter(ImageFilter.GaussianBlur(r))


def shadow(w, h, alpha=110, at=(0.5, 0.62), r=18):
    """a soft dark ellipse - what a thing casts on the surface under it"""
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S * at[0], S * at[1]
    d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(0, 0, 0, alpha))
    return blur(im, r)


def over(*layers):
    out = canvas()
    for l in layers:
        out.alpha_composite(l)
    return out


# ---------------------------------------------------------------- fishing
def bobber():
    V, F = icosphere(3)
    V = V * np.array([1.0, 1.15, 1.0])

    def colour(i, n):
        P = V[list(F[i])]
        return (205, 40, 32) if P[:, 1].mean() > -0.05 else (238, 232, 218)
    body = render(V, F, C, 30, colour, centre=(0.5, 0.56), spec=0.35)
    d = ImageDraw.Draw(body)
    cx = S * 0.5
    d.rounded_rectangle([cx - 7, S * 0.18, cx + 7, S * 0.42], radius=6, fill=(70, 46, 28, 255))     # the quill stem
    d.ellipse([cx - 9, S * 0.15, cx + 9, S * 0.21], fill=(205, 40, 32, 255))
    d.rectangle([cx - 68, S * 0.555, cx + 68, S * 0.575], fill=(30, 20, 18, 255))                 # the painted band
    return over(shadow(170, 50, 90, (0.5, 0.86), 14), body)


def ripple():
    im = canvas()
    d = ImageDraw.Draw(im)
    for r, a in ((210, 150), (150, 90)):
        d.ellipse([S / 2 - r, S / 2 - r * 0.38, S / 2 + r, S / 2 + r * 0.38], outline=(220, 240, 255, a), width=7)
    return blur(im, 3)


def fish_shadow():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.18, S * 0.4, S * 0.76, S * 0.6], fill=(6, 14, 22, 170))
    d.polygon([(S * 0.74, S * 0.5), (S * 0.92, S * 0.38), (S * 0.9, S * 0.62)], fill=(6, 14, 22, 170))   # the tail
    d.polygon([(S * 0.42, S * 0.42), (S * 0.52, S * 0.3), (S * 0.56, S * 0.43)], fill=(6, 14, 22, 150))  # a fin
    return blur(im, 10)


def lily_pad():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.4
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=(52, 104, 46, 255))
    d.polygon([(cx, cy), (cx + r, cy - r * 0.2), (cx + r, cy + r * 0.12)], fill=(0, 0, 0, 0))     # the notch
    for k in range(9):                                                                          # veins
        a = math.radians(-160 + k * 36)
        d.line([(cx, cy), (cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.55)], fill=(78, 140, 64, 255), width=5)
    hl = canvas()
    ImageDraw.Draw(hl).ellipse([cx - r * 0.8, cy - r * 0.55, cx + r * 0.1, cy - r * 0.05], fill=(255, 255, 220, 40))
    im.alpha_composite(blur(hl, 14))
    return over(shadow(S * 0.82, S * 0.5, 80, (0.52, 0.56), 10), im)


def water_lily():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S * 0.55
    for k in range(10):
        a = math.radians(k * 36 + (18 if k % 2 else 0))
        l = S * (0.3 if k % 2 else 0.24)
        tip = (cx + math.cos(a) * l, cy + math.sin(a) * l * 0.55 - S * 0.04)
        side = (math.cos(a + 1.57) * S * 0.07, math.sin(a + 1.57) * S * 0.04)
        d.polygon([(cx + side[0], cy + side[1]), tip, (cx - side[0], cy - side[1])],
                  fill=(240, 196, 214, 255) if k % 2 else (226, 160, 190, 255), outline=(170, 100, 130, 255))
    d.ellipse([cx - 22, cy - 26, cx + 22, cy + 6], fill=(250, 210, 80, 255))
    return over(shadow(S * 0.6, S * 0.3, 70, (0.5, 0.66), 10), im)


def reeds():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(5)
    for k in range(9):
        x0 = S * (0.2 + k * 0.07) + rnd.uniform(-10, 10)
        lean = rnd.uniform(-60, 60)
        top = S * rnd.uniform(0.08, 0.3)
        col = (70 + rnd.randint(-10, 10), 96 + rnd.randint(-10, 14), 44, 255)
        d.line([(x0, S), (x0 + lean * 0.5, (S + top) / 2), (x0 + lean, top)], fill=col, width=rnd.randint(8, 13), joint="curve")
        if k % 3 == 1:                                       # a cattail head
            d.rounded_rectangle([x0 + lean - 12, top + 10, x0 + lean + 12, top + 90], radius=12, fill=(96, 58, 32, 255))
    return im


def rod():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.line([(S * 0.08, S * 0.95), (S * 0.92, S * 0.08)], fill=(84, 54, 30, 255), width=26)          # the rod
    d.line([(S * 0.5, S * 0.52), (S * 0.92, S * 0.08)], fill=(116, 78, 44, 255), width=12)          # the thin end
    for t in (0.35, 0.55, 0.75):                                                                    # line guides
        x, y = S * (0.08 + 0.84 * t), S * (0.95 - 0.87 * t)
        d.ellipse([x - 14, y - 14, x + 14, y + 14], outline=(200, 190, 170, 255), width=5)
    d.ellipse([S * 0.14 - 46, S * 0.84 - 46, S * 0.14 + 46, S * 0.84 + 46], fill=(120, 112, 100, 255),
              outline=(60, 54, 48, 255), width=8)                                                    # the reel
    d.line([(S * 0.14, S * 0.84), (S * 0.14 + 38, S * 0.84 + 20)], fill=(60, 54, 48, 255), width=10)
    return im


def glint():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.3, S * 0.46, S * 0.7, S * 0.54], fill=(255, 255, 255, 200))
    return blur(im, 12)


# ---------------------------------------------------------------- climb
def handhold(seed):
    V, F = icosphere(3)
    V = lumpy(V, seed, 0.38, (1.25, 0.6, 0.9)) @ rot(0.55, 0, 0).T
    rnd = random.Random(seed)

    def colour(i, n):
        d = rnd.randint(-10, 10)
        return (124 + d, 110 + d, 94 + d)
    rock = render(V, F, C, 32, colour, centre=(0.5, 0.48), spec=0.05)
    # chalk where hands have been
    ch = canvas()
    ImageDraw.Draw(ch).ellipse([S * 0.34, S * 0.3, S * 0.66, S * 0.42], fill=(240, 236, 228, 70))
    rock.alpha_composite(blur(ch, 10))
    return over(shadow(S * 0.66, S * 0.22, 140, (0.52, 0.66), 14), rock)


def chalk_hand():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.5, S * 0.6
    skin = (196, 150, 112, 255)
    d.ellipse([cx - 70, cy - 60, cx + 70, cy + 80], fill=skin)                                   # the palm
    for k, (dx, ln) in enumerate(((-54, 110), (-18, 140), (18, 136), (52, 108))):                # four fingers, reaching up
        d.rounded_rectangle([cx + dx - 17, cy - 40 - ln, cx + dx + 17, cy - 30], radius=17, fill=skin)
    d.rounded_rectangle([cx + 56, cy - 10, cx + 120, cy + 22], radius=16, fill=skin)             # the thumb
    hl = canvas()
    ImageDraw.Draw(hl).ellipse([cx - 80, cy - 170, cx + 70, cy - 30], fill=(250, 248, 244, 120))  # chalk on the fingers
    im.alpha_composite(Image.composite(blur(hl, 18), canvas(), im.split()[3]))
    edge = ImageChops.subtract(im.split()[3], blur(im, 6).split()[3])
    outline = Image.new("RGBA", (S, S), (80, 50, 34, 255))
    outline.putalpha(edge.point(lambda v: min(255, v * 3)))
    return over(shadow(S * 0.5, S * 0.2, 100, (0.52, 0.86), 12), im, outline)


def piton():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.polygon([(S * 0.2, S * 0.48), (S * 0.62, S * 0.44), (S * 0.62, S * 0.54)], fill=(150, 152, 158, 255))
    d.rectangle([S * 0.6, S * 0.4, S * 0.66, S * 0.58], fill=(110, 112, 118, 255))
    d.ellipse([S * 0.62, S * 0.36, S * 0.86, S * 0.62], outline=(180, 180, 186, 255), width=16)
    return over(shadow(S * 0.6, S * 0.12, 90, (0.55, 0.6), 8), im)


def rope():
    im = canvas()
    d = ImageDraw.Draw(im)
    for y in range(-40, S + 40, 44):                                                            # twisted strands
        d.line([(S * 0.42, y), (S * 0.58, y + 44)], fill=(168, 132, 82, 255), width=22)
        d.line([(S * 0.42, y + 6), (S * 0.58, y + 50)], fill=(120, 90, 54, 255), width=6)
    return im


def chalk_puff():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(14)
    for _ in range(14):
        x, y, r = S / 2 + rnd.uniform(-120, 120), S / 2 + rnd.uniform(-80, 80), rnd.uniform(40, 90)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(246, 244, 238, 60))
    return blur(im, 20)


# ---------------------------------------------------------------- rats
def burrow():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S * 0.55
    d.ellipse([cx - 220, cy - 110, cx + 220, cy + 150], fill=(70, 50, 32, 255))                 # the earth thrown out
    rnd = random.Random(16)
    for _ in range(40):                                                                          # clods and pebbles
        x, y, r = cx + rnd.uniform(-210, 210), cy + rnd.uniform(-60, 140), rnd.uniform(8, 22)
        c = rnd.choice([(92, 66, 42), (58, 42, 26), (110, 104, 96)])
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=c + (255,))
    d.ellipse([cx - 140, cy - 90, cx + 140, cy + 70], fill=(10, 7, 5, 255))                     # the hole
    inner = canvas()
    ImageDraw.Draw(inner).ellipse([cx - 120, cy - 60, cx + 120, cy + 70], fill=(0, 0, 0, 255))
    im.alpha_composite(blur(inner, 16))
    return blur(im, 1.2)


def rat():
    im = canvas()
    d = ImageDraw.Draw(im)
    fur, dark, pink = (112, 100, 92, 255), (72, 62, 56, 255), (214, 150, 150, 255)
    # the tail, curling back behind
    pts = [(S * 0.32, S * 0.6)] + [(S * (0.32 - 0.22 * t), S * (0.6 + 0.18 * math.sin(t * 3.0))) for t in np.linspace(0.05, 1, 12)]
    d.line(pts, fill=pink, width=14, joint="curve")
    d.ellipse([S * 0.24, S * 0.42, S * 0.7, S * 0.72], fill=fur)                                 # the body
    d.ellipse([S * 0.56, S * 0.44, S * 0.84, S * 0.64], fill=fur)                                # the head
    d.polygon([(S * 0.8, S * 0.5), (S * 0.94, S * 0.57), (S * 0.8, S * 0.62)], fill=fur)         # the snout
    d.ellipse([S * 0.92, S * 0.545, S * 0.96, S * 0.585], fill=pink)                             # the nose
    d.ellipse([S * 0.62, S * 0.38, S * 0.72, S * 0.5], fill=dark)                                # the ear
    d.ellipse([S * 0.64, S * 0.4, S * 0.7, S * 0.48], fill=pink)
    d.ellipse([S * 0.77, S * 0.5, S * 0.81, S * 0.54], fill=(12, 10, 10, 255))                   # the eye
    d.ellipse([S * 0.785, S * 0.505, S * 0.8, S * 0.52], fill=(240, 240, 240, 255))
    for fx in (0.34, 0.6):                                                                       # feet
        d.ellipse([S * fx, S * 0.68, S * (fx + 0.08), S * 0.74], fill=pink)
    for k in range(3):                                                                           # whiskers
        d.line([(S * 0.88, S * 0.56), (S * 1.0, S * (0.5 + k * 0.04))], fill=(220, 220, 220, 200), width=3)
    sh = canvas()                                                                                # fur shading, top lit
    ImageDraw.Draw(sh).ellipse([S * 0.28, S * 0.6, S * 0.7, S * 0.78], fill=(0, 0, 0, 70))
    im.alpha_composite(Image.composite(blur(sh, 14), canvas(), im.split()[3]))
    return over(shadow(S * 0.6, S * 0.12, 110, (0.5, 0.74), 10), im)


def gold_ring():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.24, S * 0.32, S * 0.76, S * 0.68], outline=(214, 170, 60, 255), width=44)
    d.ellipse([S * 0.28, S * 0.35, S * 0.72, S * 0.62], outline=(255, 226, 120, 255), width=10)
    d.ellipse([S * 0.44, S * 0.24, S * 0.56, S * 0.36], fill=(120, 220, 255, 255))               # a little stone
    return im


def straw():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(19)
    for _ in range(26):
        x, y = rnd.uniform(S * 0.1, S * 0.9), rnd.uniform(S * 0.3, S * 0.8)
        a = rnd.uniform(0, math.pi)
        l = rnd.uniform(40, 110)
        d.line([(x, y), (x + math.cos(a) * l, y + math.sin(a) * l * 0.4)], fill=(196, 168, 92, 255), width=6)
    return im


# ---------------------------------------------------------------- the trail: prints pressed into snow
def pressed(shapes):
    """shapes drawn as a mask -> a print pressed into snow: a blue-grey hollow, shadowed on its top-left edge, the far
    edge catching the light"""
    mask = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(mask)
    for kind, args in shapes:
        getattr(d, kind)(args, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(3))
    hollow = Image.new("RGBA", (S, S), (70, 82, 104, 255))
    hollow.putalpha(mask.point(lambda v: int(v * 0.85)))
    inner = ImageChops.offset(mask, 10, 12)                                       # the shadowed lip
    shade = ImageChops.subtract(mask, inner)
    dark = Image.new("RGBA", (S, S), (36, 44, 62, 255))
    dark.putalpha(shade.point(lambda v: int(v * 0.9)))
    rim = ImageChops.subtract(ImageChops.offset(mask, -8, -10), mask)              # light on the far edge
    lite = Image.new("RGBA", (S, S), (246, 250, 255, 255))
    lite.putalpha(rim.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.8)))
    return over(lite, hollow, dark)


def E(cx, cy, rx, ry):
    return ("ellipse", [S * (cx - rx), S * (cy - ry), S * (cx + rx), S * (cy + ry)])


def boot():
    return pressed([E(0.5, 0.36, 0.13, 0.2), E(0.5, 0.72, 0.1, 0.12), ("rectangle", [S * 0.42, S * 0.5, S * 0.58, S * 0.62])])


def bear():
    return pressed([E(0.5, 0.6, 0.2, 0.17)] + [E(0.3 + k * 0.1, 0.34 - (0.04 if k in (1, 2, 3) else 0), 0.05, 0.065) for k in range(5)])


def wolf():
    return pressed([E(0.5, 0.62, 0.13, 0.12), E(0.36, 0.42, 0.055, 0.07), E(0.64, 0.42, 0.055, 0.07),
                    E(0.45, 0.3, 0.05, 0.07), E(0.55, 0.3, 0.05, 0.07)])


def lynx():
    return pressed([E(0.5, 0.62, 0.15, 0.12), E(0.34, 0.44, 0.06, 0.06), E(0.66, 0.44, 0.06, 0.06),
                    E(0.44, 0.34, 0.06, 0.06), E(0.56, 0.34, 0.06, 0.06)])


def deer():
    return pressed([("polygon", [(S * 0.36, S * 0.28), (S * 0.47, S * 0.24), (S * 0.48, S * 0.74), (S * 0.38, S * 0.7)]),
                    ("polygon", [(S * 0.64, S * 0.28), (S * 0.53, S * 0.24), (S * 0.52, S * 0.74), (S * 0.62, S * 0.7)])])


def boar():
    return pressed([E(0.42, 0.5, 0.075, 0.18), E(0.58, 0.5, 0.075, 0.18), E(0.33, 0.76, 0.04, 0.05), E(0.67, 0.76, 0.04, 0.05)])


def bird():
    return pressed([("line", [(S * 0.5, S * 0.8), (S * 0.5, S * 0.3)]), ("line", [(S * 0.5, S * 0.55), (S * 0.28, S * 0.28)]),
                    ("line", [(S * 0.5, S * 0.55), (S * 0.72, S * 0.28)]), ("line", [(S * 0.5, S * 0.55), (S * 0.5, S * 0.86)])]
                   ) if False else bird_print()


def bird_print():
    mask_shapes = []
    for (x0, y0, x1, y1) in ((0.5, 0.78, 0.5, 0.28), (0.5, 0.58, 0.27, 0.3), (0.5, 0.58, 0.73, 0.3), (0.5, 0.6, 0.5, 0.88)):
        mask_shapes.append(("polygon", [(S * x0 - 9, S * y0), (S * x1 - 9, S * y1), (S * x1 + 9, S * y1), (S * x0 + 9, S * y0)]))
    return pressed(mask_shapes)


def kobold():
    return pressed([E(0.5, 0.58, 0.1, 0.18), E(0.38, 0.32, 0.04, 0.07), E(0.5, 0.3, 0.04, 0.075), E(0.62, 0.32, 0.04, 0.07)])


# ---------------------------------------------------------------- the sheet
def main():
    cells = {
        0: bobber, 1: ripple, 2: fish_shadow, 3: lily_pad, 4: water_lily, 5: reeds, 6: rod, 7: glint,
        8: lambda: handhold(81), 9: lambda: handhold(92), 10: lambda: handhold(103), 11: chalk_hand, 12: piton,
        13: rope, 14: chalk_puff,
        16: burrow, 17: rat, 18: gold_ring, 19: straw,
        20: boot, 21: bear, 22: wolf, 23: lynx, 24: deer, 25: boar, 26: bird, 27: kobold,
    }
    sheet = Image.new("RGBA", (C * 8, C * 8), (0, 0, 0, 0))
    for k, fn in cells.items():
        img = fn()
        sheet.alpha_composite(down(img, C), ((k % 8) * C, (k // 8) * C))
    p = OUT / "kit4.tga"
    save_tga(sheet, p)
    print(p)


if __name__ == "__main__":
    main()
