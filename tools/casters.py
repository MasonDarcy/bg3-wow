"""SPOILERS (which creatures cast what). The casting creatures: spells on their stat blocks, cast by the engine's creature
AI (DndSpells.cpp CreaturePlanCast / CreatureCastResolve). Folded into dnd_creature.spells by tools/make_world_sql.py.

A creature casts the players' own spells with its own numbers: save DC 8 + proficiency + its best mental modifier, and
the same less 8 to hit (proficiency +2, +3 from CR 5). "Name" is at will; "Name:n" n times a fight. Its stat block's
ranged attack is still its everyday blast - the spells are what it carries for the right moment (a crowd for a burst,
a hurt friend for a heal, someone not yet held for a hold). Leveled spells go off at their own level; cantrips get a
second die from CR 5. At most eight spells a creature.

Balance: a spell or two a fight for the rank and file; the zone's bosses a few more. Level 1 - 2 zones get cantrips
and a heal at most; the hard controls (Hold Person, Sleep, Slow, Fear) start at level 4.
"""

# the spells creatures can cast (CanCreatureCast in DndSpells.cpp knows the same list)
SPELL_IDS = {
    "Fire Bolt": 200101, "Ray of Frost": 200102, "Chill Touch": 201201, "Produce Flame": 201101, "Eldritch Blast": 200801,
    "Sacred Flame": 201301, "Toll the Dead": 201302, "Vicious Mockery": 201001, "Frostbite": 201702, "Mind Sliver": 201703,
    "Poison Spray": 201203, "Infestation": 201706, "Acid Splash": 201202, "Thunderclap": 201705, "Word of Radiance": 201704,
    "Magic Missile": 200111, "Burning Hands": 200112, "Thunderwave": 201005, "Earth Tremor": 201714, "Arms of Hadar": 200805,
    "Ray of Sickness": 201211, "Guiding Bolt": 201312, "Inflict Wounds": 201313, "Catapult": 201715,
    "Dissonant Whispers": 200806, "Command": 201711, "Hideous Laughter": 201712, "Bane": 201713, "Faerie Fire": 200807,
    "Sleep": 201213, "Entangle": 201103, "Healing Word": 201003, "Cure Wounds": 201004, "Shield of Faith": 201314,
    "Scorching Ray": 200121, "Shatter": 200123, "Snowball Swarm": 201726, "Web": 201222, "Hold Person": 200124,
    "Blindness": 201723, "Mind Spike": 201725, "Acid Arrow": 201722, "Ray of Enfeeblement": 201728, "Mirror Image": 201724,
    "Blur": 201223, "Fireball": 200131, "Lightning Bolt": 200132, "Call Lightning": 201105, "Tidal Wave": 201735,
    "Hypnotic Pattern": 201006, "Fear": 201231, "Slow": 201732, "Vampiric Touch": 200808,
    "Ice Storm": 201741, "Blight": 201742, "Vitriolic Sphere": 201743, "Banishment": 201744, "Greater Invisibility": 201745,
    "Stoneskin": 201746, "Black Tentacles": 201749, "Phantasmal Killer": 201750, "Fire Shield": 201751,
}

