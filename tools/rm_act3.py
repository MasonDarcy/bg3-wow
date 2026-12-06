"""SPOILERS. Razorman Christmas, Act III - the Gold Road (dnd zone 43, level 4; 3800 XP) and the Crossroads (dnd zone
44, level 5; 7500 XP).

The tree went north by the Gold Road, and the Barrens are learning why: the Warchief has cancelled Winter Veil. At the
Far Watch toll his decree is read out to every caravan - no feasting, no gifts, no singing - and at the Crossroads the
Kor'kron are tearing down the decorations. The Crossroads is the story's hub: what the heroes do there decides who in
the north will stand with them, and what will be waiting in Orgrimmar.

  317 The Koldkar Hot Spring    Khan Ruuk and his raiders, denned at a hot spring, who want the gifts too
                                (talk; drink contest)
  318 The Lost Reindeer         Metzen, in a goblin shock-collar (talk; Metzen freed)
  319 The Snapjaw Shallows      turtles in the hot spring's warm shallows (fight)
  320 The Far Watch Toll        Taxmaster Grubjaw and the Warchief's decree (talk)
  321 The Abominable Greench    the beast eating presents off the Gold Road (talk; zone boss)
  322 The Decree Board          the herald reading the decree in the Crossroads (talk; the Crossroads rallied)
  323 The Confiscators          Kor'kron tearing down the decorations (talk)
  324 Mankrik's Lament          Mankrik, who has no heart for the feast this year (talk; the rider's pass)
  325 The Witchwing Thieves     harpies who stole the Crossroads' gifts (fight)
  326 The Grounded Wind Riders  a Kor'kron sky-captain grounding every flight (talk)
  327 The Feast-Breaker         Venture Co. building a rocket for the Warchief (talk; one of his lair actions)
"""
from dialogue_defs import (END, FIGHT, PEACE, SOUR, AMBUSH, EXCLAIM, LAUGH, NO, ROAR, RUDE, BOW, CHEER, ONCE,  # noqa: F401
                           need, wager, pay, retell)
from rm_defs import G, narr, say

NPCS = {
    9100031: (3397, "Khan Ruuk", "Koldkar", [9447], (0, 0, 0)),
    9100032: (3273, "Koldkar Raider", "Koldkar", [9443], (0, 0, 0)),
    9100033: (15664, "Metzen the Reindeer", None, [15903], (0, 0, 0)),
    9100034: (3296, "Taxmaster Grubjaw", "Warchief's Winter Tithe", [4259], (0, 0, 0)),
    9100035: (3296, "Tithe Collector", None, [4260, 4601], (2182, 0, 0)),
    9100036: (13602, "The Abominable Greench", None, [13644], (0, 0, 0)),
    9100037: (3296, "Herald Gruff Ironvoice", "Warchief's Herald", [4602], (0, 0, 0)),
    9100038: (14304, "Kor'kron Confiscator", None, [14362, 14363], (0, 0, 0)),
    9100039: (3432, "Mankrik", None, [3855], (0, 0, 0)),
    9100040: (3615, "Sky-Captain Zuvrak", "Kor'kron Wind Riders", [1652], (0, 0, 0)),
    9100041: (3282, "Foreman Grizzik Boomwhistle", "Venture Co.", [3912], (0, 0, 0)),
    9100042: (3283, "Venture Co. Pyrotechnician", None, [3910, 3911], (0, 0, 0)),
}

STATS = {
    9100031: ("Khan Ruuk - a Koldkar raid-khan", 15, 45, 12, 17, 14, 15, 9, 12, 12, "Lance", 6, "1d10+3", "Piercing",
              "Short Bow", 5, "1d8+2", "Piercing", 24, 450, ""),
    9100032: ("Koldkar Raider - a centaur raider", 14, 32, 12, 16, 13, 14, 8, 11, 9, "Spear", 5, "1d8+3", "Piercing",
              "Short Bow", 4, "1d8+1", "Piercing", 24, 300, ""),
    9100033: ("Metzen the Reindeer - frightened, collared", 13, 30, 15, 16, 15, 14, 4, 13, 10, "Antlers", 5, "2d6+3",
              "Piercing", "", 0, "", "Piercing", 0, 300, "Cold"),
    3461: ("Hot Spring Snapjaw - a great turtle (tools/rm_world.py RENAMES)", 15, 30, 7.5, 16, 8, 16, 2, 10, 5, "Snapping Bite", 5, "2d6+3", "Piercing", "",
           0, "", "Piercing", 0, 200, ""),
    9100034: ("Taxmaster Grubjaw - the Warchief's tithe-man", 14, 40, 9, 15, 11, 15, 12, 11, 13, "Ledger Club", 5,
              "1d8+3", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 450, ""),
    9100035: ("Tithe Collector - an orc tollman", 15, 34, 9, 16, 11, 14, 8, 9, 8, "Axe", 5, "1d10+3", "Slashing",
              "Throwing Axe", 5, "1d6+3", "Slashing", 12, 300, ""),
    9100036: ("The Abominable Greench - a giant snow-beast", 14, 85, 9, 20, 10, 18, 6, 12, 9, "Icy Claws", 7, "2d8+5",
              "Slashing", "Snowball Barrage", 6, "2d6+2", "Cold", 18, 1000, "Cold"),
    9100037: ("Herald Gruff Ironvoice - the Warchief's herald", 14, 45, 9, 15, 11, 15, 11, 12, 15, "Mace", 6, "1d8+4",
              "Bludgeoning", "", 0, "", "Bludgeoning", 0, 450, ""),
    9100038: ("Kor'kron Confiscator - the Warchief's guard", 16, 48, 9, 17, 11, 16, 9, 10, 9, "Battle Axe", 6,
              "1d10+4", "Slashing", "Throwing Axe", 6, "1d6+4", "Slashing", 12, 450, ""),
    9100039: ("Mankrik - a grieving warrior", 16, 55, 9, 18, 11, 16, 9, 11, 10, "Old Axe", 7, "1d12+4", "Slashing", "",
              0, "", "Slashing", 0, 700, ""),
    3276: ("Witchwing Harpy - a gift-thief", 14, 40, 12, 12, 16, 13, 8, 12, 11, "Talons", 6, "2d6+3", "Slashing", "", 0,
           "", "Slashing", 0, 450, ""),
    3277: ("Witchwing Roguefeather - a harpy skirmisher", 15, 38, 12, 11, 17, 12, 9, 12, 11, "Claws", 6, "2d4+3",
           "Slashing", "Shrieking Dart", 6, "1d8+3", "Piercing", 18, 450, ""),
    9100040: ("Sky-Captain Zuvrak - a Kor'kron wind rider", 15, 50, 9, 16, 15, 15, 10, 13, 11, "Spear", 6, "1d10+4",
              "Piercing", "Javelin", 6, "1d6+4", "Piercing", 18, 700, ""),
    9100041: ("Foreman Grizzik Boomwhistle - a Venture Co. foreman", 15, 70, 9, 10, 16, 15, 15, 11, 12, "Wrench", 6,
              "1d8+3", "Bludgeoning", "Boom-Stick", 7, "2d8+3", "Fire", 18, 900, "Fire"),
    9100042: ("Venture Co. Pyrotechnician - a goblin with fireworks", 13, 34, 9, 9, 15, 13, 13, 10, 10, "Knife", 5,
              "1d4+3", "Piercing", "Rocket", 6, "2d6+2", "Fire", 18, 350, "Fire"),
}

