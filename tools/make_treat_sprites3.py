"""Sprites for the third set of treat minigames (addon/DnD/DnDGames3.lua), same style as make_treat_sprites.py.

  kit3.tga    1024x1024, 128 px cells:
                0 a mirror on a stone block ("/": the addon turns it a quarter for "\\")   1 a glass marble
                2 a hole                3 a rat (facing right)    4 a bee            5 a river stone (grey, tinted)
                6 a drumhead (top)      7 a wooden block's top    8 a handhold       9 a lantern
                10 a sling stone        11 a scale pan            12 a brass weight  13 a dye jar (empty)
                14 a floor flagstone    15 a peg                  16 a key           17 a sun crystal
                18 a hive               19 a guard's helm (top)   20 a chest (top)   21 a bubble

Run: python tools/make_treat_sprites3.py   (then copy addon/DnD to the client; new files need a client restart)
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from make_treat_sprites import OUT, ROOT, SS, down, save_tga, vgrad

S = 128 * SS
C = S / 2


def cell():
    return Image.new("RGBA", (S, S), (0, 0, 0, 0))


def ball(img, cx, cy, r, base, hi=(255, 255, 255), alpha=255):
    """a shaded sphere"""
    yy, xx = np.mgrid[0:S, 0:S]
    d = np.hypot(xx - cx, yy - cy) / r
    lx, ly = cx - r * 0.35, cy - r * 0.4
    k = np.clip(1 - np.hypot(xx - lx, yy - ly) / (r * 1.5), 0, 1)
    col = np.array(base, float)[None, None, :] * (0.45 + 0.55 * k[..., None])
    col += np.array(hi, float)[None, None, :] * (k[..., None] ** 8) * 0.8
    a = np.where(d <= 1, alpha, 0)
    arr = np.concatenate([np.clip(col, 0, 255), a[..., None]], axis=2).astype(np.uint8)
    return Image.alpha_composite(img, Image.fromarray(arr, "RGBA"))


def main():
    sheet = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))

    def put(i, img):
        sheet.paste(down(img, (128, 128)), ((i % 8) * 128, (i // 8) * 128))

    u = SS
    # 0 mirror: a stone block with a silver bar from bottom-left to top-right
    img = vgrad(S, S, (118, 110, 98, 255), (88, 82, 72, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, S - 1, S - 1), outline=(54, 50, 44, 255), width=3 * u)
    d.line((14 * u, S - 14 * u, S - 14 * u, 14 * u), fill=(60, 60, 70, 255), width=18 * u)
    d.line((14 * u, S - 14 * u, S - 14 * u, 14 * u), fill=(215, 225, 235, 255), width=10 * u)
    d.line((18 * u, S - 22 * u, S - 22 * u, 18 * u), fill=(255, 255, 255, 255), width=2 * u)
    put(0, img)
    # 1 marble
    put(1, ball(cell(), C, C, 40 * u, (120, 160, 220)))
    # 2 hole
    img = cell()
    yy, xx = np.mgrid[0:S, 0:S]
    rr = np.hypot(xx - C, yy - C) / (46 * u)
    a = np.clip((1 - rr) * 4, 0, 1) * 255
    arr = np.zeros((S, S, 4))
    arr[..., :3] = (np.clip(rr, 0, 1) * 40)[..., None]
    arr[..., 3] = a
    put(2, Image.fromarray(arr.astype(np.uint8), "RGBA"))
    # 3 rat
    img = cell()
    d = ImageDraw.Draw(img)
    d.ellipse((30 * u, 52 * u, 92 * u, 84 * u), fill=(110, 96, 88, 255))
    d.ellipse((78 * u, 56 * u, 108 * u, 78 * u), fill=(120, 106, 96, 255))
    d.polygon([(104 * u, 64 * u), (118 * u, 68 * u), (104 * u, 72 * u)], fill=(200, 150, 150, 255))
    d.ellipse((84 * u, 50 * u, 96 * u, 62 * u), fill=(170, 130, 130, 255))
    d.ellipse((96 * u, 62 * u, 100 * u, 66 * u), fill=(10, 10, 10, 255))
    d.line([(32 * u, 70 * u), (16 * u, 78 * u), (6 * u, 66 * u)], fill=(190, 140, 140, 255), width=3 * u, joint="curve")
    put(3, img)
    # 4 bee
    img = cell()
    d = ImageDraw.Draw(img)
    d.ellipse((30 * u, 26 * u, 64 * u, 58 * u), fill=(220, 230, 255, 150))
    d.ellipse((64 * u, 26 * u, 98 * u, 58 * u), fill=(220, 230, 255, 150))
    d.ellipse((36 * u, 46 * u, 92 * u, 86 * u), fill=(230, 180, 30, 255))
    for x in (50, 64, 78):
        d.line((x * u, 48 * u, x * u, 84 * u), fill=(40, 30, 10, 255), width=6 * u)
    put(4, img)
    # 5 river stone
    img = cell()
    rnd = random.Random(3)
    pts = [(C + math.cos(t) * 52 * u * (1 + rnd.uniform(-0.05, 0.05)), C + math.sin(t) * 26 * u * (1 + rnd.uniform(-0.08, 0.08)))
           for t in np.linspace(0, 6.283, 24, endpoint=False)]
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=(160, 160, 160, 255))
    d.ellipse((C - 30 * u, C - 20 * u, C + 10 * u, C - 6 * u), fill=(215, 215, 215, 255))
    put(5, img.filter(ImageFilter.GaussianBlur(u)))
    # 6 drumhead
    img = cell()
    d = ImageDraw.Draw(img)
    d.ellipse((6 * u, 6 * u, S - 6 * u, S - 6 * u), fill=(120, 60, 34, 255))
    d.ellipse((14 * u, 14 * u, S - 14 * u, S - 14 * u), fill=(214, 190, 150, 255))
    d.ellipse((44 * u, 44 * u, S - 44 * u, S - 44 * u), outline=(150, 110, 70, 255), width=3 * u)
    for k in range(12):
        t = k / 12 * 6.283
        d.ellipse((C + math.cos(t) * 56 * u - 4 * u, C + math.sin(t) * 56 * u - 4 * u, C + math.cos(t) * 56 * u + 4 * u,
                   C + math.sin(t) * 56 * u + 4 * u), fill=(230, 200, 120, 255))
    put(6, img)
    # 7 wooden block top
    img = vgrad(S, S, (170, 124, 72, 255), (128, 88, 48, 255))
    d = ImageDraw.Draw(img)
    for y in range(16, S, 22 * u):
        d.line((6 * u, y, S - 6 * u, y), fill=(100, 66, 34, 255), width=2 * u)
    d.rectangle((0, 0, S - 1, S - 1), outline=(70, 44, 20, 255), width=6 * u)
    d.rectangle((6 * u, 6 * u, S - 7 * u, S - 7 * u), outline=(200, 156, 100, 255), width=2 * u)
    put(7, img)
    # 8 handhold
    img = cell()
    put(8, ball(img, C, C, 30 * u, (140, 120, 100)))
    # 9 lantern
    img = cell()
    d = ImageDraw.Draw(img)
    g = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((10 * u, 10 * u, S - 10 * u, S - 10 * u), fill=(255, 200, 90, 140))
    img = Image.alpha_composite(img, g.filter(ImageFilter.GaussianBlur(14 * u)))
    d = ImageDraw.Draw(img)
    d.rectangle((48 * u, 40 * u, 80 * u, 90 * u), fill=(255, 220, 120, 255), outline=(60, 40, 20, 255), width=4 * u)
    d.line((64 * u, 24 * u, 64 * u, 40 * u), fill=(60, 40, 20, 255), width=4 * u)
    put(9, img)
    # 10 sling stone
    put(10, ball(cell(), C, C, 18 * u, (150, 140, 128)))
    # 11 scale pan (side view)
    img = cell()
    d = ImageDraw.Draw(img)
    d.chord((14 * u, 40 * u, 114 * u, 100 * u), 0, 180, fill=(190, 150, 70, 255))
    d.line((14 * u, 70 * u, 114 * u, 70 * u), fill=(240, 210, 130, 255), width=3 * u)
    for x in (20, 108):
        d.line((x * u, 70 * u, 64 * u, 8 * u), fill=(120, 100, 60, 255), width=2 * u)
    put(11, img)
    # 12 brass weight
    img = cell()
    d = ImageDraw.Draw(img)
    d.polygon([(40 * u, 110 * u), (88 * u, 110 * u), (80 * u, 50 * u), (48 * u, 50 * u)], fill=(200, 160, 70, 255))
    d.polygon([(40 * u, 110 * u), (52 * u, 110 * u), (54 * u, 50 * u), (48 * u, 50 * u)], fill=(240, 210, 130, 255))
    d.ellipse((54 * u, 32 * u, 74 * u, 52 * u), outline=(160, 120, 50, 255), width=5 * u)
    put(12, img)
    # 13 dye jar (glass, empty)
    img = cell()
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((30 * u, 30 * u, 98 * u, 118 * u), radius=16 * u, fill=(220, 230, 240, 60), outline=(230, 240, 250, 230), width=3 * u)
    d.rectangle((40 * u, 20 * u, 88 * u, 32 * u), fill=(140, 100, 60, 255))
    put(13, img)
    # 14 flagstone
    img = vgrad(S, S, (132, 124, 112, 255), (104, 98, 88, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, S - 1, S - 1), outline=(60, 56, 50, 255), width=5 * u)
    d.line((5 * u, 5 * u, S - 6 * u, 5 * u), fill=(170, 162, 150, 255), width=2 * u)
    put(14, img)
    # 15 peg
    put(15, ball(cell(), C, C, 22 * u, (190, 150, 90)))
    # 16 key
    img = cell()
    d = ImageDraw.Draw(img)
    d.ellipse((14 * u, 44 * u, 54 * u, 84 * u), outline=(220, 180, 70, 255), width=8 * u)
    d.line((52 * u, 64 * u, 112 * u, 64 * u), fill=(220, 180, 70, 255), width=8 * u)
    d.line((100 * u, 64 * u, 100 * u, 82 * u), fill=(220, 180, 70, 255), width=8 * u)
    d.line((86 * u, 64 * u, 86 * u, 78 * u), fill=(220, 180, 70, 255), width=8 * u)
    put(16, img)
    # 17 sun crystal
    img = cell()
    d = ImageDraw.Draw(img)
    d.polygon([(C, 10 * u), (96 * u, 50 * u), (84 * u, 112 * u), (44 * u, 112 * u), (32 * u, 50 * u)], fill=(250, 210, 90, 255))
    d.polygon([(C, 10 * u), (C, 112 * u), (44 * u, 112 * u), (32 * u, 50 * u)], fill=(255, 240, 160, 255))
    put(17, img)
    # 18 hive
    img = cell()
    d = ImageDraw.Draw(img)
    for k in range(5):
        w = 40 - abs(k - 2) * 6
        d.ellipse(((64 - w) * u, (20 + k * 18) * u, (64 + w) * u, (44 + k * 18) * u), fill=(200 - k * 8, 150 - k * 6, 60, 255),
                  outline=(120, 80, 30, 255), width=2 * u)
    d.ellipse((56 * u, 76 * u, 72 * u, 90 * u), fill=(40, 26, 10, 255))
    put(18, img)
    # 19 guard's helm from above
    img = cell()
    img = ball(img, C, C, 30 * u, (150, 150, 160))
    d = ImageDraw.Draw(img)
    d.ellipse((C - 40 * u, C - 16 * u, C + 40 * u, C + 16 * u), outline=(90, 90, 100, 255), width=4 * u)
    put(19, img)
    # 20 chest from above
    img = vgrad(S, S, (150, 100, 50, 255), (110, 70, 32, 255))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, S - 1, S - 1), outline=(60, 36, 14, 255), width=6 * u)
    for x in (30, 98):
        d.rectangle(((x - 6) * u, 0, (x + 6) * u, S), fill=(200, 170, 80, 255))
    d.rectangle((54 * u, 50 * u, 74 * u, 78 * u), fill=(220, 190, 90, 255))
    put(20, img)
    # 21 bubble
    img = cell()
    d = ImageDraw.Draw(img)
    d.ellipse((24 * u, 24 * u, 104 * u, 104 * u), outline=(220, 240, 255, 220), width=4 * u)
    d.arc((36 * u, 36 * u, 92 * u, 92 * u), 200, 260, fill=(255, 255, 255, 255), width=5 * u)
    put(21, img)
    save_tga(sheet, OUT / "kit3.tga")
    sheet.save(ROOT / "data" / "treat_sprites3_preview.png")
    print("sprites ->", OUT)


if __name__ == "__main__":
    main()
