"""Renders the addon's dice as tumbling sprite sheets: the d20 (skill checks, attack rolls) and the damage dice.

  addon/DnD/dice1.tga, dice2.tga   the d20: 1024x1024, 4x4 cells of 256 px = 32 frames (crimson and gold)
  addon/DnD/d4.tga ... d12.tga     damage dice: 1024x512, 8x4 cells of 128 px = 32 frames, bone-white so the addon can
                                   tint them by damage type
  addon/DnD/DnDDice.lua            per die: where the landed face's number goes (the addon writes the roll there)

Frames 0-30 are the tumble (a fast spin settling onto face 0, facing you); frame 31 is the landed die with face 0 left
blank. Flat-shaded faces, edges and engraved numbers, rendered at 4x and downsampled.
  d4 tetrahedron, d6 cube, d8 octahedron, d10 pentagonal trapezohedron, d12 dodecahedron, d20 icosahedron.
Run: python tools/make_dice.py
"""
import math
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "addon" / "DnD"
FONT = r"C:\Windows\Fonts\georgiab.ttf"
SS = 4                      # supersampling
FRAMES = 32
LIGHT = np.array([-0.45, 0.6, 0.75])
LIGHT /= np.linalg.norm(LIGHT)
PHI = (1 + 5 ** 0.5) / 2

D20_STYLE = dict(face=(118, 18, 28), edge=(222, 178, 92, 255), text=(236, 196, 110, 255))
BONE_STYLE = dict(face=(226, 220, 205), edge=(255, 250, 235, 255), text=(40, 28, 20, 255), ambient=0.6, diffuse=0.45)


# ---------------------------------------------------------------- solids: vertices + faces (outward, ordered)
def faces_from_normals(V, normals):
    """each face = the vertices furthest along its normal, ordered around it"""
    faces = []
    for n in normals:
        n = n / np.linalg.norm(n)
        d = V @ n
        idx = [i for i in range(len(V)) if d[i] > d.max() - 1e-6]
        c = V[idx].mean(0)
        a = V[idx[0]] - c
        a /= np.linalg.norm(a)
        b = np.cross(n, a)
        idx.sort(key=lambda i: math.atan2(np.dot(V[i] - c, b), np.dot(V[i] - c, a)))
        faces.append(idx)
    return faces


