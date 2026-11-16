"""SPOILERS (which finds hold which scrolls). Spell scrolls tucked into finds that otherwise hold only coin: treat id ->
the scroll (tools/shops.py ITEMS, by name). tools/make_treats_sql.py gives the treat the item and adds a line saying so to
its claim text (a find's texts must say what it holds).

Two or three a zone, by its level: 1st-level scrolls in the first valleys, 2nd and 3rd in the middle, and in the level 5
zones and the capitals the 4th-level ones - the only way to some of them besides what the strongest creatures carry.
"""

SCROLL_FINDS = {
    2: "Scroll of Healing Word", 9: "Scroll of Magic Missile",                  # Coldridge Valley
    102: "Scroll of Bless", 107: "Scroll of Cure Wounds",                       # Dun Morogh
    202: "Scroll of Sleep", 205: "Scroll of Misty Step",                        # Loch Modan
    704: "Scroll of Hold Person", 706: "Scroll of Mirror Image",                # Ironforge
    302: "Scroll of Web", 305: "Scroll of Blindness",                           # the Wetlands
    502: "Scroll of Shatter", 508: "Scroll of Lightning Bolt",                  # the Badlands
    804: "Scroll of Haste", 805: "Scroll of Dispel Magic",                      # Stormwind
    902: "Scroll of Revivify", 907: "Scroll of Hypnotic Pattern",               # Elwynn Forest
    402: "Scroll of Fireball", 405: "Scroll of Ice Storm",                      # the Arathi Highlands
    602: "Scroll of Fire Shield", 603: "Scroll of Spirit Guardians",            # the Searing Gorge
    927: "Scroll of Blight", 928: "Scroll of Death Ward",                       # the Undercity
    951: "Scroll of Stoneskin", 953: "Scroll of Black Tentacles",               # Thunder Bluff
    982: "Scroll of Banishment", 984: "Scroll of Vitriolic Sphere", 976: "Scroll of Phantasmal Killer",   # Orgrimmar
}


def apply(treats):
    """give the listed treats their scroll (only ones that hold no item yet), and say so in the claim text"""
    import shops
    by_name = {v[0]: e for e, v in shops.ITEMS.items()}
    ids = {t["id"]: t for t in treats}
    for tid, name in SCROLL_FINDS.items():
        assert tid in ids, f"no treat {tid}"
        assert name in by_name, f"treat {tid}: no scroll {name!r}"
        t = ids[tid]
        assert not t.get("item"), f"treat {tid} already holds an item"
        t["item"] = by_name[name]
        t["count"] = 1
        line = f" Tucked in with it: a {name}."
        if line not in t.get("claim", ""):
            t["claim"] = t.get("claim", "").rstrip() + line
