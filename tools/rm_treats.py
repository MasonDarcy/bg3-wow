"""SPOILERS. Razorman Christmas's treats - small discoveries off the road north - and its magic items. With --campaign
razorman, tools/make_treats_sql.py builds these instead of the main campaign's (format: tools/treats_coldridge.py).

Each zone's finds sit on stock spawn points (tools/treat_anchors.py) near the route, clear of the encounters. Flags feed
the conversations (tools/rm_act*.py): korkron_buckle (301, 305), waybill (302, 326), carved_boar (309),
razormane_totem (306), kolkar_horn (317), feast_carrots (318), olgra_ornament (324). Four thorny weapons are found on
the way; the Winter Veil gear is what Act V's encounters pay (tools/rm_act5.py REWARDS).
"""
import types

from rm_world import TAURAJO_BOX, CITY_BOX


def _zone(name, level, treats):
    m = types.ModuleType(name)
    m.LEVEL, m.TREATS = level, treats
    return m


DOWNS = _zone("rm_treats_downs", 1, [
    {"id": 601, "anchor": "camp:20320", "tell": "dustrocks", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "Hoof-churned earth by the brambles, north of the feast pit. Lots of iron-shod hooves.",
     "found": "Something black and iron is trodden into the mud.",
     "claim": "A belt buckle, black iron, a wolf's head on it: Kor'kron issue. Somebody lost it in a hurry - maybe "
              "while carrying something heavy, like a tree.",
     "flag": "korkron_buckle"},
    {"id": 602, "anchor": "camp:20310", "tell": "cart", "game": "pry", "kind": "active", "skill": "Investigation",
     "dc": 12,
     "success": "A goblin sled-runner, snapped off and left in the brambles. The seat-box is jammed; you lever it open. "
                "Ribbon, a broken bell, and a folded paper with a wolf's head seal: 'CAMP TAURAJO. Hold the toymaker "
                "for the Warchief's escort. By order.' A waybill.",
     "fail": "Splinters, ribbon and a jammed box. Whatever's in it stays in it.",
     "money": 300, "flag": "waybill"},
    {"id": 603, "anchor": "camp:20318", "tell": "campfire", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "The ashes of the Thornfeast fire, scattered and kicked about.",
     "found": "In the ashes, something small that didn't burn.",
     "claim": "A little carved boar, no longer than your thumb, every bristle picked out with a knife's point. "
              "Mangletooth's work: he carves one for every pup at Thornfeast. This one never got given.",
     "flag": "carved_boar"},
    {"id": 604, "anchor": "camp:20288", "tell": "mound", "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Thorn-cuttings heaped too neatly over soft earth: a warrior's cache, the Razorfen way. Under it, wrapped "
                "in greased hide, a long thorn of a dagger - black, and sharp as the day it was grown.",
     "fail": "A heap of cut thorns. If it's hiding something, it hides it well.",
     "item": 6681},
    {"id": 605, "anchor": "camp:20257", "tell": "dust_rune", "kind": "active", "skill": "Religion", "dc": 12,
     "success": "A standing stone wrapped in thorn-vine: a shrine of Agamaggan. You say the old words, and part the "
                "vines, and find the offerings left there for Thornfeast - coins, a little honey-cake, a lantern.",
     "fail": "A stone in the brambles. You can't remember the words that go with it.",
     "money": 600, "item": 17197, "count": 2},
])

THORN_ROAD = _zone("rm_treats_thornroad", 2, [
    {"id": 606, "anchor": "go:213538", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Gazelle skulls on stakes in the long grass - Razormane marks, the kind that say 'ours'.",
     "found": "Behind the stakes, a fallen pole with feathers on it.",
     "claim": "A Razormane war-totem: carved tusks, raptor feathers, the bloodbristle sign. Some war-band lost it when "
              "the Kor'kron drove them off this ground - and they'll want it back.",
     "flag": "razormane_totem"},
    {"id": 607, "anchor": "camp:14438", "tell": "crate", "game": "crates", "kind": "active", "skill": "Athletics",
     "dc": 12,
     "success": "A gift wagon's load, tipped in the grass when its axle broke. You heave the crates off one another: "
                "most are empty, but the bottom one is full of a kodo-driver's road kit.",
     "fail": "Crates, and more crates, all wedged. You give up before your back does.",
     "money": 800, "item": 118, "count": 2},
    {"id": 608, "anchor": "go:213806", "tell": "dustrocks", "game": "dig", "kind": "active", "skill": "Nature",
     "dc": 13,
     "success": "Thornroot - the old kind, from before the Barrens dried - grows out of the cracked rock here, and "
                "you know how to look for it. Dug out whole, one gnarled root has dried as hard as iron, with the "
                "thorns still on it. It sits in your hand like it was always a club.",
     "fail": "Roots and rocks. Nothing worth the digging.",
     "item": 5587},
    {"id": 609, "anchor": "go:213008", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A raptor's kill, picked clean, a little off the road.",
     "found": "Among the bones, a pouch the raptors didn't want.",
     "claim": "A trader's purse, and a stoppered vial still whole. The trader, you suspect, didn't make it.",
     "money": 900},
])

