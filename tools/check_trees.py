"""Finds the mod's creature spawns standing inside a tree (or other big doodad) - something the collision-based
spawncheck can't see, because a tree's canopy has no collision. Reads the doodad placements (MDDF) of each map tile
the spawns are on from the client's ADTs.

    python tools/check_trees.py            every custom spawn (guid >= 9000000) on map 0 within 2.5 m of a tree trunk
"""
import math
import struct
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mpq  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
T = 533.33333
from hostenv import MYSQL_EXE
MYSQL = str(MYSQL_EXE)
NEAR = 2.5


def doodads(chain, tx, ty):
    data = chain.read(f"World\\Maps\\Azeroth\\Azeroth_{tx}_{ty}.adt")
    if not data:
        return []
    pos, names, offs, out = 0, b"", (), []
    while pos + 8 <= len(data):
        tag, size = data[pos:pos + 4][::-1].decode("latin1"), struct.unpack_from("<I", data, pos + 4)[0]
        body = data[pos + 8:pos + 8 + size]
        if tag == "MMDX":
            names = body
        elif tag == "MMID":
            offs = struct.unpack(f"<{size // 4}I", body)
        elif tag == "MDDF":
            for i in range(0, size, 36):
                nid, _, px, ph, pz = struct.unpack_from("<II3f", body, i)     # (x, height, z) in ADT space
                o = offs[nid]
                out.append((names[o:names.index(b"\0", o)].decode("latin1").split("\\")[-1], 32 * T - pz, 32 * T - px,
                            ph))
        pos += 8 + size
    return out


def main():
    pw = dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]
    rows = subprocess.run([MYSQL, "-uacore", f"-p{pw}", "-P3308", "-h127.0.0.1", "-N", "-e",
                           "SELECT c.guid, t.name, c.position_x, c.position_y, c.position_z FROM bg3_world.creature c JOIN "
                           "bg3_world.creature_template t ON t.entry = c.id WHERE c.map = 0 AND c.guid >= 9000000"],
                          capture_output=True, text=True).stdout.splitlines()
    chain = mpq.Chain()
    cache, bad = {}, 0
    for row in rows:
        guid, name, x, y, z = row.split("\t")
        x, y, z = float(x), float(y), float(z)
        tile = (int(32 - y / T), int(32 - x / T))
        if tile not in cache:
            cache[tile] = [d for d in doodads(chain, *tile) if "TREE" in d[0].upper()]
        for dname, dx, dy, dh in cache[tile]:
            d = math.hypot(dx - x, dy - y)
            if d < NEAR and abs(dh - z) < 20:      # a tree on the mountain above a hall doesn't count (Ironforge)
                print(f"{guid} {name} ({x:.1f}, {y:.1f}): {d:.1f} m from {dname}")
                bad += 1
    chain.close()
    print(f"{len(rows)} spawns checked, {bad} in a tree")


if __name__ == "__main__":
    main()
