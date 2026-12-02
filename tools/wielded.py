"""What a creature visibly holds, made to match the attack it makes (Mason, 2026-12-02: "most enemies don't 'hold' the
weapon they're allegedly holding.. a mismatch between the graphics and what they carry (and what is described in the
logs)").

A creature's 5e attack has a name (tools/coldridge.py STATS: melee and ranged), and the fight log says it ("hits you
with a Spear"). What it holds is WoW's own: creature_equip_template row 1 (our spawns use equipment_id 1), stock items
picked long before the 5e stat blocks. This reads each attack name and:
  - a weapon word ("Spear", "Mason's Hammer", "Twin Daggers"): keep the stock weapon if it's already that kind, else hold
    one of the stock "Monster - ..." models of that kind (two for a pair, nothing in the off hand for a two-hander)
  - a natural attack ("Claws", "Bite", "Slam", "Stone Fist"): hands empty
  - anything else ("Ledger" with no model, "Manacles"): the stock gear, untouched
  - a shooter for its ranged attack ("Longbow", "Rifle", "Hand Crossbow"): that in the ranged slot
Stock rows and item kinds come from the core's base SQL (tools/treat_anchors.py table), so this needs no database.
Every enemy with a stock row gets its row written in full (REPLACE), changed or not, so dropping a rule here puts the
stock gear back on the next world SQL run.

    python tools/wielded.py          what changes, enemy by enemy
"""
import re

import treat_anchors

# (pattern on the lower-cased attack name, kind, model item) - first match wins, so specific before general
WEAPONS = [
    (r"rolling pin", "tool", 3351),
    (r"tankard", "tool", 2703),
    (r"ledger|book|tome", "tool", 12742),
    (r"torch", "tool", 1906),
    (r"wrench", "tool", 1911),
    (r"shovel", "tool", 3346),
    (r"pitchfork", "tool", 3367),
    (r"pick|mattock", "tool", 1910),
    (r"meat hook|cleaver|\bhook\b", "tool", 2827),
    (r"knife|knives", "dagger", 5278),                                        # Bowie Knife
    (r"dagger|stiletto|shiv|dirk|scalpel|ritual blade|poisoned blade", "dagger", 2184),
    (r"greatsword|claymore", "sword2h", 1983),
    (r"great ?axe", "axe2h", 5289),
    (r"halberd|glaive", "polearm", 3432),
    (r"trident|harpoon|fishing spear", "polearm", 5745),
    (r"spear|\bpikes?\b|\blances?\b|javelin", "polearm", 2023),    # \b: "Spiked Club" is no pike
    (r"stone maul", "mace2h", 3326),
    (r"spiked maul", "mace2h", 5300),
    (r"great ?club|maul", "mace2h", 5301),
    (r"spiked club", "mace", 2695),
    (r"ornate (mace|hammer)", "mace", 2182),
    (r"hammer|mace", "mace", 1903),
    (r"bone flail", "mace", 3350),
    (r"club|cudgel|flail|belaying pin", "mace", 1902),
    (r"(bone|totem|candle).?staff", "staff", 1908),
    (r"staff|\brod\b|\bcane\b", "staff", 1907),
    (r"rapier", "sword", 3364),
    (r"scimitar|cutlass|sabre|saber|curved blade", "sword", 1897),
    (r"longsword", "sword", 5502),
    (r"sword|blades?\b", "sword", 1896),
    (r"(bone|stone|old) axe", "axe", 1904),
    (r"axe|hatchet", "axe", 1905),
]
# hands empty; checked first for "X and Bite" (a bear's "Maul and Bite" isn't a maul), after the weapons otherwise
BOTH_NATURAL = r"\band (bite|claws?)\b"
NATURAL = (r"bite|claw|talon|beak|tusk|fang|slam|fist|touch|pseudopod|sting|lash|rake|rend|\bgore\b|\bram\b|horn|tail|"
           r"tentacle|hoof|hand\b|wail|thunderclap|pincer|swipe|kick|headbutt|trample|crush|grasp|grip|tendril|knuckles|"
           r"haymaker|crashing wave")       # \bgore\b: Garrosh's "Gorehowl" is his axe
PAIR = r"twin|hand axes|blades\b|daggers|knives"
SHOOTERS = [(r"crossbow", 2551, {18}), (r"bow", 2550, {2}), (r"rifle|musket|blunderbuss|pistol|\bgun\b", 2552, {3})]

