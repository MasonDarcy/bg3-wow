"""Loch Modan's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

 31 Candlelight           tunnel rat kobolds round a candle stub (talk)
 32 The Mo'grosh Toll     two ogres collecting "Chok'sul's toll" on the road (talk)
 33 Chok'sul's Court      the ogre chieftain tries a captured miner for "stealing the road" (talk)
 34 Powder by the Dam     Dark Iron saboteurs packing charges near the dam (talk)
 41 Webs in the Woods     a body in the webs that the spiders didn't kill (talk)
 42 The Storm Circle      a trogg seer speaking with a voice from under the world (talk)
Treats in tools/treats_lochmodan.py feed in as "found:<flag>" clues: candle, ogre_toll, dam_orders, toll_tally,
coalskin_pamphlet, earthen_idol.
"""
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, ROAR, RUDE,
                           SHY, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    32: {"patience": 2, "snap": 3290},
    34: {"patience": 2, "snap": 3490},
}
START = {
    31: (3101, "The candle stubs are gone, and so are the kobolds."),
    32: (3201, "Only a flattened patch of road where the ogres stood."),
    34: (3401, "A scorch mark and an empty crate by the water."),
}


def candle_hub():
    return [
        ("I don't want your candle.", "", 0, 3102, 3102, "", ONCE),
        ("The troggs are coming this way. Better take your candles somewhere deeper.", "Deception", 13, 3103, 3104, "",
         ONCE),
        ("(Loom over the candle and blow gently on the flame.)", "Intimidation", 14, 3105, 3104, "", ONCE),
        ("(Light the dead wax stubs along the wall with a flick of fire.)", "", 0, 3106, 3106, "spell:Fire Bolt"),
        ("(Set down one of the miners' candles you found.)", "", 0, 3108, 3108, "", need("found:candle", once=True)),
        ("I'll leave. Your candle is safe.", "", 0, 3109, 3109, "", ONCE),
        ("Draw your weapon.", "", 0, FIGHT, FIGHT, ""),
    ]


