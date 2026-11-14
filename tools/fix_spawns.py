"""One step for placing encounter NPCs properly, after adding or moving spawns in tools/coldridge.py:

  python tools/fix_spawns.py          check every encounter spawn against the collision data and report
  python tools/fix_spawns.py fix      ...and move the bad ones to the nearest good spot, fold the new positions into
                                      tools/coldridge.py and regenerate the SQL (restart the server to load it)

Needs the BG3 worldserver running (it does the checking - navmesh, sight lines and slopes - over SOAP on localhost).
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    fix = len(sys.argv) > 1 and sys.argv[1] == "fix"
    print(gm.run(".dnd spawncheck fix" if fix else ".dnd spawncheck"))
    if fix and (ROOT / "server" / "logs" / "dnd_spawnfix.json").exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "apply_spawnfix.py")], check=True)
        subprocess.run([sys.executable, str(ROOT / "tools" / "make_world_sql.py")], check=True)
        print("Done. The live creatures have already moved; restart the server (Play-BG3.cmd -Restart) to reload the data.")