GOLD, CROSS = 43, 44
ENCOUNTERS = [
    # ---- the Gold Road
    (317, GOLD, "The Koldkar Hot Spring", 12, 30, 700, 0, "", [
        (G + 301, 9100031, -1168.1, -2040.5, 92.3, 3.30),
        (G + 302, 9100032, -1162.0, -2046.0, 92.3, 3.10),
        (G + 303, 9100032, -1174.0, -2034.0, 92.3, 3.60),
    ]),
    (318, GOLD, "The Lost Reindeer", 10, 28, 700, 0, "", [
        (G + 311, 9100033, -1255.6, -2294.4, 94.1, 1.20),
    ]),
    (319, GOLD, "The Snapjaw Shallows", 12, 30, 600, 0, "", [
        (G + 321, 3461, -991.7, -2032.3, 80.6, 3.00),
        (G + 322, 3461, -993.0, -2030.3, 80.7, 3.30),
    ]),
    (320, GOLD, "The Far Watch Toll", 11, 30, 800, 0, "", [
        (G + 331, 9100034, -1975.2, -1876.1, 93.5, 0.80),
        (G + 332, 9100035, -1969.0, -1881.0, 93.5, 0.80),
        (G + 333, 9100035, -1980.0, -1870.0, 93.5, 0.80),
    ]),
    (321, GOLD, "The Abominable Greench", 13, 32, 1000, 0, "", [
        (G + 341, 9100036, -1822.5, -2105.6, 91.8, 2.20),
    ]),
    # ---- the Crossroads
    (322, CROSS, "The Decree Board", 10, 30, 1100, 0, "", [
        (G + 351, 9100037, -571.1, -2749.1, 92.0, 0.80),
    ]),
    (323, CROSS, "The Confiscators", 12, 30, 1400, 0, "", [
        (G + 361, 9100038, -456.5, -2479.2, 93.8, 4.70),
        (G + 362, 9100038, -450.0, -2485.0, 93.8, 4.50),
    ]),
    (324, CROSS, "Mankrik's Lament", 10, 28, 1000, 0, "", [
        (G + 371, 9100039, -266.9, -2514.6, 93.2, 3.10),
    ]),
    (325, CROSS, "The Witchwing Thieves", 13, 30, 1200, 0, "", [
        (G + 381, 3276, 338.0, -1420.7, 91.8, 2.50),
        (G + 382, 3277, 344.0, -1426.0, 91.8, 2.30),
        (G + 383, 3276, 332.0, -1414.0, 91.8, 2.80),
    ]),
    (326, CROSS, "The Grounded Wind Riders", 10, 30, 1000, 0, "", [
        (G + 391, 9100040, -200.7, -2792.2, 94.0, 2.40),
    ]),
    (327, CROSS, "The Feast-Breaker", 12, 30, 1800, 0, "", [
        (G + 401, 9100041, 871.6, -2719.6, 100.1, 3.20),
        (G + 402, 9100042, 877.0, -2725.0, 100.1, 3.00),
    ]),
]

SETTINGS = {
    317: {"patience": 2, "snap": 31790, "meter": "Their Temper"},
    318: {"patience": 3, "snap": 31890, "meter": "Panic"},
    320: {"patience": 3, "snap": 32090, "meter": "Suspicion", "sour": 32080},
    321: {"patience": 2, "snap": 32190, "meter": "Hunger"},
    322: {"patience": 3, "snap": 32290, "meter": "The Crowd", "sour": 32280},
    323: {"patience": 2, "snap": 32390, "meter": "Temper"},
    324: {"patience": 3, "snap": 32490, "meter": "Grief", "sour": 32480},
    326: {"patience": 3, "snap": 32690, "meter": "Patience", "sour": 32680},
    327: {"patience": 3, "snap": 32790, "meter": "Fuse"},
}
START = {
    317: (31701, "The Koldkar den at the hot spring is struck. Hoofprints lead away west through the steam."),
    318: (31801, "Hoofprints in the snow, and a broken goblin collar."),
    320: (32001, "The toll-gate stands open. The tithe-chest is gone."),
    321: (32101, "Torn wrapping paper, huge footprints, and silence."),
    322: (32201, "The decree board has been taken down."),
    323: (32301, "The confiscators' cart lies on its side."),
    324: (32401, "Mankrik's spot by the road is empty."),
    326: (32601, "The wind rider perches are empty, the beasts gone to the sky."),
    327: (32701, "The rocket gantry is a heap of scorched timber."),
}


