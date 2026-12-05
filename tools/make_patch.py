"""Builds the client patch (client/Data/patch-D.MPQ) and the matching server DBCs (server/data/dbc).

  Spell.dbc       + the D&D actions and wizard spells (200001+): clones of stock spells for icon / animation /
                    missile, with effects replaced by dummies the server resolves (mod-dnd). No mana, no
                    cooldowns, instant casts, D&D tooltips.
  ChrClasses.dbc  Mage is shown as "Wizard", Warrior "Fighter", Shaman "Barbarian", Druid "Monk", Priest "Sorcerer"
                  (Rogue and Warlock keep their names).
  CharBaseInfo.dbc  which race may be which class: dwarves and gnomes are opened up to all six D&D classes.

Base is always data/dbc.stock (pristine client DBCs, tools/extract_stock_dbc.py). Re-run after any change, then
restart the worldserver and the client.
"""
import json
import shutil
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from dbc import Dbc, STOCK  # noqa: E402
import mpq  # noqa: E402
import gore_looks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SERVER_DBC = ROOT / "server" / "data" / "dbc"
WORK = ROOT / "data" / "patch-build"
OUT_MPQ = WORK / "patch-D.MPQ"          # staged; scripts/start.ps1 copies it into client\Data before launching
CLIENT_MPQ = ROOT / "client" / "Data" / "patch-D.MPQ"

# Spell.dbc constants
DUMMY, APPLY_AURA, PERSISTENT_AREA_AURA = 3, 6, 27
AURA_DUMMY = 4
AURA_MOD_STEALTH = 16
T_CASTER, T_ENEMY, T_DEST_AREA_ENEMY, T_DYNOBJ_ENEMY, T_DEST_DEST, T_CONE_ENEMY = 1, 6, 16, 28, 87, 104
T_ALLY = 21
T_ANY = 25                      # TARGET_UNIT_TARGET_ANY: friend or foe (Dispel Magic)
R_SELF, R_MELEE, R_20, R_30 = 1, 2, 3, 4
DUR_NONE, DUR_1MIN, DUR_INFINITE = 0, 3, 21
DUR_10S = 1                     # SpellDuration: 10 seconds
RAD_1, RAD_4, RAD_5 = 16, 26, 8
RAD_3, RAD_6 = 15, 29
RAD_9 = 40
# our own SpellRadius rows, for the rules' radii the stock table hasn't got (build_radii): the client's ground circle
# and the core's own target search both read the spell's radius, so each area spell's is exactly its rule's
RAD_1_5, RAD_3_6, RAD_4_5 = 200, 201, 202
OUR_RADII = {RAD_1_5: 1.5, RAD_3_6: 3.6, RAD_4_5: 4.5}
R_JUMP = 300                    # custom SpellRange row: 60 m - the client mustn't stop the click; the engine's
                                # JumpDistance (Strength x 0.75, Athlete, Enhanced Leap...) clamps the leap itself
R_NINE = 301                    # custom SpellRange row: 9 m (5e's 30 feet: Thorn Whip, Sanctuary, Haste...)
R_FAR = 302                     # custom SpellRange row: 45 m (Dimension Door)
R_18, R_27 = 303, 304           # custom SpellRange rows: 18 m and 27 m, the 5e ranges the tooltips give (60 and 90 feet) -
                                # the stock 20 and 30 yards let a spell reach 2 - 3 m past what it says and the rings show
DND_FAMILY = 12                 # unused spell family: Enhanced Leap's range bonus only touches Jump
FLAG_JUMP = 0x1
SPELLMOD_RANGE, AURA_ADD_FLAT_MODIFIER = 5, 107


def build_radii():
    r = Dbc("SpellRadius")
    for rid, metres in OUR_RADII.items():
        r.clone(15, rid)                         # (3 yards: no growth per level)
        r.set(rid, 1, float(metres))
        r.set(rid, 3, float(metres))
    return r


def build_ranges():
    r = Dbc("SpellRange")
    r.clone(12, R_JUMP)
    for i in (1, 2):
        r.set(R_JUMP, i, 0.0)
    for i in (3, 4):
        r.set(R_JUMP, i, 60.0)
    r.clone(12, R_NINE)
    for i in (1, 2):
        r.set(R_NINE, i, 0.0)
    for i in (3, 4):
        r.set(R_NINE, i, 9.0)
    for rid, metres in ((R_18, 18.0), (R_27, 27.0)):
        r.clone(12, rid)
        for i in (1, 2):
            r.set(rid, i, 0.0)
        for i in (3, 4):
            r.set(rid, i, metres)
    r.clone(12, R_FAR)
    for i in (1, 2):
        r.set(R_FAR, i, 0.0)
    for i in (3, 4):
        r.set(R_FAR, i, 45.0)
    return r


VIS_DART, VIS_RAY = 201610, 201611         # Dnd.h SPELL_VIS_DART / SPELL_VIS_RAY
VIS_FIREBALL_CORE = 201612                 # Dnd.h SPELL_VIS_FIREBALL_CORE: the molten heart inside the Fireball
VIS_SKY_BOLT = 201613                      # Dnd.h SPELL_VIS_SKY_BOLT: Call Lightning's strike from the sky
VIS_BOLT_BEAM, VIS_BOLT_HIT = 201614, 201615   # Dnd.h: Lightning Bolt's beam down the line, and its blast on each
VIS_TIDAL_CREST = 201616                   # Dnd.h SPELL_VIS_TIDAL_CREST: Tidal Wave's flanking crests
VIS_GUARDIAN_SMITE = 201617                # Dnd.h SPELL_VIS_GUARDIAN_SMITE: a spirit guardian strikes
VIS_EB_BEAM = 201640                       # Dnd.h SPELL_VIS_EB_BEAM: Eldritch Blast's second beam (spell_looks.py)
VIS_GORE = (201618, 201619, 201620, 201621, 201622, 201623)   # Dnd.h SPELL_VIS_GORE_*: a spell kill bursts apart (large)
GORE_SIZES = ((0, 1.0), (6, 0.45), (12, 0.7))   # the same six for a small creature (6 on) and a medium one (12 on)
GORE_ALL = [g + off for off, _ in GORE_SIZES for g in VIS_GORE]

# SpellVisual.dbc columns (benilla-formats spell_visual VisualStages has what each one does)
VIS_COL = {"precast": 1, "cast": 2, "impact": 3, "state": 4, "has_missile": 7, "persistent": 25, "missile": 8, "missile_sound": 11, "follow_ground": 17,
           "motion": 21, "instant_area": 23, "impact_area": 24}


def build_visuals(s):
    """The wizard's spells made to look the part. Every spell here is an instant cast that used to borrow one stock
    look; now: Fireball flies a bead that bursts where it lands (Flamestrike's eruption and a ring of fire, a sound and
    a jolt of the camera), Shatter rings out at its point (a thunderclap and a lightning ring), Ice Knife's shard
    bursts into frost round the target, Magic Missile flies the purple darts and Scorching Ray small fast bolts, three
    of each (the server sends the second and third: VIS_DART, VIS_RAY). New rows in SpellVisual, SpellVisualKit and
    SpellVisualEffectName, numbered on from the stock tables' last; a burst at a point plays its kit's head, world and
    base models at their effect row's own scale (column 4).

    Fireball is the big one: a slow lob (12 m/s on a high arc - our own SpellMissileMotion script, which the client runs
    each frame: it only bends the path, so the missile still lands when the server's hit does), Pyroblast's ball of
    flame at double size swelling as it falls, with a tumbling molten core inside it (VIS_FIREBALL_CORE, which the
    server launches beside it on the same arc); the caster's hands flare as they throw; where it lands Sartharion's
    Lava Strike explosion, Ragnaros's fire nova ring and a Flamestrike eruption, an infernal's crash and a hard jolt."""
    vis, kit, eff = Dbc("SpellVisual"), Dbc("SpellVisualKit"), Dbc("SpellVisualEffectName")
    motion = Dbc("SpellMissileMotion")
    chain = Dbc("SpellChainEffects")
    nxt = {"e": max(eff.records) + 1, "k": max(kit.records) + 1, "v": max(vis.records) + 1, "m": max(motion.records) + 1,
           "c": max(chain.records) + 1}

    def effect(src, scale):
        i = nxt["e"]
        nxt["e"] += 1
        eff.clone(src, i)
        eff.set(i, 4, float(scale))
        eff.set(i, 5, 0.01)
        eff.set(i, 6, 100.0)
        return i

    def new_kit(head=0, chest=0, base=0, world=0, sound=0, shake=0, lhand=0, rhand=0, anim=0xFFFFFFFF):
        i = nxt["k"]
        nxt["k"] += 1
        kit.clone(2064, i)                    # Fire Nova's area kit: no animation, no char procs
        for f in range(3, 17):
            kit.set(i, f, 0)
        kit.set(i, 1, 0xFFFFFFFF)
        kit.set(i, 2, anim)
        for f, v in ((3, head), (4, chest), (5, base), (6, lhand), (7, rhand), (14, world), (15, sound), (16, shake)):
            kit.set(i, f, v)
        return i

    # SpellChainEffects (beams): a 177-byte row - 39 four-byte columns, the bytes alpha, red, green, blue, blend (156-160),
    # the combo string (161), three more; a combo lists more rows to draw with it, each id packed so no byte is 0
    def new_chain(src, half_width, rgba, life_ms=900):
        i = nxt["c"]
        nxt["c"] += 1
        chain.clone(src, i)
        rec = chain.records[i]
        struct.pack_into("<f", rec, 2 * 4, float(half_width))
        struct.pack_into("<I", rec, 5 * 4, life_ms)
        r, g, b, a = rgba
        rec[156:160] = bytes((a, r, g, b))
        struct.pack_into("<I", rec, 161, 0)   # (no combo of its own)
        return i

    def combo_word(row):
        for hb in range(1, 256, 2):
            lo = [((row >> (8 * k)) & 0xFF) | 1 for k in range(3)]
            w = lo[0] | lo[1] << 8 | lo[2] << 16 | hb << 24
            bits = w & 0xFEFEFEFE        # the client's decode (0x9a8ce0)
            high = (bits >> 7) & 0x200000
            high = ((high | (bits & 0x20000000)) >> 3) | (bits & 0x2000000)
            high = ((high >> 4) | (bits & 0x40000000)) >> 3
            high |= bits & 0x4000000
            if ((high >> 11) | ((((bits >> 4) & 0xFF800000) | bits) & 0xFFFFFF)) & 0xFFFFFFFF == row:
                return w
        raise ValueError(row)

    def set_combo(row, rows):
        off = len(chain.strings)
        chain.strings += b"".join(struct.pack("<I", combo_word(r)) for r in rows) + b"\0\0\0\0"   # (read on past the end)
        struct.pack_into("<I", chain.records[row], 161, off)

    def new_motion(name, script):
        i = nxt["m"]
        nxt["m"] += 1
        motion.clone(13, i)                   # (Parabola's row: one missile, no flags)
        motion.set(i, 1, motion.add_string(name))
        motion.set(i, 2, motion.add_string(script.replace("\n", "\r\n")))
        return i

    def visual(src, **cols):
        i = nxt["v"]
        nxt["v"] += 1
        vis.clone(src, i)
        for col, val in cols.items():
            vis.set(i, VIS_COL[col], val)
        return i

    def spell(sid, visual_id, speed=None):
        s.set(sid, 131, visual_id)
        if speed is not None:
            s.set(sid, 47, float(speed))      # a missile flies (and the hit waits for it) whenever speed > 0

    # Fireball (200131): lobbed high and slow (transAngle 0 is up; the arc's height grows with the throw), swelling
    # as it comes down; the core inside it tumbles
    arc = ("local arc = (progress * 2) - 1\n"
           "transAngle = 0\n"
           "transMag = (1 - (arc * arc)) * (startDistance * .3 + 2)\n")
    lob = new_motion("DnD Fireball Lob", arc + "scale = 1 + (progress * .4)")
    tumble = new_motion("DnD Fireball Core", arc + "modelPitch = time * 400\nmodelRoll = time * 170\nscale = 1 + (progress * .4)")
    throw = new_kit(lhand=effect(3350, 1.6), rhand=effect(3350, 1.6), sound=1484, anim=53)    # the hands flare, a throw
    burst = new_kit(world=effect(4715, 2.2),          # Sartharion's Lava Strike: the fireball bursts
                    base=effect(2503, 1.4),           # Ragnaros's fire nova: a ring rolls out over the 6 m
                    head=effect(420, 1.4),            # a Flamestrike eruption at the heart of it
                    sound=7315, shake=4)              # an infernal's crash, and a hard jolt
    spell(200131, visual(67, cast=throw, impact_area=burst, missile=effect(1179, 2.2), motion=lob, follow_ground=0),
          speed=12)
    spell(VIS_FIREBALL_CORE, visual(67, precast=0, cast=0, impact=0, impact_area=0, missile_sound=0, follow_ground=0,
                                    missile=effect(4469, 1.2), motion=tumble), speed=12)
    # Call Lightning (201105): the caster throws up both arms (crackling) to a crack of thunder, and 0.7 s later (the
    # server: DndSpells.cpp BOLT_DELAY_MS) the bolt comes down out of the sky on the spot (VIS_SKY_BOLT, at the point):
    # the sky-strike, a lightning blast, Thorim's Hammer's ring rolling out, Netherstorm's crack and a hard jolt
    thunder = new_kit(lhand=effect(293, 1.4), rhand=effect(293, 1.4), sound=13006, anim=54)
    strike = new_kit(base=effect(74, 1.6), head=effect(5243, 0.9), world=effect(4015, 1.0), sound=9843, shake=4)
    spell(201105, visual(s.get(201105, 131), precast=0, cast=thunder, impact=0, impact_area=0, has_missile=0, missile=0,
                         missile_sound=0), speed=0)
    spell(VIS_SKY_BOLT, visual(s.get(201105, 131), precast=0, cast=0, impact=0, impact_area=strike, has_missile=0,
                               missile=0, missile_sound=0), speed=0)
    # Tidal Wave (201735): the caster throws both arms up, hands streaming, as water bursts up around them to the roar of
    # Dalaran's flooding arena; a great wave (Wave_Water, Oacha'noa's Tsunami's) rolls slowly along the ground to the
    # point, with a crest either side of it fanning out (VIS_TIDAL_CREST, cast by the server: a wall of water), and
    # crashes down - a water nova rolling out over the 4.5 m, a colossal splash, a burst of spray, a colossal crash and a
    # hard jolt; everything caught is drenched (a water elemental's splash and Riptide's at the chest)
    surge = new_kit(lhand=effect(126, 1.5), rhand=effect(126, 1.5), base=effect(3320, 0.8), sound=15355, anim=54)
    crash = new_kit(world=effect(5460, 1.1), base=effect(3656, 1.2), head=effect(5958, 2.5), sound=1269, shake=4)
    drench = new_kit(base=effect(3320, 0.8), chest=effect(5103, 1.4), sound=10012)
    spell(201735, visual(9248, precast=0, cast=surge, impact=drench, impact_area=crash, missile=effect(3541, 3.0),
                         missile_sound=12994), speed=10)
    spell(VIS_TIDAL_CREST, visual(9248, precast=0, cast=0, impact=0, impact_area=0, missile_sound=0,
                                  missile=effect(4233, 2.2)), speed=10)
    # Spirit Guardians (201331): the cleric throws up both shining hands, Divine Hymn's pillar of light rises about them
    # and Guardian Spirit's wings open, to the hymn's chord. While they hold it (the status aura 201514, DndCombat.cpp
    # ConcentrationVisual) a disc of holy light lies on the ground exactly as far as the spirits reach - the Holy Zone
    # (8.2 m across) at 1.1: 4.5 m all round - and Divine Storm's whirl of light spins about them; both go where they
    # go, and go when concentration does. Each creature the spirits strike is hit by a burst of light
    # (VIS_GUARDIAN_SMITE: Divine Storm's blow and a holy blast, with its sound)
    call = new_kit(lhand=effect(119, 1.3), rhand=effect(119, 1.3), base=effect(4220, 1.6), chest=effect(4726, 1.0),
                   sound=13000, shake=2, anim=54)
    spell(201331, visual(s.get(201331, 131), precast=0, cast=call, impact=0, impact_area=0))
    guard = new_kit(base=effect(6017, 1.1), chest=effect(4674, 1.9), sound=13876)
    spell(201514, visual(s.get(201514, 131), precast=0, cast=0, impact=0, state=guard))
    spell(VIS_GUARDIAN_SMITE, visual(s.get(201331, 131), precast=0, cast=0, impact_area=0, has_missile=0, missile=0,
                                     missile_sound=0, impact=new_kit(chest=effect(110, 1.2), base=effect(4675, 1.0),
                                                                     sound=13445)), speed=0)
    # Gore (DndSpells.cpp SpellKillGore): a creature a spell kills bursts apart where it stood - Death Knight's Corpse
    # Explosion, a ghoul's burst, a bloody explosion and blood splashed over the ground, a ghoul's pop and a jolt; the
    # undead in a shower of bones instead. On top, the killing spell's mark: a burst of flame, a lightning blast, an
    # icy shatter, a green splash
    # - in three sizes, as big as the creature (a kobold pops; the server picks by its model's height)
    for off, f in GORE_SIZES:
        shake = 2 if f >= 0.7 else 0
        burst = new_kit(world=effect(4260, 1.6 * f), head=effect(4282, 1.3 * f), chest=effect(228, 2.2 * f),
                        base=effect(6334, 1.2 * f), sound=12878, shake=shake)
        shower = new_kit(world=effect(6189, 1.3 * f), chest=effect(3200, 1.2 * f), head=effect(4282, 0.8 * f),
                         base=effect(6334, 0.6 * f), sound=13001, shake=shake)
        flames = new_kit(world=effect(2503, 0.7 * f), head=effect(420, 0.7 * f), sound=6525)
        blast = new_kit(chest=effect(5243, 1.0 * f), base=effect(74, 1.0 * f), sound=9843)
        shatter = new_kit(world=effect(282, 1.2 * f), head=effect(6480, 1.0 * f), sound=14178)
        splash = new_kit(chest=effect(621, 2.2 * f), base=effect(6334, 0.8 * f), sound=16568)
        for sid, k in zip(VIS_GORE, (burst, shower, flames, blast, shatter, splash)):
            spell(sid + off, visual(s.get(VIS_SKY_BOLT, 131), precast=0, cast=0, impact=0, impact_area=k, has_missile=0,
                                    missile=0, missile_sound=0), speed=0)
    # Hunger of Hadar's blackness on the ground (GROUND_HUNGER_OF_HADAR, 201604; the kit a lasting area shows is the
    # visual's persistent one, column 25): Algalon's black hole filling the 6 m sphere (11 m across as it is), Kel'Thuzad's
    # shadow fissure over the ground under it (its own 2.25: as wide), Death and Decay's dark swirl, and the Void God's
    # murmur; Yogg-Saron's tentacles writhe up out of it (the server: DndCombat.cpp SummonTentacles)
    hunger = new_kit(world=effect(5401, 1.1), base=effect(3443, 2.25), head=effect(3711, 1.0), sound=12220)
    spell(201604, visual(s.get(201604, 131), persistent=hunger))
    # Lightning Bolt (200132): no little bolt flies - a beam the width of a man runs the whole 30 m line (to a wall, if
    # one's nearer): the server leaves an invisible mark at its end (NPC_BOLT_END) and draws VIS_BOLT_BEAM to it. The
    # beam is four SpellChainEffects rows in one (a combo): a thick blue-white core, two jagged lightning arcs about it
    # and a wide glow. Each creature it catches bursts (VIS_BOLT_HIT); the caster thrusts both crackling hands forward
    # to a boom of thunder and a jolt
    core = new_chain(881, half_width=1.3, rgba=(150, 210, 255, 235))           # (ManaBeam: a solid beam)
    arcs = new_chain(743, half_width=0.9, rgba=(220, 235, 255, 255))           # (Chain Lightning's: jagged)
    arcs2 = new_chain(1, half_width=0.7, rgba=(180, 220, 255, 255))            # (Lightning.blp: more jags)
    glow = new_chain(671, half_width=2.6, rgba=(40, 110, 255, 200))            # (a wide blue glow)
    set_combo(core, [arcs, arcs2, glow])
    blast = new_kit(lhand=effect(293, 1.6), rhand=effect(293, 1.6), sound=13006, shake=3, anim=53)
    spell(200132, visual(s.get(200132, 131), precast=0, cast=blast, impact=0, has_missile=0, missile=0, missile_sound=0),
          speed=0)
    beam = new_kit()
    kit.set(beam, 17, 0)                       # CharProc 0: a beam (to the spell's target), the row in CharParamZero
    kit.set(beam, 21, float(core))
    spell(VIS_BOLT_BEAM, visual(s.get(200132, 131), precast=0, cast=beam, has_missile=0, missile=0, missile_sound=0,
                                impact=new_kit(chest=effect(5243, 1.2), sound=1506)), speed=0)
    spell(VIS_BOLT_HIT, visual(s.get(200132, 131), precast=0, cast=0, has_missile=0, missile=0, missile_sound=0,
                               impact=new_kit(chest=effect(332, 1.6), base=effect(5243, 0.7), sound=1506)), speed=0)
    # Shatter (200123): a directed cast at the hand, a thunderclap and a lightning ring at the point
    ring = new_kit(world=effect(349, 0.7), base=effect(4015, 0.45), sound=3090, shake=3)
    spell(200123, visual(145, cast=730, instant_area=ring))
    # Ice Knife (200116): Ice Lance's shard; on the target, its impact and a small frost nova round it
    frost = new_kit(chest=3075, base=effect(282, 0.35), sound=10009)
    spell(200116, visual(7906, impact=frost))
    # every other spell and class action: tools/spell_looks.py (Magic Missile's darts, Scorching Ray's rays, the beams...)
    import spell_looks
    from types import SimpleNamespace
    looks = SimpleNamespace(fx=effect, new_kit=new_kit, visual=visual, spell=spell, new_chain=new_chain,
                            set_combo=set_combo, new_motion=new_motion, kit=kit)
    spell_looks.build(looks, s)
    gore_looks.build(looks, s, s.get(VIS_SKY_BOLT, 131))     # deaths by damage type: tools/gore_looks.py
    return vis, kit, eff, motion, chain