def solid(sides):
    if sides == 4:
        V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
        return V, faces_from_normals(V, -V)
    if sides == 6:
        V = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
        N = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
        return V, faces_from_normals(V, N)
    if sides == 8:
        V = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
        N = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float)
        return V, faces_from_normals(V, N)
    if sides == 10:
        # pentagonal trapezohedron: a zig-zag ring and two apexes, heights solved so every kite is flat
        h = 0.12
        ring = [np.array([math.cos(k * math.pi / 5), math.sin(k * math.pi / 5), h if k % 2 == 0 else -h]) for k in range(10)]
        A, B, C = ring[9], ring[0], ring[1]                  # down, up, down around a top kite
        n = np.cross(B - A, C - A)
        H = A[2] + (n[0] * A[0] + n[1] * A[1]) / n[2]        # plane through A, B, C meets the axis at z = H
        V = np.array(ring + [np.array([0, 0, H]), np.array([0, 0, -H])])
        faces = []
        for j in range(5):
            k = 2 * j
            faces.append([10, (k - 1) % 10, k, (k + 1) % 10])           # top kites around the even (upper) ring points
            faces.append([11, k, (k + 1) % 10, (k + 2) % 10])            # bottom kites around the odd (lower) ones
        out = []
        for f in faces:
            P = V[f]
            nn = np.cross(P[1] - P[0], P[2] - P[0])
            if np.dot(nn, P.mean(0)) < 0:
                f = [f[0]] + f[1:][::-1]
            out.append(f)
        return V, out
    if sides == 12:
        V = [[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        for a in (-1, 1):
            for b in (-1, 1):
                V += [[0, a / PHI, b * PHI], [a / PHI, b * PHI, 0], [a * PHI, 0, b / PHI]]
        V = np.array(V, float)
        N = []
        for a in (-1, 1):
            for b in (-1, 1):
                N += [[0, a * PHI, b], [a, 0, b * PHI], [a * PHI, b, 0]]
        return V, faces_from_normals(V, np.array(N, float))
    if sides == 20:
        V = np.array([[-1, PHI, 0], [1, PHI, 0], [-1, -PHI, 0], [1, -PHI, 0], [0, -1, PHI], [0, 1, PHI], [0, -1, -PHI],
                      [0, 1, -PHI], [PHI, 0, -1], [PHI, 0, 1], [-PHI, 0, -1], [-PHI, 0, 1]], float)
        N = np.array([V[list(f)].mean(0) for f in [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9),
                     (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
                     (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]])
        return V, faces_from_normals(V, N)
    raise ValueError(sides)


def rot_to(a, b):
    v = np.cross(a, b)
    c = np.dot(a, b)
    if np.linalg.norm(v) < 1e-9:
        return np.eye(3) if c > 0 else np.diag([1.0, -1.0, -1.0])
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + vx + vx @ vx * (1 / (1 + c))


def axis_angle(axis, ang):
    axis = axis / np.linalg.norm(axis)
    x, y, z = axis
    c, s = math.cos(ang), math.sin(ang)
    return np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                     [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                     [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])


class Die:
    def __init__(self, sides):
        self.sides = sides
        self.V, self.F = solid(sides)
        self.C = np.array([self.V[f].mean(0) for f in self.F])
        normals = []
        for f in self.F:
            P = self.V[f]
            n = np.cross(P[1] - P[0], P[2] - P[0])
            normals.append(n / np.linalg.norm(n))
        self.N = np.array(normals)
        # each face's "up" for its number: the far apex of a kite / triangle, the middle of the top edge of a square
        self.up = []
        for i, f in enumerate(self.F):
            P = self.V[f]
            if sides == 10:
                u = P[0] - self.C[i]                         # the apex
            elif len(f) == 4:
                u = (P[0] + P[1]) / 2 - self.C[i]
            else:
                u = P[0] - self.C[i]
            self.up.append(u / np.linalg.norm(u))
        # numbers: face 0 is the highest; opposite faces add up to sides + 1 (the d4 has no opposite faces)
        n = len(self.F)
        self.numbers = [0] * n
        if sides == 4:
            self.numbers = [4, 3, 2, 1]
        else:
            free = list(range(n))
            hi = sides
            while free:
                i = free.pop(0)
                j = min(free, key=lambda k: np.dot(self.N[i], self.N[k]))
                free.remove(j)
                self.numbers[i], self.numbers[j] = hi, sides + 1 - hi
                hi -= 1
        # landed pose: face 0 toward the viewer, its number upright, a slight tilt
        R1 = rot_to(self.N[0], np.array([0, 0, 1.0]))
        top = R1 @ self.up[0]
        R2 = axis_angle(np.array([0, 0, 1.0]), math.atan2(top[0], top[1]))
        self.RF = axis_angle(np.array([1.0, 0, 0]), -0.12) @ R2 @ R1
        self.radius = np.linalg.norm(self.V, axis=1).max()


font_cache = {}


def text_image(txt, px, color):
    key = (txt, px, color)
    if key not in font_cache:
        font = ImageFont.truetype(FONT, px)
        box = font.getbbox(txt)
        w, h = box[2] - box[0], box[3] - box[1]
        im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((4 - box[0], 4 - box[1]), txt, font=font, fill=color)
        font_cache[key] = im
    return font_cache[key]


def render(die, R, cell, style, blank_front=False):
    size = cell * SS
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    scale = size * 0.44 / die.radius
    c = size / 2
    face_col = np.array(style["face"], float)

    def proj(p):
        return (c + p[0] * scale, c - p[1] * scale)

    verts = die.V @ R.T
    norms = die.N @ R.T
    cents = die.C @ R.T
    ups = np.array(die.up) @ R.T
    for i in sorted(range(len(die.F)), key=lambda i: cents[i][2]):
        nrm = norms[i]
        if nrm[2] <= 0.02:
            continue
        pts = [proj(verts[k]) for k in die.F[i]]
        lam = max(0.0, np.dot(nrm, LIGHT))
        refl = 2 * np.dot(nrm, LIGHT) * nrm - LIGHT
        spec = max(0.0, refl[2]) ** 24
        col = face_col * (style.get("ambient", 0.32) + style.get("diffuse", 0.78) * lam) + 120 * spec
        draw.polygon(pts, fill=tuple(int(min(255, v)) for v in col) + (255,))
        if not (blank_front and i == 0):
            num = die.numbers[i]
            txt = str(num) + ("." if num in (6, 9) and die.sides >= 8 else "")
            up = ups[i]
            right = np.cross(up, nrm)
            # the face's inradius sizes the number
            P = verts[die.F[i]]
            inr = min(np.linalg.norm(np.cross(P[(k + 1) % len(P)] - P[k], cents[i] - P[k])) / np.linalg.norm(P[(k + 1) % len(P)] - P[k])
                      for k in range(len(P)))
            world_h = inr * (0.85 if len(P) == 3 else 0.75)
            timg = text_image(txt, 160, style["text"])
            k = world_h * scale / 160
            U = np.array([right[0], -right[1]]) * k
            D = np.array([-up[0], up[1]]) * k
            M = np.array([[U[0], D[0]], [U[1], D[1]]])
            if abs(np.linalg.det(M)) < 1e-6:
                continue
            Mi = np.linalg.inv(M)
            sc = np.array(proj(cents[i] - up * inr * (0.08 if len(P) == 3 else 0.0)))
            tc = np.array([timg.width / 2, timg.height / 2])
            a, b = Mi[0]
            d, e = Mi[1]
            layer = timg.transform((size, size), Image.AFFINE,
                                   (a, b, tc[0] - (a * sc[0] + b * sc[1]), d, e, tc[1] - (d * sc[0] + e * sc[1])),
                                   resample=Image.BILINEAR)
            if lam < 1 and "ambient" not in style:
                layer.putalpha(layer.getchannel("A").point(lambda v, m=0.45 + 0.55 * lam: int(v * m)))
            img.alpha_composite(layer)
        draw.line(pts + [pts[0]], fill=style["edge"], width=int(cell / 116 * 2.2 * SS), joint="curve")
    return img.resize((cell, cell), Image.LANCZOS)


def write_tga(img, path):
    """uncompressed 32-bit, bottom-left origin (what the 3.3.5 client reads most reliably)"""
    w, h = img.size
    px = np.array(img.convert("RGBA"))[::-1]
    header = struct.pack("<BBBHHBHHHHBB", 0, 0, 2, 0, 0, 0, 0, 0, w, h, 32, 8)
    Path(path).write_bytes(header + px[:, :, [2, 1, 0, 3]].tobytes())


def frames_for(die, cell, style, seed):
    rng = np.random.default_rng(seed)
    axis = rng.normal(size=3) + np.array([0.7, 0.45, 0.55])
    axis2 = rng.normal(size=3) * 0.5 + np.array([-0.3, 0.9, 0.2])
    out = []
    for k in range(FRAMES - 1):
        t = k / (FRAMES - 2)
        ease = (1 - t) ** 2.6
        R = die.RF @ axis_angle(axis, 7.5 * math.pi * ease) @ axis_angle(axis2, 2.0 * math.pi * ease)
        out.append(render(die, R, cell, style))
    out.append(render(die, die.RF, cell, style, blank_front=True))
    return out


def sheet(frames, cell, cols, rows):
    img = Image.new("RGBA", (cell * cols, cell * rows), (0, 0, 0, 0))
    for i, f in enumerate(frames[:cols * rows]):
        img.paste(f, ((i % cols) * cell, (i // cols) * cell))
    return img


def front_offset(die):
    """where face 0's centre lands in the landed frame, as a fraction of the cell (x right, y up)"""
    p = die.RF @ die.C[0]
    s = 0.44 / die.radius
    return p[0] * s, p[1] * s


def main():
    lua = ["-- generated by tools/make_dice.py: landed-face centre per die (fraction of the sprite, x right / y up)",
           "DnDDice = {"]
    # the d20: the big skill-check die (two sheets of 256 px cells)
    d20 = Die(20)
    frames = frames_for(d20, 256, D20_STYLE, 20)
    write_tga(sheet(frames[:16], 256, 4, 4), OUT / "dice1.tga")
    write_tga(sheet(frames[16:], 256, 4, 4), OUT / "dice2.tga")
    frames[-1].save(ROOT / "data" / "dice_preview_final.png")
    ox, oy = front_offset(d20)
    lua.append(f"    [20] = {{ x = {ox:.3f}, y = {oy:.3f} }},")
    # damage dice: one 8x4 sheet of 128 px cells each
    previews = []
    for sides in (4, 6, 8, 10, 12):
        die = Die(sides)
        frames = frames_for(die, 128, BONE_STYLE, sides)
        write_tga(sheet(frames, 128, 8, 4), OUT / f"d{sides}.tga")
        previews += [frames[10], frames[-1]]
        ox, oy = front_offset(die)
        lua.append(f"    [{sides}] = {{ x = {ox:.3f}, y = {oy:.3f} }},")
    lua.append("}")
    (OUT / "DnDDice.lua").write_text("\n".join(lua) + "\n", encoding="utf-8", newline="\n")
    strip = Image.new("RGBA", (128 * len(previews), 128), (40, 40, 48, 255))
    for i, f in enumerate(previews):
        strip.alpha_composite(f, (128 * i, 0))
    strip.save(ROOT / "data" / "dice_preview_damage.png")
    print("wrote dice1/dice2 (d20), d4, d6, d8, d10, d12 and DnDDice.lua")


if __name__ == "__main__":
    main()