def toll_hub():
    return [
        ("How much is the toll?", "", 0, 3202, 3202, "", ONCE),
        ("Chok'sul already took my toll. Up the road. Ask him.", "Deception", 14, 3205, 3206, "", ONCE),
        ("Let me count your takings for you. It's a lot of work, counting.", "Persuasion", 13, 3207, 3204, "",
         need("cant_count", once=True)),
        ("(Hand over the 'toll' you found - a sack of shiny pebbles.)", "", 0, 3208, 3208, "",
         need("found:ogre_toll", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ]


def dam_hub():
    return [
        ("(Look over the crate and the charges.)", "Investigation", 13, 3402, 3403, "", ONCE),
        ("Thaurissan sent me to check the charges. You're behind.", "Deception", 15, 3404, 3405, "", ONCE),
        ("(While they argue, palm the fuse cords out of the crate.)", "Sleight of Hand", 14, 3406, 3405, "", ONCE),
        ("Your fuses are soaked through. Look.", "", 0, 3407, 3407, "", need("wet_fuse", once=True)),
        ("(Show them their own orders - with a Mountaineer's seal stamped over them.)", "", 0, 3408, 3408, "",
         need("found:dam_orders", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk on.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 31 Candlelight
    3101: ("Three kobolds crouch round a guttering candle stub wedged on a rock, shielding it from the wind with their "
           "paws. The biggest - a geomancer with a scorched snout - leaps up and waves a little knife at you. "
           '"You no take candle!"', candle_hub(), narr(emote=EXCLAIM)),
    3102: ('"Everybody take candle!" the geomancer wails. "Stomp-folk take candle. Trogg take candle. Dark Iron take '
           'candle, and boom-powder, by big wall of water! Kobold see!"', candle_hub(), {"emote": RUDE}),
    3103: ("The kobolds look at each other, squeak in alarm, and snatch up the candle. In a moment they're gone into a "
           "crack in the rocks, still arguing about who gets to carry it.", [("Off you go.", "", 0, PEACE, PEACE, "")],
           narr(leaves="0")),
    3104: ('"Kobold not stupid!" The geomancer\'s snout flares. The others draw their knives.',
           [("Fine.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
    3105: ("The flame shivers. The kobolds shriek as one - the geomancer scoops up the candle in both paws and they flee, "
           "tails between their legs.", [("...That worked.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3106: ("Every dead stub along the wall flares alight at once. The kobolds stare, then drop flat on their bellies. "
           '"Candle-maker," the geomancer whispers. "Big candle-maker." They will not get up until you\'ve gone.',
           [("Rise, little ones.", "", 0, PEACE, PEACE, "")], narr(emote=BOW)),
    3108: ("You set the fat white miner's candle on the rock. The kobolds go very still. Then the geomancer creeps "
           "forward, sniffs it, and hugs it to his chest. \"You good stomp-folk,\" he decides, and they scurry off with "
           "their treasure.", [("Enjoy it.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3109: ('The geomancer squints at you for a long moment. "...You promise?" You promise. He sits back down, curls '
           'round his candle, and pointedly ignores you. The others follow suit.',
           [("Good night, then.", "", 0, PEACE, PEACE, "")], {"emote": SHY}),

    # ------------------------------------------------------------------ 32 The Mo'grosh Toll
    3201: ('Two ogres plant themselves in the middle of the road. The bigger one thumps a club as long as you are into his '
           'palm. "You. Small thing. Dis Mo\'grosh road. Pay Chok\'sul toll, or Gor\'mul smash."', toll_hub(),
           {"emote": POINT}),
    3202: ('"Toll is..." The ogre counts on his fingers. He loses his place, glares at his hand, and starts again. The '
           'other ogre tries to help and they both lose count. "...Many shiny," Gor\'mul decides.', toll_hub(),
           {"emote": QUESTION, "sets": "cant_count"}),
    3204: ('"Gor\'mul getting angry," Gor\'mul announces, in case you hadn\'t noticed.', toll_hub(),
           {"emote": RUDE, "patience": -1}),
    3205: ('The ogres look at each other. "Chok\'sul greedy," the smaller one rumbles. "Chok\'sul take toll and not '
           'share." They stomp off up the road, muttering, to have words with their boss.',
           [("Good luck with that.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3206: ('"You lie!" Gor\'mul roars. "Chok\'sul not here today! Smash!"', [("So much for that.", "", 0, FIGHT, FIGHT, "")],
           {"emote": ROAR}),
    3207: ("You count their takings with great ceremony - two coppers, a button, a lot of pebbles - and announce a "
           "staggering fortune. The ogres are overjoyed. Gor'mul pats you on the head, hard, and they lumber off to tell "
           "Chok'sul how rich they are.", [("Ow. You're welcome.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3208: ("You hold out the sack. Gor'mul tips it into his palm - a heap of glittering mica and polished river stones - "
           "and his eyes go wide. \"Shiny,\" he breathes. \"So much shiny.\" They forget you entirely.",
           [("Pleasure doing business.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3290: ('"Enough talk!" Gor\'mul hefts his club. "Gor\'mul take toll from small thing\'s pockets. After smash."',
           [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 34 Powder by the Dam
    3401: ("Two Dark Iron dwarves kneel over a crate stamped with the anvil of Thaurissan, packing black powder into iron "
           "casings. One looks up, hand going to his hammer. \"Bronzebeard dog. Walk on, if ye value yer knees.\"",
           dam_hub(), {"emote": RUDE}),
    3402: ("While they glare at you, you take a good look at the crate. The fuse cords coiled on top are dark and limp - "
           "soaked through. Whoever stored them did it next to the water.", dam_hub(), narr(sets="wet_fuse")),
    3403: ('"Oi! Eyes off the goods!" The sapper slams the lid shut.', dam_hub(), {"emote": NO, "patience": -1}),
    3404: ('The insurgent goes pale under the soot. "We\'re - aye, we know, we know. Tell the Emperor it\'ll be done." '
           "They grab their tools and hurry off towards the hills, leaving the crate behind.",
           [("See that it is.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3405: ('"Ye think we\'re fools?" The insurgent rises, hammer in hand. "No witnesses."',
           [("Have it your way.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
    3406: ("By the time they've finished arguing about who forgot the matches, every fuse cord is in your pack. The sapper "
           "reaches into the crate, freezes, and swears. They stare at each other, then at you - and decide they'd rather "
           "explain this to their masters than to you.", [("Run along.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3407: ("The sapper lifts a cord, and water drips off the end. He looks at the insurgent. The insurgent looks at him. "
           '"YOU were meant to keep them dry!" They are still shouting at each other as they storm off, leaving the '
           "useless crate behind.", [("Have a good day.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3408: ("The insurgent reads the orders, then the Mountaineers' seal stamped across them, and goes grey. \"They know,\" "
           'he breathes. "They know everything." The two of them are gone before you can say another word.',
           [("They do now.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    3490: ('"Enough." The insurgent stands, and the sapper hefts a lit casing. "Should\'ve walked on."',
           [("Too late now.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 3201, wager('Drink me for it. Last one standing decides the toll.', "drink", 500, 3271, 3272))
DIALOGUE.update({
    3271: ('Gor\'mul sways, sits down hard in the road and starts to snore. Chok\'sul looks at him, then at you, then shrugs. "...Gor\'mul say small thing can go. Gor\'mul say nothing. Small thing go."', [
        ("(Step over him.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": QUESTION}),
    3272: ('You wake in the ditch with a head like a drum. Gor\'mul is still upright, hiccuping, counting your silver on his fingers. "Small thing drink like baby. Toll STILL owed."', [
        pay('(Pay the toll as well.)', 500, SOUR),
        wager('Again. Double or nothing.', "drink", 1000, 3271, 3273, ONCE),
        ('(Get up swinging.)', "", 0, FIGHT, FIGHT, ""),
        ('(Crawl away.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    3273: ('"HA! Small thing fall down AGAIN!" Gor\'mul thumps his club into his palm. "Pay toll. Or smash."', [
        pay('(Pay the toll.)', 500, SOUR),
        ('Smash, then.', "", 0, FIGHT, FIGHT, ""),
        ('(Crawl away again.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Dark Iron Advance (tools/story.py, thread "advance")
from dialogue_defs import story_on as _story12  # noqa: E402
for _n in (3404, 3406, 3407, 3408):
    _story12(DIALOGUE, _n, "dam_saved,rep:ironforge+1")


# ======================================================================================================================
# The darker scenes (a court, a body in the webs, a voice under the stones). Finds: toll_tally (33), coalskin_pamphlet
# (41), earthen_idol (42) in tools/treats_lochmodan.py.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHOUT, SHY, TALK, YES, need, story_on)

SETTINGS.update({
    33: {"patience": 3, "snap": 3390, "meter": "Court's Patience"},
    41: {"patience": 3, "snap": 4190, "meter": "Time"},
    42: {"patience": 3, "snap": 4290, "meter": "Nerve"},
})
START.update({
    33: (3301, "The ring of stones is empty. A cold cooking pot lies on its side in the grass."),
    41: (4101, "The web hangs empty between the pines, torn where the body was."),
    42: (4201, "The standing stones are only stones now, and the air between them is still."),
})


# ---------------------------------------------------------------------------------------------------- 33 Chok'sul's court
def court_hub():
    return [
        ("What is he charged with?", "", 0, 3302, 3302, "", ONCE),
        ("Every accused gets someone to speak for him. I'll speak for this one.", "Persuasion", 13, 3303, 3304, "", ONCE),
        ("(Watch the shaman while the chieftain talks.)", "Insight", 12, 3305, 3304, "", ONCE),
        ("Ogre custom has an old way to settle a charge like this.", "History", 12, 3306, 3304, "", ONCE),
        ("(Hold up the tally stick from the midden: the toll, notched as paid - in the shaman's mark.)", "", 0, 3310, 3310,
         "", need("found:toll_tally", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("This isn't my business. (Walk away.)", "", 0, END, END, ""),
    ]


def defence():
    return [
        ("He paid. Ask your shaman where the toll went.", "Intimidation", 14, 3311, 3312, "",
         need("shaman_took", adv="found:toll_tally", once=True)),
        ("Then put me in the pot instead. Let him go.", "", 0, 3313, 3313, "", ONCE),
        ("(Pay the old gift-price for his life.)", "", 0, 3307, 3307, "coin:1500", need("gift_price", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]


DIALOGUE.update({
    3301: ("A ring of rough stones, a fire, and a cooking pot big enough to bathe in. Chok'sul sits on a boulder like a "
           "throne. Beside him his shaman holds a rope, and on the end of the rope, trussed and gagged, is a dwarf miner "
           "with Thelsamar's badge on his coat. \"Small thing come to Chok'sul court!\" the chieftain booms. \"Good. "
           "Small thing watch justice. Then small thing watch supper.\"", court_hub(), {"emote": LAUGH}),
    3302: ('"Thief!" Chok\'sul points a finger like a sausage at the dwarf. "Walk Mo\'grosh road. No pay toll. Road '
           'is Chok\'sul road - walk road, steal road. Small things all thieves. Everybody know." The shaman nods '
           'gravely. "Small things born thieves," he agrees. "Is in their blood. Pot is mercy."', court_hub(),
           {"emote": POINT, "sets": "the_charge"}),
    3303: ("Chok'sul blinks. Nobody has ever asked to speak at his court before, and he likes the sound of it - a proper "
           "court, like the big chieftains have. \"Small thing speak,\" he decides, settling back. \"Chok'sul is WISE. "
           "Chok'sul listen.\" The shaman's grip tightens on the rope.", defence(), {"emote": YES, "sets": "advocate"}),
    3304: ('"Small thing talk too much," the shaman hisses, and Chok\'sul grunts, unimpressed. The pot bubbles.',
           court_hub(), {"emote": RUDE, "patience": -1}),
    3305: ("While Chok'sul rants, you watch his shaman. He keeps touching a pouch on his belt - a fat one that clinks - "
           "and every time the dwarf tries to speak round his gag, the shaman yanks the rope. He doesn't want the "
           "prisoner heard. Whatever the miner paid, it didn't reach the chieftain.", court_hub() + defence()[:1],
           {"speaker": 0, "sets": "shaman_took"}),
    3306: ("You remember the old stories from the border forts: an ogre chieftain's judgement can always be bought off "
           "with a gift-price - shiny paid into the chief's own hand, before witnesses, so no one can say he was "
           "cheated. It makes the chief look generous and rich at once. Ogres love it.", court_hub() + defence()[2:3],
           {"speaker": 0, "sets": "gift_price"}),
    3307: ("You count the coin into Chok'sul's palm, slowly, so everyone can see. The chieftain swells with pride. "
           "\"Chok'sul GENEROUS,\" he announces to nobody in particular, and waves at the shaman, who cuts the rope with "
           "very bad grace. The miner stumbles off down the road without looking back.",
           [("Justice is served.", "", 0, PEACE, PEACE, "")], {"emote": BOW, "leaves": "0"}),
    3310: ("Chok'sul squints at the tally stick: the toll notched off as paid, and beside the notches, the shaman's own "
           "rune. He looks at the stick. He looks at the shaman's fat pouch. The shaman starts to back away. \"Chok'sul "
           "court,\" the chieftain rumbles, very slowly, \"have NEW thief.\" The miner is forgotten; he takes his "
           "chance and runs. The last you see of the ogres, Chok'sul is chasing his shaman into the hills.",
           [("Court is adjourned.", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    3311: ("\"Where is it?\" you ask the shaman, loudly, and step close. \"The toll he paid. Show your chieftain.\" The "
           "shaman's hand goes to his pouch before he can stop it. Chok'sul sees. There is a long, dangerous silence - "
           "then the chieftain roars and lunges for his shaman, and the miner, forgotten, wriggles free and bolts. The "
           "two ogres are still crashing about in the bracken when you leave.", [("Fair trial.", "", 0, PEACE, PEACE, "")],
           {"speaker": 0, "leaves": "0"}),
    3312: ('"Small thing call shaman THIEF?" Chok\'sul heaves himself up off his throne. "In Chok\'sul COURT?"',
           [("I did.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
    3313: ("The court goes silent. Chok'sul stares at you for a long time. \"Small thing... want pot?\" he asks at last, "
           "baffled. \"For other small thing?\" He waves, and the shaman cuts the miner loose - the dwarf throws you one "
           "look you won't forget and runs. Then the ogres turn to you, licking their lips. The shaman reaches for the "
           "rope. They're close, and they're not expecting a fight from something that offered itself for supper.",
           [("(Strike first.)", "", 0, AMBUSH, AMBUSH, "")], {"emote": QUESTION}),
    3390: ('"ENOUGH!" Chok\'sul smashes his fist into the throne. "Court say: small thing ALSO thief! Two in pot!"',
           [("Not today.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ---------------------------------------------------------------------------------------------- 41 Webs in the Woods
    4101: ("Between two pines hangs a web as wide as a cart, torn through the middle, and under it lies a body, still "
           "wrapped to the shoulders in grey silk. Three lurkers pick their way over the web above it, clicking softly. The dead man's boots are good dwarven "
           "work, iron-shod - Dark Iron work - and his face, turned towards you, is the colour of old coal.",
           [
               ("(Study the body from where you stand.)", "Perception", 11, 4102, 4103, "", ONCE),
               ("(Read the body properly: how long dead, and what killed him.)", "Medicine", 12, 4104, 4103, "", ONCE),
               ("(Watch the spiders. Are they hunting, or feeding?)", "Nature", 12, 4105, 4103, "", ONCE),
               ("(Slip in while they feed and drag him clear.)", "Stealth", 13, 4106, 4107, "", ONCE),
               ("(Send a lick of flame up the web.)", "", 0, 4110, 4110, "spell:Fire Bolt"),
               ("Attack.", "", 0, FIGHT, FIGHT, ""),
               ("Leave him.", "", 0, END, END, ""),
           ], {"speaker": 0}),
    4102: ("Under the silk at his chest the web is stained dark, and something juts out of it: the snapped-off shaft of "
           "a crossbow bolt, fletched in red. The spiders didn't kill him. Somebody shot him, and the lurkers found what "
           "was left.", "web_hub", {"speaker": 0, "sets": "bolt_wound"}),
    4103: ("A lurker turns towards the sound you made and comes a few steps down the web, forelegs raised, tasting the "
           "air.", "web_hub", {"speaker": 0, "patience": -1}),
    4104: ("Dead three days at least - before the webbing, not under it: the silk is wound over a wound that had "
           "stopped bleeding. Shot once, from behind, with a crossbow; the bolt broke on a rib. His hands are a smith's, "
           "burned and scarred - and on the back of one is a fresh Ironforge citizen's brand. He'd left the Dark Irons. "
           "He'd been made welcome. And somebody here hadn't welcomed him at all.", "web_hub",
           {"speaker": 0, "sets": "bolt_wound,exile"}),
    4105: ("They aren't hunting. They're bloated and slow, feeding at leisure. A lurker this full won't chase anything "
           "that doesn't come at it - which means whatever killed this man wasn't a spider, and that you could take him, "
           "if you're careful.", "web_hub", {"speaker": 0, "sets": "fed"}),
    4106: ("Moving when they move, still when they stop, you get under the web, cut the silk away and drag him clear. The "
           "lurkers hiss and draw back into the pines; they've eaten well enough. You carry him out of the trees. He'll "
           "be buried as what he chose to be - one of Ironforge's.",
           [("Somebody will answer for this.", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4107: ("A strand of silk catches on your sleeve and the whole web shivers. Three sets of eyes turn your way.",
           [("Here they come.", "", 0, FIGHT, FIGHT, "")], {"speaker": 0}),
    4108: ("The red fletching on the bolt in his chest is the same red as the bolts in the crate you found, under the "
           "pamphlets: THELSAMAR FOR BRONZEBEARDS. COAL-SKINS GO HOME. Somebody in Thelsamar meant every word. You know "
           "whose crossbow this was, now - and the lurkers, sated and slow, are no reason to leave him here.",
           [
               ("(Cut him free and carry him out.)", "Athletics", 13, 4109, 4107, "", {"adv": "fed"}),
               ("Attack.", "", 0, FIGHT, FIGHT, ""),
           ], {"speaker": 0, "sets": "killer_known"}),
    4109: ("You haul him out from under the web and away through the pines while the lurkers sulk in the branches. You'll take him to "
           "Thelsamar, and the pamphlets with him, and the crossbow's owner can explain to the Mountaineers why a "
           "citizen of Ironforge died with one of his bolts in his back.",
           [("Let them explain.", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4110: ("Flame races up the silk. The lurkers shriek and scatter into the pines, and the silk round the body burns "
           "away. Under the burned silk: a crossbow bolt, fletched in red, in his back. You take him with you.",
           [("Rest, smith.", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4190: ("The lurkers have finished with the body. Now they're looking at you.",
           [("Then come on.", "", 0, FIGHT, FIGHT, "")], {"speaker": 0}),

    # ---------------------------------------------------------------------------------------------- 42 The Storm Circle
    4201: ("Seven standing stones, and the air between them hums like a struck bell. Two trogg shamans sway at the edge "
           "of the ring, eyes rolled back to the whites. In the middle squats the seer - and as you come close its jaw "
           "falls open, wider than a jaw should, and a voice comes out that is not a trogg's. It is calm. It is many. "
           "\"Little flesh. Little forgetting thing. Come closer. We remember what you were.\"", "storm_hub",
           {"speaker": 3}),
    4202: ('"We are the ones who dream beneath. We made the stone-folk soft, and they forgot. We made these from what was '
           'left, and they forgot again." The seer\'s head tilts, too far. "You forget too, little flesh. Every night, a '
           'little. We are very patient."', "storm_hub", {"speaker": 3, "sets": "dreamer", "patience": -1}),
    4203: ("You make yourself look away from the seer, at the shamans. They're shaking. One has bitten through its lip. "
           "Their hands are clenched so hard the claws have gone into the palms. They aren't worshipping. They're "
           "holding on. Whatever is speaking is making them do this.", "storm_hub", {"speaker": 0, "sets": "afraid"}),
    4204: ("The voice is not in the seer's mouth any more. It's behind your eyes, patient and warm, telling you about "
           "the dark under the mountains and how restful it is. You shake your head. It doesn't quite go.", "storm_hub",
           {"speaker": 0, "patience": -1}),
    4205: ("You name it aloud - the old powers under the world, the ones the makers chained in the deep places. The hum "
           "falters. The seer's mouth works, soundless, as if the name were a stone in its throat. \"...Clever,\" it "
           "says at last, thinner now. \"Clever flesh. Names do not keep the door shut.\"", "storm_hub",
           {"speaker": 3, "sets": "named"}),
    4206: ("One stone hums lower than the rest, a note under the note, and the sound runs from it into the others like "
           "water through a channel. You put your hand on it - it's warm - and break the line of the ring. Every stone "
           "goes silent at once. The seer folds up like a dropped coat. The shamans scream, scoop it up and run, and "
           "do not stop running.", [("(Breathe.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4207: ("\"It isn't yours,\" you tell the shamans, slowly, as if to frightened children. \"The voice. You don't have "
           "to hold it.\" One of them whimpers. Then both let go of the ring at once - and the seer chokes, and the voice "
           "is gone, and the shamans drag their seer out of the circle and away into the hills.",
           [("Go home.", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4208: ("You hold up the little stone figure: a dwarf with skin of granite, the old earthen, the stone-folk the "
           "voice spoke of. The shamans stare. One reaches out, very slowly, and touches its own grey hide, and then the "
           "figurine, and makes a sound you will remember for a long time. The voice screams - an ugly, thin, furious "
           "sound - and is gone. The troggs carry their seer away without a backward look.",
           [("(Let them go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4209: ("\"Yes,\" you say. \"I hear you. I'm listening.\" The voice purrs, pleased, and for a moment the dark under "
           "the mountains opens in front of you like a door - and in it, very clearly, you see which stone the ring "
           "turns on: the lowest, the warmest, the one the others hum to. Then the door closes, and you're standing in "
           "the circle with your heart going like a hammer. You did not like how easy that was.", "storm_hub",
           {"speaker": 0, "sets": "vision", "patience": -1}),
    4290: ('The voice stops being calm. "ENOUGH." Every stone shrieks, and the troggs come at you with the whites of '
           'their eyes showing and the voice still pouring out of the seer\'s mouth.',
           [("(Fight it.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 3}),
})


def _storm_hub():
    return [
        ("Who's speaking?", "", 0, 4202, 4202, "", ONCE),
        ("(Don't listen to the voice. Watch the troggs.)", "Insight", 12, 4203, 4204, "", ONCE),
        ("(Name what's speaking.)", "Religion", 13, 4205, 4204, "", ONCE),
        ("(Find the stone the whole ring hangs on, and break the circle.)", "Arcana", 14, 4206, 4204, "",
         {"adv": "vision", "once": True}),
        ("(To the shamans:) You don't have to hold it. Let go.", "Persuasion", 13, 4207, 4204, "",
         need("afraid", adv="named", once=True)),
        ("(Hold up the stone figurine: what the troggs were, before.)", "", 0, 4208, 4208, "",
         need("found:earthen_idol", once=True)),
        ("(Play along with it:) I hear you. Show me.", "Deception", 14, 4209, 4204, "", need("dreamer", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Back away from the circle.)", "", 0, END, END, ""),
    ]


def _web_hub():
    return [
        ("(Read the body properly: how long dead, and what killed him.)", "Medicine", 12, 4104, 4103, "", ONCE),
        ("(Watch the spiders. Are they hunting, or feeding?)", "Nature", 12, 4105, 4103, "", ONCE),
        ("(Match the red fletching to the crossbow bolts you found under those pamphlets.)", "", 0, 4108, 4108, "",
         need("bolt_wound,found:coalskin_pamphlet", once=True)),
        ("(Slip in while they feed and drag him clear.)", "Stealth", 13, 4106, 4107, "", {"adv": "fed", "once": True}),
        ("(Send a lick of flame up the web.)", "", 0, 4110, 4110, "spell:Fire Bolt"),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him.", "", 0, END, END, ""),
    ]


# (the hubs above are named: fill them in)
for _nid, _node in list(DIALOGUE.items()):
    if _node[1] == "storm_hub":
        DIALOGUE[_nid] = (_node[0], _storm_hub()) + tuple(_node[2:])
    elif _node[1] == "web_hub":
        DIALOGUE[_nid] = (_node[0], _web_hub()) + tuple(_node[2:])

# the story: what these scenes do to the shared world
for _n in (3307, 3310, 3311):
    story_on(DIALOGUE, _n, "rep:ironforge+1,lean+1")          # the miner walks home
story_on(DIALOGUE, 3313, "rep:ironforge+1,lean+1")             # offered yourself for him
for _n in (4106, 4109, 4110):
    story_on(DIALOGUE, _n, "lean+1")                           # the exile is carried home
story_on(DIALOGUE, 4109, "rep:darkiron+1")                     # ...and someone will answer for him


# ======================================================================================================================
# Crime and justice.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 4001 not in DIALOGUE
SETTINGS.update({40: {"patience": 3, "snap": 4090, "meter": "The Birds", "sour": 4091}})
START.update({40: (4001, "Only flattened grass where the body lay, and the buzzards are gone.")})


def scene_hub():
    return [
        ("(Look at the wound.)", "Medicine", 12, 4002, 4003, "", ONCE),
        ("(Search the satchel and his pockets.)", "Investigation", 12, 4004, 4003, "", ONCE),
        ("(Read the ground around him.)", "Survival", 12, 4005, 4003, "", ONCE),
        ("(Something here doesn't fit. Stand back and look at the whole scene.)", "Perception", 13, 4006, 4003, "", ONCE),
        ("(Think it through: who would do this, and why.)", "", 0, 4010, 4010, "", need("page,coins", once=True)),
        ("(Wave the buzzards off.)", "", 0, FIGHT, FIGHT, ""),
        ("(Leave him for the birds.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    4001: ("Three buzzards circle low over the meadow, and one has already landed - on a body lying face-down in the "
           "grass. A dwarf in a good coat, a satchel beside him, a collector's brass badge on his collar. The buzzard "
           "on the ground hops back from you, wings half open, and waits. The others keep circling.", scene_hub(),
           {"speaker": 0}),
    4002: ("One blow, to the back of the head, from something heavy and narrow-faced: a mason's hammer, or a miner's. "
           "Struck from his left. Whoever did it swung left-handed - and he never saw it coming. There's no other mark "
           "on him. He didn't fight.", scene_hub(), {"speaker": 0, "sets": "lefty"}),
    4003: ("A buzzard drops onto the body with a thump and tears at the coat before you can stop it.", scene_hub(),
           {"speaker": 0, "patience": -1}),
    4004: ("His purse is still on his belt, fat with the day's collections. Not a robbery, then. In the satchel, a "
           "debt-ledger - and one page has been torn out, roughly, from the back. The stub of it still shows the top "
           "line: 'Partnership accounts - Hamm Stonebrow & self.' Inside the cover, three names with debts against "
           "them: the widow Brassmoor, a few coppers; a miner called Gorrin Pike, a great deal; and his own partner.",
           scene_hub(), {"speaker": 0, "sets": "page,coins,suspects"}),
    4005: ("Two sets of boots came down the path together, side by side, unhurried - he walked here with someone he knew. "
           "Only one set goes back: hobnailed, heavy, with a drag to the left foot. Gorrin Pike walks with a limp; "
           "everyone in Thelsamar knows it. But a limp drags the bad foot, and these prints drag the left - and the "
           "stride is long and easy. Someone was faking.", scene_hub(), {"speaker": 0, "sets": "fake_limp"}),
    4006: ("The purse left behind. The single page torn out. The fake limp, if you've seen it - all of it says the same "
           "thing: whoever did this wanted it to look like a desperate debtor, and didn't want anyone reading the "
           "partnership accounts.", scene_hub(), {"speaker": 0, "sets": "staged"}),
    4010: ("You go over it. A friend, walked here side by side. A hammer, left-handed. The purse untouched. The one page "
           "anyone would want gone: the partnership accounts. Who did this?", [
               ("The miner, Gorrin Pike. He owed the most, and those are his boots.", "", 0, 4011, 4011, ""),
               ("The widow Brassmoor. Nobody suspects a widow.", "", 0, 4012, 4012, ""),
               ("His partner, Hamm Stonebrow. The torn page was their accounts - and somebody faked a limp.", "", 0,
                4013, 4013, "", need("fake_limp")),
               ("His partner. The torn page was their accounts.", "Insight", 13, 4013, 4014, "", need("!fake_limp")),
           ], {"speaker": 0}),
    4011: ("You'll take it to the Mountaineers in Thelsamar: Gorrin Pike, the debts, the boots. They'll hang him. "
           "Somewhere at the back of your mind something keeps not fitting, and you tell it to be quiet.",
           [("(Case closed.)", "", 0, SOUR, SOUR, "")], {"speaker": 0, "leaves": "0"}),
    4012: ("You say it, and it sounds foolish even to you. A widow, a few coppers, a mason's hammer? You'll tell the "
           "Mountaineers what you saw and let them make of it what they will.", [("(Enough.)", "", 0, SOUR, SOUR, "")],
           {"speaker": 0, "leaves": "0"}),
    4013: ("Hamm Stonebrow: the man who walked here beside him, the man who stood to have the whole business, the only "
           "man who'd want those accounts gone - and who'd know Gorrin Pike's boots and his limp well enough to fake "
           "them. You'll take the ledger and the stub to the Mountaineers. Somewhere in Thelsamar, a left-handed dwarf "
           "is about to have a very bad day.", [("(Case closed.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    4014: ("It feels right. But a feeling isn't proof, and you don't have the proof. You'll tell the Mountaineers your "
           "suspicion; whether they listen is up to them.", [("(It'll have to do.)", "", 0, SOUR, SOUR, "")],
           {"speaker": 0, "leaves": "0"}),
    4090: ("The buzzards stop waiting. They come down on the body all at once, and on you.",
           [("(Drive them off.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 0}),
    4091: ("The buzzards have done their work while you worked; there's not much left of the scene to read. You take the "
           "satchel and go.", [("(Go.)", "", 0, SOUR, SOUR, "")], {"speaker": 0, "leaves": "0"}),
})
story_on(DIALOGUE, 4013, "rep:ironforge+1")                     # the right man named


# ---- the quests (tools/quests_lochmodan.py): how each scene went, for the Journal (fights: story.py OUTCOMES)
story_on(DIALOGUE, 3102, "kobold_warned")                      # Dark Iron boom-powder, by the big wall of water
story_on(DIALOGUE, 3106, "candle_maker")
story_on(DIALOGUE, 3108, "candle_gift")
story_on(DIALOGUE, 3205, "toll_to_chief")
story_on(DIALOGUE, 3207, "toll_counted")
story_on(DIALOGUE, 3208, "toll_pebbles")
story_on(DIALOGUE, 3271, "toll_drunk")
story_on(DIALOGUE, 3307, "miner_bought")
for _n in (3310, 3311):
    story_on(DIALOGUE, _n, "shaman_exposed")
story_on(DIALOGUE, 3313, "miner_offered")
story_on(DIALOGUE, 3404, "dam_bluffed")
story_on(DIALOGUE, 3406, "dam_fuses")
story_on(DIALOGUE, 3407, "dam_wet")
story_on(DIALOGUE, 3408, "dam_exposed")
for _n in (4106, 4109, 4110):
    story_on(DIALOGUE, _n, "exile_carried")
story_on(DIALOGUE, 4109, "shooter_known")
story_on(DIALOGUE, 4206, "stones_broken")
story_on(DIALOGUE, 4207, "shamans_freed")
story_on(DIALOGUE, 4208, "idol_shown")
story_on(DIALOGUE, 4011, "named_pike")
story_on(DIALOGUE, 4012, "named_widow")
story_on(DIALOGUE, 4013, "named_hamm")
story_on(DIALOGUE, 4014, "suspect_hamm")
story_on(DIALOGUE, 4091, "scene_lost")
