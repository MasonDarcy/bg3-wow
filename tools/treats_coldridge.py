"""Coldridge Valley's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py.

Each treat sits on a stock spawn point (tools/treat_anchors.py) and shows an always-visible "tell" - something a
little off that's worth walking up to. Two kinds:
  passive  walking within `radius` rolls Perception once per character; on a pass a glinting find appears beside
           the tell (with a sparkle) and clicking it claims the reward. A failed roll is silent: you never knew.
  active   clicking the tell rolls `skill` once per character (the big d20). Pass: the reward; fail: nothing more.
free: a race / class that gets it without a roll (they simply know). req: who can attempt at all.
game: a minigame in the addon (DnDGames.lua) instead of an instant payout - geode / ice / dig come after the find
(cracking it open, digging it out; can't be lost); runes / lock / tune / song are puzzles: they only open on a passed
check, running out of tries is the failure, and DC 14+ makes the hard version. About a third of a zone's treats have one.
song + hint: a four-note air to find; whoever has the flag `hint` (learned from another treat) is played the air first.
Rewards: money (copper), an item (MAGIC in make_treats_sql.py for the +1 ones), a flag - flags become clues
("found:<flag>") in every conversation - and/or grant: proficiency in a skill, for good. Every claim also pays a
little XP (more for a higher DC). Easy ones are DC 10-11; the best rewards sit behind DC 15 or a puzzle.
"""

