"""SPOILERS. Razorman Christmas, Act I - Razorfen Downs (dnd zone 40, level 1; 300 XP).

The night before the Thornfeast - the quillboar's Winter Veil, kept round the Thornheart, a tree grown from a thorn of
Agamaggan - raiders came to the camp outside the Downs. The tree is gone, the gift sacks are gone, and Mangletooth the
toymaker, who tried to stop them, is gone with them. The heroes start in the camp (tools/rm_world.py START), and their
first steps are to find out what happened and which way it went.

  301 The Bare Clearing         Old Grumblesnout, the sentry who slept, set on going north alone (talk)
  302 The Sledgers              two goblins hired to haul the leftovers, their sled broken down (talk; wager)
  303 The Snowman on the Ridge  the only snowman in the Barrens, which blinks (talk; the Taurajo password)
  304 The Snoutmother's Rampage the Downs' sacred sow, crown over one eye and a lantern in her tusks (the act's
                                climax: calm her in two steps, or a boss fight with a lair - tools/rm_act1.py LAIR)
  305 The Kor'kron Straggler    a young grunt left behind with a twisted ankle (talk; who gave the order)

Finds (tools/rm_treats.py): korkron_buckle (301, 305), waybill (302), feast_lantern.
"""
from dialogue_defs import (END, FIGHT, PEACE, SOUR, AMBUSH, EXCLAIM, LAUGH, NO, ROAR, RUDE, ONCE, need,  # noqa: F401
                           wager, retell)
from rm_defs import G, narr, say

NPCS = {
    9100001: (7873, "Old Grumblesnout", "Thornfeast Sentry", [6108], (0, 0, 0)),
    9100002: (13418, "Sprocket Snowcrank", "Smokywood Pastures", [13342], (2715, 0, 0)),
    9100003: (13420, "Fizzy Tinselgrip", "Smokywood Pastures", [13344], (0, 0, 0)),
    9100004: (13636, "Strange Snowman", None, [13730], (0, 0, 0)),
    9100005: (3296, "Grunt Thokk", "Kor'kron Recruit", [4259], (2182, 0, 0)),
    9100006: (4511, "Old Snoutmother", "Sacred Sow of the Downs", [4713], (0, 0, 0)),
}

# entry: (comment, ac, hp, speed, str, dex, con, int, wis, cha, melee name, bonus, dice, type,
#         ranged name, bonus, dice, type, range, xp (ad-hoc fights only), resist)
STATS = {
    9100001: ("Old Grumblesnout - an old quillboar sentry", 12, 13, 9, 13, 10, 13, 9, 12, 8, "Spear", 3, "1d6+1",
              "Piercing", "Thrown Spear", 3, "1d6+1", "Piercing", 12, 50, ""),
    9100002: ("Sprocket Snowcrank - a goblin hauler", 12, 9, 9, 10, 14, 10, 12, 9, 11, "Wrench", 2, "1d4+1",
              "Bludgeoning", "Boom-Cracker", 3, "1d6", "Fire", 12, 25, ""),
    9100003: ("Fizzy Tinselgrip - a goblin hauler", 11, 7, 9, 8, 14, 10, 11, 10, 12, "Box Cutter", 3, "1d4+1",
              "Slashing", "", 0, "", "Slashing", 0, 25, ""),
    9100004: ("Strange Snowman - a goblin lookout in a snowman suit", 12, 7, 7.5, 8, 14, 10, 12, 11, 10, "Stick Arm", 2,
              "1d4", "Bludgeoning", "Packed Snowball", 3, "1d4+1", "Cold", 12, 25, "Cold"),
    3099: ("Dire Mottled Boar - a spooked camp boar", 11, 9, 12, 13, 11, 12, 2, 9, 5, "Tusk", 3, "1d6+1", "Slashing",
           "", 0, "", "Slashing", 0, 25, ""),
    9100005: ("Grunt Thokk - a young Kor'kron grunt", 13, 12, 9, 14, 11, 12, 8, 9, 8, "Spear", 3, "1d6+1", "Piercing",
              "Throwing Axe", 3, "1d6+1", "Slashing", 12, 50, ""),
    9100006: ("Old Snoutmother - the Downs' sacred Agam'ar sow", 12, 26, 12, 15, 10, 14, 3, 11, 6, "Gore", 4, "1d6+2",
              "Piercing", "", 0, "", "Piercing", 0, 100, ""),
}

