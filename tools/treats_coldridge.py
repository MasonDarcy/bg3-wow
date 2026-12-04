"""Coldridge Valley's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py.

Rebuilt 2026-12-04 (Mason: "create new treats ... with the new tools ... put new objects in the game, that look good,
and place them well"): each find is a small scene of real models (tools/props.py) on a spot picked on the terrain
(`at`: x, y, facing - tucked against a cliff, a boulder or a stand of trees; tools/find_spots.py suggests, the
bg3-scene captures check), its tell one of the props and the rest dressing that stays when the find is gone.

Each treat shows an always-visible tell - something a little off that's worth walking up to. Two kinds:
  passive  walking within `radius` rolls Perception once per character; on a pass a glinting find appears beside
           the tell (with a sparkle) and clicking it claims the reward. A failed roll is silent: you never knew.
  active   clicking the tell rolls `skill` once per character (the big d20). Pass: the reward; fail: nothing more.
free: a race / class that gets it without a roll (they simply know). req: who can attempt at all.
game: a minigame in the addon instead of an instant payout - payoff games (dig, pry, shards, knots, geode, ice) come after
the find and can't be lost; the rest are puzzles, opened by a passed check, failed when they run out of tries; DC 15+
makes the hard version. song + hint: a four-note air; whoever has the flag `hint` is played it first.
Rewards: money (copper; tools/find_rewards.py scales it to the zone), an item (MAGIC in make_treats_sql.py for the
magic ones), a flag - flags become clues ("found:<flag>") in conversations and the quests - and/or grant: a skill.

The five clue flags the valley's talks and its quest read (whelptoken, frostburn, lookout, compass, whistle) are kept,
with what they mean; everything else is new.
"""