TREATS = [
    {"id": 1, "anchor": "go:85817", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A heap of troll skulls and bones, crusted with frost - an offering, or a warning.",
     "found": "Something small and pale lies among the skulls - and it isn't bone.",
     "claim": "A whelp's token: a tusk carved into a crude little wolf, a name scratched into it in Zandali. Someone "
              "made this for someone they cared about - and it's been thrown away here, among Grik'nir's offerings.",
     "flag": "whelptoken"},
    {"id": 2, "anchor": "go:85816", "tell": "cart", "game": "pry", "kind": "active", "skill": "Investigation", "dc": 10,
     "success": "The sledge's seat is nailed down over a box-bed. With the boards levered up: the driver's strongbox, its lock rusted through - a handful of "
                "silver, and a waybill - 'Kharanos to Anvilmar. Mountaineer rations. Turned back at the trogg line.' "
                "Someone has added underneath, in a different hand: 'AGAIN.'",
     "fail": "You dig through splintered planks and frozen sacking. Whatever was worth taking, someone took it first.",
     "money": 3500},
    {"id": 3, "anchor": "go:1380", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A supply crate lies split open in the snow, its contents long since scattered.",
     "found": "Half-buried in the snow beside the crate, something catches the light.",
     "claim": "A brass compass, cracked but still swinging north. Trogg teeth-marks on the casing - one of them must "
              "have dropped it running. Troggs do love anything shiny.",
     "flag": "compass"},
    {"id": 4, "anchor": "npc:472", "tell": "mound", "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "The stones are heaped too neatly for a rockfall - snow packed between them by hand, a stake hammered "
                "in for a marker. You dig. A hunter's cache: dried meat gone hard as wood, a stoppered red vial, and a "
                "pouch of coins.",
     "fail": "Just stones with snow banked against them. Or maybe not - but you can't tell where you'd even start "
             "digging.",
     "money": 1500, "item": 118},
    {"id": 5, "anchor": "npc:331", "tell": "campfire", "game": "climb", "kind": "active", "skill": "Perception", "dc": 12,
     "success": "You climb the crumbling old lookout, hold by hold. From the top you can see the whole south of the valley. Smoke curls up from the troll camp "
                "beyond the ridge - and now you see it: a gap in their bone fence on the west side, out of sight of "
                "the throne.",
     "fail": "Snow-glare and wind. Whatever's down there, you can't make it out from up here.",
     "flag": "lookout"},
    {"id": 6, "anchor": "camp:1531", "tell": "rune", "game": "runes", "kind": "active", "skill": "History", "dc": 14, "free": "Dwarf",
     "success": "Old Khaz runes, half scoured away by the wind: 'Here the Ironforge surveyors cached their wages "
                "against the trogg-winter.' Beneath the stone, wrapped in oilcloth, a little purse of old coins.",
     "free_text": "Your eyes read the old Khaz runes at a glance.",
     "fail": "Runes. Old ones. Whatever they say, they're keeping it to themselves.",
     "money": 5000},
    {"id": 7, "anchor": "go:1397", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 12,
     "success": "A mountaineer, a few weeks dead; the cold has kept him. Three long gouges across his chest are rimed "
                "with ice that never melts - frost-burns, from claws. No animal did this. The Frostmane have a master "
                "who fights with frozen claws.",
     "fail": "Long dead, and the cold has kept him. How he died, you can't say.",
     "flag": "frostburn"},
    {"id": 8, "anchor": "go:1454", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 13,
     "success": "The old lock gives with a click. Inside: a mountaineer's spare gloves, worn to the shape of a climber's grip, and a little bag of coins, wrapped "
                "against the damp.",
     "fail": "The lock is rusted solid, and your pick snaps in it.",
     "money": 1200, "item": 4307},
    {"id": 9, "anchor": "camp:1497", "tell": "skulls", "game": "stack", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A little shrine of bones and frost-chalk, half fallen over.",
     "found": "Something bright lies under the toppled stones. Set them back up, carefully, the way they stood.",
     "claim": "A troll offering-bead of blue glass, cold to the touch even in your palm. Pretty, and probably worth a "
              "few coins to someone.",
     "money": 900},
    {"id": 10, "anchor": "camp:337", "tell": "bones", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 10,
     "success": "Wolf sign, and old. You follow the drag of their kill back along the ridge to where it fell, and under the bones there you find what "
                "the poor beast was carrying: a forgotten pouch of coins, the drawstring chewed to a wet knot.",
     "fail": "Bones, picked clean. The wolves leave nothing for anyone else.",
     "money": 800},
    {"id": 11, "anchor": "camp:478", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A crate the troggs have smashed open and lost interest in.",
     "found": "Wedged in the broken slats: a stoppered vial they missed.",
     "claim": "A small red healing draught, still sealed. The troggs must not have known what it was.",
     "item": 118},
    {"id": 12, "anchor": "camp:482", "tell": "rune", "game": "song", "hint": "bard_air", "kind": "active",
     "skill": "Arcana", "dc": 14,
     "success": "The frost on the stone isn't natural - it's a ward, old and patient, and it is listening. Not for a "
                "word: for a tune. Four notes, sung to it in the right order, and it will let go of whatever it's "
                "keeping cold.",
     "fail": "Frost on a stone. If there's more to it, it isn't telling you.",
     "money": 2500, "item": 118, "count": 2},
    {"id": 13, "anchor": "camp:872", "tell": "mound", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A low heap of stones and snow where the boars have been rooting.",
     "found": "The boars have dug something up and lost interest in it.",
     "claim": "A dented tin of dwarven tea, and a few coppers tucked in the lid. The boars clearly preferred the turnips.",
     "money": 400},
    {"id": 14, "anchor": "camp:891", "tell": "cart", "kind": "active", "skill": "Athletics", "dc": 14,
     "success": "You heave the sledge over. Underneath, flattened but intact: a hunter's bundle with dried meat and a "
                "healing draught.",
     "fail": "The sledge is frozen to the ground and won't move an inch.",
     "item": 118},
    {"id": 15, "anchor": "camp:336", "tell": "bones", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A trogg's bedding of gnawed bones and rags - and wrapped in the rags, its hoard: bent nails, a cracked "
                "spoon, a few honest coins the creature clearly thought were the least interesting thing it owned - "
                "and a mountaineer's brass whistle. You try it. It is astonishingly loud; something small and furry "
                "bolts out of the rocks a hundred paces off.",
     "fail": "Gnawed bones and rags that smell exactly as bad as they look. You give up before your nose does.",
     "money": 1100, "flag": "whistle"},
    {"id": 16, "anchor": "camp:460", "tell": "crate", "kind": "active", "skill": "Athletics", "dc": 13,
     "success": "You get your shoulder under the crate and heave it off the rock that pinned it. The bottom slats hold a "
                "mountaineer's emergency kit: a coil of rope, flint, and a healing draught still in its straw.",
     "fail": "The crate is wedged fast under a fallen slab. You strain until your back complains, and it doesn't budge.",
     "item": 118},
    {"id": 17, "anchor": "camp:486", "tell": "campfire", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A cold campfire ringed with flat stones. Someone sat here for a long while, not so long ago.",
     "found": "One of the ring stones has been lifted and put back - the frost under it is broken.",
     "claim": "Under the stone, a scout's tally-stick notched with trogg sightings, and the scout's pay, never collected.",
     "money": 1600},
    {"id": 18, "anchor": "camp:1061", "tell": "rune", "game": "wards", "kind": "active", "skill": "Arcana", "dc": 13, "free": "Wizard",
     "success": "A ward-stone, set high where the wind keeps it clear of snow. Its keeping charm still glows, faint and stubborn, and you put it out glyph by glyph. Behind it, in a dry niche, a traveller left offerings for safe passage: coins, and a sealed vial.",
     "free_text": "You know a keeping-charm when you see one.",
     "fail": "Weathered marks on a stone. Pretty, in a way.",
     "money": 700, "item": 118},
    {"id": 19, "anchor": "camp:1545", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "A dwarven strongbox with a tumbler dial, stiff with cold and made by someone who took pride in it. It gives - eventually. "
                "Inside, packed in oiled wool: a short bow of pale ash, the grip worn to the shape of one hand, strung "
                "and true after all this time. Someone meant to come back for it.",
     "fail": "The tumblers won't catch. Whoever locked this knew their business.",
     "item": 3039},
    {"id": 20, "anchor": "camp:466", "tell": "mound", "game": "dig", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "Snow has drifted over a heap of stones against a boulder on the hillside, smooth and untouched.",
     "found": "The drift isn't quite smooth: the end of a wooden haft pokes out of it, bound in frozen leather.",
     "claim": "A frozen satchel, lost by some long-gone traveller, the coins inside cold enough to sting - and beside it "
              "the thing the haft belongs to: a great two-handed hammer with the Coldridge mountaineers' ram stamped on "
              "the head. The frost falls off it in one piece. It was made to be used.",
     "money": 1200, "item": 3103},
    {"id": 21, "anchor": "camp:1012", "tell": "skulls", "kind": "active", "skill": "Survival", "dc": 12,
     "free": "Barbarian",
     "success": "A ring of boar skulls - a young wolf's den marker, and the tracks say the yearling is out hunting. You "
                "circle in downwind and reach into the hollow behind the skulls before it's back: a hunter's dropped "
                "coin pouch, chewed but whole, tucked among the bones.",
     "free_text": "You know a den marker when you see one, and how long its owner stays away.",
     "fail": "Skulls in a ring, scattered tracks. Somewhere behind them, something growls. You leave them be.",
     "money": 900},
    {"id": 22, "anchor": "camp:932", "tell": "bones", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Not a kill - a ram that slipped from the ledge above and broke its neck. Its pack was still lashed on: a "
                "herder's lunch long since frozen solid, and a little dwarven dagger in a fleece-lined sheath.",
     "fail": "An old carcass. The crows got here first, and they don't share.",
     "item": 2139},
    # ---- minigame treats (and a few more plain ones), added with DnDGames.lua
    {"id": 23, "anchor": "camp:929", "tell": "rocks", "kind": "passive", "game": "geode", "skill": "Perception", "dc": 13,
     "look": "A tumble of grey stones, split by a hundred winters of frost.",
     "found": "One of the stones is too round - and far too heavy for its size.",
     "claim": "A geode, hollow and lined with amethyst teeth the colour of dusk. Prised loose, the best of the crystals "
              "makes a fine dark gem - a jeweller would pay for it.",
     "item": 1210},
    {"id": 24, "anchor": "camp:485", "tell": "rocks", "kind": "active", "game": "geode", "skill": "Nature", "dc": 12,
     "success": "Most of these are plain mountain stone, but one has the knobbly rind of a geode, the kind the frost "
                "squeezes out of the cliffs. Inside: crystal, clean and bright. Enough loose shards to fill a purse.",
     "fail": "Stones. If one of them is any different from the others, you can't tell which.",
     "money": 2600},
    {"id": 25, "anchor": "camp:417", "tell": "ice", "kind": "passive", "game": "ice", "skill": "Perception", "dc": 13,
     "look": "A block of old blue ice, left behind where a stream used to run off the slope.",
     "found": "There's something dark frozen in the middle of the ice.",
     "claim": "A healing draught in a stoppered flask, frozen solid in the middle of a fall - and none the worse for it "
              "once it thaws in your hand.",
     "item": 118},
    {"id": 26, "anchor": "camp:1005", "tell": "ice", "kind": "active", "game": "ice", "skill": "Survival", "dc": 13,
     "success": "Old ice has seams, if you know where to look - and this has one, right down the middle. Frozen in the "
                "heart of it: a hunter's coin pouch, lost through a crack in the stream one winter.",
     "fail": "The ice is as hard as iron and you can't find a seam to work at.",
     "money": 1400},
    {"id": 27, "anchor": "camp:1049", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 13,
     "success": "A trapper, long dead, a broken leg splinted with his own snare-poles - and splinted well. He crawled "
                "this far. In his coat, a pouch of trade coin, a note to someone called Brenna, and his notebook: every "
                "beast of the valley, how it thinks, what calms it and what never will. You read it twice.",
     "fail": "Old bones and old rags. Whatever happened here happened a long time ago.",
     "money": 900, "grant": "Animal Handling"},
    {"id": 28, "anchor": "camp:461", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 10,
     "look": "A crate the troggs have chewed on - actually chewed, the corners gnawed round.",
     "found": "A bundle wrapped in oilcloth has rolled under the crate.",
     "claim": "A thick wool cape, oddly warm, and a few coppers knotted into its hem. The troggs went for the wood.",
     "money": 300, "item": 2580},
    {"id": 29, "anchor": "camp:1488", "tell": "skulls", "kind": "active", "skill": "Religion", "dc": 13,
     "success": "A whelp's first shrine: three small skulls set in a row, each with a bead pushed into the eye socket. "
                "Frostmane children make these to be noticed by the loa. The beads are silver.",
     "fail": "Little skulls in a row. A game? A warning? You leave them be.",
     "money": 1000},
    {"id": 30, "anchor": "camp:968", "tell": "campfire", "game": "slide", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "Ashes in a hollow out of the wind, with a log rolled up to sit on.",
     "found": "Something is tucked into the split end of the log.",
     "claim": "A mountaineer's flint-and-steel in a tin, and a scrap of map torn along its folds. Pieced back together: Coldridge's ridges drawn in charcoal, "
              "with the trogg caves ringed. The coins wrapped inside it are the more useful part.",
     "money": 600},
    # ---- the singing crystals: the tuning puzzle
    {"id": 31, "anchor": "camp:1546", "tell": "crystal", "kind": "active", "game": "tune", "skill": "Arcana", "dc": 13,
     "success": "Old dwarven surveyors used rings of frost-crystal like this as sounding-stones: set true, the chord "
                "carries for miles. As the last stone settles into the root's voice, the frost around their foot cracks "
                "and falls away from a little stone box - a surveyor's wages, never collected.",
     "fail": "The crystals moan off-key, and whatever they were set to guard stays shut.",
     "money": 1800},
    {"id": 32, "anchor": "camp:491", "tell": "crystal", "kind": "passive", "game": "tune", "skill": "Perception", "dc": 13,
     "look": "Crystals growing out of a frost-split boulder, humming faintly when the wind catches them.",
     "found": "One cluster has been chipped by a tool - and the boulder beneath it sounds hollow.",
     "claim": "Tuned true, the stones ring together and a hairline seam in the boulder shivers open: someone's hiding "
              "place. Inside, wrapped in felt, a silver tuning fork, a purse of coins, and a scrap of staff paper with "
              "four notes inked on it and a line beneath: 'the old ward-stones still answer to this - try the frosted "
              "one.' A bard was here. You hum the four notes until you have them by heart.",
     "money": 1500, "flag": "bard_air"},
]

# stock quest givers whose spots the treats take over
REMOVE_CREATURES = [331, 472]
