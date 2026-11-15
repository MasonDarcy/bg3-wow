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
  tangle    32 a peg from above, rope lashed round it   33 a bead of twisted rope (strung along each rope)
  dive      34 the diver, side on, facing right   35 a bubble   36 a jellyfish   37 weed   38 rocks and coral   39 sand
            (the floor: the top 35% is clear, so it stretches into a strip)
  sling     40 a branch reaching in from the right   41 a pebble   42 a grassy verge (stretches into a strip)
  cairn     43 the base slab
  tray      44 the tray: a wooden frame round green baize (stretched over the stage)   45 a brass-rimmed hole
  others    46 flowers   47 a guard from above, facing right, lantern out   48 you, hooded, from above, facing right
            49 a barrel from above   50 the moon   51 a fir tree line (a strip)   52 a parchment scrap
  effects   54 a soft shadow   56 a snowflake   57 an ember   58 a dust mote   59 a firefly   60 a sunburst (inside
            the circle: it turns)   61 a soft white glow   62 a ring (a click's ripple)   63 a leaf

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
    mask_shapes = []
    for (x0, y0, x1, y1) in ((0.5, 0.78, 0.5, 0.28), (0.5, 0.58, 0.27, 0.3), (0.5, 0.58, 0.73, 0.3), (0.5, 0.6, 0.5, 0.88)):
        mask_shapes.append(("polygon", [(S * x0 - 9, S * y0), (S * x1 - 9, S * y1), (S * x1 + 9, S * y1), (S * x0 + 9, S * y0)]))
    return pressed(mask_shapes)


def kobold():
    return pressed([E(0.5, 0.58, 0.1, 0.18), E(0.38, 0.32, 0.04, 0.07), E(0.5, 0.3, 0.04, 0.075), E(0.62, 0.32, 0.04, 0.07)])


def lit(im, top=(255, 250, 230, 60), bottom=(0, 0, 0, 80), r=None):
    """light a flat shape from the top left: a highlight over its upper half, a shade over its lower, kept inside it"""
    a = im.split()[3]
    box = a.getbbox()
    if not box:
        return im
    x0, y0, x1, y1 = box
    hl, sh = canvas(), canvas()
    ImageDraw.Draw(hl).ellipse([x0, y0, x0 + (x1 - x0) * 0.75, y0 + (y1 - y0) * 0.55], fill=top)
    ImageDraw.Draw(sh).ellipse([x0 + (x1 - x0) * 0.2, y0 + (y1 - y0) * 0.5, x1 + 20, y1 + 20], fill=bottom)
    rr = r or max(6, (x1 - x0) * 0.12)
    out = im.copy()
    out.alpha_composite(Image.composite(blur(hl, rr), canvas(), a))
    out.alpha_composite(Image.composite(blur(sh, rr), canvas(), a))
    return out


def outline(im, colour=(30, 20, 14), width=6, strength=3):
    a = im.split()[3]
    edge = ImageChops.subtract(a, a.filter(ImageFilter.MinFilter(width * 2 + 1)))
    o = Image.new("RGBA", (S, S), colour + (255,))
    o.putalpha(edge.point(lambda v: min(255, v * strength)))
    return over(im, o)


# ---------------------------------------------------------------- the rope tangle
def peg():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(138, 98, 58, 255))                       # a post, seen from above
    for k in range(1, 5):                                                                        # its end grain
        rr = r * k / 5
        d.ellipse([cx - rr + 6, cy - rr + 4, cx + rr + 6, cy + rr + 4], outline=(112, 78, 44, 255), width=5)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(172, 132, 82, 255), width=14)          # rope lashed round it
    for k in range(18):
        a = k / 18 * 2 * math.pi
        d.line([(cx + math.cos(a) * (r - 7), cy + math.sin(a) * (r - 7)),
                (cx + math.cos(a + 0.2) * (r + 7), cy + math.sin(a + 0.2) * (r + 7))], fill=(120, 88, 50, 255), width=4)
    return over(shadow(r * 2.1, r * 2.1, 120, (0.54, 0.56), 14), outline(lit(im), width=4))


