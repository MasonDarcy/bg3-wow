"""Thunder Bluff's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

224 Pala's Hearth             the innkeeper of the central rise, who keeps her fire lit for anyone (talk; free way out)
225 The Stonehoof Forge       a master smith forging spearheads for a war (talk)
227 Hesuwa's Challenge        a huntress who wants a contest (talk)
229 The Pools of Vision       a Forsaken apothecary hiding among the tauren (talk)
230 The Arch Druid's Lift     the druids' leader, who doesn't believe in the war (talk; free way out)
232 The Elder Crone           the Grimtotem matriarch behind the war talk (talk)
234 The Chieftain's Son       Baine, who keeps the war drums (talk)
Treats in tools/treats_thunderbluff.py feed in as "found:<flag>" clues: hearth_carving (224), stonehoof_hammer (225),
white_feather (227), apothecary_recall (229), cenarion_seed (230), grimtotem_ledger (232), kodo_carving (234).
Clearing 232 or 234, either way, takes a piece of the chieftain's lair away (thunderbluff.LAIR).
"""
from dialogue_defs import (END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, ROAR, RUDE, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    224: {"patience": 3, "snap": 22490, "meter": "Welcome"},
    225: {"patience": 2, "snap": 22590, "meter": "Temper"},
    227: {"patience": 3, "snap": 22790, "meter": "Interest"},
    229: {"patience": 2, "snap": 22990, "meter": "Nerves"},
    230: {"patience": 3, "snap": 23090, "meter": "Patience"},
    232: {"patience": 2, "snap": 23290, "meter": "Patience"},
    234: {"patience": 2, "snap": 23490, "meter": "Temper"},
}
START = {
    224: (22401, "Pala's fire burns low in an empty lodge. A kettle sits by it, still warm."),
    225: (22501, "The Stonehoof forge is cold. The half-finished spearheads have been thrown in the quench-tank."),
    227: (22701, "Hesuwa's hunting ground is empty. Her trophies still hang on the rise's poles."),
    229: (22901, "The Pools of Vision are still. Nobody hides in the shadows by the water now."),
    230: (23001, "The Arch Druid's place by the lift is empty. A few leaves skitter across the boards."),
    232: (23201, "The crone's lodge is empty, the fire scattered. The smell of her herbs lingers."),
    234: (23401, "The war drums stand silent and covered. Nobody is beating them now."),
}


