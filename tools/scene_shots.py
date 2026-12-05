"""Pictures of the finds laid out with props (SPOILERS: they show where the finds are): one shot per treat through
benilla's scene viewer (`WOW_CAPTURE=bg3-scene`, the dev build), from where a player walking up from the valley would
first see it - to check the props sit on the ground at a sensible size, before anything goes on a server.

    python tools/scene_shots.py coldridge [ids...] [--out DIR] [--far 9] [--high 3.5] [--data DIR]
    python tools/scene_shots.py rm:DOWNS [ids...]       (Razorman Christmas: a zone of tools/rm_treats.py)

--data: another client Data folder (one with the new patch-D in it, while the play client is running on the old one).

Needs the patch with the props' display rows in client\\Data (python tools/make_patch.py, then scripts/start.ps1 copies
it - or copy data\\patch-build\\patch-D.MPQ by hand while no Wow.exe is running).
"""
import argparse
import importlib
import math
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import props  # noqa: E402
import terrain  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BENILLA = Path(r"C:\dev\benilla-wotlk")


def scene(t, ground, far, high, mapid=0):
    x, y, o = t["at"][0], t["at"][1], t["at"][-1]
    fixed = len(t["at"]) == 4                # a find on a building's floor (a city): its own height, no terrain under it
    z = t["at"][2] if fixed else ground.height(x, y)

    # the eye stands `far` metres out, as near the treat's facing as gives a clear view over the ground (doodads such
    # as trees aren't checked: try --far smaller if one is in the way)
    def eye(a):
        ex, ey = x + far * math.cos(a), y + far * math.sin(a)
        if fixed:
            return 0.0, ex, ey, z + high
        ez = (ground.height(ex, ey) or z) + high
        clear = 0.0
        for k in range(1, 10):
            f = k / 10
            g = ground.height(x + (ex - x) * f, y + (ey - y) * f) or z
            clear = min(clear, (z + 0.6 + (ez - z - 0.6) * f) - g - 0.3)
        return clear, ex, ey, ez
    tries = [eye(o + d * math.pi / 8) for d in (0, 1, -1, 2, -2, 3, -3, 4)]
    _, ex, ey, ez = next((e for e in tries if e[0] >= 0), max(tries))
    lines = [f"map {mapid}", f"eye {ex:.2f} {ey:.2f} {ez:.2f}", f"look {x:.2f} {y:.2f} {z + 0.6:.2f}", "minute 720"]
    if t.get("tell_m"):
        lines.append(f"go {props.PROPS[t['tell']][0]} {x} {y} {z:.2f} {o:.3f} {props.scale(t['tell'], t['tell_m'])}")
    for key, dx, dy, po, metres in t.get("props", ()):
        px, py, po = props.place(x, y, o, dx, dy, po)
        pz = z if t.get("seat") == "tell" else ground.height(px, py)
        lines.append(f"go {props.PROPS[key][0]} {px:.2f} {py:.2f} {pz:.2f} {po:.3f} {props.scale(key, metres)}")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zone")
    ap.add_argument("ids", nargs="*", type=int)
    ap.add_argument("--out", default=str(ROOT / "data" / "scenes"))
    ap.add_argument("--far", type=float, default=7.0)
    ap.add_argument("--high", type=float, default=2.4)
    ap.add_argument("--data", default=str(ROOT / "client" / "Data"))
    a = ap.parse_args()
    if a.zone.startswith("rm:"):
        import rm_treats
        mod = getattr(rm_treats, a.zone[3:])
        ZONES = rm_treats.ZONES
    else:
        mod = importlib.import_module(f"treats_{a.zone}")
        from make_treats_sql import ZONES
    mapid = next((m for _, m, zm, _ in ZONES if zm is mod), 0)
    ground = terrain.Terrain(terrain.MAPS[mapid])
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    exe = BENILLA / "target" / "play" / "benilla.exe"
    for t in mod.TREATS:
        if not t.get("at") or (a.ids and t["id"] not in a.ids):
            continue
        f = out / f"{t['id']}.scene"
        f.write_text(scene(t, ground, a.far, a.high, mapid), newline="\n")
        env = dict(os.environ, WOW_CAPTURE="bg3-scene", BG3_SCENE=str(f), WOW_DATA=a.data,
                   WOW_CAPTURE_OUT=str(out / f"{t['id']}.png"))
        r = subprocess.run([str(exe)], env=env, cwd=BENILLA, capture_output=True, text=True, timeout=180)
        print(t["id"], "ok" if r.returncode == 0 else f"exit {r.returncode}: {r.stderr[-300:]}", flush=True)


if __name__ == "__main__":
    main()
