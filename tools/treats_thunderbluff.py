"""Thunder Bluff's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: "gone:<guid>" - where the stock NPCs the cleared-out city lost used to stand, on the rises (z > 90: the plains
below are Mulgore's), clear of the encounters and of the bank where the portal lands. Mesa tells: crates, chests,
bones, sun-cracked stones and runestones. Flags feed the conversations (dialogue_thunderbluff.py): hearth_carving
(224), stonehoof_hammer (225), white_feather (227), apothecary_recall (229), cenarion_seed (230), grimtotem_ledger
(232), kodo_carving (234) - and stillwind_totem, which takes one of the chieftain's lair actions away
(thunderbluff.LAIR). The Earth Mother's chant (959) is the air the wind-chimes (968) want. Four magic finds: a
medallion, a belt, moccasins and a talisman (MAGIC in make_treats_sql.py).
"""

TREATS = [
    # ---- the Hunter Rise
    {"id": 951, "anchor": "gone:26756", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "A hunter's drying rack, bones and hides - and caught on a splinter, a single tail-plume, long and "
                "perfectly white: a plainstrider's, from a beast nobody on the rise has ever brought down. Under the "
                "rack, a hunter's tally-book, years of notes on tracking. You read it through.",
     "fail": "Bones and old hides. Whatever hunted here, it's long gone.",
     "money": 1500, "flag": "white_feather", "grant": "Survival"},
    {"id": 952, "anchor": "gone:204945", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A fletcher's crate by the training ground, arrows sticking out of the straw.",
     "found": "Most are practice shafts. Five are not.",
     "claim": "Five arrows with heads of blue ice that never melts - a tauren hunter's answer to things too fast to "
              "catch. Arrows of ice.",
     "money": 700, "item": 2517, "count": 5},
    {"id": 953, "anchor": "gone:137650", "tell": "chest", "game": "dial", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A battlemaster's dial-locked chest, abandoned when the city emptied. Under the old banners, the pay for a whole "
                "company of braves, never handed out.",
     "fail": "Banners and old orders. Nothing worth taking.",
     "money": 3200},

    # ---- the central rise
    {"id": 954, "anchor": "gone:420036", "tell": "dustrocks", "game": "sift", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A cairn of sun-cracked stones at the edge of the central rise.",
     "found": "Something small and carved, half buried in the sand drifted between the stones.",
     "claim": "Sifted out of the sand: a little carved hearthstone, the kind tauren children make for their mothers, with a name scratched "
              "into the bottom: 'Pala'. It's been out here in the wind a long, long time.",
     "money": 600, "flag": "hearth_carving"},
    {"id": 955, "anchor": "gone:26617", "tell": "crate", "game": "pry", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A weaponsmith's crate, nailed shut. You lever the nails out. Under the spearheads: an old forge "
                "hammer, the haft worn smooth by generations of hands, the head stamped with the Stonehoof mark.",
     "fail": "The nails hold. Tauren nails always do.",
     "money": 1200, "flag": "stonehoof_hammer"},
    {"id": 956, "anchor": "gone:12881", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "An Argent Dawn courier's strongbox, left behind when the Dawn's people fled the rise. Inside: "
                "dispatches, a purse, and a scout's medallion on a leather thong, worn by someone who walked a very "
                "long way and noticed everything on the road.",
     "fail": "The Dawn's locks are blessed, or stubborn. This one wins.",
     "money": 1500, "item": 19535},
    {"id": 957, "anchor": "gone:26569", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "An armour merchant's crate, mail rings spilling out of it.",
     "found": "Tucked among the rings: two stoppered flasks.",
     "claim": "Two Elixirs of Vigour - the merchant's own, for the long days at the stall. They put something like a "
              "second wind into you.",
     "money": 800, "item": 3825, "count": 2},
    {"id": 958, "anchor": "gone:26621", "tell": "cart", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A miner's barrow, loaded with ore and blasting gear.",
     "found": "Under the ore, wrapped in oilcloth: two clay pots.",
     "claim": "Two pots of smokepowder, the miners' blasting charge. Throw one and stand well back.",
     "money": 900, "item": 10562, "count": 2},
    {"id": 959, "anchor": "gone:24933", "tell": "dust_rune", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A runestone outside a sage's lodge, carved with the Earth Mother's symbols.",
     "found": "Under the symbols, cut more lightly: a line of music.",
     "claim": "The Earth Mother's chant, the one the tauren sing at dawn - four slow notes, rising like the sun. You "
              "hum it. Someone has written beside it: 'the wind-chimes on the Elder Rise still remember'.",
     "money": 500, "flag": "earthmother_chant"},

    # ---- the eastern rise
    {"id": 960, "anchor": "gone:26624", "tell": "chest", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A leatherworker's chest with a false bottom. In it, wrapped in soft hide: a belt of kodo leather, "
                "stitched with the old patterns that are meant to make the wearer hard to bring down, and the "
                "leatherworker's savings.",
     "fail": "Hides and thread. Good work, nothing more.",
     "money": 1400, "item": 19089},
    {"id": 961, "anchor": "gone:26626", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A crate of offcuts and whittling scraps by a leatherworker's bench.",
     "found": "Among the scraps, something carved by a child.",
     "claim": "A little kodo calf, whittled by a child's knife, the legs uneven. On the belly, cut carefully: 'For "
              "father - B.'",
     "money": 500, "flag": "kodo_carving"},
    {"id": 962, "anchor": "gone:26636", "tell": "crate", "game": "scales", "kind": "passive", "skill": "Perception", "dc": 10,
     "look": "A fruit seller's crate, the fruit long gone.",
     "found": "Her scale is still on the crate, a sealed weight in one pan - and the coin-box under it only opens when the pans hang level.",
     "claim": "A fruit seller's takings, forgotten in the hurry.",
     "money": 1500},
    {"id": 963, "anchor": "gone:26632", "tell": "chest", "game": "pairs", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "A herbalist's chest of pressed plants, each with its name and use in a careful hand - a lifetime's "
                "learning of the plains' green things. You match each pressed leaf to its label, one by one, and most of it stays with you.",
     "fail": "Dried leaves. You can't tell one from another.",
     "money": 1000, "grant": "Nature"},
    {"id": 964, "anchor": "gone:26631", "tell": "dust_rune", "game": "runes", "kind": "active", "skill": "Arcana",
     "dc": 13,
     "success": "An enchanter's runestone. The runes light in the right order, and a little niche opens in its "
                "base: a pair of soft moccasins, enchanted so the wind can't knock you down and the ground goes "
                "quickly under you.",
     "fail": "The runes stay dark.",
     "money": 1500, "item": 10786},
    {"id": 965, "anchor": "gone:26628", "tell": "chest", "game": "pour", "kind": "active", "skill": "Sleight of Hand",
     "dc": 12,
     "success": "An alchemist's case, its catch a balance of three glass vials: fill each to its mark and it lets go. Inside, padded in wool, the master's best: an Elixir of Clarity, and her "
                "purse.",
     "fail": "The lock is stiff and the case is heavy.",
     "money": 1200, "item": 13454},
    {"id": 966, "anchor": "gone:24703", "tell": "crystal", "game": "tune", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A cluster of spirit-stones at the rise's edge, humming in the wind.",
     "found": "Two of the stones have come loose. They'd sing true, if somebody tuned them.",
     "claim": "Two spirit-stones, tuned true at last, and the offerings left beneath them.",
     "money": 2500},

    # ---- the Elder Rise and the Spirit Rise
    {"id": 967, "anchor": "gone:26659", "tell": "chest", "game": "stars", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A strongbox hidden under one of the Elder Rise's boards - which one is marked only on an old star chart pinned beside them. Inside, a ledger in a crabbed old hand: "
                "letters to every Grimtotem warband from Stonetalon to Feralas, and one date, underlined three times - "
                "'the night the old bull falls'. Signed with a black totem.",
     "fail": "Loose boards and dust.",
     "money": 2000, "flag": "grimtotem_ledger"},
    {"id": 968, "anchor": "gone:94815", "tell": "dust_rune", "game": "song", "hint": "earthmother_chant",
     "kind": "active", "skill": "Performance", "dc": 14,
     "success": "Wind-chimes of bone and stone, hung on a post at the Elder Rise's edge. Struck in the right order "
                "they ring out the Earth Mother's chant - and the post's hollow base opens. Inside, a totem carved "
                "with the four winds asleep: the stillwind totem, that the shamans set out when the gales off the mesa "
                "grow too strong. And a talisman of the same stone, cool and quiet.",
     "fail": "The chimes clatter, tuneless, and the post stays shut.",
     "money": 2500, "item": 19588, "flag": "stillwind_totem"},
    {"id": 969, "anchor": "gone:125643", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A courier's satchel in the caves under the Spirit Rise. Inside, a letter sealed with the Royal "
                "Apothecary Society's mark, addressed to 'Apothecary Zamah, Thunder Bluff': her recall, signed by the "
                "Master Apothecary himself. It never reached her.",
     "fail": "An empty satchel.",
     "money": 1400, "flag": "apothecary_recall"},
    {"id": 970, "anchor": "gone:26775", "tell": "bones", "game": "dive", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Bones and feathers by the Pools of Vision, laid out like an offering.",
     "found": "Something that glints silver has rolled from them into the pool - on the bottom, out of an arm's reach.",
     "claim": "A silver-skinned acorn from the Moonglade, still faintly warm with its magic - a gift of the Cenarion "
              "Circle, left here as an offering to the spirits.",
     "money": 800, "flag": "cenarion_seed"},

    # ---- the high rise
    {"id": 971, "anchor": "gone:26647", "tell": "crate", "game": "climb", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A crate fallen from the high rise, caught on a ledge below its edge.",
     "found": "Wrapped in a blanket, something squat and red. It's a long climb down to it.",
     "claim": "A Potion of Superior Healing, the kind the Honor Guard carry. Someone forgot theirs.",
     "money": 900, "item": 1710},
    {"id": 972, "anchor": "gone:26649", "tell": "chest", "game": "cipher", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A cook's spice chest with a very good lettered clasp. Under the spices, someone's secret: three arrows with "
                "black heads, the kind the hunters keep for the beasts that don't die - Arrows of Slaying - and a "
                "fat purse.",
     "fail": "The lock defeats you. It smells wonderful, though.",
     "money": 3000, "item": 2103, "count": 3},
]
