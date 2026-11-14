"""Elwynn Forest's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in
treats_coldridge.py.

Anchors: stripped stock spawn points ("go:", "camp:") in the forest, away from Goldshire, the other villages and the
encounters; Stormwind City is cut out of the box. A green, wet forest, so the tells are moss-grown stones, weathered
runestones, chests, crates, cold campfires and bones. Flags feed Elwynn's conversations (dialogue_elwynn.py):
big_candle (191), riverpaw_totem (193), murloc_charm (196), defias_orders (197), azora_seal (199), vineyard_deed (204).
The shepherd's air (916) is the tune the singing stone (922) wants. Magic: the kobolds' excavation pick (904) and the
gnolls' punisher (901).
"""

TREATS = [
    # ---- the western edge: Hogger's woods, Westbrook, Fargodeep
    {"id": 901, "anchor": "go:34032", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A farmer's strongbox, dragged off by gnolls and dumped when it wouldn't open. You manage what they "
                "couldn't. Inside: the farm's savings - and wrapped in sacking, a gnoll's spiked mace taken off a "
                "dead raider, heavy and wicked and very well balanced. And under it all, a skull-and-feather totem, "
                "old and mended many times: the Riverpaw's own, from before Hogger.",
     "fail": "The lock has beaten gnolls. It beats you too.",
     "money": 1400, "item": 1214, "flag": "riverpaw_totem"},
    {"id": 902, "anchor": "go:26865", "tell": "chest", "game": "dial", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A peddler's chest, abandoned at the forest's edge when the gnolls came. Most of the stock is "
                "ruined. The cash box isn't, and its dial still turns.",
     "fail": "Rain-swollen wood and ruined ribbons.",
     "money": 1100},
    {"id": 903, "anchor": "go:30950", "tell": "chest", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A miner's chest, deep in Fargodeep, from before the kobolds took the mine.",
     "found": "Under the old tools, wrapped in oilcloth, something white.",
     "claim": "A candle. A real Goldshire candle - fat, white, never lit, the kind the miners kept for emergencies. "
              "To a kobold, this is worth more than gold. You can think of a kobold or two who'd agree.",
     "money": 500, "flag": "big_candle"},
    {"id": 904, "anchor": "go:32466", "tell": "chest", "game": "forge", "kind": "active", "skill": "Sleight of Hand",
     "dc": 14,
     "success": "A foreman's strongbox at the bottom of Fargodeep, its lock drowned in candle-wax. Warmed soft, it gives. Inside, the "
                "mine's last payroll - and the foreman's own pick, steel-headed and keen, far too good for a kobold.",
     "fail": "Candle-wax in the lock. Kobolds.",
     "money": 1300, "item": 778},
    {"id": 905, "anchor": "go:29275", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 11,
     "success": "A quartermaster's barrel near the Westbrook garrison, half full of rainwater. At the bottom, in a "
                "sealed tin, a soldier's back pay.",
     "fail": "Rainwater and a drowned spider.",
     "money": 900},

    # ---- the middle forest: Crystal Lake, the Tower of Azora, the hills
    {"id": 906, "anchor": "camp:80742", "tell": "campfire", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Defias campfire, cold, and the camp struck in a hurry. In the ashes, half burned, a sheet of "
                "orders in VanCleef's own hand: collectors to be 'retired' for theft from the Brotherhood. The first "
                "name on the list is Morgaine's.",
     "fail": "Ash and bones and a red bandana.",
     "money": 600, "flag": "defias_orders"},
    {"id": 907, "anchor": "camp:80704", "tell": "moss_rune", "game": "runes", "kind": "active", "skill": "History",
     "dc": 13,
     "success": "A weathered runestone from the days of the Arathi kings, older than Stormwind. The old words still "
                "read true, and the stone's hollow keeps an old offering: silver, black with age.",
     "fail": "Moss and weathered carving. The words won't come.",
     "money": 1500},
    {"id": 908, "anchor": "camp:80919", "tell": "crystal", "game": "wards", "kind": "active", "skill": "Arcana",
     "dc": 13,
     "success": "A cluster of humming crystals in the wood below the Tower of Azora - a ward-marker, set by "
                "Theocritus's apprentices. Its glyphs still burn; put them out and, tucked in its heart: a wax seal of the Tower, and a letter, never sent, "
                "to two apprentices who left: 'Come home. All is forgiven. Bring the good teapot.'",
     "fail": "The crystals hum, and you get a headache.",
     "money": 700, "flag": "azora_seal"},
    {"id": 909, "anchor": "camp:79625", "tell": "mossrocks", "game": "dive", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A cairn of moss-grown stones on the shore of Crystal Lake, arranged with care.",
     "found": "The stones are a murloc shrine. Its offering has been knocked into the lake: you can see it glint on the bottom.",
     "claim": "A fin-charm: shells and river-pearls braided on a cord of weed, sacred to somebody. Murlocs left it "
              "here. Murlocs would want it back, very much.",
     "money": 300, "flag": "murloc_charm"},
    {"id": 910, "anchor": "go:26978", "tell": "chest", "game": "tune", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A shepherd's chest on the lake shore, his crook leaning against it.",
     "found": "Inside, under the blanket, a wooden pipe and a scrap of written music.",
     "claim": "A shepherd's air - the tune Elwynn's shepherds whistle to bring the flock home. You try it on the pipe. "
              "It's an old, sweet, lilting thing. In the margin: 'the singing stone by Goldshire knows it'.",
     "money": 400, "flag": "shepherds_air"},
    {"id": 911, "anchor": "go:32752", "tell": "crate", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A hunter's crate in the hills, his traps neatly stowed. A purse for the season's pelts.",
     "fail": "Traps. You nearly lose a finger.",
     "money": 1000},
    {"id": 912, "anchor": "camp:80422", "tell": "bones", "game": "knots", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Old bones under a spider-web tangle - a deer, long ago. Tangled in the web with it - and only picked free strand by strand - a thick leather girdle - lost by whoever tried to wrestle the spider, by the look of it.",
     "fail": "Bones and webs. You back away from the webs.",
     "money": 500, "item": 6558, "grant": "Nature"},
    {"id": 913, "anchor": "go:26814", "tell": "chest", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A traveller's chest, robbed and dumped by the road. The robbers missed the double bottom.",
     "fail": "Empty. Robbed, and robbed thoroughly.",
     "money": 1200},
    {"id": 914, "anchor": "go:206649", "tell": "mossrocks", "game": "geode", "kind": "active", "skill": "Athletics",
     "dc": 12,
     "success": "A heap of moss-grown stones over an old copper seam. You crack the biggest open: a geode, glittering "
                "inside, worth a good deal to a Goldshire jeweller.",
     "fail": "The stones won't crack. Your hands will.",
     "money": 1400},

    # ---- the south: Brackwell, the Prowlers, Eastvale
    {"id": 915, "anchor": "go:31106", "tell": "crate", "game": "dig", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "Between the pumpkin rows at Brackwell, freshly turned earth. Somebody buried a crock here - the "
                "farmer's savings, hidden from the Defias. The farmer never came back for it.",
     "fail": "Pumpkins. Lots of pumpkins.",
     "money": 1300},
    {"id": 916, "anchor": "go:85756", "tell": "chest", "game": "pry", "kind": "active", "skill": "Sleight of Hand",
     "dc": 12,
     "success": "A farmhand's chest behind the Brackwell barn, nailed shut against his brothers. Wages, and a bottle of pumpkin wine.",
     "fail": "The lock's rusted solid.",
     "money": 1000},
    {"id": 917, "anchor": "go:26916", "tell": "chest", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A chest half sunk in the mud beside the southern road.",
     "found": "Something glints in the mud beside it.",
     "claim": "A purse that fell off a Defias cart, and the cart never stopped for it.",
     "money": 1100},
    {"id": 918, "anchor": "camp:81230", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "A prowler's trail, and at the end of it the den, empty now - and among the old bones, a lost traveller's pack, his purse still in "
                "it.",
     "fail": "Bones. Wolf-gnawed bones. You don't stay.",
     "money": 1200},
    {"id": 919, "anchor": "go:30718", "tell": "cart", "game": "sticks", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A broken lumber cart at the Eastvale camp, its axle snapped. Lifting the spilled lumber off it one log at a time, you find the strongbox "
                "the carter hid underneath - the camp's wages.",
     "fail": "It's a very heavy cart.",
     "money": 1500},
    {"id": 920, "anchor": "camp:80903", "tell": "campfire", "kind": "active", "skill": "Investigation", "dc": 11,
     "success": "A drover's cold campfire. He left in a hurry, and left his purse in his bedroll.",
     "fail": "Ash, and a burnt sausage.",
     "money": 900},
    {"id": 921, "anchor": "camp:80951", "tell": "mossrocks", "game": "sift", "kind": "active", "skill": "Athletics",
     "dc": 13,
     "success": "Kobold spoil-heap stones near Jasperlode. Sifted through, the spoil gives up one stone that rings hollow - a geode the kobolds threw out "
                "because it had no candle in it.",
     "fail": "Rocks. Kobold-chewed rocks.",
     "money": 1300},

    # ---- the north: Goldshire's woods, the vineyards, the eastern streams
    {"id": 922, "anchor": "camp:80380", "tell": "moss_rune", "game": "song", "hint": "shepherds_air", "kind": "active",
     "skill": "Performance", "dc": 15,
     "success": "An old standing stone in the woods by Goldshire, hollowed by wind. Whistle the shepherd's air into "
                "it and it whistles back, every note - and the moss falls away from a niche in its side, where the "
                "shepherds of a hundred years have left their thanks.",
     "fail": "The stone is silent. It wants a tune, and not just any tune.",
     "money": 1800, "item": 1406},
    {"id": 923, "anchor": "go:26767", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A crate of stolen books dumped behind the Northshire vineyard.",
     "found": "Most are prayer books. One is a ledger, with a deed tucked in it.",
     "claim": "The vineyard's deed, under the Abbey's seal, made over to the old vintner's daughter. The Brotherhood "
              "told her she'd lost it. She didn't. Somebody would very much like to see this.",
     "money": 400, "flag": "vineyard_deed"},
    {"id": 924, "anchor": "go:27000", "tell": "chest", "game": "wire", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A rogue wizard's chest in the woods, sealed with a groove of biting ward-wire round the catch. Past it: a spell-seller's takings, and a pair of boots that feel lighter than air.",
     "fail": "The ward bites. You let go.",
     "money": 2000, "item": 6537},
    {"id": 925, "anchor": "go:26994", "tell": "crate", "game": "crates", "kind": "active", "skill": "Investigation", "dc": 11,
     "success": "Supply crates dropped by the Riverpaw on the eastern road, piled every which way. Slid apart, the one at the bottom holds stolen goods - including a merchant's "
                "purse.",
     "fail": "Gnoll-chewed straw.",
     "money": 1000},
    {"id": 926, "anchor": "camp:81300", "tell": "bones", "game": "pan", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "Fish bones and broken spears where the Stone Cairn murlocs feast. Washed out of the midden in the lake shallows - the murlocs' hoard: rings, buttons, coins, every shiny thing they've taken from a fisherman for years.",
     "fail": "Fish bones. The smell follows you for an hour.",
     "money": 2200},
]
