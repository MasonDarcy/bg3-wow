"""The Wetlands' treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: the zone's stripped spawn points away from Menethil (treat_anchors.anchors with town_radius=50), on dry
ground and clear of the encounters. Flags feed the Wetlands' conversations (dialogue_wetlands.py): smoked_fish (51),
gnoll_totem (56), dragonmaw_orders (58), ships_bell (60), great_bone (61), war_writ (64), forge_seal (67);
shanty (308) is the air the sea-stone (310) wants. No snow here: the stone and rune tells are the mossy ones.
"""

TREATS = [
    # ---- the Menethil road and the west marsh
    {"id": 301, "anchor": "camp:11181", "tell": "campfire", "game": "sling", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A fisherman's smoke-rack over a dead fire, abandoned in a hurry - crocolisk tracks say why. The top rack is out of their reach - and yours. A few well-aimed stones bring it down, and the fish on it are done to a turn: a whole basket of them, smoked "
                "hard and sweet. Anything with a nose would follow this for a mile.",
     "fail": "A dead fire and some sticks lashed together. Whatever hung here, something ate it.",
     "item": 22992, "flag": "smoked_fish"},
    {"id": 302, "anchor": "go:204308", "tell": "cart", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A Menethil supply wagon, axle snapped, stripped of everything a raider could carry. They missed the "
                "driver's seat-box: a purse, and a sealed dispatch for the harbour garrison - 'Three companies of "
                "riflemen march from Dun Algaz. Hold the road until they come.' The seal is Ironforge's, and unbroken.",
     "fail": "A wrecked wagon, picked clean. Even the horseshoes are gone.",
     "money": 3000, "flag": "war_writ"},
    {"id": 303, "anchor": "camp:10985", "tell": "bones", "game": "sift", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "A raptor's nest-scrape, long abandoned: shell fragments, and the bones of everything the brood was "
                "fed. Raptors bring their young whatever glitters, to teach them to snatch. Sifted out from under the shells: a traveller's rings and buckles, pecked bright.",
     "fail": "Bones and bits of shell. Something nested here once. You'd rather not meet it.",
     "money": 2200},
    {"id": 304, "anchor": "go:204545", "tell": "mossrocks", "game": "geode", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A spill of round stones at the foot of a bank, furred green with moss.",
     "found": "One stone has no moss on it at all - and the rain runs off it as if it were glass.",
     "claim": "A geode, washed out of the bank in the last flood. Inside, bands of green and white agate round a "
              "hollow full of little clear points. A jeweller in Menethil would not haggle long.",
     "money": 2600},
    {"id": 305, "anchor": "go:204344", "tell": "moss_rune", "game": "runes", "kind": "active", "skill": "History", "dc": 14,
     "free": "Dwarf",
     "success": "A dig-marker of the Explorers' League, older than the excavation below it: 'First trench. Nothing "
                "found. Pay chest buried against thieves - W.' Prospector Whelgar has clearly forgotten where he "
                "put his own wages.",
     "free_text": "League trench-marks. You could read these in the dark.",
     "fail": "A carved stone, green with age. It marks something. You can't tell what.",
     "money": 4000},
    {"id": 306, "anchor": "go:15208", "tell": "mossrocks", "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "The soil here has been turned, and not by a spade - by rain, year after year, washing down off the "
                "dig above. Something long and pale shows through. You clear it, and keep clearing: a thighbone, "
                "from a raptor that must have stood taller than a house. It is longer than you are. You take it "
                "anyway.",
     "fail": "Loose soil, roots and worms. If there's anything under it, it's a long way down.",
     "money": 1500, "flag": "great_bone"},
    {"id": 307, "anchor": "camp:10839", "tell": "crate", "game": "dive", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A crate half sunk in the mud at the edge of a channel, tilted like a foundering ship.",
     "found": "The crate's lower half lies under the channel water - and something inside clinks.",
     "claim": "Two healing draughts, packed in reeds, and the stencil of a Menethil apothecary. The upper half of the "
              "crate held more. The crocolisks did not appreciate them.",
     "item": 118, "count": 2},
    {"id": 308, "anchor": "go:14909", "tell": "chest", "game": "pry", "kind": "active", "skill": "Sleight of Hand", "dc": 14,
     "success": "A sailor's footlocker, washed up whole. The lock is salt-eaten solid, but the hasp is only nailed on, and nails come out. Inside: a tarred "
                "jacket, a purse, and a little brass music-box with a ship engraved on the lid. Wound, it plays four "
                "notes of a shanty, over and over, a bit flat. You find yourself humming it. On the bottom someone "
                "has scratched: 'The old sea-stone up the shore knows this one.'",
     "fail": "The lock is one lump of rust and salt. Your pick doesn't even find the keyhole.",
     "money": 1800, "flag": "shanty"},
    {"id": 309, "anchor": "camp:10742", "tell": "crate", "game": "sticks", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "Wreckage above the tide line: a stove-in ship's boat, half full of sand.",
     "found": "Something curved and green-brown is pinned under the boat's broken timbers - metal, not wood.",
     "claim": "A ship's bell, bronze, the size of your head. The clapper is still in it. Round the rim, through the "
              "verdigris: INTREPID. You ring it once, without meaning to, and out on the wreck something seems to "
              "turn and listen.",
     "flag": "ships_bell"},
    {"id": 310, "anchor": "go:204364", "tell": "moss_rune", "game": "song", "hint": "shanty", "kind": "active",
     "skill": "Arcana", "dc": 13,
     "success": "A standing stone drilled through with four holes, set where the wind comes off the sea. The tide-folk "
                "who raised it are long gone, but the charm in it is not: sing it the air it was made for, and it "
                "will give back what was left in its keeping.",
     "fail": "An old stone with holes in it. The wind makes it moan. That's all.",
     "money": 1500, "item": 1190},
    {"id": 311, "anchor": "camp:10635", "tell": "skulls", "kind": "active", "skill": "Religion", "dc": 11,
     "success": "A murloc shrine: fish skulls on reeds, arranged with real care round a flat stone. They leave their "
                "god shiny things. You say something polite to whatever is listening and take only the coins - "
                "murlocs have no use for those. The pretty shells you leave.",
     "fail": "Fish heads on sticks. It smells exactly as you'd expect.",
     "money": 1400},
    {"id": 312, "anchor": "camp:10645", "tell": "crystal", "game": "tune", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Pale crystals growing from a drowned log, each with a marsh-light flickering inside it.",
     "found": "The lights pulse out of step with each other - and the log under them is hollow.",
     "claim": "Brought into tune, the three lights steady and burn as one, bright enough to read by, and the rotten "
              "end of the log falls away. A smuggler's cache: oilcloth, and inside it more coin than a smuggler "
              "ought to leave lying about.",
     "money": 2800},
    # ---- the Dragonmaw pass and the south
    {"id": 313, "anchor": "camp:11079", "tell": "campfire", "game": "mosaic", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A cold camp just off the tunnel road: one bedroll, one set of orc boot-prints, and a courier's "
                "satchel left under a rock. Inside, orders on hide, cut into squares the way couriers carry them. Turned right and laid together, in a clerk's Orcish: 'To the warden "
                "of the pass. Report to the high camp. You are late.' - and at the bottom, a chieftain's mark "
                "pressed in red clay.",
     "fail": "A dead fire and a bedroll. Someone camped here alone. Nothing says who.",
     "money": 800, "flag": "dragonmaw_orders"},
    {"id": 314, "anchor": "camp:9897", "tell": "cart", "game": "knots", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A trapper's hand-sledge, overturned among the reeds, its load of pelts long since dragged off.",
     "found": "The sledge has a false runner, hollow, lashed shut with a hopeless tangle of rawhide.",
     "claim": "The trapper's savings, rolled in a strip of fur and pushed up inside the runner, and a healing draught "
              "wedged in after them. He never came back for either.",
     "money": 1600, "item": 118},
    {"id": 315, "anchor": "go:204403", "tell": "campfire", "game": "pairs", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A card-sharp's camp, by the look of it: a folding table and a marked deck in a dry tin. Match the marks and the cards pair off - and under the last pair, in the tin's false bottom, a ledger. Not of money - of people. Every mark he ever fleeced, and how he knew they were "
                "lying: the eyes, the hands, the breath. Forty years of watching faces. By the last page you are "
                "watching your own.",
     "fail": "A dead fire, a broken table, some pulped playing cards. A gambler down on his luck.",
     "money": 700, "grant": "Insight"},
    {"id": 316, "anchor": "go:204578", "tell": "mossrocks", "game": "geode", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Bog-iron country: the stones here weep rust. But one of them is too light for its size and rattles "
                "when you shake it. Cracked open, it's hollow, and lined with something black and glittering that "
                "a smith would call hematite and pay for by the ounce.",
     "fail": "Rusty stones in a rusty puddle.",
     "money": 2400},
    {"id": 317, "anchor": "camp:10759", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 13,
     "success": "An orc, dead of fever, not wounds - he lay down here and didn't get up. No clan marks: he cut them "
                "off. A deserter. Sewn into his jerkin is the route he used to slip the Dragonmaw pickets, drawn "
                "step by step: where to put your feet, when to breathe, how to cross open ground between two "
                "sentries. It is the work of a careful, frightened man, and it is very good.",
     "fail": "A dead orc, some weeks gone. You don't look closer than you have to.",
     "money": 900, "grant": "Stealth"},
    {"id": 318, "anchor": "camp:9744", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A cairn of charred skulls on a rise - a Dragonmaw offering to the red dragons, the stones still warm.",
     "found": "The offering bowl at the foot of the cairn has a second bowl beneath it.",
     "claim": "What the Dragonmaw give the dragons: gold, mostly, a good deal of it, half-melted into lumps - and "
              "tucked among them a healer's flask of the strong stuff, which they must have taken off someone who "
              "needed it less than you do.",
     "money": 3500, "item": 858},
    # ---- the east: gnoll country, the fen, the tombs and the Dark Iron hill
    {"id": 319, "anchor": "go:204248", "tell": "skulls", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Mosshide boundary-pole: skulls, feathers, and at the top a totem carved from one piece of black "
                "wood - a gnoll's head with real teeth set in it. Every pack has one. Whoever carries it speaks for "
                "the Alpha, and the gnolls who lose theirs are too ashamed to say so. It comes off the pole with a "
                "twist.",
     "fail": "Skulls on a pole. A warning. You take the hint.",
     "flag": "gnoll_totem"},
    {"id": 320, "anchor": "go:15142", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "An iron-bound chest sunk to its lid in the mud, with a watch-captain's seal on the hasp and a lock to "
                "match. It fights you every pin of the way. Inside, wrapped in a Menethil tabard: a short sword "
                "of blued steel, light as a reed, with a night-watchman's lantern etched on the blade. It has kept "
                "its edge in a bog. It will keep it anywhere.",
     "fail": "A serious lock, made by someone serious. It keeps your pick as a souvenir.",
     "item": 935},
    {"id": 321, "anchor": "go:14905", "tell": "crate", "kind": "active", "skill": "Athletics", "dc": 11,
     "success": "A barrel, bung-up in the mud, far too heavy to be empty. You rock it loose and roll it to dry "
                "ground. Melon juice - a whole barrel, still sweet, lost off some trader's raft. You drink what you can, and find the trader's purse nailed inside the lid for safe keeping - wrapped in a belt of shaggy white hide.",
     "fail": "The barrel is stuck fast, and all your heaving does is sink you to the knees.",
     "money": 1000, "item": 2899},
    {"id": 322, "anchor": "camp:10000", "tell": "chest", "game": "wire", "kind": "active", "skill": "Sleight of Hand", "dc": 13,
     "success": "A Dark Iron strongbox, soot-black, the lid a nasty little thing with a spring-trap in it. You thread past the trigger, and it gives. "
                "Inside: pay for a work-gang, and an overseer's forge-seal on a chain - the stamp that says the "
                "bearer's word is the forge's word. No Dark Iron below an overseer would dare question it.",
     "fail": "The spring in the lock snaps shut on your pick and very nearly on your finger.",
     "money": 2000, "flag": "forge_seal"},
    {"id": 323, "anchor": "go:204382", "tell": "moss_rune", "game": "wards", "kind": "active", "skill": "Arcana", "dc": 13,
     "success": "A warding-stone at the edge of the old tombs, set to keep the slimes off the dead. The ward still "
                "works; it's the offering-niche behind it that interests you. Quench the ward's glyphs, every one, and it opens: grave-goods someone left for a dwarf they loved.",
     "fail": "Old carvings under the moss. They feel like they're waiting for something.",
     "money": 2500},
    {"id": 324, "anchor": "camp:9937", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 12,
     "success": "A raptor kill, a few days old: a pack-mule, and not much left of it. The pack went one way and the "
                "mule the other. You follow the drag-marks to a thorn bush where the saddlebags snagged - and the "
                "raptors, having no use for coin, left them hanging.",
     "fail": "Bones, and big three-toed prints all round them. You don't linger.",
     "money": 1200},
    {"id": 325, "anchor": "go:204598", "tell": "mossrocks", "game": "pan", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A heap of mossy stones on a hummock, the only dry ground for a hundred paces.",
     "found": "The moss on one side has been lifted like a rug and laid back - and not long ago.",
     "claim": "Under the turf, a prospector's cache: a pick, a bag of tin-stone, and a pan of gravel he never finished washing - and at the bottom of it, once you have, his "
              "purse and a healing draught, wrapped against the wet.",
     "money": 2200, "item": 118},
    {"id": 326, "anchor": "camp:10864", "tell": "crate", "game": "fish", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A fish-crate caught in the roots of a drowned tree, bleached grey.",
     "found": "A line runs from it down into the black water, and something is on the end of it.",
     "claim": "A fisherman's bundle, never collected: the few coins he kept, and a pair of bracers stitched from fen-reed and leather, tougher than they look.",
     "money": 500, "item": 6543},
    # a trial: Strength - heave the fallen statue off what it's pinning, a little further each time
    {"id": 327, "anchor": "camp:9497", "tell": "mossrocks", "kind": "active", "skill": "Investigation", "dc": 13,
     "look": "A toppled dwarven statue, moss to the shoulders, lying across a heap of stones.",
     "success": "Something is pinned under the statue: you can see the corner of an iron-bound coffer, and further under, "
                "the gleam of a sword hilt. The statue can be shifted - a little, then a little more - if your back holds. "
                "Push too hard and it will settle again, for good this time.",
     "fail": "A great weight of stone and moss. Whatever's under it, it's staying there.",
     "trial": {"check": "Athletics", "dcs": [12, 14, 16, 18], "rungs": [
         ("gold:3000", "It rocks an inch. Enough to drag out a loose purse, sodden but full."),
         ("gold:7000", "A foot. The coffer slides free: old dwarven coin, stamped with a king long dead."),
         ("gold:12000,item:858", "Halfway over. Under the coffer, a soldier's kit: more coin and a healing draught in a "
                                 "steel flask."),
         ("abil:STR", "The statue rolls clear and crashes into the reeds. Your arms shake for an hour - and when they stop, "
                      "they're stronger than they've ever been. Some burdens leave you more than they took."),
     ]}},
    # evidence for the slime pools (dialogue_wetlands.py 53)
    {"id": 328, "anchor": "camp:10780", "tell": "chest", "kind": "active", "skill": "History", "dc": 12,
     "success": "A gentleman's travelling desk, dropped in a hurry and half sunk in the mud. Inside, in oilcloth: a "
                "journal in a neat, cramped hand. Most of it is chemistry. The last page is a recipe headed 'Should the "
                "subjects need to be dissolved' - salt, ash, and silver, into the water. Under it, underlined twice: "
                "'Not until D has been studied.' And in the desk's drawer, his travelling money.",
     "fail": "A sodden wooden box full of mud and pulp. Whatever was written in it, the marsh has read it first.",
     "money": 1200, "flag": "alchemist_journal"},
]

REMOVE_CREATURES = []