TAURAJO = _zone("rm_treats_taurajo", 3, [
    {"id": 610, "anchor": "gone:13550", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "The inn's stores, stacked under the awning: barrels, sacks, a crate of mugs.",
     "found": "One barrel has been tapped and hidden behind the others.",
     "claim": "Egg nog - the real thing, with the spirits in - and a purse somebody was keeping for the Winter Veil "
              "they weren't allowed to have.",
     "money": 1200, "item": 17198, "count": 3},
    {"id": 611, "anchor": "camp:17421", "tell": "chest", "game": "lock", "kind": "active",
     "skill": "Sleight of Hand", "dc": 14,
     "success": "The camp's confiscations chest, locked with a tauren padlock the size of your head. It gives. Inside, "
                "everything Taurajo's braves were made to hand over: carols on bark, wreaths, and a quillboar shank "
                "of boar's tusk taken off some Razorfen trader at the gate.",
     "fail": "The padlock wins. You leave before somebody comes to see what the scratching is.",
     "item": 6691},
    {"id": 612, "anchor": "go:213268", "tell": "dustrocks", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A brave's hiding place behind the palisade: a hollow under a flat stone. In it, a little pile of coins "
                "and a carved kodo - a Winter Veil present that never got wrapped.",
     "fail": "Stones against a palisade. You don't find anything that isn't a stone.",
     "money": 1000},
])

GOLD_ROAD = _zone("rm_treats_goldroad", 4, [
    {"id": 613, "anchor": "camp:14941", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Old bones in the reeds at the oasis edge, half in the water.",
     "found": "Something curved and banded lies in the grass beside them.",
     "claim": "A Kolkar war-horn, banded in brass, the khan's sign burned into it. The centaurs lost it when the "
              "Kor'kron drove them from the road - and a Kolkar without his horn is a Kolkar without his voice.",
     "flag": "kolkar_horn"},
    {"id": 614, "anchor": "camp:19706", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A crate burst open in the grass, red paper blowing about it.",
     "found": "Inside, something orange.",
     "claim": "A bundle of carrots tied with red ribbon, a Smokywood tag on it: 'FOR THE REINDEER - DO NOT EAT'. "
              "Somebody was expecting a reindeer.",
     "flag": "feast_carrots"},
    {"id": 615, "anchor": "camp:20095", "tell": "mound", "game": "tracks", "kind": "active", "skill": "Survival",
     "dc": 14,
     "success": "Bristleback tracks - a hunter's, alone, going round in circles the way you do to hide a cache. You "
                "follow them in and out until you find the place. Wrapped in hide: a thorn-bladed knife, the "
                "Bristleback kind, sharp enough to shave with.",
     "fail": "Tracks in circles, and then you've lost them.",
     "item": 2908},
    {"id": 616, "anchor": "go:213059", "tell": "dust_rune", "kind": "active", "skill": "History", "dc": 13,
     "success": "A tauren waystone from before the Gold Road had its name: the runes count the days to the Winter Veil "
                "fair at the Crossroads. Behind it, the tolls somebody hid from the Warchief's tithe-men.",
     "fail": "A runestone. The runes are worn, and so is your patience.",
     "money": 1500},
])