ZONE_ID = 40
ENCOUNTERS = [
    (301, ZONE_ID, "The Bare Clearing", 10, 30, 60, 0, "", [
        (G + 1, 9100001, -4660.1, -2196.0, 91.0, 4.84),
    ]),
    (302, ZONE_ID, "The Sledgers", 10, 30, 60, 0, "", [
        (G + 11, 9100002, -4747.6, -2285.0, 83.1, 0.47),
        (G + 12, 9100003, -4743.0, -2280.0, 83.5, 3.60),
    ]),
    (303, ZONE_ID, "The Snowman on the Ridge", 9, 28, 40, 0, "", [
        (G + 21, 9100004, -4845.9, -2328.1, 96.3, 0.52),
    ]),
    (304, ZONE_ID, "The Snoutmother's Rampage", 13, 30, 80, 0, "", [
        # (z 87.0: the floor over the feast-pit's slope, where the players stand, ~86.7 - the bare terrain under it is
        # 81-85, and at 86.4 she showed up in the bank and below the floor; playtest 2026-12-05)
        (G + 33, 9100006, -4646.0, -2392.0, 87.0, 2.40),
        (G + 31, 3099, -4640.6, -2386.6, 87.0, 2.81),
    ]),
    (305, ZONE_ID, "The Kor'kron Straggler", 10, 30, 60, 0, "", [
        (G + 41, 9100005, -4462.0, -2146.4, 88.9, 2.11),
    ]),
]

SETTINGS = {
    301: {"patience": 3, "snap": 30190, "meter": "Resolve", "sour": 30180},
    302: {"patience": 2, "snap": 30290, "meter": "Greed"},
    303: {"patience": 3, "snap": 30390, "meter": "Nerve"},
    304: {"patience": 3, "snap": 30490, "meter": "Panic"},
    305: {"patience": 3, "snap": 30590, "meter": "Temper", "sour": 30580},
}
START = {
    301: (30101, "Old Grumblesnout sits by the empty pit with his spear across his knees, bandaged properly now, "
                 "watching the north road."),
    302: (30201, "The sled is gone. Ribbon and goblin footprints lead off in every direction but north."),
    303: (30301, "A puddle and a carrot. Nothing else is left of the snowman on the ridge."),
    304: (30401, "The feast-pit is churned to frozen mud. Old Snoutmother is asleep in the middle of it, snoring, "
                 "crown and all, with a heap of pups asleep on top of her."),
    305: (30501, "The snow where the straggler sat is trampled flat. The tracks go north."),
}