def build_spells():
    s = Dbc("Spell")
    name_flags = s.get(133, 152)

    def make(new_id, src, name, rank, desc, effects, rng, icon=None, visual=None, duration=DUR_NONE, gcd=1000,
             tooltip="", clear_attr_ex=False, facing=0, family=0, attr_clear=0):
        s.clone(src, new_id)
        f = lambda i, v, fmt=None: s.set(new_id, i, v, fmt)  # noqa: E731
        # the source spell's own requirements never carry over (found by the self-test jig, tools/selftest.py):
        #   attr0 "on next melee swing" (0x4, 0x400) - the action would wait for a white swing, and those are blocked
        #   attr1 "requires combo points" (0x100000, 0x400000) - Overpower's dodge combo point
        #   TargetCreatureType (17) - Shackle Undead's undead-only
        f(4, s.get(new_id, 4) & ~(attr_clear | 0x4 | 0x400))
        f(5, s.get(new_id, 5) & ~(0x100000 | 0x400000))
        for i in (1, 2, 3, 12, 13, 14, 15, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 36, 37):
            f(i, 0)
        f(19, facing)
        if clear_attr_ex:
            f(5, 0)
        # SPELL_ATTR3_ALWAYS_HIT: WoW's own level-based hit table must never decide - the D&D d20 does
        # (without it a level 2 caster "misses" a level 11 target before the D&D roll even happens)
        f(7, s.get(new_id, 7) | 0x40000)
        f(28, 1)                                # instant
        f(38, 1)
        f(39, 1)
        f(40, duration)
        for i in range(41, 46):
            f(i, 0)                              # no mana
        f(46, rng)
        f(48, 0)
        for i in range(50, 68):
            f(i, 0)                              # totems, reagents
        f(68, -1, "i")
        f(69, 0)
        f(70, 0)
        for k in range(3):
            eff = effects[k] if k < len(effects) else None
            for base in (71, 74, 80, 83, 86, 89, 92, 95, 98, 104, 107, 110, 113, 116):
                f(base + k, 0)
            for base in (77, 101, 119):
                f(base + k, 0.0)
            for j in range(3):
                f(122 + k * 3 + j, 0)
            if eff:
                f(71 + k, eff["effect"])
                f(86 + k, eff.get("target", 0))
                f(89 + k, eff.get("targetB", 0))
                f(92 + k, eff.get("radius", 0))
                f(95 + k, eff.get("aura", 0))
                f(80 + k, eff.get("bp", 0), "i")
                f(110 + k, eff.get("misc", 0), "i")
                f(122 + k * 3, eff.get("mask", 0))
                f(101 + k, 1.0)
        # a spell aimed at a spot (an area at a point, a persistent cloud, a teleport's landing) needs Targets' "dest
        # location" flag (field 16, 0x40): without it the client never shows the ground circle, and the spell lands on
        # the caster - Shatter, Sleep, Cloud of Daggers, Web, Misty Step... did, unless their source spell had the flag
        if any(e.get("target") in (T_DEST_AREA_ENEMY, T_DEST_DEST, T_DYNOBJ_ENEMY) for e in effects if e):
            f(16, s.get(new_id, 16) | 0x40)
        if visual is not None:
            f(131, visual)
        f(132, 0)
        if icon is not None:
            f(133, icon)
        for i in range(136, 204):
            if i not in (152, 169, 186, 203):
                f(i, 0)
        f(136, s.add_string(name))
        f(153, s.add_string(rank))
        f(170, s.add_string(desc))
        f(187, s.add_string(tooltip))
        for i in (152, 169, 186, 203):
            f(i, name_flags)
        f(204, 0)
        f(205, 133 if gcd else 0)
        f(206, gcd)
        f(207, 0)
        for i in (208, 209, 210, 211):
            f(i, 0)                              # no class family: keeps the stock mage scripts away
        if family:
            f(208, DND_FAMILY)                   # our own family, only for spells other spells modify
            f(209, family)
        for i in (216, 217, 218):
            f(i, 1.0)
        for i in (219, 220, 221, 222, 223, 224, 226, 232, 233):
            f(i, 0)
        for i in (229, 230, 231):
            f(i, 0.0)

    E = lambda effect, target=0, **kw: dict(effect=effect, target=target, **kw)  # noqa: E731
    hit = [E(DUMMY, T_ENEMY)]
    selfd = [E(DUMMY, T_CASTER)]

    # common actions
    make(200001, 5277, "End Turn", "Free", "End your turn. Unused movement and actions are lost.", selfd, R_SELF,
         icon=1784, visual=0, gcd=0)
    make(200002, 1752, "Attack", "Action", "Make a melee attack with your main-hand weapon:\nd20 + ability modifier + "
         "proficiency against the target's Armour Class.", hit, R_MELEE, icon=26)
    make(200003, 2983, "Dash", "Action", "Double your movement speed for this turn.", selfd, R_SELF, icon=516)
    make(200004, 5277, "Disengage", "Action", "Moving this turn doesn't provoke Opportunity Attacks.", selfd,
         R_SELF, icon=539)
    make(200005, 10, "Jump", "Bonus Action", "Leap to a spot up to (Strength x 0.75) m away, minimum 4.5 m. Jumping "
         "doesn't use movement, but leaving an enemy's reach still provokes Opportunity Attacks (unless you Disengaged).", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_JUMP,
         icon=3149, visual=0, clear_attr_ex=True, family=FLAG_JUMP)
    make(200006, 11976, "Shove", "Bonus Action", "Athletics contest against the target's Athletics or Acrobatics. "
         "On a success the target is pushed 4.5 m away. An ally lets you: no contest.", [E(DUMMY, T_ANY)], R_MELEE, icon=280)
    # Help: a friendly target (cloned from Lesser Heal), with Resurrection's icon
    make(200010, 2050, "Help", "Action", "Help an ally who is down. In a fight it stabilises them: no more death "
         "saves, but they stay down until healed or given a potion. After a fight they get up with 1 hit point.\n"
         "Stand next to them.", [E(DUMMY, T_ALLY)], R_MELEE, icon=s.get(2006, 133))
    s.set(200010, 6, s.get(200010, 6) | 0x1)   # SPELL_ATTR2_CAN_TARGET_DEAD: the downed look like corpses to the client
    ally = [E(DUMMY, T_ALLY)]
    spot = lambda r: [E(DUMMY, T_DEST_DEST, radius=r)]  # noqa: E731
    # the bard
    make(201001, 8092, "Vicious Mockery", "Cantrip", "Action  -  Enchantment cantrip\nA string of insults laced with magic: the "
         "target makes a Wisdom save or takes 1d4 Psychic damage (2d4 from level 5) and has disadvantage on its next attack.\n"
         "Range 18 m.", hit, R_18)
    make(201002, 19740, "Bardic Inspiration", "Bonus Action", "Bonus Action\nAnother player within 18 m gains a d6 (a d8 from "
         "level 5) that goes on their next attack roll, save or check that would otherwise fall short.\nCharisma modifier uses a "
         "long rest (a short rest from level 5).", ally, R_18)
    make(201003, 19750, "Healing Word", "Level 1 Evocation", "Bonus Action  -  1st-level spell slot\nAn ally within 18 m regains "
         "1d4 + your spellcasting modifier hit points (+1d4 a slot level above 1st). Gets the fallen back up.\nRange 18 m.",
         ally, R_18)
    make(201004, 635, "Cure Wounds", "Level 1 Evocation", "Action  -  1st-level spell slot\nA touch: an ally regains 1d8 + your "
         "spellcasting modifier hit points (+1d8 a slot level above 1st). Gets the fallen back up.", ally, R_MELEE)
    make(201005, 6343, "Thunderwave", "Level 1 Evocation", "Action  -  1st-level spell slot\nA wave of thunder from you: every "
         "creature within 4.5 m makes a Constitution save, taking 2d8 Thunder damage (half on a success); those that fail are "
         "thrown 3 m back.", selfd, R_SELF)
    make(201006, 5782, "Hypnotic Pattern", "Level 3 Illusion", "Action  -  3rd-level spell slot (concentration)\nA twisting web "
         "of colour in a 4.5 m radius: each creature makes a Wisdom save or is entranced - it does nothing until something "
         "hurts it.\nRange 18 m.", spot(RAD_4_5), R_18, clear_attr_ex=True)
    # the druid
    make(201101, 133, "Produce Flame", "Cantrip", "Action  -  Conjuration cantrip\nA flame in your hand, hurled: spell attack, "
         "1d8 Fire damage (2d8 from level 5).\nRange 18 m.", hit, R_18)
    make(201102, 1126, "Shillelagh", "Cantrip", "Bonus Action  -  Transmutation cantrip\nFor the rest of the fight, your "
         "quarterstaff or club strikes with your Wisdom, and with a d8.", selfd, R_SELF)
    make(201103, 339, "Entangle", "Level 1 Conjuration", "Action  -  1st-level spell slot (concentration)\nWeeds and vines in a "
         "6 m radius: each creature makes a Strength save or is restrained - going nowhere, easier to hit, and its own attacks "
         "at disadvantage. It can strain to break free instead of attacking.\nRange 18 m.", spot(RAD_6), R_18,
         clear_attr_ex=True)
    make(201104, 8921, "Moonbeam", "Level 2 Evocation", "Action  -  2nd-level spell slot (concentration)\nA column of pale "
         "light in a 1.5 m radius: whoever is in it, or starts a turn in it, makes a Constitution save, taking 2d10 Radiant damage "
         "(half on a success).\nRange 18 m.", spot(RAD_1_5), R_18, clear_attr_ex=True)
    make(201105, 403, "Call Lightning", "Level 3 Conjuration", "Action  -  3rd-level spell slot (concentration)\nA storm cloud: "
         "thunder cracks, and a bolt comes down out of the sky on a 1.5 m radius - Dexterity save, 3d10 Lightning damage, "
         "half on a success. While you concentrate, cast it again on a later turn with no slot. Under an open sky the "
         "storm breaks into rain (a drizzle for 3 minutes, unless it's snowing or raining already).\nRange 27 m.", spot(RAD_1_5), R_27, clear_attr_ex=True)
    make(201106, 22812, "Barkskin", "Level 2 Transmutation", "Action  -  2nd-level spell slot (concentration)\nYour skin turns "
         "to bark: your Armour Class can't be less than 16.", selfd, R_SELF)
    for sid, name, src, desc in (
            (201110, "Wild Shape: Wolf", 2645, "AC 13, 11 hit points, 12 m. Bite +4, 2d4+2 Piercing; a creature it hits makes a "
             "DC 11 Strength save or falls prone."),
            (201111, "Wild Shape: Brown Bear", 5487, "AC 11, 34 hit points. Claws +6, 2d6+4 Slashing, then a bite, 1d8+4 Piercing "
             "(Circle of the Moon)."),
            (201112, "Wild Shape: Dire Wolf", 2645, "AC 14, 37 hit points, 15 m. Bite +5, 2d6+3 Piercing; DC 13 Strength save or "
             "prone (Circle of the Moon)."),
            (201113, "Wild Shape: Sabre-tooth", 768, "AC 12, 52 hit points. Claws +6, 2d6+5 Slashing, then a bite, 1d10+5 "
             "Piercing; DC 14 Strength save or prone (Circle of the Moon, level 6).")):
        make(sid, 5277, name, "Action", "Action (a Bonus Action for the Circle of the Moon)  -  twice a short rest\nBecome a "
             "beast: its Armour Class, attacks and speed are yours, and its hit points stand in front of your own. When they "
             "run out you change back, and the rest of the blow carries over. No spells while shaped.\n" + desc, selfd,
             R_SELF, icon=s.get(src, 133))
    make(201114, 5277, "Revert", "Bonus Action", "Bonus Action\nReturn to your own shape.", selfd, R_SELF,
         icon=s.get(5487, 133))
    # more spells (5e lists), on mechanics already here
    make(201201, 686, "Chill Touch", "Cantrip", "Action  -  Necromancy cantrip\nA ghostly hand: spell attack, 1d8 Necrotic "
         "damage (2d8 from level 5).\nRange 27 m.", hit, R_27)
    make(201202, 172, "Acid Splash", "Cantrip", "Action  -  Conjuration cantrip\nA bubble of acid: the target - and one creature "
         "right next to it - makes a Dexterity save or takes 1d6 Acid damage (2d6 from level 5).\nRange 18 m.", hit, R_18)
    make(201203, 980, "Poison Spray", "Cantrip", "Action  -  Conjuration cantrip\nA puff of noxious gas: the target makes a "
         "Constitution save or takes 1d12 Poison damage (2d12 from level 5).\nRange 3 m.", hit, R_MELEE)
    make(201211, 980, "Ray of Sickness", "Level 1 Necromancy", "Action  -  1st-level spell slot\nA ray of sickening energy: "
         "spell attack, 2d8 Poison damage (+1d8 a slot level above 1st); then a Constitution save or Poisoned.\nRange 18 m.",
         hit, R_18)
    make(201212, 403, "Witch Bolt", "Level 1 Evocation", "Action  -  1st-level spell slot (concentration)\nA crackling arc: "
         "spell attack, 1d12 Lightning damage (+1d12 a slot level above 1st). While the arc holds, cast it again on a later "
         "turn with no slot: at the same creature it hits by itself for 1d12.\nRange 18 m.", hit, R_18)
    make(201213, 2637, "Sleep", "Level 1 Enchantment", "Action  -  1st-level spell slot\nRoll 5d8 (+2d8 a slot level above "
         "1st): creatures in a 6 m radius fall asleep, weakest first, as long as the total covers their hit points. They sleep "
         "until something hurts them; attacks on them have advantage.\nRange 27 m.", spot(RAD_6), R_27, clear_attr_ex=True)
    make(201214, 19740, "Heroism", "Level 1 Enchantment", "Action  -  1st-level spell slot (concentration)\nA touch fills an "
         "ally (or you) with courage: temporary hit points equal to your spellcasting modifier at the start of each of their "
         "turns.", ally, R_MELEE)
    make(201221, 1680, "Cloud of Daggers", "Level 2 Conjuration", "Action  -  2nd-level spell slot (concentration)\nSpinning "
         "daggers fill a 1.5 m radius: 4d4 Slashing damage (+2d4 a slot level above 2nd) to whoever is in it, and to anything "
         "that starts its turn there.\nRange 18 m.", spot(RAD_1_5), R_18, clear_attr_ex=True)
    make(201222, 745, "Web", "Level 2 Conjuration", "Action  -  2nd-level spell slot (concentration)\nThick sticky webbing in "
         "a 3 m radius: each creature makes a Dexterity save or is restrained. It can strain to break free instead of "
         "attacking.\nRange 18 m.", spot(RAD_3), R_18, clear_attr_ex=True)
    make(201223, 5277, "Blur", "Level 2 Illusion", "Action  -  2nd-level spell slot (concentration)\nYour body blurs and "
         "shifts: attacks on you have disadvantage.", selfd, R_SELF, icon=s.get(1856, 133))
    make(201231, 5782, "Fear", "Level 3 Illusion", "Action  -  3rd-level spell slot (concentration)\nA 9 m cone of terror: "
         "each creature makes a Wisdom save or is frightened - disadvantage on its attacks - until it shakes it off (a Wisdom "
         "save each turn).", spot(RAD_1), R_FAR, clear_attr_ex=True)
    make(201232, 5740, "Stinking Cloud", "Level 3 Conjuration", "Action  -  3rd-level spell slot (concentration)\nA 6 m sphere "
         "of yellow gas: a creature that starts its turn in it makes a Constitution save or spends the turn retching.\n"
         "Range 27 m.", spot(RAD_6), R_27, clear_attr_ex=True)
    make(201233, 10, "Hunger of Hadar", "Level 3 Conjuration", "Action  -  Pact Magic slot (3rd, concentration)\nA 6 m sphere "
         "of freezing blackness: difficult terrain, and 2d6 Cold damage to anything that starts its turn inside.\nRange 27 m.",
         spot(RAD_6), R_27, clear_attr_ex=True)
    make(201234, 10, "Sleet Storm", "Level 3 Conjuration", "Action  -  3rd-level spell slot (concentration)\nFreezing rain and "
         "sleet in a 9 m radius: difficult terrain, and a creature that starts its turn there makes a Dexterity save or falls "
         "prone.\nRange 27 m.", spot(RAD_9), R_27, clear_attr_ex=True)
    # the cleric
    make(201301, 14914, "Sacred Flame", "Cantrip", "Action  -  Evocation cantrip\nRadiance descends on a creature: a Dexterity "
         "save or 1d8 Radiant damage (2d8 from level 5).\nRange 18 m.", hit, R_18)
    make(201302, 589, "Toll the Dead", "Cantrip", "Action  -  Necromancy cantrip\nA dolorous bell: a Wisdom save or 1d8 Necrotic "
         "damage - 1d12 if it's already hurt (two dice from level 5).\nRange 18 m.", hit, R_18)
    make(201311, 19740, "Bless", "Level 1 Enchantment", "Action  -  1st-level spell slot (concentration)\nYour target and the "
         "two allies nearest you (within 9 m) add 1d4 to attack rolls and saves that would otherwise fall short.", ally, R_18)
    make(201312, 585, "Guiding Bolt", "Level 1 Evocation", "Action  -  1st-level spell slot\nA flash of light: spell attack, "
         "4d6 Radiant damage (+1d6 a slot level above 1st), and the next attack on it has advantage.\nRange 27 m.", hit, R_27)
    make(201313, 589, "Inflict Wounds", "Level 1 Necromancy", "Action  -  1st-level spell slot\nA touch of decay: melee spell "
         "attack, 3d10 Necrotic damage (+1d10 a slot level above 1st).", hit, R_MELEE)
    make(201314, 17, "Shield of Faith", "Level 1 Abjuration", "Bonus Action  -  1st-level spell slot (concentration)\nA "
         "shimmering field around an ally (or you): +2 Armour Class.\nRange 18 m.", ally, R_18)
    make(201321, 19740, "Aid", "Level 2 Abjuration", "Action  -  2nd-level spell slot\nYour target and the two allies nearest "
         "you (within 9 m) heal 5 hit points and gain 5 temporary hit points.", ally, R_18)
    make(201322, 528, "Lesser Restoration", "Level 2 Abjuration", "Action  -  2nd-level spell slot\nA touch ends Poisoned.",
         ally, R_MELEE)
    make(201323, 596, "Prayer of Healing", "Level 2 Evocation", "Action  -  2nd-level spell slot, not in a fight\nUp to six "
         "allies within 9 m each heal 2d8 + your spellcasting modifier.", selfd, R_SELF)
    make(201331, 48263, "Spirit Guardians", "Level 3 Conjuration", "Action  -  3rd-level spell slot (concentration)\nSpirits "
         "circle you, as far as the light on the ground: a creature that starts its turn within 4.5 m of you, or comes in on its "
         "turn, makes a Wisdom save (once a turn), taking 3d8 Radiant damage (half on a success), and moves at half speed. They "
         "go where you go, and last as long as you concentrate.", selfd, R_SELF)
    make(201332, 596, "Mass Healing Word", "Level 3 Evocation", "Bonus Action  -  3rd-level spell slot\nUp to six allies within "
         "18 m each heal 1d4 + your spellcasting modifier.", selfd, R_SELF)
    make(201341, 5277, "Channel Divinity: Turn Undead", "Action", "Action  -  Channel Divinity\nUndead within 9 m make a Wisdom "
         "save or are turned: they cower and do nothing until hurt. From level 5, the weak (CR 1/2 or less) are destroyed.",
         selfd, R_SELF, icon=s.get(10326, 133))
    make(201342, 5277, "Channel Divinity: Preserve Life", "Action", "Action  -  Channel Divinity (Life)\n5 x your cleric level "
         "of healing, shared out among allies within 9 m - the most hurt first, none above half their hit points. Gets the "
         "fallen back up.", selfd, R_SELF, icon=s.get(2060, 133))
    make(201343, 5277, "Channel Divinity: Destructive Wrath", "Free", "Free  -  Channel Divinity (Tempest)\nYour next "
         "lightning or thunder damage roll is at its highest.", selfd, R_SELF, icon=s.get(403, 133))
    # the third batch of 5e spells (no reactions); creatures cast many of these too (DndSpells.cpp CreatureCast)
    anyone = [E(DUMMY, T_ANY)]
    make(201701, 339, "Thorn Whip", "Cantrip", "Action  -  Transmutation cantrip\nA thorny vine lashes out: spell attack, 1d6 "
         "Piercing damage (2d6 from level 5), and the target is pulled up to 3 m towards you.\nRange 9 m.", hit, R_NINE)
    make(201702, 116, "Frostbite", "Cantrip", "Action  -  Evocation cantrip\nNumbing frost: the target makes a Constitution save "
         "or takes 1d6 Cold damage (2d6 from level 5) and has disadvantage on its next attack.\nRange 18 m.", hit, R_18)
    make(201703, 8092, "Mind Sliver", "Cantrip", "Action  -  Enchantment cantrip\nA spike of psychic disruption: the target makes "
         "an Intelligence save or takes 1d6 Psychic damage (2d6 from level 5), and takes 1d4 off its next save before your next "
         "turn.\nRange 18 m.", hit, R_18)
    make(201704, 15237, "Word of Radiance", "Cantrip", "Action  -  Evocation cantrip\nBurning radiance bursts from you: every "
         "foe within 5 m (melee reach) makes a Constitution save or takes 1d6 Radiant damage (2d6 from level 5).", selfd, R_SELF)
    make(201705, 6343, "Thunderclap", "Cantrip", "Action  -  Evocation cantrip\nA deafening crack: every foe within 5 m "
         "(melee reach) makes a Constitution save or takes 1d6 Thunder damage (2d6 from level 5).", selfd, R_SELF)
    make(201706, 5570, "Infestation", "Cantrip", "Action  -  Conjuration cantrip\nA cloud of mites: the target makes a "
         "Constitution save or takes 1d6 Poison damage (2d6 from level 5) and is driven 1.5 m in a random direction.\nRange 9 m.",
         hit, R_NINE)
    make(201707, 1082, "Primal Savagery", "Cantrip", "Action  -  Transmutation cantrip\nYour teeth or nails sharpen: melee spell "
         "attack, 1d10 Acid damage (2d10 from level 5).", hit, R_MELEE)
    make(201708, 871, "Blade Ward", "Cantrip", "Action  -  Abjuration cantrip, in a fight\nUntil your next turn, bludgeoning, "
         "piercing and slashing damage against you is halved.", selfd, R_SELF)
    make(201709, 2120, "Create Bonfire", "Cantrip", "Action  -  Conjuration cantrip (concentration)\nA bonfire on the ground "
         "in a 1.5 m radius: whoever is in it, or starts a turn in it, makes a Dexterity save or takes 1d8 Fire damage (2d8 from "
         "level 5).\nRange 18 m.", spot(RAD_1_5), R_18, clear_attr_ex=True)
    make(201711, 5246, "Command", "Level 1 Enchantment", "Action  -  1st-level spell slot\nA one-word command - \"Halt!\": the "
         "target makes a Wisdom save or loses its next turn. Mindless things (Intelligence 3 or less) don't understand it.\n"
         "Range 18 m.", hit, R_18)
    make(201712, 20066, "Hideous Laughter", "Level 1 Enchantment", "Action  -  1st-level spell slot (concentration)\nEverything "
         "is suddenly hilarious: the target makes a Wisdom save or falls prone, helpless with laughter - its turns are lost "
         "until it makes the save (once a turn). Creatures of Intelligence 4 or less don't get the joke.\nRange 18 m.", hit, R_18)
    make(201713, 702, "Bane", "Level 1 Enchantment", "Action  -  1st-level spell slot (concentration)\nThe target and the two "
         "foes nearest it (within 9 m of it; one more a slot level above 1st) make a Charisma save, or take 1d4 off their attack rolls "
         "and saving throws.\nRange 18 m.", hit, R_18)
    make(201714, 8042, "Earth Tremor", "Level 1 Evocation", "Action  -  1st-level spell slot\nYou strike the ground: every foe "
         "within 3 m makes a Dexterity save or takes 1d6 Bludgeoning damage (+1d6 a slot level above 1st) and is knocked prone.",
         selfd, R_SELF)
    make(201715, 2764, "Catapult", "Level 1 Transmutation", "Action  -  1st-level spell slot\nA stone hurled by magic: the target "
         "makes a Dexterity save or takes 3d8 Bludgeoning damage (+1d8 a slot level above 1st).\nRange 18 m.", hit, R_18,
         icon=s.get(2764, 133))
    make(201716, 50796, "Chaos Bolt", "Level 1 Evocation", "Action  -  1st-level spell slot (sorcerer)\nA wavering mass of "
         "chaotic energy: spell attack, 2d8 + 1d6 damage (+1d6 a slot level above 1st). The first d8 picks the type - acid, cold, "
         "fire, force, lightning, poison, psychic or thunder. If the two d8s match, it leaps to another foe within 9 m (each "
         "foe once).\nRange 18 m.", hit, R_18)
    make(201717, 6346, "Sanctuary", "Level 1 Abjuration", "Bonus Action  -  1st-level spell slot, in a fight\nWard yourself or "
         "another player: a foe that would attack them must first make a Wisdom save, or turn on someone else. It ends if the "
         "warded one attacks or turns a spell on a foe. Areas still reach them.\nRange 9 m.", ally, R_NINE)
    make(201718, 31661, "Color Spray", "Level 1 Illusion", "Action  -  1st-level spell slot\nA dazzling 4.5 m cone of colour: "
         "roll 6d10 (+2d10 a slot level above 1st); creatures in it are blinded until your next turn, weakest first, as long as "
         "the total covers their hit points. Blinded: its attacks at disadvantage, attacks on it at advantage.", spot(RAD_1), R_FAR,
         clear_attr_ex=True)
    make(201721, 24275, "Spiritual Weapon", "Level 2 Evocation", "Bonus Action  -  2nd-level spell slot\nA floating spectral "
         "weapon strikes a foe: melee spell attack, 1d8 + your spellcasting modifier Force damage. It stays for the fight: cast "
         "it again on a later turn (a Bonus Action) with no slot.\nRange 18 m.", hit, R_18)
    make(201722, 9591, "Acid Arrow", "Level 2 Evocation", "Action  -  2nd-level spell slot\nA shimmering green arrow: spell "
         "attack, 4d4 Acid damage, and 2d4 more at the start of its next turn (each +1d4 a slot level above 2nd). A miss still "
         "splashes it for half, and nothing more.\nRange 27 m.", hit, R_27)
    make(201723, 2094, "Blindness", "Level 2 Necromancy", "Action  -  2nd-level spell slot\nThe target makes a Constitution save "
         "or is blinded - its attacks at disadvantage, attacks on it at advantage. It saves again at the start of each of its "
         "turns.\nRange 18 m.", hit, R_18)
    make(201724, 55342, "Mirror Image", "Level 2 Illusion", "Action  -  2nd-level spell slot, in a fight\nThree illusory doubles "
         "of you. When a foe attacks you, a d20 decides whether it strikes a double instead (6 or more with three, 8 with two, "
         "11 with one); a double has Armour Class 10 + your Dexterity modifier, and a hit destroys it.", selfd, R_SELF)
    make(201725, 15407, "Mind Spike", "Level 2 Divination", "Action  -  2nd-level spell slot\nA spike of psychic pain: the target "
         "makes a Wisdom save, taking 3d8 Psychic damage (+1d8 a slot level above 2nd), half on a success.\nRange 18 m.", hit, R_18)
    make(201726, 10, "Snowball Swarm", "Level 2 Evocation", "Action  -  2nd-level spell slot\nA flurry of magic snowballs bursts "
         "in a 3 m radius: each creature makes a Dexterity save, taking 3d6 Cold damage (+1d6 a slot level above 2nd), half on a "
         "success.\nRange 18 m.", [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_3)], R_18, clear_attr_ex=True)
    make(201727, 2120, "Flaming Sphere", "Level 2 Conjuration", "Action  -  2nd-level spell slot (concentration)\nA ball of "
         "fire, burning in a 1.5 m radius: whoever is beside it when it appears, or starts a turn there, makes a Dexterity save, taking 2d6 Fire damage "
         "(+1d6 on the cast a slot level above 2nd), half on a success.\nIt takes a turn after yours: cast it again then "
         "(free) to roll it up to 9 m - the first creature it rams makes the save, and it stops there.\nRange 18 m.", spot(RAD_1_5), R_18, clear_attr_ex=True)
    make(201728, 1714, "Ray of Enfeeblement", "Level 2 Necromancy", "Action  -  2nd-level spell slot (concentration)\nA black "
         "beam of enervating energy: spell attack; on a hit, its weapons deal half damage. It makes a Constitution save at the "
         "start of each of its turns to end it.\nRange 18 m.", hit, R_18)
    make(201731, 2825, "Haste", "Level 3 Transmutation", "Action  -  3rd-level spell slot (concentration), in a fight\nYou or "
         "another player: +2 Armour Class, double speed, advantage on Dexterity saves, and one more weapon attack when they take "
         "the Attack action. When it ends, a wave of lethargy costs them their next turn.\nRange 9 m.", ally, R_NINE)
    make(201732, 31589, "Slow", "Level 3 Transmutation", "Action  -  3rd-level spell slot (concentration)\nThe target and up to "
         "five foes within 6 m of it make a Wisdom save, or are slowed: -2 Armour Class, half speed, no reactions, -2 on "
         "Dexterity saves. Each saves again at the start of its turns.\nRange 18 m.", hit, R_18)
    make(201733, 527, "Dispel Magic", "Level 3 Abjuration", "Action  -  3rd-level spell slot\nOn a friend: the spells laid on them "
         "end - held, restrained, frightened, asleep or entranced, blinded, the laughter, a command, bane, slow, enfeeblement. "
         "On a foe: the spell it holds ends, and its own protections (blessings, mirror images, haste).\nRange 18 m.", anyone, R_18)
    make(201734, 1953, "Thunder Step", "Level 3 Conjuration", "Action  -  3rd-level spell slot\nYou teleport to a spot up to "
         "27 m away; a thunderous boom where you stood: each creature within 3 m of where you stood makes a Constitution save, taking 3d10 "
         "Thunder damage (+1d10 a slot level above 3rd), half on a success.", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_27,
         clear_attr_ex=True)
    make(201735, 50516, "Tidal Wave", "Level 3 Conjuration", "Action  -  3rd-level spell slot\nA great wave rolls out and crashes down in a "
         "4.5 m radius: each creature makes a Dexterity save, taking 4d8 Bludgeoning damage and knocked prone, or half and on its "
         "feet on a success.\nRange 18 m.", [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_4_5)], R_18, clear_attr_ex=True)
    make(201736, 774, "Aura of Vitality", "Level 3 Evocation", "Bonus Action  -  3rd-level spell slot (concentration)\nHealing "
         "energy flows from you: you or an ally within 9 m regains 2d6 hit points. While you concentrate, do it again on a later "
         "turn (a Bonus Action) with no slot.\nRange 9 m.", ally, R_NINE)
    make(201737, 2006, "Revivify", "Level 3 Necromancy", "Action  -  3rd-level spell slot, in a fight\nTouch a friend who fell "
         "in this fight, their spirit still with them: they come back to life with 1 hit point.", ally, R_MELEE)
    s.set(201737, 6, s.get(201737, 6) | 0x1)   # SPELL_ATTR2_CAN_TARGET_DEAD (as Help)
    # 4th level: no slot for these before level 7 - scrolls (tools/shops.py, finds, what creatures carry) and the strongest
    # creatures cast them (DndSpells.cpp)
    make(201741, 10, "Ice Storm", "Level 4 Evocation", "Action  -  4th-level spell (a scroll)\nHail pounds a 6 m radius: each "
         "creature makes a Dexterity save, taking 2d8 Bludgeoning and 4d6 Cold damage, half on a success.\nRange 27 m.",
         [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_6)], R_27, clear_attr_ex=True)
    make(201742, 172, "Blight", "Level 4 Necromancy", "Action  -  4th-level spell (a scroll)\nNecromantic energy drains the "
         "target: a Constitution save, 8d8 Necrotic damage, half on a success.\nRange 18 m.", hit, R_18)
    make(201743, 9591, "Vitriolic Sphere", "Level 4 Evocation", "Action  -  4th-level spell (a scroll)\nA ball of emerald acid "
         "bursts in a 6 m radius: each creature makes a Dexterity save, taking 10d4 Acid damage, half on a success; a failure "
         "burns for 5d4 more at the start of its next turn.\nRange 27 m.", [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_6)], R_27,
         clear_attr_ex=True)
    make(201744, 710, "Banishment", "Level 4 Abjuration", "Action  -  4th-level spell (a scroll; concentration)\nThe target makes "
         "a Charisma save or vanishes to another plane: no turns, and nothing can reach it, while you hold the spell (ten of "
         "its turns at most).\nRange 18 m.", hit, R_18)
    make(201745, 66, "Greater Invisibility", "Level 4 Illusion", "Action  -  4th-level spell (a scroll; concentration), in a "
         "fight\nYou or another player turn invisible: their attacks have advantage, and attacks on them disadvantage.",
         ally, R_MELEE)
    make(201746, 20594, "Stoneskin", "Level 4 Abjuration", "Action  -  4th-level spell (a scroll; concentration), in a fight\n"
         "You or another player: skin hard as stone - bludgeoning, piercing and slashing damage halved.", ally, R_MELEE)
    make(201747, 47788, "Death Ward", "Level 4 Abjuration", "Action  -  4th-level spell (a scroll), in a fight\nYou or another "
         "player: the first blow that would drop them leaves them standing at 1 hit point instead.", ally, R_MELEE)
    make(201748, 1953, "Dimension Door", "Level 4 Conjuration", "Action  -  4th-level spell (a scroll)\nStep through a door in "
         "space to a spot up to 45 m away. Doesn't use movement or provoke Opportunity Attacks.",
         [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, clear_attr_ex=True)
    make(201749, 30283, "Black Tentacles", "Level 4 Conjuration", "Action  -  4th-level spell (a scroll; concentration)\nWrithing "
         "tentacles fill a 6 m radius: a creature in it, or starting its turn there, makes a Dexterity save or takes 3d6 "
         "Bludgeoning damage and is restrained.\nRange 18 m.", spot(RAD_6), R_18, clear_attr_ex=True)
    make(201750, 8122, "Phantasmal Killer", "Level 4 Illusion", "Action  -  4th-level spell (a scroll; concentration)\nThe target "
         "makes a Wisdom save or sees its deepest fear: terrified (disadvantage on its attacks), and at the start of each of its "
         "turns it saves again - 4d10 Psychic on a failure, free on a success.\nRange 18 m.", hit, R_18)
    make(201751, 2947, "Fire Shield", "Level 4 Evocation", "Action  -  4th-level spell (a scroll), in a fight\nFlames wreathe "
         "you: cold damage against you is halved, and anything that hits you in melee takes 2d8 Fire.", selfd, R_SELF)
    # special arrows (bag items, tools/shops.py): a shot with the bow or crossbow, cloned from Ranged Attack's NPC bow shot
    # (no ammo), each with a stock arrow's missile
    def arrow(new_id, name, desc, icon, visual_src):
        make(new_id, 8995, name, "Action", "Action  -  needs a bow or crossbow\nA ranged attack with your bow or crossbow; "
             "on a hit, " + desc + "\nUsed up when fired.", hit, R_30, icon=icon,
             visual=None if visual_src is None else s.get(visual_src, 131), attr_clear=0x2 | 0x80000)
    arrow(201401, "Arrow of Fire", "+1d6 Fire damage and the target catches fire: 1d4 Fire at the start of each of its turns "
          "until it beats the flames out (DC 10 Dexterity save).", 184, 30952)
    arrow(201402, "Arrow of Ice", "+1d6 Cold damage and the target is slowed: -3 m on its next turn.", 172, 6984)
    arrow(201403, "Arrow of Acid", "+1d6 Acid damage and the target's armour is eaten away: -2 Armour Class for two rounds.",
          636, 9591)
    arrow(201404, "Arrow of Lightning", "+1d6 Lightning damage, and the bolt leaps to the nearest other foe within 3 m "
          "(Dexterity save DC 13: 1d6 Lightning, half on a success).", 165, 3044)
    arrow(201405, "Arrow of Slaying", "+2d8 damage against anything that isn't a humanoid - beasts, undead, elementals, "
          "dragonkin, demons and the like.", 218, None)
    # grenades: anyone throws one at a spot - a 3 m burst, Dexterity save DC 13 whoever throws it
    def grenade(new_id, src, name, desc):
        make(new_id, src, name, "Action", "Action  -  thrown, 18 m\nA 3 m burst: each creature in it makes a Dexterity save "
             "(DC 13): " + desc + "\nUsed up when thrown.", [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_3)], R_18, clear_attr_ex=True)
    grenade(201411, 4068, "Alchemist's Fire", "2d4 Fire damage, half on a success; on a failure it catches fire (1d4 Fire at "
            "the start of each of its turns until it beats the flames out, DC 10 Dexterity).")
    grenade(201412, 39154, "Acid Vial", "2d6 Acid damage, half on a success; on a failure its armour is eaten away (-2 "
            "Armour Class for two rounds).")
    grenade(201413, 4067, "Smokepowder Bomb", "3d6 Fire damage, half on a success.")
    grenade(201414, 17291, "Holy Water", "undead and demons take 2d6 Radiant damage, half on a success. Anything else is "
            "only splashed.")
    grenade(201415, 39965, "Frost Bomb", "2d4 Cold damage, half on a success; on a failure it's knocked prone.")
    make(200011, 5277, "Flee", "Free", "Leave the fight. Only on your turn, with no enemy within 20 m of you. Alone, the "
         "fight ends and they go home; in a party, the others fight on without you.", selfd, R_SELF, icon=s.get(781, 133))
    # an NPC bow shot for its arrow missile; no ranged-slot flag, so no ammo is needed
    # Throw: the main-hand weapon, if it's one made to be thrown (DndSpells.cpp ThrowableWeapon); it flies as a knife
    # (Dagger Throw's visual - a missile model of its own, unlike the stock Throw that draws a thrown-slot weapon)
    make(200012, 8995, "Throw", "Action", "Throw the weapon in your main hand - a dagger, handaxe, spear, light hammer or "
         "javelin:\nd20 + the weapon's ability + proficiency against the target's Armour Class. Range 18 m.\nDisadvantage "
         "with an enemy next to you. It comes back to hand.", hit, R_18, icon=s.get(2764, 133), visual=14261,
         attr_clear=0x2 | 0x80000)
    make(200008, 8995, "Ranged Attack", "Action", "Shoot or throw the weapon in your ranged slot (bow, crossbow, gun or "
         "thrown weapon):\nd20 + Dexterity + proficiency against the target's Armour Class.\nDisadvantage with an enemy "
         "next to you.", hit, R_30, icon=126, attr_clear=0x2 | 0x80000)
    # two-weapon fighting (cloned from the same strike as Attack - Shiv itself carries an energy cost - with Shiv's icon)
    make(200009, 1752, "Off-Hand Attack", "Bonus Action", "Bonus Action  -  after the Attack action, a one-handed weapon in each "
         "hand\nStrike with the off-hand weapon: d20 + ability modifier + proficiency to hit, but no ability modifier on the "
         "damage (unless you have the Two-Weapon Fighting style). Can carry Sneak Attack.", hit, R_MELEE,
         icon=s.get(5938, 133))
    make(200007, 5277, "Short Rest", "Out of combat", "Recover half your maximum hit points. Wizards also use Arcane "
         "Recovery to regain spent spell slots. 2 per long rest.", selfd, R_SELF, icon=1467, visual=0, gcd=0)

    # cantrips
    make(200101, 133, "Fire Bolt", "Cantrip", "Action  -  Evocation cantrip\nHurl a mote of fire: spell attack, "
         "1d10 Fire damage.\nRange 18 m.", hit, R_18)
    make(200102, 116, "Ray of Frost", "Cantrip", "Action  -  Evocation cantrip\nA frigid beam: spell attack, 1d8 Cold "
         "damage and the target loses 3 m of movement on its next turn.\nRange 18 m.", hit, R_18)
    make(200103, 8042, "Shocking Grasp", "Cantrip", "Action  -  Evocation cantrip\nLightning from your hand: melee "
         "spell attack, 1d8 Lightning damage, and the target can't take reactions until its next turn.", hit, R_MELEE)

    # level 1
    make(200111, 44425, "Magic Missile", "Level 1 Evocation", "Action  -  1st-level spell slot\nThree glowing darts "
         "that always hit, each dealing 1d4+1 Force damage. In a fight they fly one at a time: cast it again (free) "
         "to send the next at the same target or another; End Turn, or any other action, sends any left at the last "
         "one's.\nRange 18 m.",
         hit, R_18)
    make(200112, 31661, "Burning Hands", "Level 1 Evocation", "Action  -  1st-level spell slot\nA 5 m cone of flame: "
         "each creature makes a Dexterity save, taking 3d6 Fire damage, half on a success.",
         spot(RAD_1), R_FAR, clear_attr_ex=True)
    make(200113, 11366, "Chromatic Orb: Fire", "Level 1 Evocation", "Action  -  1st-level spell slot\nSpell attack, "
         "3d8 Fire damage.\nRange 18 m.", hit, R_18)
    make(200114, 44614, "Chromatic Orb: Cold", "Level 1 Evocation", "Action  -  1st-level spell slot\nSpell attack, "
         "3d8 Cold damage.\nRange 18 m.", hit, R_18)
    make(200115, 403, "Chromatic Orb: Lightning", "Level 1 Evocation", "Action  -  1st-level spell slot\nSpell attack, "
         "3d8 Lightning damage.\nRange 18 m.", hit, R_18)
    make(200116, 30455, "Ice Knife", "Level 1 Conjuration", "Action  -  1st-level spell slot\nA shard of ice: spell "
         "attack, 1d10 Piercing damage. Hit or miss, it explodes: everything within 3 m of it makes a Dexterity save or "
         "takes 2d6 Cold damage.\nRange 18 m.", hit, R_18)
    make(200117, 6117, "Mage Armor", "Level 1 Abjuration", "Action  -  1st-level spell slot\nYour base Armour Class "
         "becomes 13 + Dexterity modifier until your next long rest.", [E(APPLY_AURA, T_CASTER, aura=AURA_DUMMY)],
         R_SELF, duration=DUR_INFINITE, tooltip="Base Armour Class 13 + Dexterity modifier.")
    make(200118, 1463, "False Life", "Level 1 Necromancy", "Action  -  1st-level spell slot\nGain 1d4+4 temporary hit "
         "points until your next long rest.", [E(APPLY_AURA, T_CASTER, aura=AURA_DUMMY)], R_SELF,
         duration=DUR_INFINITE, tooltip="Temporary hit points absorb damage first.")
    make(200119, 13810, "Grease", "Level 1 Conjuration", "Action  -  1st-level spell slot\nCover a 3.6 m radius in "
         "grease for 1 minute: difficult terrain, and creatures there make a Dexterity save or fall Prone.\nRange 18 m.",
         [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_3_6), E(PERSISTENT_AREA_AURA, T_DYNOBJ_ENEMY, radius=RAD_3_6, aura=AURA_DUMMY)],
         R_18, duration=DUR_1MIN, clear_attr_ex=True, tooltip="Greased: difficult terrain.")
    make(200120, 130, "Enhanced Leap", "Level 1 Transmutation", "Action  -  1st-level spell slot\nTouch a creature: its "
         "jump distance is tripled for 1 minute.", [E(APPLY_AURA, s.get(130, 86), aura=AURA_ADD_FLAT_MODIFIER,
         misc=SPELLMOD_RANGE, bp=8, mask=FLAG_JUMP)], R_MELEE, duration=DUR_1MIN, tooltip="Jump distance tripled.")

    # level 2 (wizard level 3+)
    make(200121, 11366, "Scorching Ray", "Level 2 Evocation", "Action  -  2nd-level spell slot\nThree rays of fire, each a "
         "spell attack dealing 2d6 Fire damage. In a fight they fly one at a time: cast it again (free) to send the next "
         "at the same target or another; End Turn, or any other action, sends any left at the last one's.\nRange 18 m.",
         hit, R_18)
    make(200122, 1953, "Misty Step", "Level 2 Conjuration", "Bonus Action  -  2nd-level spell slot\nTeleport to a spot you "
         "can see up to 18 m away. Doesn't use movement or provoke Opportunity Attacks.",
         [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_18, clear_attr_ex=True)
    make(200123, 6343, "Shatter", "Level 2 Evocation", "Action  -  2nd-level spell slot\nA ringing blast in a 3 m radius: each "
         "creature makes a Constitution save, taking 3d8 Thunder damage, half on a success.\nRange 18 m.",
         [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_3)], R_18, clear_attr_ex=True)
    make(200124, 9484, "Hold Person", "Level 2 Enchantment", "Action  -  2nd-level spell slot\nA humanoid makes a Wisdom save "
         "or is paralysed: it loses its turns until it saves (once a turn). Attacks against it have advantage, and melee "
         "hits from close by are critical.\nRange 18 m.", hit, R_18)

    # level 3 (wizard level 5+)
    make(200131, 2120, "Fireball", "Level 3 Evocation", "Action  -  3rd-level spell slot\nA bead of fire bursts in a 6 m "
         "radius: each creature makes a Dexterity save, taking 8d6 Fire damage, half on a success.\nRange 18 m.",
         [E(DUMMY, T_DEST_AREA_ENEMY, radius=RAD_6)], R_18, clear_attr_ex=True)
    make(200132, 403, "Lightning Bolt", "Level 3 Evocation", "Action  -  3rd-level spell slot\nA 30 m line of lightning "
         "toward the spot you pick: each creature in it makes a Dexterity save, taking 8d6 Lightning damage, half on a "
         "success.", spot(RAD_1), R_30, clear_attr_ex=True)
    # looks only (no script, so they resolve nothing): Magic Missile's second and third darts and Scorching Ray's second
    # and third bolts, which the server sends after the spell's own (DndSpells.cpp Volley); build_visuals sets their look
    make(VIS_DART, 7268, "Magic Missile", "", "", hit, R_30, gcd=0)
    make(VIS_RAY, 3110, "Scorching Ray", "", "", hit, R_30, gcd=0)
    make(VIS_EB_BEAM, 403, "Eldritch Blast", "", "", hit, R_FAR, gcd=0)
    make(VIS_FIREBALL_CORE, 2120, "Fireball", "", "", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, gcd=0)
    make(VIS_SKY_BOLT, 403, "Call Lightning", "", "", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, gcd=0)
    make(VIS_BOLT_BEAM, 403, "Lightning Bolt", "", "", [E(DUMMY, T_ANY)], R_FAR, gcd=0)
    make(VIS_BOLT_HIT, 403, "Lightning Bolt", "", "", hit, R_FAR, gcd=0)
    make(VIS_TIDAL_CREST, 50516, "Tidal Wave", "", "", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, gcd=0)
    make(VIS_GUARDIAN_SMITE, 403, "Spirit Guardians", "", "", hit, R_FAR, gcd=0)
    for sid in GORE_ALL:
        make(sid, 403, "Gore", "", "", [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, gcd=0)
    gore_looks.make_spells(s, make, E, [E(DUMMY, T_DEST_DEST, radius=RAD_1)], R_FAR, R_SELF,
                           [E(APPLY_AURA, T_CASTER, aura=AURA_DUMMY)], DUR_1MIN)   # deaths by damage type

    # fighter
    make(200201, 2687, "Second Wind", "Bonus Action", "Bonus Action  -  once per short rest\nDraw on a reserve of "
         "stamina: regain 1d10 + your fighter level in hit points.", selfd, R_SELF)
    make(200202, 1719, "Action Surge", "Free", "Free  -  once per short rest, in combat\nPush past your limits: after "
         "using your Action, take one more Action this turn.", selfd, R_SELF, gcd=0)
    make(200203, 1715, "Trip Attack", "Maneuver", "Action  -  1 superiority die\nA weapon attack. On a hit, add a d8 to "
         "the damage and the target makes a Strength save or is knocked Prone.", hit, R_MELEE)
    make(200204, 7384, "Pushing Attack", "Maneuver", "Action  -  1 superiority die\nA weapon attack. On a hit, add a d8 "
         "to the damage and the target makes a Strength save or is driven 4.5 m away.", hit, R_MELEE)
    make(200205, 694, "Menacing Attack", "Maneuver", "Action  -  1 superiority die\nA weapon attack. On a hit, add a d8 "
         "to the damage and the target makes a Wisdom save or is Frightened: disadvantage on its attacks until your "
         "next turn.", hit, R_MELEE)

    # barbarian, rogue, monk, sorcerer (DndSpells.cpp / DndClasses.cpp resolve them)
    dest = [E(DUMMY, T_DEST_DEST, radius=RAD_1)]
    aura = [E(APPLY_AURA, T_CASTER, aura=AURA_DUMMY)]
    make(200401, 5277, "Rage", "Bonus Action", "Bonus Action  -  limited uses, back on a long rest\nUntil the fight ends: +2 "
         "damage on Strength melee attacks, resistance to bludgeoning, piercing and slashing damage, advantage on Strength "
         "checks and saves.", selfd, R_SELF, icon=86)
    make(200402, 5277, "Reckless Attack", "Free", "Free  -  in combat\nYour melee attacks this turn have advantage - and so do "
         "attacks against you until your next turn.", selfd, R_SELF, icon=138, gcd=0)
    make(200403, 1752, "Frenzied Strike", "Bonus Action", "Bonus Action  -  Berserker, while raging\nA melee weapon attack.",
         hit, R_MELEE, icon=2006)
    make(200409, 6117, "Raging", "Rage", "Raging.", aura, R_SELF, icon=86, duration=DUR_INFINITE,
         tooltip="+2 melee damage; resistant to weapon damage; advantage on Strength.", gcd=0)
    make(200501, 5277, "Hide", "Action", "Action (Bonus Action with Cunning Action)\nIn combat: Stealth against the enemies' "
         "passive Perception. Hidden: your next attack has advantage and attacks against you have disadvantage. Not with an "
         "enemy next to you.\nOut of combat: sneak. Each enemy that comes close rolls Perception against your Stealth; strike "
         "first and you strike with advantage, and whoever never noticed you is Surprised. Cast again to stop.", selfd, R_SELF,
         icon=250)
    make(200502, 5277, "Cunning Action: Dash", "Bonus Action", "Bonus Action  -  rogue\nDouble your movement this turn.", selfd,
         R_SELF, icon=516)
    make(200503, 5277, "Cunning Action: Disengage", "Bonus Action", "Bonus Action  -  rogue\nMoving this turn doesn't provoke "
         "Opportunity Attacks.", selfd, R_SELF, icon=539)
    make(200509, 6117, "Hidden", "Stealth", "Hidden.", aura, R_SELF, icon=252, duration=DUR_INFINITE,
         tooltip="Your next attack has advantage; attacks against you have disadvantage.", gcd=0)
    # sneaking out of combat: a real stealth aura (amount 0) for WoW's translucent look; the D&D rolls do the rest
    make(200510, 6117, "Sneaking", "Stealth", "Sneaking.", [E(APPLY_AURA, T_CASTER, aura=AURA_MOD_STEALTH)], R_SELF, icon=250,
         duration=DUR_INFINITE, tooltip="Enemies who come close roll Perception against your Stealth. Strike first: advantage, "
         "and whoever never noticed you is Surprised.", gcd=0)
    make(200601, 1752, "Martial Arts: Unarmed Strike", "Bonus Action", "Bonus Action  -  after the Attack action with your fists "
         "or a monk weapon\nAn unarmed strike: the Martial Arts die + the better of STR and DEX.", hit, R_MELEE, icon=756)
    make(200602, 1752, "Flurry of Blows", "Bonus Action", "Bonus Action  -  1 ki, after the Attack action\nTwo unarmed strikes. "
         "Open Hand: each hit can knock them prone (DEX save).", hit, R_MELEE, icon=1477)
    make(200603, 5277, "Patient Defense", "Bonus Action", "Bonus Action  -  1 ki\nAttacks against you have disadvantage until "
         "your next turn.", selfd, R_SELF, icon=291)
    make(200604, 5277, "Step of the Wind", "Bonus Action", "Bonus Action  -  1 ki\nDash, and your jumps go twice as far this "
         "turn.", selfd, R_SELF, icon=959)
    make(200605, 1752, "Stunning Strike", "Action", "Action  -  1 ki, spent on a hit\nA melee attack. On a hit the target makes a "
         "Constitution save or is Stunned: it loses its next turn, and attacks against it have advantage.", hit, R_MELEE,
         icon=499)
    make(200606, 5277, "Wholeness of Body", "Action", "Action  -  once per long rest\nHeal 3 x your monk level.", selfd, R_SELF,
         icon=79)
    make(200607, 5277, "Cloak of Shadows", "Bonus Action", "Bonus Action  -  2 ki\nWrap yourself in shadow: hidden (your next "
         "attack has advantage, attacks against you disadvantage).", selfd, R_SELF, icon=1933)
    make(200608, 1953, "Shadow Step", "Bonus Action", "Bonus Action\nStep from shadow to shadow, up to 18 m: your next attack "
         "has advantage.", dest, R_18, icon=2363, clear_attr_ex=True)
    make(200609, 6117, "Patient Defense", "Ki", "Patient Defense.", aura, R_SELF, icon=291, duration=DUR_INFINITE,
         tooltip="Attacks against you have disadvantage until your next turn.", gcd=0)
    for sid, name, icon, cost, tip in (
            (200701, "Quickened Spell", 1499, 2, "Your next spell that takes an Action takes a Bonus Action instead."),
            (200702, "Twinned Spell", 229, 1, "Your next single-target spell strikes a second foe too."),
            (200703, "Heightened Spell", 51, 3, "The first save against your next spell is at disadvantage."),
            (200704, "Empowered Spell", 2128, 1, "Your next spell's damage dice: 1s and 2s are rolled again.")):
        make(sid, 5277, name, "Metamagic", f"Free  -  {cost} sorcery points\n{tip} Cast it again to call it off.", selfd,
             R_SELF, icon=icon, gcd=0)
    make(200705, 5277, "Font of Magic: Create Slot", "Bonus Action", "Bonus Action\nSorcery points into a spent spell slot: "
         "level 1 for 2, level 2 for 3, level 3 for 5.", selfd, R_SELF, icon=2120)
    make(200706, 5277, "Font of Magic: Gather Points", "Bonus Action", "Bonus Action\nYour lowest unspent spell slot becomes "
         "sorcery points (its level).", selfd, R_SELF, icon=546)
    make(200707, 5277, "Tides of Chaos", "Free", "Free  -  once per long rest (a Wild Magic Surge brings it back)\nYour next "
         "attack roll has advantage.", selfd, R_SELF, icon=122, gcd=0)
    make(200708, 5277, "Bend Luck", "Free", "Free  -  2 sorcery points\nThe next save against your spell takes -1d4.", selfd,
         R_SELF, icon=306, gcd=0)

    # warlock (DndSpells.cpp): Pact Magic spells go off at the pact level (1, 2 at warlock 3, 3 at 5)
    make(200801, 686, "Eldritch Blast", "Cantrip", "Action  -  warlock cantrip\nA crackling beam: spell attack, 1d10 Force "
         "damage. Two beams from level 5, each its own attack - in a fight one a cast: cast it again (free) at the "
         "same target or another.\nAgonizing Blast: + Charisma to each beam. Searing Blast: "
         "+2 to each beam.\nRange 27 m.", hit, R_27)
    make(200802, 980, "Hex", "Level 1 Enchantment", "Bonus Action  -  Pact Magic slot\nCurse a creature: your attacks deal "
         "+1d6 Necrotic to it for the rest of the fight. If it dies, cast Hex again to move it - no slot.\nRange 18 m.",
         hit, R_18)
    make(200803, 168, "Armor of Agathys", "Level 1 Abjuration", "Action  -  Pact Magic slot\nSpectral frost: 5 temporary hit "
         "points per slot level, and while they last a creature that hits you in melee takes that much Cold damage.",
         selfd, R_SELF)
    make(200804, 348, "Hellish Rebuke", "Level 1 Evocation", "Free  -  in combat; a Pact Magic slot when it fires\nReady it: "
         "the next creature to damage you makes a Dexterity save against 2d10 Fire (+1d10 per slot level above 1st), half "
         "on a success. Uses your reaction.", selfd, R_SELF, gcd=0)
    make(200805, 5484, "Arms of Hadar", "Level 1 Conjuration", "Action  -  Pact Magic slot\nDark tendrils lash everything "
         "within 3 m: a Strength save against 2d6 Necrotic (+1d6 per slot level above 1st), half on a success; on a failure "
         "no reactions until its turn.", selfd, R_SELF)
    make(200806, 8092, "Dissonant Whispers", "Level 1 Enchantment", "Action  -  Pact Magic slot (Great Old One)\nA "
         "discordant melody: a Wisdom save against 3d6 Psychic (+1d6 per slot level above 1st), half on a success; on a "
         "failure it is Frightened until your next turn.\nRange 18 m.", hit, R_18)
    make(200807, 770, "Faerie Fire", "Level 1 Evocation", "Action  -  Pact Magic slot (Archfey)\nA Dexterity save, or the "
         "creature is outlined in light: attacks against it have advantage for the rest of the fight.\nRange 18 m.", hit,
         R_18)
    make(200808, 34914, "Vampiric Touch", "Level 3 Necromancy", "Action  -  Pact Magic slot (3rd)\nA melee spell attack: "
         "3d6 Necrotic, and you heal half the damage dealt.", hit, R_MELEE)
    make(200809, 8122, "Fey Presence", "Archfey", "Action  -  once per short rest\nEvery creature within 3 m makes a "
         "Wisdom save or is Frightened until your next turn.", selfd, R_SELF)
    make(200810, 6229, "Dark One's Own Luck", "Fiend", "Free  -  in combat, once per short rest\nYour next saving throw "
         "gets +1d10.", selfd, R_SELF, gcd=0)
    make(200811, 980, "Hexed", "Hex", "Hexed.", aura, R_SELF, duration=DUR_INFINITE,
         tooltip="A warlock's attacks deal +1d6 Necrotic to it.", gcd=0)
    make(200812, 348, "Hellish Rebuke", "Readied", "Hellish Rebuke readied.", aura, R_SELF, duration=DUR_INFINITE,
         tooltip="The next creature to damage you burns.", gcd=0)
    make(200813, 168, "Armor of Agathys", "Warding", "Armor of Agathys.", aura, R_SELF, duration=DUR_INFINITE,
         tooltip="Melee attackers take Cold damage while its temporary hit points last.", gcd=0)

    # weather (DndWeather.cpp): the buff players wear while it falls on them outdoors; the tooltip is the rules
    for sid, name, icon, tip in (
            (200301, "Fog", 331, "Ranged attacks at targets more than 9 m away have disadvantage. Passive Perception -5."),
            (200302, "Flurries", 193, "Ranged attacks -1. Cold damage +1, fire damage -1."),
            (200303, "Snowfall", 119, "Movement -1.5 m (not dwarves). Ranged attacks -2. Cold damage +2, fire damage -2."),
            (200304, "Blizzard", 285, "Movement -3 m (not dwarves). Ranged attacks past 9 m: disadvantage. Cold damage +3, "
                                      "fire -3. Each round: CON save DC 10 or 1d4 cold."),
            (200305, "Damp", 2011, "Drizzle. Lightning and cold damage +2, fire damage -2."),
            (200306, "Drenched", 100, "Downpour. Vulnerable to lightning and cold, resistant to fire. Movement -1.5 m, "
                                      "ranged attacks -2."),
            (200307, "Thunderstorm", 141, "Drenched - and each round, lightning may strike someone in a fight "
                                          "(DEX save DC 13, 2d8 lightning)."),
            (200308, "Gale", 220, "Ranged attacks have disadvantage. Jumps go 50% further.")):
        make(sid, 6117, name, "Weather", tip, [E(APPLY_AURA, T_CASTER, aura=AURA_DUMMY)], R_SELF, icon=icon,
             duration=DUR_INFINITE, tooltip=tip, gcd=0)

    # creature
    # enemy missiles (CreatureMissile in DndSpells.cpp). Throws and shots take a visual that carries its own missile
    # model: stock Throw Rock / Shoot draw the caster's equipped thrown weapon or ammo, and our creatures have none
    # (nothing flew). Rock 58283, spear 54617, hand axe 16075, arrow 61355, bullet 61353; "ranged" (attr0 0x2) cleared
    make(200901, 4164, "Thrown Rock", "", "Ranged weapon attack.", hit, R_30, gcd=0, visual=12554)
    # the bolts keep their source spell's own missile visual
    make(200902, 403, "Spark Bolt", "", "Ranged spell attack: Lightning.", hit, R_30, gcd=0)
    make(200903, 116, "Frost Bolt", "", "Ranged spell attack: Cold.", hit, R_30, gcd=0)
    make(200904, 133, "Fire Bolt", "", "Ranged spell attack: Fire.", hit, R_30, gcd=0)
    make(200905, 6660, "Shoot", "", "Ranged weapon attack.", hit, R_30, gcd=0, visual=12932, attr_clear=0x2)
    make(200906, 4164, "Thrown Spear", "", "Ranged weapon attack.", hit, R_30, gcd=0, visual=11993)
    make(200907, 4164, "Thrown Axe", "", "Ranged weapon attack.", hit, R_30, gcd=0, visual=3962)
    make(200908, 6660, "Shoot", "", "Ranged weapon attack.", hit, R_30, gcd=0, visual=12931, attr_clear=0x2)

    # fallen in a fight, with someone else about: no releasing the spirit (SPELL_AURA_PREVENT_RESURRECTION greys the
    # button and stops the six-minute timer) until a friend raises you at Brother Marrow. Kept through death
    # (SPELL_ATTR3_DEATH_PERSISTENT), and it can't be cancelled (SPELL_ATTR0_CANT_CANCEL). DndCombat.cpp Perish
    tip = "Dead. A friend can raise you at Brother Marrow."
    make(200950, 6117, "Fallen", "", tip, [E(APPLY_AURA, T_CASTER, aura=314)], R_SELF, duration=DUR_INFINITE, tooltip=tip, gcd=0)
    # Spirit of the Wind (Razorman Christmas: Mangletooth's thanks for freeing him; tools/endgame.py SPIRIT_OF_THE_WIND):
    # an ordinary WoW spell, not a D&D action - Sprint's run (+70%) for 10 seconds, ready again 10 seconds later; its
    # script (DndEndgame.cpp spell_dnd_spirit_of_the_wind) keeps it out of fights. The stock Spirit of the Wind's icon.
    import endgame
    sotw = endgame.SPIRIT_OF_THE_WIND
    tip = "Running 70% faster."
    make(sotw, 2983, "Spirit of the Wind", "", "Agamaggan's wind at your back: run 70% faster for 10 sec.\n"
         "Not in a fight.", [E(APPLY_AURA, T_CASTER, aura=31, bp=70)], R_SELF, icon=174, duration=DUR_10S,
         tooltip=tip, gcd=0)
    s.set(sotw, 29, 10000)                   # RecoveryTime: 10 seconds
    s.set(200950, 4, s.get(200950, 4) | 0x80000000)
    s.set(200950, 7, s.get(200950, 7) | 0x100000)

    # healing potions heal D&D amounts (WoW rolls base + 1..die): Minor 2d4+2 (4-10), Lesser 4d4+4 (8-20), Greater
    # (the Potion of Superior Healing, an endgame reward) 8d4+8 (16-40)
    for spell_id, base, die in ((439, 3, 7), (440, 7, 13), (2024, 15, 25)):
        s.set(spell_id, 80, base, "i")       # EffectBasePoints[0]
        s.set(spell_id, 74, die)             # EffectDieSides[0]
        s.set(spell_id, 77, 0.0)             # EffectRealPointsPerLevel[0]

    # status auras (DndCombat.cpp SyncVisuals): a condition or a lasting effect shown on whoever has it - the stock spell's
    # look on the unit, and a buff / debuff with our name, icon and tooltip. No effect of their own (a dummy aura).
    for new_id, src, name, tip in STATUS_AURAS:
        make(new_id, src, name, "", name + ".", aura, R_SELF, duration=DUR_INFINITE, tooltip=tip, gcd=0)
    # the hover preview's marker over whoever an area spell would catch (Hunter's Mark's arrow)
    make(201550, 1130, "In the Area", "", "In the area.", aura, R_SELF, duration=DUR_INFINITE,
         tooltip="Your highlighted spell would catch this one.", gcd=0)
    # lasting areas on the ground (a dynamic object of this spell, for as long as the area lasts)
    for new_id, src, name in GROUND_VISUALS:
        make(new_id, src, name, "", name + ".", aura, R_SELF, gcd=0)
    # each elixir's buff, while it lasts (DndEndgame.cpp): the stock elixir's icon and look, the D&D effect as its tooltip
    import endgame
    for i, spell in enumerate(sorted(sp for sp, *_ in endgame.ELIXIRS.values())):
        name, desc = next((n, d) for sp, n, d, *_ in endgame.ELIXIRS.values() if sp == spell)
        make(ELIXIR_AURA_BASE + i, spell, name, "", name + ".", aura, R_SELF, duration=DUR_INFINITE,
             tooltip=desc.replace("Drink: ", ""), gcd=0)
    apply_icons(s)
    return s


# ---------------------------------------------------------------------------- icons: every spell its own
# Each D&D spell, condition and weather shows its own art. A spell's own effect looks like it on purpose (AURA_OF: a
# condition it lays, a buff, a readied state, its area on the ground - you know it on sight); a creature's copy of a
# player spell (200900-200999) is the same spell. Everything else may never share an icon (asserted in apply_icons).
# ICONS: spell -> icon texture names (Interface\Icons\..., SpellIcon.dbc), the first that exists and isn't taken.
ICONS = {
    # fire
    201101: ("Spell_Fire_Flare",),                         # Produce Flame
    200131: ("Spell_Fire_Fireball02",),                    # Fireball
    200113: ("Spell_Fire_Fireball",),                      # Chromatic Orb: Fire
    200121: ("Spell_Fire_FireBolt02", "Spell_Fire_Volcano"),   # Scorching Ray
    201401: ("Ability_SearingArrow",),                     # Arrow of Fire
    201709: ("Spell_Fire_Fire",),                          # Create Bonfire
    201727: ("INV_Elemental_Mote_Fire01", "Spell_Fire_MasterOfElements"),   # Flaming Sphere
    201411: ("INV_Ammo_FireTar",),                         # Alchemist's Fire
    201413: ("INV_Misc_Bomb_02",),                         # Smokepowder Bomb
    201415: ("INV_Misc_Bomb_04",),                         # Frost Bomb
    201412: ("INV_Potion_12", "Ability_Creature_Poison_02"),   # Acid Vial
    201414: ("INV_Potion_01", "Spell_Holy_HolyProtection"),    # Holy Water
    200804: ("Spell_Fire_FelImmolation", "Spell_Fire_SoulBurn"),   # Hellish Rebuke (Burning keeps Immolation)
    # lightning, thunder, earth
    201105: ("Spell_Lightning_LightningBolt01",),          # Call Lightning
    201212: ("Spell_Nature_LightningOverload",),           # Witch Bolt
    200115: ("Spell_Nature_LightningShield",),             # Chromatic Orb: Lightning
    201343: ("Spell_Nature_UnrelentingStorm",),            # Channel Divinity: Destructive Wrath
    200103: ("Spell_Nature_LightningBolt",),               # Shocking Grasp
    201714: ("Spell_Nature_Earthquake",),                  # Earth Tremor
    201734: ("Spell_Shaman_ThunderStorm",),                # Thunder Step
    201705: ("Ability_ThunderClap",),                      # Thunderclap
    201721: ("Spell_Holy_Vindication", "Spell_Holy_SealOfFury"),   # Spiritual Weapon
    200123: ("Ability_Warrior_ShatteringThrow", "Spell_Frost_IceShock"),   # Shatter
    # frost
    201702: ("Spell_Frost_Frostbolt", "Spell_Frost_ChillingBolt"),   # Frostbite
    200119: ("Ability_Rogue_Trip",),                       # Grease
    200304: ("Spell_Frost_ArcticWinds",),                  # Blizzard (weather; Ice Storm keeps the ice storm)
    201233: ("Spell_Shadow_PlagueCloud",),                 # Hunger of Hadar
    201234: ("Spell_Frost_FreezingBreath",),               # Sleet Storm
    201726: ("INV_Ammo_Snowball",),                        # Snowball Swarm
    200301: ("Spell_Frost_Glacier", "Spell_Frost_SummonWaterElemental"),   # Fog (weather)
    # holy and healing
    201002: ("INV_Misc_Drum_02", "INV_Misc_Drum_01", "Spell_Holy_SealOfFury"),   # Bardic Inspiration
    201214: ("Ability_Warrior_BattleShout",),              # Heroism
    201321: ("Spell_Holy_PrayerOfFortitude",),             # Aid
    201332: ("Spell_Holy_Heal02",),                        # Mass Healing Word
    200010: ("Spell_Holy_HealingAura",),                   # Help
    200703: ("Spell_Arcane_FocusedPower",),                # Heightened Spell
    # shadow, mind, poison
    201203: ("Spell_Nature_CorrosiveBreath", "Ability_Creature_Poison_02"),   # Poison Spray
    201211: ("Spell_Shadow_CreepingPlague",),              # Ray of Sickness
    201507: ("Ability_Creature_Poison_03",),               # Poisoned
    201001: ("Spell_Shadow_SoothingKiss", "Ability_Warrior_Challange"),   # Vicious Mockery
    201703: ("Spell_Shadow_MindShear",),                   # Mind Sliver
    200806: ("Spell_Shadow_MindTwisting",),                # Dissonant Whispers
    201006: ("Spell_Arcane_MindMastery",),                 # Hypnotic Pattern
    201201: ("Spell_Shadow_ChillTouch", "Spell_Frost_ChillingBolt"),   # Chill Touch
    201302: ("INV_Misc_Bell_01",),                         # Toll the Dead
    201742: ("Spell_Shadow_BlackPlague",),                 # Blight
    201750: ("Spell_Shadow_MindBomb",),                    # Phantasmal Killer
    200809: ("Spell_Shadow_Charm",),                       # Fey Presence
    201718: ("Spell_Arcane_PrismaticCloak",),              # Color Spray
    # acid
    201743: ("Spell_Nature_AcidBreath", "Ability_Creature_Poison_05"),   # Vitriolic Sphere
    201403: ("Ability_PoisonArrow",),                      # Arrow of Acid
    # movement and the common actions
    201748: ("Spell_Arcane_PortalDalaran", "Spell_Arcane_Arcane04"),   # Dimension Door
    200701: ("INV_Misc_PocketWatch_02", "Spell_Arcane_Arcane01"),     # Quickened Spell
    200011: ("Ability_Rogue_QuickRecovery",),              # Flee
    200502: ("Ability_Rogue_FleetFooted",),                # Cunning Action: Dash
    200503: ("Ability_Rogue_Distract",),                   # Cunning Action: Disengage
    200950: ("Ability_Rogue_FeignDeath",),                 # Fallen
    # warriors, barbarians, monks
    200201: ("Ability_Warrior_SecondWind",),               # Second Wind
    200402: ("Ability_Warrior_UnrelentingAssault",),       # Reckless Attack
    200204: ("Ability_Warrior_BullRush", "Ability_Warrior_Charge"),   # Pushing Attack
    200205: ("Ability_Warrior_WarCry",),                   # Menacing Attack
    200124: ("Spell_Holy_SealOfMight",),                   # Hold Person (Held follows it)
    201715: ("Spell_Nature_EarthShock", "INV_Stone_15"),   # Catapult (a hurled stone)
    # druids
    201701: ("Spell_Nature_Thorns",),                      # Thorn Whip
    201112: ("Ability_Mount_WhiteDireWolf", "Ability_Hunter_Pet_Wolf"),   # Wild Shape: Dire Wolf
    201114: ("Spell_Nature_Polymorph", "Ability_Druid_CatFormOverlay", "Spell_Nature_WispHeal"),   # Revert
}
# a spell's own effect: aura -> the spell it belongs to (it takes that spell's icon)
AURA_OF = {
    VIS_DART: 200111, VIS_RAY: 200121, VIS_FIREBALL_CORE: 200131, VIS_SKY_BOLT: 201105, VIS_BOLT_BEAM: 200132, VIS_BOLT_HIT: 200132, VIS_TIDAL_CREST: 201735, VIS_GUARDIAN_SMITE: 201331, VIS_EB_BEAM: 200801, **gore_looks.aura_of(), **{g: 200132 for g in GORE_ALL},                                               # the extra darts and bolts
    200409: 200401, 200811: 200802, 200812: 200804, 200813: 200803, 200609: 200603,   # Raging, Hexed, Readied...
    200509: 200501, 200510: 200501,                                                  # Hidden, Sneaking: Hide
    201501: 201213, 201502: 200124, 201503: 201222, 201504: 201006, 201505: 201231,  # Asleep, Held, Restrained...
    201506: 201341, 201508: 201411, 201509: 200807, 201510: 201311, 201511: 201314,  # Turned, Burning, Outlined...
    201512: 201106, 201513: 201223, 201514: 201331, 201516: 201214, 201518: 201723,
    201519: 201713, 201520: 201731, 201521: 201732, 201522: 201717, 201523: 201724,
    201524: 201728, 201525: 201712, 201526: 201708, 201527: 201744, 201528: 201745,
    201529: 201746, 201530: 201747, 201531: 201751, 201532: 201111,                  # ... Wild Shape: the bear
    201601: 201221, 201602: 201104, 201603: 201232, 201604: 201233, 201605: 201234,  # areas on the ground
    201606: 201709, 201607: 201727, 201608: 201749,
}


def apply_icons(s):
    icons = Dbc("SpellIcon")
    by_name = {}
    for rid in icons.order:
        by_name.setdefault(icons.string(icons.get(rid, 1)).split("\\")[-1].lower(), rid)
    ours = [rid for rid in s.order if 200000 <= rid < 210000]
    taken = {s.get(rid, 133) for rid in ours if rid not in ICONS and rid not in AURA_OF}
    for spell, names in ICONS.items():
        pick = next((by_name[n.lower()] for n in names if n.lower() in by_name and by_name[n.lower()] not in taken), None)
        assert pick, f"spell {spell}: none of {names} exists and is free"
        s.set(spell, 133, pick)
        taken.add(pick)
    for aura, spell in AURA_OF.items():
        s.set(aura, 133, s.get(spell, 133))
    # every spell its own icon (a creature's copy of a spell and a spell's own effects excepted)
    seen = {}
    for rid in ours:
        if 200900 <= rid < 201000 or rid in AURA_OF:
            continue
        icon = s.get(rid, 133)
        assert icon not in seen, (f"spells {seen.get(icon)} and {rid} share icon {icon} - give one its own (ICONS in "
                                  f"tools/make_patch.py)")
        seen[icon] = rid


# status auras: (id, stock spell for the look and icon, name, tooltip) - keep the ids in step with Dnd.h (SPELL_STATUS_*)
STATUS_AURAS = [
    (201501, 700, "Asleep", "Asleep until hurt. Attacks against it have advantage."),
    (201502, 853, "Held", "Paralysed by Hold Person: it can't act. Attacks against it have advantage; a hit from close by is a critical."),
    (201503, 745, "Restrained", "Speed 0. Attacks against it have advantage; its own attacks have disadvantage."),
    (201504, 6358, "Entranced", "Does nothing until it's hurt."),
    (201505, 5782, "Frightened", "Disadvantage on its attacks."),
    (201506, 10326, "Turned", "Cowers from the holy symbol: does nothing until it's hurt."),
    (201507, 2818, "Poisoned", "Disadvantage on attack rolls and ability checks."),
    (201508, 348, "Burning", "1d4 Fire at the start of each turn until it's put out."),
    (201509, 770, "Outlined", "Faerie Fire: attacks against it have advantage."),
    (201510, 588, "Blessed", "+1d4 on attack rolls and saving throws."),
    (201511, 17, "Shield of Faith", "+2 Armour Class."),
    (201512, 22812, "Barkskin", "Armour Class at least 16."),
    (201513, 31224, "Blur", "Attacks against you have disadvantage."),
    (201514, 47788, "Spirit Guardians", "Spirits guard you while you concentrate: a foe that starts its turn within 4.5 m, or comes in, saves against 3d8 Radiant."),
    (201515, 12536, "Concentrating", "You're holding a concentration spell. Damage calls for a Constitution save to keep it."),
    (201516, 2825, "Heroism", "Temporary hit points at the start of each turn."),
    (201517, 20170, "Stunned", "It loses its turn. Attacks against it have advantage."),
    (201518, 2094, "Blinded", "Its attacks have disadvantage; attacks against it have advantage."),
    (201519, 702, "Baned", "-1d4 on attack rolls and saving throws."),
    (201520, 2825, "Hasted", "+2 Armour Class, double speed, advantage on Dexterity saves, one more swing in the Attack action."),
    (201521, 31589, "Slowed", "-2 Armour Class, half speed, no reactions, -2 on Dexterity saves."),
    (201522, 6346, "Sanctuary", "A foe must make a Wisdom save to attack it. Ends if it attacks or turns a spell on a foe."),
    (201523, 55342, "Mirror Image", "Illusory doubles: an attack may strike one of them instead."),
    (201524, 1714, "Enfeebled", "Its weapons deal half damage."),
    (201525, 20066, "Laughing", "Helpless with laughter: prone, and its turns are lost until it saves."),
    (201526, 871, "Blade Ward", "Bludgeoning, piercing and slashing damage halved."),
    (201527, 710, "Banished", "Elsewhere: no turns, and nothing can reach it."),
    (201528, 66, "Invisible", "Its attacks have advantage; attacks against it have disadvantage."),
    (201529, 20594, "Stoneskin", "Bludgeoning, piercing and slashing damage halved."),
    (201530, 47788, "Death Ward", "The first blow that would drop it leaves it at 1 hit point."),
    (201531, 2947, "Fire Shield", "Cold damage halved; a melee attacker takes 2d8 Fire."),
    (201532, 1126, "Wild Shape", "A beast: its hit points - the count on this icon - take blows before your own. At 0 you're "
     "yourself again, and the rest of the blow is yours."),
]
# lasting areas on the ground: (id, stock spell for the look, name) - Dnd.h SPELL_GROUND_*
GROUND_VISUALS = [
    (201601, 1510, "Cloud of Daggers"),
    (201602, 26573, "Moonbeam"),
    (201603, 43265, "Stinking Cloud"),
    (201604, 13810, "Hunger of Hadar"),
    (201605, 10, "Sleet Storm"),
    (201606, 2120, "Create Bonfire"),
    (201607, 2120, "Flaming Sphere"),
    (201608, 43265, "Black Tentacles"),
]
ELIXIR_AURA_BASE = 201660        # + the elixir's place among the elixirs' stock spells, in order (DndEndgame.cpp)


# Item.dbc: the client takes an item's class and icon from here, not from the server. The special arrows are stock
# arrows (deprecated ones nobody has) made consumables - ammo would be equipped by a right-click, not used - with the icons
# of real arrows; the holy water is a quest item made a consumable (tools/shops.py has their server side).
ITEM_DBC = {
    2514: 21091,     # Arrow of Fire (Jagged Arrow's look)
    2517: 31814,     # Arrow of Ice (Ice Threaded Arrow's)
    3029: 40199,     # Arrow of Acid (Wicked Arrow's)
    3031: 40523,     # Arrow of Lightning (Timeless Arrow's)
    2103: 40200,     # Arrow of Slaying (Blackflight Arrow's)
    13180: None,     # Holy Water (its own look)
}


def build_items():
    d = Dbc("Item")
    import premium
    items = dict(ITEM_DBC)
    items.update({e: None for e in premium.wands()})     # the merchants' wands: used from the pack, not equipped
    for entry, display in items.items():
        d.set(entry, 1, 0)            # consumable
        d.set(entry, 2, 8)            # "other"
        d.set(entry, 6, 0)            # not equipped
        d.set(entry, 7, 0)
        if display is not None:
            d.set(entry, 5, display)
    return d


def build_props(files):
    """GameObjectDisplayInfo rows for the props (tools/props.py), and our own models built and added to `files`: a model each, its bounding box from the model's
    vertices (measured once into tools/props_bounds.json by `python tools/props.py`; the client picks by it, the
    server reads it). Cloned from a plain stock row (259, a chest) so the sounds and effect package are empty."""
    import props
    d = Dbc("GameObjectDisplayInfo")
    cache = props.measured()
    for key, (did, name, metres, yaw) in props.CUSTOM.items():
        import make_m2
        made, (lo, hi) = make_m2.convert(props.ASSETS / f"{name}.glb", props.custom_path(name), WORK / "props" / name,
                                         metres, yaw)
        cache[props.custom_path(name)] = [[float(v) for v in lo], [float(v) for v in hi]]
        files.extend((local, inside) for inside, local in made.items())
    if props.CUSTOM:
        props.CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True) + "\n", newline="\n")
    for key, (did, path) in props.PROPS.items():
        assert did not in d.records, f"prop {key}: display {did} is a stock row"
        assert path in cache, f"prop {key}: not measured - run python tools/props.py"
        lo, hi = cache[path]
        d.clone(259, did)
        d.set(did, 1, d.add_string(props.dbc_path(path)))
        for f in range(2, 12):
            d.set(did, f, 0)
        for f, v in zip(range(12, 18), (*lo, *hi)):
            d.set(did, f, float(v))
        d.set(did, 18, 0)
    return d


