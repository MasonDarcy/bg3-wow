"""Builds the tavern table's textures (addon/DnD/games/) from the CC asset packs in assets/ plus a little rendering.

  frame.tga   1024x512  the gold dragon frame (Kibyra's Dragon HUDs, main menu frame with its inner box removed),
                        1:1 at (0,0) 688x384; drawn as a nine-slice (DnDGames.lua / DnDTavern.lua)
  felt.tga    256x256   tileable green baize
  cards.tga   512x512   card face (0,0 128x192), card back (128,0 128x192), the four suits - garnet, sapphire,
                        peridot, citrine (M-Xing Studio's Cut Gems, painted) - at 256/320/384/448,0 64x64,
                        and the face cards' emblems: hammer, crown, axe (0/64/128,192 64x64)
  dice6.tga   512x256   d6 faces 1-6 (128 px, row 0: 1-4, row 1: 5-6), a selection ring (row 1, cell 2)
  drinks.tga  256x256   ale, stout, whiskey, moonshine (FreePixelFood, x4 nearest), 64 px cells, row 0
  bar.tga     512x128   the gold bar frame (Dragon HUDs line bar, x2 nearest) at (0,0) 352x92: interior 20..322 x 44..66
  button.tga  512x256   a blank gold button (Dragon HUDs, text removed, x3 nearest) 282x93 at (0,0); lit at (0,128)

Asset licences forbid redistributing the raw files, so only these built textures ship; credits: addon/DnD/CREDITS.txt.
Run: python tools/make_tavern_sprites.py
"""
import math
import random
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"
OUT = ROOT / "addon" / "DnD" / "games"
FONT = r"C:\Windows\Fonts\georgiab.ttf"


def save_tga(img, path):
    img = img.convert("RGBA")
    w, h = img.size
    a = np.asarray(img)[:, :, [2, 1, 0, 3]]
    with open(path, "wb") as f:
        f.write(struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 0x28))
        f.write(a.tobytes())


def find(pack, name):
    return Image.open(next((A / pack).rglob(name))).convert("RGBA")


def nearest(img, k):
    return img.resize((img.size[0] * k, img.size[1] * k), Image.NEAREST)


def make_frame():
    f = find("dragon-huds", "mainmenu-transparent.png")
    a = np.asarray(f).copy()
    a[98:278, 266:420, 3] = 0                       # the menu's inner box goes: the frame is just the border
    sheet = Image.new("RGBA", (1024, 512), (0, 0, 0, 0))
    sheet.paste(Image.fromarray(a), (0, 0))
    save_tga(sheet, OUT / "frame.tga")