# The scenes: (prop key, dx, dy, facing, size) round the treat: dx metres in front of it (towards whoever walks
# up; negative behind), dy to its own left, facing turned from the find's, size the prop's longest side in metres
# (props.place). `at` is (x, y, facing): spots found with tools/find_spots.py, all facing the
# open middle of the valley.
TREATS = [
    # ------------------------------------------------------------------ the Frostmane side of the valley (west)
    {"id": 33, "at": (-6440, 726, 5.08), "tell": "troll_skullpile", "tell_name": "Frostmane Offering Pile", "tell_m": 1.4,
     "props": [("frostmane_idol", -1.8, 0.4, 0.0, 2.6), ("troll_skullpole", -1.2, -1.9, 0.3, 2.4),
               ("troll_skullpole", -1.0, 2.2, -0.3, 2.2), ("troll_brazier", 0.9, 1.7, 0.0, 1.0),
               ("skull_wolf", 1.0, -0.7, 0.6, 0.45), ("troll_skullpile2", -0.4, -1.0, 1.4, 0.8)],
     "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "Skulls heaped under two bone poles, a cold brazier beside them crusted with frost: the trolls leave "
             "their offerings here, where the loa can see them from the ridge.",
     "found": "Down among the skulls, something small and pale - and it isn't bone.",
     "claim": "A whelp's token: a tusk carved into a crude little wolf, a name scratched into it in Zandali. Someone "
              "made this for someone they cared about - and it's been thrown away here, among Grik'nir's offerings.",
     "flag": "whelptoken"},
    {"id": 34, "at": (-6232, 790, 4.39), "tell": "dwarf_ruin", "tell_name": "Crumbling Watch-Post", "tell_m": 3.6,
     "props": [("banner_stand", -1.2, 2.4, 0.2, 2.6), ("boulder", -1.4, -1.0, 0.0, 2.2),
               ("lantern", 0.9, 1.2, 0.0, 0.45), ("iron_crate3", 0.8, -1.7, 0.5, 0.9),
               ("signpost", 1.6, 2.6, 0.4, 2.2)],
     "game": "climb", "kind": "active", "skill": "Perception", "dc": 12,
     "success": "You climb the old surveyors' post hold by hold, its stones loose under your fingers. From the top the "
                "whole west of the valley lies open: smoke curling up from the troll camp below the ridge - and now "
                "you see it, a gap in their bone fence on the far side, out of sight of the throne.",
     "fail": "Snow-glare and wind. Whatever's down there, you can't make it out from up here.",
     "flag": "lookout"},
    {"id": 35, "at": (-6556, 698, 5.47), "tell": "troll_drum", "tell_name": "Frostmane Signal Drum", "tell_m": 1.2,
     "props": [("troll_mask", -1.0, 1.3, 0.2, 1.1), ("troll_skullpole", -1.4, -1.0, 0.0, 2.4),
               ("troll_brazier", 0.6, -1.6, 0.0, 1.0), ("snow_rock2", -3.2, 0.6, 0.6, 2.6),
               ("troll_hanging_skulls", -1.6, 2.4, 0.0, 1.6)],
     "game": "drum", "kind": "active", "skill": "Performance", "dc": 12,
     "success": "A signal drum, stretched with boar-hide gone stiff as wood. The trolls beat a call on it when the "
                "hunters come home - and the beat is worn into the skin, darker where the hands fall. You strike it as "
                "they did. Under the drum's foot, a panel of hide lifts: the hunters' share-box, silver beads and coins "
                "the sentries were never supposed to see.",
     "fail": "You thump the drum. Somewhere up the slope a troll calls back, puzzled. You leave before it comes to look.",
     "money": 1500},
    {"id": 36, "at": (-6480, 714, 5.23), "tell": "troll_tablet", "tell_name": "Frost-Chalked Tablet", "tell_m": 1.5,
     "props": [("skull_wolf", 0.7, -0.45, 0.0, 0.3), ("skull_wolf", 0.75, 0.0, 0.0, 0.3),
               ("skull_wolf", 0.7, 0.45, 0.0, 0.3), ("troll_skullpole", -0.9, 1.3, 0.2, 2.2),
               ("ice_shard", -1.2, -1.6, 0.4, 1.8)],
     "kind": "active", "skill": "Religion", "dc": 13,
     "success": "A whelp's first shrine: a stone tablet chalked with a child's loa-marks, three small skulls in a row "
                "before it, a bead pushed into each eye socket. Frostmane children make these to be noticed. The beads "
                "are silver.",
     "fail": "Marks on a stone, little skulls in a row. A game? A warning? You leave them be.",
     "money": 1000},
    # ------------------------------------------------------------------ the mountaineers who didn't come back
    {"id": 37, "at": (-6152, 726, 4.08), "tell": "dwarf_corpse", "tell_name": "Frozen Mountaineer", "tell_m": 1.6,
     "props": [("snowshoe", 0.9, 0.9, 0.6, 0.7), ("lantern", -0.4, 1.4, 0.0, 0.45),
               ("pickaxe", 0.7, -1.2, 1.2, 1.1), ("boulder3", -2.4, 0.0, 0.0, 2.2), ("sack", -0.9, -1.3, 0.3, 0.8), ("fallen_branch", -1.4, 2.4, 0.8, 2.6)],
     "kind": "active", "skill": "Medicine", "dc": 12,
     "success": "A mountaineer, a few weeks dead; the cold has kept him. Three long gouges across his chest are rimed "
                "with ice that never melts - frost-burns, from claws. No animal did this. The Frostmane have a master "
                "who fights with frozen claws.",
     "fail": "Long dead, and the cold has kept him. How he died, you can't say.",
     "flag": "frostburn"},
    {"id": 38, "at": (-6216, 614, 4.00), "tell": "bones", "tell_name": "Trapper's Remains", "tell_m": 1.4,
     "props": [("pelt_rack", -2.2, 0.8, 0.0, 2.2), ("trapper_lamp", -1.6, -1.6, 0.0, 2.4),
               ("bear_trap", 1.1, -0.7, 0.5, 0.8), ("snowshoe", 0.8, 1.0, 4.0, 0.7),
               ("log_pile_snow", -0.6, 2.4, 0.3, 1.4)],
     "kind": "active", "skill": "Medicine", "dc": 13,
     "success": "A trapper, long dead, a broken leg splinted with his own snare-poles - and splinted well. He crawled "
                "this far. In his coat, a pouch of trade coin, a note to someone called Brenna, and his notebook: every "
                "beast of the valley, how it thinks, what calms it and what never will. You read it twice.",
     "fail": "Old bones and old rags. Whatever happened here happened a long time ago.",
     "money": 900, "grant": "Animal Handling"},
    {"id": 39, "at": (-6144, 670, 3.94), "tell": "bear_trap", "tell_name": "Tangled Snare Line", "tell_m": 0.8,
     "props": [("log_pile_snow", -1.6, 0.6, 0.3, 1.6), ("skull_wolf", 0.8, 1.0, 2.5, 0.45),
               ("boulder", -2.6, -1.4, 0.0, 2.2), ("bones", 0.4, -1.2, 1.0, 0.9), ("rope_coil", 0.9, -0.2, 0.0, 0.6)],
     "game": "knots", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A trap-line strung between two stakes, frozen into a cat's cradle by some animal that fought it.",
     "found": "Something is caught up in the knots - a bundle, swinging just off the snow.",
     "claim": "Worked free of the tangle: a trapper's bundle, oiled leather round a stoppered red vial and a strip of "
              "dried meat you decide not to eat.",
     "item": 118},
    # ------------------------------------------------------------------ the troggs' end of the valley (south)
    {"id": 40, "at": (-6588, 210, 0.81), "tell": "bones", "tell_name": "Trogg Nest", "tell_m": 1.4,
     "props": [("sack", 0.8, 0.9, 0.3, 0.8), ("iron_crate3", -1.2, 0.9, 0.7, 0.9), ("pickaxe", 0.9, -1.0, 0.6, 1.0),
               ("skull_tusk", -0.6, -1.4, 1.5, 0.9), ("snow_crate_wrecked2", -2.0, -0.4, 0.4, 1.6), ("bone_pile", 0.4, 1.8, 0.4, 0.9)],
     "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A trogg's bedding of gnawed bones and rags - and wrapped in the rags, its hoard: bent nails, a cracked "
                "spoon, a few honest coins the creature clearly thought were the least interesting thing it owned - "
                "and a mountaineer's brass whistle. You try it. It is astonishingly loud; something small and furry "
                "bolts out of the rocks a hundred paces off.",
     "fail": "Gnawed bones and rags that smell exactly as bad as they look. You give up before your nose does.",
     "money": 1100, "flag": "whistle"},
    {"id": 41, "at": (-6460, 406, 0.49), "tell": "snow_crate_wrecked", "tell_name": "Split Supply Crate", "tell_m": 1.9,
     "props": [("sack2", 1.0, -0.9, 1.0, 0.9), ("snow_crate", -1.3, 1.2, 0.4, 1.1),
               ("boulder3", -2.4, -0.6, 0.0, 2.2), ("tracks_snow", 1.6, 0.8, 0.3, 1.6)],
     "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A supply crate lies split open in the snow, a sack beside it slit and empty. The troggs have been through it.",
     "found": "Half-buried in the snow beside the crate, something catches the light.",
     "claim": "A brass compass, cracked but still swinging north. Trogg teeth-marks on the casing - one of them must "
              "have dropped it running. Troggs do love anything shiny.",
     "flag": "compass"},
    {"id": 42, "at": (-6528, 558, 5.85), "tell": "minecart", "tell_name": "Abandoned Ore Cart", "tell_m": 2.6,
     "props": [("pickaxe", 1.0, 1.4, 0.6, 1.1), ("shovel", 0.9, -1.4, 2.0, 1.4), ("lantern", -0.2, 1.6, 0.0, 0.45),
               ("iron_crate", -1.6, -1.3, 0.3, 1.1), ("dwarf_barrel", -1.5, 1.5, 0.0, 1.0), ("powder_keg", -0.3, -2.0, 0.0, 0.9)],
     "game": "pry", "kind": "active", "skill": "Investigation", "dc": 10,
     "success": "The ore cart's lid is nailed down over its bed - someone meant it to stay shut. With the boards levered "
                "up: a sack of good copper ore, a handful of silver, and a chit - 'Anvilmar mine office. Short weight. "
                "Turned back at the trogg line.' Someone has added underneath, in a different hand: 'AGAIN.'",
     "fail": "The lid's nailed fast, and you can't see what's worth the splinters. Someone else's problem.",
     "money": 3500},
    {"id": 43, "at": (-6592, 278, 0.65), "tell": "crystals", "tell_name": "Humming Crystals", "tell_m": 1.1,
     "props": [("crystals2", 0.6, 1.0, 1.2, 0.8), ("crystals2", -0.4, -1.1, 2.4, 0.7),
               ("crystals", -1.0, 0.6, 0.6, 0.9), ("snow_rock2", -2.6, 0.0, 0.3, 2.8)],
     "game": "tune", "kind": "active", "skill": "Arcana", "dc": 13,
     "success": "Old dwarven surveyors used rings of frost-crystal like this as sounding-stones: set true, the chord "
                "carries for miles. As the last stone settles into the root's voice, the frost around their foot cracks "
                "and falls away from a little stone box - a surveyor's wages, never collected.",
     "fail": "The crystals moan off-key, and whatever they were set to guard stays shut.",
     "money": 1800},
    {"id": 44, "at": (-6560, 162, 0.95), "tell": "iron_crate", "tell_name": "Toppled Supply Stack", "tell_m": 1.2,
     "props": [("iron_crate2", 0.9, 1.0, 0.5, 1.1), ("iron_crate3", -1.0, 1.3, 1.1, 1.0),
               ("dwarf_barrel", 1.2, -1.2, 1.57, 1.1), ("snow_crate2", -1.4, -1.0, 0.2, 1.1),
               ("cargo_sledge", -0.4, -3.0, 2.4, 2.4)],
     "game": "crates", "kind": "active", "skill": "Athletics", "dc": 13,
     "success": "A mountaineers' depot, knocked over by something big and left where it fell. At the bottom of the heap, "
                "under crates you shove aside one by one: a footlocker, and in it an emergency kit - rope, flint, and "
                "healing draughts still in their straw.",
     "fail": "The crates are frozen into one block. You strain until your back complains, and nothing moves.",
     "item": 118, "count": 2},
    {"id": 45, "at": (-6436, 342, 0.93), "tell": "tent_ruined", "tell_name": "Trogg-Watched Tent", "tell_m": 4.0,
     "props": [("lantern", 2.2, 0.6, 0.0, 0.5), ("iron_crate2", -0.8, 2.6, 0.6, 1.0), ("sack", 1.2, -2.2, 0.3, 0.8)],
     "game": "sneak", "kind": "active", "skill": "Stealth", "dc": 13,
     "success": "A surveyors' tent the troggs took over: one of them keeps a lantern swinging at the flap, half asleep. "
                "You cross the snow between its sweeps, slip inside and out again with what the surveyors left: a "
                "dry pack, and in it their pay and two sealed vials.",
     "fail": "The lantern swings your way and the trogg inside hoots an alarm. You back off before the rest wake up.",
     "money": 1200, "item": 118},
    # ------------------------------------------------------------------ the surveyors and their camps
    {"id": 46, "at": (-6376, 362, 1.25), "tell": "argent_chest", "tell_name": "Surveyor's Strongbox", "tell_m": 1.2,
     "props": [("tent_ruined2", -3.2, 0.6, 0.0, 4.0), ("signpost", 0.6, 2.4, 0.4, 2.2),
               ("iron_crate2", -1.0, -1.6, 0.4, 1.0), ("lantern", 0.6, -1.0, 0.0, 0.45)],
     "game": "dial", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "A dwarven strongbox with a tumbler dial, stiff with cold and made by someone who took pride in it. It "
                "gives - eventually. Inside, packed in oiled wool: a short bow of pale ash, the grip worn to the shape of "
                "one hand, strung and true after all this time. Someone meant to come back for it.",
     "fail": "The tumblers won't catch. Whoever locked this knew their business.",
     "item": 3039},
    {"id": 47, "at": (-6348, 162, 1.54), "tell": "vrykul_chest", "tell_name": "Ice-Rimed Footlocker", "tell_m": 1.3,
     "props": [("ice_shard", -1.4, 1.0, 0.4, 1.8), ("boulder", -2.2, -0.8, 0.0, 2.2),
               ("snowshoe", 0.8, -0.9, 0.8, 0.7)],
     "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 13,
     "success": "The old lock gives with a click. Inside: a mountaineer's spare gloves, worn to the shape of a climber's "
                "grip, and a little bag of coins, wrapped against the damp.",
     "fail": "The lock is rusted solid, and your pick snaps in it.",
     "money": 1200, "item": 4307},
    {"id": 48, "at": (-6276, 238, 1.84), "tell": "map_table", "tell_name": "Weathered Map Table", "tell_m": 2.0,
     "props": [("surveyor_scope", -0.4, -2.0, 0.6, 1.7), ("banner_stand", -1.6, 1.8, 0.0, 2.6),
               ("sack2", 0.6, 1.8, 0.8, 0.9), ("iron_crate3", -1.6, -0.2, 0.3, 0.9)],
     "game": "stars", "kind": "active", "skill": "History", "dc": 13,
     "success": "A surveyors' sighting table, its chart pinned under stones: the valley's ridges, and over them the "
                "night sky with one figure inked in - the Ram, the mountaineers' own. Find it overhead and the chart's "
                "pin-holes line up on a cairn below the ridge: under it, oilcloth and coins.",
     "fail": "A chart of ridges and stars, half washed away. Whatever it marked, the snow has it now.",
     "money": 1400},
    {"id": 49, "at": (-6324, 222, 1.64), "tell": "forge", "tell_name": "Snowbound Field Forge", "tell_m": 2.2,
     "props": [("anvil", 1.3, 0.9, 0.4, 1.0), ("bellows", -0.4, 1.7, 1.57, 1.3),
               ("dwarf_barrel", 0.9, -1.5, 0.0, 1.0), ("log_pile_snow", -1.4, -1.6, 0.4, 1.4),
               ("pickaxe", 1.5, -0.4, 1.0, 1.0)],
     "game": "forge", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A mountaineers' field forge, banked and left. You get the coals alight and work the bellows until the "
                "heat holds - and the half-finished blade on the anvil takes its edge at last: a little dwarven dagger, "
                "the ram of Coldridge on the pommel.",
     "fail": "The coals won't catch, or won't stay caught. The blade on the anvil stays a lump of grey iron.",
     "item": 2139},
    {"id": 50, "at": (-6200, 270, 2.18), "tell": "campfire", "tell_name": "Cold Camp", "tell_m": 1.4,
     "props": [("log_pile_snow", 0.2, 1.6, 1.57, 1.6), ("sack", -1.2, 1.0, 1.3, 0.8),
               ("lantern", -1.0, -1.2, 0.0, 0.45), ("boulder3", -3.0, -1.5, 0.0, 2.2)],
     "game": "shards", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A cold campfire in a hollow out of the wind, a log rolled up to sit on. Someone sat here a long while, "
             "and not so long ago.",
     "found": "Under the log, a slate - snapped into pieces, with marks scratched across it.",
     "claim": "Fitted back together the slate is a bard's: four notes scratched in a row, and a line beneath - 'the old "
              "ward-stones still answer to this - try the frosted one.' Wrapped with the pieces, a purse of coins and a "
              "silver tuning fork. You hum the four notes until you have them by heart.",
     "money": 1500, "flag": "bard_air"},
    {"id": 51, "at": (-6232, 206, 1.96), "tell": "ward_stone", "tell_name": "Frost-Rimed Ward-Stone", "tell_m": 1.8,
     "props": [("ice_shard", -1.0, -1.3, 0.9, 1.6), ("boulder", -2.0, 1.0, 0.0, 2.2),
               ("boulder3", -2.6, -2.2, 0.4, 2.2)],
     "game": "song", "hint": "bard_air", "kind": "active", "skill": "Arcana", "dc": 14,
     "success": "The frost on the stone isn't natural - it's a ward, old and patient, and it is listening. Not for a "
                "word: for a tune. Four notes, sung to it in the right order, and it will let go of whatever it's "
                "keeping cold.",
     "fail": "Frost on a stone. If there's more to it, it isn't telling you.",
     "money": 2500, "item": 118, "count": 2},
    {"id": 52, "at": (-6156, 202, 2.17), "tell": "runestone", "tell_name": "Toppled Waystone", "tell_m": 2.2,
     "props": [("boulder", 0.9, -0.9, 0.4, 0.8), ("boulder3", 1.1, -0.2, 2.0, 0.6),
               ("boulder", 0.6, -1.5, 1.0, 0.7), ("boulder3", -2.4, 0.4, 0.0, 2.2)],
     "game": "stack", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A waystone the mountaineers raised, and beside it the cairn that marked it - fallen in a heap.",
     "found": "Something bright lies under the fallen stones. Set them back up, carefully, the way they stood.",
     "claim": "The cairn stands again, and in its heart, where the builders left it for luck: a blue glass bead and a "
              "few old coins. Pretty, and worth something to someone.",
     "money": 900},
    {"id": 53, "at": (-6124, 630, 3.78), "tell": "runestone", "tell_name": "Khaz Runestone", "tell_m": 2.2,
     "props": [("dwarf_ruin", -2.2, 1.4, 0.3, 2.6), ("boulder", -1.2, -1.6, 0.0, 2.2)],
     "game": "runes", "kind": "active", "skill": "History", "dc": 14, "free": "Dwarf",
     "success": "Old Khaz runes, half scoured away by the wind: 'Here the Ironforge surveyors cached their wages against "
                "the trogg-winter.' Beneath the stone, wrapped in oilcloth, a little purse of old coins.",
     "free_text": "Your eyes read the old Khaz runes at a glance.",
     "fail": "Runes. Old ones. Whatever they say, they're keeping it to themselves.",
     "money": 5000},
    # ------------------------------------------------------------------ the wild valley
    {"id": 54, "at": (-6388, 518, 5.50), "tell": "skull_wolf", "tell_name": "Gnawed Wolf Kill", "tell_m": 0.6,
     "props": [("bones", -0.3, 0.9, 1.7, 1.3), ("tracks_snow", 1.6, 0.4, 0.3, 1.8),
               ("tracks_snow", 3.4, 0.9, 0.3, 1.8)],
     "game": "tracks", "kind": "active", "skill": "Survival", "dc": 10,
     "success": "Wolf sign, and old. You follow the drag of their kill back along the ridge to where it fell, and under "
                "the bones there you find what the poor beast was carrying: a forgotten pouch of coins, the drawstring "
                "chewed to a wet knot.",
     "fail": "Bones, picked clean. The wolves leave nothing for anyone else.",
     "money": 800},
    {"id": 55, "at": (-6416, 402, 0.73), "tell": "snowpile2", "tell_name": "Wind-Packed Drift", "tell_m": 3.0,
     "props": [("boulder3", -2.6, -0.4, 0.8, 3.2)],
     "game": "dig", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "Snow has drifted against a boulder on the hillside, smooth and untouched.",
     "found": "The drift isn't quite smooth: the end of a wooden haft pokes out of it, bound in frozen leather.",
     "claim": "A frozen satchel, lost by some long-gone traveller, the coins inside cold enough to sting - and beside it "
              "the thing the haft belongs to: a great two-handed hammer with the Coldridge mountaineers' ram stamped on "
              "the head. The frost falls off it in one piece. It was made to be used.",
     "money": 1200, "item": 3103},
    {"id": 56, "at": (-6192, 474, 3.17), "tell": "boulder", "tell_name": "Frost-Split Boulder", "tell_m": 2.6,
     "props": [("boulder3", 1.2, -1.6, 0.0, 2.2), ("boulder", 1.6, 1.4, 2.0, 0.9),
               ("boulder3", 1.2, 2.0, 0.7, 0.6)],
     "game": "geode", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A grey boulder, split by a hundred winters of frost, its pieces lying where they fell.",
     "found": "One of the fallen pieces is too round - and far too heavy for its size.",
     "claim": "A geode, hollow and lined with amethyst teeth the colour of dusk. Prised loose, the best of the crystals "
              "makes a fine dark gem - a jeweller would pay for it.",
     "item": 1210},
    {"id": 57, "at": (-6304, 402, 2.06), "tell": "ice_rock", "tell_name": "Block of Old Ice", "tell_m": 1.6,
     "props": [("boulder", -1.6, 0.8, 0.0, 2.2), ("ice_shard", -0.8, -1.3, 0.6, 1.2)],
     "game": "ice", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Old ice has seams, if you know where to look - and this has one, right down the middle. Frozen in the "
                "heart of it: a hunter's coin pouch, lost through a crack in the stream one winter.",
     "fail": "The ice is as hard as iron and you can't find a seam to work at.",
     "money": 1400},
    {"id": 58, "at": (-6300, 600, 4.41), "tell": "log_pile_snow", "tell_name": "Snowed-Over Woodpile", "tell_m": 1.8,
     "props": [("boulder3", -2.2, 0.0, 0.3, 3.2), ("sack2", 1.0, 1.0, 0.6, 0.9), ("stump", 1.2, -1.2, 0.0, 1.0)],
     "kind": "passive", "skill": "Perception", "dc": 10,
     "look": "Someone's winter wood, stacked against the rock and forgotten under a hand's depth of snow.",
     "found": "A bundle wrapped in oilcloth has been tucked in among the logs.",
     "claim": "A thick wool cape, oddly warm, and a few coppers knotted into its hem. Whoever cut this wood meant to "
              "come back for both.",
     "money": 300, "item": 2580},
    {"id": 59, "at": (-6420, 620, 5.20), "tell": "snowpile3", "tell_name": "Rooted-Up Snow", "tell_m": 3.5,
     "props": [("skull_tusk", 1.2, 0.8, 2.1, 0.8), ("tracks_snow", 1.8, -1.0, 0.9, 1.6)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A patch of snow churned up where the boars have been rooting.",
     "found": "The boars have dug something up and lost interest in it.",
     "claim": "A dented tin of dwarven tea, and a few coppers tucked in the lid. The boars clearly preferred the turnips.",
     "money": 400},
    {"id": 60, "at": (-6540, 758, 5.32), "tell": "skull_yeti", "tell_name": "Skull-Marked Den", "tell_m": 1.0,
     "props": [("skull_tusk", 0.9, -0.8, 0.9, 0.8), ("skull_wolf", 0.8, 0.9, 2.0, 0.45),
               ("skull_wolf", -0.3, 1.2, 3.0, 0.45), ("bones", -1.0, -0.6, 2.4, 1.0),
               ("tracks_snow", 2.2, 1.2, 0.8, 1.8), ("boulder3", -2.4, 0.2, 0.2, 2.8)],
     "kind": "active", "skill": "Survival", "dc": 12, "free": "Barbarian",
     "success": "A ring of skulls - a young wolf's den marker, and the tracks say the yearling is out hunting. You circle "
                "in downwind and reach into the hollow behind the skulls before it's back: a hunter's dropped coin "
                "pouch, chewed but whole, tucked among the bones.",
     "free_text": "You know a den marker when you see one, and how long its owner stays away.",
     "fail": "Skulls in a ring, scattered tracks. Somewhere behind them, something growls. You leave them be.",
     "money": 900},
]

# stock quest givers the old treats took the spots of (gone for good: the valley's own people say their piece)
REMOVE_CREATURES = [331, 472]