def build_creature_looks():
    """CreatureModelData / CreatureDisplayInfo rows for creatures that wear a world model (tools/cinema.py LOOKS): a
    cinematic's cast carries a Winter Veil tree off on a sledge, its presents in their arms. Each model row is a clone
    of a stock creature tree's (2297, Ashenvale's falling tree) with the world model's path and bounds; each display row
    a clone of that tree's display (16977) with no textures of its own (a world model carries its own)."""
    import cinema
    models, displays, gos = Dbc("CreatureModelData"), Dbc("CreatureDisplayInfo"), Dbc("GameObjectDisplayInfo")
    for did, (mid, go, _what) in cinema.LOOKS.items():
        assert did not in displays.records and mid not in models.records, f"look {did}: a stock row"
        models.clone(2297, mid)
        models.set(mid, 1, 0)                                        # flags
        models.set(mid, 2, models.add_string(gos.string(gos.get(go, 1))))
        models.set(mid, 4, 1.0)                                      # model scale
        models.set(mid, 13, 0)                                       # no sounds of the falling tree's
        lo = [gos.get(go, i, "f") for i in (12, 13, 14)]
        hi = [gos.get(go, i, "f") for i in (15, 16, 17)]
        models.set(mid, 14, max(0.3, min(hi[0] - lo[0], hi[1] - lo[1]) / 2))   # collision width
        models.set(mid, 15, max(0.3, hi[2] - lo[2]))                             # and height
        for i, v in enumerate(lo + hi):
            models.set(mid, 17 + i, float(v))
        displays.clone(16977, did)
        displays.set(did, 1, mid)
        displays.set(did, 2, 0)                                      # sounds
        displays.set(did, 4, 1.0)                                    # scale
        displays.set(did, 5, 255)                                    # alpha
        for i in (6, 7, 8, 9):
            displays.set(did, i, 0)                                  # no textures, no portrait
    return models, displays


