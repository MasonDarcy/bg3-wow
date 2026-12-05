"""python tools/check_treats.py - a consistency pass over every zone's treats (SPOILERS in the output).

Checks: the texts each kind needs (passive: look / found / claim; active: success / fail), free_text with `free`, that
every item given exists in the world database, that every flag is used by a conversation or as another treat's
`hint`, and prints each zone's balance: games by kind, DC spread, rewards.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_treats_sql  # noqa: E402
import treats_coldridge  # noqa: E402
import treats_dunmorogh  # noqa: E402
import treats_lochmodan  # noqa: E402
import treats_wetlands  # noqa: E402
import treats_arathi  # noqa: E402
import treats_badlands  # noqa: E402
import treats_searinggorge  # noqa: E402
import treats_ironforge  # noqa: E402
import treats_stormwind  # noqa: E402
import treats_elwynn  # noqa: E402
import treats_undercity  # noqa: E402
import treats_thunderbluff  # noqa: E402
import treats_orgrimmar  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
from hostenv import MYSQL_EXE
MYSQL = str(MYSQL_EXE)
ZONES = (("Coldridge", treats_coldridge), ("Dun Morogh", treats_dunmorogh), ("Loch Modan", treats_lochmodan),
         ("Wetlands", treats_wetlands), ("Arathi Highlands", treats_arathi),
         ("Badlands", treats_badlands), ("Searing Gorge", treats_searinggorge),
         ("Ironforge", treats_ironforge), ("Stormwind", treats_stormwind), ("Elwynn Forest", treats_elwynn),
         ("Undercity", treats_undercity), ("Thunder Bluff", treats_thunderbluff), ("Orgrimmar", treats_orgrimmar))
import campaign  # noqa: E402  (--campaign razorman: Razorman Christmas's finds, tools/rm_treats.py)
if campaign.RAZORMAN:
    import rm_treats
    ZONES = tuple((m.__name__.replace("rm_treats_", "").title(), m) for _, _, m, _ in rm_treats.ZONES)


def main():
    problems = []
    dialogue = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "tools").glob("*.py")
                       if p.name.startswith(("dialogue_", "coldridge", "dunmorogh", "lochmodan", "wetlands", "arathi", "badlands", "searinggorge", "ironforge", "stormwind", "elwynn", "undercity", "thunderbluff", "orgrimmar", "townsfolk", "guards")
                                                                + (("rm_",) if campaign.RAZORMAN else ())))
    used = set(re.findall(r"found:([a-z_]+)", dialogue))
    every = [t for _, m in ZONES for t in m.TREATS]
    hints = {t["hint"] for t in every if t.get("hint")}
    trial_items = {int(piece.split(":")[1].split("x")[0]) for t in every for reward, _ in (t.get("trial") or {}).get("rungs", [])
                   for piece in reward.split(",") if piece.startswith("item:")}
    items = sorted({t["item"] for t in every if t.get("item")} | trial_items)
    pw = dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]
    rows = subprocess.run([MYSQL, "-uacore", f"-p{pw}", "-P3308", "-h127.0.0.1", "-N", "-e",
                           f"SELECT entry, name FROM bg3_world.item_template WHERE entry IN ({','.join(map(str, items))})"],
                          capture_output=True, text=True).stdout.splitlines()
    names = dict(r.split("\t", 1) for r in rows)
    for zone, mod in ZONES:
        T = mod.TREATS
        games, skills = {}, {}
        for t in T:
            tid = t["id"]
            need = ("look", "found", "claim") if t["kind"] == "passive" else ("success", "fail")
            for k in need:
                if not t.get(k):
                    problems.append(f"{zone} {tid}: a {t['kind']} treat needs '{k}'")
            if t.get("free") and not t.get("free_text"):
                problems.append(f"{zone} {tid}: 'free' without 'free_text'")
            if t.get("item") and str(t["item"]) not in names:
                problems.append(f"{zone} {tid}: item {t['item']} is not in item_template")
            if t.get("flag") and t["flag"] not in used and t["flag"] not in hints:
                problems.append(f"{zone} {tid}: flag '{t['flag']}' is used by no conversation and no other treat")
            if not (t.get("money") or t.get("item") or t.get("flag") or t.get("grant") or t.get("trial")):
                problems.append(f"{zone} {tid}: no reward at all")
            for reward, _ in (t.get("trial") or {}).get("rungs", []):     # (a trial pays from its rungs)
                for piece in reward.split(","):
                    k, _, v = piece.partition(":")
                    if k == "item" and v.split("x")[0] not in names:
                        problems.append(f"{zone} {tid}: trial item {v} is not in item_template")
            if t.get("game"):
                games[t["game"]] = games.get(t["game"], 0) + 1
            skills[t["skill"]] = skills.get(t["skill"], 0) + 1
        dcs = sorted(t["dc"] for t in T)
        magic = [names.get(str(t["item"]), "?") for t in T if t.get("item") in make_treats_sql.MAGIC]
        print(f"== {zone}: {len(T)} treats, {sum(games.values())} with a game {dict(sorted(games.items()))}")
        print(f"   DC {dcs[0]}-{dcs[-1]}: easy (<= 11) {sum(d <= 11 for d in dcs)}, hard (>= 15) {sum(d >= 15 for d in dcs)}; "
              f"passive {sum(t['kind'] == 'passive' for t in T)}, active {sum(t['kind'] == 'active' for t in T)}")
        print(f"   skills: {dict(sorted(skills.items(), key=lambda kv: -kv[1]))}")
        print(f"   clues: {sum(1 for t in T if t.get('flag'))}; skills taught: {[t['grant'] for t in T if t.get('grant')]}; "
              f"magic items: {magic}")
    print(f"{len(problems)} problem(s)")
    for p in problems:
        print("  -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
