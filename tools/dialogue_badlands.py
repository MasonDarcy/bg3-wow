"""The Badlands' conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

112 Boss Tho'grun             an ogre chieftain levying a "toll" on the road, with a raging toothache (talk)
114 Hammertoe's Dig           a Dark Iron digmaster who has driven off Hammertoe's diggers and taken his dig (talk)
116 Murdaloc's Warren         a trogg war-chief whose tribe is starving in a dried-up warren (talk)
118 The Guardian of Lethlor   a black drake guarding Lethlor Ravine, missing one egg from the clutch (talk)
120 The Runaway Golem         Lotwil's siege golem, stuck on its last order: GUARD (talk; free way out)
122 Angor Fortress            a Shadowforge commander holding a fortress no one has relieved in a year (talk)
124 Anathemus                 a mountain giant half-woken by the dwarves' digging (talk; free way out)
Treats in tools/treats_badlands.py feed in as "found:<flag>" clues: fire_ale (112), hammertoe_map (114),
earthen_idol (116), drake_egg (118), control_rod (120), sealed_orders (122), giants_song (124).
 113 The Dustbelcher Camp  starving ogres who ate their dead - or did they (talk)
 115 Shadowforge Tunnelers boys sent to do a darkweaver's killing (talk)
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    112: {"patience": 3, "snap": 11290},
    114: {"patience": 2, "snap": 11490},
    116: {"patience": 3, "snap": 11690},
    118: {"patience": 2, "snap": 11890},
    120: {"patience": 3, "snap": 12090, "meter": "Strain"},
    122: {"patience": 2, "snap": 12290},
    124: {"patience": 3, "snap": 12490, "meter": "Waking"},
}
START = {
    112: (11201, "Tho'grun's rock by the road is empty. Somewhere in the hills, an ogre is still nursing his jaw."),
    114: (11401, "The dig is quiet. Somebody has stacked the Dark Irons' tools neatly by the shaft."),
    116: (11601, "The warren is empty. Whatever the troggs were waiting for, they've gone to find it."),
    118: (11801, "The ravine is quiet, but you feel something watching you from the rocks. It lets you pass."),
    120: (12001, "Lotwil's golem has gone back to its camp. You can hear it clanking from here."),
    122: (12201, "Angor's gate stands open, and the Shadowforge banner is down."),
    124: (12401, "A long low hill lies here, with a face you can make out if you squint. It is asleep."),
}


# ------------------------------------------------------------------ 92 Boss Tho'grun
def toll_hub():
    return [
        ("(Look at him properly.)", "Insight", 11, 11202, 11203, "", ONCE),
        ("Hold still. That tooth's coming out.", "Medicine", 14, 11204, 11205, "", need("tooth", once=True)),
        ("A toll? I'm a tax inspector. Where's your licence?", "Deception", 15, 11206, 11205, "", ONCE),
        ("(Roll out the keg of fire ale you found.)", "", 0, 11207, 11207, "", need("found:fire_ale", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn round and go another way.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 94 Hammertoe's Dig
def dig_hub():
    return [
        ("What are you digging for?", "", 0, 11402, 11402, "", ONCE),
        ("Dig any deeper and the old wards wake. Look at the marks on that lintel.", "History", 15, 11403, 11404, "",
         need("disc", once=True)),
        ("(Unroll Hammertoe's map you found - the one marked with the real vault.)", "", 0, 11405, 11405, "",
         need("found:hammertoe_map", once=True)),
        ("Hammertoe's coming back with forty Ironforge rifles. I'm the warning.", "Intimidation", 15, 11406, 11404, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their digging.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 96 Murdaloc's Warren
def warren_hub():
    return [
        ("(Look round the warren.)", "Survival", 12, 11602, 11603, "", ONCE),
        ("(Show them where the water runs, under the east ridge.)", "Nature", 14, 11604, 11605, "",
         need("thirst", once=True)),
        ("(Set the stone idol you found before the war-chief.)", "", 0, 11606, 11606, "",
         need("found:earthen_idol", once=True)),
        ("(Beat your chest, roar, and stare the war-chief down.)", "Intimidation", 15, 11607, 11605, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back out of the warren.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 98 The Guardian of Lethlor
def lethlor_hub():
    return [
        ("I'm only passing through. Why so angry?", "", 0, 11802, 11802, "", ONCE),
        ("I didn't take your egg. Look at me - would I be standing here?", "Persuasion", 15, 11803, 11804, "",
         need("egg", once=True)),
        ("(Hold out the warm black egg you found.)", "", 0, 11805, 11805, "", need("found:drake_egg", once=True)),
        ("The ogres took it. I've seen their camp.", "Deception", 14, 11806, 11804, "", need("egg", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away slowly.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 100 The Runaway Golem
def golem_hub():
    return [
        ("(Read the brass plate riveted to its chest.)", "", 0, 12002, 12002, "", ONCE),
        ("STAND DOWN, AUTHORISATION VERIATUS.", "", 0, 12003, 12003, "", need("plate", once=True)),
        ("(Duck under the ram and pull the governor lever.)", "Acrobatics", 14, 12004, 12005, "", ONCE),
        ("(Slot the control rod you found into its back.)", "", 0, 12006, 12006, "", need("found:control_rod", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave it to guard its patch of dirt.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 102 Angor Fortress
def angor_hub():
    return [
        ("(Look at the garrison.)", "Insight", 12, 12202, 12203, "", ONCE),
        ("Shadowforge has forgotten you, Commander. Go home while your men can still walk.", "Persuasion", 15, 12204,
         12205, "", need("forgotten", once=True)),
        ("(Hand over the sealed orders you found.)", "", 0, 12206, 12206, "", need("found:sealed_orders", once=True)),
        ("Ragnaros wants the garrison at the Gorge. I came to tell you. Nobody else would.", "Deception", 14, 12207,
         12205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk away from the walls.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 104 Anathemus
def giant_hub():
    return [
        ("(Speak to the mountain.) What do you want?", "", 0, 12402, 12402, "", ONCE),
        ("I'll see the shafts are filled. You can sleep.", "", 0, 12403, 12403, "", need("dreamer", once=True)),
        ("(Sing the old song back to it, the one you found.)", "", 0, 12404, 12404, "", need("found:giants_song", once=True)),
        ("(Stand your ground and shout it down.)", "Intimidation", 16, 12405, 12406, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away before it wakes properly.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 92 Boss Tho'grun
    11201: ("A great slab of an ogre sits on a boulder beside the road, with a club across his knees and a cloth tied "
           "round his jaw. Two more stand behind him. He holds out a hand the size of a shield. / \"Toll. Road is "
           "Tho'grun's. Pay shiny, or Tho'grun breaks you in half and keeps BOTH halves.\" He winces as he says it.",
           toll_hub(), {"speaker": 1}),
    11202: ("The cloth round his jaw is soaked through, and one side of his face is swollen up like a ripe melon. Every "
           "time he talks he winces. A tooth gone bad - an ogre's tooth, as big as your thumb. He's been in agony for "
           "days, and he's taking it out on everyone who comes down this road.", toll_hub(), narr(sets="tooth")),
    11203: ("A big ogre with a big club. You can't read more than that before he leans forward, scowling.", toll_hub(),
           narr(patience=-1)),
    11204: ("You get your hand in his mouth - very bravely - find the tooth, and pull. The roar shakes dust off the "
           "hills. Then Tho'grun is holding a black tooth in his palm and staring at it, and the pain is gone from "
           "his face for the first time in a week. \"...Tiny one is GOOD.\" He gives you the tooth, as a great "
           "honour, and waves the road open with his club.",
           [("(Pocket the tooth. Somehow.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    11205: ("\"OW.\" Tho'grun clutches his jaw and glares at you. \"Tiny one makes it WORSE.\"",
           toll_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    11206: ("Tho'grun has no idea what a licence is, or a tax inspector, and neither do his guards. They look at each "
           "other. The idea that there is someone above the boss, who sends little people to count things, worries "
           "them deeply. \"Tho'grun... pays next time,\" he mutters, and the three of them shuffle off into the hills "
           "before anyone can ask for anything else.",
           [("See that you do.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    11207: ("The keg's Dark Iron stencil means nothing to him, but the smell does. He knocks the bung out with one "
           "finger and drinks. The fire ale goes down; his eyes water; and then - slowly - the swelling in his jaw "
           "stops mattering at all. \"Is good toll,\" he says thickly, and hugs the keg like a child. \"Road is "
           "open. Road is open for ever.\"",
           [("Enjoy it.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    11290: ("Tho'grun stands up, and keeps standing up. \"No toll. Then Tho'grun takes it out of you.\"",
           [("Try it.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 94 Hammertoe's Dig
    11401: ("The Explorers' League dig has new owners. A Dark Iron in a soot-black coat stands at the lip of the shaft, "
           "directing two diggers, a heavy book open in one hand. The League's tents have been knocked flat. He "
           "glances up at you and smiles thinly. / \"Hammertoe sends a messenger. How quaint. Tell him the dig is "
           "under new management.\"", dig_hub(), {"speaker": 1}),
    11402: ("\"A disc,\" he says, as if to a child. \"Titan-make. The Ironforge fools found the door and didn't know what "
           "it was. I do.\" He taps the lintel of the shaft with his hammer. You look at it too, while he's talking: "
           "the marks cut into it are old and deep, and not all of them say 'welcome'.", dig_hub(),
           narr(sets="disc", speaker=1)),
    11403: ("You show him the warding-mark among the others - the one that means *keepers*, the one the League had "
           "carefully not dug past. Magregan reads it twice. His smile goes. He reads his own book, and goes slightly "
           "grey. \"...Pack up,\" he says to the diggers, quietly, and then much louder: \"PACK UP.\"",
           [("Mind the stairs.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    11404: ("\"Thank you for your contribution,\" says Magregan, and closes the book. \"Diggers - we have a new hole to "
           "fill.\"", dig_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    11405: ("He snatches the map out of your hands before you've finished unrolling it. Hammertoe's own hand, and the "
           "real vault marked, miles from here - under the Uldaman road. Magregan looks at his shaft, at the map, at "
           "the shaft again, and you can see him counting the weeks he's wasted. \"Diggers! Pick up your tools.\" He "
           "doesn't thank you. He doesn't need to; he's already gone.",
           [("Good luck finding it.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    11406: ("Magregan looks at you for a long moment, weighing it. Then he looks north up the road, as if he can hear "
           "the boots already. \"...Hammertoe never could keep his rifles in a row,\" he says, and shuts his book with "
           "a snap, and goes - but he walks backwards for the first twenty paces.",
           [("Run along.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    11490: ("\"Enough.\" Shadow gathers in Magregan's free hand. \"You'll do for ballast in the shaft.\"",
           [("We'll see.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 96 Murdaloc's Warren
    11601: ("Troggs crowd the mouth of a cave in the hillside: thin troggs, ribs showing. The biggest of them, scarred "
           "and wearing a dwarf's helmet upside down, pounds a bone maul on the ground as you come near, and the rest "
           "bare their teeth. / \"GRAHH. Stone-skin! Food? FOOD?\"", warren_hub(), {"speaker": 1, "emote": ROAR}),
    11602: ("The cave's pool is a crust of cracked mud. Their mushroom-beds have shrivelled. Every trogg here is "
           "thirsty and starving, and the war-chief is only holding them back because he hasn't decided yet whether "
           "you're worth eating. You notice, though, the green line of scrub along the foot of the east ridge: "
           "water's running under there.", warren_hub(), narr(sets="thirst")),
    11603: ("Bones and mud and a terrible smell. The troggs edge closer while you look.", warren_hub(), narr(patience=-1)),
    11604: ("You lead them out along the ridge and dig, and an arm's length down the ground goes dark and wet. Then the "
           "troggs are all digging, and the water's coming up, and nobody's thinking about you any more. Murdaloc "
           "drinks first, of course. Then he looks at you, pounds his chest twice, and goes back to the digging.",
           [("Drink up.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    11605: ("Murdaloc's maul comes down a hand's breadth from your foot. \"NO. Stone-skin talks too much.\"",
           warren_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    11606: ("The troggs go silent. The idol is earthen-work - a stone figure of the old makers - and to a trogg it is "
           "holier than anything in the world. Murdaloc goes down on his knees in front of it, and the whole warren "
           "with him. When he looks up at you, it's with something like terror. He picks up the idol in both hands, "
           "very carefully, and backs into the dark, and his tribe goes with him.",
           [("(Let them go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    11607: ("You roar. It echoes round the hills. For a long, long moment the war-chief stares at you - and then he "
           "puts his head on one side, bows his shoulders, and mutters something that sounds very like 'big stone-skin'. "
           "The troggs part to let you through.",
           [("(Walk through, slowly.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": BOW}),
    11690: ("\"FOOD!\" Murdaloc swings the maul over his head and the starving troggs surge forward.",
           [("Here they come.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 98 The Guardian of Lethlor
    11801: ("The ravine floor is cracked and smoking. Something long and black uncoils from the rocks above you: a "
           "drake, scales like burnt iron, two whelps hissing at its feet. Its voice is a furnace door opening. / "
           "\"Another thief. Another little thief come for my clutch.\"", lethlor_hub(), {"speaker": 1}),
    11802: ("\"Seven eggs I laid in the warm stone. Six lie there now.\" Its head swings toward a hollow in the rock, "
           "where six black eggs steam gently. \"Someone came in the night. Someone with hands.\" It looks at your "
           "hands.", lethlor_hub(), narr(sets="egg", speaker=1)),
    11803: ("The drake brings its head down until its eye is the size of a shield in front of your face, and looks into "
           "you for a long time. You hold still. At last it breathes out - hot, and smelling of sulphur - and draws "
           "back. \"...No. You are a fool, not a thief. Go. And if you find the thief...\" It doesn't finish. It "
           "doesn't need to.",
           [("I'll keep an eye out.", "", 0, PEACE, PEACE, "")], narr(speaker=1)),
    11804: ("Smoke curls from its nostrils. \"Lies. I can smell lies, little thing. They smell like you.\"",
           lethlor_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    11805: ("The drake goes absolutely still. Then, very gently, it takes the egg from your hands in its jaws - the "
           "teeth do not even scratch you - and lays it among the others, and curls round all seven. The whelps "
           "creep in under its wing. When it looks at you again, it is a different look entirely. \"Go in peace, "
           "egg-bringer. No fire of mine will touch you.\"",
           [("Look after them.", "", 0, PEACE, PEACE, "")], narr(speaker=1)),
    11806: ("Its eyes narrow to slits, and then turn west, toward the ogre hills. \"The Dustbelchers.\" It is up into the "
           "air in a single beat of its wings, the whelps scrambling after it, and the sound of its roar rolls away "
           "over the badlands. You find you don't want to be anywhere near those hills tonight.",
           [("...Sorry, ogres.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    11890: ("\"Thief.\" The drake's throat glows orange from inside. \"Burn.\"",
           [("Here it comes!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 100 The Runaway Golem
    12001: ("A siege golem of riveted iron stands in the middle of an empty patch of dust, steam leaking from every "
            "seam, its ram-arm raised. As you come close its head swivels to you with a grinding noise, and a voice "
            "like a kettle shrieks out of a grille in its chest. / \"HALT. THIS AREA IS GUARDED. HALT. THIS AREA IS "
            "GUARDED.\" There is nothing in the area.", golem_hub(), {"speaker": 1, "emote": POINT}),
    12002: ("A brass plate, half rubbed off by sand: PROPERTY OF L. VERIATUS. IN EVENT OF MALFUNCTION: ISSUE STAND-"
            "DOWN WITH OWNER AUTHORISATION. Under that, someone has scratched by hand: 'or just hit it with something "
            "heavy, it usually works'. The golem watches you read it.", golem_hub(), narr(sets="plate")),
    12003: ("A long, grinding pause. Then: \"AUTHORISATION... ACCEPTED.\" The ram-arm lowers. Steam sighs out of it all at "
            "once, and it turns, creaking, and starts the long walk back to Lotwil's camp, saying \"GOOD DAY\" to a "
            "cactus on its way past.",
            [("Good day.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    12004: ("You go under the ram as it swings and come up behind it, and the lever is exactly where you'd put it "
            "if you were a gnome. Clunk. The golem's lights go out; it sags; it sits down in the dust with a sound "
            "like a dropped stove. In a while, Lotwil will come and find it.",
            [("Nice and quiet.", "", 0, PEACE, PEACE, "")], N),
    12005: ("The ram catches the air a finger's width from your head. \"HALT,\" says the golem, louder.",
            golem_hub(), {"speaker": 1, "emote": EXCLAIM, "patience": -1}),
    12006: ("The rod goes in with a click. Every light on the golem turns green. \"NEW OPERATOR,\" it announces. "
            "\"AWAITING ORDERS.\" You tell it to go home. It goes home - and, being a golem, it goes in a perfectly "
            "straight line, through a cactus, two rocks and a thorn bush.",
            [("Well. It's home.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    12090: ("\"INTRUDER,\" the golem decides. Its ram draws back with a hiss of steam.",
            [("Oh no.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 102 Angor Fortress
    12201: ("Angor Fortress squats over the canyon, and its commander meets you in the gate: a Dark Iron in scorched "
            "plate, a warhammer on his shoulder, two soldiers behind him. All three are thin. / \"Ironforge spy, or "
            "Shadowforge courier? Choose your answer carefully. We've been waiting a long time for one of those, and "
            "we'd be glad to kill the other.\"", angor_hub(), {"speaker": 1}),
    12202: ("Their armour is polished, but their belts have been taken in. The chanter's robe is patched with sacking. "
            "Nobody has relieved this garrison in a very long time, and every one of them knows it - and the "
            "commander knows they know it. He's holding his fortress for masters who have forgotten it exists.",
            angor_hub(), narr(sets="forgotten")),
    12203: ("Three Dark Irons with weapons. That's all you can tell, before the commander's patience shows on his face.",
            angor_hub(), narr(patience=-1)),
    12204: ("The commander's jaw works. Behind him, the warrior lowers his axe a little, and doesn't raise it again. "
            "\"...A year,\" says the commander, at last. \"A year and two months.\" He looks up at his walls as if "
            "seeing them for the first time. \"Open the stores. Eat what's left. We march for the Gorge at dawn.\" He "
            "doesn't look at you again.",
            [("Safe road.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    12205: ("The warhammer comes down off his shoulder. \"A spy, then.\"",
            angor_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    12206: ("He breaks the seal with his thumb and reads, and his face does several things at once. The orders "
            "recall the garrison to the Searing Gorge - and they are dated eleven months ago. Somebody lost them on "
            "the road. \"Eleven months,\" he says, very quietly. \"Eleven months we've held this rock for nothing.\" "
            "He folds the orders into his gauntlet. \"Form up.\"",
            [("(Step aside for them.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    12207: ("He stares at you. You hold his eye. \"...Nobody else would,\" he repeats, and something in him wants it to "
            "be true so badly that he lets it be. \"Form up! We march for the Gorge!\" His soldiers are already "
            "gathering their packs.",
            [("Go on, then.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    12290: ("\"Spy.\" The commander raises his hammer. \"Angor has not fallen yet.\"",
            [("Let's see.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 104 Anathemus
    12401: ("What you took for a ridge of red rock is shifting. A great stone face opens two eyes like cave mouths, "
            "and dust pours off its shoulders as it heaves itself half upright. Its voice is a landslide, slowed "
            "down. / \"WHO... DIGS... IN ME?\"", giant_hub(), {"speaker": 1}),
    12402: ("\"I SLEPT,\" says the giant, \"WHEN THIS LAND WAS GREEN. NOW THE SMALL ONES DIG. THEIR SHAFTS ARE IN "
            "MY... BACK.\" It sounds more aggrieved than angry. \"I WISH ONLY TO SLEEP.\"", giant_hub(),
            narr(sets="dreamer", speaker=1)),
    12403: ("The giant considers this for a long time, as mountains do. \"...GOOD,\" it says. Its eyes close. Its "
            "shoulders settle. The dust stops falling. In a minute there is only a long red ridge again, with a face "
            "you can see if you squint.",
            [("Sleep well.", "", 0, PEACE, PEACE, "")], narr(speaker=1)),
    12404: ("The old song is slow and very low, and you can't sing it nearly low enough, but the giant knows it. Its "
            "eyes go half-closed. It hums along, and the ground hums with it, and the small stones dance on the "
            "rock. By the last line it has lain back down. By the time you stop singing, it is asleep.",
            [("(Tiptoe away.)", "", 0, PEACE, PEACE, "")], N),
    12405: ("You shout, and the giant blinks. Something so small, shouting at it - it has not happened in ten thousand "
            "years. It is so surprised that it forgets to be angry, and lies back down to think about it, and in the "
            "middle of thinking about it, falls asleep.",
            [("(Leave very quietly.)", "", 0, PEACE, PEACE, "")], N),
    12406: ("\"SMALL... AND LOUD.\" The giant heaves itself a little higher, and rocks crack off its shoulders.",
            giant_hub(), {"speaker": 1, "emote": ROAR, "patience": -1}),
    12490: ("The mountain wakes all the way. It stands. The ground goes out from under you.",
            [("This is going to hurt.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 11201, wager('Roll dice for the toll. I win: no toll. You win: double toll.', "dice", 1000, 11271, 11272))
DIALOGUE.update({
    11271: ('Tho\'grun stares at the dice. His face goes dark. "Dice... LIE." He stands up, all of him, and his friends close in. "Dice cheat Tho\'grun. Small thing cheat Tho\'grun."', [
        pay("The dice are fair. Keep half your losings anyway - for the tooth.", 500, PEACE),
        ("A wager's a wager, Tho'grun. Stand aside.", "", 0, FIGHT, FIGHT, ""),
        ("(Back away slowly.)", "", 0, END, END, ""),
    ], {"emote": ROAR}),
    11272: ('"Tho\'grun WIN!" He crushes your silver into his fist and winces at his jaw. "Toll doubled. Pay."', [
        pay('(Pay the toll as well.)', 1000, SOUR),
        wager('Double or nothing.', "dice", 2000, 11271, 11273, ONCE),
        ("I'll pay you in steel.", "", 0, FIGHT, FIGHT, ""),
        ('(Turn round.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    11273: ('"Again Tho\'grun win!" He holds out the shield-sized hand. "Pay. Or Tho\'grun keeps both halves."', [
        pay('(Pay the toll.)', 1000, SOUR),
        ('Come and take your halves.', "", 0, FIGHT, FIGHT, ""),
        ('(Turn round.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Lady of Stormwind (tools/story.py, thread "lady")
from dialogue_defs import story_on as _story  # noqa: E402
_story(DIALOGUE, 11803, "drake_spared,lean+1")
_story(DIALOGUE, 11805, "drake_egg_returned,lean+1")
_story(DIALOGUE, 11806, "drake_sent_on_ogres,lean-1")


# ---- the story: the Deep Doors, the Exiles, the Dark Iron Advance (tools/story.py)
from dialogue_defs import PEACE as _P6, add_to_hub as _hub6, need as _need6, story_on as _story6  # noqa: E402
_story6(DIALOGUE, 11403, "dig_warded,dig_ended,rep:explorers+1")
_story6(DIALOGUE, 11405, "magregan_sent,dig_ended,rep:explorers+1")
_story6(DIALOGUE, 11406, "dig_abandoned,dig_ended,rep:explorers+1")
for _n in (12403, 12404, 12405):
    _story6(DIALOGUE, _n, "anathemus_sleeps")
_hub6(DIALOGUE, 12401, ("The digging in your back has stopped. I saw to it myself.", "", 0, 12408, 12408, "",
                        _need6("story:dig_ended", once=True)))
DIALOGUE.update({
    12408: ("The giant is quiet for a long time, as if listening to something far down in its own stone. \"...YES,\" it "
            "says. \"THE SCRATCHING HAS STOPPED.\" Its eyes close, one and then the other, and it settles back with a "
            "sound like a landslide in no hurry. \"SMALL ONE... THANK...\" It doesn't finish. It's asleep.", [
        ("(Tiptoe away.)", "", 0, _P6, _P6, ""),
    ], {"speaker": 1, "story": "anathemus_sleeps,lean+1"}),
})
for _n in (12003, 12004, 12006):
    _story6(DIALOGUE, _n, "golem_home")
for _n in (12204, 12206, 12207):
    _story6(DIALOGUE, _n, "angor_to_gorge")
_hub6(DIALOGUE, 12201, ("Your sappers at the Stonewrought Dam ran home with their powder. Nobody is coming to relieve "
                        "you, Commander. Nobody is coming at all.", "Persuasion", 12, 12204, 12205, "",
                        _need6("story:dam_saved", once=True)))
DIALOGUE.update({
    12208: ("Angor Fortress squats over the canyon, and its commander meets you in the gate: a Dark Iron in scorched "
            "plate, a warhammer on his shoulder, two soldiers behind him. He has a letter crumpled in his fist. / \"The "
            "Loch Modan charges,\" he says, before you can speak. \"Never set. Sappers fled. We were to march the day the "
            "dam went.\" He looks out over the empty canyon. \"Now we wait. Again. What do you want?\"",
            list(DIALOGUE[12201][1]), {"speaker": 1}),
})


# ======================================================================================================================
# The dilemmas (a hungry camp; boys sent to do a man's killing).
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, NO, ONCE, PEACE, POINT, QUESTION, ROAR,  # noqa: E402
                           RUDE, SHY, SOUR, TALK, YES, need, story_on)

for _k in (11301, 11501):
    assert _k not in DIALOGUE, _k
SETTINGS.update({
    113: {"patience": 3, "snap": 11390, "meter": "Their Hunger"},
    115: {"patience": 3, "snap": 11590, "meter": "Their Nerve"},
})
START.update({
    113: (11301, "The fire is out, and the spit over it is empty."),
    115: (11501, "Two dropped picks lie in the dust where the boys stood."),
})


def hungry_hub():
    return [
        ("You ate your own?", "", 0, 11302, 11302, "", ONCE),
        ("(Watch the brute while the other one talks.)", "Insight", 12, 11303, 11304, "", ONCE),
        ("(Tell them where the springs went after the quake.)", "Survival", 12, 11305, 11304, "", ONCE),
        ("Go north. There's water and goats at the new springs. You don't have to do this.", "Persuasion", 13, 11306,
         11304, "", {"adv": "springs", "once": True}),
        ("(Show them what eats ogres.)", "Intimidation", 14, 11307, 11304, "", ONCE),
        ("Murg didn't starve. Look at the back of his head.", "", 0, 11308, 11308, "", need("murdered", once=True)),
        ("(Share your rations - and coin for the Kargath market.)", "", 0, 11309, 11309, "coin:800", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Back away from the fire.)", "", 0, END, END, ""),
    ]


def boys_hub():
    return [
        ("How old are you?", "", 0, 11502, 11502, "", ONCE),
        ("(Watch who they're really afraid of.)", "Insight", 12, 11503, 11504, "", ONCE),
        ("Ironforge pardons any Dark Iron who lays down arms. It's old law.", "History", 12, 11505, 11504, "", ONCE),
        ("(To the boys:) Run. Thelsamar takes in deserters. Your mothers would rather have you alive.", "Persuasion",
         13, 11506, 11504, "", need("conscripts", adv="pardon", once=True)),
        ("(To the darkweaver:) Sending children to do your killing? Come and do it yourself.", "Intimidation", 14, 11507,
         11504, "", ONCE),
        ("The Forgemaster changed your orders. Take the pups back to the city.", "Deception", 15, 11508, 11504, "", ONCE),
        ("The outpost you burned. Did you know there were people in it?", "", 0, 11509, 11509, "",
         need("outpost", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Walk on.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    # --------------------------------------------------------------------------------------------- 113 Dustbelcher Camp
    11301: ("A cookfire in a dry wash, and two ogres hunched over it, so thin the skin hangs off them in folds. On the spit "
            "turns something you take a moment to understand: a leg. An ogre's leg. The smaller ogre sees you looking and "
            "doesn't hide it. \"Drought,\" he says. \"No goats. No travellers. Old Murg die. Murg say: eat Murg. Ogre not "
            "waste.\" The big one behind him looks at you the way he looked at the leg.", hungry_hub(), {"emote": TALK}),
    11302: ('"Murg ask," the small ogre says, with dignity. "Murg old. Murg say: you live, Grok. Eat. Is ogre way, when '
            'gods take rain." His voice cracks. "Grok cry while cook. Grok still cry."', hungry_hub(),
            {"emote": SHY, "sets": "grok"}),
    11303: ("The brute has eaten well - better than the other one, by a long way: his belly is round under the folds. And "
            "on the spit, the back of the old ogre's skull is caved in. Murg didn't die of hunger. Someone hit him, from "
            "behind, while he slept.", hungry_hub(), {"speaker": 0, "sets": "murdered"}),
    11304: ('"Small thing talk," the brute rumbles. "Small thing also meat." He stands up.', hungry_hub(),
            {"speaker": 2, "emote": RUDE, "patience": -1}),
    11305: ("The quake last spring split the old springs dry - every shepherd in the Badlands knows it - and they came up "
            "again north of the ridge, in a gully the ogres would never have thought to look in. There's water there, and "
            "goats following the water.", hungry_hub(), {"speaker": 0, "sets": "springs"}),
    11306: ('Grok looks north for a long time. "...Water? Goat?" He puts his huge hand on the spit, gently, as if '
            'saying goodbye, and then he gets up. "Grok go. Murg want Grok live. Grok live." The brute follows, grumbling. '
            "You watch them out of sight.", [("(Go well.)", "", 0, PEACE, PEACE, "")], {"emote": BOW, "leaves": "0"}),
    11307: ("You stand up straight and let them see every scar and every blade, and you smile at them the way they smiled "
            "at you. Starving ogres are not brave ogres. They grab what's left on the spit and run.",
            [("(Let them go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    11308: ("Grok looks at the skull. He looks at the brute's round belly. He looks at the brute. The brute takes a step "
            "back. \"Murg old,\" the brute says. \"Murg die soon anyway.\" Grok makes a sound you've never heard an ogre "
            "make, and goes for him - and the two of them go crashing off down the wash, and they don't come back.",
            [("(Leave them to it.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    11309: ("You set down everything in your pack that can be eaten, and a purse beside it. Grok stares at it, then at you. "
            "\"Small thing... give?\" He eats a strip of jerky like it's the first food of his life. \"Grok not forget.\" "
            "They take the coin and head for the Kargath road.", [("(Go.)", "", 0, PEACE, PEACE, "")],
            {"emote": KNEEL, "leaves": "0"}),
    11390: ('The brute has decided. "Enough talk. Small thing is SUPPER." Grok doesn\'t stop him.',
            [("(Then fight.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 2, "emote": ROAR}),

    # ------------------------------------------------------------------------------------------ 115 Shadowforge Tunnelers
    11501: ("Two Dark Iron tunnelers block the cut - and they're boys, beardless, their picks too big for them, shaking. "
            "Behind them a darkweaver leans on a staff and smiles. \"Kill the surface-dweller, pups,\" he says pleasantly. "
            "\"Or I tell the Forgemaster your mothers would be happier in the slag pits.\"", boys_hub(),
            {"speaker": 3, "emote": POINT}),
    11502: ('"F-fourteen winters," the taller boy says. "Kel\'s thirteen." The darkweaver chuckles. "Old enough to dig. '
            'Old enough to burn a Mountaineer outpost, last week - weren\'t you, Brekk? You did ever so well." The boy\'s '
            "face crumples.", boys_hub(), {"speaker": 1, "sets": "conscripts,outpost"}),
    11503: ("They're not looking at you. They're looking at him - every time he moves, both boys flinch. The threat about "
            "their mothers isn't a joke. It's the only thing keeping those picks up.", boys_hub(),
            {"speaker": 0, "sets": "afraid"}),
    11504: ('"Did I say talk to it?" the darkweaver snaps, and the boys raise their picks again.', boys_hub(),
            {"speaker": 3, "emote": NO, "patience": -1}),
    11505: ("The Pardon of the Three Hammers: any Dark Iron who lays down arms on Bronzebeard ground is to be taken in, "
            "fed, and asked nothing - the old King's law, never repealed. The boys didn't know. You can see them not "
            "knowing it.", boys_hub(), {"speaker": 0, "sets": "pardon"}),
    11506: ("Brekk looks at you, then at the darkweaver, and his pick hits the dirt. Kel's follows. Then they run - back "
            "down the cut, towards Bronzebeard country, as fast as their legs go. The darkweaver watches them go, and "
            "sighs, and turns to you. \"Well. You've cost me two good diggers. Let's see what you're worth.\"",
            [("(Face him.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 3, "leaves": "1,2"}),
    11507: ("The darkweaver's smile goes thin. The boys look at him - waiting to see if he will - and when he doesn't move "
            "fast enough they see what he is, and they bolt. He swears and raises his staff at you alone.",
            [("(Good.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 0, "leaves": "1,2"}),
    11508: ('The darkweaver hesitates - orders change, and darkweavers who argue with the Forgemaster stop being '
            'darkweavers. "...Pups. Back to the city." He herds them off down the cut, glaring at you over his shoulder.',
            [("(Watch them go.)", "", 0, PEACE, PEACE, "")], {"speaker": 3, "leaves": "0"}),
    11509: ('Brekk is crying now, openly. "He said they were soldiers. He said - there was a woman, and she had a little '
            'girl, and he said shoot, and I -" He can\'t finish.', [
                ("That was his crime, not yours. Remember that.", "", 0, 11510, 11510, ""),
                ("Then you'll answer for it. Both of you.", "", 0, 11511, 11511, ""),
            ], {"speaker": 1, "emote": KNEEL}),
    11510: ("Brekk stares at you. Then he drops the pick, and Kel drops his, and the darkweaver is shouting at their backs "
            "as they run. He rounds on you, white with fury.", [("(Face him.)", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 0, "leaves": "1,2"}),
    11511: ('The boy\'s face closes like a door. "Then I\'ve nothing left to lose," he says, and lifts the pick.',
            [("(So be it.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
    11590: ('"Enough." The darkweaver raises his staff, and the boys - weeping - come at you.',
            [("(Defend yourself.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 3, "emote": ROAR}),
})
for _n in (11306, 11309):
    story_on(DIALOGUE, _n, "lean+1")                          # the hungry camp sent on its way
story_on(DIALOGUE, 11510, "lean+1,rep:darkiron+1")             # the boys forgiven
story_on(DIALOGUE, 11506, "lean+1")                            # ...or just sent running
story_on(DIALOGUE, 11511, "lean-1")                            # ...or held to it

# ---- the quests (tools/quests_badlands.py): how each scene ended, for the Journal
for _n, _f in [
        (11204, "tooth_pulled"), (11206, "thogrun_inspected"), (11207, "thogrun_ale"),
        (11306, "ogres_north"), (11307, "ogres_scared"), (11308, "grok_avenged"), (11309, "ogres_fed"),
        (11506, "boys_fled"), (11507, "boys_fled"), (11508, "boys_taken_back"), (11510, "boys_pardoned"),
        (11511, "boys_held"),
        (11604, "warren_water"), (11606, "warren_idol"), (11607, "murdaloc_cowed")]:
    story_on(DIALOGUE, _n, _f)
