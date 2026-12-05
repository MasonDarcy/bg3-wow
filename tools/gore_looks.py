"""How a creature dies to a spell, by the damage that killed it (DndSpells.cpp SpellKillGore): fire chars it to a smoking
skeleton, lightning fries it, thunder blows it apart, cold freezes it solid and shatters it, acid melts it into a puddle,
poison bloats it till it pops, force disintegrates it to dust, necrotic withers it to dry bones, radiant burns it to ash in
a pillar of light, psychic pops its head. Weapons-only damage from a spell (Catapult's stone, Cloud of Daggers) is the
plain burst of gore in make_patch.py.

Looks only, in two kinds:
- bursts, cast at a point (the body, or its head for psychic): a style's three sizes in a row, small / medium / large,
  as the creature is (its model's height - the server picks);
- lingering effects, auras laid on the pieces and on what's left of the body (the bone pile): smouldering, crackling,
  frosted, a hissing puddle, a green haze, grey dust, dark wisps, holy embers. Dead-target, death-persistent, hidden."""

STYLES = ("fire", "shock", "thunder", "frost", "acid", "poison", "force", "wither", "radiant", "psychic")
BURST_BASE = 201800                           # Dnd.h SPELL_VIS_DEATH_BASE: + style * 3 + size (0 small, 1 medium, 2 large)
SIZES = (0.45, 0.7, 1.0)
# Dnd.h SPELL_LOOK_*: what lingers
SMOULDER, SPARKS, ICE_BLOCK, FROST, MELTING, PUDDLE, HAZE, DUST, WISPS, EMBERS = range(201840, 201850)
AURAS = (SMOULDER, SPARKS, ICE_BLOCK, FROST, MELTING, PUDDLE, HAZE, DUST, WISPS, EMBERS)
BURSTS = [BURST_BASE + i * 3 + t for i in range(len(STYLES)) for t in range(3)]

# each style wears its spell school's icon (make_patch.py AURA_OF): Fireball, Lightning Bolt, Shatter, Ray of Frost, Acid
# Splash, Poison Spray, Magic Missile, Chill Touch, Sacred Flame, Mind Sliver
_ICON = dict(zip(STYLES, (200131, 200132, 200123, 200102, 201202, 201203, 200111, 201201, 201301, 201703)))
_AURA_ICON = {SMOULDER: "fire", SPARKS: "shock", ICE_BLOCK: "frost", FROST: "frost", MELTING: "acid", PUDDLE: "acid",
              HAZE: "poison", DUST: "force", WISPS: "wither", EMBERS: "radiant"}


def aura_of():
    out = {BURST_BASE + i * 3 + t: _ICON[st] for i, st in enumerate(STYLES) for t in range(3)}
    out.update({a: _ICON[st] for a, st in _AURA_ICON.items()})
    return out


def make_spells(s, make, E, dest, R_FAR, R_SELF, aura_fx, DUR_1MIN):
    for sid in BURSTS:
        make(sid, 403, "Death", "", "", dest, R_FAR, gcd=0)
    for sid in AURAS:
        make(sid, 6117, "Remains", "", "", aura_fx, R_SELF, duration=DUR_1MIN, gcd=0)
        s.set(sid, 4, s.get(sid, 4) | 0x80)          # attr0: not shown on the aura bar
        s.set(sid, 6, s.get(sid, 6) | 0x1)           # attr2: on the dead (the bone pile is a corpse)
        s.set(sid, 7, s.get(sid, 7) | 0x100000)      # attr3: kept through death


