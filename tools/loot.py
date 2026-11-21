"""SPOILERS (who drops what). What the fallen leave on their bodies: rolled once, for a character's first clear of the
encounter, and left on the body to loot (right-click it: the loot window). Folded into dnd_creature.drops by
tools/make_world_sql.py; the engine rolls it in CreatureDrops (DndSpells.cpp).

The rule is restraint: coin and a bite to eat are common, a potion or scroll now and then, and a piece of gear rare -
a few in a whole zone. Beasts leave trophies (teeth, claws, pelts - a merchant pays a little for them), never coin. The
leader of a zone's boss encounter (XP 60 or more) always leaves one thing worth having. Magic items never drop here:
they stay the finds' and the capitals' rewards.

dnd_creature.drops: comma-separated tokens
    c:<chance>:<min>-<max>                coin (copper), at <chance> percent
    <chance>:<item>/<item>/...[:<n>-<m>]  at <chance> percent one of the items (equally likely), n to m of it
"""

import random

import shops

POTION, GREATER_POTION = 118, 858
FOOD = [4540, 117, 2070, 4536, 414, 2287]                 # bread, jerky, cheese, an apple, meat: heal out of a fight
CURIOS = [1175, 5115, 18233]                              # a gold tooth, a wishbone, a handkerchief: a little coin
CANDLE, CANDLE_CHANCE = 755, 40                           # kobolds and their candles

# beasts by family (creature_template.family): (the common trophy, the better one the strong may have)
TROPHIES = {
    1: ([7073, 20812, 4865], [893]),                      # wolf: fangs, pelts; a dire wolf fang
    2: ([7074, 3176], [5135, 1687]),                      # cat: claws
    3: ([32714], [3931]),                                 # spider: fangs
    4: ([3169, 2940], [3170]),                            # bear: teeth, a paw
    5: ([3171, 771], [2295, 3403]),                       # boar: tusks
    6: ([1222], [770]),                                   # crocolisk: teeth
    7: ([555, 3882], [1464, 3399]),                       # carrion bird: feathers, talons
    11: ([5124, 1222], [5114]),                           # raptor: teeth, talons
    24: ([11390], [6298]),                                # bat: fangs
    27: ([4776], [5636]),                                 # winged serpents and great birds: feathers
}
BEAST_OTHER = ([1222, 7074], [5114])                      # a beast of no family: teeth and claws
DRAGON = ([4459], [3175])                                 # whelps and drakes: bones, scraps of hide
BONES = [5369, 4875]                                      # the undead
GOLEM_PARTS = 6457
SAILORS = ("sailor", "marine", "first mate", "captain")   # drowned crews still have coin on them
BRUTES = ("wendigo", "yeti")                              # humanoid in WoW's eyes, but no purse
BRUTE_TROPHY = ([5136, 5118], [3170])

# the weapon a creature fights with, as the 5e weapon it would leave (its attack's name, last word first)
WEAPONS = [
    (("greatclub",), 5579), (("greataxe",), 12282), (("battleaxe",), 20850), (("longsword",), 2488),
    (("warhammer", "hammer"), 2048), (("maul", "mattock"), 5579), (("glaive", "halberd", "spear"), 15810),
    (("cutlass", "sabre", "scimitar"), 2027), (("shortsword", "blade", "blades", "rapier"), 3455),
    (("axe", "axes", "hatchet"), 2134), (("mace", "flail", "club", "cudgel"), 2130), (("staff", "cane"), 35),
    (("dagger", "daggers", "knife", "shiv", "scalpel"), 2139),
]
RANGED = [(("longbow",), 2506), (("shortbow",), 2504), (("crossbow",), 15807)]
ARMOUR = shops.LIGHT_MEDIUM

# junk to throw (tools/throwables.py): what a creature might have on it, by what it is
ROCK, HEAVY_STONE, BOTTLE, ROTGUT, EGG, SKULL, BOOT, POT, SAND, NET = 5741, 4553, 45195, 38626, 30506, 6297, 45199, 9334, 3010, 33846
JUNK = [
    (("trogg", "kobold", "gnoll", "ogre", "giant"), [ROCK, ROCK, HEAVY_STONE]),
    (("pirate", "sailor", "marine", "smuggler", "bandit", "thug", "brigand", "defias", "footpad", "highwayman", "drunk",
      "mercenary", "rogue"), [BOTTLE, BOTTLE, ROTGUT, SAND]),
    (("murloc", "fisher", "netter", "coastrunner", "tidehunter"), [NET, ROCK]),
    (("farmer", "peasant", "villager", "refugee", "labourer", "laborer", "miner", "worker", "peon"), [EGG, POT, BOOT, ROCK]),
]
JUNK_ANY = [ROCK, BOTTLE, BOOT, POT, EGG, SAND]
JUNK_CHANCE = 20