# CharTitles.dbc: the endgame's titles and Razorman Christmas's (tools/endgame.py ALL_TITLES - one client for both
# campaigns), cloned from a stock "%s the ..." title
def build_titles():
    import endgame
    t = Dbc("CharTitles")
    for tid, (name, bit) in endgame.ALL_TITLES.items():
        assert all(t.get(r, 36) != bit for r in t.order if r != tid), f"title bit {bit} is taken"
        t.clone(175, tid)                    # "%s the Kingslayer"
        off = t.add_string(name)
        for i in range(2, 18):               # every locale's male and female name
            t.set(tid, i, off)
            t.set(tid, i + 17, off)
        t.set(tid, 36, bit)
    return t


def build_classes():
    c = Dbc("ChrClasses")
    wiz = c.add_string("Wizard")
    for i in (4, 21, 38):
        c.set(8, i, wiz)
    ftr = c.add_string("Fighter")
    for i in (4, 21, 38):
        c.set(1, i, ftr)
    for cls, name in ((7, "Barbarian"), (11, "Monk"), (5, "Cleric"), (2, "Bard"), (3, "Druid")):
        off = c.add_string(name)
        for i in (4, 21, 38):
            c.set(cls, i, off)
    return c


# race/class pairs the character screen offers (CharBaseInfo: 2-byte records, race then class): dwarves and gnomes
# can be any of the seven (Shaman = Barbarian, Druid = Monk, Priest = Sorcerer, dwarven Mages and Warlocks, gnome Priests)
EXTRA_PAIRS = [(3, 7), (3, 9), (3, 11), (3, 8), (7, 7), (7, 11), (7, 5), (7, 2), (7, 3)]   # (gnome Paladin = Bard, Hunter = Druid)
# and Razorman Christmas's Horde-only realm: every Horde race any of the nine (the main realm doesn't offer the Horde)
from rm_defs import HORDE_PAIRS  # noqa: E402
EXTRA_PAIRS += HORDE_PAIRS


