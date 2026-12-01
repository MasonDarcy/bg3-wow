"""SPOILERS (who does what). Creature tricks: what makes one creature fight differently from another, beyond its attacks
and spells (tools/casters.py) - 5e monster traits and actions. Folded into dnd_creature.tricks by tools/make_world_sql.py;
the engine: DndSpells.cpp (TrickOf, TrickOnHit, CreatureTrickAct, TrickTurnStart, TrickBonus, TrickFortitude), and
Inspect lists them for a good enough look.

    passive    pack (advantage with a friend beside its target), reckless (advantage on its melee attacks - and on
               attacks against it), parry:N (once a round, +N AC turns a melee hit into a miss), regen:N (heals N at the
               start of its turn unless fire or acid hurt it since), fortitude (CON save DC 5 + the damage to stay up at
               1 hit point; not against radiant or a critical hit)
    on a hit   trip:DC (STR save or prone), pounce:DC:dice (after a 6 m run: the dice more, STR save or prone),
               grab:DC (STR save or restrained, a STR save each turn breaks it), paralyze:DC (once a fight: CON save or
               it loses its next turn)
    its Action roar:DC (once a fight: everyone within 9 m, WIS save or frightened), breath:dice:type:DC:radius (recharge
               5-6: a burst at its target, DEX save for half), web:DC / net:DC (recharge 5-6, up to 12 m: DEX save or
               restrained), sand:DC (once a fight, close by: CON save or blinded until its next turn), shove:DC (now and
               then, beside you: STR save or prone)
    bonus      potion:dice (once a fight, under half its hit points: it drinks)

The point is variety, not difficulty: most tricks take the place of an attack, or ride on one with a save. None in the
first zone (Coldridge); the save DCs are the creature's own (8 + proficiency + its modifier) but no higher than its zone
allows (CAP), so the early zones stay gentle. The endgame's bosses keep what they have (lairs, legendary actions).
"""

CAP = {1: 10, 2: 11, 3: 12, 4: 13, 5: 14, 6: 15}        # the highest trick DC by zone level
BOSS_XP = 1000                                         # (the capitals' rulers: their own rules)

# by name (the stat block's comment, lower case): first match wins within each group
GUARDS = ("guard", "soldier", "watchman", "warden", "defender", "mountaineer", "legionnaire", "centurion", "bluffwatcher",
          "dreadguard", "knight", "kor'kron", "sentinel", "footman")
BANDITS = ("defias", "syndicate", "bandit", "thug", "thief", "cutpurse", "highwayman", "looter", "pillager", "mercenary",
           "convict", "inmate", "pathstalker", "prowler", "footpad", "padfoot", "morgaine", "renzik", "thuros")
SNEAKS = ("thief", "cutpurse", "bandit", "highwayman", "pathstalker", "prowler", "footpad", "agent", "spy", "renzik",
          "padfoot", "morgaine", "thuros", "infiltrator", "saboteur")
LEADERS = ("captain", "commander", "chieftain", "lord", "overseer", "taskmaster", "boss", "slave master", "overlord",
           "matriarch", "patriarch", "chief", "warlord", "highlord")
PACKS = ("kobold", "gnoll", "riverpaw", "mosshide", "murloc", "bluegill", "drywhisker", "tunnel rat", "coyote")
NETTERS = ("forager", "lurker", "puddlejumper", "trapper")
BRUTES = ("ogre", "brute", "mauler", "enforcer", "boulderfist", "dustbelcher", "mo'grosh", "abomination", "basher",
          "skullthumper", "bonesnapper", "wendigo", "golem", "rock elemental", "earthen", "rumbler", "giant")
RECKLESS = ("grunt", "bruiser", "raider", "berserker", "headhunter", "dragonmaw", "skullthumper", "bonesnapper")
REGEN = ("fen creeper", "fen lord", "ooze", "slime", "witherbark")
FORTITUDE = ("ghoul", "zombie", "cursed marine", "cursed sailor", "drowned", "abomination")

_levels = None


def zone_level(entry):
    """the lowest level of a zone where this creature is met (3 if it's only met outside an encounter)"""
    global _levels
    if _levels is None:
        from coldridge import ENCOUNTERS, ZONES
        lvl = {z[0]: z[2] for z in ZONES}
        _levels = {}
        for e in ENCOUNTERS:
            for spawn in e[-1]:
                _levels[spawn[1]] = min(_levels.get(spawn[1], 99), lvl.get(e[1], 3))
    return min(6, _levels.get(entry, 3))


def _mod(score):
    return (score - 10) // 2


