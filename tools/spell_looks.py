"""The spell pass: every D&D spell (and the class actions) made to look its part, built out of stock models - make_patch.py
build_visuals runs this after its own big set pieces (Fireball, Lightning Bolt, Call Lightning, Tidal Wave, Spirit
Guardians, Hunger of Hadar, Shatter, Ice Knife, the gore).

Each look is the spell's own visual cloned and re-kitted: a cast kit (the caster's hands and an animation, a sound), what
flies (a missile, or a beam drawn to the target - a SpellChainEffects row, as Lightning Bolt's), what lands on the target
(its impact kit), on a spot (an area kit, at the point), and on a status while it lasts (a state kit). Models are
SpellVisualEffectName rows cloned at a scale (h.fx), so the same model can be a spark or a blast.

Rules of thumb: a bolt has a missile and a hit; a ray is a beam; a save spell lands on the target with no missile; an
area bursts at its point as wide as its radius; a buff glows on the target and its status keeps a quiet loop while it
lasts; and every one has a sound."""

# look-only spells (no script): what the server casts for the extra beams of a split volley (DndSpells.cpp Volley)
VIS_EB_BEAM = 201640                        # Dnd.h SPELL_VIS_EB_BEAM: Eldritch Blast's second beam (two from level 5)

DIRECTED, OMNI = 53, 54                     # the cast animations: a throw, arms raised


