"""Arathi Highlands' treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in
treats_coldridge.py.

Anchors: the zone's stripped spawn points away from Refuge Pointe and Hammerfall, on dry ground and clear of the
encounters. Flags feed the Arathi conversations (dialogue_arathi.py): fetish (75), tin_crown (77), syndicate_letter
(78), wanted_poster (79), trollbane_signet (81), echo_horn (82), binding_rune (85); highland_air (424) is the air the
standing stone (416) wants. Grassland and old ruins: the mossy stone and rune tells.
"""

TREATS = [
    # ---- the south: Stromgarde's hinterland and the troll hills
    {"id": 401, "anchor": "camp:11927", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A strider's carcass, brought down and left half eaten - by something that kills for sport. The "
                "rider's saddlebag lies trampled in the grass a little way off. The strider's owner, wisely, ran.",
     "fail": "Long bones and a great deal of feathers. Something big fed here, and might come back.",
     "money": 1400},
    {"id": 402, "anchor": "go:203882", "tell": "mossrocks", "game": "geode", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A spill of grey stones at the foot of a crag, green with lichen.",
     "found": "One of them is too round, and rings hollow when your boot nudges it.",
     "claim": "A geode the size of a loaf, cracked clean in two: violet points inside, packed like teeth. The "
              "gem-cutters of Refuge Pointe still pay highland prices.",
     "money": 2800},
    {"id": 403, "anchor": "camp:11823", "tell": "skulls", "game": "drum", "kind": "active", "skill": "Religion", "dc": 13,
     "success": "A Witherbark shrine: skulls on stakes, painted with red clay, round a hollow stump with a witch doctor's drum on it. Beat the shrine's rhythm and the stump's lid lifts. In the stump, "
                "wrapped in a strip of hide, is a fetish of bone and bark and feathers, sticky with old offerings - "
                "the mark of the tribe's witch doctor, left here to draw power from the spirits. Without it, a "
                "Witherbark doctor is just a troll in a mask.",
     "fail": "Painted skulls on stakes. They seem to be looking at you. You'd rather they didn't.",
     "money": 900, "flag": "fetish"},
    {"id": 404, "anchor": "camp:14663", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "An iron-bound strongbox, dented all over where something tried to open it with a rock. The lock is "
                "simple, once you're not an ogre. Inside, among a few coins and a great many pretty pebbles, lies a "
                "crown: tin, bent, set with bits of coloured glass - a mummer's prop from some travelling show. The "
                "ogres clearly couldn't open the box. They clearly very much wanted to.",
     "fail": "The lock is jammed with grit and ogre spit. It doesn't budge.",
     "money": 1200, "flag": "tin_crown"},
    {"id": 405, "anchor": "go:203650", "tell": "moss_rune", "game": "runes", "kind": "active", "skill": "History",
     "dc": 13, "free": "Human",
     "success": "A mile-stone of the old Arathorian road, the king's sun on its face. The carved sequence under it "
                "isn't a distance - it's a muster-cache's lock, from the Troll Wars. Press the signs in the order "
                "the old soldiers learned them, and a stone drawer slides out: a soldier's last pay, never collected.",
     "free_text": "The signs of the old kingdom's muster. Your grandmother taught you this rhyme.",
     "fail": "An old road-stone. The carvings are worn and you can't make them mean anything.",
     "money": 3200},
    {"id": 406, "anchor": "camp:11466", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A scatter of bleached bones on a sunny rock, picked spotless by buzzards.",
     "found": "Something under the ribcage catches the light.",
     "claim": "A traveller's purse, the leather gone hard as wood, and a healing draught still sealed in wax. The "
              "buzzards had no use for either.",
     "money": 800, "item": 118},
    {"id": 407, "anchor": "go:203632", "tell": "campfire", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A hunters' fire, abandoned in a hurry - the spit still across it, the pot knocked over. Under a flat "
                "stone by the ashes, where hunters keep what they don't want to carry, a twist of cloth with coins in it, and a battered highland warhelm.",
     "fail": "Ashes and a spit. Whoever cooked here left in a hurry and took everything.",
     "money": 1100, "item": 3392},
    {"id": 408, "anchor": "go:203906", "tell": "mossrocks", "game": "dig", "kind": "active", "skill": "Survival",
     "dc": 14,
     "success": "A cairn over a shallow grave - and the grave has been dug and filled again, more than once, by "
                "someone who kept coming back for what was in it. Under the last layer, a strongbox of a smuggler's "
                "takings, and a note: 'The rest at the Pointe. Tell no one. - J.'",
     "fail": "Heavy stones on hard ground. You move a few, and stop when your back complains.",
     "money": 3500},

    # ---- Stromgarde and the west
    {"id": 409, "anchor": "camp:14611", "tell": "chest", "game": "sticks", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A noble's travelling-chest under a heap of fallen beams in the outer ward, its crest scraped off - but not "
                "well enough: the Trollbane boar is still there under the scratches. The chest is empty save for a "
                "false bottom, and under that a velvet pouch, and in the pouch a heavy gold signet. The boar again. "
                "Somebody from the royal house went to a lot of trouble to hide this before the keep fell.",
     "fail": "A smashed chest under a beam. Looters got here long ago.",
     "money": 2000, "flag": "trollbane_signet"},
    {"id": 411, "anchor": "camp:14550", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A heap of skulls - sheep, mostly, and one or two you'd rather not name - outside an ogre's lean-to.",
     "found": "The biggest skull has had its eye-holes stuffed with something shiny.",
     "claim": "Coins. Lots of small coins, wedged in the sockets: an ogre's idea of decoration, or a bank. Either "
              "way, it's yours now.",
     "money": 1800},
    {"id": 412, "anchor": "camp:11250", "tell": "campfire", "game": "dye", "kind": "active", "skill": "Nature", "dc": 11,
     "success": "A herb-gatherer's fire, with drying racks round it. Most of the herbs have blown away. Her dye-pots are still by the fire, and a box on the rack is sealed with a dyer's swatch - match it and the seal lifts. Inside, forgotten: a pair of wristguards studded with thorn-spikes, for keeping wolves off while you work.",
     "fail": "A ring of stones and a smell of burnt leaves.",
     "item": 6550, "count": 2},
    {"id": 413, "anchor": "go:203791", "tell": "mossrocks", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Moss-grown stones on a rise, the remains of a shepherd's hut wall.",
     "found": "One stone near the corner sits a fraction proud of the rest.",
     "claim": "The shepherd's savings, in a clay pot behind the stone. They're long gone, and so are their sheep - "
              "the hills are full of things that eat both.",
     "money": 2400},
    {"id": 414, "anchor": "camp:11306", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 12,
     "success": "A Stromgarde soldier, years dead, still in the remains of his tabard. The arrow that killed him is "
                "Witherbark. His kit is mostly rot, but his mace is sound - black iron, and it rings like a funeral bell when you lift it. You say a few words over him before you take it.",
     "fail": "Old bones in a rusted helm. Whatever he carried has gone to rust too.",
     "money": 600, "item": 4948},

    # ---- the middle highlands and the roads
    {"id": 415, "anchor": "camp:13373", "tell": "cart", "game": "cipher", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Syndicate courier's cart, overturned - the driver gone, the horse gone, the strongbox smashed. "
                "But couriers keep the important things in the seat-cushion. Sewn inside it, a letter-case with a lettered clasp, and in that a letter in a careful hand to someone in the Syndicate, about an ogre they are 'educating': how much gold he pays, how "
                "little he's learning, and how they mean to be rid of him once Stromgarde is theirs. The ogre is "
                "named. He would not like what he's called.",
     "fail": "An overturned cart. The strongbox is matchwood and empty.",
     "money": 1500, "flag": "syndicate_letter"},
    {"id": 416, "anchor": "camp:11940", "tell": "moss_rune", "game": "song", "hint": "highland_air", "kind": "active",
     "skill": "Arcana", "dc": 13,
     "success": "A standing stone on the hilltop, with a groove spiralling round it from the ground to the crown. "
                "The old highland folk made these to keep their treasures: the stone opens for the song it was carved "
                "to - one every Arathi child once knew. Sing it true, and a slab in the base swings out.",
     "fail": "A tall stone with a spiral groove. The wind hums in it, tunelessly.",
     "money": 1500, "item": 1462},
    {"id": 418, "anchor": "camp:12021", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A Syndicate dead-drop: a black chest chained to a boulder, with a combination dial that is far too good for an honest box. It takes you a long time. Inside, wrapped in oiled cloth, is a sword - a fine, straight "
                "Stromgarde blade, taken from a dead knight and waiting for a buyer. The fence won't be getting it.",
     "fail": "The lock is a Gilnean three-tumbler and it beats you. The pick bends.",
     "money": 1000, "item": 1265},
    {"id": 419, "anchor": "go:203831", "tell": "moss_rune", "game": "wards", "kind": "active", "skill": "Arcana",
     "dc": 13,
     "success": "One of the Shadowmages' marker-stones, from when Dalaran's cast-offs had their towers in these "
                "hills. Its sigils still burn; put every one out and a little stone falls out of a socket in its face: a "
                "rune of binding, carved with a mark for 'close' on one side and 'open' on the other. It is the key "
                "to one of their circles. Which way you set it is up to you.",
     "fail": "Sigils on an old stone. They prickle under your fingers and don't do anything.",
     "money": 800, "flag": "binding_rune"},
    {"id": 420, "anchor": "camp:12038", "tell": "cart", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A Refuge Pointe patrol's wagon, burned out by the roadside.",
     "found": "A tube of oiled leather has rolled under the axle, out of the fire.",
     "claim": "Wanted posters, a dozen, still crisp: a Syndicate highwayman with a crossbow and a pleasant smile, "
              "and a large reward in red ink. The patrol was putting them up. Someone stopped them.",
     "money": 500, "flag": "wanted_poster"},
    {"id": 421, "anchor": "camp:11536", "tell": "campfire", "kind": "active", "skill": "Survival", "dc": 12,
     "success": "A deserter's camp: a fire pit dug in, so it couldn't be seen, and a bedroll under a rock. Whoever "
                "it was, they kept their coin in their boot. They left in their bare feet.",
     "fail": "A pit with ash in it. You don't find anything else.",
     "money": 1600},
    {"id": 422, "anchor": "camp:14716", "tell": "crate", "game": "knots", "kind": "active", "skill": "Animal Handling", "dc": 12,
     "success": "A strider's nest, built out of a smashed supply crate and an astonishing amount of string. The "
                "bird is out. Its eggs are not, and it does not appreciate you. You talk it down from a hiss to a "
                "grumble, slowly, and it lets you lift out the one thing in the nest that isn't an egg: a tin of "
                "coins it stole off a cart for the shine.",
     "fail": "The strider comes back, sees you, and you leave at speed.",
     "money": 1900},
    {"id": 424, "anchor": "camp:11713", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A broken crate at the edge of the Dabyrie fields, spilling straw.",
     "found": "Something wooden and curved is tangled in the straw - not part of the crate.",
     "claim": "A shepherd's whistle-pipe, the old highland kind, with a scrap of paper tied round it: the fingering "
              "for 'The Thoradin Air', the song every Arathi child learned before the kingdom fell. You try it. "
              "It's lovely. The paper adds, in another hand: 'The old ones still open for it.'",
     "money": 300, "flag": "highland_air"},

    # ---- the east: Drywhisker country and the Shadowmage hills
    {"id": 425, "anchor": "camp:11598", "tell": "mossrocks", "game": "dig", "kind": "active", "skill": "History",
     "dc": 13, "free": "Dwarf",
     "success": "A collapsed dwarven air-shaft, from a hall older than the kingdom. In the rubble at its foot, a "
                "signal-horn of the old delvers - a long curl of bronze with the mouth flared like a lily. They used "
                "these to call each other through the deep halls. The halls are still down there, and a horn like "
                "this would sound in them like the mountain itself.",
     "free_text": "A delvers' shaft - your people dug this. You know exactly where they'd hang the horn.",
     "fail": "Fallen stones and a draught from somewhere below. You can't shift enough of it.",
     "money": 900, "flag": "echo_horn"},
    {"id": 427, "anchor": "camp:11462", "tell": "bones", "kind": "active", "skill": "Animal Handling", "dc": 11,
     "success": "A strider herder's camp, long cold, and the herder's crook leaning on a rock with her notes tied to "
                "it: how to tell a strider's temper from its neck, how to calm it, what it eats. They're good notes. "
                "You read them twice and find you remember them. Wrapped up with them is her pay.",
     "fail": "Bones of a big bird, and an old crook. Somebody's flock, once.",
     "money": 700, "grant": "Animal Handling"},
    {"id": 428, "anchor": "go:203759", "tell": "chest", "game": "wire", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A Shadowmage's coffer, sunk in the hillside below their old tower. The trap on the lid is a groove of live glyph-wire that would have cost you your eyebrows; you guide a probe down it to the latch behind. Inside: a purse of old Dalaran coin, still bright, and a hunter's ring carved with running stags.",
     "fail": "A stone box with a symbol on the lid. You decide, on reflection, not to touch it.",
     "money": 3800, "item": 11965},
    {"id": 429, "anchor": "camp:11249", "tell": "campfire", "game": "scales", "kind": "active", "skill": "Insight", "dc": 11,
     "success": "Two sets of bedrolls by a fire, one on each side - and a line scratched in the dirt between. Two "
                "partners who fell out over the share. Their scale is still on the stone, and the share-box under it only opens when the pans hang level. One left in a temper and forgot his half of the purse. The other had already gone.",
     "fail": "A fire and two bedrolls. Nobody came back for them.",
     "money": 1700},
]

REMOVE_CREATURES = []
