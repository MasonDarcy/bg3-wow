"""The Searing Gorge's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in
treats_coldridge.py.

Anchors: the zone's stripped spawn points away from Thorium Point and the encounters, east of Blackrock Mountain.
Flags feed the Gorge's conversations (dialogue_searinggorge.py): quota_ledger (132), doomsday_tract (134),
thorium_vein (136), keeper_rune (138), letter_home (140), golem_schematic (142), chain_glyph (144); forge_chant
(625) is the air the singing stone (623) wants. Heat, slag and soot: the dry tells.
"""

TREATS = [
    # ---- the west rim, under Blackrock Mountain
    {"id": 601, "anchor": "camp:5611", "tell": "bones", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A slave who got away, and got this far. The lava spiders found him. His escape kit is still bundled in "
                "his shirt: stolen coins, smoked-glass forge goggles, and a scrap of map with Thorium Point circled.",
     "fail": "Bones in a scrap of sacking. You don't want to know what made those marks.",
     "money": 1200, "item": 4385},
    {"id": 602, "anchor": "camp:5788", "tell": "chest", "game": "forge", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A Dark Iron paymaster's strongbox, fallen from a cart on the mountain road and wedged between two "
                "rocks. The lock is fused by heat. Heat, then, is what opens it: you work it soft again, and it gives.",
     "fail": "A fused iron box. Whatever's in it is staying in it.",
     "money": 3600},
    {"id": 603, "anchor": "camp:5668", "tell": "dustrocks", "game": "sift", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "Slag and cinders heaped against the rock wall, still warm to the touch.",
     "found": "Something round is buried in the cinders, much too light to be slag.",
     "claim": "Sifted out of the cinders: a fire-opal geode, cracked by the heat - inside, a hollow of milky stone shot through with flashes of red "
              "and gold. The Brotherhood's jewellers would give a lot for it.",
     "money": 3800},
    {"id": 604, "anchor": "camp:5650", "tell": "skulls", "game": "knots", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A glassweb spider's larder: skulls and bones, wrapped in strands that glitter like spun glass.",
     "found": "One of the cocoons is the wrong shape - square. A pack, bound in a tangle of glassy strands.",
     "claim": "Worked loose: a traveller's pack, webbed up whole. Inside, untouched: a purse, and two healing draughts.",
     "money": 1500, "item": 118, "count": 2},
    {"id": 605, "anchor": "camp:6238", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Dark Iron engineer's crate, dumped by a dead golem: spare plates, a broken gear, and a roll of "
                "drawings in an oilcloth tube. A war golem, every rivet of it - the Mark Nine, it says - signed and "
                "dated a year ago by a steamsmith named Grimbolt. Somebody's going to be very upset about this.",
     "fail": "Scrap iron and broken gears. You cut your finger on something.",
     "money": 800, "flag": "golem_schematic"},
    {"id": 606, "anchor": "camp:6786", "tell": "cart", "game": "slide", "kind": "active", "skill": "History", "dc": 12,
     "success": "A Thorium Brotherhood survey cart, years old, its wheels long gone. In the toolbox under the seat, a vein-map of the Gorge, torn into squares and pieced back together: every seam the Brotherhood ever found, with one marked in red - 'the big one, "
                "keep it quiet'. It's a long way from here.",
     "fail": "A dead cart and an empty toolbox. Someone got here first.",
     "money": 900, "flag": "thorium_vein"},
    {"id": 607, "anchor": "go:205465", "tell": "dustrocks", "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Cinders and ash over something harder - an old miner's tool-pit, covered over and forgotten. Under the "
                "tools, a miner's savings in a clay jar, and a small, perfect lump of thorium ore.",
     "fail": "Ash, cinders, and more ash. Your hands come up black.",
     "money": 3000},
    {"id": 609, "anchor": "camp:134426", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 12,
     "success": "A golem-wright, crushed by his own creation, by the look of it. Dark Irons are buried with their "
                "tools, but nobody buried him. His maul, though, is intact - and when you lift it, the head glows like a coal.",
     "fail": "A crushed Dark Iron and a crushed toolbox. Nothing worth taking.",
     "money": 1000, "item": 6214},
    {"id": 610, "anchor": "go:205420", "tell": "dust_rune", "game": "wards", "kind": "active", "skill": "Arcana", "dc": 13,
     "success": "A Dark Iron binding-stone, practice work: an apprentice's copy of the glyphs the forge-masters use to "
                "chain fire. Put its glyphs out one by one and the last gives itself away - the whole glyph, written "
                "backwards, the way you'd undo it. Somebody was going to be in a lot of trouble for leaving this lying "
                "about.",
     "fail": "Blackened runes on a slab. They're warm, and they stay that way.",
     "money": 700, "flag": "chain_glyph"},
    {"id": 611, "anchor": "go:205448", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A burst ore-crate on the Cauldron floor, spilling grey rock.",
     "found": "Not all of it's rock. Something wrapped in cloth is tucked into a corner.",
     "claim": "A slave's hidden stash: a few coins, saved one at a time, and a plain iron ring someone swore kept them alive. You hope they got out.",
     "money": 600, "item": 22979},
    {"id": 613, "anchor": "go:205402", "tell": "dustrocks", "game": "pipes", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Rock round a fumarole, cut with channels the Dark Irons used to bleed off its heat, their stones knocked askew. Set running again, the vent cools enough to reach the crust - and in it, little red crystals of "
                "cinnabar. Alchemists pay well for it, as long as you don't lick your fingers.",
     "fail": "Hot yellow rocks and a terrible smell.",
     "money": 2200},
    {"id": 614, "anchor": "camp:5698", "tell": "chest", "game": "cipher", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A Thorium Brotherhood strongbox, left behind when an outpost fell, and locked with one of their own "
                "puzzle-locks: brass letter-wheels geared each to the next, and the word they want stamped on the hasp. It takes you a long time. Inside, packed "
                "in straw, is a mace forged from thorium - dark grey, faintly warm, with the Brotherhood's hammer "
                "stamped on the head.",
     "fail": "The gears turn, and turn, and click back to the start. The Brotherhood made this to beat you.",
     "money": 1200, "item": 2256},
    {"id": 615, "anchor": "camp:5735", "tell": "crate", "game": "pairs", "kind": "active", "skill": "Arcana", "dc": 11,
     "success": "A Dark Iron apprentice's satchel, dropped in the scramble when the fire elementals broke loose: lesson "
                "slates, chalk, and a primer of the runes of flame and stone, with notes in the margin in a child's "
                "hand. It's a good primer. You sit and match the slates' runes in pairs, and by the end the old signs make "
                "sense to you. A few coins were rolled up in the lesson-cloth.",
     "fail": "A burnt satchel full of broken slates.",
     "money": 600, "grant": "Arcana"},

    # ---- Firewatch Ridge and the north
    {"id": 616, "anchor": "camp:5870", "tell": "campfire", "kind": "active", "skill": "Religion", "dc": 12,
     "success": "A Twilight camp-fire, and a bundle of tracts - the scripture they hand out to converts. Most are the "
                "usual raving. One page, in a finer hand and plainly from higher up, names the day of the Hour of "
                "Twilight - a different day from the one the local highlord has been preaching. And it says, quite "
                "clearly, that anyone who preaches otherwise is a heretic and belongs in the fire.",
     "fail": "Ash, and some burnt pamphlets. You can make out the word 'doom' quite a lot.",
     "money": 600, "flag": "doomsday_tract"},
    {"id": 617, "anchor": "go:205468", "tell": "dustrocks", "game": "geode", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "A thunder-egg in the scree: a dull grey ball of rock that clinks when you shake it. You crack it on a "
                "stone. Inside, a star of blue agate and a hollow full of tiny crystals.",
     "fail": "You crack a lot of rocks. They turn out to be rocks.",
     "money": 2400},
    {"id": 618, "anchor": "camp:5916", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A supply crate, half buried in black sand blown down off the ridge.",
     "found": "The sand has kept the bottom layer cool. Something's still packed in there.",
     "claim": "A Brotherhood ration-pack: hard bread, and wrapped in a cloth, a healing draught and a small purse.",
     "money": 900, "item": 118},
    {"id": 619, "anchor": "camp:5825", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "Spider-sucked bones by the trail, half covered in fine grey ash.",
     "found": "The ash shifts in the wind and uncovers a glint of metal.",
     "claim": "A belt-buckle, and the coins that were in the purse it held up.",
     "money": 1100},
    {"id": 620, "anchor": "camp:5814", "tell": "chest", "game": "floor", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "An overseer's lockbox, hidden under a loose slab below the Cauldron's rim - and the slabs around it are Dark Iron pressure-plates. You pick your way across. Inside, a purse - and a "
                "ledger. Two ledgers, in fact: the one the Shadowforge sees, and the real one. Every faked tally, every "
                "slave written off, every bar of iron that went into a private pocket. It's signed 'B.' The 'B' has "
                "very elaborate curls.",
     "fail": "A good Dark Iron lock. It wins.",
     "money": 1800, "flag": "quota_ledger"},
    {"id": 621, "anchor": "camp:6228", "tell": "dust_rune", "game": "runes", "kind": "active", "skill": "History",
     "dc": 13, "free": "Dwarf",
     "success": "An Explorers' League marker-stone, from the dig that came here before the Dark Irons drove the League "
                "out. Wake its marks in their order and a socket opens in its face: inside, a palm-sized rune of black "
                "glass - a keeper's mark, the kind the League used to bind their guardian-golems to them.",
     "free_text": "League marks. Your uncle taught you these; you open it without thinking.",
     "fail": "A carved stone. The marks are League, you think, but they won't come clear.",
     "money": 800, "flag": "keeper_rune"},
    {"id": 622, "anchor": "go:205453", "tell": "campfire", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A dead courier's fire at the edge of the Gorge, the coals long cold.",
     "found": "His satchel is still under the rock where he propped his head. Letters.",
     "claim": "A Redridge courier's mailbag. Most of the letters have been rained on and baked dry again into pulp. One "
              "is legible - to a boy who joined some cult and went west, from his mother. There's a few coins of "
              "postage in the bag too.",
     "money": 500, "flag": "letter_home"},
    {"id": 623, "anchor": "go:205475", "tell": "dust_rune", "game": "song", "hint": "forge_chant", "kind": "active",
     "skill": "Performance", "dc": 13,
     "success": "An anvil-stone of the old Thorium Brotherhood, carved before they split from the Dark Irons: they "
                "sealed their savings into stones like this, and opened them with the forge-chant. You sing it to the "
                "stone, and the stone rings back like an anvil struck - and the seam down its middle opens.",
     "fail": "A stone shaped like an anvil. You hum at it. It doesn't hum back.",
     "money": 4000},
    {"id": 624, "anchor": "camp:6852", "tell": "crate", "game": "sneak", "kind": "active", "skill": "Insight", "dc": 11,
     "success": "A cultist's bedroll and a little crate of belongings, hidden behind a rock away from the others, where the camp's watchman walks with his lantern. You slip in between his rounds. "
                "Somebody wanted to keep these to himself: a carved toy horse, a lock of a girl's hair, and a few "
                "Redridge coins. You leave the horse and the hair. The coins, he'll not need where he's gone.",
     "fail": "A bedroll and a box of oddments. Nothing much.",
     "money": 700},
    {"id": 625, "anchor": "camp:5876", "tell": "crate", "game": "tune", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A Thorium Brotherhood work-crate, its brass bands warped by heat.",
     "found": "Inside, among the tongs, something brass that isn't a tool.",
     "claim": "A Brotherhood smith's tuning-fork, the kind they strike to keep the forge-chant in time, and wrapped round "
              "it a sheet of the chant itself, worn soft with handling. 'The old anvil-stones still open for it,' "
              "someone has written underneath. You strike the fork and it rings for a long, long time.",
     "money": 400, "flag": "forge_chant"},
    {"id": 626, "anchor": "camp:5653", "tell": "bones", "game": "climb", "kind": "active", "skill": "Survival", "dc": 12,
     "success": "A spider-hunter's last camp. The spiders won, but not before he'd stashed his bounty - glassweb fangs, "
                "worth good silver to an alchemist - in a crack high in the rock, out of their reach - and very nearly out of yours.",
     "fail": "Bones, webs, and a broken spear. You don't stay.",
     "money": 2000},
]

REMOVE_CREATURES = []
