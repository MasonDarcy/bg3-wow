"""SPOILERS (it prints flag names). Checks the story's threads hold together (tools/story.py and every conversation):
flags read but never set (a condition that can never come true), flags set but never read (a choice that changes
nothing), factions nobody moves, and threads nothing can open.

    python tools/check_story.py
"""
import re
import sys

import campaign  # noqa: E402,F401  (--campaign razorman: Razorman Christmas's content)
import quests
import story
from coldridge import DIALOGUE

STAGES, _PLACES = quests.compile_into(story)      # the quests (tools/quests.py): Journal threads, hint rumours, stages

FLAG = re.compile(r"^(!?)story:([a-z0-9_]+)")


def effects_flags(effects):
    out, reps = set(), set()
    for e in filter(None, (x.strip() for x in effects.split(","))):
        if e.startswith("rep:"):
            reps.add(re.split(r"[+-]", e[4:])[0])
        elif not e.startswith("lean"):
            out.add(e.lstrip("!").split("=")[0])
    return out, reps


def cond_flags(cond):
    # (anywhere in a condition: inside "count:story:a|story:b>=1" too)
    return set(re.findall(r"story:([a-z0-9_]+)", cond))


def main():
    sets, reads, moved = {}, {}, set()

    def setf(flags, where):
        for f in flags:
            sets.setdefault(f, []).append(where)

    def readf(flags, where):
        for f in flags:
            reads.setdefault(f, []).append(where)

    for nid, node in DIALOGUE.items():
        extra = node[2] if len(node) > 2 else {}
        f, r = effects_flags(extra.get("story", ""))
        setf(f, f"node {nid}")
        moved |= r
        for i, opt in enumerate(node[1], 1):
            o = opt[6] if len(opt) > 6 else {}
            readf(cond_flags(o.get("need", "")), f"node {nid} option {i}")
    for eid, hows in story.OUTCOMES.items():
        for how, eff in hows.items():
            f, r = effects_flags(eff)
            setf(f, f"encounter {eid} {how}")
            moved |= r
    for tid, _title, items in story.THREADS:
        for k, (cond, _text) in enumerate(items):
            readf(cond_flags(cond), f"thread {tid} entry {k}")
    wrong_starts = []
    for eid, alts in story.STARTS.items():
        for cond, node in alts:
            readf(cond_flags(cond), f"encounter {eid} start")
            if node not in DIALOGUE or node // 100 != eid:
                wrong_starts.append(f"  BAD START  encounter {eid} opens on {node}, not one of its own lines")
    for eid, cond in story.ABSENT.items():
        readf(cond_flags(cond), f"encounter {eid} absent")
    for guid, cond in story.WORLD:
        readf(cond_flags(cond), f"world spawn {guid}")
    for i, (_zone, cond, _text) in enumerate(story.RUMORS, 1):
        readf(cond_flags(cond), f"rumor {i}")
    for _sort, sid, _title, cond, effects, *_rest in STAGES:
        readf(cond_flags(cond), f"stage {sid}")
        f, r = effects_flags(effects)
        setf({x for x in f if not x.startswith(("take:", "give:"))}, f"stage {sid}")
        moved |= r

    # "found:<flag>" in the story's own conditions: a real find's flag (check_treats.ZONES lists every zone's finds)
    import check_treats
    flags = {t["flag"] for _, m in check_treats.ZONES for t in m.TREATS if t.get("flag")}
    conds = [c for _, _, items in story.THREADS for c, _ in items] + [c for alts in story.STARTS.values() for c, _ in alts]
    conds += list(story.ABSENT.values()) + [c for _, c in story.WORLD] + [c for _, c, _ in story.RUMORS]
    conds += [row[3] for row in STAGES]
    for cond in conds:
        for f in re.findall(r"found:([a-z_]+)", cond):
            if f not in flags:
                wrong_starts.append(f"  NO SUCH FIND  found:{f} (in '{cond}')")
    bad = len(wrong_starts)
    print("\n".join(wrong_starts)) if wrong_starts else None
    never_set = sorted(set(reads) - set(sets))
    never_read = sorted(set(sets) - set(reads))
    print(f"story flags: {len(sets)} set, {len(reads)} read; {len(story.THREADS)} threads, {len(story.FACTIONS)} factions")
    for f in never_set:
        bad += 1
        print(f"  READ BUT NEVER SET  {f}: {', '.join(reads[f][:4])}")
    for f in never_read:
        print(f"  set, never read     {f}: {', '.join(sets[f][:4])}")
    for fid, name, _ in story.FACTIONS:
        if fid not in moved:
            print(f"  nobody moves        {name}")
    for tid, title, items in story.THREADS:
        if not any(cond_flags(c) <= set(sets) for c, _ in items):
            bad += 1
            print(f"  THREAD NEVER OPENS  {title}")
    print("ok" if not bad else f"{bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