def rope_bead():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(196, 160, 104, 255))
    for k in range(-3, 4):                                                                       # the twist
        x = cx + k * r * 0.34
        d.line([(x - r * 0.4, cy + r), (x + r * 0.4, cy - r)], fill=(140, 106, 62, 255), width=12)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    im.putalpha(mask)
    return lit(im, (255, 250, 230, 90), (0, 0, 0, 110))


# ---------------------------------------------------------------- the dive
def diver():
    im = canvas()
    d = ImageDraw.Draw(im)
    skin, cloth, dark = (206, 160, 120, 255), (60, 84, 110, 255), (40, 54, 72, 255)
    # side on, swimming right: legs kicking out behind, arms reaching ahead
    d.line([(S * 0.36, S * 0.52), (S * 0.12, S * 0.44)], fill=dark, width=30)
    d.line([(S * 0.36, S * 0.56), (S * 0.12, S * 0.64)], fill=cloth, width=30)
    d.polygon([(S * 0.14, S * 0.38), (S * 0.04, S * 0.36), (S * 0.08, S * 0.5)], fill=skin)      # feet
    d.polygon([(S * 0.14, S * 0.6), (S * 0.04, S * 0.7), (S * 0.1, S * 0.72)], fill=skin)
    d.ellipse([S * 0.3, S * 0.44, S * 0.66, S * 0.62], fill=cloth)                                # the body
    d.line([(S * 0.6, S * 0.5), (S * 0.9, S * 0.44)], fill=skin, width=22)                        # arms
    d.line([(S * 0.6, S * 0.55), (S * 0.88, S * 0.56)], fill=skin, width=22)
    d.ellipse([S * 0.62, S * 0.38, S * 0.78, S * 0.54], fill=skin)                                # the head
    d.chord([S * 0.62, S * 0.36, S * 0.78, S * 0.52], 180, 360, fill=(70, 46, 30, 255))           # hair
    d.line([(S * 0.36, S * 0.5), (S * 0.62, S * 0.48)], fill=(90, 60, 36, 255), width=8)          # a belt and pouch
    return outline(lit(im), (16, 22, 30), 5)


def bubble():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.36
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(180, 220, 255, 50), outline=(220, 240, 255, 220), width=10)
    d.ellipse([cx - r * 0.55, cy - r * 0.6, cx - r * 0.1, cy - r * 0.2], fill=(255, 255, 255, 230))
    return blur(im, 2)


def jelly():
    im = canvas()
    d = ImageDraw.Draw(im)
    for k in range(6):                                                                            # tendrils
        x = S * (0.3 + k * 0.08)
        pts = [(x + math.sin(t * 7 + k) * 14, S * (0.48 + t * 0.44)) for t in np.linspace(0, 1, 10)]
        d.line(pts, fill=(250, 160, 240, 220), width=8, joint="curve")
    d.chord([S * 0.2, S * 0.18, S * 0.8, S * 0.72], 180, 360, fill=(230, 120, 220, 225))          # the bell
    d.ellipse([S * 0.2, S * 0.4, S * 0.8, S * 0.52], fill=(250, 170, 240, 210))
    d.chord([S * 0.32, S * 0.26, S * 0.62, S * 0.56], 180, 360, fill=(255, 220, 255, 120))        # the glow inside
    return blur(im, 2)


def seaweed():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(37)
    for k in range(5):
        x0 = S * (0.3 + k * 0.1)
        h = rnd.uniform(0.55, 0.92)
        col = (40 + rnd.randint(0, 30), 110 + rnd.randint(0, 40), 70 + rnd.randint(0, 20), 255)
        pts = [(x0 + math.sin(t * 9 + k) * 26 * t, S * (1 - h * t)) for t in np.linspace(0, 1, 16)]
        d.line(pts, fill=col, width=20, joint="curve")
        for t in (0.35, 0.6, 0.85):                                                               # little fronds
            x, y = x0 + math.sin(t * 9 + k) * 26 * t, S * (1 - h * t)
            d.ellipse([x - 4, y - 14, x + 34, y + 6], fill=col)
    return im


