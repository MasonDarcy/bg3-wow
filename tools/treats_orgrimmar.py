"""Orgrimmar's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: "gone:<guid>" - where the stock NPCs the cleared-out city lost used to stand, inside the walls (x > 1550),
clear of the encounters and of the bank where the portal lands. Red-rock tells: crates, chests, bones, skulls,
sun-cracked stones and runestones. Flags feed the conversations (dialogue_orgrimmar.py): runthak_medal (238),
orphan_doll (239), burning_blade_sigil (240), darkspear_mask (243), fordring_letter (246), hellscream_pendant (248),
spirit_totem (249) - and earthmother_stone, which takes one of the Warchief's lair actions away (orgrimmar.LAIR). The
Warsong dirge (985) is the air the war-drum (997) wants. Four magic finds: a belt, a hide belt, a pendant and a fetish
(MAGIC in make_treats_sql.py).
"""

TREATS = [
    # ---- the Valley of Strength
    {"id": 976, "anchor": "gone:4652", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 10,
     "look": "An armour seller's crate in the Valley of Strength, empty but for straw.",
     "found": "A purse is caught in the straw at the bottom.",
     "claim": "An armour seller's takings, forgotten in the rush when the city emptied.",
     "money": 1500},
    {"id": 977, "anchor": "gone:707", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A crate of lost things behind the inn - left-behind cloaks, a broken lantern, a single boot.",
     "found": "Under the cloaks, something small and soft.",
     "claim": "A rag doll with button eyes and a tiny wooden axe sewn to its hand. Stitched on its back, in a "
              "child's clumsy thread: 'GROMMY'. Somebody small is missing this very badly.",
     "money": 400, "flag": "orphan_doll"},
    {"id": 978, "anchor": "gone:54742", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A merchant's crate on the inn steps, stamped with a flame.",
     "found": "Packed in sand inside: two flasks, cool to the touch.",
     "claim": "Two Elixirs of Fire Ward. Orgrimmar's merchants keep them for the summer, and for the Cleft.",
     "money": 800, "item": 6373, "count": 2},
    {"id": 979, "anchor": "gone:83159", "tell": "chest", "game": "pairs", "kind": "active", "skill": "Insight", "dc": 12,
     "success": "A healer's chest, and inside, between the bandages, the healer's notebook: not remedies, but faces - "
                "how a grunt looks when he's hiding a wound, how a liar holds her hands, how grief sits in the "
                "shoulders. Years of watching people. You match its sketches to their tells, page by page, and you start to see it too.",
     "fail": "Bandages and salves. Nothing you can make sense of.",
     "money": 1200, "grant": "Insight"},
    {"id": 980, "anchor": "gone:3475", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Old bones and a rusted helm under a staff merchant's awning.",
     "found": "Something iron glints among the bones.",
     "claim": "An old campaign medal on a rotten ribbon: the Horde crest, and on the back, 'Runthak - Hillsbrad'. "
              "It's been lying here for a very long time.",
     "money": 600, "flag": "runthak_medal"},
    {"id": 981, "anchor": "gone:125688", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "A quartermaster's footlocker, locked tight. Inside, confiscated goods: a cutpurse's belt with a dozen "
                "hidden pockets, sewn so cleverly the pockets never bulge, and a purse that was certainly not the "
                "quartermaster's.",
     "fail": "Good iron and a good lock.",
     "money": 1500, "item": 18505},
    {"id": 982, "anchor": "gone:4656", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "The auction house's strongbox, on a combination dial cut for a goblin's patience. Unclaimed sales, three months of them.",
     "fail": "Goblin locks. You'd need a goblin.",
     "money": 4500},

    # ---- the Drag and the Cleft
    {"id": 983, "anchor": "gone:6494", "tell": "crate", "game": "sling", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A scout's kit bag on a ledge above the Drag.",
     "found": "It's too high to reach, but a stone or two would knock it down. Five arrows rattle inside.",
     "claim": "Five arrows whose heads are little glass vials of acid. The scouts call them armour-eaters.",
     "money": 700, "item": 3029, "count": 5},
    {"id": 984, "anchor": "gone:7442", "tell": "skulls", "game": "wards", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A pile of skulls behind a reagent stall - not decoration: the Burning Blade's mark is painted inside "
                "every one. The biggest is warded, fel glyphs burning in its sockets. Put out, it gives up what's inside, wrapped in black cloth: an iron flame on a chain. The cult's own token, the "
                "kind its leaders carry.",
     "fail": "Skulls. The Drag sells odd things.",
     "money": 1800, "flag": "burning_blade_sigil"},
    {"id": 985, "anchor": "gone:4684", "tell": "dust_rune", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A runestone in the Drag, carved with the Warsong clan's wolf.",
     "found": "Under the wolf, scratched later: a line of music.",
     "claim": "The Warsong dirge, the one the clan beat on the drums for Grom Hellscream - four heavy notes. You hum "
              "it. Beside it someone has scratched: 'the old drum in the Valley of Honor still answers it'.",
     "money": 500, "flag": "warsong_dirge"},
    {"id": 986, "anchor": "gone:7481", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A tailor's crate of bolts of cloth.",
     "found": "Wrapped in a bolt of red silk: two flasks.",
     "claim": "Two Elixirs of Vigour, the tailor's cure for long nights at the loom.",
     "money": 800, "item": 3825, "count": 2},
    {"id": 987, "anchor": "gone:7480", "tell": "chest", "game": "drum", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A trophy chest in a lodge above the Drag, its lid bound to the lodge drum - beat the warband's rhythm and it lets go. Among the tusks and teeth, one wrapped with care: a tusk "
                "pendant on a worn thong, carved with the Warsong wolf. Grom Hellscream's, by the old tag tied to it - "
                "taken from his body after Demon Fall Canyon, and never given to his son.",
     "fail": "Tusks and teeth. Somebody liked hunting.",
     "money": 1600, "flag": "hellscream_pendant"},
    {"id": 988, "anchor": "gone:4682", "tell": "chest", "game": "cipher", "kind": "active", "skill": "Sleight of Hand",
     "dc": 12,
     "success": "A leatherworker's chest with a lettered clasp. Inside, her finest work: a belt of raptor hide, light and supple, "
                "made for running. And her purse.",
     "fail": "The lock sticks.",
     "money": 1200, "item": 20261},

    # ---- the Valley of Wisdom
    {"id": 989, "anchor": "gone:7420", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A crate of troll goods by the Valley of Wisdom's stair. Under the beads and charms: an old spirit "
                "mask, painted in faded Darkspear colours, carried off the Echo Isles when the tribe was driven out.",
     "fail": "Beads and charms.",
     "money": 1200, "flag": "darkspear_mask"},
    {"id": 990, "anchor": "gone:6625", "tell": "crystal", "game": "tune", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A shaman's spirit-stones on a high ledge, humming in the wind.",
     "found": "Two of them have come loose. They'd sing true, if somebody tuned them.",
     "claim": "The stones settle into one low note, and the wind on the ledge drops with them. Wedged in the rock where "
              "they stood: a grunt's offering to the spirits of the air - a pouch of coin, wrapped in a strip of red cloth.",
     "money": 2500},
    {"id": 993, "anchor": "gone:7941", "tell": "bones", "game": "knots", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Bones and feathers bound together at the foot of the Valley of Wisdom, an old shaman's offering.",
     "found": "In the middle of it, tangled in the cords that bind the rest, a little totem.",
     "claim": "A wind-totem of feathers and bone, the knots tied by an old hand - the kind a shaman makes once and "
              "keeps for life. Whoever made it isn't here to want it back.",
     "money": 800, "flag": "spirit_totem"},
    {"id": 998, "anchor": "gone:91593", "tell": "chest", "game": "shells", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A festival vendor's chest, and on its lid his cups game, still set up: three cups, and the key under one. Inside, false-bottomed: In the hollow: a purse of old festival takings and an "
                "Elixir of Quickness the vendor kept for the races.",
     "fail": "Paper lanterns and old ribbons.",
     "money": 3500, "item": 9187},

    # ---- the Valley of Honor
    {"id": 991, "anchor": "gone:7451", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A bowyer's crate of unstrung bows.",
     "found": "At the bottom, a quiver with three black arrows in it.",
     "claim": "Three Arrows of Slaying, the bowyer's own, kept for the beasts that don't die.",
     "money": 900, "item": 2103, "count": 3},
    {"id": 992, "anchor": "gone:3466", "tell": "cart", "game": "wire", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A goblin's handcart, loaded with crates marked 'FRAGILE' and 'DO NOT DROP'.",
     "found": "One crate has come open - and the goblins have rigged it: a wire runs from the lid to two jars. Ease them out along it.",
     "claim": "Two jars of alchemist's fire. The goblins label them 'party favours'.",
     "money": 900, "item": 16005, "count": 2},
    {"id": 994, "anchor": "gone:6497", "tell": "dust_rune", "game": "runes", "kind": "active", "skill": "Arcana",
     "dc": 13,
     "success": "A runestone in the Valley of Honor. The runes light in order, and a niche in its base opens: a "
                "pendant of Frostwolf work, the white wolf's head in silver, cold to the touch - the kind the Frostwolf "
                "clan give to those who've stood the winter with them.",
     "fail": "The runes stay dark.",
     "money": 1500, "item": 19096},
    {"id": 995, "anchor": "gone:12528", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A fireworks seller's crate, mostly spent rockets.",
     "found": "Two pots at the bottom are very much not spent.",
     "claim": "Two pots of smokepowder, packed for a festival that never came. Throw, and stand well back.",
     "money": 800, "item": 10562, "count": 2},
    {"id": 996, "anchor": "gone:7972", "tell": "chest", "game": "climb", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A footlocker in a lodge high above the Valley of Honor, the stair long gone - you climb the rock to it - belonging to someone who never collected it. "
                "Inside, under the spare boots: a letter in a firm human hand, addressed 'To Eitrigg, Orgrimmar' and "
                "signed 'T. F.'. It's been opened, read, folded and refolded many times - and lost.",
     "fail": "Spare boots and a whetstone.",
     "money": 1800, "flag": "fordring_letter"},
    {"id": 997, "anchor": "gone:6607", "tell": "dustrocks", "game": "song", "hint": "warsong_dirge", "kind": "active",
     "skill": "Performance", "dc": 14,
     "success": "Under the stones, an old war-drum, its hide cracked. Beaten in the right order it booms out the "
                "Warsong dirge - and the drum's hollow body splits open. Inside, wrapped in wolf-fur: a smooth grey "
                "stone carved with the Earth Mother's eye, that the shamans say quiets the ground when it wants to "
                "shake, and a fetish of bone bound with spirit-charms against demons.",
     "fail": "The drum thuds, tuneless. Nothing opens.",
     "money": 2500, "item": 19539, "flag": "earthmother_stone"},
]
