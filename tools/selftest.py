"""Run the mod-dnd self-test jig on the BG3 worldserver and print its report.

    python tools/selftest.py                 the quick suites (~12 min): every action, spell, class feature, feat, level-up
                                             choice, the builder, tavern, treats, weather, and the fights that could hang
    python tools/selftest.py wizard.         only tests whose name contains "wizard."
    python tools/selftest.py fighter.trip    one test
    python tools/selftest.py world.          the slow world suites (~45 min): every real encounter fought for two rounds
                                             and won (world.fight.*), every conversation walked to an ending three ways
                                             (world.talk.*). Encounters with a real player nearby are skipped.
    python tools/selftest.py all             everything

Headless bot characters (one per class, dwarves and gnomes) are spawned in an empty stretch of the Shimmering Flats -
or, for the world suites, next to the real encounter - and cast every action through the real spell path, with the
dice rigged so each result is checked by number (DndTest.cpp). Exits 1 if anything failed.
Only talks to this project's server (SOAP on 127.0.0.1:7979); needs the worldserver running (Play-BG3.cmd -NoClient).
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gm  # noqa: E402

REPORT = Path(__file__).resolve().parent.parent / "server" / "logs" / "dnd_selftest.log"


def main():
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    before = REPORT.stat().st_mtime if REPORT.exists() else 0
    reply = gm.run(f".dnd selftest {flt}".strip())
    print(reply.strip())
    if "started" not in reply:
        return 2
    # wait for the server to start a fresh report, then follow it
    deadline = time.time() + 15
    while time.time() < deadline and (not REPORT.exists() or REPORT.stat().st_mtime == before):
        time.sleep(0.2)
    shown, failed = 0, None
    deadline = time.time() + 13 * 3600    # (the campaign alone can take hours: it gives itself 12)
    while time.time() < deadline:
        lines = REPORT.read_text(encoding="utf-8", errors="replace").splitlines() if REPORT.exists() else []
        for line in lines[shown:]:
            print(line, flush=True)
            if line.startswith("DONE"):
                failed = "failed 0" not in line
        shown = len(lines)
        if failed is not None:
            return 1 if failed else 0
        time.sleep(0.5)
    print("timed out waiting for the run to finish")
    return 2


if __name__ == "__main__":
    sys.exit(main())