def column(entry, stat, ctype, family):
    """dnd_creature.tricks for a creature: stat is its STATS tuple, ctype/family its creature_template type and family"""
    name = stat[0].split(" - ")[0].lower()           # (its name only: the description after the dash would mislead)
    xp = stat[19]
    if xp >= BOSS_XP:
        return ""
    lvl = zone_level(entry)
    if lvl <= 1:
        return ""
    prof = 3 if lvl >= 5 else 2
    cap = CAP[lvl]

    def dc(*scores):
        return max(10, min(cap, 8 + prof + max(_mod(s) for s in scores)))

    phys = dc(stat[4], stat[6])          # STR / CON
    nimble = dc(stat[5])                 # DEX
    presence = dc(stat[8], stat[9])      # WIS / CHA
    melee = bool(stat[10])
    import casters
    caster = entry in casters.CASTS
    has = lambda words: any(w in name for w in words)  # noqa: E731
    out = []
    control = lvl >= 3                   # (level 2: the gentler ones only)

    if ctype == 1:                                           # beasts
        if family == 1:                                      # wolves and coyotes
            out += ["pack", f"trip:{phys}"]
        elif family == 11:                                   # raptors
            out.append("pack")
            if control:
                out.append(f"pounce:{phys}:1d6")
        elif family == 2:                                    # cats
            out.append(f"pounce:{phys}:{'1d6' if lvl < 5 else '2d6'}")
        elif family == 3 and control:                        # spiders
            out.append(f"web:{nimble}")
        elif family == 4:                                    # bears
            if control:
                out.append(f"shove:{phys}")
            if xp >= 200:
                out.append(f"roar:{presence}")
        elif family == 5:                                    # boars: a charge
            out.append(f"pounce:{phys}:1d6")
        elif family == 6 and control:                        # crocolisks
            out.append(f"grab:{phys}")
        elif family == 27 and "serpent" in name and lvl >= 5:
            out.append(f"breath:{'3d6' if lvl < 6 else '4d6'}:Lightning:{phys}:3")
    elif ctype == 2:                                         # dragonkin: a breath
        element = "Cold" if has(("frost", "ice", "winter")) else "Fire"
        dice = {2: "1d6", 3: "2d6", 4: "2d6", 5: "3d6", 6: "4d6"}[lvl]
        out.append(f"breath:{dice}:{element}:{phys}:3")
    elif ctype == 6:                                         # undead
        if "ghoul" in name and control:
            out.append(f"paralyze:{phys}")
        if has(FORTITUDE):
            out.append("fortitude")
        if "banshee" in name or "sharlindra" in name:
            out.append(f"roar:{presence}")
        if "abomination" in name and control:
            out.append(f"shove:{phys}")
    elif ctype in (4, 5):                                    # elementals, giants: the stone ones shove
        if has(BRUTES) and control:
            out.append(f"shove:{phys}")
        if ctype == 5:
            out.append(f"roar:{presence}")
    elif ctype == 7:                                         # people
        if has(PACKS):
            out.append("pack")
        if ("murloc" in name or "bluegill" in name or "mosshide trapper" in name) and has(NETTERS) and control:
            out.append(f"net:{nimble}")
        if has(RECKLESS) and melee and not caster:
            out.append("reckless")
        elif has(GUARDS) and melee:
            out.append(f"parry:{2 if lvl < 5 else 3}")
        if has(BRUTES) and control and not caster:
            out.append(f"shove:{phys}")
        if has(SNEAKS):
            out.append(f"sand:{nimble}")
        if has(BANDITS) and xp >= 50:
            out.append(f"potion:{'2d4+2' if lvl < 5 else '4d4+4'}")
        if has(LEADERS) and not has(("royal overseer",)):
            out.append(f"roar:{presence}")
        if has(REGEN) and lvl >= 4:
            out.append(f"regen:{3 if lvl < 6 else 5}")
    else:                                                    # oozes and the rest
        if has(REGEN) and lvl >= 4:
            out.append(f"regen:{3 if lvl < 6 else 5}")
    if ctype != 7 and has(REGEN) and lvl >= 4 and not any(t.startswith("regen") for t in out):
        out.append(f"regen:{3 if lvl < 6 else 5}")
    out = list(dict.fromkeys(out))
    s = ",".join(out)
    assert len(s) <= 160, f"creature {entry}: tricks too long"
    return s


def report():
    """every creature's tricks, by zone level: python tools/tricks.py"""
    import collections
    import treat_anchors
    from coldridge import STATS
    templates = treat_anchors.by_entry("creature_template")
    by = collections.defaultdict(list)
    counts = collections.Counter()
    for e, s in sorted(STATS.items()):
        t = templates.get(e, {"type": "7", "family": "0"})
        col = column(e, s, int(t["type"]), int(t["family"]))
        if col:
            by[zone_level(e)].append(f"{s[0].split(' - ')[0]}: {col}")
            for k in col.split(","):
                counts[k.split(":")[0]] += 1
    for lvl in sorted(by):
        print(f"level {lvl}: {len(by[lvl])} creatures with tricks")
        for line in by[lvl]:
            print("   " + line)
    print("by kind:", dict(counts.most_common()))


if __name__ == "__main__":
    report()
