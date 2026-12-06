"""SPOILERS. Razorman Christmas's treats - small discoveries off the road north - and its magic items. With --campaign
razorman, tools/make_treats_sql.py builds these instead of the main campaign's (format: tools/treats_coldridge.py).

Rebuilt 2026-12-05 the newer way (Mason: "similar to the custom treats we did in coldridge that are more detailed with
objects ... flesh em out make em polished"): each find is a small scene of real models (tools/props.py - the Barrens,
Durotar, Razorfen, centaur, tauren, orc, goblin and Winter Veil sets) on a spot picked on the terrain near the road, at
the road's level, tucked against a bank, a boulder or brambles and clear of the fights (`at`: x, y, facing - the
facing toward the open ground and the road). Orgrimmar's floors are buildings, so its finds stand where the city's
people stood (`at` with the height, `seat: "tell"`: the dressing at the find's own height). The pictures:
`python tools/scene_shots.py rm:DOWNS` (and the other zones' names).

The clue flags the conversations read are kept, with what they mean: korkron_buckle (301, 305), waybill (302, 326),
carved_boar (309), razormane_totem (306), kolkar_horn (317), feast_carrots (318), olgra_ornament (324). A song pair runs
the length of the road: a pup's carol in the Downs (thornfeast_carol) opens a music box in the Warchief's hoard. Four
thorny weapons are found on the way, and four more magic pieces (a ring, a cape, boots, a medallion); the Winter Veil
gear is what Act V's encounters pay (tools/rm_act5.py REWARDS).

Props: (key, dx, dy, turn, metres) round the find - dx metres in front of it (toward whoever walks up; negative is
behind), dy to its own left, turned from its facing, the prop's longest side in metres.
"""
import types

from rm_world import TAURAJO_BOX, CITY_BOX


def _zone(name, level, treats):
    m = types.ModuleType(name)
    m.LEVEL, m.TREATS = level, treats
    return m


