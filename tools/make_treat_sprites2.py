"""Sprite sheets for the second set of treat minigames (addon/DnD/DnDGames2.lua), in the same style as
tools/make_treat_sprites.py (drawn at 4x and downsampled).

  pry.tga     512x512: a crate lid of four planks (0,0 512x256), a nail (0,256 64x128), the crowbar (64,256 448x64),
              an empty nail hole (64,320 64x64)
  pan.tga     512x512, 256 px cells: 0 a prospector's pan (top down), 1 a sieve, 2 a cloud of silt, 3 a heap of sand
  shards.tga  1024x512, 256 px cells: 0 the tablet's outline (where the pieces go), 1-5 the five pieces (each drawn in
              place in a full cell, so a piece sits right when its cell is drawn over the outline), 6 the whole tablet
  pipes.tga   512x256, 128 px cells: channel stones, dry 0-3 and running with water 4-7 - 0 straight (west-east),
              1 corner (north-east), 2 tee (west-north-east), 3 an end (east)
  kit.tga     1024x1024, 128 px cells:
                0 a tile's back   1 a tile's face   2 a clay cup   3 a beam (across the cell, for any angle)
                4 a glass vial    5 a lump of metal 6 a float      7 a letter wheel
                8-15 tracks: wolf, cat, bird, hoof, boot, bear, lizard, hobnail boot
                16 the bellows    17 a crucible
  dial.tga    512x256: a safe's dial face (0,0 256x256), the brass ring round it (256,0 256x256)
  beam.tga, dialface.tga   the beam and the dial face on their own (the addon turns them: a sheet's neighbours
              would bleed in at the corners)

Run: python tools/make_treat_sprites2.py   (then copy addon/DnD to the client; new files need a client restart)
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from make_treat_sprites import OUT, ROOT, SS, down, save_tga, vgrad


def canvas(w, h):
    return Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))


def soft(img, r):
    return img.filter(ImageFilter.GaussianBlur(r * SS))


def wood(w, h, base, seed, grain=22):
    """a plank's face: base colour, darker grain lines, a lighter top edge"""
    rnd = random.Random(seed)
    img = vgrad(w, h, tuple(min(255, c + 18) for c in base) + (255,), tuple(max(0, c - 22) for c in base) + (255,))
    d = ImageDraw.Draw(img)
    for _ in range(grain):
        y = rnd.uniform(0, h)
        amp = rnd.uniform(2, 6) * SS
        col = tuple(max(0, c - rnd.randint(25, 45)) for c in base) + (255,)
        pts = [(x, y + math.sin(x / (rnd.uniform(40, 90) * SS) + rnd.uniform(0, 6)) * amp) for x in range(0, w + 8 * SS, 8 * SS)]
        d.line(pts, fill=col, width=max(1, SS))
    return img


def metal_v(w, h, lo, hi):
    """a cylinder lit from the left: a horizontal sweep"""
    t = np.linspace(0, 1, w)[None, :, None]
    k = np.clip(np.sin(t * math.pi) * 0.8 + 0.25 * (1 - t), 0, 1)
    a = np.array(lo, float) * (1 - k) + np.array(hi, float) * k
    a = np.repeat(a, h, axis=0)
    alpha = np.full((h, w, 1), 255.0)
    return Image.fromarray(np.concatenate([a, alpha], axis=2).astype(np.uint8), "RGBA")