def make_felt():
    rng = np.random.RandomState(5)
    n = rng.rand(256, 256)
    # tileable: blur on a wrapped canvas
    big = np.tile(n, (3, 3))
    img = Image.fromarray((big * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    v = np.asarray(img)[256:512, 256:512] / 255.0
    rgb = np.stack([22 + 26 * v, 70 + 40 * v, 40 + 26 * v], -1)
    save_tga(Image.fromarray(np.concatenate([rgb, np.full((256, 256, 1), 255)], -1).astype(np.uint8)), OUT / "felt.tga")


def rounded(w, h, r, fill, outline=None, width=0, scale=4):
    img = Image.new("RGBA", (w * scale, h * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w * scale - 1, h * scale - 1), radius=r * scale, fill=fill, outline=outline, width=width * scale)
    return img, d, scale


def make_cards():
    sheet = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    # the face: parchment, a gold rule inside the edge
    face, d, s = rounded(128, 192, 12, (238, 226, 196, 255), (120, 96, 60, 255), 2)
    rng = np.random.RandomState(9)
    grain = (rng.rand(192 * s, 128 * s) * 18).astype(np.uint8)
    fa = np.asarray(face).copy()
    fa[:, :, :3] = np.clip(fa[:, :, :3].astype(int) - grain[..., None], 0, 255)
    face = Image.fromarray(fa)
    d = ImageDraw.Draw(face)
    d.rounded_rectangle((7 * s, 7 * s, 121 * s, 185 * s), radius=8 * s, outline=(196, 156, 70, 255), width=2 * s)
    sheet.paste(face.resize((128, 192), Image.LANCZOS), (0, 0))
    # the back: oxblood, a gold lattice, the onyx seal in the middle
    back, d, s = rounded(128, 192, 12, (110, 22, 26, 255), (60, 10, 12, 255), 2)
    for k in range(-20, 30):
        x = k * 14 * s
        d.line((x, 0, x + 192 * s, 192 * s), fill=(150, 46, 40, 255), width=2 * s)
        d.line((x + 192 * s, 0, x, 192 * s), fill=(150, 46, 40, 255), width=2 * s)
    d.rounded_rectangle((7 * s, 7 * s, 121 * s, 185 * s), radius=8 * s, outline=(222, 178, 92, 255), width=3 * s)
    mask = Image.new("L", back.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, back.size[0] - 1, back.size[1] - 1), radius=12 * s, fill=255)
    back.putalpha(Image.fromarray(np.minimum(np.asarray(back.split()[3]), np.asarray(mask))))
    seal = find("Vol29_Cut_Gems_Socket_Runes", "10_gilded_onyx*.png").resize((60 * s, 60 * s), Image.LANCZOS)
    back.alpha_composite(seal, (34 * s, 66 * s))
    sheet.paste(back.resize((128, 192), Image.LANCZOS), (128, 0))
    # suits
    for i, name in enumerate(("01_marquise_garnet", "02_star_sapphire", "03_trillion_peridot", "04_citrine_drop")):
        g = find("Vol29_Cut_Gems_Socket_Runes", name + "*.png")
        g.thumbnail((64, 64), Image.LANCZOS)
        sheet.alpha_composite(g, (256 + i * 64 + (64 - g.size[0]) // 2, (64 - g.size[1]) // 2))
    # face-card emblems, from the weapons rack and the gem pack: the Dwarf's hammer, the King's crown, the Thane's axe
    emblems = []
    rack = sorted((A / "BigWander_WeaponsRack").rglob("IndividualSprites/*.png"))
    hammer = next((f for f in rack if "Hammer" in f.name or "Mace" in f.name), rack[0])
    axe = next((f for f in rack if "Axe" in f.name), rack[1])
    emblems.append(Image.open(hammer).convert("RGBA"))
    emblems.append(find("Vol29_Cut_Gems_Socket_Runes", "14_gold_filigree*.png"))
    emblems.append(Image.open(axe).convert("RGBA"))
    for i, e in enumerate(emblems):
        e = e.crop(e.getbbox())                      # the weapon sprites sit in a lot of empty canvas
        if max(e.size) <= 32:
            e = nearest(e, 64 // max(e.size))
        e.thumbnail((64, 64), Image.LANCZOS)
        sheet.alpha_composite(e, (i * 64 + (64 - e.size[0]) // 2, 192 + (64 - e.size[1]) // 2))
    save_tga(sheet, OUT / "cards.tga")
    return hammer.name, axe.name


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
        5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def make_dice():
    sheet = Image.new("RGBA", (512, 256), (0, 0, 0, 0))
    S = 4
    for v in range(1, 7):
        img = Image.new("RGBA", (128 * S, 128 * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((10 * S, 12 * S, 118 * S, 120 * S), radius=20 * S, fill=(70, 56, 40, 120))        # shadow
        d.rounded_rectangle((8 * S, 8 * S, 116 * S, 116 * S), radius=20 * S, fill=(214, 200, 168, 255))       # bone
        d.rounded_rectangle((12 * S, 10 * S, 112 * S, 104 * S), radius=18 * S, fill=(240, 230, 206, 255))
        for px, py in PIPS[v]:
            cx, cy, r = 62 * S + px * 28 * S, 58 * S + py * 28 * S, (13 if v == 1 else 9) * S
            col = (160, 20, 24, 255) if v == 1 else (40, 26, 20, 255)
            d.ellipse((cx - r, cy - r + S, cx + r, cy + r + S), fill=(255, 250, 235, 255))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
        k = v - 1
        sheet.alpha_composite(img.resize((128, 128), Image.LANCZOS), ((k % 4) * 128, (k // 4) * 128))
    ring = Image.new("RGBA", (128 * S, 128 * S), (0, 0, 0, 0))
    ImageDraw.Draw(ring).rounded_rectangle((4 * S, 4 * S, 124 * S, 124 * S), radius=24 * S, outline=(255, 210, 90, 255), width=6 * S)
    ring = Image.alpha_composite(ring.filter(ImageFilter.GaussianBlur(4 * S)), ring)
    sheet.alpha_composite(ring.resize((128, 128), Image.LANCZOS), (256, 128))
    save_tga(sheet, OUT / "dice6.tga")


def make_drinks():
    sheet = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    for i, name in enumerate(("Beer", "Stein", "Whiskey", "Moonshine")):
        im = Image.open(next((A / "FreePixelFood").rglob(f"Sprite/Food/{name}.png"))).convert("RGBA")
        sheet.alpha_composite(nearest(im, 64 // max(im.size)), (i * 64, 0))
    save_tga(sheet, OUT / "drinks.tga")


def make_bar():
    sheet = Image.new("RGBA", (512, 128), (0, 0, 0, 0))
    sheet.alpha_composite(nearest(find("dragon-huds", "line-bar-transparent.png"), 2), (0, 0))
    save_tga(sheet, OUT / "bar.tga")


def make_button():
    b = np.asarray(find("dragon-huds", "playbutton.png")).copy()
    for x in range(17, 78):                          # the label goes: the plain body column repeats across
        b[:, x] = b[:, 16]
    plain = Image.fromarray(b)
    lit = Image.fromarray(np.clip(b.astype(int) * [1.15, 1.15, 1.25, 1], 0, 255).astype(np.uint8))
    sheet = Image.new("RGBA", (512, 256), (0, 0, 0, 0))
    sheet.alpha_composite(nearest(plain, 3), (0, 0))
    sheet.alpha_composite(nearest(lit, 3), (0, 128))
    save_tga(sheet, OUT / "button.tga")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    make_frame()
    make_felt()
    used = make_cards()
    make_dice()
    make_drinks()
    make_bar()
    make_button()
    prev = Image.new("RGBA", (1024, 1024), (40, 36, 32, 255))
    for name, xy in (("frame", (0, 0)), ("cards", (0, 512)), ("dice6", (512, 512)), ("drinks", (512, 768)),
                     ("button", (768, 768)), ("bar", (512, 900))):
        im = Image.open(OUT / f"{name}.tga")
        prev.alpha_composite(im.crop((0, 0, min(im.size[0], 1024 - xy[0]), min(im.size[1], 1024 - xy[1]))), xy)
    prev.save(ROOT / "data" / "tavern_sprites_preview.png")
    print("tavern sprites ->", OUT, "| emblems:", used)


if __name__ == "__main__":
    main()
