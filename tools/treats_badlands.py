"""The Badlands' treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: the zone's stripped spawn points away from Kargath (gone) and the encounters, south of the Uldaman dig and east
of the Searing Gorge. Flags feed the Badlands conversations (dialogue_badlands.py): fire_ale (112), hammertoe_map (114),
earthen_idol (116), drake_egg (118), control_rod (120), sealed_orders (122), giants_song (124); delvers_hymn (521) is the
air the singing stone (504) wants - and the stone teaches the giant's song in turn. Dust and sun: the dry tells.
"""

TREATS = [
    # ---- the west: the ogre hills and the Rumbler's crags
    {"id": 501, "anchor": "camp:7179", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A prospector's mule, crushed flat under a fallen boulder - and the boulder, you notice, has footprints "
                "leading away from it. The prospector got clear. His saddlebags didn't, and they're just reachable.",
     "fail": "A mule's bones under a rock. Something big walks round here, and it doesn't watch its step.",
     "money": 1200},
    {"id": 502, "anchor": "go:205939", "tell": "dustrocks", "game": "geode", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "Red stones split by the sun, in a heap at the foot of a crag.",
     "found": "One of them is round as a cannonball, and the cracks in it glitter.",
     "claim": "A fire-geode: inside, the stone is lined with tiny orange crystals that seem to hold the heat of the sun. "
              "Dwarven jewellers pay well for these, and the Badlands are the only place they turn up.",
     "money": 2800},
    {"id": 503, "anchor": "go:205747", "tell": "skulls", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "An ogre trophy-pile: skulls of coyotes, buzzards, a cat, and two that were people. Ogres take the head "
                "and leave the rest - including the purse on the belt. You find it in the dust under the pile, where "
                "it fell.",
     "fail": "A pile of skulls. You don't go through them. It doesn't feel polite.",
     "money": 1600},
    {"id": 504, "anchor": "go:205943", "tell": "dust_rune", "game": "song", "hint": "delvers_hymn", "kind": "active",
     "skill": "History", "dc": 13,
     "success": "A standing stone carved with dwarven runes so old they're half earthen: the first delvers set it here "
                "when they came to dig under the mountain that lay down. Sing it the delvers' hymn and it answers - "
                "with a slow, low song of its own, cut into the hollow behind its face. It is a lullaby for something "
                "very big. You learn it before you know you're learning it.",
     "fail": "Weathered runes on a red stone. You can make out the word 'sleep' and nothing else.",
     "money": 1500, "flag": "giants_song"},
    {"id": 506, "anchor": "camp:7414", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 12,
     "success": "A Stormwind soldier's bones, still in his mail, a coyote-gnawed field kit at his side. He died of his "
                "wound, not the coyotes - you can see the arrowhead lodged in his ribs. On his hand, a ring as warm as a banked hearth. It did nothing about the arrow.",
     "fail": "Old bones in old mail. You don't find anything you'd want to carry.",
     "money": 700, "item": 12053},
    {"id": 507, "anchor": "camp:7029", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A smashed crate with an Ironforge stencil, dragged up here by something with big hands.",
     "found": "The ogres took the food. Wedged in a split board is something they didn't want.",
     "claim": "A purse, and a little tin of salve. Ogres can't count and won't eat tin.",
     "money": 1400},
    {"id": 508, "anchor": "go:205759", "tell": "dustrocks", "game": "sift", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Old spoil from a dwarven shaft, filled in long ago and baked hard as brick. Broken up and sifted, it gives back what the diggers threw out with the rubble: a delver's belt-pouch, with the coins of a king who has been dead "
                "two thousand years.",
     "fail": "The ground is hard as a forge floor. You chip at it and give up.",
     "money": 3200},
    {"id": 509, "anchor": "camp:7103", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "A strongbox half buried in the dust - a payroll chest, Ironforge-made, the kind that goes out to dig "
                "camps. The dial is stiff with sand, but sand is honest: turn it slowly and the tumblers tell you where they fall. "
                "Most of the payroll is gone. Most.",
     "fail": "Sand in the keyhole, sand in the tumblers, sand in your eyes. The lock wins.",
     "money": 2600},

    # ---- Lethlor Ravine and the south
    {"id": 510, "anchor": "camp:8179", "tell": "crate", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "A hunter's hide, cut into the bank and covered with a ragged blanket: an egg-thief's. He's gone, and in "
                "a hurry - his pack is still here, and in the pack, wrapped in wool to keep it warm, is a black egg "
                "the size of your head. It is warm. Something inside it moves when you touch it.",
     "fail": "A hollow in the bank, and an old blanket. Whoever hid here is long gone.",
     "money": 600, "flag": "drake_egg"},
    {"id": 512, "anchor": "go:10830", "tell": "crystal", "game": "runes", "kind": "active", "skill": "Arcana", "dc": 15,
     "success": "Amethyst pillars, grown out of the rock by old magic, humming a chord that's almost music. They were "
                "a ward once, the black dragonflight's. Touch them in the order of the chord and the hum resolves - and "
                "the rock at their foot cracks open on a hoard: a small one, by dragon standards. Not by yours.",
     "fail": "The crystals hum. Your teeth hum with them. Nothing else happens, except a headache.",
     "money": 5000, "item": 5002, "count": 2},
    {"id": 513, "anchor": "go:205742", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 11,
     "success": "A gnome's toolbox, fallen off a cart and burst open: spanners, springs, a pocket-sized oil can, and "
                "a long brass rod with a key-head on the end and a label on it in tiny handwriting - 'SPARE CONTROL ROD, "
                "SIEGE MODEL, DO NOT LOSE (AGAIN)'. A little purse is rolled up in a rag at the bottom.",
     "fail": "A burst box of gnomish bits. You couldn't tell a spring from a sprocket.",
     "money": 500, "flag": "control_rod"},
    {"id": 514, "anchor": "camp:6939", "tell": "skulls", "kind": "active", "skill": "Religion", "dc": 11,
     "success": "A trogg shrine: coyote skulls round a lump of raw iron, the stone they worship. The troggs have "
                "left it offerings - things that shine. You leave the iron and take the coins, and say something "
                "respectful to the lump before you go.",
     "fail": "Coyote skulls round a rock. You'd rather not disturb it.",
     "money": 1100},
    {"id": 516, "anchor": "go:205793", "tell": "chest", "game": "forge", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Dark Iron courier's dispatch box, lying in a gully where his mount threw him - long ago, by the "
                "rust. The box is sealed with lead against fire and water; a careful heat softens it. Inside: Shadowforge orders, under the Thaurissan seal, "
                "for the commander at Angor: 'Abandon the fortress. March the garrison to the Gorge at once.' The seal "
                "was never broken. The orders never arrived.",
     "fail": "A rusted iron box in a gully. The lock has fused shut.",
     "money": 1200, "flag": "sealed_orders"},
    {"id": 517, "anchor": "camp:8173", "tell": "dustrocks", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Sun-cracked stones on the lip of the ravine, blackened on one side by fire.",
     "found": "Behind the scorch-marks the rock has run like wax - and set round something.",
     "claim": "A traveller's purse, caught in a dragon's breath and sealed into the stone. The leather is ash; the coins "
              "are fused together into one lump. Silver is silver, though.",
     "money": 2400},
    {"id": 518, "anchor": "go:205720", "tell": "campfire", "kind": "active", "skill": "Survival", "dc": 12,
     "success": "A gnome's camp-stove, which has exploded. The gnome is fine (the footprints run away very fast). "
                "His lunch is not, but his coin-purse landed in a bush thirty feet off.",
     "fail": "A blackened ring in the dust and a strong smell of burnt oil.",
     "money": 1500},
    {"id": 519, "anchor": "go:205713", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 11,
     "success": "A field surgeon's camp: a stretcher, a bone-saw, and the surgeon's own notebook, sun-bleached but "
                "readable - how to set a bone, draw a tooth, stop a bleed with nothing but a belt and a stick. She "
                "wrote well. You read it through twice, sitting in the shade, and when you close it you know it. Her "
                "fee-purse is tucked inside the cover.",
     "fail": "A broken stretcher and some rusted tools. You don't know what half of them are for.",
     "money": 800, "grant": "Medicine"},
    {"id": 520, "anchor": "camp:6915", "tell": "cart", "game": "slide", "kind": "active", "skill": "History", "dc": 12,
     "success": "An Explorers' League cart, its canvas flapping. The crates have been smashed, and the map under the seat has been torn into squares. Pieced back together: Hammertoe's survey of the dig, in his own hand - and a second sheet he clearly "
                "never meant to leave lying about, marking where the real vault lies, miles from the dig, under the "
                "Uldaman road.",
     "fail": "A wrecked cart. Someone has been through it already, and thoroughly.",
     "money": 900, "flag": "hammertoe_map"},
    {"id": 521, "anchor": "camp:6925", "tell": "crate", "game": "tune", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A League supply crate, stove in, its straw packing blown across the dust.",
     "found": "Something under the straw catches the sun: brass, and round.",
     "claim": "A delver's pitch-pipe, the kind dwarven work-gangs used to keep time in the deep halls, and wrapped round it "
              "a sheet of music: 'The Delvers' Hymn'. Somebody has written under it: 'The old stones still answer it.' "
              "You blow a few notes, and the canyon blows them back.",
     "money": 400, "flag": "delvers_hymn"},
    {"id": 522, "anchor": "camp:7856", "tell": "dust_rune", "game": "dig", "kind": "active", "skill": "Religion", "dc": 14,
     "success": "A buried niche at the foot of an earthen marker-stone, sealed with a plug of fused sand. Inside, a "
                "figure of grey stone, no taller than your forearm: one of the makers, the old titan-forged earthen. It "
                "is perfectly made and very heavy. Anything that worships stone would worship this.",
     "fail": "A stone with worn carvings. The ground at its foot is hard as iron.",
     "money": 1000, "flag": "earthen_idol"},
    {"id": 524, "anchor": "camp:7192", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A Shadowforge weapon-locker, chained to a rock where a patrol once camped. The lock is Dark Iron work, "
                "full of hooks and false gates, and it takes you an age. Inside, wrapped in black oilcloth, is a "
                "greatsword - Dark Iron steel, rune-etched along the fuller, still sharp enough to shave with.",
     "fail": "The lock bites your pick off in the keyhole. Dark Iron work.",
     "money": 800, "item": 3740},
    {"id": 525, "anchor": "camp:6893", "tell": "campfire", "game": "shells", "kind": "active", "skill": "Insight", "dc": 11,
     "success": "Two bedrolls by a dead fire, and a game of cups laid out between them, abandoned mid-round: three cups, and the stake under one. The "
                "winner left in a hurry - the loser later, and angrier, by the tracks. Nobody took the stakes.",
     "fail": "A cold fire and an abandoned game. Whoever played it isn't coming back.",
     "money": 1300},
    {"id": 526, "anchor": "camp:7720", "tell": "skulls", "game": "climb", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Scorched skulls - coyote, buzzard, ogre - piled below a whelp's den in the cliff face.",
     "found": "The whelps collect shiny things too. Something glitters up in the den.",
     "claim": "A dragon's idea of a hoard: buckles, a spoon, a dozen coins, and a healing draught the whelps must have "
              "thought was a jewel.",
     "money": 1100, "item": 118},
    {"id": 527, "anchor": "camp:6932", "tell": "crate", "game": "crates", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Dark Iron supply crates stacked under an overhang below Angor Fortress, long forgotten.",
     "found": "Most of them are empty. One at the back, behind the rest, sloshes.",
     "claim": "A keg of Dark Iron fire ale, the real thing, sealed with Shadowforge wax. The smell alone makes your eyes "
              "water. A whole keg - enough to put a giant to sleep, or an ogre.",
     "money": 300, "flag": "fire_ale"},
    {"id": 529, "anchor": "go:205810", "tell": "dustrocks", "game": "geode", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Among the broken rock, one stone is lighter than it should be. You know what that means. You crack it on "
                "another: inside, a hollow of smoky quartz, points as long as your finger.",
     "fail": "Red rocks. Lots of red rocks.",
     "money": 2200},
]

REMOVE_CREATURES = []
