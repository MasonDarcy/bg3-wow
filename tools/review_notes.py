"""The host's placement review (`/bg3 review` in game, or `.dnd review`; DndPlacement.cpp ReviewMessage): how far the walk
has got, and every note left on a group, with its zone and where its creatures stand (SPOILERS: the encounters' names
and places).

    python tools/review_notes.py             the notes, and the count of groups marked good / noted / not looked at yet
    python tools/review_notes.py --all       every group, marked or not
    python tools/review_notes.py --test      the test realm's marks
    python tools/review_notes.py --clear ID  forget a group's mark (once its note is dealt with), so the walk comes back
                                             to it
"""
import argparse
import sys

import hostctl
from coldridge import ENCOUNTERS, ZONES

CLOSED = 99


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--clear", type=int, action="append", default=[])
    a = ap.parse_args()
    db = "bg3_characters_test" if a.test else "bg3_characters"
    for eid in a.clear:
        hostctl.sql(f"DELETE FROM {db}.dnd_placement_review WHERE encounter_id = {int(eid)}")
        print(f"cleared {eid}")
    if a.clear:
        return 0
    rows = hostctl.sql(f"SELECT encounter_id, verdict, note, reviewer, at FROM {db}.dnd_placement_review")
    marks = {int(r[0]): r[1:] for r in rows}
    zones = {z[0]: z for z in ZONES}
    built = [e for e in ENCOUNTERS if zones.get(e[1]) and zones[e[1]][2] < CLOSED]
    built.sort(key=lambda e: (zones[e[1]][2], e[1], e[0]))
    good = sum(1 for e in built if marks.get(e[0], ("",))[0] == "good")
    noted = sum(1 for e in built if marks.get(e[0], ("",))[0] == "note")
    print(f"placement review ({'test' if a.test else 'play'} realm): {len(built)} groups - {good} good, {noted} with notes, "
          f"{len(built) - good - noted} not looked at yet")
    for e in built:
        m = marks.get(e[0])
        if not a.all and (not m or m[0] != "note"):
            continue
        zone = zones[e[1]][1]
        lead = e[-1][0]
        where = f"guid {lead[0]} at ({lead[2]:.1f}, {lead[3]:.1f}, {lead[4]:.1f})"
        state = "-" if not m else ("good" if m[0] == "good" else f"NOTE: {m[1]}  ({m[2]}, {m[3]})")
        print(f"  {e[0]:>4}  {zone:<18} {e[2]:<34} {len(e[-1])} spawn(s), leader {where}\n        {state}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