def reef():
    V, F = icosphere(2)
    out = canvas()
    for seed, cx, sc, col in ((371, 0.36, 22, (104, 100, 96)), (372, 0.62, 18, (92, 96, 104)), (373, 0.5, 14, (120, 110, 100))):
        Vr = lumpy(V, seed, 0.35, (1.2, 0.7, 1.0))
        out.alpha_composite(render(Vr, F, C, sc, lambda i, n, c=col: c, centre=(cx, 0.7), spec=0.1))
    d = ImageDraw.Draw(out)
    for k, (x, c) in enumerate(((0.28, (230, 120, 90)), (0.7, (240, 170, 80)))):                  # a sprig of coral on each
        for a in (-0.6, 0, 0.6):
            d.line([(S * x, S * 0.62), (S * x + math.sin(a) * 60, S * 0.62 - math.cos(a) * 80)], fill=c + (255,), width=12)
    return out


def sand():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rectangle([0, S * 0.35, S, S], fill=(176, 152, 108, 255))
    rnd = random.Random(39)
    for _ in range(300):
        x, y = rnd.uniform(0, S), rnd.uniform(S * 0.36, S)
        c = rnd.choice([(150, 128, 90), (196, 174, 130), (130, 116, 92)])
        d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=c + (255,))
    for k in range(4):                                                                             # ripples
        y = S * (0.5 + k * 0.12)
        d.line([(x, y + math.sin(x * 0.02 + k) * 8) for x in range(0, S + 1, 16)], fill=(200, 180, 136, 255), width=6)
    edge = canvas()
    ImageDraw.Draw(edge).rectangle([0, S * 0.35, S, S * 0.4], fill=(220, 204, 160, 120))
    im.alpha_composite(blur(edge, 6))
    return im


# ---------------------------------------------------------------- the sling, the cairn
def branch():
    im = canvas()
    d = ImageDraw.Draw(im)
    bark = (82, 60, 40, 255)
    d.line([(S, S * 0.3), (S * 0.5, S * 0.4), (S * 0.08, S * 0.36)], fill=bark, width=34, joint="curve")   # a limb from the right
    d.line([(S * 0.5, S * 0.4), (S * 0.3, S * 0.22)], fill=bark, width=16)
    rnd = random.Random(40)
    for _ in range(22):                                                                            # leaves
        x, y = rnd.uniform(S * 0.1, S * 0.95), S * 0.34 + rnd.uniform(-90, 50)
        c = (60 + rnd.randint(0, 40), 110 + rnd.randint(0, 50), 50, 255)
        d.ellipse([x - 26, y - 14, x + 26, y + 14], fill=c)
    return outline(lit(im), (24, 30, 16), 4)


def pebble():
    V, F = icosphere(2)
    V = lumpy(V, 41, 0.25, (1.1, 0.85, 1.0))
    return render(V, F, C, 30, lambda i, n: (150, 144, 134), spec=0.25)


def verge():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rectangle([0, S * 0.45, S, S], fill=(92, 74, 48, 255))                                      # earth under the grass
    rnd = random.Random(42)
    for _ in range(160):                                                                           # grass blades along the top
        x = rnd.uniform(0, S)
        h = rnd.uniform(30, 110)
        c = (70 + rnd.randint(0, 40), 108 + rnd.randint(0, 50), 44, 255)
        d.line([(x, S * 0.5), (x + rnd.uniform(-20, 20), S * 0.5 - h)], fill=c, width=7)
    for _ in range(40):
        x, y = rnd.uniform(0, S), rnd.uniform(S * 0.55, S)
        d.ellipse([x - 8, y - 5, x + 8, y + 5], fill=(70, 56, 36, 255))
    return im