def build_charbase(out: Path):
    import struct
    data = (STOCK / "CharBaseInfo.dbc").read_bytes()
    magic, n, nf, rs, ss = struct.unpack_from("<4s4I", data)
    recs = [tuple(data[20 + i * rs: 20 + (i + 1) * rs]) for i in range(n)]
    for pair in EXTRA_PAIRS:
        if pair not in recs:
            recs.append(pair)
    recs.sort()
    strings = data[20 + n * rs:]
    body = b"".join(bytes(r) for r in recs)
    out.write_bytes(struct.pack("<4s4I", magic, len(recs), nf, rs, len(strings)) + body + strings)


# Spellbook tabs: a class's tabs are its three class skill lines (SkillLine category 7); a spell shows in a tab when
# SkillLineAbility links it to that line. Unlinked spells (the shared actions: Attack, Dash, End Turn, rests...) stay
# in General. AcquireMethod 0: the server never grants or strips anything because of these links.
CLASS_MAGE, CLASS_WARRIOR = 128, 1
CLASS_ROGUE, CLASS_SHAMAN, CLASS_WARLOCK, CLASS_DRUID, CLASS_PRIEST = 8, 64, 256, 1024, 16
CLASS_PALADIN, CLASS_HUNTER = 2, 4
SORCERER_SPELLS = [200101, 200102, 200103]
TABS = {
    # skill line: (tab name, class mask, spells)
    237: ("Cantrips", CLASS_MAGE, [200101, 200102, 200103, 201201, 201202, 201203, 201702, 201703, 201705, 201706, 201708,
                                   201709]),
    8: ("1st-Level Spells", CLASS_MAGE, list(range(200111, 200121)) + [201005, 201211, 201212, 201213, 201712, 201714, 201715,
                                                                         201716, 201718]),
    6: ("Higher-Level Spells", CLASS_MAGE, [200121, 200122, 200123, 200124, 200131, 200132, 201221, 201222, 201223, 201006,
                                            201231, 201232, 201234, 201722, 201723, 201724, 201725, 201726, 201727, 201728,
                                            201731, 201732, 201733, 201734, 201735]),
    26: ("Fighter", CLASS_WARRIOR, [200201, 200202]),
    256: ("Maneuvers", CLASS_WARRIOR, [200203, 200204, 200205]),
    375: ("Barbarian", CLASS_SHAMAN, [200401, 200402, 200403, 200008]),
    253: ("Rogue", CLASS_ROGUE, [200501, 200502, 200503, 200008]),
    574: ("Monk", CLASS_DRUID, [200601, 200602, 200603, 200604, 200605, 200606, 200607, 200608, 200008]),
    613: ("Divine Magic", CLASS_PRIEST, [201301, 201302, 201311, 201312, 201313, 201314, 201003, 201004, 201321, 201322, 201323,
                                         200124, 201331, 201332, 201704, 201711, 201713, 201717, 201721, 201723, 201733,
                                         201736, 201737]),
    56: ("Channel Divinity", CLASS_PRIEST, [201341, 201342, 201343]),
    78: ("Tempest Domain", CLASS_PRIEST, [201005, 200123, 201105, 201234]),
    355: ("Pact Magic", CLASS_WARLOCK, [200801, 200802, 200803, 200804, 200805, 200806, 200807, 200808, 201201, 201203, 201212,
                                        201221, 201231, 201233, 201702, 201703, 201705, 201706, 201708, 201709, 201724,
                                        201725, 201728, 201733, 201734]),
    354: ("Patron", CLASS_WARLOCK, [200809, 200810]),
    593: ("Borrowed Spells", CLASS_WARLOCK, [200101, 200102, 200103, 200112, 200117, 200118, 200121, 200122, 200123, 200124,
                                            200131]),
    594: ("Bardic Magic", CLASS_PALADIN, [201001, 201002, 201003, 201004, 201005, 200806, 200807, 200123, 200124, 201006, 201213,
                                          201214, 201221, 201231, 201232, 201705, 201708, 201711, 201712, 201713, 201714,
                                          201723, 201733]),
    184: ("Magical Secrets", CLASS_PALADIN, [200131, 200122]),
    50: ("Druidic Magic", CLASS_HUNTER, [201101, 201102, 201103, 201003, 201004, 201005, 200807, 201104, 200124, 201105, 201106,
                                         201203, 200116, 201234, 201701, 201702, 201705, 201706, 201707, 201709, 201714,
                                         201727, 201733, 201735, 201736, 201737]),
    51: ("Wild Shape", CLASS_HUNTER, [201110, 201111, 201112, 201113, 201114]),
}
SLA_BASE = 30000        # new SkillLineAbility ids (stock tops out at 21980)


