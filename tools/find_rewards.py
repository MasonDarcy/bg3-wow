"""What finds pay, by the zone's level (SPOILERS only in that it touches the treats): the coin written in each
treats_<zone>.py only says which finds are richer than others: each zone's finds are scaled to pay one character
TARGET_GP between them (a share each, so every player gets that), none below FLOOR of the zone's average - with magic
items at 10 gold in the shops, a zone's finds alone come close to buying one, early on, and buy one or two later. And about
half the finds that hold no item get a consumable of the zone's tier, the claim text saying so (as tools/scroll_finds.py
does for its scrolls). Applied by tools/make_treats_sql.py before the rows are written; numbers in copper (1 gp = 100).

The user's call (2026-11-30): finds and fights should pay - coin worth the shops' prices, and consumables.
"""
import random

import endgame
import shops

# the zone each treats file belongs to: its level
LEVEL = {"treats_coldridge": 1, "treats_dunmorogh": 2, "treats_lochmodan": 3, "treats_ironforge": 3, "treats_wetlands": 4,
         "treats_badlands": 4, "treats_stormwind": 4, "treats_arathi": 5, "treats_searinggorge": 5, "treats_elwynn": 5,
         "treats_undercity": 6, "treats_thunderbluff": 6, "treats_orgrimmar": 6}
TARGET_GP = {1: 700, 2: 900, 3: 1100, 4: 1400, 5: 1800, 6: 2200, 7: 2600}     # one character's share of a zone's finds (1 gp = 1 s)
FLOOR = 0.5                                                       # no find below half the zone's average
EXTRA_CHANCE = 55                                         # percent of the item-less finds that get a consumable

# the consumables a find of each level may hold
POTION, GREATER, SUPERIOR = 118, 858, 1710
TIERS = {
    1: [POTION] * 3 + shops.SCROLLS1 + [13180],
    2: [POTION] * 3 + shops.SCROLLS1 + shops.GRENADES1,
    3: [POTION, POTION, GREATER] + shops.SCROLLS1 + shops.GRENADES1 + shops.ARROWS1,
    4: [POTION, GREATER, GREATER] + shops.SCROLLS2 + shops.GRENADES2 + shops.ARROWS1 + [3825, 6373],
    5: [GREATER] * 3 + shops.SCROLLS2 + shops.SCROLLS3[:3] + shops.GRENADES2 + shops.ARROWS2 + [3825, 13445, 9187],
    6: [GREATER, SUPERIOR, SUPERIOR] + shops.SCROLLS3 + shops.GRENADES2 + shops.ARROWS2 + list(endgame.ELIXIRS),
}
TIERS[7] = TIERS[6]                                       # (Razorman Christmas's Orgrimmar, level 7)


def _name(item):
    if item in shops.ITEMS:
        return shops.ITEMS[item][0]
    return endgame.ELIXIRS[item][1]


def _a(name):
    return ("an " if name[0].lower() in "aeiou" else "a ") + name


def apply(zones):
    """zones: make_treats_sql.ZONES. Changes the treats in place."""
    for _box, _map, mod, _opts in zones:
        lvl = getattr(mod, "LEVEL", None) or LEVEL[mod.__name__]       # (Razorman's zones carry their own)
        paying = [t for t in mod.TREATS if "trial" not in t]          # (a trial pays from its rungs)
        if not paying:
            continue
        target = TARGET_GP[lvl] * 100
        floor = FLOOR * target / len(paying)
        written = sum(max(t.get("money", 0), floor) for t in paying)
        for t in paying:
            t["money"] = int(round(max(t.get("money", 0), floor) * target / written, -2))
        for t in paying:
            rng = random.Random(t["id"])                  # the same every time the SQL is made
            if t.get("item") or rng.randrange(100) >= EXTRA_CHANCE:
                continue
            item = rng.choice(TIERS[lvl])
            arrows = item in shops.ARROWS2
            t["item"], t["count"] = item, 3 if arrows else 1
            line = f" Tucked in with it: {'three ' + _name(item).replace('Arrow', 'Arrows') if arrows else _a(_name(item))}."
            key = "claim" if t.get("claim") else "success"
            if line not in t.get(key, ""):
                t[key] = t.get(key, "").rstrip() + line