def ruuk_hub():
    return [
        ("(Read the Koldkar camp.)", "Survival", 13, 31702, 31703, "", ONCE),
        wager("Centaur drink, quillboar drink. Last one standing names the terms.", "drink", 800, 31704, 31705,
              {"once": True}),
        ("The gifts you're after went north with the Kor'kron. You want them, take it up with the Warchief.",
         "Persuasion", 16, 31706, 31707, "", need("", adv="raided", once=True)),
        ("(Stare the khan down. Quillboar don't run from horses.)", "Intimidation", 16, 31708, 31707, "", ONCE),
        ("(Hold out the Koldkar war-horn you found in the grass.)", "", 0, 31709, 31709, "",
         need("found:kolkar_horn", once=True)),
        ("(Present the khan with a Thornfeast gift: a really excellent rock, wrapped in bark.)", "", 0, 31710, 31710,
         "Razorfen", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the centaur to their spring.", "", 0, END, END, ""),
    ]


def metzen_hub():
    return [
        ("(Look at the collar.)", "Investigation", 13, 31802, 31803, "", ONCE),
        ("(Talk to him low and slow, the way you'd gentle a spooked kodo.)", "Animal Handling", 13, 31804, 31805, "",
         ONCE),
        ("(Work the collar's catch while he's still.)", "Sleight of Hand", 15, 31806, 31805, "",
         need("", adv="collar", once=True)),
        ("(Hold out the bundle of feast carrots.)", "", 0, 31807, 31807, "", need("found:feast_carrots", once=True)),
        ("(Grab his antlers and wrestle him still.)", "Athletics", 16, 31808, 31805, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him be.", "", 0, END, END, ""),
    ]


def grubjaw_hub():
    return [
        ("(Read the decree nailed to the toll-gate.)", "", 0, 32002, 32002, "", ONCE),
        ("(Watch the taxmaster count.)", "Insight", 13, 32003, 32004, "", ONCE),
        ("Pinchcoin's manifest says a crate of tinsel went missing at this toll. Whose house is it in, Grubjaw?",
         "", 0, 32005, 32005, "", need("manifest", once=True)),
        ("We're Smokywood Pastures auditors. Your tithe ledger, please.", "Deception", 16, 32006, 32007, "", ONCE),
        pay("(Pay the tithe.)", 2000, 32008, {"once": True}),
        ("The decree says festive goods. We're not festive. Look at us.", "Persuasion", 16, 32009, 32007, "",
         need("", adv="greedy", once=True)),
        ("Tithe? Razormane don't PAY tithes, tax-orc. Razormane TAKE them.", "Intimidation", 15, 32010, 32007,
         "Razormane", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn back.", "", 0, END, END, ""),
    ]


def greench_hub():
    return [
        ("(Watch it eat.)", "Insight", 14, 32102, 32103, "", ONCE),
        ("(Hold out one of the rescued gift sacks.)", "", 0, 32104, 32104, "",
         need("story:sacks_saved", once=True)),
        ("(Hold out a sack from the Kor'kron wagon.)", "", 0, 32104, 32104, "", need("story:wagon_sacks", once=True)),
        ("Nobody ever gave you a present, did they? Put that down. We'll find you one of your own.", "Persuasion", 16,
         32105, 32106, "", need("", adv="lonely", once=True)),
        ("(Sing it the Thornfeast carol. All of it.)", "Performance", 15, 32107, 32106, "", ONCE),
        ("(Roar back at it.)", "Intimidation", 18, 32108, 32106, "", ONCE),
        ("(Give it a Bristleback hug. Bristlebacks hug with the whole spine.)", "", 0, 32109, 32109, "Bristleback",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away slowly.", "", 0, END, END, ""),
    ]


def herald_hub():
    return [
        ("(Watch the crowd while he reads.)", "Insight", 13, 32202, 32203, "", ONCE),
        ("(Start a carol in the square, loud enough to drown him.)", "Performance", 14, 32204, 32205, "",
         need("", adv="sullen", once=True)),
        ("Winter Veil's older than the Horde, herald. Ask anyone here if they'll give it up because a letter says so.",
         "Persuasion", 15, 32206, 32205, "", need("", adv="sullen", once=True)),
        ("(While he reads, swap the decree on the board for a Thornfeast invitation.)", "Sleight of Hand", 15, 32207,
         32205, "", ONCE),
        ("(Point down the road, where something very large and white is coming.)", "", 0, 32208, 32208, "",
         need("story:greench_friend", once=True)),
        ("Read that again and you'll eat it.", "Intimidation", 15, 32209, 32205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his reading.", "", 0, END, END, ""),
    ]


def confiscator_hub():
    return [
        ("(Look at what's on their cart.)", "Perception", 13, 32302, 32303, "", ONCE),
        ("New orders from the Warchief: everything goes back up. He wants Orgrimmar's road looking festive for his "
         "guests.", "Deception", 16, 32304, 32305, "", ONCE),
        ("(While they argue, cut the cart's traces.)", "Sleight of Hand", 15, 32306, 32305, "", ONCE),
        ("(Plant yourself between them and the next lantern.)", "Intimidation", 16, 32307, 32305, "",
         need("", adv="reluctant", once=True)),
        ("You don't want to be doing this. Nobody in the Crossroads will ever buy you a drink again.", "Persuasion",
         16, 32308, 32305, "", need("", adv="reluctant", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ]


def mankrik_hub():
    return [
        ("(Sit beside him, and say nothing.)", "Insight", 13, 32402, 32403, "", ONCE),
        ("Olgra loved the feast. Would she want you out here in the snow, or in there singing?", "Persuasion", 15,
         32404, 32405, "", need("olgra", once=True)),
        ("(Hold out the snow-globe ornament you found, with her name painted on it.)", "", 0, 32406, 32406, "",
         need("found:olgra_ornament", once=True)),
        ("(Speak the quillboar words for the ones who've gone ahead to Agamaggan's tusks - for Olgra.)",
         "Religion", 15, 32407, 32405, "", ONCE),
        ("On your feet, warrior. Grief's no excuse for letting the Kor'kron strip your town.", "Intimidation", 15,
         32408, 32405, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his grief.", "", 0, END, END, ""),
    ]


def zuvrak_hub():
    return [
        ("(Watch the wind riders on their perches.)", "Animal Handling", 13, 32602, 32603, "", ONCE),
        ("Your riders are going mad cooped up. Let them fly - the decree says nothing about wind riders.", "Persuasion",
         15, 32604, 32605, "", need("", adv="restless", once=True)),
        ("(Show him the Kor'kron waybill - it looks enough like a flight writ.)", "Deception", 15, 32606, 32605, "",
         need("found:waybill", once=True)),
        ("(Calm the nearest wind rider and climb into the saddle, to show him it's willing.)", "Acrobatics", 16, 32607,
         32605, "", ONCE),
        ("Ground them all you like. We walked from Razorfen Downs.", "", 0, 32608, 32608, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the riders grounded.", "", 0, END, END, ""),
    ]


def rocket_hub():
    return [
        ("(Look the rocket over.)", "Investigation", 14, 32702, 32703, "", ONCE),
        ("(While he lectures, swap the fuse for a dud.)", "Sleight of Hand", 15, 32704, 32705, "",
         need("", adv="fuse", once=True)),
        ("Your fuse is wrapped the wrong way. That thing will go off on the gantry.", "", 0, 32706, 32706, "",
         need("fuse", once=True)),
        ("Payment on delivery, is it? Ask Pinchcoin how that went.", "Persuasion", 15, 32707, 32705, "",
         need("story:manifest_read", once=True)),
        ("(Pick up a lit torch and walk toward the powder.)", "Intimidation", 16, 32708, 32705, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their rocket.", "", 0, END, END, ""),
    ]


def gantry_hub():
    # the second step: up on the gantry, a pyrotechnician who hasn't heard has already lit the fuse
    return [
        ("(Climb the gantry and pinch the fuse out with your fingers.)", "Athletics", 15, 32721, 32725, "", ONCE),
        ("(Cut the fuse with one clean throw of a knife.)", "Sleight of Hand", 14, 32722, 32725, "", ONCE),
        ("(Shout up at the pyrotechnician: 'The boss says you're FIRED!')", "Deception", 14, 32723, 32725, "",
         ONCE),
        ("(Wave up the Crossroads' bucket line. Half the town followed you here, singing.)", "", 0, 32724, 32724, "",
         need("story:crossroads_rallied", once=True)),
        ("(Squeal the old Agamaggan war-squeal. Goblins on a gantry full of powder jump at anything.)", "", 0, 32726,
         32726, "Razorfen", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 317 The Koldkar Hot Spring
    # (playtest 2026-12-05: the Kolkar became the Koldkar, and the oasis a hot spring they hold as their den)
    31701: ("Steam rolls off a hot spring in the snow, and the Koldkar have claimed it for their den: hide shelters round "
            "the warm pool, and a dozen centaur stamping round a fire. The biggest, "
            "with a lance and a necklace of goblin teeth, trots out to meet you. / \"Pigs.\" Khan Ruuk looks down his "
            "long face. \"Little pigs who lost their tree. We hear about it all down the Gold Road.\" He grins. \"The "
            "gifts were ours. We were going to take them off the goblins. Now the orcs have them. So: you owe us.\"",
            ruuk_hub(), say()),
    31702: ("Their packs are empty. Their horses - their own flanks - are thin. These Koldkar raided the Gold Road all "
            "autumn, and the Kor'kron convoys beat them off every time. They're hungry, and angry, and looking for "
            "someone to take it out on who won't fight back.", ruuk_hub(), narr(sets="raided")),
    31703: ("Centaur, a fire, and a lot of spears.", ruuk_hub(), narr(patience=-1)),
    31704: ("Ruuk drinks like a horse - which is, after all, half of what he is - but you drink like a quillboar on "
            "Thornfeast Eve. He goes down slowly, legs first, then the rest, and lies in the snow laughing. \"Terms,\" "
            "he says. \"Name them.\" You do: the Koldkar stay off the Gold Road until the feast. He swears it on his "
            "lance, and tells you the tree went north on a goblin feast-engineer's convoy, by Far Watch.",
            [("A pleasure, khan.", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, story="kolkar_sworn")),
    31705: ("You go down first, face in the snow. Ruuk stamps and crows. \"Pigs can't drink! Pay up, or bleed.\"",
            ruuk_hub(), say(emote=LAUGH, patience=-1)),
    31706: ("Ruuk scowls - but he looks at his thin warriors and his empty packs, and he knows who's been beating him "
            "all autumn. \"The Warchief.\" He spits. \"Fine. When you go north, little pigs, take our hate with you.\" "
            "The Koldkar strike camp and go west, and leave the Gold Road be.",
            [("We'll carry it.", "", 0, PEACE, PEACE, "")], say(leaves="0", story="kolkar_sworn")),
    31707: ("\"Ha!\" The centaur level their spears.", ruuk_hub(), say(emote=RUDE, patience=-1)),
    31708: ("You don't blink. The khan's horse-half sidesteps; his warriors go quiet. \"...Brave pigs,\" Ruuk says at "
            "last, and there's respect in it. \"Go on, then. Walk past our spring tonight. Nobody will stop you.\"",
            [("(Hold your ground until they go.)", "", 0, PEACE, PEACE, "")], say(leaves="0", story="kolkar_sworn")),
    31709: ("Ruuk's eyes go wide. The horn - curled, carved with running horses - is his father's, lost in a stampede. "
            "He takes it in both hands and blows it, and every Koldkar at the fire answers. \"A debt,\" he says hoarsely. "
            "\"The Koldkar pay their debts.\" He tells you all of it: the tree went north on a goblin convoy, through "
            "the Far Watch toll, behind a monster that eats anything wrapped in paper.",
            [("Go well, khan.", "", 0, PEACE, PEACE, "")], say(emote=BOW, story="kolkar_sworn")),
    31710: ("You hold out the gift with both hooves: a rock - a really good rock, round and grey, the best one in the "
            "Downs - wrapped in bark and tied with thorn twine. Khan Ruuk unwraps it. He looks at it for a long time. "
            "\"It is a rock,\" he says. \"It's a GOOD rock,\" you tell him. His warriors look at him. He looks at the "
            "rock. And then the khan of the Koldkar laughs until he has to lean on his lance. \"Nobody,\" he says, \"has "
            "brought me a present in twenty winters. Not even a rock.\" He puts it in his saddlebag. \"When you go "
            "north, little pigs, take our hate for the Warchief with you.\" The Koldkar strike camp and leave the Gold "
            "Road be.", [("(Thornfeast, Khan.)", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, leaves="0",
                                                                             story="kolkar_sworn")),
    31790: ("\"Enough talking to pigs!\" Ruuk's lance comes down.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 318 The Lost Reindeer
    31801: ("A reindeer stands in the snow by the road, sides heaving, eyes white. A broken harness trails from him and "
            "a goblin collar, studded with brass, sits tight round his neck. Every so often it crackles, and he leaps "
            "and bellows. A tag on the harness reads METZEN. / He sees you, lowers his antlers, and paws the snow.",
            metzen_hub(), narr()),
    31802: ("It's a goblin 'jingle-collar': a clockwork shocker meant to keep a sled team running. This one's jammed "
            "on - it'll keep shocking him until the spring runs down, days from now. The release catch is on the "
            "underside, under a brass cap, where his own neck keeps it shut.", metzen_hub(), narr(sets="collar")),
    31803: ("A frightened reindeer and a crackling collar.", metzen_hub(), narr(patience=-1)),
    31804: ("You hum to him, low, and don't move fast, and don't look him in the eye. The next shock comes and he leaps "
            "- and comes back down closer to you. And closer. Finally he puts his great head against your chest, "
            "trembling, and lets you work the collar off. It goes into the snow crackling. Metzen nuzzles you, and "
            "then trots away north, toward the Crossroads, looking back to see if you're following.",
            [("(Follow later.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="metzen_freed")),
    31805: ("Metzen rears and bellows, antlers swinging.", metzen_hub(), narr(patience=-1)),
    31806: ("You wait for the shock, and in the moment after it, while he stands stunned, you thumb the brass cap and "
            "flick the catch. The collar falls away. Metzen stands very still - then shakes himself, head to tail, and "
            "puts his nose in your hand. He trots off north, looking back at you.",
            [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="metzen_freed")),
    31807: ("His ears go up. Feast carrots - the long yellow ones the Downs grow under glass for the Thornfeast. He eats "
            "the whole bundle out of your hands, and while he eats you slip the collar off. He doesn't even notice. "
            "Then he follows you a good way north, until you shoo him off toward the Crossroads.",
            [("(Shoo.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="metzen_freed")),
    31808: ("You get his antlers and hang on, and he bucks and bucks and bucks, and you hang on, and he stops. You tear "
            "the collar off with one hand. Metzen stands blowing, then butts you gently in the chest - an apology, or "
            "thanks - and trots away north.", [("(Ow.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="metzen_freed")),
    31890: ("The collar crackles; Metzen screams and charges, antlers first.", [("Defend yourself.", "", 0, FIGHT, FIGHT,
                                                                                "")], narr()),

    # ------------------------------------------------------------------ 320 The Far Watch Toll
    32001: ("A toll-gate across the Gold Road, two orc collectors with axes, and behind a table under an awning a fat "
            "orc in a fur collar with a strongbox and a ledger. A decree is nailed to the gatepost. / \"Taxmaster "
            "Grubjaw.\" He licks his pencil. \"The Warchief's Winter Tithe. All festive goods surrendered at the toll. "
            "Gifts, tinsel, cakes, carols - \" he looks you over \" - and anyone looking festive pays double.\"",
            grubjaw_hub(), say()),
    32002: ("The decree, in big black letters: 'BY ORDER OF THRALL, WARCHIEF OF THE HORDE: The Feast of Winter Veil is "
            "CANCELLED. There will be no feasting, no gifts, no lights, no singing, and NO SQUEALING. All festive goods "
            "are forfeit to the Warchief. This order stands until the Warchief says it does not.' Somebody has drawn a "
            "small sad face in the corner.", grubjaw_hub(), narr(sets="decree", story="decree_known")),
    32003: ("He counts every coin twice and slips every tenth one into his own boot. The strongbox is for the Warchief; "
            "the boot is for Grubjaw. He'll do anything for a coin, and he's very afraid somebody will notice his boot.",
            grubjaw_hub(), narr(sets="greedy")),
    32004: ("An orc counting money.", grubjaw_hub(), narr(patience=-1)),
    32005: ("Grubjaw goes the colour of old porridge. \"That's - the tinsel was damaged. In transit. Written off.\" His "
            "collectors look at him. He looks at his boot. \"...You can go through,\" he says hurriedly. \"Free. "
            "Tithe-exempt. And the convoy with the big tree came through four days back - straight on to Orgrimmar, the "
            "Warchief's own goblin engineer with it. Off you go.\"",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say(story="decree_known,toll_passed")),
    32006: ("\"Auditors.\" Grubjaw's pencil snaps. He shoves the strongbox at you, the ledger, everything - and you "
            "notice he keeps his boots well under the table. \"All in order! All in order. Go through. Audit Orgrimmar. "
            "The big convoy went that way four days ago - start there.\"", [("(Go through.)", "", 0, PEACE, PEACE, "")],
            say(story="decree_known,toll_passed")),
    32007: ("\"Ahem.\" The collectors' axes come off their shoulders.", grubjaw_hub(), say(patience=-1)),
    32008: ("Grubjaw counts it twice, slips a tenth into his boot, and waves you through. \"Pleasure doing business "
            "with the Horde. Merry - \" He stops. \"Have a normal evening.\"",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say(story="decree_known,toll_passed")),
    32009: ("He looks at you: snow-matted, mud-caked, armed to the tusks. \"...No,\" he admits. \"Not festive.\" He "
            "waves you through without charging a copper, and gets back to his boot.",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say(story="decree_known,toll_passed")),
    32010: ("Grubjaw looks at your tusks. He looks at his ledger. He looks at the bristles on the back of your neck, "
            "which are standing up. \"Ha,\" he says weakly. \"Razormane. Of course. Professional courtesy.\" He pushes "
            "a handful of coins across the table to YOU, and the decree with them. \"Go through. Please. The big "
            "convoy went north four days ago.\"", [("(Pocket the courtesy.)", "", 0, PEACE, PEACE, "")],
            say(story="decree_known,toll_passed")),
    32080: ("\"Through, then, and be quick,\" Grubjaw mutters. \"Before I change my mind.\"",
            [("(Go through.)", "", 0, SOUR, SOUR, "")], say(story="decree_known")),
    32090: ("\"Smugglers!\" Grubjaw slams the strongbox shut. \"Take them!\"", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 321 The Abominable Greench
    32101: ("The Gold Road is strewn with torn wrapping paper for a hundred paces. At the end of the trail, squatting in "
            "a drift, a huge shaggy white beast is unwrapping a parcel with enormous claws - carefully, almost "
            "reverently - and then eating what's inside, paper and all. It's eaten a lot of parcels. / It sees you, and "
            "its fur stands on end, and it roars so hard the snow slides off the nearest rock.", greench_hub(),
            say(emote=ROAR)),
    32102: ("It doesn't eat the presents because it's hungry. It unwraps each one slowly, and looks at it, and holds it "
            "- and then eats it, as if that's the only way to keep it. No one has ever given this creature anything. "
            "Every present it has ever had, it took.", greench_hub(), narr(sets="lonely")),
    32103: ("A monster eating presents. Lots of presents.", greench_hub(), narr(patience=-1)),
    32104: ("You hold out the sack. The Greench goes very still. It sniffs the sack, and you - and takes it, so gently "
            "its claws don't scratch you, and opens it, and takes out a little wooden boar on wheels, and holds it up to "
            "its face. It does not eat it. It makes a small sound, like a kitten the size of a house. Then it picks up "
            "every torn scrap of paper on the road, one by one, and lumbers off north with the toy hugged to its chest.",
            [("(Wave.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="greench_friend")),
    32105: ("It stops. It looks at the parcel in its claws, and at you, and lets out a long low groan. Slowly it sets "
            "the parcel down - unopened - and pushes it toward you with one claw. You promise. It watches you, a long "
            "time, then lumbers away north, looking back over its shoulder.",
            [("(Keep the promise.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="greench_friend")),
    32106: ("The Greench roars and slams a fist into the snow.", greench_hub(), say(emote=ROAR, patience=-1)),
    32107: ("You sing. It's a very long carol, and the Greench sits through every verse, and somewhere around the "
            "ninth it starts to rock from side to side. At the end it claps - a sound like an avalanche - and gives you "
            "the parcel it was holding, and lumbers off north, humming tunelessly.",
            [("(Take a bow.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="greench_friend")),
    32108: ("You roar. The Greench blinks. You roar louder. It looks at you, at the presents, at you - and slinks off "
            "into the snow with its tail down, leaving the rest behind.", [("(Gather the presents.)", "", 0, SOUR, SOUR,
                                                                              "")], narr(leaves="0")),
    32109: ("You walk up to the Abominable Greench and hug it. Bristleback-style: arms, tusks, and every quill on your "
            "back. It goes rigid. Then it makes a very small noise for something so large, and hugs you back, and you "
            "hear several of your ribs discuss the matter. When it lets go it sets the stolen parcel down at your feet, "
            "pats you on the head - firmly - and lumbers off north, looking back at you over its shoulder the whole way.",
            [("(Breathe again.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="greench_friend")),
    32190: ("The Greench drops its parcel, and comes for you on all fours.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 322 The Decree Board
    32201: ("At the edge of the Crossroads a crowd stands in the snow before a board, sullen and silent. On a crate in "
            "front of it, a big orc in a herald's tabard reads from a scroll. / \"- NO feasting. NO gifts. NO lights. NO "
            "SINGING.\" Herald Gruff Ironvoice glares round. \"By order of the Warchief! Disperse!\" Nobody disperses. "
            "He sees you. \"And NO QUILLBOAR.\"", herald_hub(), say(emote=EXCLAIM)),
    32202: ("The crowd isn't afraid of him: they're angry. An old orc woman holds a string of paper lanterns behind her "
            "back. A tauren kid is mouthing the words of a carol. They're waiting for somebody to go first.",
            herald_hub(), narr(sets="sullen")),
    32203: ("A crowd, a herald, a lot of snow.", herald_hub(), narr(patience=-1)),
    32204: ("You start it. For a breath you're singing alone in the snow. Then the old woman behind you joins in, and "
            "the tauren kid, and a grunt by the inn door, and then the whole Crossroads is singing, and the herald's "
            "voice is lost in it. He rolls up his scroll and climbs off his crate, and nobody even sees him go. Lanterns "
            "start coming out of every door.", [("(Keep singing.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="crossroads_rallied")),
    32205: ("\"DISPERSE!\" The herald's voice cracks like a whip.", herald_hub(), say(emote=NO, patience=-1)),
    32206: ("You don't argue with the herald. You turn your back on him and ask the crowd. One by one, they answer - "
            "\"Not for a letter.\" \"Not for him.\" \"Not for anyone.\" Ironvoice reads louder, and louder, and nobody "
            "is listening, and in the end he climbs down. Somebody lights a lantern.", [("(Light another.)", "", 0, PEACE,
                                                                                         PEACE, "")],
            narr(leaves="0", story="crossroads_rallied")),
    32207: ("He reaches the end of the scroll, turns to point at the board - and reads aloud, with full herald's force, "
            "the notice you pinned there: \"THE THORNFEAST - ALL WELCOME - BRING A LANTERN.\" There's a silence. Then "
            "the crowd laughs, and keeps laughing, and the herald goes purple and stamps off.",
            [("(Bow.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="crossroads_rallied")),
    32208: ("Every head turns. Coming up the Gold Road is the Abominable Greench, a toy boar on wheels clutched to its "
            "chest, waving. The herald drops his scroll and runs. The Greench watches him go, puzzled, then sits down in "
            "the square, and the children of the Crossroads come out one by one to see it, and somebody brings it a "
            "cake.", [("(Introduce everyone.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="crossroads_rallied")),
    32209: ("The herald looks at you. He looks at the crowd, which is looking at him. He rolls up the scroll very "
            "slowly. \"Decree's read,\" he says. \"My job's done.\" He leaves. The crowd doesn't cheer - but it doesn't "
            "go home either.", [("(Watch him go.)", "", 0, SOUR, SOUR, "")], say(leaves="0")),
    32280: ("\"Read,\" the herald says, \"and done.\" He stalks off, and the crowd drifts home unhappy.",
            [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    32290: ("\"Seize the quillboar!\" The herald draws his mace.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 323 The Confiscators
    32301: ("Two Kor'kron in black and red are pulling down lanterns from the Crossroads' north posts and throwing them "
            "into a cart, along with wreaths, a fiddle, and a child's wooden sword. / \"Confiscation,\" the bigger one "
            "says, without stopping. \"Warchief's orders. Move on, unless you've something festive on you.\"",
            confiscator_hub(), say()),
    32302: ("They're careful. They lay the lanterns in the cart; they don't throw them. The younger one has a paper "
            "star tucked in his belt that he hasn't put in the cart. Neither of them wants to be doing this.",
            confiscator_hub(), narr(sets="reluctant")),
    32303: ("A cart full of somebody's Winter Veil.", confiscator_hub(), narr(patience=-1)),
    32304: ("They look at each other. \"...Festive,\" says the younger one, hopefully. \"For his guests.\" The bigger "
            "one shrugs - orders are orders, and these ones are better. They start hanging the lanterns back up, a good "
            "deal more cheerfully than they took them down.", [("(Help.)", "", 0, PEACE, PEACE, "")],
            say(story="decorations_saved")),
    32305: ("\"Move ON.\" The bigger one's hand goes to his axe.", confiscator_hub(), say(emote=NO, patience=-1)),
    32306: ("Two quick cuts, and when the Kor'kron's backs are turned the kodo ambles off with the cart, and a trail of "
            "lanterns spills back into the town behind it. By the time they notice, half the Crossroads is out picking "
            "them up and hanging them again.", [("(Slip away.)", "", 0, PEACE, PEACE, "")],
            narr(story="decorations_saved")),
    32307: ("You stand under the next lantern and look at them. The bigger one weighs it up - and the younger one says, "
            "\"Grakk. Leave it.\" They leave it. They leave all of it, and walk off toward the inn.",
            [("(Hang the rest back up.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="decorations_saved")),
    32308: ("The younger one touches the paper star in his belt. The bigger one sighs, long and heavy. \"Nobody buys the "
            "Kor'kron a drink anyway,\" he says. But they tip the cart out, and walk off, and nobody stops them.",
            [("(Hang the lanterns.)", "", 0, PEACE, PEACE, "")], say(leaves="0", story="decorations_saved")),
    32390: ("\"Enough.\" The axes come out.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 324 Mankrik's Lament
    32401: ("A big orc warrior sits alone on a stone by the north road with his back to the Crossroads, an old axe "
            "across his knees, staring at nothing. / \"Mankrik.\" He doesn't look up. \"If you're here to tell me to "
            "be merry, don't. If you're here to fight, fine. I'd like that better.\"", mankrik_hub(), say()),
    32402: ("You sit. For a long time neither of you speaks. Then: \"Olgra,\" he says. \"My wife. Winter Veil was "
            "hers. She did the lanterns, every year. Hung them all over the inn and made me stand on the ladder.\" A "
            "breath. \"First one without her. I can't go in there.\"", mankrik_hub(), narr(sets="olgra")),
    32403: ("A grieving orc and a cold stone.", mankrik_hub(), narr(patience=-1)),
    32404: ("Mankrik is quiet a long while. \"In there,\" he says. \"Singing. Badly.\" He almost laughs. He gets up, and "
            "it costs him, and he dusts the snow off. \"Here. You're going north. You'll want this.\" An old wolf-rider's "
            "token from the Second War, stamped with Orgrimmar's sigil. \"Shows it at the gate and the old guard'll "
            "wave you through.\"", [("Thank you, Mankrik.", "", 0, PEACE, PEACE, "")],
            say(story="rider_pass")),
    32405: ("\"Leave it.\" His grip tightens on the axe.", mankrik_hub(), say(emote=NO, patience=-1)),
    32406: ("He takes it in his huge hands: a glass snow-globe ornament, OLGRA painted on the base in her own careful "
            "hand. He shakes it, and the snow swirls round a tiny inn. He doesn't say anything for a long time. Then "
            "he stands. \"She'd want it on the tree.\" He presses his old wolf-rider's token into your hand. \"For the "
            "gate in Orgrimmar. The old guard know it.\" He walks into the Crossroads, and the lanterns come on.",
            [("Go on in, Mankrik.", "", 0, PEACE, PEACE, "")], say(leaves="0", story="rider_pass")),
    32407: ("He listens to the old words with his eyes shut. They aren't his people's words, and it doesn't matter. "
            "\"She'd have liked that,\" he says at the end, rough. Something in his face eases. He gives you an old "
            "wolf-rider's token, stamped with Orgrimmar's sigil. \"You're going north. Show the gate this.\"",
            [("Thank you, Mankrik.", "", 0, PEACE, PEACE, "")], say(story="rider_pass")),
    32408: ("He stands, slowly, and looks at you a long time - and then at the Kor'kron carts across the town. \"Aye,\" "
            "he says. \"Aye, you're right.\" He shoulders the axe and walks off to have words with the confiscators. "
            "He doesn't thank you.", [("(Let him go.)", "", 0, SOUR, SOUR, "")], say(leaves="0")),
    32480: ("\"Go away,\" Mankrik says, and turns back to the road.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    32490: ("\"Fine.\" Mankrik stands, and the old axe comes up. \"I'd like a fight.\"",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 326 The Grounded Wind Riders
    32601: ("Out past the Crossroads' east side, a dozen wind riders crouch on their perches, chained, and a Kor'kron "
            "officer in a flying harness paces in front of them. / \"Sky-Captain Zuvrak. Every flight's grounded under "
            "the decree - no gifts flown, no couriers, no nothing. Unless you've got a writ from Orgrimmar, you're "
            "walking.\"", zuvrak_hub(), say()),
    32602: ("The wind riders are going mad. They worry at their chains, they snap at each other, one has chewed its "
            "perch half through. They were bred to fly and they've been sat here a week. Zuvrak keeps looking at them "
            "and wincing.", zuvrak_hub(), narr(sets="restless")),
    32603: ("Chained wind riders and an officer with orders.", zuvrak_hub(), narr(patience=-1)),
    32604: ("Zuvrak looks at his beasts, and back. \"...It doesn't, does it.\" He starts unchaining them, one after "
            "another, and they go up into the snow screaming with joy. \"Fly north whenever you like,\" he says. \"I'll "
            "say they got loose. They did get loose.\"", [("Thank you, captain.", "", 0, PEACE, PEACE, "")],
            say(story="wind_riders_free")),
    32605: ("\"No.\" He folds his arms.", zuvrak_hub(), say(emote=NO, patience=-1)),
    32606: ("He squints at the waybill, at the wolf's head seal, at you. \"...That's a cargo docket,\" he says. Then "
            "he shrugs. \"Close enough. I'm sick of this anyway.\" He unchains the riders. \"Fly safe.\"",
            [("(Climb up.)", "", 0, PEACE, PEACE, "")], say(story="wind_riders_free")),
    32607: ("The wind rider snaps, and hisses, and then lets you up - and the moment you're in the saddle it leaps, "
            "and you're forty feet up and laughing. When you bring it down Zuvrak is laughing too. \"All right. All "
            "right! They're yours.\"", [("(Land.)", "", 0, PEACE, PEACE, "")], say(story="wind_riders_free")),
    32608: ("Zuvrak stares. \"From the Downs? On foot? In this?\" He shakes his head slowly. \"I won't stop you "
            "walking. Nobody could stop you walking, apparently.\"", [("(Walk on.)", "", 0, SOUR, SOUR, "")], say()),
    32680: ("\"Grounded,\" Zuvrak says. \"Walk.\"", [("(Walk.)", "", 0, SOUR, SOUR, "")], say()),
    32690: ("Zuvrak unhooks his spear. \"So be it.\"", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 327 The Feast-Breaker
    32701: ("In the Sludge Fen, Venture Co. goblins have built a gantry, and on it stands a rocket - three times the "
            "height of an orc, painted in red and gold, with BIG BOOM stencilled on the side. A goblin foreman in a "
            "singed coat is admiring it. / \"Foreman Grizzik Boomwhistle! You like it? The Feast-Breaker. Commissioned "
            "by the Warchief himself: one shot, Orgrimmar, midnight, and every Winter Veil tree within a mile goes up "
            "like kindling.\" He beams. \"Including the big one. Payment on delivery.\"", rocket_hub(), say(emote=EXCLAIM)),
    32702: ("The rocket's real enough, and so's the powder - but the fuse is wrapped the wrong way round its spindle. "
            "Light it, and it won't burn up into the rocket. It'll burn down. Into the powder kegs under the gantry.",
            rocket_hub(), narr(sets="fuse")),
    32703: ("A rocket, a foreman, a lot of very nervous goblins.", rocket_hub(), narr(patience=-1)),
    32704: ("While Grizzik lectures you on thrust, you swap the live fuse for a coil of wet string from the bench. The "
            "Feast-Breaker will go to Orgrimmar, and it will sit there, and it will not go off. Grizzik shakes your "
            "hand warmly on the way out.", [("(Leave him to it.)", "", 0, PEACE, PEACE, "")],
            narr(story="fireworks_spoiled")),
    32705: ("\"Oi!\" A pyrotechnician lights a rocket and points it your way.", rocket_hub(), say(patience=-1)),
    32706: ("Grizzik laughs, then looks, then stops laughing. He unwinds the fuse with shaking fingers, and goes very "
            "pale. \"It'd have gone off... on the gantry. Under me.\" He sits down hard. \"That's it. That's it. I quit. "
            "Boys! We're done!\" - and up on the gantry, a pyrotechnician who didn't hear a word of it strikes a match "
            "and puts it to the fuse. It starts to fizz.", gantry_hub(), say()),
    32707: ("\"Pinchcoin?\" Grizzik pales. \"What happened to Pinchcoin?\" You tell him. He takes off his goggles. "
            "\"Not paid. Not paid! Right.\" He stomps over and kicks the gantry's main prop, and the Feast-Breaker topples "
            "slowly into the fen with a long wet sigh. \"No delivery, no payment, no problem.\" The rocket comes to rest "
            "on its side in the sludge - fuse up, and fizzing. Somebody on the gantry lit it before it fell.",
            gantry_hub(), say()),
    32708: ("Every goblin in the fen stops breathing. Grizzik raises his hands very, very slowly. \"Okay. Okay. Put "
            "the - okay. The rocket's yours. We're leaving.\" They leave at a run, and you drop the torch in the sludge "
            "and pour water down the rocket's throat until it fizzles.", [("(Done.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="fireworks_spoiled")),
    32721: ("You go up the gantry hand over hoof, and the fuse is a finger-length from the rocket when you reach it. You "
            "pinch it out. It hurts a great deal. Below you the goblins burst into applause, then remember whose side "
            "they're on and stop.", [("(Suck your fingers.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="fireworks_spoiled")),
    32722: ("One throw. The knife spins across the fen and cuts the fuse a hand's breadth from the rocket, and the "
            "burning end drops hissing into the sludge. The pyrotechnician looks at the stub, then at you, and climbs "
            "down very slowly with his hands where you can see them.", [("(Retrieve your knife.)", "", 0, PEACE, PEACE,
                                                                          "")],
            narr(leaves="0", story="fireworks_spoiled")),
    32723: ("\"FIRED?\" The pyrotechnician drops his match into the fen. \"On WINTER VEIL?\" He stamps the fuse out in "
            "a fury, flings his goggles at the rocket and stalks off to find the foreman and a lawyer, in that order.",
            [("(Merry Winter Veil.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="fireworks_spoiled")),
    32724: ("You wave, and the Crossroads come down the hill still singing - a long line of orcs and tauren and one "
            "very determined troll, passing buckets of fen-water hand to hand. The first one hits the fuse. The next "
            "forty hit the rocket, the gantry, the goblins and each other. The Feast-Breaker goes out with a sad little "
            "pfft.", [("(Join in the carol.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="fireworks_spoiled")),
    32725: ("The fuse fizzes another hand's breadth closer to the rocket.", gantry_hub(), narr(patience=-1)),
    32726: ("You throw back your head and squeal the old Agamaggan war-squeal - the one the Razorfen used to raise "
            "before battle, the one that makes kodos sit down. Every goblin on the gantry jumps straight off it into "
            "the fen. The one with the match drops it. It goes out in the sludge with a hiss.",
            [("(That's the stuff.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="fireworks_spoiled")),
    32790: ("\"Light it! LIGHT IT!\" The goblins scatter, and rockets come screaming your way.",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),
}

OUTCOMES = {
    317: {"fight": "kolkar_broken,lean-1"},
    318: {"fight": "metzen_hurt,lean-2"},
    320: {"fight": "decree_known"},
    321: {"fight": "greench_slain,lean-1"},
    322: {"fight": "herald_beaten"},
    323: {"fight": "decorations_saved"},
    324: {"fight": "mankrik_fought,lean-1"},
    327: {"fight": "fireworks_spoiled"},
}


def tells(dialogue, settings):
    retell(dialogue, settings, 317, [
        (0, "The Koldkar den round the hot spring: hide shelters, steam, a fire, a lot of spears."),
        (13, "Their packs are empty and their ribs show. They've been beaten off the Gold Road all autumn, and they want "
             "someone to blame.", "raided"),
    ], fits=[("The gifts you're after went north", "raided")])
    retell(dialogue, settings, 318, [
        (0, "The collar on the reindeer's neck crackles, and he leaps."),
        (13, "A goblin shock-collar, jammed on. The catch is underneath, under a brass cap. The moment after a shock he "
             "stands stunned, still as stone.", "collar"),
    ], fits=[("(Work the collar's catch", "collar"), ("(Talk to him low and slow", None)],
        clashes=["(Grab his antlers"])
    retell(dialogue, settings, 320, [
        (0, "A decree on the toll-gate, a strongbox, a fat orc with a pencil."),
        (13, "Every tenth coin goes into his boot, not the box. He's terrified of being caught at it.", "greedy"),
    ], fits=[("The decree says festive goods", "greedy"), ("We're Smokywood Pastures auditors", "greedy")])
    retell(dialogue, settings, 321, [
        (0, "The beast unwraps each parcel very slowly before it eats it."),
        (14, "It holds each present a long time before it eats it, like something precious. Nobody has ever given it "
             "anything.", "lonely"),
    ], fits=[("Nobody ever gave you a present", "lonely"), ("(Hold out one of the rescued gift sacks", None),
             ("(Hold out a sack from the Kor'kron wagon", None)],
        clashes=["(Roar back at it.)"])
    retell(dialogue, settings, 322, [
        (0, "The crowd stands silent in the snow while the herald reads."),
        (12, "An old woman hides a string of paper lanterns behind her back; a tauren child mouths a carol. They're "
             "waiting for someone to start.", "sullen"),
    ], fits=[("(Start a carol in the square", "sullen"), ("Winter Veil's older than the Horde", "sullen")],
        clashes=["Read that again and you'll eat it."])
    retell(dialogue, settings, 323, [
        (0, "The Kor'kron lay the lanterns in the cart; they don't throw them."),
        (13, "The younger one has kept back a paper star, tucked in his belt. Neither of them wants this job.",
         "reluctant"),
    ], fits=[("You don't want to be doing this", "reluctant"), ("(Plant yourself", "reluctant")])
    retell(dialogue, settings, 324, [
        (0, "Mankrik sits with his back to the Crossroads' lanterns."),
        (13, "There's a woman's ribbon tied round the haft of his axe, faded. He keeps turning it with his thumb.",
         "olgra"),
    ], fits=[("Olgra loved the feast", None), ("(Hold out the snow-globe", None)],
        clashes=["On your feet, warrior."])
    retell(dialogue, settings, 326, [
        (0, "A dozen wind riders crouch chained on their perches."),
        (12, "They worry at their chains and snap at each other; one has chewed its perch half through. Their captain "
             "winces every time.", "restless"),
    ], fits=[("Your riders are going mad", "restless")])
    retell(dialogue, settings, 327, [
        (0, "BIG BOOM, stencilled on the side of a very large rocket."),
        (14, "The fuse is wrapped the wrong way round its spindle. It will burn down, not up.", "fuse"),
    ], fits=[("(While he lectures, swap the fuse", "fuse")], clashes=["(Pick up a lit torch"])


# the act's climax (tools/endgame.py: a levelled zone's lair): the Feast-Breaker, and the friends the Barrens gave you
LEVELLED = True
LAIR = {
    327: [
        ("phase", "Light It Anyway", "Grizzik slaps a match to the Feast-Breaker's fuse. \"If I'm not getting paid, "
         "NOBODY'S having Winter Veil!\" Up on the gantry, something starts to hiss.", "2d6", "Fire", "DEX", 0, 0.0, 0,
         60, ""),
        ("phase", "BIG BOOM", "The Feast-Breaker leaves the gantry - sideways - and goes round and round the fen "
         "trailing stars.", "", "Fire", "DEX", 0, 0.0, 0, 25, ""),
        ("burst", "Powder Keg", "A keg under the gantry goes up.", "2d6", "Fire", "DEX", 13, 3.0, 0, 0, ""),
        ("burst", "Lantern Firebombs", "The goblins lob the Crossroads' own confiscated lanterns, lit.", "2d6", "Fire",
         "DEX", 13, 3.0, 0, 0, "story:decorations_saved"),
        ("grip", "Sludge", "The Sludge Fen takes hold of someone's legs and won't let go.", "", "Bludgeoning", "STR",
         13, 3.0, 0, 0, ""),
        ("burst", "Rocket Rain", "The Feast-Breaker comes round again, spraying stars at head height.", "3d6", "Fire",
         "DEX", 13, 4.0, 0, 0, "before:2"),
        ("call", "Venture Co. Hired Hands", "Another goblin comes running out of the fen with an armful of rockets.",
         "", "Fire", "DEX", 0, 0.0, 9100042, 1, ""),
        ("aid", "Zuvrak's Wind Riders", "Wind riders wheel low over the fen and Sky-Captain Zuvrak's javelins come down "
         "among the goblins.", "2d8", "Piercing", "DEX", 0, 0.0, 0, 0, "if:wind_riders_free"),
        ("aid", "Metzen", "Out of the fog at a gallop comes Metzen the reindeer, antlers down and bells ringing.", "2d8",
         "Piercing", "DEX", 0, 0.0, 0, 0, "if:metzen_freed"),
        ("aid", "Khan Ruuk's Arrows", "Koldkar arrows hiss out of the dark. The khan said he'd send his hate north with "
         "you; he's sent some of it early.", "2d6", "Piercing", "DEX", 0, 0.0, 0, 0, "if:kolkar_sworn"),
        ("mend", "The Crossroads Carol", "Up the road the Crossroads are still singing. It's hard to stay frightened of "
         "fireworks while they are.", "2d4", "Bludgeoning", "DEX", 0, 0.0, 0, 0, "if:crossroads_rallied"),
    ],
}
REWARDS = {}