def build(h, s):
    fx, kit_, visual, spell, chain, motion = h.fx, h.new_kit, h.visual, h.spell, h.new_chain, h.new_motion

    def beam(core, *more, **slots):
        """a cast kit that draws a beam to the spell's target (CharProc 0 - the row in CharParamZero), plus hands"""
        k = kit_(**slots)
        if more:
            h.set_combo(core, list(more))
        h.kit.set(k, 17, 0)
        h.kit.set(k, 21, float(core))
        return k

    def look(sid, base=None, cast=None, impact=None, missile=None, speed=None, area=None, instant=None, state=None,
             persistent=None, rays=False, motion_id=None, missile_sound=None):
        """re-kit spell sid's visual (or a clone of `base`, when it needs a missile its own visual hasn't got)"""
        cols = {"precast": 0}
        for name, v in (("cast", cast), ("impact", impact), ("impact_area", area), ("instant_area", instant),
                        ("state", state), ("persistent", persistent), ("missile_sound", missile_sound),
                        ("motion", motion_id)):
            if v is not None:
                cols[name] = v
        if missile is not None:
            cols.update(has_missile=1, missile=missile)
        if rays:                              # a beam: nothing flies, it's there at once
            cols.update(has_missile=0, missile=0, missile_sound=0)
            speed = 0
        src = base if base is not None else s.get(sid, 131)
        if not src:                           # (no look at all: start from a plain one, emptied)
            src = 72
            cols = {"cast": 0, "impact": 0, "state": 0, **cols}
        v = visual(src, **cols)
        spell(sid, v, speed)
        return v

    # ------------------------------------------------------------------ the darts, rays and bolts
    # Magic Missile: three glowing darts that corkscrew in (each its own spin), Arcane Barrage's bolts and burst
    spiral = motion("DnD Dart Spiral", "local arc = (progress * 2) - 1\ntransAngle = progress * 9\n"
                                       "transMag = (1 - (arc * arc)) * 1.6\nscale = 1 + progress * .3")
    dart_hit = kit_(chest=fx(4053, 1.1), base=fx(735, 0.5), sound=12975)
    arcane_hands = kit_(lhand=fx(392, 1.4), rhand=fx(392, 1.4), sound=1641, anim=DIRECTED)
    for sid in (200111, 201610):
        look(sid, base=67, cast=arcane_hands if sid == 200111 else 0, impact=dart_hit, missile=fx(322, 0.9),
             motion_id=spiral, missile_sound=12975, speed=24)
    # Scorching Ray: three streaks of fire, a quick weave, each bursting where it lands
    weave = motion("DnD Ray Weave", "local arc = (progress * 2) - 1\ntransAngle = 1.6 + progress * 4\n"
                                    "transMag = (1 - (arc * arc)) * 1.2")
    ray_hit = kit_(chest=fx(212, 1.0), base=fx(219, 0.45), sound=4100)
    fire_hands = kit_(lhand=fx(3350, 1.3), rhand=fx(3350, 1.3), sound=1484, anim=DIRECTED)
    for sid in (200121, 201611):
        look(sid, base=67, cast=fire_hands if sid == 200121 else 0, impact=ray_hit, missile=fx(503, 1.1),
             motion_id=weave, speed=32)
    # Fire Bolt / Produce Flame: a fat bolt of flame, a fiery burst
    bolt_hit = kit_(chest=fx(212, 1.2), base=fx(219, 0.6), sound=4100, shake=1)
    for sid in (200101, 201101):
        look(sid, base=67, cast=fire_hands, impact=bolt_hit, missile=fx(503, 1.6), speed=26)
    # Chromatic Orb: an orb of the chosen colour
    look(200113, base=67, cast=fire_hands, impact=kit_(chest=fx(212, 1.3), base=fx(219, 0.7), sound=4100, shake=1),
         missile=fx(1179, 1.3), speed=24)
    frost_hands = kit_(lhand=fx(126, 1.3), rhand=fx(126, 1.3), sound=2559, anim=DIRECTED)
    look(200114, base=67, cast=frost_hands, impact=kit_(chest=fx(216, 1.3), base=fx(282, 0.4), sound=12347, shake=1),
         missile=fx(4807, 1.5), speed=26)
    storm_hands = kit_(lhand=fx(293, 1.4), rhand=fx(293, 1.4), sound=13006, anim=DIRECTED)
    look(200115, base=67, cast=storm_hands, impact=kit_(chest=fx(332, 1.3), base=fx(5243, 0.6), sound=1506, shake=1),
         missile=fx(157, 1.5), speed=30)
    # Guiding Bolt: a spear of light
    look(201312, base=67, cast=kit_(lhand=fx(131, 1.4), rhand=fx(131, 1.4), sound=2562, anim=DIRECTED),
         impact=kit_(chest=fx(110, 1.3), base=fx(148, 0.9), head=fx(410, 1.0), sound=10014, shake=1),
         missile=fx(226, 1.6), speed=28)
    # Chill Touch: a ghostly skull that shrieks across
    shadow_hands = kit_(lhand=fx(623, 1.2), rhand=fx(623, 1.2), sound=2560, anim=DIRECTED)
    look(201201, base=67, cast=shadow_hands, impact=kit_(chest=fx(4682, 1.0), sound=13547), missile=fx(4681, 1.0),
         speed=20)
    # Acid Splash: a bubble of acid that bursts over it
    nature_hands = kit_(lhand=fx(73, 1.3), rhand=fx(73, 1.3), sound=2561, anim=DIRECTED)
    look(201202, base=67, cast=nature_hands, impact=kit_(chest=fx(621, 1.1), base=fx(3416, 0.7), sound=16568),
         missile=fx(1884, 1.2), speed=22)
    # Acid Arrow: a green arrow, and acid eating in
    look(201722, base=67, cast=nature_hands, impact=kit_(chest=fx(621, 1.3), base=fx(3416, 0.9), sound=16568, shake=1),
         missile=fx(1522, 1.4), speed=26)
    # Catapult: a boulder, hurled
    look(201715, base=67, cast=kit_(rhand=fx(73, 1.2), sound=3218, anim=DIRECTED),
         impact=kit_(chest=fx(3082, 1.0), base=fx(4057, 0.5), sound=3642, shake=2), missile=fx(914, 0.8), speed=18)

    # ------------------------------------------------------------------ the rays and beams
    def ray(sid, core_src, hw, rgba, arcs_src, arcs_rgba, hands, hit, life=650):
        core = chain(core_src, half_width=hw, rgba=rgba, life_ms=life)
        arcs = chain(arcs_src, half_width=hw * 0.6, rgba=arcs_rgba, life_ms=life)
        return look(sid, cast=beam(core, arcs, **hands), impact=hit, rays=True)

    # Ray of Frost: a pale blue-white ray, frost bursting on it
    ray(200102, 881, 0.55, (140, 210, 255, 230), 743, (230, 245, 255, 255),
        dict(lhand=fx(126, 1.3), rhand=fx(126, 1.3), sound=2559, anim=DIRECTED),
        kit_(chest=fx(216, 1.2), base=fx(282, 0.35), sound=12347))
    # Eldritch Blast: a crackling beam of violet force (and its second beam, from level 5)
    eb_hit = kit_(chest=fx(4053, 1.3), head=fx(3453, 0.8), sound=12975, shake=1)
    eb_hands = dict(lhand=fx(4836, 1.4), rhand=fx(4836, 1.4), sound=2560, anim=DIRECTED)
    for sid in (200801, VIS_EB_BEAM):
        core = chain(10, half_width=0.7, rgba=(190, 90, 255, 240), life_ms=700)
        arcs = chain(108, half_width=0.45, rgba=(235, 180, 255, 255), life_ms=700)
        look(sid, cast=beam(core, arcs, **(eb_hands if sid == 200801 else {})), impact=eb_hit, rays=True)
    # Witch Bolt: a crackling arc of blue lightning
    ray(201212, 1, 0.6, (170, 210, 255, 255), 7, (230, 240, 255, 255),
        dict(lhand=fx(293, 1.4), rhand=fx(293, 1.4), sound=13006, anim=DIRECTED),
        kit_(chest=fx(332, 1.2), base=fx(5243, 0.5), sound=1506))
    # Ray of Sickness: a sickly green ray
    ray(201211, 881, 0.5, (90, 255, 60, 220), 106, (180, 255, 120, 255),
        dict(lhand=fx(73, 1.3), rhand=fx(73, 1.3), sound=2561, anim=DIRECTED),
        kit_(chest=fx(1625, 1.2), base=fx(236, 0.8), sound=5335))
    # Ray of Enfeeblement: a black ray
    ray(201728, 19, 0.55, (60, 20, 80, 255), 5, (130, 60, 160, 255),
        dict(lhand=fx(623, 1.2), rhand=fx(623, 1.2), sound=2560, anim=DIRECTED),
        kit_(chest=fx(456, 1.2), sound=2557))
    # Thorn Whip: a thorny green vine lashes out
    ray(201701, 106, 0.3, (90, 200, 40, 255), 11, (60, 140, 30, 255),
        dict(rhand=fx(73, 1.4), sound=2561, anim=DIRECTED),
        kit_(chest=fx(342, 1.2), sound=3225), life=500)
    # Vampiric Touch: a red thread of stolen life
    ray(200808, 13, 0.4, (200, 20, 30, 255), 12, (255, 80, 80, 255),
        dict(lhand=fx(623, 1.2), rhand=fx(623, 1.2), sound=2560, anim=DIRECTED),
        kit_(chest=fx(4682, 1.0), sound=13547))
    # Mind Spike: a lance of violet into the mind
    ray(201725, 10, 0.35, (200, 120, 255, 255), 48, (255, 200, 255, 255),
        dict(lhand=fx(4836, 1.2), rhand=fx(4836, 1.2), sound=3086, anim=DIRECTED),
        kit_(head=fx(1442, 1.4), chest=fx(3185, 0.8), sound=3086), life=450)

    # ------------------------------------------------------------------ on the target (saves, touches)
    look(200103, cast=kit_(lhand=fx(293, 1.5), rhand=fx(293, 1.5), sound=13006, anim=DIRECTED),        # Shocking Grasp
         impact=kit_(chest=fx(332, 1.4), base=fx(5243, 0.6), sound=1506, shake=1))
    look(201702, cast=frost_hands, impact=kit_(chest=fx(216, 1.2), base=fx(3389, 0.3), head=fx(54, 0.8), sound=12347),
         rays=True)                                                                                       # Frostbite
    look(201203, cast=kit_(head=fx(2979, 0.5), rhand=fx(73, 1.2), sound=5335, anim=DIRECTED),            # Poison Spray
         impact=kit_(chest=fx(1625, 1.3), base=fx(236, 0.7), sound=5335), rays=True)
    look(201001, cast=kit_(sound=6963, anim=DIRECTED),                                                    # Vicious Mockery
         impact=kit_(head=fx(1442, 1.2), chest=fx(543, 1.0), sound=3086))
    look(201703, cast=kit_(lhand=fx(4836, 1.2), rhand=fx(4836, 1.2), sound=3086, anim=DIRECTED),        # Mind Sliver
         impact=kit_(head=fx(1442, 1.0), chest=fx(4053, 0.6), sound=3086))
    look(201301, cast=kit_(lhand=fx(131, 1.4), rhand=fx(131, 1.4), sound=2562, anim=DIRECTED),          # Sacred Flame
         impact=kit_(head=fx(410, 1.2), chest=fx(110, 1.1), base=fx(1624, 0.9), sound=1273, shake=1))
    look(201302, cast=kit_(lhand=fx(623, 1.2), rhand=fx(623, 1.2), sound=9154, anim=OMNI),              # Toll the Dead
         impact=kit_(chest=fx(3185, 1.2), base=fx(3189, 0.35), sound=10039))
    look(201313, cast=shadow_hands,                                                                       # Inflict Wounds
         impact=kit_(chest=fx(1054, 1.3), base=fx(239, 1.0), sound=11762, shake=1))
    look(201706, cast=nature_hands, impact=kit_(chest=fx(3015, 1.0), base=fx(236, 0.8), sound=12995))   # Infestation
    look(201707, cast=kit_(base=fx(290, 1.0), sound=4121, anim=DIRECTED),                                # Primal Savagery
         impact=kit_(chest=fx(621, 1.2), base=fx(1642, 1.0), sound=3134))
    look(201742, cast=shadow_hands,                                                                       # Blight
         impact=kit_(chest=fx(1054, 1.4), base=fx(3443, 0.5), head=fx(4682, 0.8), sound=12878, shake=1))
    look(200802, cast=shadow_hands, impact=kit_(head=fx(654, 1.3), base=fx(2222, 0.8), sound=5694))     # Hex
    look(200806, cast=kit_(lhand=fx(4836, 1.2), rhand=fx(4836, 1.2), sound=3086, anim=DIRECTED),        # Dissonant Whispers
         impact=kit_(head=fx(1442, 1.4), chest=fx(305, 1.0), sound=3086))
    look(200804, impact=kit_(chest=fx(212, 1.3), base=fx(1624, 0.8), sound=4100, shake=1))              # Hellish Rebuke
    look(201711, cast=kit_(base=fx(377, 1.0), sound=3216, anim=OMNI),                                    # Command
         impact=kit_(head=fx(543, 1.3), sound=3216))
    look(201712, cast=kit_(lhand=fx(131, 1.2), rhand=fx(131, 1.2), sound=2562, anim=DIRECTED),          # Hideous Laughter
         impact=kit_(head=fx(413, 1.3), chest=fx(129, 0.8), sound=6913))
    look(201713, cast=shadow_hands, impact=kit_(head=fx(539, 1.2), base=fx(2222, 0.9), sound=5694))     # Bane
    look(201723, cast=shadow_hands, impact=kit_(head=fx(2722, 1.3), chest=fx(1054, 0.7), sound=3231))   # Blindness
    look(201750, cast=shadow_hands,                                                                       # Phantasmal Killer
         impact=kit_(head=fx(453, 1.3), chest=fx(3185, 1.0), base=fx(2223, 0.9), sound=10039))
    look(201744, cast=shadow_hands, impact=kit_(chest=fx(855, 1.2), base=fx(4045, 0.7), sound=7594))    # Banishment
    look(201732, cast=arcane_hands, impact=kit_(base=fx(158, 1.2), head=fx(451, 0.6), sound=3073))      # Slow
    look(200124, cast=kit_(lhand=fx(131, 1.2), rhand=fx(131, 1.2), sound=2562, anim=DIRECTED),          # Hold Person
         impact=kit_(base=fx(994, 1.2), chest=fx(254, 0.9), sound=1502))
    look(201733, cast=arcane_hands, impact=kit_(base=fx(240, 1.0), world=fx(3222, 0.4), sound=1435))    # Dispel Magic

    # ------------------------------------------------------------------ on a friend (heals, buffs)
    holy_hands = kit_(lhand=fx(130, 1.3), rhand=fx(130, 1.3), sound=2562, anim=OMNI)
    look(201003, cast=holy_hands, impact=kit_(base=fx(1463, 1.0), head=fx(244, 1.0), sound=1434))       # Healing Word
    look(201004, cast=holy_hands, impact=kit_(chest=fx(245, 1.1), base=fx(1463, 0.9), sound=1431))      # Cure Wounds
    look(201002, cast=kit_(sound=1455, anim=OMNI),                                                       # Bardic Inspiration
         impact=kit_(base=fx(3509, 1.2), head=fx(410, 0.7), sound=1455))
    look(201214, cast=holy_hands, impact=kit_(head=fx(3109, 1.0), base=fx(3509, 1.0), sound=10030))     # Heroism
    look(201311, cast=holy_hands, impact=kit_(base=fx(3190, 1.0), head=fx(410, 0.8), sound=10719))      # Bless
    look(201314, cast=holy_hands, impact=kit_(base=fx(3511, 1.0), sound=1455))                          # Shield of Faith
    look(201321, cast=holy_hands, impact=kit_(chest=fx(4657, 1.0), base=fx(3190, 0.9), sound=10719))    # Aid
    look(201322, cast=holy_hands, impact=kit_(base=fx(454, 1.1), sound=1435))                           # Lesser Restoration
    look(201323, cast=kit_(chest=fx(333, 1.2), base=fx(4220, 0.7), sound=2562, anim=OMNI),              # Prayer of Healing
         impact=kit_(head=fx(410, 1.0), base=fx(1463, 0.9), sound=1434))
    look(201332, cast=kit_(world=fx(1722, 1.6), lhand=fx(131, 1.3), rhand=fx(131, 1.3), sound=2562, anim=OMNI),
         impact=kit_(base=fx(1463, 1.0), head=fx(244, 0.9), sound=1434))                                 # Mass Healing Word
    look(201736, cast=kit_(base=fx(1922, 0.6), lhand=fx(73, 1.2), rhand=fx(73, 1.2), sound=3229, anim=OMNI),
         impact=kit_(base=fx(70, 1.1), chest=fx(147, 0.8), sound=3229))                                  # Aura of Vitality
    look(201737, cast=kit_(lhand=fx(131, 1.4), rhand=fx(131, 1.4), base=fx(211, 1.0), sound=2562, anim=OMNI),
         impact=kit_(base=fx(279, 1.2), chest=fx(2402, 1.0), head=fx(4726, 0.6), sound=37))              # Revivify
    look(201717, cast=holy_hands, impact=kit_(base=fx(3511, 1.0), chest=fx(129, 0.7), sound=1455))      # Sanctuary
    look(201731, cast=arcane_hands, impact=kit_(head=fx(3109, 1.1), base=fx(546, 1.2), sound=10030))    # Haste
    look(201745, cast=arcane_hands, impact=kit_(base=fx(3506, 1.0), chest=fx(367, 1.0), sound=10010))   # Greater Invisibility
    look(201746, cast=nature_hands, impact=kit_(chest=fx(2585, 1.0), base=fx(4057, 0.5), sound=4874))   # Stoneskin
    look(201747, cast=holy_hands, impact=kit_(base=fx(4726, 0.9), chest=fx(129, 0.8), sound=13876))     # Death Ward
    look(201751, cast=fire_hands, impact=kit_(head=fx(424, 1.1), base=fx(714, 0.5), sound=4474))        # Fire Shield
    look(201106, cast=nature_hands, impact=kit_(chest=fx(372, 1.1), sound=3331))                        # Barkskin
    look(201102, cast=nature_hands, impact=kit_(head=fx(475, 1.0), rhand=fx(342, 0.8), sound=1423))     # Shillelagh
    look(201708, impact=kit_(base=fx(86, 1.0), chest=fx(3529, 0.9), sound=3660))                        # Blade Ward
    look(200117, cast=arcane_hands, impact=kit_(head=fx(422, 1.0), chest=fx(2122, 0.8), sound=2558))    # Mage Armor
    look(200118, cast=shadow_hands, impact=kit_(base=fx(239, 1.0), head=fx(3079, 0.8), sound=10038))    # False Life
    look(200803, cast=frost_hands, impact=kit_(head=fx(238, 1.1), base=fx(3389, 0.5), sound=1456))      # Armor of Agathys
    look(200810, impact=kit_(chest=fx(459, 1.0), head=fx(3453, 0.6), sound=3219))                       # Dark One's Own Luck
    look(200120, impact=kit_(base=fx(546, 1.2), chest=fx(545, 1.0), sound=3339))                        # Enhanced Leap
    look(201223, cast=arcane_hands, impact=kit_(chest=fx(367, 1.0), sound=10010))                       # Blur

    # ------------------------------------------------------------------ all round the caster
    look(201005, cast=kit_(lhand=fx(293, 1.5), rhand=fx(293, 1.5), world=fx(349, 1.4), base=fx(4015, 0.9),
                           sound=3090, shake=3, anim=OMNI),                                               # Thunderwave
         impact=kit_(chest=fx(281, 1.1), sound=1506))
    look(201705, cast=kit_(world=fx(349, 1.0), base=fx(4015, 0.4), sound=3090, shake=2, anim=OMNI),     # Thunderclap
         impact=kit_(chest=fx(281, 1.0), sound=1506))
    look(201704, cast=kit_(base=fx(1722, 1.0), chest=fx(129, 1.0), lhand=fx(131, 1.3), rhand=fx(131, 1.3), sound=2562,
                           shake=1, anim=OMNI),                                                           # Word of Radiance
         impact=kit_(chest=fx(129, 1.0), sound=1272))
    look(201714, cast=kit_(base=fx(4057, 1.4), world=fx(349, 0.8), sound=12981, shake=4, anim=OMNI),    # Earth Tremor
         impact=kit_(chest=fx(1649, 1.1), sound=1490))
    look(200805, cast=kit_(world=fx(3189, 0.6), base=fx(3089, 0.8), lhand=fx(623, 1.2), rhand=fx(623, 1.2), sound=10065,
                           shake=2, anim=OMNI),                                                           # Arms of Hadar
         impact=kit_(chest=fx(1054, 1.1), sound=11762))
    look(200809, cast=kit_(base=fx(376, 1.0), world=fx(3222, 0.6), sound=3113, anim=OMNI))              # Fey Presence
    look(201231, cast=kit_(base=fx(376, 1.2), chest=fx(3185, 1.0), sound=3231, anim=DIRECTED),          # Fear
         impact=kit_(head=fx(452, 1.2), sound=3231))
    look(201718, cast=kit_(head=fx(4791, 1.3), lhand=fx(4836, 1.2), rhand=fx(4836, 1.2), sound=10923, anim=DIRECTED),
         impact=kit_(head=fx(1114, 1.0), chest=fx(735, 0.8), sound=2615))                                # Color Spray
    look(200112, cast=kit_(head=fx(3078, 1.5), lhand=fx(3350, 1.3), rhand=fx(3350, 1.3), sound=10923, shake=1,
                           anim=DIRECTED),                                                                # Burning Hands
         impact=kit_(chest=fx(212, 1.0), sound=4100))
    look(201341, cast=kit_(chest=fx(439, 1.2), world=fx(1722, 2.0), sound=2562, shake=2, anim=OMNI),    # Turn Undead
         impact=kit_(chest=fx(445, 1.1), sound=3320))
    look(201342, cast=kit_(base=fx(4220, 1.2), lhand=fx(131, 1.3), rhand=fx(131, 1.3), sound=12888, anim=OMNI),
         impact=kit_(base=fx(4676, 1.0), sound=13446))                                                    # Preserve Life
    look(201343, cast=kit_(lhand=fx(293, 1.5), rhand=fx(293, 1.5), chest=fx(4015, 0.5), sound=13006, shake=2,
                           anim=OMNI))                                                                    # Destructive Wrath

    # ------------------------------------------------------------------ at a point
    look(201006, cast=kit_(lhand=fx(4836, 1.3), rhand=fx(4836, 1.3), sound=3086, anim=DIRECTED),        # Hypnotic Pattern
         instant=kit_(world=fx(3222, 1.0), base=fx(5940, 1.0), sound=5094))
    look(201103, cast=nature_hands,                                                                       # Entangle
         instant=kit_(base=fx(463, 2.0), world=fx(3245, 1.2), sound=2579))
    look(201213, cast=kit_(lhand=fx(4836, 1.2), rhand=fx(4836, 1.2), sound=1509, anim=DIRECTED),        # Sleep
         instant=kit_(base=fx(5940, 1.3), world=fx(3222, 0.6), sound=1509))
    look(201104, cast=kit_(lhand=fx(392, 1.3), rhand=fx(392, 1.3), sound=5734, anim=OMNI),              # Moonbeam
         instant=kit_(base=fx(2989, 0.9), sound=5734))
    look(201726, base=67, cast=frost_hands, missile=fx(2662, 1.3), speed=18,                             # Snowball Swarm
         area=kit_(world=fx(2991, 1.4), base=fx(3389, 0.35), chest=fx(2663, 1.2), sound=8575, shake=1))
    look(201741, cast=kit_(lhand=fx(126, 1.4), rhand=fx(126, 1.4), sound=2559, anim=OMNI),              # Ice Storm
         instant=kit_(world=fx(5721, 1.4), base=fx(3389, 1.1), head=fx(6480, 1.4), sound=14178, shake=3))
    look(201743, base=67, cast=nature_hands, missile=fx(1884, 2.4), speed=18,                            # Vitriolic Sphere
         impact=0, area=kit_(world=fx(5252, 1.6), base=fx(3002, 1.4), chest=fx(621, 2.0), sound=16568, shake=3))
    look(201734, cast=kit_(world=fx(349, 1.4), base=fx(4015, 0.6), sound=13006, shake=3, anim=OMNI),    # Thunder Step
         instant=kit_(base=fx(1985, 1.2), world=fx(100, 0.8), sound=3226))
    look(200122, cast=kit_(base=fx(1985, 1.3), chest=fx(367, 0.8), sound=3226, anim=OMNI),              # Misty Step
         instant=kit_(base=fx(1985, 1.3), world=fx(100, 0.7), sound=3226))
    look(201748, cast=kit_(world=fx(4045, 1.0), sound=12973, anim=OMNI),                                 # Dimension Door
         instant=kit_(world=fx(4045, 1.0), base=fx(1985, 1.0), sound=12973))
    look(200608, cast=kit_(base=fx(4185, 1.0), sound=10895),                                             # Shadow Step
         instant=kit_(base=fx(4185, 1.0), sound=10895))

    # ------------------------------------------------------------------ what lies on the ground while it lasts
    look(201601, persistent=kit_(base=fx(361, 0.6), world=fx(1822, 0.5), sound=5674))                   # Cloud of Daggers
    look(201602, persistent=kit_(base=fx(2989, 0.9), sound=5734))                                       # Moonbeam's column
    look(201603, persistent=kit_(world=fx(3031, 1.3), base=fx(5941, 1.2), sound=13104))                 # Stinking Cloud
    look(201605, persistent=kit_(world=fx(398, 2.4), base=fx(4850, 1.6), sound=7))                      # Sleet Storm
    look(201606, persistent=kit_(world=fx(3824, 0.45), sound=5015))                                     # Create Bonfire
    look(201607, persistent=kit_(world=fx(1179, 2.6), base=fx(297, 0.8), sound=5015))                   # Flaming Sphere
    look(201608, persistent=kit_(base=fx(3443, 2.0), world=fx(3695, 1.2), sound=12220))                 # Black Tentacles
    look(200119, persistent=kit_(base=fx(3434, 1.2), sound=17334))                                       # Grease

    # ------------------------------------------------------------------ statuses: a quiet loop while they last
    look(201502, state=kit_(head=fx(50, 1.0), base=fx(994, 1.0)))                                       # Held
    look(201511, state=kit_(base=fx(674, 1.0)))                                                          # Shield of Faith
    look(201522, state=kit_(base=fx(195, 1.0)))                                                          # Sanctuary
    look(201531, state=kit_(chest=fx(1015, 0.55)))                                                       # Fire Shield
    look(200813, state=kit_(chest=fx(2103, 0.9)))                                                        # Armor of Agathys
    look(200409, state=kit_(lhand=fx(94, 1.0), rhand=fx(94, 1.0), base=fx(4253, 0.5)))                  # Raging
    look(201524, state=kit_(chest=fx(457, 1.0)))                                                         # Enfeebled
    look(201520, state=kit_(lhand=fx(94, 1.0), rhand=fx(94, 1.0), chest=fx(545, 0.8)))                  # Hasted

    # ------------------------------------------------------------------ the class actions
    look(200401, cast=kit_(head=fx(3109, 1.2), chest=fx(4253, 1.0), sound=4120, shake=2, anim=OMNI))    # Rage
    look(200402, cast=kit_(head=fx(3109, 0.9), sound=3216))                                              # Reckless Attack
    look(200201, cast=kit_(base=fx(249, 1.1), chest=fx(1642, 0.5), sound=1432))                          # Second Wind
    look(200203, impact=kit_(chest=fx(481, 1.1), base=fx(4057, 0.4), sound=3218, shake=1))              # Trip Attack
    look(200204, impact=kit_(chest=fx(481, 1.2), base=fx(4057, 0.5), sound=3218, shake=2))              # Pushing Attack
    look(200205, impact=kit_(chest=fx(481, 1.0), head=fx(543, 1.0), sound=3216))                        # Menacing Attack
    look(200605, impact=kit_(chest=fx(444, 1.1), head=fx(50, 0.8), sound=3329, shake=1))                # Stunning Strike
    look(200602, impact=kit_(chest=fx(1642, 1.2), sound=5530))                                           # Flurry of Blows
    look(200606, cast=kit_(base=fx(147, 1.0), chest=fx(129, 0.6), sound=1482))                           # Wholeness of Body
    look(200603, cast=kit_(chest=fx(3529, 0.9), sound=3660))                                             # Patient Defense
    look(200604, cast=kit_(base=fx(546, 1.3), chest=fx(545, 1.0), sound=3339))                           # Step of the Wind
    look(200607, cast=kit_(world=fx(389, 0.8), sound=3324))                                              # Cloak of Shadows
    look(200501, cast=kit_(world=fx(389, 0.7), sound=3324))                                              # Hide
    for sid in (200502, 200503, 200003, 200004):                                                          # the dashes
        look(sid, cast=kit_(base=fx(546, 1.1), sound=3339), impact=0)
    for sid in (200701, 200702, 200703, 200704, 200705, 200706):                                         # metamagic, Font
        look(sid, cast=kit_(chest=fx(2122, 0.8), lhand=fx(392, 1.0), rhand=fx(392, 1.0), sound=1641), impact=0)
    look(200707, cast=kit_(head=fx(3453, 1.0), chest=fx(2122, 0.8), sound=1641), impact=0)               # Tides of Chaos
    look(200708, cast=kit_(head=fx(3453, 0.8), sound=1641), impact=0)                                    # Bend Luck
    for sid in (201110, 201111, 201112, 201113, 201114):                                                 # Wild Shape, Revert
        look(sid, cast=kit_(base=fx(565, 1.2), chest=fx(4335, 1.0), sound=4120, anim=OMNI), impact=0)
