"""Loch Modan's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

 31 Candlelight           tunnel rat kobolds round a candle stub (talk)
 32 The Mo'grosh Toll     two ogres collecting "Chok'sul's toll" on the road (talk)
 34 Powder by the Dam     Dark Iron saboteurs packing charges near the dam (talk)
Treats in tools/treats_lochmodan.py feed in as "found:<flag>" clues: candle, ogre_toll, dam_orders.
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
