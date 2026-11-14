"""Stormwind's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: "gone:<guid>" - where the stock NPCs the city lost used to stand (tools/treat_anchors.py gone(), with
stormwind.KEEP / KEEP_GUARDS), clear of the encounters. A city, so the tells are city things: crates, chests, fallen
masonry, carved stones. Flags feed Stormwind's conversations (dialogue_stormwind.py): dragon_scale (170),
lescovar_letter (172), wage_ledger (173), stockade_key (175), binding_sigil (176), shaw_cipher (177),
sealed_dispatch (180), bartleby_ring (183). The old Stormwind anthem (806) is the air the Cathedral's bell-stone (816)
wants. A ring from the Keep (813) is the city's magic find.
"""

TREATS = [
    # ---- the Keep and the Valley of Heroes
    {"id": 801, "anchor": "gone:10511", "tell": "rubble", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A cracked flagstone in the Keep's hall where the Royal Guard used to stand. Something heavy has "
                "dragged across it, again and again, scoring deep grooves - claws, not boots. Wedged in the deepest "
                "groove: a black scale as long as your hand, still faintly warm. No lizard grows a scale like this. "
                "Nothing small does.",
     "fail": "Scuffed flagstones. The Keep sees a lot of boots.",
     "money": 800, "flag": "dragon_scale"},
    {"id": 802, "anchor": "gone:10507", "tell": "crate", "game": "sneak", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A courier's satchel, left under the stair where a Royal Guard once stood watch.",
     "found": "The stair is still watched by lantern. Between its sweeps you reach the satchel: searched, but not well - a letter is sewn into the strap.",
     "claim": "A letter in a nobleman's elegant hand, never sent: 'My friends of the Brotherhood - the Keep's watch "
              "changes at the ninth bell, and the Lady's soldiers do not walk the garden wall -' It's signed with a "
              "G and a flourish. Lord Gregor Lescovar's garden is just up the steps.",
     "money": 400, "flag": "lescovar_letter"},
    {"id": 803, "anchor": "gone:79656", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand",
     "dc": 13,
     "success": "A field marshal's dispatch box on a combination dial, left behind when the old commanders were sent north. Among the "
                "orders, a packet that doesn't belong: a Dark Iron seal, black anvil and crown, unbroken. Addressed "
                "to the Regent of Ironforge's envoy in Stormwind. It's been sitting here a week.",
     "fail": "A good lock. A soldier's lock. It wins.",
     "money": 900, "flag": "sealed_dispatch"},
    {"id": 804, "anchor": "gone:12865", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A recruiting officer's crate by the Valley of Heroes, full of unsigned enlistment papers.",
     "found": "Under the papers, the recruiting bounty nobody came to collect.",
     "claim": "A purse of enlistment bounties, never paid out: the Lady stopped recruiting the week she took the "
              "throne. You keep it. The papers you leave for the wind.",
     "money": 1200},

    # ---- the Trade District
    {"id": 805, "anchor": "gone:79681", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 12,
     "success": "A guild master's strongbox, abandoned when the guild offices were shut by the Lady's order. Guild "
                "dues, never collected.",
     "fail": "The lock sticks. Guild locks always do.",
     "money": 1500},
    {"id": 806, "anchor": "gone:79837", "tell": "crate", "game": "tune", "kind": "passive", "skill": "Perception",
     "dc": 12,
     "look": "A wine-seller's crate outside the shuttered tasting-room, empty bottles rattling in the straw.",
     "found": "Rolled in one of the bottles: a sheet of music.",
     "claim": "The old Stormwind anthem - the one they sang when the city was rebuilt, before the nobles refused to "
              "pay the masons and nobody felt like singing any more. You hum it. It's a fine, proud tune. In the "
              "margin: 'the Cathedral bell-stone rings it, if you know how'.",
     "money": 300, "flag": "stormwind_anthem"},
    {"id": 807, "anchor": "gone:79706", "tell": "crate", "game": "pairs", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "An auctioneer's lot-box, the tickets spilled and the unsold lots all jumbled. Matched up again, most are junk; one is a little purse of old "
                "silver, lot forty-one, reserve never met.",
     "fail": "Junk. Lots and lots of junk.",
     "money": 1300},

    # ---- Cathedral Square
    {"id": 808, "anchor": "gone:7629", "tell": "chest", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A reagent-seller's chest by the Cathedral steps, and in its false bottom, hidden by a sympathetic "
                "brother of the Light: the Stonemasons' Guild's wage-ledger - the city's own copy, every page sealed "
                "by the treasury. On the last page, in a clerk's neat hand: 'Payment refused by order of the Lord "
                "Protector.'",
     "fail": "Candles, incense, and a lot of dust.",
     "money": 600, "flag": "wage_ledger"},
    {"id": 809, "anchor": "gone:37556", "tell": "memorial", "game": "mirror", "kind": "active", "skill": "Religion", "dc": 12,
     "success": "A small shrine in the Cathedral's shadow, set in the wall. The carved stone only opens to the light: turn the old mirrors until the sun from the high window falls on it. Behind it, the offerings of "
                "the faithful: copper and silver, and a pair of fine gloves left with a prayer for a gentler tongue.",
     "fail": "A carved memorial stone. You say a quiet word, and leave it.",
     "money": 800, "item": 3314},
    {"id": 810, "anchor": "gone:39536", "tell": "rubble", "game": "sticks", "kind": "active", "skill": "Athletics",
     "dc": 13,
     "success": "A heap of fallen masonry from the Cathedral's unfinished north wall - the masons downed tools the day "
                "the pay stopped. Lifting the fallen scaffold beams aside, you find a mason's lunch-tin, and in it a mason's "
                "savings: two years of them.",
     "fail": "The stones won't shift. Whoever built this built it well.",
     "money": 1600},
    {"id": 811, "anchor": "gone:1079", "tell": "memorial", "game": "song", "hint": "stormwind_anthem", "kind": "active",
     "skill": "Performance", "dc": 15,
     "success": "The old bell-stone beside the Cathedral doors - the one the masons set when the city was rebuilt. "
                "Sing it the anthem and the stone sings back, deep and clear, the whole square ringing with it; and "
                "a panel at its base swings open on the masons' own offering, sealed in when the stone was laid.",
     "fail": "The bell-stone is silent. It wants a song, and not just any song.",
     "money": 1800, "item": 4947},

    # ---- Old Town
    {"id": 812, "anchor": "gone:79788", "tell": "crate", "game": "cipher", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A night-watchman's crate in an Old Town alley, a lantern and a cold cup of tea on its lid.",
     "found": "The crate has a false lid. SI:7 likes false lids.",
     "claim": "A brass cipher-wheel, the kind SI:7 uses for its dead drops - and a note in Shaw's own hand on how to "
              "read one. You turn the wheel and the alleys of Old Town start making a different kind of sense.",
     "money": 500, "flag": "shaw_cipher", "grant": "Insight"},
    {"id": 813, "anchor": "gone:79774", "tell": "chest", "game": "wire", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A blade-merchant's strongbox, hidden behind the shuttered shop, its lid rigged with a spring-blade on a wire. Past it, wrapped in velvet, a ring of "
                "red gold - not a merchant's ring. A noble's. A ward against harm is worked into the band. Below it, "
                "a plain little wedding band, much worn, with 'B. & M.' inside it - someone's pawned it here.",
     "fail": "The lock is better than the shop was. It holds.",
     "money": 1000, "item": 7466, "flag": "bartleby_ring"},
    {"id": 814, "anchor": "gone:45215", "tell": "crate", "game": "pour", "kind": "active", "skill": "Medicine", "dc": 11,
     "success": "A poison-seller's sample case, abandoned. Its tray only lifts when the three vials on it balance - you decant them to their marks, very carefully. Under it, folded small: a dark cloak that makes no sound at all when it moves.",
     "fail": "Little bottles with skulls on. You put them down, carefully.",
     "money": 700, "item": 10638},
    {"id": 815, "anchor": "gone:79746", "tell": "rubble", "game": "maze", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A loose cobble in an Old Town lane, rocking under your boot.",
     "found": "There's a hollow under it, and in it a child's marble-tray with a catch at one end. Old Town's full of them.",
     "claim": "A street-child's treasure-hole: marbles, a tin soldier, and a surprising amount of silver, probably "
              "not honestly come by. You leave the marbles.",
     "money": 900},

    # ---- the Mage Quarter
    {"id": 816, "anchor": "gone:52923", "tell": "crystal", "game": "runes", "kind": "active", "skill": "Arcana",
     "dc": 13,
     "success": "A cluster of humming crystals left where a hatter had his stall - a ward-anchor, and one of its "
                "anchors is a sigil of black iron stamped with the Kirin Tor's eye. A binding sigil, the kind that "
                "shuts a summoning circle's open door.",
     "fail": "The crystals hum at you. You don't hum back properly.",
     "money": 700, "flag": "binding_sigil"},
    {"id": 817, "anchor": "gone:53686", "tell": "chest", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A librarian's book-chest near the Stockade. Under the books, someone has hidden a big iron key with "
                "a warden's tag: STOCKADE - MAIN. The warden's own, stolen the night of the breakout and hidden "
                "here by someone who never came back for it.",
     "fail": "Books. Heavy ones.",
     "money": 500, "flag": "stockade_key"},
    {"id": 818, "anchor": "gone:43441", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 11,
     "success": "A fireworks-seller's crate, the rockets long gone. In the bottom, the takings from the last festival "
                "before the Lady cancelled them all.",
     "fail": "Burnt paper and the smell of powder.",
     "money": 1100},
    {"id": 819, "anchor": "gone:90477", "tell": "memorial", "kind": "active", "skill": "History", "dc": 12,
     "success": "A carved stone by the park, half hidden in ivy: a memorial to the dead of the city's burning, with "
                "a hollow behind it where the families left coins for the masons who rebuilt their homes. The masons "
                "were never paid. The coins are still here.",
     "fail": "A memorial stone, too worn to read.",
     "money": 1200},

    # ---- the Dwarven District and the harbour
    {"id": 820, "anchor": "gone:8733", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A dwarven gunsmith's crate, stencilled with the Bronzebeard anvil.",
     "found": "Under the gun-oil rags, a bundle of letters from Ironforge.",
     "claim": "Letters home that never went: a gunsmith writing to her brother in Ironforge, telling him to get out "
              "before the Anvilrage come. Folded into the last of them, a little purse of savings for his passage.",
     "money": 1000},
    {"id": 821, "anchor": "gone:120795", "tell": "chest", "game": "pry", "kind": "active", "skill": "Athletics", "dc": 13,
     "success": "A ship's chest left on the quay, too heavy for one sailor to lift - and too heavy for you, nearly. "
                "Once you've levered the nails out of the lid: a sea-captain's pay, and a bottle of very good rum.",
     "fail": "It doesn't budge. Whatever's in there is staying in there.",
     "money": 1700},
    {"id": 822, "anchor": "gone:203485", "tell": "crate", "game": "fish", "kind": "active", "skill": "Survival", "dc": 11,
     "success": "A fisherman's crate on the lower quay, lines and hooks and a tin of good bait. You drop a line off the quay and hook something heavy: a sunken net-bag, and in it a little purse for whoever mends the nets.",
     "fail": "Fish-hooks. Ow.",
     "money": 600},
]