def slab():
    V, F = icosphere(3)
    V = lumpy(V, 44, 0.12, (1.9, 0.38, 1.0))
    return over(shadow(S * 0.9, S * 0.2, 130, (0.5, 0.64), 12), render(V, F, C, 30, lambda i, n: (118, 112, 104), centre=(0.5, 0.5), spec=0.05))


# ---------------------------------------------------------------- the tilting tray
def tray():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, S, S], fill=(110, 74, 42, 255))                                            # the frame
    m = S * 0.04
    rnd = random.Random(45)
    for k in range(10):                                                                            # grain on the frame
        y = rnd.uniform(0, S)
        d.line([(0, y), (S, y + rnd.uniform(-20, 20))], fill=(96, 62, 34, 255), width=3)
    d.rectangle([m, m, S - m, S - m], fill=(54, 88, 62, 255))                                     # green baize inside
    for _ in range(900):                                                                           # its nap
        x, y = rnd.uniform(m, S - m), rnd.uniform(m, S - m)
        v = rnd.randint(-12, 12)
        d.point((x, y), fill=(54 + v, 88 + v, 62 + v, 255))
    d.rectangle([m, m, S - m, S - m], outline=(70, 46, 26, 255), width=10)                       # the inner lip, in shadow
    d.line([(m, S - m), (S - m, S - m)], fill=(150, 108, 66, 255), width=6)
    return im


def tray_hole():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.36
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(176, 140, 70, 255))                         # a brass ring
    d.ellipse([cx - r * 0.74, cy - r * 0.74, cx + r * 0.74, cy + r * 0.74], fill=(6, 6, 6, 255))
    sh = canvas()
    ImageDraw.Draw(sh).ellipse([cx - r * 0.74, cy - r * 0.74, cx + r * 0.6, cy + r * 0.3], fill=(0, 0, 0, 255))
    im.alpha_composite(blur(sh, 10))
    hl = canvas()
    ImageDraw.Draw(hl).arc([cx - r, cy - r, cx + r, cy + r], 160, 290, fill=(255, 230, 150, 200), width=14)
    im.alpha_composite(blur(hl, 4))
    return im


# ---------------------------------------------------------------- the hive, the lantern, the night sky
def flowers():
    im = canvas()
    d = ImageDraw.Draw(im)
    rnd = random.Random(48)
    for _ in range(7):
        x, y = rnd.uniform(S * 0.15, S * 0.85), rnd.uniform(S * 0.3, S * 0.75)
        d.line([(x, y), (x + rnd.uniform(-10, 10), S)], fill=(60, 110, 50, 255), width=8)
        c = rnd.choice([(240, 220, 90), (230, 120, 160), (180, 150, 240), (250, 250, 240)])
        for k in range(5):
            a = k / 5 * 2 * math.pi
            d.ellipse([x + math.cos(a) * 18 - 14, y + math.sin(a) * 18 - 14, x + math.cos(a) * 18 + 14, y + math.sin(a) * 18 + 14], fill=c + (255,))
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(240, 170, 40, 255))
    return im


def guard():
    """a guard seen from above, facing right (east), a lantern held out ahead; kept inside the cell's circle, since the
    game turns it (Kit4Turn samples only that circle)"""
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.44, S * 0.5
    d.line([(cx + 20, cy + 70), (S * 0.8, cy + 70)], fill=(130, 40, 36, 255), width=34)          # an arm out
    d.ellipse([cx - 90, cy - 120, cx + 70, cy + 120], fill=(130, 40, 36, 255))                   # a tabard over the shoulders
    d.ellipse([cx - 56, cy - 56, cx + 56, cy + 56], fill=(150, 152, 160, 255))                    # the helm
    d.ellipse([cx - 20, cy - 20, cx + 8, cy + 20], fill=(176, 178, 186, 255))
    im = outline(lit(im), (24, 14, 12), 5)
    glow = canvas()
    ImageDraw.Draw(glow).ellipse([S * 0.7, cy + 10, S * 0.94, cy + 130], fill=(255, 200, 90, 150))
    im.alpha_composite(blur(glow, 16))
    ImageDraw.Draw(im).ellipse([S * 0.77, cy + 42, S * 0.87, cy + 98], fill=(255, 220, 130, 255))   # the lantern
    return im