def build_skills():
    lines = Dbc("SkillLine")
    abil = Dbc("SkillLineAbility")
    template = next(rid for rid in abil.order if abil.get(rid, 1) == 6 and abil.get(rid, 2) == 116)   # Frostbolt
    n = SLA_BASE
    for line, (name, cmask, spells) in TABS.items():
        lines.set(line, 3, lines.add_string(name))          # enUS display name
        for spell in spells:
            abil.clone(template, n)
            for field, value in ((1, line), (2, spell), (3, 0), (4, cmask), (5, 0), (6, 0), (7, 1), (8, 0), (9, 0),
                                 (10, 0), (11, 0), (12, 0), (13, 0)):
                abil.set(n, field, value)
            n += 1
    return lines, abil


def build_gluestrings(src: Path) -> Path:
    text = src.read_text(encoding="utf-8")
    desc = ("Wizards are scholars of the arcane who shape reality with prepared spells. They are fragile - a "
            "1st-level wizard has barely 8 hit points - but a well-placed Grease or Burning Hands can turn a fight. "
            "Intelligence powers their spell attacks and save DCs.")
    repl = {
        'CLASS_MAGE = "': f'CLASS_MAGE = "{desc}";\n--',
        'CLASS_MAGE_FEMALE = "': f'CLASS_MAGE_FEMALE = "{desc}";\n--',
        'CLASS_INFO_MAGE0 = "': 'CLASS_INFO_MAGE0 = "- Hit die: d6, saving throws INT and WIS";\n--',
        'CLASS_INFO_MAGE1 = "': 'CLASS_INFO_MAGE1 = "- No armour proficiency (Mage Armor: AC 13 + DEX)";\n--',
        'CLASS_INFO_MAGE2 = "': 'CLASS_INFO_MAGE2 = "- Cantrips: Fire Bolt, Ray of Frost, Shocking Grasp";\n--',
        'CLASS_INFO_MAGE3 = "': 'CLASS_INFO_MAGE3 = "- Spell slots recover on a long rest (Hearthstone)";\n--',
        'CLASS_INFO_MAGE4 = "': 'CLASS_INFO_MAGE4 = "- Arcane Recovery on a short rest";\n--',
        'CLASS_INFO_MAGE5 = "': 'CLASS_INFO_MAGE5 = "- No mana: spells cost actions and spell slots";\n--',
    }
    out = []
    for line in text.splitlines():
        for k, v in repl.items():
            if line.startswith(k):
                line = v + line
                break
        out.append(line)
    dst = WORK / "GlueStrings.lua"
    dst.write_text("\n".join(out) + "\n", encoding="utf-8")
    return dst


