"""Renders addon/DnD/hurt.tga: the blood-splatter vignette that flashes over the screen when you take damage.

512x512 RGBA: a dark red edge vignette with splatter blobs and drips around the border, clear in the middle.
Run: python tools/make_blood.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from make_dice import write_tga

ROOT = Path(__file__).resolve().parent.parent
N = 512


def main():
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:N, 0:N] / (N - 1) * 2 - 1
    # edge vignette: nothing in the middle, thick at the borders and corners
    edge = np.maximum(np.abs(xx), np.abs(yy)) ** 6 * 0.75 + (xx ** 2 + yy ** 2) ** 2 * 0.12
    alpha = np.clip(edge, 0, 1)
    # splatter: blobs and drips hugging the border
    blobs = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(blobs)
    for _ in range(70):
        side = rng.integers(4)
        t = rng.random() * N
        depth = abs(rng.normal(0, 40))
        x, y = [(t, depth), (t, N - depth), (depth, t), (N - depth, t)][side]
        r = rng.random() ** 2 * 26 + 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=int(160 + rng.random() * 95))
        # little satellite droplets
        for _ in range(rng.integers(0, 5)):
            a = rng.random() * 2 * math.pi
            dist = r + rng.random() * r * 2.5
            rr = rng.random() * r * 0.35 + 1
            px, py = x + math.cos(a) * dist, y + math.sin(a) * dist
            d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=200)
    # drips running down from the top edge
    for _ in range(14):
        x = rng.random() * N
        w = rng.random() * 6 + 3
        length = rng.random() * 110 + 30
        d.rectangle([x - w / 2, 0, x + w / 2, length], fill=210)
        d.ellipse([x - w, length - w, x + w, length + w], fill=220)
    blobs = blobs.filter(ImageFilter.GaussianBlur(1.6))
    alpha = np.clip(alpha + np.asarray(blobs) / 255 * 0.9, 0, 1)
    # colour: deep red with darker, wetter centres in the splats
    shade = 0.55 + 0.45 * rng.random((N, N)) * 0.3
    rgb = np.zeros((N, N, 3))
    rgb[..., 0] = 120 * shade + 40 * alpha
    rgb[..., 1] = 6 * shade
    rgb[..., 2] = 8 * shade
    img = np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8)
    out = Image.fromarray(img, "RGBA")
    write_tga(out, ROOT / "addon" / "DnD" / "hurt.tga")
    bg = Image.new("RGBA", (N, N), (90, 110, 140, 255))
    bg.alpha_composite(out)
    bg.save(ROOT / "data" / "hurt_preview.png")
    print("wrote addon/DnD/hurt.tga")


if __name__ == "__main__":
    main()