def pala_hub():
    return [
        ("Why is everyone on the rise carrying a spear?", "", 0, 22402, 22402, "", ONCE),
        ("We're not here to burn anything. Share your fire with us, and we'll prove it.", "", 0, 22403, 22403, "",
         need("rumour", once=True)),
        ("(Show her the little carved hearthstone you found.)", "", 0, 22404, 22404, "",
         need("found:hearth_carving", once=True)),
        ("(Tell her honestly why you came, and what you hope to stop.)", "Persuasion", 15, 22405, 22406, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her fire.", "", 0, END, END, ""),
    ]


def forge_hub():
    return [
        ("(Look at the order nailed beside his anvil.)", "Investigation", 15, 22502, 22503, "", ONCE),
        ("That's Magatha's seal, not your chieftain's. You're arming her war, not his.", "Persuasion", 16, 22504,
         22505, "", need("seal", once=True)),
        ("(Hand him the old forge hammer you found, with his family's mark on it.)", "", 0, 22506, 22506, "",
         need("found:stonehoof_hammer", once=True)),
        ("(Take up a hammer and draw out a spearhead truer than his.)", "Athletics", 16, 22507, 22505, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his anvil.", "", 0, END, END, ""),
    ]


def hesuwa_hub():
    return [
        ("(Look over the trophies hanging on her poles.)", "Perception", 15, 22702, 22703, "", ONCE),
        ("I've seen your white plainstrider's tracks - down by the Mulgore lift, fresh this morning.", "Survival", 16,
         22704, 22705, "", need("stag", once=True)),
        ("(Hold out the white feather you found.)", "", 0, 22706, 22706, "", need("found:white_feather", once=True)),
        ("A contest, then. To the end of the rise and back - first one to touch the totem wins.", "Athletics", 16,
         22707, 22705, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Decline her contest, and go.", "", 0, END, END, ""),
    ]


def zamah_hub():
    return [
        ("(Read the labels on the flasks around her.)", "Investigation", 15, 22902, 22903, "", ONCE),
        ("That brew is for Cairne's runespear. When the chieftain dies of it, who do you think they'll blame? The one "
         "Forsaken on the mesas.", "Intimidation", 16, 22904, 22905, "", need("poison", once=True)),
        ("(Hand her the sealed letter you found from the Royal Apothecary Society.)", "", 0, 22906, 22906, "",
         need("found:apothecary_recall", once=True)),
        ("The queen wants you home. I'm your escort - pack your things.", "Deception", 15, 22907, 22905, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her in the dark.", "", 0, END, END, ""),
    ]


def hamuul_hub():
    return [
        ("What troubles the Arch Druid?", "", 0, 23002, 23002, "", ONCE),
        ("Then help us end this without a massacre. Stand aside, and keep your druids out of it.", "", 0, 23003, 23003,
         "", need("doubt", once=True)),
        ("(Give him the seed from the Moonglade you found.)", "", 0, 23004, 23004, "",
         need("found:cenarion_seed", once=True)),
        ("You don't believe a word of Magatha's war, do you?", "Insight", 15, 23005, 23006, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his lift.", "", 0, END, END, ""),
    ]


def magatha_hub():
    return [
        ("(Watch her hands while she talks.)", "Perception", 15, 23202, 23203, "", ONCE),
        ("That vial in your sleeve is for Cairne. When he falls, the Grimtotem rule the mesas - isn't that the plan?",
         "Intimidation", 16, 23204, 23205, "", need("vial", once=True)),
        ("(Show her the Grimtotem war-ledger you found, in her own hand.)", "", 0, 23206, 23206, "",
         need("found:grimtotem_ledger", once=True)),
        ("Your war is good business, Elder. We're sellswords - we'd like a share.", "Deception", 16, 23207, 23205, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her lodge.", "", 0, END, END, ""),
    ]


def baine_hub():
    return [
        ("(Watch him while he talks about the war.)", "Insight", 15, 23402, 23403, "", ONCE),
        ("Your father was lied to. Silence the drums for one night, and he'll have time to see it.", "Persuasion", 16,
         23404, 23405, "", need("doubt", once=True)),
        ("(Hand him the little kodo carving you found.)", "", 0, 23406, 23406, "",
         need("found:kodo_carving", once=True)),
        ("(Challenge him to wrestle, tauren fashion: first one off his feet loses.)", "Athletics", 17, 23407, 23405, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him by his drums.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 224 Pala's Hearth
    22401: ("The inn on the central rise: a long lodge of hides and poles, warm and smoky, a kettle singing on the "
            "fire. A tauren woman in an apron looks up from it - and for a moment her hand goes to the big iron ladle. "
            "Then she lets it go. / \"Outsiders. On the rise.\" She sighs. \"Well. The fire doesn't ask who you are. "
            "Innkeeper Pala. Sit, if you mean no harm - and if you do, the ladle's right here.\"", pala_hub(),
            {"speaker": 1}),
    22402: ("\"The Grimtotem have been telling the chieftain that your Alliance is marching on Mulgore - that it means "
            "to burn the plains and take the land. Magatha's been saying it loudest of all.\" She stirs the kettle. "
            "\"Cairne's called the braves to arms. I've lived on this rise sixty years and never seen a spear at my "
            "door before.\" She looks at you sideways. \"You don't look like an army.\"",
            pala_hub(), {"speaker": 1, "sets": "rumour"}),
    22403: ("She considers you a long moment, then ladles out two bowls of something thick and fragrant. You eat by "
            "her fire, and she watches you do it, and somewhere in the eating she decides. \"Armies don't say thank "
            "you,\" she says. \"Go on. I'll not call the Bluffwatchers. And if anyone asks, I fed you because the fire "
            "doesn't ask.\"", [("(Thank her for the meal.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22404: ("She turns the little stone over in her big hands - a carved hearthstone, the kind tauren children make for "
            "their mothers, with a name scratched in the bottom. Her name. \"I made this for my mother,\" she says "
            "quietly. \"It was lost when we came across the Barrens.\" She sets it on the mantel by the kettle, very "
            "carefully. \"Whatever you've come for - go and do it. You've a friend at this fire.\"",
            [("(Leave her with it.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22405: ("You tell her the truth, or as much of it as matters: a war nobody wants, built on a crone's lies, and the "
            "hope of ending it before the plains burn. Pala listens without a word. At the end she nods, slowly. "
            "\"Sixty years,\" she says, \"and I still know an honest face. Go on. I'll keep the fire lit.\"",
            [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22406: ("\"Hm.\" Her hand drifts back to the ladle.", pala_hub(), {"speaker": 1, "patience": -1}),
    22490: ("\"That's enough out of you.\" Pala hefts the ladle, and outside a Bluffwatcher's horn sounds.",
            [("Defend yourself.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": NO}),

    # ------------------------------------------------------------------ 225 The Stonehoof Forge
    22501: ("The Stonehoof forge, roaring. A huge tauren in a leather apron is drawing out spearheads one after another "
            "and dropping them hissing into the tank. He doesn't stop hammering. / \"Outsiders. Good. I've been making "
            "these for a week and I'd like to see one used.\" Clang. \"Karn Stonehoof. Say your piece quickly - the "
            "chieftain wants two hundred more by the new moon.\"", forge_hub(), {"speaker": 1}),
    22502: ("The order is nailed to the post by the anvil: two hundred spearheads, war-weight, for the defence of "
            "Mulgore. It's sealed - but not with the Bloodhoof bull. With a black totem: the Grimtotem mark. Cairne "
            "never signed this. Karn has been hammering too hard to look.", forge_hub(), narr(sets="seal")),
    22503: ("Sparks, noise, and a smith who will not stop hammering.", forge_hub(), narr(patience=-1)),
    22504: ("Karn stops hammering. He walks to the post and reads the seal, slowly, and his great face darkens. "
            "\"Magatha,\" he says, and the word comes out like a stone. He tears the order down and throws it in the "
            "forge. \"The Stonehoofs make weapons for the chieftain. Not for that crone.\" He banks the fire. \"I'm going "
            "to have a word with Cairne. You - go where you like.\"", [("(Let him go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    22505: ("\"Talk, talk.\" Karn lifts the hammer, and it's not pointed at the anvil.", forge_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    22506: ("He takes the old hammer and stops dead. The haft is worn smooth by hands that aren't his; the head bears "
            "the Stonehoof mark, very old. \"My grandfather's,\" he says. \"Lost on the long walk from the Barrens.\" "
            "He weighs it, and something in him goes quiet. \"Grandfather made ploughshares, mostly. Said spears were "
            "for people who'd run out of ideas.\" He sets down his war-hammer. \"Go on. I need to think.\"",
            [("(Leave him with it.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22507: ("You take up a hammer and a blank and go at it - and the spearhead you draw out is straight and true, "
            "and you hold your own with him stroke for stroke. Karn watches with growing respect. \"Hah!\" He claps a "
            "hand on your back that nearly knocks you into the tank. \"Anyone who can draw a point like that isn't my "
            "enemy. Go on, smith-friend.\"", [("(Wipe the soot off.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22590: ("\"Enough.\" Karn pulls a glowing spearhead from the coals with his bare tongs. \"Let's test this batch.\"",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 227 Hesuwa's Challenge
    22701: ("The Hunter Rise. A lean tauren huntress in feathers and hide stands among poles hung with trophies - "
            "skulls, horns, a cloud serpent's wing. She has an arrow nocked before you've said a word. / \"Prey that "
            "walks up to the hunter. I've heard of that, but never seen it.\" A slow smile. \"Hesuwa Thunderhorn. Give "
            "me one reason I shouldn't add you to the poles.\"", hesuwa_hub(), {"speaker": 1}),
    22702: ("Every trophy on the poles has its little tag: the beast, the place, the season. Every pole is full - "
            "except one, in the place of honour, which is bare but for a single tag in faded paint: 'the white "
            "plainstrider'. There are notes pinned under it, years of them: sightings, tracks, near misses. She's been "
            "after one beast her whole life, and never caught it.", hesuwa_hub(), narr(sets="stag")),
    22703: ("Skulls and horns. A very good hunter, and you are standing in front of her bow.", hesuwa_hub(),
            narr(patience=-1)),
    22704: ("The arrow comes off the string - not at you, but back into the quiver. \"Where?\" You tell her, and you "
            "tell it well: the split hoof, the long stride, the way it doubles back. Hesuwa's eyes are shining. \"Then "
            "I've a hunt to finish,\" she says, \"and no time for you at all.\" She's gone down the rise at a run.",
            [("(Wish her good hunting.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22705: ("\"Wrong answer.\" The bowstring creaks back.", hesuwa_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    22706: ("You hold out the feather: long, pure white, a plainstrider's tail-plume, found where no plainstrider "
            "should be. Hesuwa lowers her bow and takes it as if it might break. \"It's real,\" she whispers. \"It's "
            "still out there.\" She ties it into her hair. \"You've given me back my hunt. I won't take your life for "
            "it.\" She steps aside.", [("(Pass.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22707: ("You race - across the rise, round the far totem, back again, Hesuwa's hooves drumming beside you the "
            "whole way - and touch the totem a hair's breadth before she does. She doubles over, laughing and gasping. "
            "\"Fast,\" she says. \"Fast prey. I'll give you that.\" She waves you on. \"Go, before I want a rematch.\"",
            [("(Catch your breath and go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22790: ("\"Enough talk. The hunt begins.\" Hesuwa looses, and somewhere above, a cloud serpent answers her whistle.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 229 The Pools of Vision
    22901: ("The Pools of Vision, under the Spirit Rise: still water, glowing faintly, and shadows. In the shadows, "
            "bent over a little table of flasks, a Forsaken woman in an apothecary's coat. She flinches when she sees "
            "you, and her hand goes to a flask. / \"Don't! Don't come closer. I - I have every right to be here. The "
            "chieftain allows it. Apothecary Zamah. I study the waters. That is all I do.\"", zamah_hub(),
            {"speaker": 1}),
    22902: ("The flasks are labelled in the Apothecaries' neat hand. Most are harmless - water samples, herbs. One is "
            "not: a dark green tincture, and the label says 'to be applied to the blade - for the Elder Crone, to her "
            "order'. Zamah keeps putting herself between you and it.", zamah_hub(), narr(sets="poison")),
    22903: ("Flasks, water, and a frightened Forsaken.", zamah_hub(), narr(patience=-1)),
    22904: ("Zamah goes still. You can see her working it out: a chieftain dead of poison, a tribe looking for who to "
            "blame, and one Forsaken among the tauren. \"She promised me safe passage home,\" she whispers. \"She "
            "promised.\" She takes the green flask and pours it into the pool, where it fizzes and fades. \"I'm leaving "
            "tonight,\" she says. \"Please. Let me go.\"", [("(Let her go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    22905: ("\"Stay back!\" She unstoppers the flask, and the fumes sting your eyes.", zamah_hub(),
            {"speaker": 1, "emote": EXCLAIM, "patience": -1}),
    22906: ("She breaks the seal - the Society's own - and reads, and sags with relief. \"Recalled,\" she says. \"I'm "
            "recalled. I can go home.\" She sweeps her flasks into a bag, the green one too, and then hesitates and "
            "empties that one into the pool. \"I'll not need that where I'm going,\" she says. \"Thank you.\" She's gone "
            "up the path before you can answer.", [("(Watch her go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22907: ("\"Home?\" Her voice cracks. \"The queen wants me home?\" She doesn't question it - she wants it too badly. "
            "She packs in a frantic hurry, pours away the green flask \"so the tauren won't find it\", and follows "
            "your directions to the lift. By the time she realises nobody is waiting there, she'll be well away from "
            "Magatha.", [("(Point the way.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22990: ("\"No - no!\" Zamah hurls the flask, and calls out in Orcish for the Bluffwatchers.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": EXCLAIM}),

    # ------------------------------------------------------------------ 230 The Arch Druid's Lift
    23001: ("At the head of the lift to the lower rise stands an old tauren with great antlers bound in leather and "
            "leaves, leaning on a gnarled staff. He watches you come up with calm, unhurried eyes. / \"I wondered when "
            "you would come.\" His voice is deep and slow. \"Hamuul Runetotem, Arch Druid of the tauren. The winds told "
            "me of strangers. They didn't tell me what you wanted.\"", hamuul_hub(), {"speaker": 1}),
    23002: ("\"Magatha says your kind marches on Mulgore. The winds say nothing of the sort, and neither do the "
            "beasts, and neither does the grass.\" He leans on his staff. \"Cairne is a good chieftain and an old one, "
            "and Magatha has been whispering in his ear for a long time. I have argued. He does not listen. And now "
            "you are here, and that will not help.\"", hamuul_hub(), {"speaker": 1, "sets": "doubt"}),
    23003: ("He thinks about it for a long time, as druids do. \"Very well,\" he says at last. \"The druids will stay in "
            "the grove tonight. Whatever happens on the high rise, we will not be part of it.\" He looks at you hard. "
            "\"Do not make me regret it.\" He steps onto the lift and is carried down, out of sight.",
            [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23004: ("He takes the seed in his palm: a moonglade acorn, silver-skinned, still faintly warm with the Moonglade's "
            "magic. \"Where did you -\" He stops and smiles. \"Never mind. The Cenarion Circle's gifts travel strangely.\" "
            "He tucks it away. \"Go with the Earth Mother's blessing, strangers. The druids will not stand against "
            "you.\"", [("(Thank him.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23005: ("A pause. Then the Arch Druid laughs - a low, rumbling laugh like distant thunder. \"No,\" he admits. \"I "
            "don't. And I find I don't care to bleed for it either.\" He waves you on with his staff. \"Go. Do what you "
            "came to do. I will tend the grove.\"", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23006: ("\"Hm.\" The old druid's eyes narrow. The leaves in his antlers rustle without a wind.", hamuul_hub(),
            {"speaker": 1, "patience": -1}),
    23090: ("\"Then you leave me no choice.\" Hamuul lifts his staff, and the moonlight comes with it.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 232 The Elder Crone
    23201: ("A lodge on the Elder Rise, dark and close, hung with bundles of drying herbs and strange charms. An "
            "ancient tauren woman sits by a low fire, wrapped in Grimtotem black. She smiles at you, and it is not "
            "a nice smile. / \"The Alliance, come to the mesas, just as I told him.\" She cackles. \"Magatha "
            "Grimtotem, Elder Crone. Sit, sit. I've been so wanting to meet the war I made up.\"", magatha_hub(),
            {"speaker": 1}),
    23202: ("While she talks, her hands are busy - stirring the fire, adjusting her charms, and once, quickly, "
            "tucking a small green vial deeper into her sleeve when she thinks your eyes are on her face. The same "
            "green as the Apothecaries' brews. Whatever's in it, she doesn't want it seen.", magatha_hub(),
            narr(sets="vial")),
    23203: ("An old woman, a fire, and a smile you don't like.", magatha_hub(), narr(patience=-1)),
    23204: ("The smile freezes. For a moment the old crone looks every one of her years, and frightened. Then she "
            "spits into the fire. \"Prove it,\" she hisses. \"Go on - go tell Cairne a story about an old woman and a "
            "little bottle, and see who he believes.\" But she's already gathering her charms. By the time you reach "
            "the door, she's gone out the back, and the Grimtotem with her, off the mesas and down into the dark.",
            [("(Let her run.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23205: ("\"Foolish.\" Magatha rises, and the charms on her walls begin to rattle.", magatha_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    23206: ("She reads the first page of the ledger and knows her own hand: letters to every Grimtotem warband from "
            "Stonetalon to Feralas, with a date. The night Cairne falls. Magatha stares at it, and then at you. "
            "\"Who else has seen this?\" You don't answer. She gathers her things in silence and goes out the back, "
            "and a moment later you hear her shrilling orders to her clan to leave the mesas. Tonight.",
            [("(Keep the ledger.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23207: ("\"Sellswords!\" She claps her bony hands, delighted. \"Of course - of course. Even the Alliance has its "
            "hungry ones.\" She tells you a great deal more than she should: a war, a fall, a new chieftain in "
            "Grimtotem black. Then she sends you off to wait for her signal - far from the Elder Rise - and goes to "
            "raise your pay from the Grimtotem chests. She won't find you when she comes back.",
            [("(Nod, and leave.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23290: ("\"Enough.\" Magatha casts a handful of something on the fire, and the lodge fills with poisoned smoke.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 234 The Chieftain's Son
    23401: ("Below the chieftain's lodge, a great war drum stands on the rise, taller than a tauren. A young bull in "
            "fine armour stands beside it, drumsticks in his belt, staring out over the plains. He turns as you come. "
            "/ \"So it's true. The Alliance is here.\" His voice is steady, but his hand is tight on his mace. \"Baine "
            "Bloodhoof. My father's drums are mine to keep. Tell me why I shouldn't sound them.\"", baine_hub(),
            {"speaker": 1}),
    23402: ("He talks about the war the way someone talks about a duty they've been handed and don't want. Every time "
            "he mentions Magatha his jaw tightens. He doesn't believe in this. He's been told to, by the father he "
            "loves, and he's trying very hard.", baine_hub(), narr(sets="doubt")),
    23403: ("A young chieftain-to-be, a drum, and a mace he hasn't let go of.", baine_hub(), narr(patience=-1)),
    23404: ("Baine is quiet for a long time, looking out at the plains. \"I've thought it,\" he says at last. \"I've "
            "thought it every night since she started whispering. I didn't dare say it.\" He takes the drumsticks from "
            "his belt and lays them on the drum, and covers it with a hide. \"One night. I'll give him one night without "
            "the drums. If you're lying to me -\" He doesn't finish. He walks down the rise toward the Elder lodge.",
            [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23405: ("\"I've heard enough.\" Baine reaches for the drumsticks.", baine_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    23406: ("He takes the little carving - a kodo calf, whittled by a child's knife, the legs uneven. \"I made this,\" "
            "he says, astonished. \"For my father. When I was small. He used to keep it by his bed.\" He turns it over "
            "in his big hands. \"If he left it behind, then -\" He stops, and decides something. He covers the drum. "
            "\"There will be no drums tonight. Go.\"", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23407: ("You lock arms and heave - and he's strong, a young bull, but you get a heel behind his hoof and he goes "
            "down with a crash that shakes the drum. He lies there a moment, then laughs. \"My father wrestled like "
            "that,\" he says, getting up. \"Fair, and hard.\" He covers the drum. \"I'll not sound them for someone who "
            "fights fair. Go on.\"", [("(Help him up.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23490: ("\"Then hear them.\" Baine strikes the drum once, deep and huge, and draws his mace.",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 22401, wager("A cup by your fire, Pala. Drink me under the table and I'll go - but if I'm the one standing, we talk.", "drink", 1500, 22471, 22472))
DIALOGUE.update({
    22471: ('Pala sets down her cup, wipes her mouth, and laughs - a deep, warm sound. "An outsider who can hold their drink. The fire likes you." She fills your cup herself. "Sit. Stay. No harm here tonight."', [
        ("(Sit by her fire.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),
    22472: ('You come round on a pile of hides. Pala is standing over you with the ladle. "The fire doesn\'t ask who you are. But I do. And you can\'t hold your drink."', [
        pay('(Pay for the drink, and then some.)', 1500, SOUR),
        wager('Again. Double or nothing.', "drink", 2500, 22471, 22473, ONCE),
        ('(Grab for the ladle.)', "", 0, FIGHT, FIGHT, ""),
        ('(Leave her fire.)', "", 0, END, END, ""),
    ], {"emote": NO}),
    22473: ('"Twice on my floor." The ladle doesn\'t waver. "Pay what you owe and go, outsider."', [
        pay('(Pay what you owe.)', 1500, SOUR),
        ('(Grab for the ladle.)', "", 0, FIGHT, FIGHT, ""),
        ('(Leave her fire.)', "", 0, END, END, ""),
    ], {"emote": NO}),
})


# ---- the story: the Drums of War (tools/story.py, thread "drums")
from dialogue_defs import story_on as _story  # noqa: E402
_story(DIALOGUE, 23404, "drums_silenced,rep:horde+1,lean+1")
_story(DIALOGUE, 23406, "drums_silenced,baine_father,rep:horde+1")
_story(DIALOGUE, 23407, "baine_respect,rep:horde+1")
_story(DIALOGUE, 23204, "magatha_fled")
_story(DIALOGUE, 23206, "magatha_exposed,rep:horde+1")
_story(DIALOGUE, 23207, "magatha_plan_known,lean-1")
DIALOGUE.update({
    23408: ("The war drum stands on the rise, but Baine isn't beside it. He's sitting on the steps of his father's lodge "
            "with a ledger open across his knees - Magatha's, in her crabbed hand. He looks up, and his eyes are red. / "
            "\"Every warband from Stonetalon to Feralas. Waiting for the night my father falls.\" He closes the book. "
            "\"He's read it. Magatha is gone from the Elder Rise.\"", [
        ("And the drums?", "", 0, 23409, 23409, ""),
    ]),
    23409: ("Baine takes the drumsticks from his belt, looks at them, and lays them on the step beside him. \"Let them "
            "rest,\" he says. \"Whatever war we fight, it won't be the one she wanted.\"", [
        ("Go to your father.", "", 0, PEACE, PEACE, ""),
    ], {"story": "drums_silenced,rep:horde+1"}),
    23208: ("The lodge on the Elder Rise is colder than it was, the fire low. Magatha doesn't smile this time. / \"The "
            "drums are silent,\" she says. \"Baine laid down the sticks, and Cairne listens to him now instead of to me. "
            "That was you.\" Her bony fingers drum on her knee. \"I should have you poisoned. I may yet.\"",
            list(DIALOGUE[23201][1]), {"emote": RUDE}),
})


# ======================================================================================================================
# Crime and justice.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 23101 not in DIALOGUE
SETTINGS.update({231: {"patience": 3, "snap": 23190, "meter": "Their Suspicion"}})
START.update({231: (23101, "The spot behind the well is empty. Someone has scrubbed the stones.")})


def plot_hub():
    return [
        ("Long way from Camp Mojache, aren't you?", "", 0, 23102, 23102, "", ONCE),
        ("(Lift the little stoppered gourd off the shaman's belt.)", "Sleight of Hand", 13, 23103, 23104, "", ONCE),
        ("(Look at the stains on the shaman's fingers.)", "Nature", 12, 23105, 23104, "", ONCE),
        ("(Watch the brutes while the shaman talks.)", "Insight", 12, 23106, 23104, "", ONCE),
        ("(To the younger brute:) Cairne fed your family through the bad winter. Did Magatha?", "Persuasion", 13, 23107,
         23104, "", need("doubter", once=True)),
        ("I know what's in the gourd. The Bluffwatch will know by sundown.", "Intimidation", 14, 23108, 23104, "",
         need("poison", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    23101: ("Behind the well on the high rise, three Grimtotem keep their voices low - a shaman with a stoppered gourd on "
            "his belt, and two big clansmen watching the path. They stop talking when you come round the corner. \"The "
            "well is for the Bloodhoof's people,\" the shaman says, too pleasantly. \"Fetch your water elsewhere.\"",
            plot_hub(), {"emote": TALK}),
    23102: ('"Magatha wished us to admire the High Chieftain\'s city." He smiles. "We admire it. We are admiring it now. '
            'You are in the way of our admiring."', plot_hub(), {"emote": RUDE}),
    23103: ("Your hand is in and out before he finishes his sentence. The gourd is warm, and sloshes, and when you thumb "
            "the stopper the smell hits the back of your throat: bitter, green, wrong. Nobody puts that in a well by "
            "accident.", plot_hub(), {"speaker": 0, "sets": "poison,gourd"}),
    23104: ('"Something on your mind, outsider?" The brutes step closer.', plot_hub(), {"patience": -1}),
    23105: ("His fingertips are stained a dull yellow-green, the way a gatherer's are after a day with deathcap mushrooms "
            "and nightshade root - boiled down together, that's a poison that sickens slowly, a little more every day, "
            "like an old bull failing. Like the High Chieftain failing, everyone would say.", plot_hub(),
            {"speaker": 0, "sets": "poison"}),
    23106: ("The older brute watches the path like a soldier. The younger one keeps looking down at the well, then at the "
            "lodges below, and his jaw is tight. He doesn't like this. He doesn't like it at all.", plot_hub(),
            {"speaker": 0, "sets": "doubter"}),
    23107: ("The young brute's head comes up. \"...He did.\" He looks at the shaman, at the gourd. \"You said it was a "
            "blessing for the water.\" The shaman starts to answer and the brute knocks the gourd out of his hand into the "
            "dirt. \"I will tell the Bluffwatch myself.\" The other two are gone before he's finished saying it.",
            [("(Go with him.)", "", 0, PEACE, PEACE, "")], {"speaker": 3, "leaves": "0"}),
    23108: ("The shaman's smile slides off. He looks at you, at the path down to the Bluffwatch post, and decides that "
            "Magatha can be disappointed. All three of them walk, quickly, toward the lift - and the gourd stays behind on "
            "the well's rim, where you can take it to the Bluffwatch.", [("(Take it.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    23190: ('"Enough." The shaman nods to his clansmen. "The outsider fell down the well. Tragic."',
            [("(Fight.)", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
})
story_on(DIALOGUE, 23107, "lean+1,rep:horde+1")                  # a clansman turns
story_on(DIALOGUE, 23108, "rep:horde+1")                         # the gourd to the Bluffwatch


# ---- the quests (tools/quests_thunderbluff.py): how each scene ended, for the Journal
story_on(DIALOGUE, 22403, "pala_fed")
story_on(DIALOGUE, 22404, "pala_hearth")
story_on(DIALOGUE, 22405, "pala_trusts")
story_on(DIALOGUE, 22471, "pala_drink")
story_on(DIALOGUE, 22504, "karn_to_cairne")
story_on(DIALOGUE, 22506, "karn_grandfather")
story_on(DIALOGUE, 22507, "karn_smithfriend")
story_on(DIALOGUE, 22704, "hesuwa_hunts")
story_on(DIALOGUE, 22706, "hesuwa_feather")
story_on(DIALOGUE, 22707, "hesuwa_raced")
story_on(DIALOGUE, 22904, "zamah_fled")
story_on(DIALOGUE, 22906, "zamah_recalled")
story_on(DIALOGUE, 22907, "zamah_fooled")
for _n in (23003, 23004, 23005):
    story_on(DIALOGUE, _n, "druids_stand_aside")
story_on(DIALOGUE, 23107, "plot_turned")
story_on(DIALOGUE, 23108, "plot_gourd")
