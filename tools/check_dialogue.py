"""python tools/check_dialogue.py

For every encounter's dialogue: can you reach PEACE (-2) using only free options (no skill check, no requirement)?
Clue gates ("need") are tracked: a free path may have to learn clues first. Lists every way to PEACE by kind."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import campaign  # noqa: E402,F401  (--campaign razorman: Razorman Christmas's content)
import coldridge  # noqa: E402

D = coldridge.DIALOGUE
STARTS = {e[0]: (e[2], e[6]) for e in coldridge.ENCOUNTERS}
PEACE, SOUR = -2, -4


def opts(node):
    return D[node][1]


def meta(node):
    return D[node][2] if len(D[node]) > 2 else {}


def option_parts(o):
    text, skill, dc, nok, nfail, req = o[:6]
    extra = o[6] if len(o) > 6 else {}
    return text, skill, dc, nok, nfail, req, extra


def free_reachable(start):
    """BFS over (node, clues) using only free options; returns the free option texts that lead to PEACE."""
    seen, out = set(), []
    stack = [(start, frozenset())]
    while stack:
        node, clues = stack.pop()
        if (node, clues) in seen or node not in D:
            continue
        seen.add((node, clues))
        clues = clues | frozenset(c for c in meta(node).get("sets", "").split(",") if c)
        for o in opts(node):
            text, skill, dc, nok, nfail, req, extra = option_parts(o)
            need = [c for c in extra.get("need", "").split(",") if c]
            if any((c[1:] in clues) if c.startswith("!") else (c not in clues) for c in need):
                continue
            if skill or req:
                continue
            if nok == PEACE:
                out.append((node, text))
            elif nok > 0:
                stack.append((nok, clues))
    return out


def all_peace(start):
    """Every option anywhere in the tree (reachable ignoring gates) that ends in PEACE: (node, text, skill, req)."""
    seen, out, stack = set(), [], [start]
    while stack:
        n = stack.pop()
        if n in seen or n not in D:
            continue
        seen.add(n)
        for o in opts(n):
            text, skill, dc, nok, nfail, req, extra = option_parts(o)
            for nx in (nok, nfail):
                if nx > 0:
                    stack.append(nx)
            if nok == PEACE:
                out.append((n, text[:60], skill, req))
    return out, seen


for eid, (name, start) in sorted(STARTS.items()):
    if not start:
        continue
    free = free_reachable(start)
    every, nodes = all_peace(start)
    print(f"== {eid} {name} (start {start}, {len(nodes)} nodes)  FREE PATH TO PEACE: {'YES' if free else 'no'}")
    for n, t in free:
        print(f"     free: [{n}] {t[:70]}")
    for n, t, sk, rq in every:
        tag = sk or rq or "free"
        print(f"     peace via {tag:12s} [{n}] {t}")