def sneak():
    """you, hooded, from above, facing right (turned like the guard)"""
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.48, S * 0.5
    d.ellipse([cx - 110, cy - 120, cx + 80, cy + 120], fill=(84, 100, 86, 255))                   # the cloak
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=(110, 128, 112, 255))                    # the hood
    d.chord([cx - 62, cy - 62, cx + 62, cy + 62], -50, 50, fill=(22, 24, 22, 255))                # its opening, ahead
    return outline(lit(im, (230, 255, 230, 70)), (200, 230, 200), 4, 2)


def barrel():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.38
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 82, 46, 255))
    for k in range(-4, 5):                                                                         # the lid's boards
        x = cx + k * r * 0.22
        d.line([(x, cy - r), (x, cy + r)], fill=(96, 64, 36, 255), width=4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(70, 70, 76, 255), width=18)              # the hoop
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    im.putalpha(mask)
    return over(shadow(r * 2.2, r * 2.2, 140, (0.55, 0.56), 14), lit(im))


def moon():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.28
    glow = canvas()
    ImageDraw.Draw(glow).ellipse([cx - r * 1.7, cy - r * 1.7, cx + r * 1.7, cy + r * 1.7], fill=(200, 210, 255, 60))
    im.alpha_composite(blur(glow, 40))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(236, 234, 220, 255))
    rnd = random.Random(53)
    for _ in range(8):                                                                             # its seas
        x, y, rr = cx + rnd.uniform(-r * 0.6, r * 0.6), cy + rnd.uniform(-r * 0.6, r * 0.6), rnd.uniform(10, 34)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(206, 204, 196, 255))
    return im


def treeline():
    im = canvas()
    d = ImageDraw.Draw(im)
    col = (8, 10, 18, 255)
    d.rectangle([0, S * 0.8, S, S], fill=col)
    rnd = random.Random(54)
    x = -20
    while x < S + 40:                                                                              # firs, of all heights
        h = rnd.uniform(0.25, 0.6) * S
        w = h * 0.36
        d.polygon([(x - w, S * 0.86), (x, S * 0.86 - h), (x + w, S * 0.86)], fill=col)
        x += rnd.uniform(30, 70)
    return im


def chart():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rectangle([S * 0.04, S * 0.08, S * 0.96, S * 0.92], fill=(214, 194, 150, 255))              # a scrap of parchment
    rnd = random.Random(56)
    for _ in range(200):
        x, y = rnd.uniform(S * 0.05, S * 0.95), rnd.uniform(S * 0.09, S * 0.91)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(196, 172, 126, 255))
    sh = canvas()
    ImageDraw.Draw(sh).rectangle([S * 0.04, S * 0.08, S * 0.96, S * 0.92], outline=(120, 90, 50, 200), width=26)
    im.alpha_composite(blur(sh, 12))
    return im


# ---------------------------------------------------------------- effects (DnDGames.lua: ambience, the win, clicks)
def soft_shadow():
    return shadow(S * 0.8, S * 0.36, 200, (0.5, 0.5), 24)


def snowflake():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S / 2
    for k in range(6):
        a = k / 6 * 2 * math.pi
        x, y = cx + math.cos(a) * S * 0.36, cy + math.sin(a) * S * 0.36
        d.line([(cx, cy), (x, y)], fill=(255, 255, 255, 255), width=18)
        for t in (0.5, 0.75):                                                                     # the little branches
            bx, by = cx + math.cos(a) * S * 0.36 * t, cy + math.sin(a) * S * 0.36 * t
            for side in (-0.7, 0.7):
                d.line([(bx, by), (bx + math.cos(a + side) * 50, by + math.sin(a + side) * 50)], fill=(255, 255, 255, 255), width=12)
    return blur(im, 3)


