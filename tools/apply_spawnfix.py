"""Folds the placement fixes from `.dnd spawncheck fix` (server/logs/dnd_spawnfix.json) into the zone data files (tools/coldridge.py, tools/dunmorogh.py), so
they survive the next `python tools/make_world_sql.py`.

  python tools/apply_spawnfix.py
  python tools/apply_spawnfix.py razorman     Razorman Christmas: the fixes its test realm wrote, into tools/rm_*.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAZORMAN = len(sys.argv) > 1 and sys.argv[1] == "razorman"
FIXES = ROOT / ("server-razorman-test" if RAZORMAN else "server") / "logs" / "dnd_spawnfix.json"
DATA_FILES = sorted((ROOT / "tools").glob("rm_*.py")) if RAZORMAN else [ROOT / "tools" / "coldridge.py", ROOT / "tools" / "dunmorogh.py", ROOT / "tools" / "lochmodan.py", ROOT / "tools" / "wetlands.py",
              ROOT / "tools" / "arathi.py", ROOT / "tools" / "badlands.py",
              ROOT / "tools" / "searinggorge.py", ROOT / "tools" / "ironforge.py", ROOT / "tools" / "stormwind.py",
              ROOT / "tools" / "elwynn.py", ROOT / "tools" / "undercity.py",
              ROOT / "tools" / "thunderbluff.py", ROOT / "tools" / "orgrimmar.py"]
CUSTOM_GUID = 9000000


def main():
    if not FIXES.exists():
        print("no fixes file - run .dnd spawncheck fix first")
        return
    fixes = json.loads(FIXES.read_text())
    # each zone's data file names its spawns "(CUSTOM_GUID + n, ..." (coldridge.py) or "(G + n, ..." (dunmorogh.py)
    files = {f: f.read_text(encoding="utf-8") for f in DATA_FILES}
    done = 0
    for guid, (x, y, z) in fixes.items():
        n = int(guid) - CUSTOM_GUID
        for f, s in files.items():
            rx = re.compile(r"\((CUSTOM_GUID|G) \+ " + str(n) + r", (\d+), (-?[\d.]+), (-?[\d.]+), (-?[\d.]+), (-?[\d.]+)\)")
            m = rx.search(s)
            if m:
                new = f"({m.group(1)} + {n}, {m.group(2)}, {x:.1f}, {y:.1f}, {z:.1f}, {m.group(6)})"
                files[f] = s[:m.start()] + new + s[m.end():]
                done += 1
                print(f"guid {guid} ({f.name}): ({m.group(3)}, {m.group(4)}) -> ({x:.1f}, {y:.1f})")
                break
        else:
            print(f"guid {guid}: not found in the zone data files")
    for f, s in files.items():
        f.write_text(s, encoding="utf-8", newline="\n")
    FIXES.replace(FIXES.with_suffix(".applied.json"))
    print(f"{done} spawns updated")


if __name__ == "__main__":
    main()