# ---------------------------------------------------------------- pry: a nailed crate lid
def make_pry():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    W, H = 512 * SS, 256 * SS
    lid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i in range(4):                                     # four planks, each a slightly different brown
        y0 = (14 + i * 58) * SS
        base = (138 + (i % 2) * 10, 98 + (i % 3) * 6, 58)
        p = wood(W - 28 * SS, 54 * SS, base, 11 + i)
        m = Image.new("L", p.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, p.size[0] - 1, p.size[1] - 1), radius=6 * SS, fill=255)
        p.putalpha(m)
        lid.alpha_composite(p, (14 * SS, y0))
    d = ImageDraw.Draw(lid)
    for x in (70, 442):                                    # the cross battens' shadows where the nails go
        d.rectangle(((x - 22) * SS, 14 * SS, (x + 22) * SS, 242 * SS), outline=(60, 40, 22, 160), width=3 * SS)
    d.text((200 * SS, 100 * SS), "", fill=(0, 0, 0, 0))
    for x0, x1 in ((150, 360),):                           # a stencil across the middle
        for k in range(3):
            d.ellipse(((x0 + k * 70) * SS, 112 * SS, (x0 + k * 70 + 30) * SS, 142 * SS), outline=(70, 46, 26, 150), width=4 * SS)
    sheet.paste(down(lid, (512, 256)), (0, 0))
    # a nail: square head, iron shank, drawn upright
    nail = canvas(64, 128)
    shank = metal_v(10 * SS, 100 * SS, (60, 58, 56), (170, 165, 160))
    nail.alpha_composite(shank, (27 * SS, 22 * SS))
    nd = ImageDraw.Draw(nail)
    nd.polygon([(27 * SS, 122 * SS), (37 * SS, 122 * SS), (32 * SS, 127 * SS)], fill=(90, 88, 86, 255))
    nd.rounded_rectangle((16 * SS, 10 * SS, 48 * SS, 26 * SS), radius=3 * SS, fill=(120, 116, 110, 255), outline=(60, 56, 52, 255), width=2 * SS)
    nd.line((19 * SS, 13 * SS, 44 * SS, 13 * SS), fill=(200, 196, 190, 255), width=2 * SS)
    sheet.paste(down(nail, (64, 128)), (0, 256))
    # the crowbar, lying flat, its claw at the right
    bar = canvas(448, 64)
    bd = ImageDraw.Draw(bar)
    body = metal_v(380 * SS, 14 * SS, (40, 40, 46), (150, 150, 160)).rotate(0)
    t = np.linspace(0, 1, 14 * SS)[:, None, None]
    k = np.clip(np.sin(t * math.pi) * 0.9, 0, 1)
    grad = (np.array((50, 50, 58), float) * (1 - k) + np.array((175, 175, 185), float) * k)
    grad = np.repeat(grad, 380 * SS, axis=1)
    body = Image.fromarray(np.concatenate([grad, np.full((14 * SS, 380 * SS, 1), 255.0)], axis=2).astype(np.uint8), "RGBA")
    bar.alpha_composite(body, (10 * SS, 25 * SS))
    bd.line((390 * SS, 32 * SS, 420 * SS, 26 * SS, 440 * SS, 10 * SS), fill=(120, 120, 130, 255), width=12 * SS, joint="curve")
    bd.line((436 * SS, 6 * SS, 446 * SS, 14 * SS), fill=(30, 30, 34, 255), width=4 * SS)      # the claw's split
    bd.rounded_rectangle((6 * SS, 22 * SS, 120 * SS, 42 * SS), radius=9 * SS, fill=(150, 30, 26, 255))   # painted grip
    bd.line((10 * SS, 26 * SS, 116 * SS, 26 * SS), fill=(220, 90, 80, 255), width=2 * SS)
    sheet.paste(down(bar, (448, 64)), (64, 256))
    # an empty nail hole
    hole = canvas(64, 64)
    hd = ImageDraw.Draw(hole)
    hd.ellipse((24 * SS, 24 * SS, 40 * SS, 40 * SS), fill=(30, 18, 10, 255))
    hd.arc((22 * SS, 22 * SS, 42 * SS, 42 * SS), 200, 360, fill=(190, 150, 100, 255), width=2 * SS)
    sheet.paste(down(hole, (64, 64)), (64, 320))
    save_tga(sheet, OUT / "pry.tga")