def grumble_hub():
    return [
        ("(Study the tracks in the snow round the pit.)", "Investigation", 11, 30102, 30103, "", ONCE),
        ("(Look at the wound he's trying to hide.)", "Medicine", 12, 30104, 30103, "", ONCE),
        ("Charging north alone won't bring back the Thornheart. Tell us what you saw, and we go together.",
         "Persuasion", 13, 30105, 30106, "", need("", adv="tracks", once=True)),
        ("Kodo prints and a heavy sledge - they're slow, we'll catch them. But not with you bleeding on the snow.", "",
         0, 30107, 30107, "", need("tracks", once=True)),
        ("(Show him the iron buckle you found by the pit.)", "", 0, 30108, 30108, "",
         need("found:korkron_buckle", once=True)),
        ("Sleeping on watch? Then sit down and let the ones who stayed awake handle it.", "Intimidation", 13, 30109,
         30106, "", ONCE),
        ("(Hand him the Pine-Cone Hat. Thornfeast law: whoever naps on Thornfeast Eve wears it until spring.)", "",
         0, 30110, 30110, "Razorfen", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to it.", "", 0, END, END, ""),
    ]


def sledge_hub():
    return [
        ("(Look over the sled and what's on it.)", "Investigation", 12, 30202, 30203, "", ONCE),
        ("Those gifts belong to the Thornfeast. Put them down and walk away.", "Intimidation", 13, 30204, 30205, "",
         ONCE),
        ("Your runner's snapped clean. We'll mend it - for the gifts that fell off.", "Sleight of Hand", 12, 30206,
         30205, "", ONCE),
        ("Smokywood sent us. The contract's void - the big fella never paid. Nobody's hauling anything.", "Deception",
         14, 30207, 30205, "", need("", adv="contract", once=True)),
        ("(Wave their own waybill at them: 'Camp Taurajo, by order of the Warchief'.)", "", 0, 30208, 30208, "",
         need("found:waybill", once=True)),
        wager("Tell you what. One roll of the bones - the cargo against our purse.", "dice", 300, 30209, 30210, ONCE),
        ("We'll pay you. In grubs. Fresh ones, still wriggling. On delivery.", "", 0, 30211, 30211, "Bristleback",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their sled.", "", 0, END, END, ""),
    ]


def snowman_hub():
    return [
        ("(Watch the snowman. Closely.)", "Perception", 12, 30302, 30303, "", ONCE),
        ("(Circle round and come up behind it, quietly.)", "Stealth", 13, 30304, 30305, "", ONCE),
        ("(Pack a snowball and knock its head off.)", "Athletics", 12, 30306, 30305, "", ONCE),
        ("Nice snowman. Shame if somebody lit a fire right next to it.", "", 0, 30307, 30307, "",
         need("blinked", once=True)),
        ("We know you're in there. Out, and tell us who you're watching for.", "Intimidation", 14, 30306, 30305, "",
         ONCE),
        ("(Stare the snowman down. Razormane never blink first.)", "", 0, 30308, 30308, "Razormane", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the snowman be.", "", 0, END, END, ""),
    ]


def thokk_hub():
    return [
        ("(Size him up.)", "Insight", 11, 30502, 30503, "", ONCE),
        ("(Kneel and bind his ankle.)", "Medicine", 12, 30504, 30505, "", ONCE),
        ("You're freezing, you're hurt, and they left you behind. Go home, Thokk.", "Persuasion", 13, 30506, 30505,
         "", need("", adv="homesick", once=True)),
        ("That wooden wolf on your belt. A quillboar carved it, didn't he?", "", 0, 30507, 30507, "",
         need("toy_wolf", once=True)),
        ("(Hand him back the Kor'kron buckle you found.)", "", 0, 30508, 30508, "",
         need("found:korkron_buckle", once=True)),
        ("Drop the spear, grunt.", "Intimidation", 14, 30509, 30505, "", ONCE),
        ("(Offer him a Thornfeast truffle from your belt-pouch. It's only slightly furry.)", "", 0, 30510, 30510,
         "Razorfen", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him in the snow.", "", 0, END, END, ""),
    ]



def snout_hub():
    return [
        ("(Watch which way she bolts.)", "Perception", 12, 30402, 30403, "", ONCE),
        ("(Time it, vault onto her back and shove the crown up off her eye.)", "Acrobatics", 13, 30404, 30408, "",
         need("", adv="crown", once=True)),
        ("(Hold out a truffle. 'Whooo's a good sacred sow?')", "Animal Handling", 12, 30405, 30408, "", ONCE),
        ("(Plant your hooves and squeal. A proper hilltop-clearing squeal.)", "", 0, 30406, 30406, "Razormane", ONCE),
        ("(Meet her charge head to head, tusks down.)", "Intimidation", 13, 30407, 30408, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Get out of her way.", "", 0, END, END, ""),
    ]


def snout_close_hub():
    # the second step: she's stopped, but the lantern is still burning in her tusks
    return [
        ("(Unhook the lantern from her tusks. Slowly.)", "Sleight of Hand", 12, 30411, 30413, "", ONCE),
        ("(Pack snow over the lantern until it hisses out.)", "Athletics", 12, 30412, 30413, "", ONCE),
        ("(Scratch her ears - exactly there - and talk nonsense to her.)", "Animal Handling", 11, 30411, 30413, "",
         ONCE),
        ("(Hold out the candied truffles from one of the rescued gift sacks.)", "", 0, 30414, 30414, "",
         need("story:sacks_saved", once=True)),
        ("(Hum the Procession Hymn. She has walked in front of it for thirty Thornfeasts.)", "", 0, 30415, 30415,
         "Razorfen", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]

DIALOGUE = {
    # ------------------------------------------------------------------ 301 The Bare Clearing
    30101: ("The feast clearing outside the Downs, under new snow. Where the Thornheart stood there is only a raw pit "
            "and a scatter of bone-and-berry tinsel. A grey-bristled Razorfen sentry sits beside it, binding his own "
            "shoulder badly and sharpening a spear. / \"I SLEPT.\" Old Grumblesnout doesn't look up. \"Sixty winters on "
            "watch, and on Thornfeast Eve I slept. Out of my way. I'm going north to get it back, or die trying.\"",
            grumble_hub(), say()),
    30102: ("The snow tells it plainly. Heavy feet in iron-shod boots - orcs, a dozen at least. Kodo prints, deep: "
            "something big was dragged. Sledge runners, and small boots round them: goblins. And between the kodo "
            "tracks, one set of quillboar hoofprints, digging in, dragged. Somebody fought them.", grumble_hub(),
            narr(sets="tracks")),
    30103: ("Snow, and the old sentry's glare.", grumble_hub(), narr(patience=-1)),
    30104: ("You catch his arm before he can pull away. An axe-cut, deep, and he's been walking on it. You clean it, "
            "close it and bind it properly. He grunts at every pull - and when it's done, the fight goes out of him. "
            "\"Orcs,\" he says. \"Black and red. And one huge one in a red coat and a white beard, laughing like a "
            "rockslide. They took the tree. The gift sacks. And Mangletooth - our toymaker - he went for them with a "
            "carving knife.\" He shuts his eyes. \"They took him too.\"",
            [("We'll bring them all back.", "", 0, PEACE, PEACE, "")], say(story="mangletooth_taken")),
    30105: ("He stops sharpening. \"Together.\" He chews the word like gristle. \"Aye. Fine.\" He tells it: orcs in "
            "black and red, goblins with a sledge, and one huge orc in a red coat and a white beard who laughed the "
            "whole time. The tree, the sacks - and Mangletooth the toymaker, who went at them with a carving knife and "
            "was dragged off for it. \"North,\" he says. \"Always north. Go on. I'll keep the camp. Awake, this time.\"",
            [("Keep it well.", "", 0, PEACE, PEACE, "")], say(story="mangletooth_taken")),
    30106: ("\"Talk, talk.\" He heaves himself up, and blood soaks through the bandage.", grumble_hub(),
            say(emote=NO, patience=-1)),
    30107: ("Grumblesnout looks at the tracks, then at the blood on the snow under him, and lets out a breath that "
            "steams. \"Slow and heavy,\" he says. \"Aye.\" He sits. And he tells you - the orcs in black and red, the "
            "goblins, the laughing giant in the red coat, and Mangletooth the toymaker dragged off fighting. \"Bring "
            "him home,\" he says. \"The tree's a tree. He's Mangletooth.\"",
            [("We will.", "", 0, PEACE, PEACE, "")], say(story="mangletooth_taken")),
    30108: ("He turns the buckle over in his hoof. Black iron, a red wolf's head. \"Kor'kron,\" he breathes. \"The "
            "Warchief's own guard. Not bandits. Not centaur.\" He looks north, toward Orgrimmar, a very long way off, "
            "and suddenly he looks every one of his sixty winters. \"They took Mangletooth. Our toymaker. He fought "
            "them.\" He hands the buckle back. \"Show that to anyone who says the Horde wouldn't.\"",
            [("We'll show it to the Warchief himself.", "", 0, PEACE, PEACE, "")],
            say(story="mangletooth_taken,thrall_suspected")),
    30109: ("He bristles - and then sags. \"Aye,\" he says. \"Aye. I've earned that.\" He sits back down, and tells "
            "you what he saw, flatly, like a sentry's report: orcs, goblins, a sledge, a laughing giant in a red coat, "
            "and Mangletooth the toymaker taken. He doesn't look at you again.",
            [("(Leave him with it.)", "", 0, SOUR, SOUR, "")], say(story="mangletooth_taken")),
    30110: ("You hold out the Pine-Cone Hat. Every Razorfen knows the law: the sentry who sleeps on Thornfeast Eve wears "
            "it until the spring thaw, and everyone is allowed to point. Grumblesnout stares at it. He stares at you. "
            "Then, with enormous dignity, he puts it on. \"Aye,\" he says. \"Aye, that's fair.\" And from under the "
            "pine cones he tells it all: orcs in black and red, goblins with a sledge, a huge laughing orc in a red coat "
            "and a white beard - and Mangletooth the toymaker, who went at them with a carving knife and was dragged "
            "off for it. \"North,\" he says. \"Go. And stop smirking.\"",
            [("(Try to stop smirking.)", "", 0, PEACE, PEACE, "")], say(story="mangletooth_taken")),
    30180: ("\"Go, then. Go and do it right.\" He turns his back on you and stares at the pit.",
            [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    30190: ("\"Out of my WAY!\" The old sentry comes at you, spear first, roaring.", [("Stop him.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 302 The Sledgers
    30201: ("A sled lies tipped in the snow, one runner snapped. Two goblins in Smokywood Pastures aprons are throwing "
            "gift sacks back onto it - quillboar sacks, stitched with thorns - and arguing about whose fault it is. / "
            "\"Customers!\" The bigger one beams and spreads his hands over the sacks. \"Sprocket Snowcrank. Smokywood "
            "Pastures, hauling and festive logistics. Everything here's bought and paid for. Mostly paid for.\"",
            sledge_hub(), say(emote=EXCLAIM)),
    30202: ("The broken runner was sawn half through before it ever left - somebody didn't trust these two to get far. "
            "Nailed to the sled's backboard is a contract on Smokywood paper: 'Haulage, one lot, Thornfeast goods. "
            "Payment on delivery.' The seal is red wax and a wolf's head. Nobody has signed where it says PAID.",
            sledge_hub(), narr(sets="contract")),
    30203: ("A sled, some sacks, two goblins very interested in where your hands are.", sledge_hub(),
            narr(patience=-1)),
    30204: ("Fizzy drops her sack like it's hot. Sprocket looks at you, at the sacks, at his apron. \"You know what? "
            "Not worth it. Not on this wage.\" They take the sled's lantern and nothing else, and they're gone over the "
            "rise, still arguing.", [("(Gather up the sacks.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="sacks_saved")),
    30205: ("\"Ah-ah.\" Sprocket's hand drifts to a little red cracker on his belt. \"Let's all stay festive.\"",
            sledge_hub(), say(patience=-1)),
    30206: ("You heft the sled, splint the runner with a broken spear-shaft and lash it tight. Sprocket watches with "
            "professional respect. \"That,\" he says, \"is a tidy splint.\" A deal's a deal: the sacks that fell off are "
            "yours, and the goblins drag the rest away south - away from Taurajo, you notice, now there's nobody to pay "
            "them at the other end.", [("(Take the sacks home.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="sacks_saved")),
    30207: ("\"Void?\" Sprocket snatches the contract off the backboard and reads it again. \"Payment on delivery. On "
            "DELIVERY. He was never going to - \" He tears it up. \"Fizzy. We are on strike.\" They leave the sled where "
            "it lies and stalk off, shouting about lawyers. Under the torn contract, a second sheet: a waybill. 'Camp "
            "Taurajo - hold the toymaker for the Warchief's escort.'", [("(Keep the waybill.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", sets="taurajo", story="sacks_saved,taurajo_known")),
    30208: ("Fizzy goes pale green. \"He said nobody'd know it was the Warchief!\" Sprocket clamps a hand over her mouth "
            "- too late. \"We were never here,\" he says. \"We never saw a toymaker going to Camp Taurajo. Good day.\" "
            "They run, and leave the sled and every sack on it.", [("(Let them run.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", sets="taurajo", story="sacks_saved,taurajo_known")),
    30209: ("The bones come up your way. Sprocket stares at them, then at you, then shrugs - a goblin respects a fair "
            "game, even one he lost. \"Cargo's yours. And a tip for free: if you're after the little fella with the "
            "carving knife, he's in Camp Taurajo, in a cage.\" They wander off, splitting what's left in their purse.",
            [("(Take the sacks.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", sets="taurajo", story="sacks_saved,taurajo_known")),
    30210: ("The bones come up theirs. Sprocket pockets your coin with a sigh of real pleasure. \"Pleasure doing "
            "business. The cargo, alas, stays cargo.\"", sledge_hub(), say(emote=LAUGH, patience=-1)),
    30211: ("\"Grubs,\" Sprocket repeats. Fizzy has gone a very pale green. \"Live grubs. As currency.\" You open your "
            "belt-pouch to show him the exchange rate, and something in it waves. Sprocket backs away with his hands up. "
            "\"You know what? Keep the cargo. Keep the sled. Keep - all of it. Fizzy, we are going to find a nice clean "
            "gnome to work for.\" They leave at a run, and don't look back once.",
            [("(Their loss. They were good grubs.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="sacks_saved")),
    30290: ("Sprocket lights a cracker with a grin. \"Merry Winter Veil!\" It's coming at your head.",
            [("Duck!", "", 0, FIGHT, FIGHT, "")], say(emote=LAUGH)),

    # ------------------------------------------------------------------ 303 The Snowman on the Ridge
    30301: ("On the ridge above the Downs stands a snowman: coal eyes, a carrot nose, a stick arm raised as if waving. "
            "It's very well made. It's also the only snowman in the Barrens, and it's facing the camp.", snowman_hub(),
            narr()),
    30302: ("You watch. The wind blows. The snowman's coal eyes - blink. Both of them. And from somewhere inside, very "
            "faintly, someone sneezes.", snowman_hub(), narr(sets="blinked")),
    30303: ("A snowman. Probably.", snowman_hub(), narr(patience=-1)),
    30304: ("You come up behind it on the lee of the ridge. A brass spyglass pokes out of the snowman's back, trained "
            "on the camp. You take hold of it, and the snowman squeaks. \"Okay! Okay! Don't melt me!\" A goblin face "
            "pops out of the snow. \"Snicker. Lookout. Hired. The boss said you'd come following, squealing for your "
            "tree - I was to watch and run ahead to Taurajo if you did.\" He sniffs. \"Gate password's 'Frostfire', "
            "if that buys me anything.\"", [("It buys you a head start. Go.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", sets="taurajo_password", story="lookout_caught")),
    30305: ("Snow crunches under you. The snowman's head swivels - all the way round - and the coal eyes narrow.",
            snowman_hub(), narr(patience=-1)),
    30306: ("The snowman's head flies off, and underneath is a very cold, very cross goblin with a spyglass. \"Rude!\" "
            "He looks at you, at your tusks, at his empty hands. \"...Okay. Snicker. Lookout. I was to watch the camp "
            "and run ahead to Taurajo if you followed. Gate password's 'Frostfire'. Can I go? My feet are ice.\"",
            [("Go.", "", 0, PEACE, PEACE, "")], say(leaves="0", sets="taurajo_password", story="lookout_caught")),
    30307: ("Silence. Then the snowman's arm drops its stick, and it shuffles - shuffles - a little away from you. "
            "\"Ha,\" says the snowman. \"Ha ha. No need for fires.\" A goblin face pops out of the snow. \"Snicker, "
            "lookout. Paid to watch for you and run ahead to Taurajo with word. Password at the gate's 'Frostfire'. "
            "I've told you everything, now please don't toast me.\"",
            [("Run along, Snicker.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", sets="taurajo_password", story="lookout_caught")),
    30308: ("You plant yourself in front of the snowman and stare into its coal eyes. Razormane stare. Unblinking. The "
            "wind blows. A minute passes. Snow settles on your eyelashes. Then, very faintly, the snowman's eyes water - "
            "and blink. \"AAGH. Fine! FINE! You win!\" A goblin face pops out of the snow, rubbing its eyes. \"Snicker. "
            "Lookout. Paid to watch for you and run ahead to Taurajo. Gate password's 'Frostfire'. Nobody said anything "
            "about staring.\"", [("Run along, Snicker.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", sets="taurajo_password", story="lookout_caught")),

    # ------------------------------------------------------------------ 304 The Snoutmother's Rampage (the act's climax)
    30401: ("The feast clearing is chaos. Old Snoutmother - the Downs' sacred sow, an Agam'ar as big as a kodo, who has "
            "led the Thornfeast procession for thirty winters - is thundering round the empty pit with the procession's "
            "tinsel crown jammed down over one eye and a lit festival lantern tangled in her tusks. Pups are up the "
            "tent-poles. A camp boar runs squealing at her heels, having the time of its life. / From behind an "
            "overturned sledge, Elder Bramblewhisk is shouting. \"Nobody HURT her! She is SACRED! Somebody just... make "
            "her STOP!\"", snout_hub(), narr()),
    30402: ("You watch her go round twice. Every time the lantern swings into the eye under the crown, she bolts the "
            "other way. She isn't angry. She's half blind, she's a little bit on fire, and nobody has scratched her "
            "ears since the raid.", snout_hub(), narr(sets="crown")),
    30403: ("A great deal of sacred pig, going very fast.", snout_hub(), narr(patience=-1)),
    30404: ("You time it, vault the pit's edge and land on her back - and for one glorious moment you are riding the "
            "sacred sow of the Downs round the feast clearing while the pups cheer from the tent-poles. You shove the "
            "crown up off her eye. She skids to a halt and blinks at the world. But the lantern is still burning in her "
            "tusks, and she is still very upset about it.", snout_close_hub(), narr()),
    30405: ("\"Whooo's a good sacred sow?\" you croon, holding out a truffle, and every Razorfen within earshot winces "
            "at the indignity of it. It works. She slows to a trot, then a walk, and snuffles the truffle out of your "
            "hoof. But the lantern's still swinging from her tusks, spitting oil, and every time it swings she "
            "flinches.", snout_close_hub(), narr()),
    30406: ("You plant your hooves and SQUEAL - a Razormane squeal, the kind that clears hilltops. The Snoutmother stops "
            "dead. So does everyone else in the camp. A pup falls off a tent-pole into a snowdrift. Into the silence the "
            "sow gives a small, respectful grunt, as if to say: fair enough. The lantern in her tusks is still burning, "
            "though.", snout_close_hub(), narr()),
    30407: ("You charge, tusks down, and meet her head to head with a crack that echoes off the Downs. She backs off a "
            "step, astonished. Nobody has ever done that to her. Nobody was ever allowed to. Elder Bramblewhisk makes "
            "a noise like a kettle.", snout_close_hub(), narr()),
    30408: ("The Snoutmother wheels round, lantern swinging, and comes at you head down. You throw yourself into a "
            "snowdrift just in time.", snout_hub(), narr(patience=-1)),
    30411: ("Slowly, slowly - the lantern comes free, and you drop it in the snow and stamp it out. Old Snoutmother lets "
            "out a sigh like a bellows emptying, lies down in the feast-pit and puts her chin on your hoof. Then she "
            "falls asleep, crown and all. Elder Bramblewhisk comes out from behind the sledge and pretends he was never "
            "behind the sledge.", [("(Let her sleep.)", "", 0, PEACE, PEACE, "")], narr()),
    30412: ("You heap snow over the lantern until it hisses out in a cloud of steam. The Snoutmother sneezes - "
            "enormously, gloriously, all over you - and lies down in the feast-pit with a grunt of deep content. The "
            "pups come down off the tent-poles and pile onto her. She lets them.",
            [("(Wipe your face.)", "", 0, PEACE, PEACE, "")], narr()),
    30413: ("The lantern swings, oil spatters, and she shies away from you with a squeal.", snout_close_hub(),
            narr(patience=-1)),
    30414: ("The smell of candied truffles hits her, and the whole vast Snoutmother goes still, quivering, nose working. "
            "She eats the lot out of the sack - gently, thoroughly, sack and all - while you lift the lantern off her "
            "tusks. Thornfeast truffles: the one thing in the Barrens a sacred sow loves more than panicking.",
            [("(Good girl.)", "", 0, PEACE, PEACE, "")], narr()),
    30415: ("You hum the first bars of the Procession Hymn - 'Thorn of the Mother, root of the Downs' - and her ears come "
            "up. Of course they do. She falls in beside you, step for step, and walks a slow, solemn, steaming circle of "
            "the feast-pit, as if the Thornheart were still standing in it. When you stop, she stops, and lets you take "
            "the lantern from her tusks as if it were part of the ceremony. Somewhere, a pup starts to cry, the happy "
            "kind.", [("(Thornfeast is coming.)", "", 0, PEACE, PEACE, "")], narr()),
    30490: ("Old Snoutmother lowers her head, paws the frozen mud and charges, lantern and all. From behind the sledge: "
            "\"NOT THE FACE!\"", [("Stand your ground.", "", 0, FIGHT, FIGHT, "")], narr()),
    30390: ("The snowman explodes outward in a shower of snow, and a goblin comes out of it swinging his stick arm.",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 305 The Kor'kron Straggler
    30501: ("Where the trail climbs north out of the Downs, a young orc in Kor'kron black sits in the snow with his "
            "boot off and his ankle swollen purple. A spear lies across his knees. When he sees you, he grabs it and "
            "points it, wobbling. / \"Stay back! I'm - I'm Kor'kron! I'm guarding the trail! Nobody passes! By order "
            "of the - of the - stay BACK!\"", thokk_hub(), say(emote=EXCLAIM)),
    30502: ("He's barely more than a pup - the armour's too big for him, and he's been crying; the tears have frozen "
            "on his face. Left behind. Every few breaths his free hand goes to his belt, to a little carved wooden wolf, "
            "and holds it. Quillboar carving - you'd know that knifework anywhere.", thokk_hub(),
            narr(sets="homesick,toy_wolf")),
    30503: ("A cold young orc with a spear, very frightened of you.", thokk_hub(), narr(patience=-1)),
    30504: ("He flinches when you kneel - then lets you. It's only a bad twist. You strap it tight, and he stares at you "
            "the whole time like you've grown a second head. \"Why'd you - \" He swallows. \"They took your toymaker to "
            "Camp Taurajo. The tree went on north, to Orgrimmar. That's all I know. I swear it.\"",
            [("Get yourself home, Thokk.", "", 0, PEACE, PEACE, "")], say(story="taurajo_known,thokk_spared")),
    30505: ("\"BACK!\" He jabs the spear at you, shaking.", thokk_hub(), say(emote=NO, patience=-1)),
    30506: ("His lip wobbles. \"They said - they said someone would come back for me.\" Nobody did. He drops the spear. "
            "\"Razor Hill. My mother's in Razor Hill.\" He hobbles up on it. Before he goes: \"Your toymaker's in a cage "
            "in Camp Taurajo. The tree went north. To Orgrimmar.\"",
            [("Go home.", "", 0, PEACE, PEACE, "")], say(leaves="0", story="taurajo_known,thokk_spared")),
    30507: ("His hand closes round the little wolf. \"He gave it me. In the cage, on the sledge. I was crying - I'm "
            "not ashamed - and he took out his knife and carved it out of a tent-peg, right there, and gave it me. Said "
            "every pup should get something on Thornfeast.\" He looks at you, miserable. \"It was the Warchief. In the "
            "red coat. The Warchief himself. The toymaker's in Camp Taurajo; the tree went on to Orgrimmar. He said "
            "nobody should ever have a feast again.\"", [("Thank you, Thokk.", "", 0, PEACE, PEACE, "")],
            say(story="taurajo_known,thokk_spared,thrall_named")),
    30508: ("He goes red to the tusks and snatches the buckle back. \"That's mine. They'll flog me for losing it.\" He "
            "buckles it on with shaking fingers - and then, grudging: \"...Thanks. Your toymaker's in Camp Taurajo. "
            "That's where they were taking him.\"", [("Go home, Thokk.", "", 0, PEACE, PEACE, "")],
            say(story="taurajo_known,thokk_spared")),
    30509: ("The spear thumps into the snow. He hobbles off south without a word, and doesn't look back - but he's "
            "dropped something: a scrap of a Kor'kron route-order. 'Toymaker to Camp Taurajo. Tree by the Gold Road, "
            "north.'", [("(Pick it up.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="taurajo_known")),
    30510: ("He looks at the truffle. He looks at the fluff on it. He is very cold, very hungry and very young, and he "
            "eats it. A long moment. \"That's...\" Thokk chews. \"That's actually really good.\" Something in him gives "
            "way. \"Your toymaker's in a cage in Camp Taurajo. The tree went north, to Orgrimmar. I'm sorry. I'm going "
            "home.\" He limps off south, still chewing.", [("Go home, Thokk.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", story="taurajo_known,thokk_spared")),
    30580: ("\"Just go away,\" he mumbles, and hugs his knees.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    30590: ("Thokk panics and lunges, spear first, squealing like a kodo calf.", [("Defend yourself.", "", 0, FIGHT,
                                                                                 FIGHT, "")], say(emote=ROAR)),
}

OUTCOMES = {
    301: {"peace": "grumble_told", "sour": "grumble_told", "fight": "grumble_told,lean-1"},
    302: {"fight": "sacks_saved,lean-1"},
    303: {"fight": "lookout_caught"},
    304: {"peace": "snoutmother_calmed", "fight": "snoutmother_humbled"},
    305: {"fight": "thokk_fought,lean-1", "peace": "lean+1"},
}


def tells(dialogue, settings):
    retell(dialogue, settings, 301, [
        (0, "He keeps glancing from the empty pit to the north road, and back."),
        (12, "The snow under him is red, more than a scratch's worth, and the spear-hand shakes. He couldn't walk to the "
             "next rise - and he knows it, and he'd die before he said so.", "wounded"),
        (15, "Blood, a shaking hand - and his eyes keep going to the tracks round the pit as if they were a map. Show him "
             "you can read it, and he'll follow you instead of it.", "wounded,tracks"),
    ], fits=[("Charging north alone", "wounded"), ("(Look at the wound", "wounded")],
        clashes=["Sleeping on watch?"])
    retell(dialogue, settings, 302, [
        (0, "One runner of the sled is snapped clean through."),
        (13, "The break is too clean: sawn half through before it ever set out. And the paper nailed to the backboard "
             "has a wax seal nobody has signed beside. These two haven't been paid - and they're starting to suspect it.",
         "contract"),
    ], fits=[("Smokywood sent us", "contract")], clashes=["Those gifts belong to the Thornfeast"])
    retell(dialogue, settings, 303, [
        (0, "The snowman faces the camp, a stick arm raised."),
        (12, "There's a little steam coming off the top of its head. Snowmen do not steam.", "blinked"),
    ], fits=[("(Circle round and come up behind it", "blinked")],
        traps=[("(Kick the snowman over.)",
                "Your hoof meets the snowman - and the hard little goblin inside it. He yelps, and something red and "
                "fizzing rolls out of the snow at your feet.", "back")])
    retell(dialogue, settings, 304, [
        (0, "The Snoutmother thunders round the feast-pit, a tinsel crown down over one eye."),
        (12, "She keeps tossing her head to throw the crown off, and when the lantern swings into her blind side she "
             "bolts. She isn't angry. She can't see.", "crown"),
    ], fits=[("(Time it, vault onto her back", "crown")], clashes=["(Meet her charge head to head"])
    retell(dialogue, settings, 305, [
        (0, "The young grunt's spear-point wobbles."),
        (11, "His free hand keeps going to his belt - to a little carved wolf - and holding on.", "toy_wolf"),
        (14, "A carved wolf, quillboar work, and frozen tears on his face. He's no guard; he's a lost pup who was given a "
             "toy by someone kind. Ask about the toy and he'll tell you anything.", "toy_wolf,homesick"),
    ], fits=[("You're freezing", "homesick"), ("That wooden wolf", None)], clashes=["Drop the spear"])


# the act's climax (tools/endgame.py: a levelled zone's lair): the Snoutmother's rampage, and the friends who help with it
LEVELLED = True
LAIR = {
    304: [
        ("phase", "The Crown Slips", "The tinsel crown slides down over the Snoutmother's other eye. Now she can't see "
         "anything at all, and she is taking it personally.", "1d6", "Bludgeoning", "DEX", 0, 0.0, 0, 50, ""),
        ("burst", "Swinging Lantern", "The festival lantern tangled in her tusks swings round, spraying burning oil.",
         "1d6", "Fire", "DEX", 11, 3.0, 0, 0, ""),
        ("grip", "Frozen Wallow", "She churns the feast-pit into icy mud, and it sets hard round someone's hooves.", "",
         "Cold", "STR", 11, 3.0, 0, 0, ""),
        ("burst", "Blind Charge", "Crown-blind, the Snoutmother charges at a noise. Yours.", "1d8", "Bludgeoning", "DEX",
         11, 2.5, 0, 0, "before:1"),
        ("call", "Piglets!", "Every boar in the camp has decided this looks like fun.", "", "Piercing", "DEX", 0, 0.0,
         3099, 1, ""),
        ("aid", "Grumblesnout's Spear", "Old Grumblesnout, bandaged and very much awake this time, jabs from the edge of "
         "the pit - butt end first. She's sacred.", "1d6", "Bludgeoning", "DEX", 0, 0.0, 0, 0, "if:grumble_told"),
        ("mend", "Thornfeast Truffles", "Somebody rips open one of the rescued gift sacks and flings candied truffles "
         "across the snow. While the Snoutmother hunts them down, you get your breath back.", "1d4+1", "Bludgeoning",
         "DEX", 0, 0.0, 0, 0, "if:sacks_saved"),
    ],
}
REWARDS = {}
