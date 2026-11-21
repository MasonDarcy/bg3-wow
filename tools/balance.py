"""SPOILERS (what the bosses' homes do). Every encounter worked out for each party size, 1 to 4, ahead of time: the host
switches between them (.dnd party N, tools/hostctl.py, the control panel) and the engine just looks the row up.

What a bigger party meets (the stat blocks are written for one character):
  hit points        a group x(1 + 0.5 per player beyond the first); a lone creature x(1 + 0.75 per player)
  legendary actions a lone creature: one a round per player beyond the first (an endgame boss keeps its own floor)
  spells            casting creatures: one more use of each of their limited spells for 3 or 4 players
  lair actions      each zone's boss encounters (tools/loot.py boss_encounters) get a lair action of their own for 3
                    players - a burst of harm at someone's feet, in the boss's own element - and, for 4, its people
                    calling one more to the fight. The capitals' bosses keep their lairs, but no reinforcements arrive
                    for a single player.

  world.dnd_party_tuning  (encounter_id, party, hp_pct, legendary, spell_bonus)        DndCombat.cpp ScaleForParty
  world.dnd_lair          (... party_min): the zone bosses' rows here, the capitals' in tools/endgame.py
"""

import casters
import loot

SIZES = (1, 2, 3, 4)

# a zone boss's lair burst, by the damage its own attack does: (name, text, damage type, save)
THEMES = {
    "Cold": ("Killing Frost", "Frost races out across the ground and bites at whoever stands in it.", "Cold", "CON"),
    "Fire": ("Flare-Up", "Embers burst up out of the ground in a spray of sparks.", "Fire", "DEX"),
    "Lightning": ("Static Snap", "The air crackles, and lightning leaps from stone to stone.", "Lightning", "DEX"),
    "Thunder": ("Thunderclap", "The air splits with a crack of thunder.", "Thunder", "CON"),
    "Poison": ("Noxious Vapour", "A sour green vapour wells up out of the earth.", "Poison", "CON"),
    "Acid": ("Caustic Seep", "The ground weeps something that hisses where it touches.", "Acid", "DEX"),
    "Necrotic": ("Grave Chill", "The ground breathes out a deathly cold.", "Necrotic", "CON"),
    "Psychic": ("Whispers", "Voices that aren't there press in from every side.", "Psychic", "WIS"),
    "Radiant": ("Searing Light", "A shaft of hard white light falls from nowhere.", "Radiant", "DEX"),
}
# a boss that fights with plain steel and teeth: the place itself turns on you - (kind, name, text, damage type, save)
# by zone; a "grip" holds (save or restrained to the next round), a "burst" harms (save for half)
PLACES = {
    1: ("burst", "Killing Frost", "Frost races out across the ground and bites at whoever stands in it.", "Cold", "CON"),
    2: ("burst", "Killing Frost", "Frost races out across the ground and bites at whoever stands in it.", "Cold", "CON"),
    3: ("burst", "Loose Scree", "Stones come skittering down the slope in a rattling rush.", "Bludgeoning", "DEX"),
    4: ("burst", "Forge Sparks", "A vent in the stone spits a gout of white-hot sparks.", "Fire", "DEX"),
    5: ("grip", "Sucking Mire", "The bog gives under someone's feet and takes hold of their legs.", "Bludgeoning", "STR"),
    6: ("burst", "Dust Devil", "A whirl of grit and stones tears across the hardpan.", "Bludgeoning", "DEX"),
    7: ("burst", "Hail of Stones", "Rocks rain down from the heights above.", "Bludgeoning", "DEX"),
    10: ("burst", "Magma Spurt", "The rock cracks and spits molten stone.", "Fire", "DEX"),
    12: ("burst", "Falling Masonry", "Old stonework shakes loose overhead and comes down.", "Bludgeoning", "DEX"),
    13: ("grip", "Grasping Undergrowth", "Bramble and root snag someone's legs and hold on.", "Bludgeoning", "STR"),
}
GROUND = ("burst", "Treacherous Ground", "The ground shifts and gives way underfoot.", "Bludgeoning", "DEX")
CALL = ("Reinforcements", "Another of them answers the noise and comes running.")


def _hp(n, lone):
    return 100 + (75 if lone else 50) * (n - 1)


def tuning_rows(encounters, legendary):
    """(encounter, party, hp %, legendary actions, spell bonus) for every encounter and size"""
    rows = []
    for e in encounters:
        eid, spawns = e[0], e[-1]
        lone = len(spawns) == 1
        base = legendary.get(eid, 0)
        casts = any(s[1] in casters.CASTS for s in spawns)
        for n in SIZES:
            rows.append((eid, n, _hp(n, lone), max(n - 1, base) if lone else base, 1 if casts and n >= 3 else 0))
    return rows


def lair_rows(encounters, stats, zone_levels, capital_ids):
    """the zone bosses' lair actions: (encounter, idx, kind, name, text, dice, type, save, dc, radius, entry, most, stop,
    party_min)"""
    rows = []
    for e in loot.boss_encounters(encounters):
        eid, zone, spawns = e[0], e[1], e[-1]
        if eid in capital_ids:
            continue
        level = zone_levels[zone]
        leader = spawns[0][1]
        element = stats[leader][13] if stats[leader][13] in THEMES else stats[leader][17]   # melee, else ranged
        if element in THEMES:
            kind, (name, text, dtype, save) = "burst", THEMES[element]
        else:
            kind, name, text, dtype, save = PLACES.get(zone, GROUND)
        dice = f"{1 + level // 2}d6" if kind == "burst" else ""
        rows.append((eid, 1, kind, name, text, dice, dtype, save, 10 + level, 3.0, 0, 0, "", 3))
        others = [s[1] for s in spawns[1:] if s[1] != leader] or [s[1] for s in spawns[1:]]
        if others:
            rows.append((eid, 2, "call", CALL[0], CALL[1], "", "Slashing", "DEX", 0, 0.0, others[0], 1, "", 4))
    for r in rows:
        assert len(r[3]) <= 64 and len(r[4]) <= 255, r
    return rows


def tuning_sql(encounters, legendary):
    rows = ",\n".join(f"({e}, {n}, {hp}, {lg}, {sb})" for e, n, hp, lg, sb in tuning_rows(encounters, legendary))
    return f"""-- each encounter for each party size (tools/balance.py; DndCombat.cpp ScaleForParty)
DROP TABLE IF EXISTS `dnd_party_tuning`;
CREATE TABLE `dnd_party_tuning` (
  `encounter_id` INT UNSIGNED NOT NULL,
  `party` TINYINT UNSIGNED NOT NULL,
  `hp_pct` SMALLINT UNSIGNED NOT NULL DEFAULT 100,
  `legendary` TINYINT UNSIGNED NOT NULL DEFAULT 0,
  `spell_bonus` TINYINT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY (`encounter_id`, `party`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
INSERT INTO `dnd_party_tuning` VALUES
{rows};
"""


if __name__ == "__main__":
    import sys
    sys.argv = sys.argv[:1]
    from coldridge import ENCOUNTERS, LEGENDARY, STATS, ZONES
    caps = {e[0] for e in ENCOUNTERS if e[5] == 0}
    levels = {z[0]: z[2] for z in ZONES}
    for r in lair_rows(ENCOUNTERS, STATS, levels, caps):
        print(r[0], r[2], r[3], r[5], r[6], "DC", r[8], "entry", r[10], "party", r[13])