CROSSROADS = _zone("rm_treats_crossroads", 5, [
    {"id": 617, "anchor": "camp:14110", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A Kor'kron confiscation crate, fallen off a cart and split on the road.",
     "found": "In the straw, something round and glass.",
     "claim": "A snow-globe ornament, a little Crossroads inside it. Painted on the base in careful letters: 'OLGRA'. "
              "Somebody hung this on their tree every year, until the Kor'kron took it.",
     "flag": "olgra_ornament"},
    {"id": 618, "anchor": "camp:19303", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "The tithe-men's strongbox, chained to a stake. The lock is good; you're better. The Warchief's winter "
                "tithe - and since it was the Crossroads' to begin with, it can go to good use.",
     "fail": "The lock clicks, and sticks. Footsteps on the road; you leave it.",
     "money": 3000, "item": 118, "count": 2},
    {"id": 619, "anchor": "camp:20628", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A harpy's nest-scrape in the rocks, lined with stolen bright things.",
     "found": "Under the tinsel, a paper bag.",
     "claim": "Winter Veil cookies, crumbled at the edges, and a purse the harpies thought was shiny.",
     "money": 1500, "item": 21254, "count": 3},
    {"id": 620, "anchor": "camp:20393", "tell": "dustrocks", "game": "dig", "kind": "active", "skill": "Nature",
     "dc": 13,
     "success": "The Razormane water-seekers bury what they can't carry where the ground stays damp. You find the damp. "
                "A water-skin, a little coin, and a red flask wrapped in leaves.",
     "fail": "Dry earth all the way down.",
     "money": 1500, "item": 1710},
])

RAZOR_HILL = _zone("rm_treats_razorhill", 6, [
    {"id": 621, "anchor": "camp:7348", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A Razormane offering-place: skulls, feathers and the bones of a feast long eaten.",
     "found": "Pressed into the earth under the skulls: coins.",
     "claim": "The Durotar Razormane's offering to Agamaggan for a better winter. Agamaggan, you feel, would want it "
              "spent on one.",
     "money": 2000},
    {"id": 622, "anchor": "go:76075", "tell": "dust_rune", "kind": "active", "skill": "Arcana", "dc": 14,
     "success": "A rune of the Burning Blade, scratched on a rock and still faintly warm. Its fel ward is a sloppy one: "
                "you unpick it, and the cultists' cache behind it opens - flasks of a pale blue draught they keep "
                "against their own fire.",
     "fail": "The rune hisses green at you. You take your hand away.",
     "item": 6373, "count": 2},
    {"id": 623, "anchor": "camp:7637", "tell": "crate", "game": "crates", "kind": "active", "skill": "Athletics",
     "dc": 14,
     "success": "Smokywood crates, tumbled off a wagon on the bad road south. You shift them until the one underneath "
                "comes free: holiday supplies, and the drover's float.",
     "fail": "The crates are wedged in the rocks, and you're wedged with them for a while.",
     "money": 2500, "item": 17198, "count": 3},
    {"id": 624, "anchor": "go:76163", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand",
     "dc": 15,
     "success": "A Kul Tiran sea-chest, washed up and dragged above the tide line. Inside, a marine's kit: pay in "
                "Kul Tiran silver, and two flasks of something that burns very well.",
     "fail": "Salt has rusted the lock solid.",
     "money": 3000, "item": 16005, "count": 2},
])

ORGRIMMAR = _zone("rm_treats_orgrimmar", 7, [
    {"id": 625, "anchor": "gone:7398", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A crate of the Warchief's confiscations behind the Valley's wall, stamped with black wax.",
     "found": "One corner of the lid isn't nailed down.",
     "claim": "Winter Veil cookies by the dozen, confiscated from a baker who'd made them anyway - and the baker's fine.",
     "money": 1500, "item": 21254, "count": 3},
    {"id": 626, "anchor": "gone:91608", "tell": "chest", "game": "pairs", "kind": "active", "skill": "Investigation",
     "dc": 15,
     "success": "A Kor'kron quartermaster's chest by the hold, full of tags: who gave up what, which present came from "
                "which house. Matching tags to purses, you find the one purse that isn't on any list - and two red "
                "flasks the quartermaster was keeping for himself.",
     "fail": "Tags and tags. You can't make the lists agree.",
     "money": 4000, "item": 1710, "count": 2},
    {"id": 627, "anchor": "gone:7421", "tell": "dust_rune", "kind": "active", "skill": "Religion", "dc": 14,
     "success": "A spirit-stone in the Valley of Spirits, frosted over from the cage nearby. You speak to the spirits "
                "the way the Razorfen do, and the frost melts off the stone - and off two flasks left there as an "
                "offering, clear as water.",
     "fail": "The stone stays frosted. The spirits aren't talking to quillboar tonight.",
     "item": 13454, "count": 2},
    {"id": 628, "anchor": "gone:4669", "tell": "crate", "game": "stack", "kind": "active", "skill": "Athletics",
     "dc": 15,
     "success": "Kodo-hide bundles stacked to the roof of a store in the Valley of Honor. You restack them to get at "
                "the back, and find the Valley's Winter Veil fund, hidden from the Kor'kron.",
     "fail": "The stack comes down on you. You leave before anyone sees.",
     "money": 5000},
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
