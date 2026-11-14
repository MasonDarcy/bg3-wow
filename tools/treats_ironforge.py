"""Ironforge's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: "gone:<guid>" - where the stock NPCs the city lost used to stand (tools/treat_anchors.py gone(), with
ironforge.KEEP / KEEP_GUARDS), clear of the encounters. A city, so the tells are city things: crates, chests, fallen
masonry, carved tablets. Flags feed Ironforge's conversations (dialogue_ironforge.py): diamond_shard (150),
guild_hammer (151), cipher_key (153), ritual_page (154), gnomish_salve (155), titan_disc (156), magni_signet (158),
grim_guzzler_song (161), true_deed (162). The Grim Guzzler's song (708) is also the air the old music-stone (724) wants.
"""

TREATS = [
    # ---- the Great Ring: the forge, the throne, the Commons
    {"id": 701, "anchor": "gone:1895", "tell": "rubble", "game": "sift", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A scorch-ring on the stone near the Great Forge's lip, half swept away - the mark of a ritual circle. "
                "Sifted out of the grit in the cracks, where the sweepers missed it: a sliver of something that isn't stone: diamond, clear as "
                "water, and inside it, frozen, the grain of a dwarf's braided beard. The king isn't dead. He's in "
                "there.",
     "fail": "Soot and cracked flagstones. The forge is hard on floors.",
     "money": 600, "flag": "diamond_shard"},
    {"id": 702, "anchor": "gone:2083", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "A leatherworker's strongbox, left behind when the shop was emptied. Under the false bottom someone has "
                "hidden something that has nothing to do with leather: a hammer of black iron, its head stamped with "
                "the anvil-and-crown of the forgemasters' guild. It went missing the day the regency took the Forge. "
                "Every smith in the city would know it on sight.",
     "fail": "A stout lock. It isn't interested in you.",
     "money": 900, "flag": "guild_hammer"},
    {"id": 703, "anchor": "gone:2028", "tell": "rubble", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A chip of carved stone, knocked off the throne-room steps in some scuffle and kicked aside.",
     "found": "Under it, in the gap between two steps, a glint of gold.",
     "claim": "A heavy signet ring: the Bronzebeard anvil, worn smooth by forty years on one hand. The king's own seal. "
              "Someone hid it here the night of the ritual - or it fell, and nobody has dared to look.",
     "money": 0, "flag": "magni_signet"},
    {"id": 704, "anchor": "gone:102", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 14,
     "success": "A clerk's deed-box on a counting-house dial, left in a hurry when the regency's men took over the counting-house. Inside, among "
                "receipts, a deed under the Bronzebeard seal - the clan's own, to its halls and mines - signed by "
                "Magni himself. Someone saved it from the forger's sack. Its twin, you'd guess, is being rewritten in "
                "the Vault right now.",
     "fail": "The lock clicks, and clicks, and stays shut.",
     "money": 1200, "flag": "true_deed"},
    {"id": 705, "anchor": "gone:2016", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A courier's crate, left where the courier stood, half full of undelivered letters.",
     "found": "One of the letters is heavier than the rest.",
     "claim": "A letter with coins sewn into the lining - somebody's wages, sent home and never delivered. The address "
              "is a farm in Dun Morogh that was burned last winter. You keep the coins.",
     "money": 1100},
    {"id": 706, "anchor": "gone:209028", "tell": "crate", "kind": "active", "skill": "Survival", "dc": 12,
     "success": "A fishing-promoter's prize box, still full of tackle. The prize - a purse for the biggest fish - was "
                "never awarded. The contest was the week the king fell.",
     "fail": "Fish-hooks and old line. You prick your thumb.",
     "money": 1400},
    {"id": 707, "anchor": "gone:95903", "tell": "plaque", "game": "mirror", "kind": "active", "skill": "Religion", "dc": 12,
     "success": "A small shrine to the Light, set in the wall where a priest once taught. Its tablet only opens to the light: a shaft from the high window, and old mirrors to bring it round. Behind the tablet, the "
                "offerings of a hundred apprentices: copper, mostly, and a healing draught left for whoever would need "
                "it.",
     "fail": "A carved tablet of the Light. You say a quiet word, and leave it.",
     "money": 800, "item": 118},
    {"id": 708, "anchor": "gone:1746", "tell": "crate", "game": "tune", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A reagent-seller's crate by the inn, the jars long gone.",
     "found": "Wedged in the bottom: a battered songbook, not a reagent in sight.",
     "claim": "A Dark Iron songbook, of all things - drinking songs from the Grim Guzzler, deep in Blackrock. Someone "
              "has marked one: 'the one that makes them cry'. You hum it. It has a terrible, beautiful tune. Somebody "
              "has written in the margin: 'the old music-stone in the Mystic Ward knows it too.'",
     "money": 300, "flag": "grim_guzzler_song"},

    # ---- Tinker Town and the Hall of Explorers
    {"id": 709, "anchor": "gone:1741", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A quartermaster's crate near the tram tunnel, its lid prised open and put back.",
     "found": "The packing straw has been disturbed - and there's paper in it.",
     "claim": "A strip of parchment covered in letters arranged in a grid, with a word written above each column: a "
              "cipher key. Forsaken work, by the hand. Somebody dropped it in a hurry and hid it in the straw, meaning "
              "to come back.",
     "money": 400, "flag": "cipher_key"},
    {"id": 710, "anchor": "gone:32", "tell": "crate", "game": "maze", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "An engineer's supply crate, its lid stencilled with the Gnomeregan cog.",
     "found": "Most of it's been scavenged. A heavy jar is locked in a gnomish puzzle-tray - roll the ball to the catch.",
     "claim": "A jar of grey-green salve with a Gnomeregan infirmary label: 'For radiation sickness - apply liberally - "
              "DO NOT EAT'. There isn't much of it in Ironforge. You know a few gnomes who'd weep to see it.",
     "money": 300, "flag": "gnomish_salve"},
    {"id": 711, "anchor": "gone:1898", "tell": "plaque", "game": "runes", "kind": "active", "skill": "History", "dc": 14,
     "free": "Dwarf",
     "success": "A carved tablet from Uldaman, mounted on the library wall: the League never worked out how to read it. "
                "You do. Press the titan-runes in the order the earthen carved them and a stone tray slides out: on it, "
                "a disc of bronze no bigger than your palm, covered in runes that seem to move. A maker's key. Anything "
                "earthen would know it.",
     "free_text": "Earthen runes - your grandmother had a book of these. You read it like a nursery rhyme.",
     "fail": "Titan-runes. They sit there, refusing to make sense.",
     "money": 500, "flag": "titan_disc"},
    {"id": 712, "anchor": "gone:1888", "tell": "chest", "game": "shards", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A Reclaimers' field chest: brushes, little picks, labels, a practice tablet broken in five for students to fit back together, and the expedition notes of a League "
                "archaeologist - how to read strata, date a carving, tell a dwarf's work from an earthen's. They're "
                "clear and well written, and by the time you've read them through you see the halls around you "
                "differently. His dig-fund purse is tucked in the back.",
     "fail": "A chest of little tools and labels. You can't tell what half of them are for.",
     "money": 700, "grant": "History"},
    {"id": 713, "anchor": "gone:90499", "tell": "plaque", "game": "pipes", "kind": "active", "skill": "Religion", "dc": 11,
     "success": "A shrine-stone of the Earthen Ring, left by the shaman who kept it: a ring of carved elements round a hollow for offerings, and little channels cut to bring water from the font to it - their stones knocked askew. Set right, the water runs, the hollow drains, and the offerings are still in it. The elements, you feel, would rather you used them "
                "than left them for the Dark Irons.",
     "fail": "A stone with carvings of fire, water, earth and air. Pretty.",
     "money": 900},
    {"id": 714, "anchor": "gone:1883", "tell": "rubble", "game": "sticks", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "A heap of fallen beams and masonry from the Hall of Explorers' roof, never cleared. Underneath, crushed flat but "
                "intact: an explorer's pack, and in the pack a purse and a pouch of uncut gems from some far-off dig.",
     "fail": "Heavy stones. You shift a few and give up.",
     "money": 2800},

    # ---- the Mystic Ward and the Forlorn Cavern
    {"id": 715, "anchor": "gone:1809", "tell": "crate", "kind": "active", "skill": "Arcana", "dc": 13,
     "success": "A crate of reagents abandoned in the Forlorn Cavern - and under them, wrapped in black cloth, a page "
                "torn from a ritual book: a circle of binding stone, cast at the Great Forge's heart, with a name in "
                "the centre: MAGNI. Down the margin, the names of the acolytes who stood the circle. One or two of them "
                "you've seen preaching in this very cavern.",
     "fail": "Dried herbs and powders. Something in them makes your eyes water.",
     "money": 600, "flag": "ritual_page"},
    {"id": 716, "anchor": "gone:1761", "tell": "crystal", "game": "wards", "kind": "active", "skill": "Arcana", "dc": 13,
     "success": "A wand-seller's display of focusing crystals, left humming in their cradle. They're still lit: put every one out and the cradle unlocks: underneath, the seller's takings, and a vial of something restorative.",
     "fail": "Crystals hum at you. You hum back. Nothing happens.",
     "money": 2000, "item": 858},
    {"id": 717, "anchor": "gone:91631", "tell": "plaque", "game": "song", "hint": "grim_guzzler_song", "kind": "active",
     "skill": "Performance", "dc": 13,
     "success": "An old music-stone, carved before the War of the Three Hammers, when Bronzebeard and Dark Iron still "
                "sang the same songs. Sing it the old drinking song and it sings back - and the panel at its base "
                "slides open on the gift some long-dead minstrel left for whoever knew the tune.",
     "fail": "A stone carved with musical notes. You can't make them out.",
     "money": 3000},
    {"id": 718, "anchor": "gone:1768", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A gnome's fruit-cart crate, abandoned in the Mystic Ward, the fruit long gone to mush.",
     "found": "Under the rot, a cash-tin, sealed.",
     "claim": "The fruit-seller's takings - and, oddly, a pair of smith's gauntlets left in her keeping, still warm to the touch. She left in a hurry, the day the regent came.",
     "money": 1000, "item": 3472},

    # ---- the Military Ward
    {"id": 719, "anchor": "gone:89", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "The weapon master's own locker, behind the training racks - a guard captain's lock, three tumblers and "
                "a false gate. It takes a long time. Inside, oiled and wrapped, is a longsword in the Ironforge guard's "
                "pattern, its blade etched with the Bronzebeard anvil. It is a very good sword.",
     "fail": "A guard captain's lock. It was made to beat people exactly like you.",
     "money": 1000, "item": 2244},
    {"id": 720, "anchor": "gone:83128", "tell": "crate", "game": "crates", "kind": "active", "skill": "Insight", "dc": 12,
     "success": "A leather-collector's crate, still half full - and a note to her apprentice: 'Hide the money where the "
                "regent's men won't look. They never look at the dirty hides.' You shift the stacked bales of dirty hides until the one at the bottom comes free.",
     "fail": "A crate of stinking leather. You'd rather not dig through it.",
     "money": 1600},
    {"id": 721, "anchor": "gone:105", "tell": "rubble", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A loose stone in the wall by the Stonecutters' hall, chiselled out and put back. Behind it, the "
                "Defias' stash - stolen coin, wrapped in a stonemason's apron with the red bandana tucked inside.",
     "fail": "Old stonework. Very well laid. Nothing loose.",
     "money": 2200},
    {"id": 722, "anchor": "gone:1816", "tell": "crate", "game": "rats", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A pie-seller's crate in Tinker Town, the smell of old crust lingering.",
     "found": "One pie-tin is heavier than the others - and the rats of Tinker Town know it.",
     "claim": "The pie-seller's savings, baked into a pie-tin for safe keeping. Ingenious. Also a perfectly good pie.",
     "money": 800, "item": 3556},
]

REMOVE_CREATURES = []