CASTS = {
    # Coldridge Valley (1)
    946: "Frostbite:2",                                         # Frostmane Novice
    # Dun Morogh (2)
    1397: "Frostbite:2, Healing Word:1",                        # Frostmane Seer
    # Loch Modan (3)
    1197: "Thunderwave:1, Healing Word:1",                      # Stonesplinter Shaman
    1166: "Earth Tremor:1",                                     # Stonesplinter Seer
    1174: "Burning Hands:1",                                    # Tunnel Rat Geomancer
    1181: "Thunderwave:1, Healing Word:1",                      # Mo'grosh Shaman
    # Ironforge (3)
    8904: "Command:1, Burning Hands:1",                         # Shadowforge Senator
    4812: "Bane:1, Dissonant Whispers:1",                       # Twilight Loreseeker
    4809: "Sacred Flame, Inflict Wounds:1",                     # Twilight Acolyte
    4813: "Ray of Sickness:1, Command:1",                       # Twilight Shadowmage
    # the Wetlands (4)
    1044: "Burning Hands:1",                                    # Flamesnorting Whelp
    1057: "Inflict Wounds:1, Bane:1",                           # Dragonmaw Bonewarder
    1038: "Hold Person:1, Ray of Sickness:1",                   # Dragonmaw Shadowwarder
    # the Badlands (4)
    2718: "Thunderwave:1, Healing Word:1",                      # Dustbelcher Shaman
    2740: "Ray of Enfeeblement:1, Burning Hands:1",             # Shadowforge Darkweaver
    2742: "Healing Word:1, Command:1",                          # Shadowforge Chanter
    2894: "Earth Tremor:1, Healing Word:1",                     # Stonevault Shaman
    2892: "Earth Tremor:1, Entangle:1",                         # Stonevault Seer
    # Stormwind (4)
    12420: "Scorching Ray:1, Mirror Image:1",                   # Blackwing Mage
    1729: "Blindness:1, Ray of Sickness:1",                     # Defias Evoker
    1732: "Thunderwave:1, Snowball Swarm:1",                    # Defias Squallshaper
    6492: "Mind Sliver",                                        # Rift Spawn
    # Elwynn Forest (5)
    476: "Burning Hands:1",                                     # Kobold Geomancer
    474: "Magic Missile:1, Hold Person:1",                      # Defias Rogue Wizard
    # the Arathi Highlands (5)
    2555: "Bane:1, Hold Person:1, Healing Word:2",              # Witherbark Witch Doctor
    2567: "Burning Hands:1, Scorching Ray:1",                   # Boulderfist Magus
    2571: "Thunderwave:1, Shatter:1",                           # Boulderfist Lord
    2590: "Magic Missile:1, Web:1",                             # Syndicate Conjuror
    2591: "Mirror Image:1, Snowball Swarm:1, Hold Person:1",    # Syndicate Magus
    2592: "Earth Tremor:1",                                     # Rumbling Exile
    2760: "Burning Hands:1",                                    # Burning Exile
    2761: "Tidal Wave:1",                                       # Cresting Exile
    2762: "Thunderwave:1",                                      # Thundering Exile
    # the Searing Gorge (5)
    8283: "Command:1, Scorching Ray:1",                         # Slave Master Blackheart
    5862: "Earth Tremor:1, Shatter:1",                          # Twilight Geomancer
    5860: "Hold Person:1, Healing Word:1",                      # Twilight Dark Shaman
    5852: "Burning Hands:1",                                    # Inferno Elemental
    # the Undercity (6)
    10181: "Fear:1, Blindness:1",                               # Lady Sylvanas Windrunner
    2227: "Dissonant Whispers:2, Blindness:1",                  # Sharlindra
    17905: "Chill Touch, Dissonant Whispers:1",                 # Banshee
    2055: "Ray of Sickness:2, Blindness:1, Ray of Enfeeblement:1",   # Master Apothecary Faranell
    5204: "Acid Arrow:1",                                       # Apothecary Zinge
    5731: "Ray of Sickness:1, Healing Word:1",                  # Apothecary Vallia
    5734: "Ray of Sickness:1",                                  # Apothecary Keever
    1498: "Snowball Swarm:1, Slow:1, Mirror Image:1, Ice Storm:1",           # Bethor Iceshard
    4564: "Hold Person:1, Ray of Enfeeblement:1",               # Luther Pickman
    10781: "Command:2, Bane:1",                                 # Royal Overseer Bauhaus
    # Thunder Bluff (6)
    3419: "Ray of Sickness:2, Blindness:1",                     # Apothecary Zamah
    5769: "Entangle:1, Healing Word:2, Thunderwave:1, Call Lightning:1, Stoneskin:1",   # Arch Druid Hamuul Runetotem
    7727: "Thunderwave:1, Healing Word:1, Shatter:1",           # Grimtotem Shaman
    # Orgrimmar (6)
    3216: "Fireball:1, Scorching Ray:1",                        # Neeru Fireblade
    4668: "Ray of Enfeeblement:1, Dissonant Whispers:1",        # Burning Blade Summoner
    3199: "Burning Hands:1",                                    # Burning Blade Cultist
    4047: "Lightning Bolt:1, Healing Word:2, Thunderwave:1",    # Zor Lonetree
}


def column(entry):
    """dnd_creature.spells for a creature: "id[:uses],..." ("" if it casts nothing)"""
    out = []
    for part in filter(None, (p.strip() for p in CASTS.get(entry, "").split(","))):
        name, _, uses = part.partition(":")
        assert name in SPELL_IDS, f"creature {entry}: no creature spell {name!r}"
        out.append(f"{SPELL_IDS[name]}:{int(uses)}" if uses else str(SPELL_IDS[name]))
    assert len(out) <= 8, f"creature {entry}: at most eight spells"
    return ",".join(out)


import campaign  # noqa: E402
if campaign.RAZORMAN:               # Razorman Christmas's own casters (tools/rm_casters.py)
    from rm_casters import CASTS  # noqa: E402,F811