def build(h, s, plain_visual):
    """the kits; plain_visual: a look-only visual to clone (no missile, no hands)"""
    fx, kit_, visual, spell = h.fx, h.new_kit, h.visual, h.spell

    def burst(f):
        return {
            # charred: a gout of flame, an eruption, the flesh burned off in a burst of fire and smoke
            "fire": kit_(world=fx(2503, 0.8 * f), head=fx(420, 1.0 * f), chest=fx(212, 1.8 * f), base=fx(219, 0.8 * f),
                         sound=4100, shake=2 if f >= 0.7 else 0),
            # fried: the lightning blasts through it and the flesh flies off the bones
            "shock": kit_(chest=fx(332, 2.0 * f), base=fx(74, 1.0 * f), head=fx(5243, 1.0 * f), world=fx(228, 1.6 * f),
                          sound=9843, shake=2 if f >= 0.7 else 0),
            # blown apart: a thunderclap, a shockwave, gore everywhere
            "thunder": kit_(world=fx(349, 1.3 * f), base=fx(4057, 1.0 * f), chest=fx(228, 2.6 * f), head=fx(4282, 1.5 * f),
                            sound=12878, shake=4 if f >= 0.7 else 2),
            # shattered: a burst of ice, frozen chunks
            "frost": kit_(head=fx(6480, 1.3 * f), world=fx(282, 1.0 * f), chest=fx(3075, 2.2 * f), base=fx(2684, 0.8 * f),
                          sound=14178, shake=2 if f >= 0.7 else 0),
            # melted: it slumps into hissing green slop
            "acid": kit_(chest=fx(621, 1.5 * f), base=fx(3416, 1.1 * f), world=fx(5252, 0.6 * f), sound=16568),
            # popped: a wet green burst and a cloud
            "poison": kit_(chest=fx(621, 2.4 * f), world=fx(3031, 0.5 * f), base=fx(236, 1.1 * f), head=fx(4282, 0.8 * f),
                           sound=12878, shake=1),
            # disintegrated: an arcane flash and it's dust on the wind
            "force": kit_(chest=fx(4053, 2.2 * f), head=fx(3222, 0.6 * f), world=fx(5978, 0.7 * f), base=fx(3153, 0.5 * f),
                          sound=12975, shake=1),
            # withered: the life torn out of it in a black gasp
            "wither": kit_(chest=fx(3185, 1.5 * f), base=fx(3443, 0.35 * f), head=fx(4682, 0.9 * f), sound=10039),
            # burned to ash: a pillar of holy light
            "radiant": kit_(head=fx(410, 1.6 * f), base=fx(148, 1.2 * f), world=fx(4220, 0.5 * f), chest=fx(110, 1.5 * f),
                            sound=1273, shake=1),
            # its head pops (cast at head height)
            "psychic": kit_(world=fx(4282, 0.7 * f), chest=fx(228, 1.4 * f), head=fx(1442, 1.0 * f), sound=12878),
        }

    for t, f in enumerate(SIZES):
        kits = burst(f)
        for i, st in enumerate(STYLES):
            spell(BURST_BASE + i * 3 + t, visual(plain_visual, precast=0, cast=0, impact=0, impact_area=kits[st],
                                                 has_missile=0, missile=0, missile_sound=0), 0)
    lingering = {
        SMOULDER: kit_(base=fx(297, 0.4), head=fx(3332, 0.8)),              # embers and a trail of smoke
        SPARKS: kit_(base=fx(296, 0.6), head=fx(3332, 0.6)),                # crackling, smoking
        ICE_BLOCK: kit_(chest=fx(2102, 0.9)),                               # frozen solid (before it shatters)
        FROST: kit_(base=fx(284, 0.45)),                                    # rimed with frost
        MELTING: kit_(base=fx(3002, 0.8), chest=fx(6537, 1.5)),             # bubbling, dripping
        PUDDLE: kit_(base=fx(3002, 1.0)),                                   # a hissing green puddle
        HAZE: kit_(world=fx(3031, 0.3)),                                    # a green haze over it
        DUST: kit_(base=fx(3153, 0.3)),                                     # grey dust drifting off
        WISPS: kit_(chest=fx(251, 0.7), base=fx(2223, 0.5)),                # dark wisps
        EMBERS: kit_(base=fx(6017, 0.12), head=fx(3153, 0.25)),             # a last glow, a curl of smoke
    }
    for sid, k in lingering.items():
        spell(sid, visual(s.get(sid, 131) or 72, precast=0, cast=0, impact=0, state=k), None)
