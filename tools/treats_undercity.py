"""The Undercity's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: "gone:<guid>" - where the stock NPCs the city lost used to stand (the whole city is cleared: undercity.KEEP is
empty), clear of the encounters and of the portal room. An endgame city, so the purses are fatter and the finds lean to
what a party wants before the queen: elixirs, holy water, special arrows and grenades, a 3rd-level scroll.
Flags feed the conversations (dialogue_undercity.py): bethor_journal (206), plague_orders (208), ravenholdt_coin (209),
dreadlord_letter (212), census_page (214), human_locket (217), plague_formula (218), quel_thalas_ribbon (221) - and
lordaeron_ash, which takes one of the queen's lair actions away (undercity.LAIR). Lordaeron's old lullaby (938) is the
air the crypt bell (939) wants. Four magic finds: a ring, a seal, a hood and a cloak (MAGIC in make_treats_sql.py).
"""

TREATS = [
    # ---- the Magic Quarter
    {"id": 927, "anchor": "gone:31868", "tell": "chest", "game": "wards", "kind": "active", "skill": "Sleight of Hand",
     "dc": 14,
     "success": "A Kirin Tor travelling chest, its violet paint flaking, its ward still faintly lit. Inside, wrapped in a "
                "rotted robe: a little leather journal, a student's, the name on the flyleaf 'B. Iceshard, apprentice "
                "to Archmage Antonidas'. Lecture notes, a list of books, and a page of very bad poetry.",
     "fail": "Dalaran made good locks. This one still is.",
     "money": 2000, "flag": "bethor_journal"},
    {"id": 928, "anchor": "gone:38422", "tell": "crystal", "game": "tune", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A cluster of focusing crystals on a warlock's shelf, humming to themselves in the dark.",
     "found": "Two of the crystals have come loose. They'd sing true, if somebody tuned them.",
     "claim": "Two focusing crystals, tuned true at last, and the purse that was hidden beneath them - the price of a "
              "warlock's lessons, never collected.",
     "money": 2500},
    {"id": 929, "anchor": "gone:38415", "tell": "crate", "game": "pour", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A reagent seller's crate, the labels in a spidery Forsaken hand.",
     "found": "Behind the crate: a rack of flasks, two of them half filled, the measure-lines scratched on.",
     "claim": "Topped up to the lines: two Elixirs of the Grave Ward, the reagent seller's own stock - bottled courage against the touch of the "
              "dead and the bite of poison. The Forsaken drink them to keep their own rot at bay.",
     "money": 800, "item": 9088, "count": 2},

    # ---- the Rogues' Quarter
    {"id": 930, "anchor": "gone:202845", "tell": "crate", "game": "rats", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A courier's satchel, dragged into the drain by the Undercity's rats - and one of them still has the packet, its seal broken. Apothecarium orders: 'Subjects "
                "for the third trial, to report for their weekly warding: Deathstalker Agents -' and a column of names. "
                "Somebody in the Rogues' Quarter didn't want these delivered.",
     "fail": "Crates, straw, and the smell of oil.",
     "money": 1500, "flag": "plague_orders"},
    {"id": 931, "anchor": "gone:38097", "tell": "chest", "game": "wire", "kind": "active", "skill": "Stealth", "dc": 12,
     "success": "You slip past the old training post's tripwires without a sound and find what the Deathstalkers leave for anyone "
                "quiet enough to reach it: a battered drill-book of the queen's knives - how to stand, how to wait, "
                "how to not be there - and a purse. You read it through twice. It sticks.",
     "fail": "A board creaks underfoot. Whatever's in that chest, it isn't for clumsy feet.",
     "money": 1200, "grant": "Stealth"},
    {"id": 932, "anchor": "gone:38104", "tell": "cart", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "An engineer's barrow, abandoned, loaded with cogs and copper tubing.",
     "found": "Packed in sawdust under the tubing: a little row of clay jars.",
     "claim": "Two jars of alchemist's fire, carefully stoppered - the engineers' answer to anything that won't stay "
              "dead. Throw, and stand well back.",
     "money": 900, "item": 16005, "count": 2},
    {"id": 933, "anchor": "gone:31886", "tell": "skulls", "game": "runes", "kind": "active", "skill": "Religion",
     "dc": 14,
     "success": "A pile of skulls, arranged - somebody's shrine to the Light, hidden here by a priest who fell and rose "
                "and couldn't quite let go. The runes cut into the brows answer in the right order, and the shrine "
                "gives up its treasure: a ring of silvered elven work, cool to the touch, that the dead's chill can't "
                "get through.",
     "fail": "The runes stay dark. Whatever the priest believed, you don't know the words.",
     "money": 1500, "item": 18500},

    # ---- the Trade Quarter and the canals
    {"id": 934, "anchor": "gone:31859", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A general-goods crate with a false bottom. In the hollow: a black coin, a raven stamped on both faces, "
                "and a note in a careful hand - 'For the man by the Apothecarium doors, if he needs reminding who he "
                "works for.' Ravenholdt's mark.",
     "fail": "Candles, rope, a dead rat. Nothing worth the trouble.",
     "money": 1800, "flag": "ravenholdt_coin"},
    {"id": 935, "anchor": "gone:38407", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 12,
     "success": "The innkeeper's dial-locked strongbox, left behind when the city was emptied. Under the takings: a sheaf of census "
                "pages, filled in and stamped with the Royal Overseer's own seal - spares the innkeeper kept for guests "
                "who needed to be counted in a hurry. One is blank but for the stamp.",
     "fail": "The lock bites back. Innkeepers know their guests.",
     "money": 2200, "flag": "census_page"},
    {"id": 936, "anchor": "gone:32056", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A book dealer's crate of mouldering volumes, spilled across the step.",
     "found": "Something small and gold falls out of a hollowed-out prayer book.",
     "claim": "A gold locket on a broken chain. Inside, two little painted faces: a young woman in a schoolmistress's "
              "collar, and a girl. On the back: 'Andorhal - for Selina, from her girls'.",
     "money": 600, "flag": "human_locket"},
    {"id": 937, "anchor": "gone:38424", "tell": "crate", "kind": "active", "skill": "Medicine", "dc": 11,
     "success": "A field surgeon's kit from the old Lordaeron army, the instruments wrapped in oilcloth and a manual "
                "of battlefield medicine tucked in the lid. You read it cover to cover. Some of it you'll never forget.",
     "fail": "Rusted saws and stained bandages. You can't make sense of the kit.",
     "money": 900, "item": 1710, "grant": "Medicine"},
    {"id": 938, "anchor": "gone:38100", "tell": "memorial", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A memorial stone set into the wall of the lower ring, the names worn almost smooth.",
     "found": "Under the names, scratched later and smaller: a line of music.",
     "claim": "Lordaeron's old lullaby, the one every child in the kingdom fell asleep to - four notes, rising and "
              "falling. You hum it. Someone has written underneath: 'the bell in the crypt by the canal still knows "
              "it.'",
     "money": 500, "flag": "lordaeron_lullaby"},
    {"id": 939, "anchor": "gone:32053", "tell": "memorial", "game": "song", "hint": "lordaeron_lullaby",
     "kind": "active", "skill": "Performance", "dc": 13,
     "success": "A crypt bell, green with age, in a niche by the canal. Struck in the right order it rings out the old "
                "lullaby - and the niche behind it slides open. Somebody hid their best things here when Lordaeron "
                "fell: a hood of grey wool that makes the dark seem a little less dark, and a purse.",
     "fail": "The bell clangs, tuneless. The niche stays shut.",
     "money": 2500, "item": 11925},
    {"id": 940, "anchor": "gone:31902", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 10,
     "look": "An odds-and-ends seller's crate, still half full of junk.",
     "found": "Rattling around in a tin box: a few coins.",
     "claim": "Somebody's change, forgotten. It spends the same.",
     "money": 1400},
    {"id": 941, "anchor": "gone:31883", "tell": "chest", "game": "dye", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A poison seller's chest, false-bottomed, false-bottomed again, the last catch keyed to a colour: mix the dyes to match the stain on its lid. In the last hollow, wrapped in "
                "lead foil: a scroll of the old Lordaeron court mages, sealed - Hypnotic Pattern, a weave of colours "
                "that stops a room dead - and the poison seller's savings.",
     "fail": "A poison seller's chest. You decide not to put your hands in it after all.",
     "money": 1500, "item": 1711},
    {"id": 942, "anchor": "gone:32034", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A heap of bones swept into a corner of the lower ring.",
     "found": "The bones have been sorted - and among them, a quiver.",
     "claim": "A Farstrider's quiver, the leather cracked, with five arrows still in it: their heads are wrapped in "
              "oil-soaked cloth that catches the moment it's loosed. Arrows of fire.",
     "money": 700, "item": 2514, "count": 5},
    {"id": 943, "anchor": "gone:41843", "tell": "crate", "game": "pry", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A smith's crate nailed shut, the crowbar left lying on top of it as if in apology. Inside: a cloak "
                "of oiled grey cloth folded on a smith's apron, and his week's takings. The Forsaken smiths wore these "
                "at the quench-tank, against the fumes.",
     "fail": "The crowbar won't budge, and neither will the lid.",
     "money": 1600, "item": 6832},

    # ---- the War Quarter
    {"id": 944, "anchor": "gone:38432", "tell": "chest", "game": "sneak", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A footlocker in the War Quarter barracks, past the night watch and his lantern, with a letter tucked in its lining. It's in a dreadlord's "
                "hand, addressed to 'my brother Balnazzar', and it lays out, very calmly, how the Banshee Queen will be "
                "betrayed and when - and who will sit on her throne afterwards. It was never sent. Perhaps the writer "
                "thought better of it. Perhaps the courier did.",
     "fail": "Spare boots and a whetstone. A soldier's footlocker.",
     "money": 1800, "flag": "dreadlord_letter"},
    {"id": 945, "anchor": "gone:38425", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "An armourer's crate with the War Quarter's mark burnt into the lid.",
     "found": "Packed in straw at the bottom: two flasks that slosh heavily.",
     "claim": "Two Elixirs of Vigour, the Deathstalkers' issue before a long night - they put something like life back "
              "into you for a while.",
     "money": 800, "item": 3825, "count": 2},

    # ---- the Apothecarium
    {"id": 946, "anchor": "gone:17603", "tell": "crate", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "An Apothecarium document case, locked three ways. Inside: a single page of the new plague's formula - "
                "and pinned to it, the queen's own orders for it, in her elegant hand. Stormwind first. Then the "
                "Forsaken who argue with her. Then anyone she finds tiresome. The Master Apothecary's name is on the "
                "list.",
     "fail": "The third lock defeats you, and the case is too heavy to carry off.",
     "money": 2500, "flag": "plague_formula"},
    {"id": 947, "anchor": "gone:38093", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A crate of empty vials outside a shuttered apothecary's stall.",
     "found": "Not all of them are empty.",
     "claim": "Two vials of holy water, confiscated from some unlucky priest and never destroyed. The Apothecaries "
              "kept them as a curiosity. They burn the dead like fire.",
     "money": 600, "item": 13180, "count": 2},

    # ---- the Royal Quarter
    {"id": 948, "anchor": "gone:38304", "tell": "rubble", "game": "sticks", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "Fallen masonry in a corner of the Royal Quarter. Under the fallen beams and stone, as if dropped by someone "
                "drifting past and never picked up: a ranger's ribbon, the blue of Quel'Thalas, faded nearly white.",
     "fail": "Stones. The Royal Quarter is crumbling, slowly, like everything else here.",
     "money": 1200, "flag": "quel_thalas_ribbon"},
    {"id": 949, "anchor": "gone:41958", "tell": "rubble", "game": "shards", "kind": "active", "skill": "Religion",
     "dc": 13,
     "success": "Under the fallen stones, the old chapel of the royal palace: an altar of the Light, its carved face broken in pieces on the floor. Fitted back together, it opens its reliquary: a pouch of ash - the "
                "consecrated ash of Lordaeron's priests, blessed when the kingdom still had a king. The dead who haunt "
                "these halls won't touch it. And a silver seal of the Order of the Silver Hand, its edge still "
                "bright.",
     "fail": "The runes stay cold. The Light, here, is a long way off.",
     "money": 2000, "item": 13209, "flag": "lordaeron_ash"},
    {"id": 950, "anchor": "gone:33824", "tell": "bones", "game": "floor", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "Bones heaped against the wall of the Royal Quarter, gnawed.",
     "found": "Among them, something that isn't bone: a pouch, heavy. Between you and it, the floor is set with pressure-plates.",
     "claim": "Somebody who came this far, and no farther. Their pouch is still full: a royal treasury's worth of old "
              "Lordaeron gold, and a stoppered elixir.",
     "money": 4000, "item": 13445},
]
