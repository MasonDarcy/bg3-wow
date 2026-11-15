"""Renders tavern2.tga: the tavern table's finer pieces (DnDTavern.lua). 1024x1024, 4 x 4 cells of 256 px, painted at
4x and downsampled. Coins are silver: 1 gp here is a WoW silver, and the table shows money the way the bag does.

  0 a few coins   1 a pile   2 a heap (the pot grows through these)   3 one coin, face on (flies to the winner)
  4 a candle (no flame: 5 is drawn over it, flickering)   5 a flame and its glow
  6 the Highroll tile (dice on felt)   7 the Twenty-One tile (a fan of cards)   8 the drinking tile (two mugs)
  9 Thunder Ale (a foaming tankard)   10 Dark Stout   11 Dwarven Whiskey (a bottle and a glass)   12 Moonshine (a jug)
  13 the wager slider's knob (a coin)   14 the slider's rail (brass; it stretches)   15 a ribbon (the result's banner; cream, tinted in the game)

Run: python tools/make_tavern_sprites2.py   (a new file needs a client restart)
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

from make_treat_sprites import OUT, save_tga

C = 256
SS = 4
S = C * SS


def canvas():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def blur(im, r):
    return im.filter(ImageFilter.GaussianBlur(r))


def over(*ls):
    out = canvas()
    for l in ls:
        out.alpha_composite(l)
    return out


def shadow(w, h, a=120, at=(0.5, 0.8), r=30):
    im = canvas()
    ImageDraw.Draw(im).ellipse([S * at[0] - w / 2, S * at[1] - h / 2, S * at[0] + w / 2, S * at[1] + h / 2], fill=(0, 0, 0, a))
    return blur(im, r)


def lit(im, top=(255, 250, 230, 70), bottom=(0, 0, 0, 90)):
    a = im.split()[3]
    box = a.getbbox()
    if not box:
        return im
    x0, y0, x1, y1 = box
    hl, sh = canvas(), canvas()
    ImageDraw.Draw(hl).ellipse([x0, y0, x0 + (x1 - x0) * 0.7, y0 + (y1 - y0) * 0.5], fill=top)
    ImageDraw.Draw(sh).ellipse([x0 + (x1 - x0) * 0.25, y0 + (y1 - y0) * 0.5, x1 + 40, y1 + 40], fill=bottom)
    r = max(10, (x1 - x0) * 0.12)
    out = im.copy()
    out.alpha_composite(Image.composite(blur(hl, r), canvas(), a))
    out.alpha_composite(Image.composite(blur(sh, r), canvas(), a))
    return out


def down(im):
    return im.resize((C, C), Image.LANCZOS)


# ---------------------------------------------------------------- coins
SILVER, SILVER_D, SILVER_L = (196, 200, 208), (120, 124, 134), (246, 248, 252)


def coin_side(d, cx, cy, r, tilt=0.38):
    """a coin lying flat, seen from above at an angle: its edge, then its face"""
    h = r * tilt
    d.ellipse([cx - r, cy - h + 10, cx + r, cy + h + 10], fill=SILVER_D + (255,))
    d.rectangle([cx - r, cy, cx + r, cy + 10], fill=SILVER_D + (255,))
    d.ellipse([cx - r, cy - h, cx + r, cy + h], fill=SILVER + (255,), outline=SILVER_D + (255,), width=4)
    d.ellipse([cx - r * 0.7, cy - h * 0.7, cx + r * 0.7, cy + h * 0.7], outline=(170, 174, 184, 255), width=4)
    d.arc([cx - r * 0.9, cy - h * 0.9, cx + r * 0.9, cy + h * 0.9], 190, 300, fill=SILVER_L + (255,), width=6)


def pile(n, seed):
    rnd = random.Random(seed)
    im = canvas()
    d = ImageDraw.Draw(im)
    coins = []
    spread = min(150, 60 + n * 6)
    for k in range(n):                                                 # loose coins on the felt, then stacks
        coins.append((S / 2 + rnd.uniform(-spread, spread) * 1.9, S * 0.72 + rnd.uniform(-spread, spread) * 0.5, 0))
    stacks = max(1, n // 6)
    for k in range(stacks):
        x = S / 2 + (k - (stacks - 1) / 2) * 120 + rnd.uniform(-20, 20)
        for j in range(min(12, 3 + n // 3)):
            coins.append((x + rnd.uniform(-6, 6), S * 0.66 - j * 24, 1))
    coins.sort(key=lambda c: (c[2], c[1]))
    for x, y, _ in coins:
        coin_side(d, x, y, 92)
    return over(shadow(S * 0.8, S * 0.22, 110, (0.5, 0.76), 30), im)


def one_coin():
    im = canvas()
    d = ImageDraw.Draw(im)
    cx, cy, r = S / 2, S / 2, S * 0.4
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SILVER + (255,), outline=SILVER_D + (255,), width=18)
    d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72], outline=(160, 164, 174, 255), width=14)
    # an anvil struck on the face
    d.polygon([(cx - 120, cy - 40), (cx + 140, cy - 40), (cx + 90, cy + 10), (cx - 60, cy + 10)], fill=(150, 154, 164, 255))
    d.rectangle([cx - 40, cy + 10, cx + 40, cy + 70], fill=(150, 154, 164, 255))
    d.rectangle([cx - 90, cy + 70, cx + 90, cy + 100], fill=(150, 154, 164, 255))
    return lit(im, (255, 255, 255, 110), (0, 0, 0, 70))


# ---------------------------------------------------------------- candle
def candle():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.24, S * 0.82, S * 0.76, S * 0.94], fill=(120, 100, 70, 255))            # a brass dish
    d.ellipse([S * 0.28, S * 0.83, S * 0.72, S * 0.9], fill=(170, 140, 80, 255))
    d.rectangle([S * 0.42, S * 0.36, S * 0.58, S * 0.86], fill=(236, 224, 196, 255))          # the wax
    for k in range(3):                                                                         # drips
        x = S * (0.43 + k * 0.06)
        d.rounded_rectangle([x, S * 0.36, x + 20, S * (0.44 + k * 0.06)], radius=10, fill=(246, 238, 214, 255))
    d.ellipse([S * 0.42, S * 0.34, S * 0.58, S * 0.38], fill=(250, 244, 226, 255))
    d.line([(S * 0.5, S * 0.36), (S * 0.5, S * 0.31)], fill=(40, 30, 20, 255), width=8)       # the wick
    return over(shadow(S * 0.5, S * 0.1, 120, (0.52, 0.92), 16), lit(im))


def flame():
    im = canvas()
    d = ImageDraw.Draw(im)
    glow = canvas()
    ImageDraw.Draw(glow).ellipse([S * 0.1, S * 0.1, S * 0.9, S * 0.9], fill=(255, 170, 60, 110))
    im.alpha_composite(blur(glow, 90))
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.44, S * 0.38, S * 0.56, S * 0.58], fill=(255, 190, 70, 255))
    d.polygon([(S * 0.44, S * 0.5), (S * 0.5, S * 0.26), (S * 0.56, S * 0.5)], fill=(255, 190, 70, 255))
    d.ellipse([S * 0.47, S * 0.45, S * 0.53, S * 0.56], fill=(255, 250, 220, 255))
    return im


# ---------------------------------------------------------------- the menu's game tiles
def frame_tile(paint):
    im = canvas()
    d = ImageDraw.Draw(im)
    m = S * 0.04
    d.rounded_rectangle([m, m, S - m, S - m], radius=60, fill=(30, 70, 44, 255))              # felt
    rnd = random.Random(6)
    for _ in range(2000):
        x, y = rnd.uniform(m, S - m), rnd.uniform(m, S - m)
        v = rnd.randint(-10, 10)
        d.point((x, y), fill=(30 + v, 70 + v, 44 + v, 255))
    paint(im)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([m, m, S - m, S - m], radius=60, outline=(196, 150, 64, 255), width=26)  # a brass frame
    d.rounded_rectangle([m + 20, m + 20, S - m - 20, S - m - 20], radius=44, outline=(120, 86, 30, 255), width=6)
    return over(shadow(S * 0.92, S * 0.92, 140, (0.52, 0.54), 30), im)


def die(d, cx, cy, s, pips, ang=0):
    c, sn = math.cos(ang), math.sin(ang)

    def P(x, y):
        return (cx + x * c - y * sn, cy + x * sn + y * c)
    d.polygon([P(-s, -s), P(s, -s), P(s, s), P(-s, s)], fill=(244, 236, 214, 255), outline=(150, 130, 100, 255))
    spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
             5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[pips]
    for x, y in spots:
        px, py = P(x * s * 0.5, y * s * 0.5)
        d.ellipse([px - s * 0.17, py - s * 0.17, px + s * 0.17, py + s * 0.17], fill=(160, 20, 20, 255) if pips == 1 else (30, 24, 20, 255))


def tile_dice():
    def paint(im):
        d = ImageDraw.Draw(im)
        die(d, S * 0.36, S * 0.56, 130, 6, -0.3)
        die(d, S * 0.64, S * 0.44, 130, 5, 0.25)
        die(d, S * 0.6, S * 0.74, 90, 1, 0.6)
    return frame_tile(paint)


def card(d, cx, cy, w, h, ang, red, mark):
    c, sn = math.cos(ang), math.sin(ang)

    def P(x, y):
        return (cx + x * c - y * sn, cy + x * sn + y * c)
    d.polygon([P(-w, -h), P(w, -h), P(w, h), P(-w, h)], fill=(246, 238, 216, 255), outline=(120, 100, 70, 255))
    px, py = P(0, 0)
    col = (180, 30, 40, 255) if red else (30, 50, 140, 255)
    d.polygon([(px, py - 60), (px + 44, py), (px, py + 60), (px - 44, py)], fill=col)
    tx, ty = P(-w * 0.7, -h * 0.75)
    d.text((tx - 10, ty - 20), mark, fill=col)


def tile_cards():
    def paint(im):
        d = ImageDraw.Draw(im)
        for k, ang in enumerate((-0.42, -0.14, 0.14, 0.42)):
            card(d, S * 0.5 + math.sin(ang) * 200, S * 0.62 - math.cos(ang) * 120 + 100, 120, 170, ang, k % 2 == 0, "A")
    return frame_tile(paint)


def tankard(d, cx, cy, s, body=(150, 104, 58), foam=True, ang=0):
    d.rounded_rectangle([cx - s, cy - s * 1.2, cx + s, cy + s * 1.2], radius=30, fill=body + (255,), outline=(70, 46, 24, 255), width=8)
    for y in (-0.7, 0.7):                                                                      # hoops
        d.rectangle([cx - s, cy + s * y - 12, cx + s, cy + s * y + 12], fill=(110, 110, 116, 255))
    d.arc([cx + s - 30, cy - s * 0.7, cx + s + s * 0.9, cy + s * 0.7], 270, 90, fill=(70, 46, 24, 255), width=26)   # the handle
    if foam:
        for k in range(6):
            x = cx - s + k * s * 0.4
            d.ellipse([x - 40, cy - s * 1.45, x + 50, cy - s * 1.05], fill=(250, 244, 226, 255))


def tile_drink():
    def paint(im):
        d = ImageDraw.Draw(im)
        tankard(d, S * 0.36, S * 0.56, 120)
        tankard(d, S * 0.62, S * 0.52, 120, (120, 80, 44))
        sp = canvas()                                                                          # the clink: a splash between
        for k in range(8):
            a = -math.pi / 2 + (k - 3.5) * 0.3
            ImageDraw.Draw(sp).ellipse([S * 0.5 + math.cos(a) * 120 - 18, S * 0.28 + math.sin(a) * 60 - 18,
                                        S * 0.5 + math.cos(a) * 120 + 18, S * 0.28 + math.sin(a) * 60 + 18], fill=(255, 236, 170, 230))
        im.alpha_composite(sp)
    return frame_tile(paint)


# ---------------------------------------------------------------- the drinks
def ale():
    im = canvas()
    tankard(ImageDraw.Draw(im), S * 0.46, S * 0.56, 200)
    return over(shadow(S * 0.7, S * 0.12, 120, (0.48, 0.9), 20), lit(im))


def stout():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.polygon([(S * 0.3, S * 0.2), (S * 0.7, S * 0.2), (S * 0.64, S * 0.88), (S * 0.36, S * 0.88)], fill=(40, 22, 14, 255),
              outline=(210, 220, 230, 200))
    d.polygon([(S * 0.3, S * 0.2), (S * 0.7, S * 0.2), (S * 0.69, S * 0.3), (S * 0.31, S * 0.3)], fill=(232, 210, 170, 255))  # its head
    d.line([(S * 0.36, S * 0.32), (S * 0.4, S * 0.84)], fill=(255, 255, 255, 120), width=14)
    return over(shadow(S * 0.5, S * 0.1, 120, (0.5, 0.9), 20), lit(im))


def whiskey():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([S * 0.2, S * 0.36, S * 0.5, S * 0.9], radius=40, fill=(160, 84, 30, 255), outline=(90, 46, 16, 255), width=8)
    d.rectangle([S * 0.3, S * 0.14, S * 0.4, S * 0.38], fill=(150, 80, 30, 255))               # the neck
    d.rectangle([S * 0.29, S * 0.08, S * 0.41, S * 0.16], fill=(120, 80, 50, 255))             # the cork
    d.rectangle([S * 0.24, S * 0.54, S * 0.46, S * 0.72], fill=(232, 214, 170, 255))           # its label
    d.polygon([(S * 0.35, S * 0.58), (S * 0.41, S * 0.66), (S * 0.29, S * 0.66)], fill=(150, 40, 30, 255))
    d.polygon([(S * 0.56, S * 0.62), (S * 0.82, S * 0.62), (S * 0.79, S * 0.9), (S * 0.59, S * 0.9)], fill=(220, 236, 246, 120),
              outline=(230, 240, 250, 230))                                                    # a glass, a finger in it
    d.polygon([(S * 0.585, S * 0.8), (S * 0.795, S * 0.8), (S * 0.79, S * 0.9), (S * 0.59, S * 0.9)], fill=(180, 96, 34, 220))
    return over(shadow(S * 0.8, S * 0.12, 120, (0.5, 0.92), 20), lit(im))


def moonshine():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.ellipse([S * 0.18, S * 0.3, S * 0.78, S * 0.92], fill=(200, 176, 136, 255), outline=(110, 90, 60, 255), width=8)   # a clay jug
    d.rectangle([S * 0.4, S * 0.14, S * 0.56, S * 0.34], fill=(190, 166, 126, 255))
    d.ellipse([S * 0.38, S * 0.1, S * 0.58, S * 0.18], fill=(120, 80, 50, 255))
    d.arc([S * 0.5, S * 0.22, S * 0.86, S * 0.6], 270, 90, fill=(110, 90, 60, 255), width=22)
    for k, x in enumerate((0.3, 0.42, 0.54)):                                                  # XXX
        d.line([(S * x, S * 0.54), (S * (x + 0.08), S * 0.68)], fill=(60, 40, 24, 255), width=14)
        d.line([(S * (x + 0.08), S * 0.54), (S * x, S * 0.68)], fill=(60, 40, 24, 255), width=14)
    return over(shadow(S * 0.7, S * 0.12, 120, (0.5, 0.92), 20), lit(im))


# ---------------------------------------------------------------- the slider, the ribbon
def knob():
    im = one_coin()
    return over(shadow(S * 0.8, S * 0.8, 150, (0.53, 0.56), 30), im)


def rail():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([S * 0.0, S * 0.4, S, S * 0.6], radius=S * 0.1, fill=(150, 108, 46, 255), outline=(80, 56, 20, 255), width=12)
    d.rounded_rectangle([S * 0.02, S * 0.46, S * 0.98, S * 0.54], radius=S * 0.04, fill=(40, 26, 12, 255))   # the groove
    d.line([(S * 0.03, S * 0.42), (S * 0.97, S * 0.42)], fill=(230, 190, 110, 255), width=8)
    return im


def ribbon():
    im = canvas()
    d = ImageDraw.Draw(im)
    d.polygon([(0, S * 0.3), (S * 0.12, S * 0.5), (0, S * 0.7), (S * 0.16, S * 0.7), (S * 0.16, S * 0.3)], fill=(170, 160, 146, 255))
    d.polygon([(S, S * 0.3), (S * 0.88, S * 0.5), (S, S * 0.7), (S * 0.84, S * 0.7), (S * 0.84, S * 0.3)], fill=(170, 160, 146, 255))
    d.rectangle([S * 0.1, S * 0.24, S * 0.9, S * 0.66], fill=(236, 228, 214, 255))   # cream: tinted in the game
    d.line([(S * 0.1, S * 0.28), (S * 0.9, S * 0.28)], fill=(255, 250, 235, 255), width=10)
    d.line([(S * 0.1, S * 0.62), (S * 0.9, S * 0.62)], fill=(255, 250, 235, 255), width=10)
    return over(shadow(S * 0.9, S * 0.5, 120, (0.5, 0.5), 30), lit(im))


def main():
    cells = {0: lambda: pile(4, 1), 1: lambda: pile(12, 2), 2: lambda: pile(30, 3), 3: one_coin, 4: candle, 5: flame,
             6: tile_dice, 7: tile_cards, 8: tile_drink, 9: ale, 10: stout, 11: whiskey, 12: moonshine, 13: knob, 14: rail,
             15: ribbon}
    sheet = Image.new("RGBA", (C * 4, C * 4), (0, 0, 0, 0))
    for k, fn in cells.items():
        sheet.alpha_composite(down(fn()), ((k % 4) * C, (k // 4) * C))
    p = OUT / "tavern2.tga"
    save_tga(sheet, p)
    print(p)


if __name__ == "__main__":
    main()