def glow_dot(rgb, core=0.1, halo=0.42, halo_a=150):
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S / 2
    d.ellipse([cx - S * halo, cy - S * halo, cx + S * halo, cy + S * halo], fill=rgb + (halo_a,))
    im = blur(im, S * 0.12)
    c = canvas()
    ImageDraw.Draw(c).ellipse([cx - S * core, cy - S * core, cx + S * core, cy + S * core], fill=(255, 255, 240, 255))
    im.alpha_composite(blur(c, S * 0.03))
    return im


def sunburst():
    """twelve soft rays inside the cell's circle (it is turned while it shows)"""
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S / 2
    for k in range(12):
        a = k / 12 * 2 * math.pi
        w = 0.07 if k % 2 else 0.11
        r = S * (0.47 if k % 2 == 0 else 0.38)
        d.polygon([(cx, cy), (cx + math.cos(a - w) * r, cy + math.sin(a - w) * r), (cx + math.cos(a + w) * r, cy + math.sin(a + w) * r)],
                  fill=(255, 255, 255, 255))
    im = blur(im, 10)
    fade = Image.new("L", (S, S), 0)                                                              # bright at the heart
    for k in range(40, 0, -1):
        rr = S * 0.5 * k / 40
        ImageDraw.Draw(fade).ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=int(255 * (1 - k / 40) ** 0.7))
    im.putalpha(ImageChops.multiply(im.split()[3], fade))
    return im


def ring():
    im = canvas()
    d = ImageDraw.Draw(im)
    r = S * 0.4
    d.ellipse([S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r], outline=(255, 255, 255, 255), width=22)
    return blur(im, 6)


def leaf():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.polygon([(S * 0.18, S * 0.5), (S * 0.5, S * 0.3), (S * 0.84, S * 0.5), (S * 0.5, S * 0.7)], fill=(196, 120, 40, 255))
    d.ellipse([S * 0.18, S * 0.32, S * 0.84, S * 0.68], fill=(196, 120, 40, 255))
    d.line([(S * 0.1, S * 0.5), (S * 0.84, S * 0.5)], fill=(130, 70, 24, 255), width=8)
    return outline(lit(im), (90, 50, 20), 3)


# ---------------------------------------------------------------- the sheet
def main():
    cells = {
        0: bobber, 1: ripple, 2: fish_shadow, 3: lily_pad, 4: water_lily, 5: reeds, 6: rod, 7: glint,
        8: lambda: handhold(81), 9: lambda: handhold(92), 10: lambda: handhold(103), 11: chalk_hand, 12: piton,
        13: rope, 14: chalk_puff,
        16: burrow, 17: rat, 18: gold_ring, 19: straw,
        20: boot, 21: bear, 22: wolf, 23: lynx, 24: deer, 25: boar, 26: bird, 27: kobold,
        32: peg, 33: rope_bead,
        34: diver, 35: bubble, 36: jelly, 37: seaweed, 38: reef, 39: sand,
        40: branch, 41: pebble, 42: verge, 43: slab,
        44: tray, 45: tray_hole,
        46: flowers, 47: guard, 48: sneak, 49: barrel, 50: moon, 51: treeline, 52: chart,
        54: soft_shadow, 56: snowflake, 57: lambda: glow_dot((255, 140, 40)), 58: lambda: glow_dot((255, 240, 210), 0.05, 0.3, 90),
        59: lambda: glow_dot((200, 255, 90)), 60: sunburst, 61: lambda: glow_dot((255, 255, 255), 0.0, 0.45, 255), 62: ring, 63: leaf,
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
