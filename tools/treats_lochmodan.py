"""Loch Modan's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors: the zone's stripped spawn points away from Thelsamar (treat_anchors.anchors with town_radius=50), kept
clear of the encounters. Flags feed Loch Modan's conversations: candle (31), ogre_toll (32), dam_orders (34);
wayfarer_tune (210) is the air the road-shrine (217) wants.
"""

TREATS = [
    {"id": 201, "anchor": "go:12826", "tell": "rocks", "game": "geode", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A spill of broken stone the troggs dragged out of their diggings and left.",
     "found": "One stone among them is too round, and rings when you knock it.",
     "claim": "A geode the troggs threw away with the rubble - they wanted the shiny seam, and never thought to look "
              "inside a dull rock. The crystal is the colour of the loch at evening.",
     "money": 1500},
    {"id": 202, "anchor": "go:12862", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Miners' League supply drop that never got collected. Under the picks and lamp oil, a paymaster's "
                "pouch - the miners' wages for a month that never came.",
     "fail": "Picks, lamp oil and mouldy hardtack. Nothing you'd want.",
     "money": 2500},
    {"id": 203, "anchor": "go:13017", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 14,
     "success": "The lock gives. The Miners' League keeps its candles here - fat white tallow ones, a whole box - and a "
                "little money for the next order. You take a candle and the coins.",
     "fail": "The lock won't budge, and something inside rattles mockingly.",
     "money": 1500, "flag": "candle"},
    {"id": 204, "anchor": "go:13437", "tell": "chest", "game": "pry", "kind": "active", "skill": "Athletics", "dc": 13,
     "success": "You lever the nails out of the rusted lid. Ogres have been using it as a strongbox: a mess of stolen coins, a gnawed boot, and a pair of tunneller's lenses, not even scratched.",
     "fail": "The lid is rusted shut, and heaving on it only bruises your fingers.",
     "money": 4000, "item": 4368},
    {"id": 205, "anchor": "go:85886", "tell": "chest", "game": "cipher", "kind": "active", "skill": "History", "dc": 13,
     "free": "Dwarf",
     "success": "A Khaz Modan puzzle-lock: lettered rings geared each to the next, and the word they want stamped on the hasp. It "
                "opens on a surveyor's savings.",
     "free_text": "Every dwarf child learns when Thelsamar was founded.",
     "fail": "A ring-lock with old dwarven numerals. Whatever date it wants, you don't know it.",
     "money": 3500},
    {"id": 206, "anchor": "go:12918", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A crate half sunk into the ferns, its stencil long faded.",
     "found": "The faded stencil reads 'Chirurgeon - handle with care'.",
     "claim": "A potion of greater healing, packed in straw. Someone in Thelsamar is still waiting for this.",
     "item": 858},
    {"id": 207, "anchor": "camp:134488", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 14,
     "success": "Huge claw marks, and the remains of a hunter who followed them too far. His pack is intact: arrows, "
                "jerky, his last bounty - and his bestiary, every creature of the loch drawn from life with its habits "
                "written round it. He knew them all. Now so do you.",
     "fail": "Old bones and older claw marks. You don't like this place.",
     "money": 2200, "grant": "Nature"},
    {"id": 208, "anchor": "camp:8268", "tell": "skulls", "game": "knots", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "Bones wrapped in old grey silk, hanging from the rocks.",
     "found": "One of the silk bundles is the wrong shape - square, like a purse.",
     "claim": "An adventurer's purse, cocooned with its owner - a heavy one. You pick the silk loose strand by strand and try not to look too "
              "closely at the rest.",
     "money": 3000},
    {"id": 209, "anchor": "camp:8375", "tell": "bones", "game": "fish", "kind": "active", "skill": "Medicine", "dc": 13,
     "success": "A fisherman, taken by a crocolisk - the teeth marks say so. His rod is still wedged in the rocks, the line out in the water and something heavy on it. You haul it in: his tackle bag, snagged on the hook - a few coins and a healing draught he never had time to drink.",
     "fail": "Bones on the shore. The loch keeps its secrets.",
     "money": 1200, "item": 118},
    {"id": 210, "anchor": "camp:8681", "tell": "campfire", "kind": "active", "skill": "Animal Handling", "dc": 12,
     "success": "A ram is tethered by the dead fire, starving and frightened. You calm it and lead it back to the road, "
                "where a grateful herder finds you, presses coins into your hand, and walks you a mile on your way - "
                "whistling the same four-note wayfarers' tune the whole time. 'Hum that at the old road-shrines,' he "
                "says. 'They like it.'",
     "fail": "A tethered ram that butts at you every time you come near. Best leave it.",
     "money": 1500, "flag": "wayfarer_tune"},
    {"id": 211, "anchor": "camp:8799", "tell": "bones", "game": "climb", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A scatter of picked bones under a buzzard roost.",
     "found": "Something glints up in the roost among the droppings - buzzards like shiny things too.",
     "claim": "A handful of coins and a silver button, pecked clean. Disgusting, but money is money.",
     "money": 1000},
    {"id": 212, "anchor": "camp:8861", "tell": "crate", "game": "wire", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "Dark Iron supplies, the lid wired to the powder kegs - a trap. Past it, under the kegs, a sealed order in the cramped Dark Iron script: charges "
                "on the dam, to be set before the next moon. You take it. The Mountaineers will want to see this.",
     "fail": "Black powder, fuse cord and Dark Iron rations. Nothing you understand, and nothing you want near a fire.",
     "flag": "dam_orders"},
    {"id": 213, "anchor": "camp:8877", "tell": "bones", "game": "smoke", "kind": "active", "skill": "Nature", "dc": 11,
     "success": "These aren't a bear's leavings - they're a bear's larder. Beside it, a hollow tree hums with bees, and with a smoking brand held to them, the old honey in the lowest comb is yours.",
     "fail": "Bones and buzzing. You decide not to investigate the buzzing.",
     "item": 7108, "money": 600},
    {"id": 214, "anchor": "camp:8992", "tell": "campfire", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A hunters' camp, long cold, the bedrolls clawed to ribbons.",
     "found": "A pack was hung in a tree, out of reach of whatever came through.",
     "claim": "The hunters' spare kit: a healing draught and a little money for the road.",
     "money": 800, "item": 118},
    {"id": 215, "anchor": "camp:9074", "tell": "skulls", "game": "tune", "kind": "active", "skill": "Arcana", "dc": 15,
     "success": "A trogg totem of stacked skulls, humming at a pitch that makes your teeth ache. The hum comes from "
                "three raw crystals pressed into the eye sockets, each a little off from the others - a seer's ward, "
                "badly made. Bring them into tune and it will have nothing left to hold on to.",
     "fail": "Skulls, stacked with care, humming at a pitch that makes your teeth ache.",
     "money": 2000, "item": 1116},
    {"id": 216, "anchor": "camp:9100", "tell": "cart", "game": "crates", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "An overturned cart by the road, its wheel smashed.",
     "found": "The cart has a false bottom - under a jumble of spilled crates that will have to be slid aside.",
     "claim": "A smuggler's stash: coins, and nothing at all to say whose.",
     "money": 1800},
    {"id": 217, "anchor": "camp:9196", "tell": "campfire", "game": "song", "hint": "wayfarer_tune", "kind": "active",
     "skill": "Religion", "dc": 13,
     "success": "Stones arranged round the fire-pit in the old Khaz Modan way - a wayfarer's shrine, and the keystone is "
                "a singing-stone, worn smooth where a thousand travellers have laid a hand on it and hummed. It wants "
                "its tune: four notes.",
     "fail": "A ring of stones round a dead fire. If it means something, it isn't to you.",
     "money": 2400, "item": 858},
    {"id": 218, "anchor": "camp:9211", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A heap of skulls and junk outside an ogre camp - their idea of decoration.",
     "found": "A sack is stuffed under the heap, bulging with something.",
     "claim": "A sack of polished river stones and glittering mica - an ogre's idea of treasure. Worthless to you, but "
              "you can think of someone who might be impressed.",
     "flag": "ogre_toll"},
]

REMOVE_CREATURES = []
