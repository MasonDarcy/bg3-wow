"""python tools/check_skills.py

Every skill check in the dialogue, per encounter: skill, DC, and whether passing it WINS (its success line offers a
no-roll PEACE straight away) or only helps (a clue, a step closer, a follow-up roll). Plus how often each of the 18
5e skills is used. Success chances are for a typical level-1 character: +5 when proficient in the ability's skill
(+3 ability, +2 proficiency), +1 otherwise.
"""
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import campaign  # noqa: E402,F401  (--campaign razorman: Razorman Christmas's content)
import coldridge  # noqa: E402

D = coldridge.DIALOGUE
PEACE, SOUR = -2, -4
SKILLS = ["Athletics", "Acrobatics", "Sleight of Hand", "Stealth", "Arcana", "History", "Investigation", "Nature",
          "Religion", "Animal Handling", "Insight", "Medicine", "Perception", "Survival", "Deception", "Intimidation",
          "Performance", "Persuasion"]


def wins(node):
    """does this node offer a no-roll, no-requirement way straight to PEACE?"""
    return node in D and any(o[1] == "" and o[5] == "" and o[3] in (PEACE, SOUR) for o in D[node][1])


def reachable(start):
    seen, stack = set(), [start]
    while stack:
        n = stack.pop()
        if n in seen or n not in D:
            continue
        seen.add(n)
        for o in D[n][1]:
            for nx in (o[3], o[4]):
                if nx > 0:
                    stack.append(nx)
    return seen


def chance(dc, bonus):
    return max(5, min(95, (21 - (dc - bonus)) * 5))


use = collections.Counter()
for e in coldridge.ENCOUNTERS:
    eid, name, start = e[0], e[2], e[6]
    if not start:
        continue
    checks = {}
    for n in sorted(reachable(start)):
        for o in D[n][1]:
            if o[1]:
                key = (o[1], o[2], o[0][:58])
                checks[key] = "WIN" if (o[3] == PEACE or wins(o[3])) else "step"
    w = sum(1 for v in checks.values() if v == "WIN")
    print(f"== {eid} {name}: {len(checks)} checks, {w} win outright")
    for (sk, dc, text), kind in sorted(checks.items(), key=lambda kv: (kv[1], kv[0][1])):
        use[sk] += 1
        print(f"   {kind:4s} {sk:16s} DC {dc:2d}  ({chance(dc, 5):2d}% / {chance(dc, 1):2d}%)  {text}")
def needs(o):
    extra = o[6] if len(o) > 6 else {}
    return {c for c in extra.get("need", "").split(",") if c}


def sets_of(node):
    return {c for c in (D[node][2].get("sets", "") if node in D and len(D[node]) > 2 else "").split(",") if c}


def can_share_screen(a, b):
    """False when two options can never be offered together: contradictory clues (x / !x), or one only appears
    after the other was taken (it needs a clue that the other's success line teaches, and the other is one-time)."""
    na, nb = needs(a), needs(b)
    if any(("!" + c) in nb for c in na if not c.startswith("!")) or any(("!" + c) in na for c in nb if not c.startswith("!")):
        return False
    for x, y in ((a, b), (b, a)):
        once = len(x) > 6 and x[6].get("once")
        if once and needs(y) & sets_of(x[3]):
            return False
    return True


# one skill per screen: two different options using the same skill on one line reads as padding
dupes = 0
for n in sorted(D):
    opts = [o for o in D[n][1] if o[1]]
    for i, a in enumerate(opts):
        for b in opts[i + 1:]:
            if a[1] == b[1] and a[0] != b[0] and can_share_screen(a, b):
                dupes += 1
                print(f"!! node {n}: two {a[1]} options - '{a[0][:40]}' / '{b[0][:40]}'")
print()
print(f"same-skill duplicates on one screen: {dupes}")
print("skill use: " + ", ".join(f"{s} {use[s]}" for s in SKILLS))
print("unused: " + (", ".join(s for s in SKILLS if not use[s]) or "none"))