# ---------------------------------------------------------------------------------------------- Act I: the Downs
DOWNS = _zone("rm_treats_downs", 1, [
    {"id": 601, "at": (-4627, -2414, 2.61), "tell": "orc_crate_broken", "tell_name": "Trampled Gift Crate", "tell_m": 1.2,
     "props": [("xmas_gift2", 0.7, 0.9, 0.6, 0.6), ("xmas_lights_broken", 0.4, -1.1, 0.3, 1.4),
               ("barrens_bush", -2.4, 1.2, 0.0, 2.6), ("winter_bush", -1.6, -1.8, 0.4, 1.8),
               ("xmas_gift", 1.2, -0.3, 1.2, 0.5)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A gift crate smashed flat in the brambles, paper and tinsel trodden into the snow. Hoof-prints all round "
             "it - big ones, iron-shod, a lot of them.",
     "found": "Something black and iron is trodden into the slush under the boards.",
     "claim": "A belt buckle, black iron, a wolf's head on it: Kor'kron issue. Somebody lost it in a hurry - maybe "
              "while carrying something heavy, like a tree.",
     "flag": "korkron_buckle"},
    {"id": 602, "at": (-4741, -2312, 1.30), "tell": "orc_crate_broken", "tell_name": "Wrecked Gift-Sled", "tell_m": 1.4,
     "props": [("xmas_gift3", 0.9, 0.8, 0.4, 0.6), ("rope_coil", 0.8, -0.9, 0.0, 0.6),
               ("fallen_branch", 0.6, 1.8, 1.2, 2.2), ("winter_bush", -1.0, 2.0, 0.0, 1.4),
               ("xmas_lights_broken", 0.2, 1.7, 1.0, 1.2)],
     "game": "pry", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A goblin gift-sled, one runner snapped clean off, left in the brambles. The seat-box is jammed; you lever it open "
                "nail by nail. Ribbon, a broken bell, and a folded paper with a wolf's head seal: 'CAMP TAURAJO. Hold the "
                "toymaker for the Warchief's escort. By order.' A waybill.",
     "fail": "Splinters, ribbon and a jammed box. Whatever's in it stays in it.",
     "money": 300, "flag": "waybill"},
    {"id": 603, "at": (-4645, -2255, 4.83), "tell": "orc_firepit", "tell_name": "Kicked-Over Feast Fire", "tell_m": 1.6,
     "props": [("qb_trough", -1.4, 0.9, 0.5, 1.6), ("boar_skull", 0.9, -0.8, 2.0, 0.8),
               ("xmas_stocking", -0.6, -1.4, 1.2, 0.6), ("orc_jar", 1.0, 0.9, 0.0, 0.5),
               ("winter_bush", -2.6, -0.6, 0.0, 1.6)],
     "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "The ashes of the Thornfeast fire, scattered and kicked about. Somebody's stocking lies in the slush beside "
             "the trough, still pinned to nothing.",
     "found": "In the ashes, something small that didn't burn.",
     "claim": "A little carved boar, no longer than your thumb, every bristle picked out with a knife's point. "
              "Mangletooth's work: he carves one for every pup at Thornfeast. This one never got given.",
     "flag": "carved_boar"},
    {"id": 604, "at": (-4426, -2189, 1.83), "tell": "bone_pile", "tell_name": "Heaped Thorn-Cuttings", "tell_m": 1.4,
     "props": [("qb_post", -1.6, 0.8, 0.0, 2.6), ("barrens_bush", -2.2, -1.4, 0.5, 2.4),
               ("shovel", 0.9, 0.8, 0.9, 1.2), ("winter_bush", 1.4, -1.2, 0.0, 1.2)],
     "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Thorn-cuttings heaped too neatly over soft earth: a warrior's cache, the Razorfen way, a carved post to "
                "mark it. You dig. Under it, wrapped in greased hide, a long thorn of a dagger - black, and sharp as the "
                "day it was grown.",
     "fail": "A heap of cut thorns by a carved post. If it's hiding something, it hides it well.",
     "item": 6681},
    {"id": 605, "at": (-4560, -2300, 2.63), "tell": "qb_post", "tell_name": "Shrine-Post of Agamaggan", "tell_m": 3.2,
     "props": [("qb_trough", 0.9, 0.0, 1.57, 1.4), ("xmas_gift", 1.0, 0.9, 0.3, 0.5),
               ("orc_brazier", 0.4, -1.3, 0.0, 1.0), ("boar_skull", 0.2, 1.2, 0.0, 0.8),
               ("winter_bush", -1.2, 1.8, 0.0, 1.4)],
     "game": "runes", "kind": "active", "skill": "Religion", "dc": 12,
     "success": "A shrine of Agamaggan, the old boar carved into the post. The prayer-stones on its trough light one "
                "after another, the order the elders chant them in. You touch them in the same order - and the vines part, "
                "and the offerings left there for Thornfeast are yours to spend on it: coins, a little honey-cake, a "
                "lantern-oil flask.",
     "fail": "The stones light, and you lose the order halfway. The shrine goes quiet.",
     "money": 600, "item": 17197, "count": 2},
    {"id": 629, "at": (-4672, -2300, 1.10), "tell": "xmas_tree", "tell_name": "Pups' Thorn-Tree", "tell_m": 2.4,
     "props": [("xmas_gift", 0.9, 0.7, 0.4, 0.5), ("xmas_gift3", 0.8, -0.8, 1.0, 0.55),
               ("xmas_lights_broken", 0.4, 1.4, 0.6, 1.2), ("qb_leanto", -2.6, 0.4, 3.14, 3.0),
               ("nutcracker", 1.2, 0.1, 0.0, 0.8)],
     "game": "knots", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A little thorn-bush dressed as a Winter Veil tree by somebody's pups: bells, ribbon and a wooden "
             "nutcracker nobody wanted, all of it knotted up together on the branches.",
     "found": "A string of bells is tangled through it - and there are marks cut into the bells.",
     "claim": "Untangled, the bells hang in a row, and each one is notched: one, three, two, four. Strike them in that "
              "order and they ring the Thornfeast carol, the one every Razorfen pup knows - the air of the old song 'Bring "
              "the Thorn Home'. A purse is knotted at the end of the string: the pups' savings for the feast. You hum "
              "the carol until it's stuck in your head.",
     "money": 400, "flag": "thornfeast_carol"},
    {"id": 630, "at": (-4486, -2123, 5.99), "tell": "snowball_mound", "tell_name": "Snowball Fort", "tell_m": 1.6,
     "props": [("qb_pinata", -4.0, 0.2, 3.14, 1.2), ("qb_post", -4.4, 1.2, 0.0, 2.6),
               ("winter_bush", -0.4, 1.8, 0.0, 1.8), ("winter_bush", -0.2, -1.8, 0.6, 1.6),
               ("xmas_stocking", 0.7, 0.9, 0.0, 0.6)],
     "game": "sling", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A pups' snowball fort, and a quillboar piñata hung from a post across the way - the game every Razorfen "
                "camp plays on Thornfeast Eve. You pack a hard one, wait for the wind, and let fly. The piñata bursts: "
                "sweets, a shower of copper, and a fat little cookie in red paper.",
     "fail": "Your snowballs sail wide. Somewhere behind a bramble, a pup laughs at you.",
     "money": 500, "item": 21254, "count": 2},
    {"id": 631, "at": (-4768, -2231, 5.62), "tell": "orc_shield", "tell_name": "Dropped Kor'kron Shield", "tell_m": 0.9,
     "props": [("horde_banner", -1.8, 0.6, 0.2, 2.6), ("orc_crate", 0.8, -1.0, 0.7, 0.9),
               ("winter_bush", -1.4, -1.6, 0.0, 1.4), ("xmas_gift2", 1.1, 0.6, 2.0, 0.55)],
     "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "A black shield face-down in the snow, a Horde banner jammed into the ground beside it like a claim. One "
             "of the gift crates lies where it was dropped.",
     "found": "Under the shield, a satchel strap.",
     "claim": "A raider's kit-satchel: rations, a pay-purse, and a red healing draught. Whoever dropped this left in a "
              "hurry - and without his shield, which can't have gone down well with his sergeant.",
     "money": 500, "item": 118},
    {"id": 632, "at": (-4780, -2264, 5.98), "tell": "barrens_bush", "tell_name": "Present in the Brambles", "tell_m": 2.6,
     "props": [("xmas_gift3", 0.3, 0.0, 0.4, 0.55), ("qb_post", -1.6, -1.6, 0.0, 2.4),
               ("winter_bush", 1.4, 1.2, 0.0, 1.2), ("xmas_lights_broken", 1.0, -1.2, 0.0, 1.2)],
     "kind": "active", "skill": "Acrobatics", "dc": 11,
     "success": "A present flung into the thorn-bush when the raiders tore the gift sacks open, wedged where nobody could "
                "reach. You can. You wriggle in between the thorns and out again, scratched and triumphant: a pup's "
                "present, and the tag on it says it's for 'whoever finds it'.",
     "fail": "The thorns win. The present stays in the middle of the bush, and you leave with less of your coat.",
     "money": 300, "item": 17197, "count": 2},
    {"id": 633, "at": (-4693, -2366, 0.61), "tell": "map_table", "tell_name": "Toymaker's Bench", "tell_m": 1.8,
     "props": [("qb_leanto", -2.2, 0.0, 3.14, 3.2), ("orc_barrel", -0.8, 1.6, 0.0, 0.9),
               ("nutcracker", 0.4, 0.4, 0.0, 0.7), ("xmas_gift", 0.4, -0.5, 0.6, 0.45),
               ("lantern", -0.6, -1.4, 0.0, 0.45), ("sack", 0.9, 1.4, 0.4, 0.8)],
     "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "Mangletooth's open-air bench, under a lean-to out of the wind: half-carved toys, whittling knives laid out "
                "in order, a nutcracker with one jaw still to do. Under the bench, in a box with a false bottom, the "
                "toymaker's savings - and a note in a careful hand: 'For next year's wood. Don't tell the elders.'",
     "fail": "Toys, shavings, a nutcracker with half a jaw. You don't find anything that isn't sawdust.",
     "money": 800},
])

# ---------------------------------------------------------------------------------------------- Act I: the Thorn Road
THORN_ROAD = _zone("rm_treats_thornroad", 2, [
    {"id": 606, "at": (-3967, -1649, 5.95), "tell": "strider_skull", "tell_name": "Staked Skulls", "tell_m": 1.0,
     "props": [("qb_post", -1.4, 0.8, 0.0, 2.8), ("qb_post", -1.2, -1.2, 0.4, 2.4),
               ("boar_skull", 0.4, 1.0, 1.4, 0.8), ("barrens_bush", -3.0, 0.2, 0.0, 2.6),
               ("orc_hanging_bones", -1.0, 0.0, 0.0, 1.4)],
     "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Skulls on carved posts in the long grass - Razormane marks, the kind that say 'ours'.",
     "found": "Behind the posts, a fallen pole with feathers on it.",
     "claim": "A Razormane war-totem: carved tusks, raptor feathers, the bloodbristle sign. Some war-band lost it when "
              "the Kor'kron drove them off this ground - and they'll want it back.",
     "flag": "razormane_totem"},
    {"id": 607, "at": (-3859, -1838, 6.12), "tell": "orc_crate2", "tell_name": "Spilled Wagon-Load", "tell_m": 1.5,
     "props": [("orc_crate2", -0.2, 1.4, 0.3, 1.3), ("orc_crate", 0.6, -1.0, 1.1, 1.0),
               ("orc_crate_broken", -1.0, -1.6, 0.4, 1.2), ("xmas_gift2", 1.2, 0.6, 0.9, 0.6),
               ("xmas_gift3", 1.0, -1.8, 0.0, 0.6), ("fallen_branch", -2.2, 0.4, 0.3, 2.6)],
     "game": "crates", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A gift wagon's load, tipped in the grass when its axle broke and the wagon was dragged off. You heave the crates off one another: "
                "most are empty, but the bottom one is full of a kodo-driver's road kit.",
     "fail": "Crates, and more crates, all wedged. You give up before your back does.",
     "money": 800, "item": 118, "count": 2},
    {"id": 608, "at": (-3706, -1562, 3.95), "tell": "stump", "tell_name": "Old Thornroot", "tell_m": 1.4,
     "props": [("durotar_rock", -2.6, 0.4, 0.0, 3.0), ("barrens_bush", -1.2, 2.0, 0.6, 2.2),
               ("shovel", 0.9, -0.8, 1.2, 1.2), ("kodo_bone3", 1.4, 1.0, 2.2, 1.2)],
     "game": "dig", "kind": "active", "skill": "Nature", "dc": 13,
     "success": "Thornroot - the old kind, from before the Barrens dried - grows out of the cracked rock here, and "
                "you know how to look for it. Dug out whole, one gnarled root has dried as hard as iron, with the "
                "thorns still on it. It sits in your hand like it was always a club.",
     "fail": "Roots and rocks. Nothing worth the digging.",
     "item": 5587},
    {"id": 609, "at": (-3895, -1904, 2.74), "tell": "kodo_bone2", "tell_name": "Raptors' Kill", "tell_m": 2.8,
     "props": [("tauren_sack", 1.0, 0.9, 0.5, 0.8), ("kodo_bone3", 1.4, -1.0, 1.0, 1.2),
               ("barrens_bush", -2.2, -1.4, 0.0, 2.2), ("winter_bush", 0.4, 1.8, 0.0, 1.2)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A raptor's kill, picked clean, a little off the road. Its pack lies split open beside it.",
     "found": "Among the bones, a pouch the raptors didn't want.",
     "claim": "A trader's purse, and a stoppered vial still whole. The trader, you suspect, didn't make it.",
     "money": 900},
    {"id": 634, "at": (-4021, -1760, 3.95), "tell": "termite_mound", "tell_name": "Humming Termite Mound", "tell_m": 2.8,
     "props": [("orc_jar", 1.0, 0.8, 0.0, 0.5), ("orc_firepit", 1.4, -0.8, 0.0, 1.0),
               ("barrens_bush", -1.6, 1.8, 0.0, 2.2), ("kodo_bone3", 0.8, 1.8, 1.4, 1.0)],
     "game": "smoke", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Barrens termites, and a hole knocked in their mound where something was pushed in - a smuggler's old "
                "trick: the bugs guard the stash. A smudge-fire's been laid ready beside it. You keep the smoke on the "
                "angry ones until the swarm settles, and reach in: a waxed bundle of silver and two loaves of trail-bread, "
                "wrapped tight enough that the termites never got in.",
     "fail": "The termites boil out angrier than the smoke can calm. You back off, slapping.",
     "money": 900, "item": 4541, "count": 2},
    {"id": 635, "at": (-3676, -1670, 2.40), "tell": "qb_post", "tell_name": "Razormane Lookout Post", "tell_m": 3.4,
     "props": [("orc_hanging_bones", 0.2, 0.6, 0.0, 1.6), ("durotar_rock2", -2.0, 1.2, 0.0, 3.2),
               ("boar_skull", 0.8, -0.6, 0.6, 0.8), ("rope_coil", 0.9, 0.4, 0.0, 0.7),
               ("orc_firepit", 1.6, 1.4, 0.0, 1.0), ("tauren_sack", -0.6, -1.4, 0.0, 0.8)],
     "game": "climb", "kind": "active", "skill": "Athletics", "dc": 12,
     "success": "A Razormane lookout post, notched for climbing. You go up it hold by hold. From the top the Thorn Road "
                "runs north all the way to the haze - and tied up here out of reach, where a lookout keeps what he's "
                "skimmed off the war-band: a pouch of trade-silver and a flask of something red.",
     "fail": "Halfway up, a notch breaks. You come down faster than you went up.",
     "money": 700, "item": 118},
    {"id": 636, "at": (-4099, -1853, 0.48), "tell": "bear_trap", "tell_name": "Razormane Snare", "tell_m": 0.9,
     "props": [("tauren_basket", 0.6, 1.0, 0.0, 0.9), ("qb_post", -1.4, -0.8, 0.0, 2.2),
               ("barrens_bush", -2.0, 1.4, 0.0, 2.2), ("strider_skull", 0.9, -0.9, 2.4, 0.8)],
     "game": "wire", "kind": "active", "skill": "Sleight of Hand", "dc": 13,
     "success": "A Razormane snare set over a basket of bait - and the bait is a trader's stolen goods. The trigger-wire "
                "runs down a groove in the post. You slide your knife along it without a touch, the jaws stay open, and "
                "the basket is yours: silver and a Smokywood fruitcake still in its tin.",
     "fail": "Your hand slips. The jaws slam shut on the basket, and on everything in it.",
     "money": 800, "item": 17197, "count": 3},
    {"id": 637, "at": (-3886, -1643, 3.88), "tell": "kodo_skulls", "tell_name": "Pilgrim's Cairn", "tell_m": 1.6,
     "props": [("dreamcatcher", -1.0, 0.8, 0.0, 1.6), ("durotar_rock", -2.6, -0.6, 0.6, 2.6),
               ("xmas_wreath", -0.5, -1.0, 0.0, 1.0), ("winter_bush", 1.0, 1.2, 0.0, 1.2)],
     "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A pilgrim's cairn of kodo skulls, a dreamcatcher hung over it and a holly wreath laid at its foot - a "
             "Razorfen who walked to the Downs for Thornfeast and never got there.",
     "found": "Pushed down between two skulls, a glint of thorn-wood.",
     "claim": "A ring of braided thornvine, grown and not carved, still sharp: a pilgrim's ring, the kind the Razorfen "
              "elders give for a long walk well made. Whoever wears it is hard to lay hands on.",
     "item": 5007},
    {"id": 638, "at": (-3988, -1856, 0.55), "tell": "qb_leanto", "tell_name": "Bristleback Hide", "tell_m": 3.0,
     "props": [("campfire", 1.2, 0.4, 0.0, 1.2), ("tauren_sack", -0.6, 1.2, 0.3, 0.8),
               ("strider_skull", 1.0, -1.0, 1.6, 0.8), ("barrens_bush", -2.4, -1.2, 0.0, 2.4)],
     "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A Bristleback scout's hide, long cold: a lean-to, a ring of stones, a bedroll gone stiff. Under the "
                "bedroll, a strip of hide covered in a hunter's marks - where water lies under the dry ground, which "
                "grasses mean a raptor's den, how a quillboar walks the Barrens for a week on nothing. You read it until "
                "you've got it by heart.",
     "fail": "A cold camp and a stiff bedroll. Whoever slept here took what mattered.",
     "money": 400, "grant": "Survival"},
    {"id": 639, "at": (-3919, -1868, 1.56), "tell": "goblin_tnt_wagon", "tell_name": "Smokywood Delivery Cart", "tell_m": 3.4,
     "props": [("orc_crate2", 1.6, 0.8, 0.5, 1.1), ("xmas_gift", 1.4, -1.0, 0.0, 0.5),
               ("powder_keg", 1.0, -0.2, 0.0, 0.7), ("winter_bush", -2.2, 1.2, 0.0, 1.6)],
     "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Smokywood Pastures delivery cart, abandoned when the Kor'kron came up the road - its goblin driver had "
                "the sense to run. The manifest's still nailed to the seat. Half of it is presents; the other half is "
                "'NOT FOR CHILDREN - FIRE-OIL'. You take a purse, and very carefully, two flasks of the other half.",
     "fail": "Crates stencilled DANGER in goblin and in Common. You decide not to find out.",
     "money": 1000, "item": 16005, "count": 2},
    {"id": 640, "at": (-3706, -1613, 3.13), "tell": "kodo_bone", "tell_name": "Kodo's Last Rest", "tell_m": 6.0,
     "props": [("kodo_egg", 1.4, 0.6, 0.0, 0.8), ("kodo_horns", 1.6, -1.2, 0.6, 1.1),
               ("burned_totem", -3.0, 1.6, 0.0, 2.6)],
     "kind": "active", "skill": "Religion", "dc": 11,
     "success": "An old kodo walked here to die, the way they do, and the tauren left a burned totem to mark it. You show "
                "the bones the respect the Razorfen show their own. Tucked in a basket of shed horns at its side, a "
                "tauren's offering for its spirit - coins, and a twist of herbs that smells of rain.",
     "fail": "Great white bones in the grass. Whatever was here for the taking, you don't feel right taking it.",
     "money": 1000},
])

# ---------------------------------------------------------------------------------------------- Act II: Camp Taurajo
TAURAJO = _zone("rm_treats_taurajo", 3, [
    {"id": 610, "at": (-2340, -1992, 5.80), "tell": "orc_barrel", "tell_name": "Tapped Barrel", "tell_m": 1.0,
     "props": [("orc_barrel", -0.8, 1.0, 0.4, 1.0), ("orc_crate2", -1.0, -1.0, 0.2, 1.2),
               ("tauren_sack", 0.6, 1.2, 0.0, 0.8), ("orc_jar", 0.8, -0.7, 0.0, 0.5)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "The inn's stores, stacked out back: barrels, sacks, a crate of mugs.",
     "found": "One barrel has been tapped and hidden behind the others.",
     "claim": "Egg nog - the real thing, with the spirits in - and a purse somebody was keeping for the Winter Veil "
              "they weren't allowed to have.",
     "money": 1200, "item": 17198, "count": 3},
    {"id": 611, "at": (-2337, -1917, 3.09), "tell": "treasure_chest", "tell_name": "Confiscations Chest", "tell_m": 1.1,
     "props": [("xmas_wreath", -0.8, 1.2, 0.0, 1.0), ("xmas_gift2", 0.7, 1.0, 0.6, 0.55),
               ("horde_banner", -1.6, -0.8, 0.0, 2.6), ("orc_crate", 0.8, -1.0, 0.3, 0.9)],
     "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 14,
     "success": "The camp's confiscations chest, locked with a tauren padlock the size of your head. It gives. Inside, "
                "everything Taurajo's braves were made to hand over: carols on bark, wreaths, and a quillboar shank "
                "of boar's tusk taken off some Razorfen trader at the gate.",
     "fail": "The padlock wins. You leave before somebody comes to see what the scratching is.",
     "item": 6691},
    {"id": 612, "at": (-2442, -1866, 0.84), "tell": "durotar_rock", "tell_name": "Loose Stone by the Chimes", "tell_m": 1.3,
     "props": [("tauren_lamp_broken", -1.2, 1.0, 0.0, 1.4), ("wind_chimes", -1.4, -0.6, 0.0, 1.4),
               ("tauren_basket", 0.8, 1.0, 0.0, 0.8)],
     "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A brave's hiding place behind the palisade: a hollow under a flat stone, where the chimes would warn him "
                "anyone was coming. In it, a little pile of coins and a carved kodo - a Winter Veil present that never "
                "got wrapped.",
     "fail": "Stones and wind-chimes. You don't find anything that isn't a stone.",
     "money": 1000},
    {"id": 641, "at": (-2382, -1947, 1.45), "tell": "tauren_drum", "tell_name": "Brave's Hand-Drum", "tell_m": 0.9,
     "props": [("tauren_totem", -2.2, 0.0, 0.0, 3.0), ("kodo_hide", -1.0, 1.4, 0.4, 2.0),
               ("peace_pipe", 0.8, -0.9, 0.0, 1.0), ("tauren_sack", 0.7, 1.0, 0.0, 0.8)],
     "game": "drum", "kind": "active", "skill": "Performance", "dc": 12,
     "success": "A brave's hand-drum left by the totem, its skin painted with the Winter Veil round the tauren play for "
                "the Earth Mother's long night. You play it as it's painted, each beat when the ring closes - and the "
                "braves listening from the tents are grinning by the end. One of them leaves you something on the drum: "
                "a pouch, 'for the next one'.",
     "fail": "You lose the beat. A brave winces from across the camp.",
     "money": 1400},
    {"id": 642, "at": (-2409, -2025, 4.78), "tell": "kodo_hide", "tell_name": "Half-Painted Hide", "tell_m": 2.2,
     "props": [("tauren_basket", 1.0, 1.0, 0.0, 0.8), ("tauren_basket", 1.2, -0.8, 0.6, 0.7),
               ("dreamcatcher", -1.4, 0.4, 0.0, 1.6), ("wind_chimes", -1.2, -1.2, 0.0, 1.4)],
     "game": "dye", "kind": "active", "skill": "Religion", "dc": 13,
     "success": "A Winter Veil hide-painting, half made and abandoned when the decree came down: Greatfather Winter on a "
                "stretched kodo hide, his coat still bare. The baskets of paint-earth stand ready. You mix the colours "
                "until his coat is the right deep red and finish it for whoever started it. Tucked under the last basket, a shaman's "
                "thanks for anyone who would: silver, and two flasks.",
     "fail": "The colours go muddy. Greatfather Winter's coat ends up the colour of a puddle.",
     "money": 900, "item": 118, "count": 2},
    {"id": 643, "at": (-2415, -1908, 0.12), "tell": "travois", "tell_name": "Kodo-Herder's Travois", "tell_m": 3.0,
     "props": [("kodo_horns", 1.2, 1.0, 0.4, 1.0), ("animal_cage", -0.6, -1.8, 0.0, 1.4),
               ("tauren_sack", 1.0, -0.9, 0.0, 0.8)],
     "kind": "active", "skill": "Animal Handling", "dc": 13,
     "success": "A kodo-herder's travois, and a calf in the pen beside it bawling for its feed. You calm it the way the "
                "herders do, a hand on the brow and a low hum, and fill its trough. Its herder, watching from the gate, "
                "comes over and presses her spare boots on you: 'Kodo-rustler's boots. You'll want them on the Gold Road.'",
     "fail": "The calf bawls louder. A herder comes running and shoos you off.",
     "item": 15697},
])

# ---------------------------------------------------------------------------------------------- Act III: the Gold Road
GOLD_ROAD = _zone("rm_treats_goldroad", 4, [
    {"id": 613, "at": (-1161, -2109, 0.14), "tell": "kodo_bone3", "tell_name": "Bones by the Hot Spring", "tell_m": 1.6,
     "props": [("centaur_spears", -2.0, 0.8, 0.3, 2.8), ("centaur_banner", -2.4, -1.4, 0.0, 3.0),
               ("strider_skull", 0.9, 0.9, 1.2, 0.8), ("barrens_bush", -0.6, 2.4, 0.0, 2.2)],
     "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Old bones by the hot spring, under a broken Koldkar spear-rack and a centaur banner gone grey in the steam.",
     "found": "Something curved and banded lies in the grass beside them.",
     "claim": "A Koldkar war-horn, banded in brass, the khan's sign burned into it. The centaurs lost it when the "
              "Kor'kron drove them from the road - and a Koldkar without his horn is a Koldkar without his voice.",
     "flag": "kolkar_horn"},
    {"id": 614, "at": (-1305, -2229, 6.15), "tell": "orc_crate_broken", "tell_name": "Burst Smokywood Crate", "tell_m": 1.2,
     "props": [("xmas_gift3", 0.8, 0.8, 0.0, 0.6), ("xmas_gift", 1.0, -0.6, 0.8, 0.5),
               ("goblin_tent", -2.6, 0.4, 3.14, 3.4), ("winter_bush", 0.2, -1.6, 0.0, 1.2)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A crate burst open in front of a deserted goblin tent, red paper blowing about it.",
     "found": "Inside, something orange.",
     "claim": "A bundle of carrots tied with red ribbon, a Smokywood tag on it: 'FOR THE REINDEER - DO NOT EAT'. "
              "Somebody was expecting a reindeer.",
     "flag": "feast_carrots"},
    {"id": 615, "at": (-1971, -1788, 4.95), "tell": "qb_leanto", "tell_name": "Circling Tracks", "tell_m": 3.0,
     "props": [("tracks_snow", 1.4, 0.4, 0.6, 1.0), ("tracks_snow", 2.2, -0.8, 2.2, 1.0),
               ("barrens_bush", -2.4, 1.0, 0.0, 2.4), ("boar_skull", 0.6, -1.0, 0.0, 0.8)],
     "game": "tracks", "kind": "active", "skill": "Survival", "dc": 14,
     "success": "Bristleback tracks round an empty lean-to - a hunter's, alone, going round in circles the way you do to "
                "hide a cache. You follow them in and out until you find the place. Wrapped in hide: a thorn-bladed "
                "knife, the Bristleback kind, sharp enough to shave with.",
     "fail": "Tracks in circles, and then you've lost them.",
     "item": 2908},
    {"id": 616, "at": (-1191, -2016, 4.84), "tell": "runestone", "tell_name": "Tauren Waystone", "tell_m": 2.2,
     "props": [("tauren_totem", -1.8, 1.2, 0.0, 2.8), ("wind_chimes", -1.0, -1.0, 0.0, 1.4),
               ("durotar_rock", -3.0, -1.2, 0.0, 2.6)],
     "kind": "active", "skill": "History", "dc": 13,
     "success": "A tauren waystone from before the Gold Road had its name: the runes count the days to the Winter Veil "
                "fair at the Crossroads. Behind it, the tolls somebody hid from the Warchief's tithe-men.",
     "fail": "A runestone. The runes are worn, and so is your patience.",
     "money": 1500},
    {"id": 644, "at": (-1233, -2091, 5.94), "tell": "orc_barrel", "tell_name": "Goblin Cocoa Stand", "tell_m": 1.1,
     "props": [("goblin_tent", -2.4, 0.0, 3.14, 3.4), ("orc_jar", 0.6, 0.6, 0.0, 0.5),
               ("orc_jar", 0.7, -0.5, 0.0, 0.5), ("orc_brazier", 0.2, 1.4, 0.0, 1.0),
               ("xmas_stocking", -1.0, -1.4, 0.0, 0.6)],
     "kind": "active", "skill": "Persuasion", "dc": 11,
     "success": "'GRIZZLE'S GUTROT COCOA - DRINK THREE, WIN A PRIZE' says the board, and Grizzle herself is long gone with "
                "the Kor'kron on the road. But the cocoa's still hot on the brazier, the prize purse is still nailed to "
                "the barrel, and the rules are chalked up for anyone brave enough. Each mug is hotter than the last.",
     "fail": "You talk yourself out of it. Wise.",
     "trial": {"check": "Constitution save", "dcs": [10, 12, 14, 16], "rungs": [
         ("gold:1500", "The first mug: hot, sweet, a kick of goblin pepper. You keep it down. A coin rolls out of the chute."),
         ("gold:3500", "The second: you see colours. The chute pays out again."),
         ("gold:6000,item:17198x2", "The third: steam comes out of your ears. The whole prize purse, and two bottles of "
                                    "Grizzle's own egg nog for the road."),
         ("resist:Cold", "The fourth mug, the one that isn't on the board. It goes down like a lit forge - and when the "
                         "fire fades, the cold never quite comes back. Snow falls on you and melts. You will never be "
                         "cold again."),
     ]}},
    {"id": 645, "at": (-1068, -2001, 5.57), "tell": "fish_basket", "tell_name": "Prospector's Pan", "tell_m": 0.7,
     "props": [("fishing_pole", 0.6, -1.2, 1.0, 1.8), ("tauren_sack", -0.8, 1.0, 0.0, 0.8),
               ("barrens_bush", -2.4, -0.4, 0.0, 2.2), ("rope_coil", 0.8, 0.8, 0.0, 0.5)],
     "game": "pan", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "A prospector's pan and basket left at the water's edge: the hot spring brings silt up from deep down, and "
                "sometimes something better. You swirl the silt out pan after pan until the bottom glints - flakes, a few "
                "nuggets, and a tooth-shaped stone a goblin will pay well for.",
     "fail": "Mud, more mud, and a frog.",
     "money": 2200},
    {"id": 646, "at": (-1941, -1794, 4.64), "tell": "peace_pipe", "tell_name": "Pathfinder's Rest", "tell_m": 1.2,
     "props": [("tauren_lamp_broken", -1.4, 0.8, 0.0, 1.4), ("kodo_hide", -1.6, -1.2, 0.5, 2.0),
               ("tauren_sack", 0.8, 1.0, 0.0, 0.8), ("winter_bush", 0.6, -1.4, 0.0, 1.2)],
     "game": "stars", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "A tauren pathfinder's rest-stop, a hide stretched over a frame and painted on the inside with the night "
                "sky - the Barrens' own stars, a figure picked out among them. You find the figure overhead, and follow "
                "its line down to where the pathfinder buried his road-fund under the horizon it points at.",
     "fail": "Stars on a hide, stars overhead, and you can't make them agree.",
     "money": 2500, "item": 1710},
    {"id": 647, "at": (-1284, -2256, 5.98), "tell": "map_table", "tell_name": "Goblin Trader's Table", "tell_m": 1.6,
     "props": [("orc_crate", 0.9, 0.8, 0.4, 0.9), ("gold_pile", 0.2, -0.3, 0.0, 0.5),
               ("orc_jar", 0.8, -0.8, 0.0, 0.5), ("goblin_tent", -2.6, 1.2, 3.14, 3.2)],
     "game": "scales", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A goblin trader's scales on a folding table: 'HONEST WEIGHTS'. They aren't. One of the brass weights is "
                "hollow, and so is the idol it's meant to balance - a fake, with the trader's take sealed inside. A few "
                "weighings and you know which. You crack it open: gold, the real kind.",
     "fail": "You weigh and weigh. The scales say whatever the goblin wanted them to.",
     "money": 3000},
    {"id": 648, "at": (-1287, -2289, 0.22), "tell": "centaur_pillar", "tell_name": "Sunstone Pillar", "tell_m": 2.6,
     "props": [("centaur_tent_ruined", -2.8, 1.4, 0.4, 4.0), ("centaur_brazier", 1.0, 1.0, 0.0, 0.9),
               ("crystals", 0.8, -1.2, 0.0, 0.8), ("centaur_banner", -2.4, -1.8, 0.0, 3.0)],
     "game": "mirror", "kind": "active", "skill": "Arcana", "dc": 14,
     "success": "Koldkar ruins, and a broken pillar ringed with polished bronze mirrors - a sun-lock, the centaurs' old "
                "way of sealing a cache. You turn the mirrors one by one until the low winter sun bends round them onto "
                "the crystal at the pillar's foot. It glows, and the stone beneath it slides aside: a khan's tribute.",
     "fail": "Light everywhere but where it should be. The crystal stays dark.",
     "money": 2800, "item": 1710},
    {"id": 649, "at": (-1275, -2340, 0.49), "tell": "barrens_bush", "tell_name": "Hunter's Blind", "tell_m": 2.4,
     "props": [("qb_post", -1.2, 0.8, 0.0, 2.2), ("strider_skull", 0.9, -0.6, 2.0, 0.8),
               ("tauren_sack", 0.6, 1.0, 0.0, 0.7)],
     "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A thicket a bit too thick, a carved post behind it. Something's watched the road from in there.",
     "found": "Folded inside the thicket, a cape the colour of the grass.",
     "claim": "A Bristleback hunter's cape, woven through with living bark and dry grass, left in the blind for the next "
              "hunter. Wrapped in it, you're hard to see and harder to hit.",
     "item": 14571},
    {"id": 650, "at": (-1101, -1983, 4.04), "tell": "tauren_basket", "tell_name": "Herbalist's Basket", "tell_m": 1.0,
     "props": [("tauren_sack", -0.8, 1.0, 0.0, 0.8), ("cactus_apple", -1.6, -0.6, 0.0, 1.2),
               ("barrens_bush", -2.6, 1.2, 0.0, 2.2), ("orc_jar", 0.7, -0.8, 0.0, 0.5)],
     "kind": "active", "skill": "Nature", "dc": 12,
     "success": "A tauren herbalist's basket, left by the hot spring with her drying herbs. Sewn into the lid: her teaching-"
                "cloth, every Barrens herb in stitches - what heals, what poisons, what grows where water hides. Beside "
                "it, a jar of her salve. You study the cloth until the plants round the hot spring start making sense.",
     "fail": "Herbs, drying. You can't tell the good ones from the weeds.",
     "money": 600, "item": 118, "count": 2, "grant": "Nature"},
])

# ---------------------------------------------------------------------------------------------- Act III: the Crossroads
CROSSROADS = _zone("rm_treats_crossroads", 5, [
    {"id": 617, "at": (-454, -2516, 2.05), "tell": "orc_crate_broken", "tell_name": "Split Confiscation Crate", "tell_m": 1.2,
     "props": [("orc_crate", 0.9, 0.9, 0.5, 0.9), ("xmas_wreath", 0.6, -1.0, 0.0, 1.0),
               ("horde_banner", -1.8, 0.6, 0.0, 2.6), ("xmas_lights_broken", 1.2, -0.2, 0.6, 1.2)],
     "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A Kor'kron confiscation crate, fallen off a cart and split on the road, a wreath and a string of lights "
             "spilled out of it.",
     "found": "In the straw, something round and glass.",
     "claim": "A snow-globe ornament, a little Crossroads inside it. Painted on the base in careful letters: 'OLGRA'. "
              "Somebody hung this on their tree every year, until the Kor'kron took it.",
     "flag": "olgra_ornament"},
    {"id": 618, "at": (-586, -2768, 0.90), "tell": "treasure_chest", "tell_name": "Tithe-Men's Strongbox", "tell_m": 1.1,
     "props": [("qb_post", -1.2, 0.0, 0.0, 2.0), ("orc_shield", -0.8, 1.0, 0.4, 0.8),
               ("orc_crate2", 0.8, -1.1, 0.3, 1.1), ("orc_signpost", -2.6, -1.4, 0.0, 2.6)],
     "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "The tithe-men's strongbox, chained to a stake. The lock is good; you're better. The Warchief's winter "
                "tithe - and since it was the Crossroads' to begin with, it can go to good use.",
     "fail": "The lock clicks, and sticks. Footsteps on the road; you leave it.",
     "money": 3000, "item": 118, "count": 2},
    {"id": 619, "at": (383, -1427, 3.41), "tell": "harpy_nest", "tell_name": "Harpy Nest-Scrape", "tell_m": 2.6,
     "props": [("xmas_lights_broken", 0.8, 0.4, 0.4, 1.2), ("bones", 1.0, -0.9, 0.0, 0.9),
               ("durotar_rock", -2.4, 0.8, 0.0, 2.6)],
     "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A harpy's nest-scrape in the rocks, lined with stolen bright things - tinsel, bells, a string of lights.",
     "found": "Under the tinsel, a paper bag.",
     "claim": "Winter Veil cookies, crumbled at the edges, and a purse the harpies thought was shiny.",
     "money": 1500, "item": 21254, "count": 3},
    {"id": 620, "at": (-595, -2717, 5.15), "tell": "cactus_apple", "tell_name": "Water-Seeker's Mark", "tell_m": 1.4,
     "props": [("qb_post", -1.0, 0.8, 0.0, 2.0), ("orc_jar", 0.8, -0.6, 0.0, 0.5),
               ("shovel", 0.9, 0.6, 1.0, 1.1), ("durotar_rock2", -2.4, -1.2, 0.0, 3.0)],
     "game": "dig", "kind": "active", "skill": "Nature", "dc": 13,
     "success": "The Razormane water-seekers bury what they can't carry where the ground stays damp, and plant a cactus "
                "to mark it. You find the damp. A water-skin, a little coin, and a red flask wrapped in leaves.",
     "fail": "Dry earth all the way down.",
     "money": 1500, "item": 1710},
    {"id": 651, "at": (-424, -2501, 2.46), "tell": "orc_crate2", "tell_name": "Gnawed Grain Crates", "tell_m": 1.2,
     "props": [("orc_crate", 0.8, 1.0, 0.6, 0.9), ("tauren_sack", 0.9, -0.8, 0.0, 0.8),
               ("tauren_sack", -0.4, -1.4, 0.4, 0.8), ("orc_barrel", -1.2, 1.2, 0.0, 0.9)],
     "game": "rats", "kind": "active", "skill": "Sleight of Hand", "dc": 12,
     "success": "The Crossroads' winter grain, piled outside because the Kor'kron took the storehouse - and the rats have "
                "found it. One of them has found something else: a ring, round its middle like a belt. You grab the right "
                "rat at last. It's a wedding ring, inscribed, and there's a reward posted for it at the inn. You keep "
                "the reward money it's wrapped in; the ring, you'll see home.",
     "fail": "Every rat you grab is the wrong rat. The right one is long gone into the grain.",
     "money": 2600},
    {"id": 652, "at": (-244, -2501, 3.06), "tell": "map_table", "tell_name": "Tithe-Collector's Desk", "tell_m": 1.6,
     "props": [("orc_crate", 0.8, 1.0, 0.0, 0.9), ("lantern", 0.6, -0.8, 0.0, 0.45),
               ("horde_banner", -1.8, 0.0, 0.0, 2.6), ("orc_barrel", -1.0, -1.4, 0.0, 0.9)],
     "game": "cipher", "kind": "active", "skill": "Investigation", "dc": 14,
     "success": "A tithe-collector's field desk, and his ledger locked with a word-wheel - the Kor'kron's own cipher, every "
                "letter turning its neighbour. The word, it turns out, is 'HOARD'. Inside the ledger, between the lists of "
                "who gave up what: the collector's own skim, which nobody will be missing.",
     "fail": "The wheels turn each other into nonsense. The ledger stays shut.",
     "money": 3000},
    {"id": 653, "at": (-634, -2693, 5.53), "tell": "orc_tent", "tell_name": "Kor'kron Picket Tent", "tell_m": 3.6,
     "props": [("orc_brazier", 1.4, 1.4, 0.0, 1.0), ("barrens_lamp", 1.6, -1.4, 0.0, 1.0),
               ("orc_crate2", 0.8, -2.2, 0.4, 1.1), ("horde_banner", 1.0, 2.6, 0.0, 2.6)],
     "game": "sneak", "kind": "active", "skill": "Stealth", "dc": 13,
     "success": "A Kor'kron picket tent, a lantern swinging on its pole and a sentry snoring inside. The lantern's sweep "
                "covers the whole ground in front of it - nearly. You cross outside the light, lift the flap, and lift "
                "the sentry's pay-purse and his spare flasks while he dreams of better postings.",
     "fail": "The lantern finds you. The sentry stops snoring. You walk away as if you meant to be there.",
     "money": 2400, "item": 1710, "count": 2},
    {"id": 654, "at": (-253, -2432, 4.14), "tell": "orc_barrel", "tell_name": "Shell-Game Barrel", "tell_m": 1.0,
     "props": [("orc_jar", 0.3, 0.3, 0.0, 0.4), ("orc_jar", 0.3, -0.3, 0.0, 0.4),
               ("goblin_tent", -2.6, 0.4, 3.14, 3.2), ("xmas_stocking", -0.6, 1.2, 0.0, 0.6)],
     "game": "shells", "kind": "active", "skill": "Insight", "dc": 13,
     "success": "A goblin's shell-game on a barrel-top - three cups and a pea, and a ghost of a goblin's patter still in "
                "the air: 'Find the pea, win the pot!' The goblin ran off when the Kor'kron came, but his pot didn't. "
                "You watch the cups go round the way he'd have spun them, and pick the right one. The pot is yours.",
     "fail": "Wrong cup. There never was a pea under it. There never is.",
     "money": 2200},
    {"id": 655, "at": (-208, -2534, 4.04), "tell": "kodo_wagon", "tell_name": "Stalled Tithe Cart", "tell_m": 4.0,
     "props": [("xmas_gift2", 1.4, 1.0, 0.0, 0.6), ("xmas_gift3", 1.6, -0.4, 0.8, 0.6),
               ("orc_crate", 1.2, -1.6, 0.0, 0.9)],
     "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A kodo cart loaded with confiscated presents, stalled with a broken wheel. Its old kodo stands in the "
             "traces, chewing, in no hurry to go anywhere.",
     "found": "One of the presents has a heavier sound than the rest.",
     "claim": "Somebody's Winter Veil gift to a sweetheart: a purse of real silver, wrapped as a present to get it past "
              "the tithe-men. It didn't. You'll put it to better use than the Warchief would.",
     "money": 2500},
    {"id": 656, "at": (284, -1472, 0.04), "tell": "orc_signpost", "tell_name": "Defaced Signpost", "tell_m": 2.6,
     "props": [("orc_crate_broken", 0.8, 1.0, 0.4, 1.1), ("strider_skull", 0.9, -0.8, 1.4, 0.8),
               ("durotar_rock", -2.4, 0.6, 0.0, 2.6)],
     "kind": "active", "skill": "History", "dc": 12,
     "success": "A signpost to Mor'shan, the sign scraped and a Razormane mark scratched over it: this is their road now, "
                "it says. But the old Horde courier's marks are still cut into the post's foot, the ones that say where "
                "the dead-drop is. Behind the loose stone: a courier's last run, never collected.",
     "fail": "Scratches on a signpost. The road goes north, and so does your patience.",
     "money": 2600, "item": 118, "count": 2},
    {"id": 657, "at": (296, -1427, 0.11), "tell": "wyvern_nest", "tell_name": "Fallen Wyvern Nest", "tell_m": 2.4,
     "props": [("kodo_egg", 0.4, 0.4, 0.0, 0.6), ("orc_crate", 1.2, -0.8, 0.6, 0.8),
               ("durotar_rock2", -2.0, 1.2, 0.0, 3.0)],
     "kind": "active", "skill": "Animal Handling", "dc": 14,
     "success": "A wyvern's nest knocked down from the rocks, with an egg still in it - and the mother circling overhead, "
                "furious. You set the nest back up on the ledge, slow and calm, hands where she can see them. She lands, "
                "and nudges something out of the nest at you: the shiny thing she'd been sitting on, a dropped saddle-purse.",
     "fail": "The wyvern dives. You leave the nest where it fell, and your dignity with it.",
     "money": 2800},
])

# ---------------------------------------------------------------------------------------------- Act IV: Razor Hill
RAZOR_HILL = _zone("rm_treats_razorhill", 6, [
    {"id": 621, "at": (441, -4216, 4.12), "tell": "boar_skull", "tell_name": "Razormane Offering-Place", "tell_m": 1.0,
     "props": [("qb_post", -1.0, 0.8, 0.0, 2.6), ("qb_post", -1.2, -1.0, 0.3, 2.2),
               ("orc_hanging_bones", -0.8, 0.0, 0.0, 1.4), ("orc_firepit", 1.2, 0.6, 0.0, 1.0),
               ("durotar_rock", -3.0, 0.2, 0.0, 3.0)],
     "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A Razormane offering-place: skulls, feathers and the bones of a feast long eaten.",
     "found": "Pressed into the earth under the skulls: coins.",
     "claim": "The Durotar Razormane's offering to Agamaggan for a better winter. Agamaggan, you feel, would want it "
              "spent on one.",
     "money": 2000},
    {"id": 622, "at": (795, -4801, 2.34), "tell": "runestone", "tell_name": "Fel-Scorched Rune", "tell_m": 1.8,
     "props": [("orc_brazier", 1.0, 1.0, 0.0, 1.0), ("bone_pile", 0.8, -1.2, 0.0, 1.1),
               ("durotar_rock2", -2.4, 0.4, 0.0, 3.2)],
     "kind": "active", "skill": "Arcana", "dc": 14,
     "success": "A rune of the Burning Blade, scratched on a rock and still faintly warm. Its fel ward is a sloppy one: "
                "you unpick it, and the cultists' cache behind it opens - flasks of a pale blue draught they keep "
                "against their own fire.",
     "fail": "The rune hisses green at you. You take your hand away.",
     "item": 6373, "count": 2},
    {"id": 623, "at": (519, -4849, 2.49), "tell": "wagon", "tell_name": "Tumbled Smokywood Wagon", "tell_m": 4.0,
     "props": [("orc_crate2", 1.6, 1.2, 0.4, 1.2), ("orc_crate", 1.8, -0.8, 1.0, 1.0),
               ("orc_crate_broken", 2.4, 0.2, 0.0, 1.2), ("xmas_gift", 2.2, -1.8, 0.0, 0.5)],
     "game": "crates", "kind": "active", "skill": "Athletics", "dc": 14,
     "success": "Smokywood crates, tumbled off a wagon on the bad road south. You shift them until the one underneath "
                "comes free: holiday supplies, and the drover's float.",
     "fail": "The crates are wedged in the rocks, and you're wedged with them for a while.",
     "money": 2500, "item": 17198, "count": 3},
    {"id": 624, "at": (-208, -5165, 6.14), "tell": "treasure_chest", "tell_name": "Kul Tiran Sea-Chest", "tell_m": 1.1,
     "props": [("kultiras_banner", -1.4, 0.6, 0.2, 2.4), ("rope_coil", 0.8, 0.9, 0.0, 0.6),
               ("orc_barrel", -0.8, -1.2, 0.0, 0.9), ("fish_basket", 0.9, -0.8, 0.0, 0.6)],
     "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "A Kul Tiran sea-chest, washed up and dragged above the tide line, a torn banner propped beside it. Inside, "
                "a marine's kit: pay in Kul Tiran silver, and two flasks of something that burns very well.",
     "fail": "Salt has rusted the lock solid.",
     "money": 3000, "item": 16005, "count": 2},
    {"id": 658, "at": (426, -4282, 5.30), "tell": "forge", "tell_name": "Abandoned Field Forge", "tell_m": 1.8,
     "props": [("anvil", 1.0, 1.0, 0.4, 0.9), ("bellows", -0.2, -1.4, 0.0, 1.2),
               ("orc_barrel", -1.4, 1.0, 0.0, 0.9), ("orc_shield", 1.2, -0.8, 0.0, 0.8)],
     "game": "forge", "kind": "active", "skill": "Athletics", "dc": 13,
     "success": "A Razor Hill smith's field forge, left when the Kor'kron took every smith into the city for the "
                "Warchief's work. In the cold coals, a strongbox somebody welded shut in a hurry. You work the bellows "
                "until the weld glows and the lid comes free: the smith's own savings, and a purse of hammered copper "
                "rings.",
     "fail": "The coals won't take. The box stays welded, and your arms ache.",
     "money": 3600},
    {"id": 659, "at": (-132, -5204, 1.20), "tell": "kultiras_banner", "tell_name": "Wreck-Flag on the Shore", "tell_m": 2.4,
     "props": [("rope_coil", 0.8, 0.6, 0.0, 0.6), ("orc_barrel", 0.6, -1.0, 0.6, 0.9),
               ("fish_basket", -0.6, 1.0, 0.0, 0.6)],
     "game": "dive", "kind": "active", "skill": "Athletics", "dc": 14,
     "success": "A Kul Tiran flag planted on the beach by some survivor - and out past the breakers, under the grey water, "
                "the dark shape of the wreck it marks. One breath. Down, along the hull, into the captain's cabin, and "
                "the strongbox is light enough to swim with. Back up, gasping: Kul Tiran gold, and a sealed bottle of "
                "something old.",
     "fail": "The cold drives the breath out of you before you're halfway down. You come up with nothing but salt.",
     "money": 4000, "item": 1710},
    {"id": 660, "at": (780, -4729, 4.24), "tell": "bone_pile", "tell_name": "Ring of Fel Glyphs", "tell_m": 1.4,
     "props": [("orc_brazier", -1.2, 1.2, 0.0, 1.0), ("orc_brazier", -1.2, -1.2, 0.0, 1.0),
               ("sand_painting", 0.0, 0.0, 0.0, 2.2), ("durotar_rock", -3.2, 0.0, 0.0, 3.0)],
     "game": "wards", "kind": "active", "skill": "Arcana", "dc": 15,
     "success": "A Burning Blade summoning ring, its glyphs still burning green on the ground between two cold braziers. "
                "Each glyph you douse flips the ones beside it. It takes some thinking, but you put every last one out. "
                "In the bones at the ring's heart, what they were going to feed their demon: a cultist's purse and two "
                "fel-proof flasks.",
     "fail": "The glyphs flare. Something on the far side of the ring notices you. You leave quickly.",
     "money": 3000, "item": 6373, "count": 2},
    {"id": 661, "at": (48, -4444, 4.13), "tell": "animal_cage", "tell_name": "Empty Raptor Pen", "tell_m": 1.6,
     "props": [("meat_rack", -2.0, 0.8, 0.0, 2.2), ("orc_barrel", 0.8, 1.0, 0.0, 0.9),
               ("strider_skull", 0.9, -0.8, 1.6, 0.8), ("durotar_rock", -3.0, -1.6, 0.0, 2.8)],
     "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A raptor-pen behind a smoking rack, its door hanging open. Whatever was in it is out.",
     "found": "Something glints in the straw at the back of the pen.",
     "claim": "The raptor-handler's purse - dropped, from the claw marks on it, while he was leaving at speed. And a "
              "healing draught, which he probably needed.",
     "money": 2400, "item": 1710},
    {"id": 662, "at": (453, -4342, 1.40), "tell": "map_table", "tell_name": "Drill-Sergeant's Table", "tell_m": 1.6,
     "props": [("horde_banner", -1.8, 0.6, 0.0, 2.8), ("orc_shield", 0.8, 0.9, 0.0, 0.8),
               ("orc_crate", 0.9, -0.9, 0.6, 0.9), ("orc_brazier", -1.2, -1.4, 0.0, 1.0)],
     "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "A Kor'kron drill-sergeant's table, his manual left open on it under a stone: 'On Making Grunts Do As They "
                "Are Told'. It's very good. You read every page - how to stand, where to look, what to say so that big "
                "things listen. Under the manual, his bar tab, paid in advance and never spent.",
     "fail": "A table, a stone, a book in a hand you can't read. You leave the drill-sergeant his secrets.",
     "money": 1500, "grant": "Intimidation"},
    {"id": 663, "at": (75, -4534, 5.05), "tell": "orc_crate2", "tell_name": "Hidden Winter Veil Crate", "tell_m": 1.2,
     "props": [("xmas_tree", -2.4, 0.4, 0.0, 2.4), ("xmas_gift2", 0.8, 1.0, 0.0, 0.55),
               ("xmas_gift3", 0.9, -0.8, 0.6, 0.6), ("durotar_rock", -3.0, -2.0, 0.0, 2.8)],
     "kind": "active", "skill": "Stealth", "dc": 14,
     "success": "Razor Hill's own Winter Veil, hidden out here in the rocks where the Kor'kron patrols don't look: a little "
                "tree, and a crate of presents the town is saving for when the decree's lifted. You don't touch the "
                "presents. But the crate has a false bottom with the town's feast fund in it, and a note: 'If you're "
                "here to help, take what you need.' You're here to help.",
     "fail": "A patrol's voices on the path. You duck away before anyone sees what you were looking at.",
     "money": 3000, "item": 17198, "count": 2},
    {"id": 664, "at": (138, -4519, 4.15), "tell": "cactus_apple", "tell_name": "Cactus-Apple Patch", "tell_m": 1.4,
     "props": [("cactus_apple", 0.6, 1.4, 0.8, 1.2), ("cactus_apple", -0.8, -1.2, 2.0, 1.1),
               ("tauren_basket", 1.0, -0.6, 0.0, 0.8), ("durotar_rock", -2.8, 0.6, 0.0, 2.6)],
     "kind": "active", "skill": "Survival", "dc": 11,
     "success": "Durotar cactus-apples, and a forager's basket left half full. You pick the rest the right way - from "
                "below, twisting, never squeezing - and find what the forager hid under the fruit: a little purse of "
                "trade-coin and a flask of cactus-apple brandy.",
     "fail": "You squeeze. You regret it for an hour.",
     "money": 2000, "item": 17198},
])

# ---------------------------------------------------------------------------------------------- Act V: Orgrimmar
# (the city's floors are buildings: each find stands where one of its people stood, at that height)
ORGRIMMAR = _zone("rm_treats_orgrimmar", 7, [
    {"id": 625, "at": (1628.9, -4274.8, 24.33, 5.13), "seat": "tell", "tell": "orc_crate2",
     "tell_name": "Black-Waxed Confiscation Crate", "tell_m": 1.2,
     "props": [("orc_crate", -0.8, 1.0, 0.4, 0.9), ("xmas_gift", 0.7, 0.7, 0.0, 0.45)],
     "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A crate of the Warchief's confiscations, stamped with black wax.",
     "found": "One corner of the lid isn't nailed down.",
     "claim": "Winter Veil cookies by the dozen, confiscated from a baker who'd made them anyway - and the baker's fine.",
     "money": 1500, "item": 21254, "count": 3},
    {"id": 626, "at": (1974.7, -4264.9, 32.42, 3.54), "seat": "tell", "tell": "treasure_chest",
     "tell_name": "Quartermaster's Chest", "tell_m": 1.1,
     "props": [("orc_crate", -0.8, 1.0, 0.0, 0.9), ("lantern", 0.6, -0.8, 0.0, 0.45)],
     "game": "pairs", "kind": "active", "skill": "Investigation", "dc": 15,
     "success": "A Kor'kron quartermaster's chest by the hold, full of tags: who gave up what, which present came from "
                "which house. Matching tags to purses, you find the one purse that isn't on any list - and two red "
                "flasks the quartermaster was keeping for himself.",
     "fail": "Tags and tags. You can't make the lists agree.",
     "money": 4000, "item": 1710, "count": 2},
    {"id": 627, "at": (1910.7, -4754.6, 33.67, 1.77), "seat": "tell", "tell": "runestone",
     "tell_name": "Frosted Spirit-Stone", "tell_m": 1.8,
     "props": [("wind_chimes", -0.8, 1.0, 0.0, 1.4), ("orc_brazier", 0.8, -1.0, 0.0, 0.9)],
     "kind": "active", "skill": "Religion", "dc": 14,
     "success": "A spirit-stone in the Valley of Spirits, frosted over from the cage nearby. You speak to the spirits "
                "the way the Razorfen do, and the frost melts off the stone - and off two flasks left there as an "
                "offering, clear as water.",
     "fail": "The stone stays frosted. The spirits aren't talking to quillboar tonight.",
     "item": 13454, "count": 2},
    {"id": 628, "at": (2052.2, -4813.5, 22.74, 0.30), "seat": "tell", "tell": "kodo_hide",
     "tell_name": "Stacked Kodo-Hide Bundles", "tell_m": 2.0,
     "props": [("tauren_sack", 0.8, 1.0, 0.0, 0.8), ("tauren_sack", 0.8, -1.0, 0.6, 0.8)],
     "game": "stack", "kind": "active", "skill": "Athletics", "dc": 15,
     "success": "Kodo-hide bundles stacked to the roof of a store in the Valley of Honor. You restack them to get at "
                "the back, and find the Valley's Winter Veil fund, hidden from the Kor'kron.",
     "fail": "The stack comes down on you. You leave before anyone sees.",
     "money": 5000},
    {"id": 665, "at": (1928.3, -4517.2, 29.39, 0.96), "seat": "tell", "tell": "orc_crate",
     "tell_name": "Music Box in the Hoard", "tell_m": 1.0,
     "props": [("xmas_gift2", 0.6, 0.8, 0.4, 0.55), ("nutcracker", -0.6, 0.8, 0.0, 0.8),
               ("xmas_stocking", 0.7, -0.7, 0.0, 0.6)],
     "game": "song", "hint": "thornfeast_carol", "kind": "active", "skill": "Performance", "dc": 14,
     "success": "A music box from the hoard, carved with quillboar pups dancing round a thorn-tree: Razorfen work, "
                "confiscated with everything else. Its lid is locked to a tune - four notes, played on the little bells "
                "inside. Whoever made it made it for a Razorfen child to open.",
     "fail": "A pretty box that won't open. The bells inside stay silent.",
     "money": 4500, "item": 17198, "count": 2},
    {"id": 666, "at": (1829.3, -4507.3, 21.70, 4.96), "seat": "tell", "tell": "iron_crate3",
     "tell_name": "Kor'kron Strongbox", "tell_m": 1.0,
     "props": [("orc_shield", -0.6, 0.9, 0.0, 0.8), ("orc_barrel", -0.8, -0.9, 0.0, 0.9)],
     "game": "dial", "kind": "active", "skill": "Sleight of Hand", "dc": 15,
     "success": "A Kor'kron strongbox with a goblin dial-lock: three numbers, each turned the other way from the last. "
                "You feel the notches click under your fingertips and swing it open - the hoard's petty-cash, for "
                "bribing whoever the Kor'kron need bribed.",
     "fail": "The dial clicks everywhere, and nowhere. The box stays shut.",
     "money": 6000},
    {"id": 667, "at": (1794.7, -4572.7, 23.11, 0.93), "seat": "tell", "tell": "orc_crate2",
     "tell_name": "Torn Hoard-Map", "tell_m": 1.2,
     "props": [("lantern", 0.6, 0.8, 0.0, 0.45), ("orc_jar", 0.7, -0.6, 0.0, 0.5)],
     "game": "mosaic", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A crate shoved against the wall, scraps of paper scattered round it as if somebody tore something up in a "
             "temper.",
     "found": "The scraps are a map - the hoard's storerooms, ripped into pieces.",
     "claim": "Pieced back together, the map is a Kor'kron clerk's: every storeroom of the Warchief's hoard, and one "
              "marked with a careful little skull - 'DO NOT LIST'. Folded inside the last piece, the clerk's own bribe "
              "money.",
     "money": 3500},
    {"id": 668, "at": (1953.0, -4431.1, 25.39, 3.32), "seat": "tell", "tell": "xmas_wreath",
     "tell_name": "Frost-Rimed Wreath", "tell_m": 1.0,
     "props": [("xmas_gift3", 0.6, 0.6, 0.0, 0.55), ("orc_brazier", -0.6, -0.9, 0.0, 0.9)],
     "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A Winter Veil wreath of white pine, laid down against the wall with care, where nobody would tread on it. "
             "Frost has grown on it, though nothing else round here is frozen.",
     "found": "Hung from the wreath on a leather thong, a medallion.",
     "claim": "A medallion of the Frostwolf clan: a white wolf running, its eyes two chips of blue stone. Somebody left it "
              "here in mourning, from the look of it. It's cold to the touch, and steadying - whoever wears it keeps "
              "their head when it counts.",
     "item": 5754},
])

ZONES = [
    ((-4900, -4400, -2450, -2100), 1, DOWNS, {}),
    ((-4300, -3500, -2000, -1500), 1, THORN_ROAD, {}),
    (TAURAJO_BOX, 1, TAURAJO, {"pruned": ((6491,), ())}),
    ((-2100, -900, -2400, -1700), 1, GOLD_ROAD, {}),
    ((-700, 400, -2900, -1400), 1, CROSSROADS, {"town_radius": 50}),
    ((-300, 900, -5200, -4200), 1, RAZOR_HILL, {"town_radius": 50}),
    ((1560,) + CITY_BOX[1:], 1, ORGRIMMAR, {"pruned": ((), ())}),
]

# the campaign's magic items: stock items rewritten (format: MAGIC in tools/make_treats_sql.py)
MAGIC = {
    # found on the road
    6681: ("Thornspike +1", "weapon", (1, 4, 1), "Simple melee weapon, finesse. 1d4 Piercing. +1 to attack and damage "
           "rolls. A thorn grown in the Razorfen, hard as iron."),
    5587: ("Thornroot Club +1", "weapon", (1, 6, 1), "Simple melee weapon. 1d6 Bludgeoning. +1 to attack and damage "
           "rolls; the thorns stay in.", [("on_hit", "1d2 Piercing")]),
    6691: ("Swinetusk Shank +1", "weapon", (1, 4, 1), "Simple melee weapon, finesse. 1d4 Piercing. +1 to attack and "
           "damage rolls, and +1 to initiative: quillboar steel strikes first.", [("init", "1")]),
    2908: ("Thornblade +1", "weapon", (1, 4, 1), "Simple melee weapon, finesse. 1d4 Slashing. +1 to attack and damage "
           "rolls; advantage on Stealth checks, as the Bristleback hunters have it.", [("skill_adv", "Stealth")]),
    5007: ("Pilgrim's Thornring", "gear", None, "Ring. Braided living thornvine: a creature that hits you in melee takes "
           "1d4 Piercing.", [("thorns", "1d4 Piercing")]),
    14571: ("Bristlebark Cape", "gear", None, "Cloak. Woven with living bark and dry grass: +1 to Dexterity saving "
            "throws and +2 to Stealth checks.", [("save", "DEX 1"), ("skill", "Stealth 2")]),
    15697: ("Kodo-Rustler's Boots", "gear", None, "Boots. A herder's boots, made for the long road: +1.5 m of movement, "
            "and +1 to Animal Handling checks.", [("speed", "1.5"), ("skill", "Animal Handling 1")]),
    5754: ("Frostwolf Medallion", "gear", None, "Amulet. A white wolf running: +1 to Wisdom saving throws and to "
           "initiative.", [("save", "WIS 1"), ("init", "1")]),
    # what Act V pays
    21524: ("Red Winter Hat", "gear", None, "Headwear. +1 to all saving throws. Merry, and warm.",
            [("save_all", "1")]),
    17723: ("Green Holiday Shirt", "gear", None, "Shirt. +1 to initiative and +1 to Performance checks.",
            [("init", "1"), ("skill", "Performance 1")]),
    17721: ("Gloves of the Greatfather", "gear", None, "Gloves. +2 to Persuasion and Performance checks.",
            [("skill", "Persuasion 2"), ("skill", "Performance 2")]),
    21525: ("Green Winter Hat", "gear", None, "Headwear. Resistance to Cold damage, and +1 to Stealth checks.",
            [("resist", "Cold"), ("skill", "Stealth 1")]),
    17704: ("Edge of Winter +2", "weapon", (1, 8, 2), "Martial melee weapon. 1d8 Slashing. +2 to attack and damage "
            "rolls; a hit deals +1d6 Cold.", [("on_hit", "1d6 Cold")]),
}