# which stock items already count as that kind (item_template subclass); a tool counts if its name says it (a "Ledger"
# already holding a book keeps that book). A club may be a big one: an ogre's huge wooden maul does for "Club"
FITS = {"dagger": {15}, "sword": {7}, "sword2h": {8}, "axe": {0}, "axe2h": {1}, "mace": {4, 5}, "mace2h": {5},
        "polearm": {6, 17}, "staff": {10}}
TWO_HANDED = {"sword2h", "axe2h", "mace2h", "polearm", "staff"}


def _items():
    return {int(r["entry"]): (int(r["class"]), int(r["subclass"]), r["name"]) for r in treat_anchors.table("item_template")}


def _stock():
    return {int(r["CreatureID"]): (int(r["ItemID1"]), int(r["ItemID2"]), int(r["ItemID3"]))
            for r in treat_anchors.table("creature_equip_template") if r["ID"] == "1"}


def melee_kind(name):
    """(kind, model, pattern) for a melee attack name: kind None = leave the stock gear, "natural" = hands empty"""
    n = name.lower()
    if re.search(BOTH_NATURAL, n):
        return "natural", 0, None
    for pat, kind, model in WEAPONS:
        if re.search(pat, n):
            return kind, model, pat
    if re.search(NATURAL, n):
        return "natural", 0, None
    return None, 0, None


def gear(melee, ranged, stock, items):
    """(main hand, off hand, ranged) to show, from the attack names and the stock row (0, 0, 0 if none)"""
    i1, i2, i3 = stock
    kind, model, pat = melee_kind(melee)
    weapon = lambda i: i in items and items[i][0] == 2            # noqa: E731
    if kind == "natural":
        i1, i2 = 0, 0
    elif kind:
        fits = weapon(i1) and (items[i1][1] in FITS[kind] if kind in FITS else bool(re.search(pat, items[i1][2].lower())))
        pair = bool(re.search(PAIR, melee.lower()))
        if not fits:
            i1 = model
            if kind in TWO_HANDED:
                i2 = 0
            elif not pair and weapon(i2):
                i2 = 0                    # a stray second weapon; a shield or an off-hand torch stays
        if pair and not weapon(i2):
            i2 = i1
        if kind in TWO_HANDED:
            i2 = 0
    for spat, shooter, subs in SHOOTERS:
        if re.search(spat, ranged.lower()):
            if not (i3 in items and items[i3][0] == 2 and items[i3][1] in subs):
                i3 = shooter
            break
    return i1, i2, i3


def plan(stats, spawned, skip=()):
    """{entry: (stock row, new row)} for every spawned enemy with a stat block"""
    items, stock = _items(), _stock()
    out = {}
    for e in sorted(spawned):
        if e not in stats or e in skip:
            continue
        s = stats[e]
        old = stock.get(e, (0, 0, 0))
        out[e] = (old, gear(s[10], s[14], old, items))
    return out


def sql(stats, spawned, skip=()):
    rows, gone = [], []
    for e, (old, new) in plan(stats, spawned, skip).items():
        if any(new):
            rows.append(f"({e}, 1, {new[0]}, {new[1]}, {new[2]}, 0)")
        elif any(old):
            rows.append(f"({e}, 1, 0, 0, 0, 0)")      # natural attacks: keep the row, empty-handed
        else:
            gone.append(str(e))
    out = ["-- what enemies hold, matched to their attacks (tools/wielded.py)"]
    if rows:
        out.append("REPLACE INTO `creature_equip_template` (`CreatureID`, `ID`, `ItemID1`, `ItemID2`, `ItemID3`, `VerifiedBuild`) VALUES\n"
                   + ",\n".join(rows) + ";")
    if gone:
        out.append(f"DELETE FROM `creature_equip_template` WHERE `ID` = 1 AND `CreatureID` IN ({','.join(gone)});")
    return "\n".join(out)


if __name__ == "__main__":
    from coldridge import STATS, ENCOUNTERS, NPCS
    items = _items()
    name = lambda i: items[i][2].replace("Monster - ", "") if i in items else ("-" if not i else str(i))   # noqa: E731
    spawned = {s[1] for enc in ENCOUNTERS for s in enc[-1]}
    changed = 0
    for e, (old, new) in plan(STATS, spawned, NPCS).items():
        if old != new:
            changed += 1
            s = STATS[e]
            print(f"{s[0][:30]:30} {s[10]!r:20} {s[14]!r:18} {' + '.join(map(name, old)):55} -> {' + '.join(map(name, new))}")
    unknown = sorted({STATS[e][10] for e in spawned if e in STATS and e not in NPCS and melee_kind(STATS[e][10])[0] is None})
    print(f"\n{changed} enemies change. Attack names left on stock gear: {', '.join(unknown)}")
