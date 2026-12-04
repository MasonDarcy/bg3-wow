"""SPOILERS (who carries what). What creatures have on them: potions and scrolls, each with a chance in percent, rolled as
the creature joins a fight (DndSpells.cpp RollCarried). Folded into dnd_creature.carries by tools/make_world_sql.py.

A creature drinks a potion when it's badly hurt (under a third of its hit points) and reads a scroll when its spell is
its best move that turn (the scroll's numbers: DC 13 / +5, DC 15 / +7 from 3rd level). Whatever it didn't use falls to
the players who won - those clearing the encounter for the first time (CreatureDrops). The items are the shops' own
(tools/shops.py ITEMS), by name.

Balance: a potion now and then on the rank and file of the later zones and on the bosses; scrolls on casters, the
4th-level ones on the capitals' strongest (the only way to them besides two shops and a few finds).
"""
import shops

CARRIES = {
    # Coldridge, Dun Morogh, Loch Modan, Ironforge
    946: "Potion of Healing:15",                                        # Frostmane Novice
    1397: "Potion of Healing:20, Scroll of Healing Word:10",            # Frostmane Seer
    1197: "Potion of Healing:25",                                       # Stonesplinter Shaman
    1181: "Potion of Healing:30, Scroll of Bless:10",                   # Mo'grosh Shaman
    4812: "Potion of Healing:30, Scroll of Sleep:15",                   # Twilight Loreseeker
    4813: "Scroll of Misty Step:15",                                    # Twilight Shadowmage
    # the Wetlands, the Badlands, Stormwind
    1038: "Potion of Greater Healing:20, Scroll of Web:15",             # Dragonmaw Shadowwarder
    1036: "Potion of Healing:30",                                       # Dragonmaw Centurion
    2091: "Potion of Greater Healing:50",                               # Chieftain Nek'rosh
    2740: "Scroll of Shatter:20",                                       # Shadowforge Darkweaver
    2744: "Potion of Greater Healing:50",                               # Shadowforge Commander
    2932: "Potion of Greater Healing:40",                               # Magregan Deepshadow
    12420: "Scroll of Mirror Image:20",                                 # Blackwing Mage
    1729: "Scroll of Blindness:20, Potion of Healing:20",               # Defias Evoker
    # Elwynn, Arathi, the Searing Gorge
    474: "Scroll of Haste:10",                                          # Defias Rogue Wizard
    2555: "Potion of Greater Healing:40, Scroll of Dispel Magic:20",    # Witherbark Witch Doctor
    2591: "Potion of Greater Healing:50, Scroll of Lightning Bolt:30, Scroll of Dimension Door:15",   # Syndicate Magus
    8283: "Potion of Greater Healing:50, Scroll of Fireball:20",        # Slave Master Blackheart
    5860: "Scroll of Revivify:10",                                      # Twilight Dark Shaman
    5862: "Scroll of Ice Storm:10",                                     # Twilight Geomancer
    # the capitals
    10181: "Potion of Superior Healing:100, Scroll of Phantasmal Killer:50",                         # Lady Sylvanas
    2055: "Scroll of Blight:40, Scroll of Vitriolic Sphere:30, Potion of Superior Healing:50",       # Master Apothecary Faranell
    1498: "Scroll of Greater Invisibility:30",                          # Bethor Iceshard
    4564: "Scroll of Banishment:40",                                    # Luther Pickman
    5769: "Scroll of Black Tentacles:30, Potion of Superior Healing:40",   # Arch Druid Hamuul Runetotem
    7727: "Potion of Greater Healing:30",                               # Grimtotem Shaman
    3216: "Scroll of Fire Shield:50, Potion of Superior Healing:50",    # Neeru Fireblade
    4047: "Potion of Superior Healing:50, Scroll of Ice Storm:20",      # Zor Lonetree
}

BY_NAME = {v[0]: e for e, v in shops.ITEMS.items()}


def column(entry):
    """dnd_creature.carries for a creature: "item:chance,..." ("" if it carries nothing)"""
    out = []
    for part in filter(None, (p.strip() for p in CARRIES.get(entry, "").split(","))):
        name, _, chance = part.rpartition(":")
        assert name in BY_NAME, f"creature {entry}: no shop item {name!r}"
        assert shops.ITEMS[BY_NAME[name]][1] in ("potion", "scroll"), f"creature {entry}: {name} isn't a potion or a scroll"
        assert 0 < int(chance) <= 100, f"creature {entry}: chance {chance}"
        out.append(f"{BY_NAME[name]}:{int(chance)}")
    return ",".join(out)


import campaign  # noqa: E402
if campaign.RAZORMAN:               # what Razorman Christmas's creatures carry (tools/rm_casters.py)
    from rm_casters import CARRIES  # noqa: E402,F811