# ---------------------------------------------------------------- pan and sieve
def make_pan():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    S = 256 * SS
    c = S / 2
    yy, xx = np.mgrid[0:S, 0:S]
    rr = np.hypot(xx - c, yy - c) / S
    # the pan: a dented tin dish, darker toward the middle where the water lies
    pan = np.zeros((S, S, 4))
    k = np.clip(rr / 0.48, 0, 1)
    rim = (k > 0.86) & (k <= 1)
    col = np.array((70, 64, 58)) * (1 - k[..., None]) + np.array((150, 140, 125)) * k[..., None]
    lightdir = ((xx - c) * -0.6 + (yy - c) * -0.8) / S
    col += np.where(rim[..., None], 15 + 60 * lightdir[..., None], 0)
    pan[..., :3] = np.clip(col, 0, 255)
    pan[..., 3] = np.where(k < 1, 255, 0)
    img = Image.fromarray(pan.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(img)
    d.ellipse((c - S * 0.3, c - S * 0.3, c + S * 0.3, c + S * 0.3), outline=(110, 100, 90, 160), width=2 * SS)
    sheet.paste(down(img, (256, 256)), (0, 0))
    # the sieve: a wooden hoop and a wire mesh
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((c - S * 0.43, c - S * 0.43, c + S * 0.43, c + S * 0.43), fill=(40, 34, 28, 200))
    for g in range(-12, 13):
        x = c + g * S * 0.035
        d.line((x, 0, x, S), fill=(150, 150, 150, 200), width=SS)
        d.line((0, x, S, x), fill=(150, 150, 150, 200), width=SS)
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).ellipse((c - S * 0.43, c - S * 0.43, c + S * 0.43, c + S * 0.43), fill=255)
    img.putalpha(Image.fromarray(np.minimum(np.asarray(img.split()[3]), np.asarray(m))))
    d = ImageDraw.Draw(img)
    for w_, colr in ((26, (120, 84, 46, 255)), (8, (180, 136, 86, 255))):
        d.ellipse((c - S * 0.47, c - S * 0.47, c + S * 0.47, c + S * 0.47), outline=colr, width=w_ * SS // 2)
    sheet.paste(down(img, (256, 256)), (256, 0))
    # silt and sand: soft lumpy clouds
    for cell, base in ((2, (96, 78, 52)), (3, (196, 160, 104))):
        rnd = random.Random(cell)
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        for _ in range(60):
            r = rnd.uniform(0.05, 0.13) * S
            x, y = c + rnd.gauss(0, 0.12) * S, c + rnd.gauss(0, 0.12) * S
            v = rnd.randint(-20, 20)
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(max(0, min(255, q + v)) for q in base) + (255,))
        img = soft(img, 2)
        for _ in range(140):                               # grains
            x, y = c + rnd.gauss(0, 0.14) * S, c + rnd.gauss(0, 0.14) * S
            v = rnd.randint(-50, 40)
            d = ImageDraw.Draw(img)
            d.ellipse((x - 2 * SS, y - 2 * SS, x + 2 * SS, y + 2 * SS), fill=tuple(max(0, min(255, q + v)) for q in base) + (255,))
        a = np.asarray(img).astype(float)
        a[..., 3] *= np.clip(1 - rr / 0.45, 0, 1) ** 0.6
        sheet.paste(down(Image.fromarray(a.astype(np.uint8), "RGBA"), (256, 256)), ((cell % 2) * 256, (cell // 2) * 256))
    save_tga(sheet, OUT / "pan.tga")


# ---------------------------------------------------------------- shards: a broken stone tablet
def make_shards():
    sheet = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    S = 256 * SS
    rnd = random.Random(5)
    tab = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    box = (S * 0.12, S * 0.08, S * 0.88, S * 0.92)
    stone = vgrad(S, S, (150, 142, 128, 255), (104, 98, 88, 255))
    m = Image.new("L", (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=S * 0.08, fill=255)
    stone.putalpha(m)
    tab.alpha_composite(stone)
    d = ImageDraw.Draw(tab)
    d.rounded_rectangle(box, radius=S * 0.08, outline=(70, 64, 56, 255), width=3 * SS)
    d.rounded_rectangle((box[0] + 10 * SS, box[1] + 10 * SS, box[2] - 10 * SS, box[3] - 10 * SS), radius=S * 0.06,
                        outline=(84, 78, 68, 255), width=2 * SS)
    for row in range(6):                                   # carved lines of script
        y = box[1] + (34 + row * 30) * SS
        x = box[0] + 24 * SS
        while x < box[2] - 30 * SS:
            g = rnd.randint(0, 4)
            w_ = rnd.uniform(8, 16) * SS
            col = (60, 54, 46, 255)
            if g == 0:
                d.line((x, y - 8 * SS, x, y + 8 * SS), fill=col, width=3 * SS)
            elif g == 1:
                d.line((x, y - 8 * SS, x + w_, y + 8 * SS), fill=col, width=3 * SS)
                d.line((x, y + 8 * SS, x + w_ * 0.5, y), fill=col, width=3 * SS)
            elif g == 2:
                d.arc((x, y - 8 * SS, x + w_, y + 8 * SS), 0, 270, fill=col, width=3 * SS)
            elif g == 3:
                d.polygon([(x, y + 8 * SS), (x + w_ / 2, y - 8 * SS), (x + w_, y + 8 * SS)], outline=col, width=3 * SS)
            else:
                d.line((x, y, x + w_, y), fill=col, width=3 * SS)
                d.line((x + w_ / 2, y - 8 * SS, x + w_ / 2, y + 8 * SS), fill=col, width=3 * SS)
            x += w_ + rnd.uniform(6, 12) * SS
    d.ellipse((S * 0.43, box[3] - 40 * SS, S * 0.57, box[3] - 18 * SS), outline=(60, 54, 46, 255), width=3 * SS)
    # five pieces: cut with jagged lines from a point off-centre
    cx, cy = S * 0.47, S * 0.53
    angles = [0.3, 1.5, 2.6, 3.7, 5.0]
    def ray(a):
        pts = []
        for i in range(1, 12):
            r = i / 11 * S * 0.75
            j = rnd.uniform(-1, 1) * 0.07
            pts.append((cx + math.cos(a + j) * r, cy + math.sin(a + j) * r))
        return pts
    rays = [ray(a) for a in angles]
    pieces = []
    for i in range(5):
        a0, a1 = angles[i], angles[(i + 1) % 5] + (2 * math.pi if i == 4 else 0)
        poly = [(cx, cy)] + rays[i]
        for k in range(1, 9):                              # around the outside to the next ray
            a = a0 + (a1 - a0) * k / 9
            poly.append((cx + math.cos(a) * S, cy + math.sin(a) * S))
        poly += list(reversed(rays[(i + 1) % 5]))
        pm = Image.new("L", (S, S), 0)
        ImageDraw.Draw(pm).polygon(poly, fill=255)
        pm = Image.fromarray(np.minimum(np.asarray(pm), np.asarray(tab.split()[3])))
        piece = tab.copy()
        piece.putalpha(pm)
        # a lit broken edge
        edge = pm.filter(ImageFilter.FIND_EDGES)
        rim = Image.new("RGBA", (S, S), (200, 192, 176, 0))
        rim.putalpha(edge.point(lambda v: 255 if v > 40 else 0))
        piece = Image.alpha_composite(piece, rim)
        pieces.append(piece)
    ghost = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(ghost)
    gd.rounded_rectangle(box, radius=S * 0.08, fill=(20, 16, 12, 200), outline=(120, 100, 70, 200), width=3 * SS)
    for r in rays:
        gd.line([(cx, cy)] + r, fill=(90, 74, 52, 200), width=2 * SS)
    cells = [ghost] + pieces + [tab]
    for i, im in enumerate(cells):
        sheet.paste(down(im, (256, 256)), ((i % 4) * 256, (i // 4) * 256))
    save_tga(sheet, OUT / "shards.tga")


# ---------------------------------------------------------------- pipes: channel stones
def make_pipes():
    sheet = Image.new("RGBA", (512, 256), (0, 0, 0, 0))
    S = 128 * SS
    c = S / 2
    w_ = S * 0.26
    for wet in (0, 1):
        for kind in range(4):
            img = vgrad(S, S, (120, 112, 100, 255), (92, 86, 76, 255))
            d = ImageDraw.Draw(img)
            d.rectangle((0, 0, S - 1, S - 1), outline=(60, 56, 50, 255), width=3 * SS)
            d.line((3 * SS, 3 * SS, S - 4 * SS, 3 * SS), fill=(160, 152, 138, 255), width=2 * SS)
            arms = {0: "WE", 1: "NE", 2: "WNE", 3: "E"}[kind]
            ch = (40, 90, 150, 255) if wet else (54, 44, 34, 255)
            lip = (120, 190, 240, 255) if wet else (70, 60, 48, 255)
            ends = {"W": (0, c), "E": (S, c), "N": (c, 0), "S": (c, S)}
            for a in arms:
                x, y = ends[a]
                d.line((c, c, x, y), fill=ch, width=int(w_))
            d.ellipse((c - w_ / 2, c - w_ / 2, c + w_ / 2, c + w_ / 2), fill=ch)
            if kind == 3:                                  # an end: a round basin
                d.ellipse((c - w_ * 0.9, c - w_ * 0.9, c + w_ * 0.9, c + w_ * 0.9), fill=ch, outline=(60, 56, 50, 255), width=3 * SS)
            if wet:
                for a in arms:
                    x, y = ends[a]
                    d.line((c, c, x, y), fill=lip, width=int(w_ * 0.25))
            sheet.paste(down(img, (128, 128)), (kind * 128, wet * 128))
    save_tga(sheet, OUT / "pipes.tga")


# ---------------------------------------------------------------- the kit: small pieces for several games
def paw(d, c, S, toes, spread, pad_w, toe_r, claws, col):
    d.ellipse((c - pad_w, c + S * 0.02, c + pad_w, c + S * 0.02 + pad_w * 1.6), fill=col)
    for i in range(toes):
        a = math.radians(-90 + (i - (toes - 1) / 2) * spread)
        x, y = c + math.cos(a) * S * 0.24, c + S * 0.06 + math.sin(a) * S * 0.24
        d.ellipse((x - toe_r, y - toe_r * 1.2, x + toe_r, y + toe_r * 1.2), fill=col)
        if claws:
            d.line((x + math.cos(a) * toe_r, y + math.sin(a) * toe_r * 1.2, x + math.cos(a) * toe_r * 2.2,
                    y + math.sin(a) * toe_r * 2.6), fill=col, width=max(1, int(toe_r * 0.4)))


def make_kit():
    sheet = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    S = 128 * SS
    c = S / 2

    def put(i, img):
        sheet.paste(down(img, (128, 128)), ((i % 8) * 128, (i // 8) * 128))

    # 0 a tile's back: carved stone with a knot pattern
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((6 * SS, 6 * SS, S - 6 * SS, S - 6 * SS), radius=12 * SS, fill=(86, 70, 52, 255), outline=(170, 136, 80, 255), width=4 * SS)
    d.rounded_rectangle((18 * SS, 18 * SS, S - 18 * SS, S - 18 * SS), radius=8 * SS, outline=(130, 100, 60, 255), width=3 * SS)
    d.line((c, 26 * SS, S - 26 * SS, c, c, S - 26 * SS, 26 * SS, c, c, 26 * SS), fill=(190, 150, 84, 255), width=4 * SS)
    put(0, img)
    # 1 a tile's face: pale and empty, for an icon on top
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((6 * SS, 6 * SS, S - 6 * SS, S - 6 * SS), radius=12 * SS, fill=(212, 196, 160, 255), outline=(170, 136, 80, 255), width=4 * SS)
    put(1, img)
    # 2 a clay cup, upside down
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.polygon([(30 * SS, 112 * SS), (98 * SS, 112 * SS), (86 * SS, 26 * SS), (42 * SS, 26 * SS)], fill=(160, 84, 50, 255))
    d.polygon([(30 * SS, 112 * SS), (50 * SS, 112 * SS), (52 * SS, 26 * SS), (42 * SS, 26 * SS)], fill=(196, 116, 72, 255))
    d.ellipse((40 * SS, 18 * SS, 88 * SS, 34 * SS), fill=(130, 64, 38, 255))
    d.ellipse((26 * SS, 104 * SS, 102 * SS, 120 * SS), fill=(120, 60, 36, 255))
    d.line((36 * SS, 70 * SS, 92 * SS, 70 * SS), fill=(110, 54, 30, 255), width=3 * SS)
    put(2, img)
    # 3 a beam: a squared timber straight across the middle (the addon turns the cell to any angle)
    img = canvas(128, 128)
    body = wood(118 * SS, 16 * SS, (128, 92, 56), 3, grain=5)
    img.alpha_composite(body, (5 * SS, 56 * SS))
    d = ImageDraw.Draw(img)
    d.rectangle((5 * SS, 56 * SS, 123 * SS, 72 * SS), outline=(60, 40, 22, 255), width=2 * SS)
    put(3, img)
    save_tga(down(img, (128, 128)), OUT / "beam.tga")        # alone too: turned, a sheet's cell would bleed
    # 4 a glass vial (empty), with graduation marks
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((44 * SS, 14 * SS, 84 * SS, 122 * SS), radius=12 * SS, fill=(200, 220, 230, 50), outline=(220, 235, 245, 230), width=3 * SS)
    d.rectangle((40 * SS, 8 * SS, 88 * SS, 16 * SS), fill=(150, 110, 70, 255))
    d.line((50 * SS, 22 * SS, 50 * SS, 112 * SS), fill=(255, 255, 255, 120), width=3 * SS)
    put(4, img)
    # 5 a lump of metal (a seal, a slug of solder): greyscale so the addon can heat it to any colour
    img = canvas(128, 128)
    rnd = random.Random(9)
    pts = [(c + math.cos(a) * S * 0.36 * (1 + rnd.uniform(-0.1, 0.1)), c + math.sin(a) * S * 0.26 * (1 + rnd.uniform(-0.1, 0.1)))
           for a in np.linspace(0, 6.283, 20, endpoint=False)]
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=(170, 170, 170, 255))
    d.ellipse((c - S * 0.2, c - S * 0.2, c + S * 0.05, c - S * 0.04), fill=(235, 235, 235, 255))
    img = soft(img, 1)
    put(5, img)
    # 6 a float: red and white cork
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.ellipse((44 * SS, 44 * SS, 84 * SS, 84 * SS), fill=(230, 230, 220, 255))
    d.pieslice((44 * SS, 44 * SS, 84 * SS, 84 * SS), 180, 360, fill=(200, 40, 30, 255))
    d.line((c, 20 * SS, c, 46 * SS), fill=(60, 50, 40, 255), width=3 * SS)
    d.ellipse((50 * SS, 50 * SS, 60 * SS, 58 * SS), fill=(255, 255, 255, 200))
    put(6, img)
    # 7 a letter wheel's face: a brass drum seen from the front
    img = canvas(128, 128)
    drum = vgrad(80 * SS, 116 * SS, (90, 66, 30, 255), (90, 66, 30, 255))
    t = np.linspace(0, 1, 116 * SS)[:, None, None]
    k = np.sin(t * math.pi)
    a = np.array((70, 50, 22), float) * (1 - k) + np.array((214, 176, 96), float) * k
    a = np.repeat(a, 80 * SS, axis=1)
    drum = Image.fromarray(np.concatenate([a, np.full((116 * SS, 80 * SS, 1), 255.0)], axis=2).astype(np.uint8), "RGBA")
    img.alpha_composite(drum, (24 * SS, 6 * SS))
    d = ImageDraw.Draw(img)
    d.rectangle((24 * SS, 6 * SS, 104 * SS, 122 * SS), outline=(60, 40, 16, 255), width=3 * SS)
    for y in (34, 94):
        d.line((24 * SS, y * SS, 104 * SS, y * SS), fill=(110, 80, 34, 255), width=2 * SS)
    put(7, img)
    # 8-15 tracks, toes up, dark earth colour (the addon tints and turns them)
    col = (40, 30, 22, 255)
    prints = [
        lambda d: paw(d, c, S, 4, 28, S * 0.13, S * 0.06, True, col),        # wolf
        lambda d: paw(d, c, S, 4, 34, S * 0.15, S * 0.065, False, col),      # cat
        None,                                                                # bird (below)
        None,                                                                # hoof
        None,                                                                # boot
        lambda d: paw(d, c, S, 5, 22, S * 0.2, S * 0.06, True, col),         # bear
        None,                                                                # lizard
        None,                                                                # hobnail boot
    ]
    for i in range(8):
        img = canvas(128, 128)
        d = ImageDraw.Draw(img)
        if prints[i]:
            prints[i](d)
        elif i == 2:                                       # bird: three toes forward, one back
            for a in (-120, -90, -60, 90):
                r = math.radians(a)
                d.line((c, c + 8 * SS, c + math.cos(r) * S * 0.34, c + 8 * SS + math.sin(r) * S * 0.34), fill=col, width=6 * SS)
        elif i == 3:                                       # hoof: a cloven pair
            d.chord((c - S * 0.24, c - S * 0.3, c - S * 0.02, c + S * 0.3), 90, 270, fill=col)
            d.chord((c + S * 0.02, c - S * 0.3, c + S * 0.24, c + S * 0.3), 270, 90, fill=col)
        elif i in (4, 7):                                  # boot sole, heel apart
            d.rounded_rectangle((c - S * 0.16, c - S * 0.4, c + S * 0.16, c + S * 0.08), radius=S * 0.14, fill=col)
            d.rounded_rectangle((c - S * 0.13, c + S * 0.16, c + S * 0.13, c + S * 0.4), radius=S * 0.08, fill=col)
            if i == 7:
                for y in np.linspace(-0.34, 0.02, 5):
                    for x in (-0.08, 0.0, 0.08):
                        d.ellipse((c + (x - 0.02) * S, c + (y - 0.02) * S, c + (x + 0.02) * S, c + (y + 0.02) * S), fill=(120, 100, 80, 255))
        elif i == 6:                                       # lizard: five splayed thin toes and a tail drag
            d.ellipse((c - S * 0.1, c - S * 0.08, c + S * 0.1, c + S * 0.12), fill=col)
            for a in (-160, -120, -90, -60, -20):
                r = math.radians(a)
                d.line((c, c, c + math.cos(r) * S * 0.3, c + math.sin(r) * S * 0.3), fill=col, width=4 * SS)
            d.line((c, c + S * 0.12, c + S * 0.05, c + S * 0.45), fill=col, width=5 * SS)
        put(8 + i, img)
    # 16 the bellows (top view): two boards and a leather fold, nozzle up
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.polygon([(c, 10 * SS), (c + 8 * SS, 34 * SS), (c - 8 * SS, 34 * SS)], fill=(120, 110, 100, 255))
    d.polygon([(c - 40 * SS, 34 * SS), (c + 40 * SS, 34 * SS), (c + 48 * SS, 110 * SS), (c - 48 * SS, 110 * SS)], fill=(110, 70, 40, 255))
    d.polygon([(c - 32 * SS, 40 * SS), (c + 32 * SS, 40 * SS), (c + 38 * SS, 104 * SS), (c - 38 * SS, 104 * SS)], fill=(150, 100, 60, 255))
    d.ellipse((c - 10 * SS, 64 * SS, c + 10 * SS, 84 * SS), fill=(60, 40, 24, 255))
    d.rectangle((c - 8 * SS, 108 * SS, c + 8 * SS, 124 * SS), fill=(90, 60, 34, 255))
    put(16, img)
    # 17 a crucible: a clay bowl, open side up
    img = canvas(128, 128)
    d = ImageDraw.Draw(img)
    d.chord((14 * SS, 30 * SS, 114 * SS, 120 * SS), 0, 180, fill=(100, 80, 70, 255))
    d.ellipse((14 * SS, 58 * SS, 114 * SS, 90 * SS), fill=(60, 44, 36, 255), outline=(140, 116, 100, 255), width=4 * SS)
    put(17, img)
    save_tga(sheet, OUT / "kit.tga")


# ---------------------------------------------------------------- the safe's dial
def make_dial():
    sheet = Image.new("RGBA", (512, 256), (0, 0, 0, 0))
    S = 256 * SS
    c = S / 2
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((c - S * 0.42, c - S * 0.42, c + S * 0.42, c + S * 0.42), fill=(40, 40, 46, 255), outline=(170, 170, 180, 255), width=3 * SS)
    for k in range(40):                                    # 40 ticks, long ones every 5
        a = -math.pi / 2 + k / 40 * 2 * math.pi
        r0 = S * (0.30 if k % 5 == 0 else 0.34)
        d.line((c + math.cos(a) * r0, c + math.sin(a) * r0, c + math.cos(a) * S * 0.40, c + math.sin(a) * S * 0.40),
               fill=(230, 226, 210, 255), width=(3 if k % 5 == 0 else 2) * SS)
    d.ellipse((c - S * 0.16, c - S * 0.16, c + S * 0.16, c + S * 0.16), fill=(70, 70, 78, 255), outline=(20, 20, 24, 255), width=3 * SS)
    for k in range(12):                                    # the knurled grip
        a = k / 12 * 2 * math.pi
        d.line((c + math.cos(a) * S * 0.08, c + math.sin(a) * S * 0.08, c + math.cos(a) * S * 0.15, c + math.sin(a) * S * 0.15),
               fill=(110, 110, 120, 255), width=3 * SS)
    sheet.paste(down(img, (256, 256)), (0, 0))
    save_tga(down(img, (256, 256)), OUT / "dialface.tga")    # alone too: it turns
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((c - S * 0.49, c - S * 0.49, c + S * 0.49, c + S * 0.49), fill=(150, 112, 50, 255))
    d.ellipse((c - S * 0.45, c - S * 0.45, c + S * 0.45, c + S * 0.45), fill=(0, 0, 0, 0))
    d.arc((c - S * 0.49, c - S * 0.49, c + S * 0.49, c + S * 0.49), 180, 300, fill=(230, 200, 130, 255), width=3 * SS)
    d.polygon([(c, S * 0.05), (c - 10 * SS, S * 0.0), (c + 10 * SS, S * 0.0)], fill=(230, 60, 40, 255))   # the index mark
    sheet.paste(down(img, (256, 256)), (256, 0))
    save_tga(sheet, OUT / "dial.tga")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    make_pry()
    make_pan()
    make_shards()
    make_pipes()
    make_kit()
    make_dial()
    prev = Image.new("RGBA", (1024, 2816), (40, 36, 32, 255))
    y = 0
    for name in ("kit", "shards", "pry", "pan"):
        im = Image.open(OUT / f"{name}.tga")
        prev.alpha_composite(im, (0, y))
        y += im.size[1]
    prev.alpha_composite(Image.open(OUT / "pipes.tga"), (0, y))
    prev.alpha_composite(Image.open(OUT / "dial.tga"), (512, y))
    prev.save(ROOT / "data" / "treat_sprites2_preview.png")
    print("sprites ->", OUT)


if __name__ == "__main__":
    main()