def consumable_text(spells):
    """The elixirs and healing potions are stock items on stock spells, whose own text ("Increases resistance to Shadow by
    10...") is WoW's, not ours: their "Use:" line (and an elixir's buff tooltip) gets the D&D effect instead. The items'
    own description lines are left empty in tools/shops.py, so it's said once."""
    import endgame
    import shops
    texts = {spell: desc for _item, (spell, _name, desc, _gp, _fx) in endgame.ELIXIRS.items()}
    for _item, (spell, name, _desc, _gp, _fx) in endgame.ELIXIRS.items():
        if spell in spells.records:
            spells.set(spell, 136, spells.add_string(name))     # the buff is the elixir's (not "Gift of Arthas")
    potion_spell = {118: 439, 858: 440, 1710: 2024}            # the stock potions' item spells (item_template spellid_1)
    for item, spell in potion_spell.items():
        texts[spell] = shops.ITEMS[item][4]
    for spell, desc in texts.items():
        if spell in spells.records:
            spells.set(spell, 170, spells.add_string(desc))
            spells.set(spell, 187, spells.add_string(desc.replace("Drink: ", "").replace("Drink to ", "")))


def write_spell_text(spells):
    """Every D&D spell's description, for the addon too (addon/DnD/DnDSpellText.lua): the client leaves a spell's text
    out of its tooltip in some cases (a spell outside its WoW class's spellbook lines - the spell jig makes a mage a bard),
    and DnD.lua's tooltip hook puts it back. Keyed "name|rank", as GameTooltip:GetSpell() gives them."""
    def lua(text):
        return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'
    rows = []
    for rid, _ in spells.rows():
        if 200000 <= rid < 210000:
            name, rank, desc = (spells.string(spells.get(rid, i)) for i in (136, 153, 170))
            if name and desc.strip():
                rows.append(f"    [{lua(name + '|' + rank)}] = {lua(desc)},")
    path = ROOT / "addon" / "DnD" / "DnDSpellText.lua"
    path.write_text("-- Generated by tools/make_patch.py (write_spell_text): every D&D spell's tooltip text, keyed \"name|rank\".\n"
                    "-- DnD.lua's tooltip hook adds it when the client's own tooltip leaves it out.\n"
                    "DnD_SPELL_TEXT = {\n" + "\n".join(sorted(set(rows))) + "\n}\n", encoding="utf-8",
                    newline="\n")   # LF on Windows too, as committed: else every patch build leaves the file modified


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    SERVER_DBC.mkdir(parents=True, exist_ok=True)
    # server gets the full stock set, then our edits on top
    for f in STOCK.glob("*.dbc"):
        shutil.copy2(f, SERVER_DBC / f.name)
    spells = build_spells()
    visuals = build_visuals(spells)
    consumable_text(spells)
    write_spell_text(spells)
    classes = build_classes()
    files = []
    ranges = build_ranges()
    skill_lines, skill_abilities = build_skills()
    for d in (spells, classes, ranges, build_radii(), skill_lines, skill_abilities, build_items(), build_titles(),
              build_props(files), *build_creature_looks(), *visuals):
        local = WORK / f"{d.name}.dbc"
        d.write(local)
        shutil.copy2(local, SERVER_DBC / local.name)
        files.append((local, f"DBFilesClient\\{d.name}.dbc"))
    charbase = WORK / "CharBaseInfo.dbc"
    build_charbase(charbase)
    shutil.copy2(charbase, SERVER_DBC / charbase.name)
    files.append((charbase, "DBFilesClient\\CharBaseInfo.dbc"))
    # GlueXML is integrity-checked by the stock client ("login interface files are corrupt"), so it isn't shipped.
    mpq.write_mpq(OUT_MPQ, files)
    try:
        shutil.copy2(OUT_MPQ, CLIENT_MPQ)
    except PermissionError:
        print("client is running: the new patch goes in on the next Play-BG3.cmd")
    print(f"patch: {OUT_MPQ} ({OUT_MPQ.stat().st_size} bytes), server dbc: {SERVER_DBC}")


if __name__ == "__main__":
    main()