def boss_encounters(encounters):
    """each zone's boss encounters: its two best-paying (ties included), if they stand well above the zone's middle
    (1.3 times the median XP). The capitals pay no XP - their bosses have their own rewards"""
    by_zone = {}
    for e in encounters:
        by_zone.setdefault(e[1], []).append(e)
    out = []
    for zone, encs in by_zone.items():
        xps = sorted((e[5] for e in encs), reverse=True)
        if not xps or xps[0] <= 0:
            continue
        cut = max(xps[1] if len(xps) > 1 else xps[0], 1.3 * xps[len(xps) // 2])
        out += [e for e in encs if e[5] >= cut and e[-1]]
    return out


def boss_leaders(encounters):
    """the leaders of the boss encounters (boss_encounters)"""
    return {e[-1][0][1] for e in boss_encounters(encounters)}


def _weapon(name, table):
    words = name.lower().split()
    for keys, item in table:
        if any(k in words for k in keys):
            return item
    return 0


def _token(chance, items, count=None):
    items = list(dict.fromkeys(items)) if count is None else items
    tok = f"{chance}:{'/'.join(map(str, items))}"
    return tok + (f":{count[0]}-{count[1]}" if count else "")


def column(entry, stat, ctype, family, caster, boss):
    """dnd_creature.drops for a creature: stat is its STATS tuple, ctype/family its creature_template type and family,
    caster whether it casts (tools/casters.py), boss whether it leads a boss encounter"""
    name = stat[0].lower()
    xp = stat[19]
    rng = random.Random(entry)                            # the same picks every time the world SQL is made
    out = []
    strong = xp >= 100
    gear = []

    def trophies(pair):
        common, better = pair
        out.append(_token(60, common))
        if strong and better:
            out.append(_token(25, better))

    if ctype == 1:                                        # beasts
        trophies(TROPHIES.get(family, BEAST_OTHER))
    elif ctype == 2:                                      # dragonkin
        trophies(DRAGON)
    elif ctype == 6:                                      # undead
        out.append(_token(30, BONES))
        out.append(_token(15, [SKULL]))
        if any(s in name for s in SAILORS):
            out += [f"c:60:{xp}-{xp * 3}", _token(10, [1175])]
    elif ctype == 4:                                      # elementals: nothing but what the golems are made of
        if "golem" in name:
            out.append(_token(50, [GOLEM_PARTS]))
        elif any(k in name for k in ("earth", "rock", "stone", "boulder")):
            out.append(_token(30, [ROCK, HEAVY_STONE]))
    elif ctype == 7 and any(b in name for b in BRUTES):
        trophies(BRUTE_TROPHY)
        out.append(_token(10, FOOD))
    elif ctype == 7:                                      # people: a purse, food, now and then something more
        out.append(f"c:70:{xp}-{xp * 3}")
        out.append(_token(15, FOOD))
        out.append(_token(5, [POTION]))
        out.append(_token(10 if caster else 3, shops.SCROLLS1))
        out.append(_token(2, shops.GRENADES1))
        out.append(_token(CANDLE_CHANCE if "kobold" in name else 8, [CANDLE] if "kobold" in name else CURIOS))
        weapon = _weapon(stat[10], WEAPONS)
        bow = _weapon(stat[14], RANGED)
        if bow:
            out.append(_token(8, shops.ARROWS1, (1, 2)))
        gear = [w for w in (weapon, bow) if w]
        if gear:
            out.append(_token(4, gear))
        out.append(_token(1.5, [rng.choice(ARMOUR)]))
        out.append(_token(JUNK_CHANCE, next((j for keys, j in JUNK if any(k in name for k in keys)), JUNK_ANY), (1, 2)))
    if boss:
        # one thing worth having, always: a greater potion, a 2nd-level scroll, a flask to throw, or (one in four) gear
        pool = [GREATER_POTION] * 4 + rng.sample(shops.SCROLLS2, 3) + rng.sample(shops.GRENADES1, 2)
        pool += (gear + rng.sample(ARMOUR, 3))[:3]
        out.append(_token(100, pool, (1, 1)))
    s = ",".join(out)
    assert len(s) <= 400, f"creature {entry}: drops too long ({len(s)})"
    return s


def expected():
    """per zone: the coin, gear and the rest a first clear of every encounter should leave, on average"""
    import collections
    import casters
    import treat_anchors
    from coldridge import STATS, ENCOUNTERS, ZONES
    templates = treat_anchors.by_entry("creature_template")
    bosses = boss_leaders(ENCOUNTERS)
    gear = {i for i, v in shops.ITEMS.items() if v[1] in ("weapon", "armor")}
    drops = {}
    for e, s in STATS.items():
        t = templates.get(e, {"type": "7", "family": "0"})
        drops[e] = column(e, s, int(t["type"]), int(t["family"]), e in casters.CASTS, e in bosses)
    names = {z[0]: z[1] for z in ZONES}
    per = collections.defaultdict(collections.Counter)
    for e in ENCOUNTERS:
        for spawn in e[-1]:
            for tok in filter(None, drops[spawn[1]].split(",")):
                f = tok.split(":")
                if f[0] == "c":
                    lo, hi = map(int, f[2].split("-"))
                    per[e[1]]["gp"] += float(f[1]) / 100 * (lo + hi) / 200
                    continue
                items = f[1].split("/")
                for i in map(int, items):
                    kind = "gear" if i in gear else shops.ITEMS[i][1] if i in shops.ITEMS else "other"
                    per[e[1]][kind] += float(f[0]) / 100 / len(items)
    for z, c in per.items():
        print(f"{names.get(z, z):<20}" + "  ".join(f"{k} {v:.1f}" for k, v in sorted(c.items())))


if __name__ == "__main__":
    import sys
    sys.argv = sys.argv[:1]
    expected()
