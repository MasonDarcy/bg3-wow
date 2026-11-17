"""The Searing Gorge's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

132 Slave Master Blackheart   a Dark Iron overseer driving slaves on the Cauldron's rim, behind on his quota (talk)
134 The Twilight Highlord     a Twilight's Hammer prophet preaching the end of the world on Firewatch Ridge (talk)
136 The Geologists' Camp      Dark Iron geologists who've struck something under their camp they don't understand (talk)
138 Obsidion                  an obsidian golem still guarding the archaeologists who built it, long dead (talk; free)
140 The Lone Idolater         a frightened convert of the Twilight's Hammer, out of his depth (talk; free way out)
142 The Steamsmith's Forge    a golem-wright testing a new war golem, and fishing for an audience (talk)
144 Smoldar                   a fire elemental chained by the Dark Irons, offering a bargain for its freedom (talk)
Treats in tools/treats_searinggorge.py feed in as "found:<flag>" clues: quota_ledger (132), doomsday_tract (134),
thorium_vein (136), keeper_rune (138), letter_home (140), golem_schematic (142), chain_glyph (144).
 133 Dark Iron Slavers     three lives for sale out of twelve (talk)
 137 Heavy War Golems      a war golem that has started to notice things (talk)
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    132: {"patience": 2, "snap": 13290},
    134: {"patience": 3, "snap": 13490},
    136: {"patience": 3, "snap": 13690},
    138: {"patience": 3, "snap": 13890, "meter": "Alarm"},
    140: {"patience": 3, "snap": 14090, "meter": "Panic"},
    142: {"patience": 3, "snap": 14290},
    144: {"patience": 2, "snap": 14490, "meter": "Heat"},
}
START = {
    132: (13201, "The rim of the Cauldron is quiet. The slaves' chains lie in a heap where Blackheart left them."),
    134: (13401, "The pulpit-stone on Firewatch Ridge is bare. The wind has scattered the last of the tracts."),
    136: (13601, "The geologists' camp is struck. Their survey stakes still stand in neat lines across the rock."),
    138: (13801, "The obsidian golem stands where it stood before, very still, keeping its watch."),
    140: (14001, "The idolater's little shrine is kicked over. He won't be back."),
    142: (14201, "The forge is cold. The steamsmith has gone - and taken his golem, and his ego, with him."),
    144: (14401, "The chain-stakes stand empty, glowing faintly. Whatever they held is gone."),
}


# ------------------------------------------------------------------ 132 Slave Master Blackheart
def rim_hub():
    return [
        ("(Watch the work-gang.)", "Insight", 12, 13202, 13203, "", ONCE),
        ("Your quota's short. Thaurissan will want to know why. Unless the slaves walk, and you 'lost' them.",
         "Intimidation", 15, 13204, 13205, "", need("quota", once=True)),
        ("(Show him his own quota ledger - with the numbers he's been faking.)", "", 0, 13206, 13206, "",
         need("found:quota_ledger", once=True)),
        ("I'm the Emperor's inspector. Your papers, overseer.", "Deception", 16, 13207, 13205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk away along the rim.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 134 The Twilight Highlord
def ridge_hub():
    return [
        ("What is it you're preaching?", "", 0, 13402, 13402, "", ONCE),
        ("Your prophecy has a date on it. That date was last week.", "Religion", 15, 13403, 13404, "",
         need("prophecy", once=True)),
        ("(Read aloud from the Twilight tract you found - the page that contradicts him.)", "", 0, 13405, 13405, "",
         need("found:doomsday_tract", once=True)),
        ("(Out-preach him: announce a louder, better doom.)", "Performance", 15, 13406, 13404, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave before the sermon starts again.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 136 The Geologists' Camp
def camp_hub():
    return [
        ("What have you found?", "", 0, 13602, 13602, "", ONCE),
        ("That's not thorium, that's a gas pocket. Strike it again and the camp goes up.", "Nature", 14, 13603, 13604,
         "", need("strike", once=True)),
        ("(Hand them the vein-map you found: the real thorium, somewhere else.)", "", 0, 13605, 13605, "",
         need("found:thorium_vein", once=True)),
        ("(Help them read the strata.)", "Investigation", 15, 13606, 13604, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their rocks.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 138 Obsidion
def golem_hub():
    return [
        ("(Look at the inscription on its plinth.)", "", 0, 13802, 13802, "", ONCE),
        ("Your makers are gone. Your watch is over.", "", 0, 13803, 13803, "", need("keepers", once=True)),
        ("(Set the keeper's rune you found against its chest.)", "", 0, 13804, 13804, "", need("found:keeper_rune", once=True)),
        ("(Walk past it like you belong here.)", "Stealth", 15, 13805, 13806, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away from the golem.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 140 The Lone Idolater
def idol_hub():
    return [
        ("Are you all right?", "", 0, 14002, 14002, "", ONCE),
        ("Go home. Nobody here will stop you.", "", 0, 14003, 14003, "", need("homesick", once=True)),
        ("(Give him the letter from home you found.)", "", 0, 14004, 14004, "", need("found:letter_home", once=True)),
        ("The cult will sacrifice you first. They always pick the new ones.", "Intimidation", 13, 14005, 14006, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his prayers.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 142 The Steamsmith's Forge
def forge_hub():
    return [
        ("That's a magnificent golem.", "", 0, 14202, 14202, "", ONCE),
        ("Very impressive. I'll tell the Emperor myself - you should go and present it.", "Persuasion", 14, 14203, 14204,
         "", need("vain", once=True)),
        ("(Show him the golem schematic you found - signed by his rival.)", "", 0, 14205, 14205, "",
         need("found:golem_schematic", once=True)),
        ("(Point out the cracked pressure valve before he fires it up.)", "Investigation", 15, 14206, 14204, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his forge.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 144 Smoldar
def chain_hub():
    return [
        ("Why are you chained?", "", 0, 14402, 14402, "", ONCE),
        ("(Break the weakest chain-stake with your weapon.)", "Athletics", 15, 14403, 14404, "", need("chains", once=True)),
        ("(Trace the chain-glyph you found backwards across the stakes.)", "", 0, 14405, 14405, "",
         need("found:chain_glyph", once=True)),
        ("Swear you'll leave this world alone, and I'll free you.", "Arcana", 14, 14406, 14404, "", need("chains", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave it in its chains.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 132 Slave Master Blackheart
    13201: ("On the Cauldron's rim a line of chained slaves hauls ore carts up a ramp, under the eye of a Dark Iron in "
            "black plate with a barbed whip coiled at his belt. Two guards flank him. He looks you over the way a "
            "butcher looks at a pig. / \"You've no chain on. Easily fixed. I'm short six pairs of hands this week.\"",
            rim_hub(), {"speaker": 1}),
    13202: ("The slaves are worn to the bone and moving slowly - too slowly. The carts come up half full. Blackheart's "
            "eyes keep going to a tally-board by the ramp, and every time they do, his jaw tightens. He's behind his "
            "quota, badly, and somebody above him is going to notice.", rim_hub(), narr(sets="quota")),
    13203: ("Chains, carts, a whip. You don't learn more before Blackheart notices you staring.", rim_hub(),
            narr(patience=-1)),
    13204: ("Blackheart goes very still. He knows exactly what Thaurissan does to overseers who miss quota. He looks at "
            "the slaves, and the tally-board, and you, and does the sums. \"...Bad air in the pit,\" he says at last, "
            "flatly. \"Six slaves lost. Very sad.\" He unlocks the chain himself and turns his back, and the slaves run "
            "for Thorium Point before he can change his mind. A moment later, so does he - the other way.",
            [("Very sad.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    13205: ("The whip uncoils. \"Wrong answer.\"", rim_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    13206: ("He reads the first page and goes grey under the soot. The ledger is his - every faked tally, every slave "
            "reported delivered and never sent, every bar of iron that went into his own pocket. One copy of this in "
            "the right hands at the Shadowforge and he's in the forge himself. \"What do you want?\" he says hoarsely. "
            "You tell him. The chains come off. He takes the ledger in exchange and leaves, at speed.",
            [("Pleasure doing business.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    13207: ("For one long moment you think it's worked. Then he laughs. \"The Emperor's inspectors don't walk.\" He "
            "stops laughing. \"But I'll admit, that was nerve.\" He looks at you with something like respect - and "
            "signals his guards to step back. \"Go on. Get out of my sight before I change my mind.\"",
            [("(Go, quickly.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    13290: ("\"Enough talk.\" Blackheart's whip cracks. \"Chain this one with the rest.\"",
            [("Come and try.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 134 The Twilight Highlord
    13401: ("On a pulpit of black rock above Firewatch Ridge, a robed figure with burning eyes preaches to two cultists "
            "and the empty air. \"The world is a cracked egg, and the Old Gods are hatching! Flame and stone shall "
            "unmake it!\" He sees you and spreads his arms. / \"A pilgrim! Have you come to hear the truth, child? The "
            "end is coming. I know the day.\"", ridge_hub(), {"speaker": 1, "emote": EXCLAIM}),
    13402: ("\"The Hour of Twilight!\" He thrusts a tract at you: a crude woodcut of the world on fire, and a date in "
            "red - the day the sky splits and the deep things rise. You look at the date. You count. It was last week. "
            "Neither of his followers seems to have noticed. Yet.", ridge_hub(), narr(sets="prophecy", speaker=1)),
    13403: ("You point at the date. Then at the sky, which is unsplit. Then at the ground, from which nothing has risen. "
            "The two cultists look at the date too. One of them, slowly, starts counting on his fingers. The highlord "
            "begins to explain about recalculations, and celestial error, and the day the world ends being more of an "
            "idea - but his congregation is already drifting off down the ridge, and after a while he gives up and "
            "follows them, still explaining.",
            [("Next week, maybe.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    13404: ("His burning eyes narrow. \"A doubter. The Hour has a place for doubters, child. It is very hot.\"",
            ridge_hub(), {"speaker": 1, "emote": POINT, "patience": -1}),
    13405: ("You read it aloud: the Twilight's own scripture, in their own hand, naming a different day entirely - and "
            "calling anyone who preaches otherwise a heretic, fit for the fire. The cultists turn and look at their "
            "highlord. He looks at the tract. \"That is a FORGERY -\" he begins, and his followers, being Twilight's "
            "Hammer, take the scripture's side. He runs. They chase him. You have the ridge to yourself.",
            [("(Fold the tract away.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    13406: ("You climb on a rock and announce, at the top of your lungs, a doom so much worse than his - with dragons, "
            "and worms, and tax collectors - that the two cultists turn to listen to you instead. The highlord tries to "
            "out-shout you and can't. When you finish, his followers are looking at you with shining eyes. He drags "
            "them away by their collars before they can convert.",
            [("Repent!", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": RUDE}),
    13490: ("\"Then you shall be the first to burn!\" The highlord's hands fill with violet flame.",
            [("Not today.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 136 The Geologists' Camp
    13601: ("Three Dark Irons crouch round a hole in the rock, two geologists with hammers and a watchman leaning on a "
            "halberd. One of the geologists is tapping at a seam of glittering stone with enormous care. He waves you "
            "back without looking up. / \"Stay back! Thorium! Biggest seam since the Cataclysm - since before it! "
            "Don't you DARE breathe on it.\"", camp_hub(), {"speaker": 1}),
    13602: ("\"Thorium,\" he breathes, and strikes the seam again: a little puff of yellowish air hisses out, and the "
            "watchman wrinkles his nose. The stone glitters, all right - but it's the wrong glitter, and that smell is "
            "rotten eggs. They have struck a gas pocket, and they're hitting it with a steel hammer, next to a "
            "camp-fire.", camp_hub(), narr(sets="strike", speaker=1)),
    13603: ("You explain, slowly, about gas, and steel, and sparks. The geologist stops with the hammer in the air. He "
            "looks at the fire. The watchman looks at the fire. Then all three of them are running, and you're running "
            "too - and behind you, a moment later, the seam goes off with a WHUMP and a sheet of yellow flame, and when "
            "the smoke clears the camp is gone. The geologists are sitting on a rock some way off, singed and very "
            "grateful. They don't argue when you suggest they go home.",
            [("Mind the eyebrows.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    13604: ("The watchman straightens up and hefts his halberd. \"He said stay back.\"",
            camp_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    13605: ("The geologist snatches the map. It's a Thorium Brotherhood vein-survey, years old - and the seam it marks "
            "is a real one, rich and deep, in the far end of the Gorge. He forgets the hole he's been tapping at. He "
            "forgets you. \"PACK UP! We're moving!\" They're gone in minutes. Somebody should probably warn the "
            "Brotherhood.",
            [("Happy digging.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    13606: ("You get down beside him and read the layers together, and he is so delighted to have someone who "
            "understands strata that he forgets you're the enemy. By the time you've worked out together that the real "
            "seam runs a mile north, you're old friends. He gives you a lump of the ore, as a keepsake, and moves the "
            "whole camp.",
            [("Good luck.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    13690: ("\"Spy!\" shrieks the geologist. \"Brotherhood spy! Get it!\"",
            [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 138 Obsidion
    13801: ("A golem of polished black glass stands at the end of a ruined dig, among broken tents and rusted tools. It "
            "is beautiful, and enormous, and its eyes are two coals. When you take a step closer its head turns, with a "
            "sound like a bell. / \"HALT. THE DIG IS UNDER GUARD. STATE YOUR BUSINESS WITH THE EXPEDITION.\"",
            golem_hub(), {"speaker": 1}),
    13802: ("The plinth is carved in the Explorers' League's hand: OBSIDION, KEEPER OF THE DIG, MADE BY THE HANDS OF THE "
            "EXPEDITION, TO GUARD THEM UNTIL THEY RETURN. Under the broken tents, you can see, the expedition did "
            "return - and never left again. The golem has guarded their bones for years.", golem_hub(),
            narr(sets="keepers")),
    13803: ("The coals of its eyes dim a little. For a long while it says nothing. Then it turns its great head to the "
            "broken tents, and back to you. \"THE EXPEDITION... DOES NOT RETURN.\" It isn't a question. It lowers "
            "itself onto one knee among the bones, very slowly, like a dog lying down beside its master, and goes still. "
            "Its eyes stay lit, just. It lets you pass.",
            [("(Leave it with them.)", "", 0, PEACE, PEACE, "")], N),
    13804: ("The rune flares when it touches the glass, and the golem's eyes flare with it - a keeper's mark, the "
            "expedition's own. \"AUTHORITY RECOGNISED,\" it says, and something in the voice sounds almost relieved. "
            "\"KEEPER... RELIEVED OF WATCH.\" It turns and walks, slowly, out of the dig and away up the Gorge, and does "
            "not look back.",
            [("Rest well.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    13805: ("You walk past it as if you've every right to. The golem's head follows you all the way, but it decides - "
            "after a long, grinding pause - that someone walking that confidently must be with the expedition.",
            [("(Keep walking.)", "", 0, PEACE, PEACE, "")], N),
    13806: ("\"HALT,\" says the golem again, and this time the ground shakes when it steps forward.",
            golem_hub(), {"speaker": 1, "emote": EXCLAIM, "patience": -1}),
    13890: ("\"INTRUDER AT THE DIG.\" The golem's fists come up, glittering.",
            [("Easy, easy -!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 140 The Lone Idolater
    14001: ("A young human in a Twilight robe much too big for him kneels before a lumpy clay idol on a rock, muttering a "
            "prayer he clearly hasn't learned yet. He jumps up when he sees you and brandishes a knife, with both hands, "
            "shaking. / \"Stay back! I - I serve the Hour! I'm very dangerous! Please stay back.\"",
            idol_hub(), {"speaker": 1, "emote": SHY}),
    14002: ("\"I'm FINE,\" he says, and then his face crumples. \"They said there'd be power. They said I'd be someone. I "
            "was a farmhand in Redridge. Now I'm out here on my own, guarding a rock, and the others laugh at me, and "
            "I miss my mum.\" He wipes his nose on the enormous sleeve.", idol_hub(), narr(sets="homesick", speaker=1)),
    14003: ("He stares at you as if nobody has ever suggested it. \"...Can I?\" He looks at the idol, and back the way "
            "you came, and then he pulls off the robe, drops it on the rock and runs - in his shirt and breeches, as "
            "fast as he can, east, toward home.",
            [("Go on.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    14004: ("He reads it twice. It's from Redridge, in a careful, unpractised hand: the harvest is in, the dog had "
            "puppies, they've kept his room, come home. He sits down on the rock with the letter on his knees and cries, "
            "and you let him. Then he gets up, kicks the idol off the rock, and goes.",
            [("Safe road home.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    14005: ("He goes white. He has seen the way the highlord looks at him. \"...You think so?\" You do. The knife drops. "
            "So does the robe. He is gone down the ridge before it hits the ground.",
            [("(Watch him run.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    14006: ("\"You're LYING!\" he squeaks, and the knife shakes harder. \"Go away!\"",
            idol_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    14090: ("He panics. The knife comes at you in a wild overhand, and he's screaming a prayer that ends in fire.",
            [("Hey -!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 142 The Steamsmith's Forge
    14201: ("A Dark Iron in a leather apron stands beside a war golem twice his height, adjusting something in its "
            "chest with a long spanner while its furnace-heart roars. An apprentice works the bellows. He sees you, "
            "and instead of reaching for a weapon, he puffs himself up. / \"Ah! A witness! Behold - the Mark Nine! "
            "Faster, stronger, hotter than anything Blackrock has ever seen! Go on. Admire it.\"",
            forge_hub(), {"speaker": 1, "emote": POINT}),
    14202: ("He beams. \"Isn't it? My finest work. My MASTERWORK. They laughed at the Mark Eight. Nobody will laugh at "
            "THIS.\" He talks for some time about pressure ratios. It's clear that what he wants more than anything in "
            "the world is for someone important to see it.", forge_hub(), narr(sets="vain", speaker=1)),
    14203: ("\"Myself? To the Emperor?\" He goes pink with pride. \"Well - yes. Yes, why not! Why should I waste it out "
            "here?\" He and his apprentice and the golem set off at once for the Shadowforge, the steamsmith rehearsing "
            "his speech out loud. You hope, for his sake, the Emperor is in a good mood.",
            [("Knock them dead.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    14204: ("His face darkens. \"A critic.\" He turns to the golem. \"Mark Nine - test target.\"",
            forge_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    14205: ("He reads the schematic and his face goes from red to purple. It's his golem - every rivet of it - drawn a "
            "year ago, and signed by another steamsmith. His Mark Nine is a copy, and somewhere a rival has been "
            "building the original. \"THAT THIEVING -\" He grabs his spanner and storms off to have it out with "
            "him, the apprentice and the golem trailing behind.",
            [("Give him my regards.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    14206: ("You point at the valve. He laughs - and then looks, and stops laughing. A crack runs right through it. If "
            "he'd fired the furnace up to full, the Mark Nine would have gone off like a bomb, taking the forge, the "
            "apprentice and himself with it. He looks at you as if you've just saved his life, which you have. "
            "\"...I owe you,\" he says, and means it, and lets you go.",
            [("Mind the pressure.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": BOW}),
    14290: ("\"Mark Nine!\" The steamsmith throws a lever. \"Live-fire trial!\"",
            [("Oh, wonderful.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 144 Smoldar
    14401: ("Between four iron stakes, sunk deep and glowing with runes, a figure of living flame strains against chains "
            "of dark metal. A lesser elemental flickers at its side. When it sees you its fire leaps up, white-hot. Its "
            "voice crackles like a forest burning. / \"A free thing! A thing with HANDS! Break these chains, and you "
            "will have the gratitude of fire.\"", chain_hub(), {"speaker": 1}),
    14402: ("\"The Dark Irons bound me,\" it hisses, \"to heat their forges. Every day they come and bleed me into their "
            "furnaces.\" You look at the stakes: four of them, glyphs carved in a circle, and one stake leaning, its "
            "base cracked by years of heat. Strong as the binding is, it's only as strong as that stake.",
            chain_hub(), narr(sets="chains", speaker=1)),
    14403: ("You strike the cracked stake with everything you've got. It splits. The chain on that side falls slack - "
            "and then all four burst at once, their runes going dark. Smoldar rises, huge and blinding, and for an awful "
            "moment you think it's going to burn you where you stand. Then it bows, in a rush of heat, and is gone, up "
            "into the smoke over the Gorge.",
            [("...You're welcome.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    14404: ("The chains flare and the elemental screams with them. \"FOOL. You make it TIGHTER.\"",
            chain_hub(), {"speaker": 1, "emote": ROAR, "patience": -1}),
    14405: ("You trace the glyph backwards across the stakes, one after another, and each one goes dark as you finish "
            "it. With the fourth, the chains simply fall. Smoldar looks down at them, and then at you, for a long, "
            "crackling moment. \"You unmade it. Clean.\" It sounds impressed. \"Fire remembers.\" Then it's gone in a "
            "column of sparks.",
            [("(Shield your eyes.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    14406: ("It hesitates. Fire doesn't promise easily. But the chains bite, and at last it speaks the words - an oath "
            "in the tongue of flame that makes the air shimmer. You speak the counter-word to the binding, and the "
            "chains fall. Smoldar keeps its oath: it rises into the sky and goes, burning, toward the mountain, and the "
            "Gorge feels cooler for its going.",
            [("Remember your oath.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    14490: ("\"Then BURN with them!\" The chains glow white and the fire lunges as far as they'll let it.",
            [("Here it comes!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 13601, wager('(To the watchman.) You look bored. One hand of twenty-one? If I win, the three of you pack up and go.', "cards", 1000, 13671, 13672))
DIALOGUE.update({
    13671: ('The watchman throws down his cards. "Bah. I\'m not paid enough to guard rocks." He boots the nearest geologist. "Pack it up. We\'re done here."', [
        ("(Watch them go.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    13672: ('The watchman sweeps up your silver, grinning. "That\'s what the view costs. The view\'s over." He lowers the halberd.', [
        pay('(Pay him to look the other way.)', 1000, SOUR),
        wager('Double or nothing.', "cards", 2000, 13671, 13673, ONCE),
        ("Then let's see that halberd work.", "", 0, FIGHT, FIGHT, ""),
        ('(Leave them to their rocks.)', "", 0, END, END, ""),
    ], {"emote": RUDE}),
    13673: ('"Twice! You should stick to digging." He sets his feet. "Pay up, or the hole gets a new tenant."', [
        pay('(Pay him to look the other way.)', 1000, SOUR),
        ('Try it.', "", 0, FIGHT, FIGHT, ""),
        ('(Leave them to their rocks.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Deep Doors, the Twilight's Hammer, the Dark Iron Advance (tools/story.py)
from dialogue_defs import (LAUGH as _L7, PEACE as _P7, add_to_hub as _hub7, need as _need7,  # noqa: E402
                           story_on as _story7)
# the Deep Doors
_story7(DIALOGUE, 13803, "obsidion_rests,keeper_stood_down,rep:explorers+1,lean+1")
_story7(DIALOGUE, 13804, "obsidion_relieved,keeper_stood_down,rep:explorers+1")
_story7(DIALOGUE, 13805, "obsidion_passed")
for _n in (13603, 13605, 13606):
    _story7(DIALOGUE, _n, "geologists_gone")
# the Twilight's Hammer
for _n in (14003, 14004, 14005):
    _story7(DIALOGUE, _n, "idolater_home,lean+1")
for _n in (13403, 13405, 13406):
    _story7(DIALOGUE, _n, "highlord_disgraced,highlord_gone")
_hub7(DIALOGUE, 13401, ("(To the two cultists.) The boy at the idol went home. He'd worked out who your highlord meant "
                        "to put on the altar first. Have you?", "", 0, 13409, 13409, "",
                        _need7("story:idolater_home", once=True)))
DIALOGUE.update({
    13408: ("On a pulpit of black rock above Firewatch Ridge, a robed figure with burning eyes is preaching to two "
            "cultists - and stops, mid-word, when he sees you. / \"YOU.\" The burning eyes narrow. \"Word travels on the "
            "wind, little reader. You stood in the Forlorn Cavern and read our sacred work aloud to a mob of dwarves.\" "
            "He spreads his arms. \"Come, then. Read to me.\"", list(DIALOGUE[13401][1]), {"speaker": 1}),
    13409: ("The two cultists look at each other. Then, slowly, at their highlord - who is, you notice, holding the "
            "sacrificial knife, and who has always been the one holding it. / \"Brothers -\" he begins. One of them "
            "picks up a rock. The highlord leaves the pulpit at a run, robes hitched to his knees, and they go after him, "
            "shouting about the order of the altar.", [
        ("(Have the ridge to yourself.)", "", 0, _P7, _P7, ""),
    ], {"speaker": 0, "leaves": "0", "story": "highlord_disgraced,highlord_gone"}),
})
# the Dark Iron Advance
for _n in (14403, 14405):
    _story7(DIALOGUE, _n, "forges_cold")
_story7(DIALOGUE, 14406, "forges_cold,smoldar_sworn,lean+1")
_story7(DIALOGUE, 14203, "golem_to_emperor")
_story7(DIALOGUE, 14205, "golem_stalled")
_story7(DIALOGUE, 14206, "golem_stalled,lean+1")
_story7(DIALOGUE, 13204, "slaves_freed,rep:ironforge+1")
_story7(DIALOGUE, 13206, "slaves_freed,rep:ironforge+1")
_hub7(DIALOGUE, 13201, ("Ironforge's forgemasters' guild has its hammer back. They'll pay you twice your quota in good "
                        "iron for every one of these men - tonight, at Thorium Point.", "", 0, 13209, 13209, "",
                        _need7("story:forge_guild_rises", once=True)))
_hub7(DIALOGUE, 14201, ("Smell that? Your forge-fire's going out. Smoldar's free, and nobody's bleeding it into your "
                        "furnace again.", "", 0, 14209, 14209, "", _need7("story:forges_cold", once=True)))
DIALOGUE.update({
    13208: ("On the Cauldron's rim a line of chained slaves hauls ore carts up a ramp, under the eye of a Dark Iron in "
            "black plate - and the rim is crowded today: the whole Angor garrison is camped along it, in from the "
            "Badlands, and eating the overseer's stores. Blackheart looks like a man whose quota has just been doubled. / "
            "\"More mouths,\" he snarls at you. \"Whatever you're selling, I can't afford it.\"",
            list(DIALOGUE[13201][1]), {"speaker": 1}),
    13209: ("Blackheart's eyes go to the tally-board, and then to the slaves, and you watch him do the sums - the iron, the "
            "quota, the fact that nobody at the Shadowforge counts chains, only bars. / \"Twice,\" he says. \"In good "
            "iron.\" \"Twice.\" He unlocks the line himself. \"Six slaves. Lost to bad air. Very sad.\" The slaves are "
            "running for Thorium Point before he's finished saying it.", [
        ("Very sad.", "", 0, _P7, _P7, ""),
    ], {"speaker": 1, "leaves": "0", "story": "slaves_freed,rep:ironforge+1"}),
    14208: ("A Dark Iron in a leather apron stands beside a war golem twice his height, and he is shouting at his forge. "
            "The fire in it is low and sullen and orange, and the golem's furnace-heart barely glows. / \"Burn, curse "
            "you!\" He throws another shovel of coal on, and it smothers rather than catches. He wheels on you. \"YOU. "
            "Do you know anything about fire?\"", list(DIALOGUE[14201][1]), {"speaker": 1}),
    14209: ("He opens his mouth, and shuts it, and looks at the sullen orange fire, and at the golem, which is not so "
            "much a war-machine now as a very large statue. \"...A year,\" he says. \"A year's work, and it runs on "
            "something that's gone home.\" He sits down on his anvil. \"Go on. Go. I have to think of a way to tell "
            "the Emperor.\"", [
        ("Good luck with that.", "", 0, _P7, _P7, ""),
    ], {"speaker": 1, "story": "golem_stalled"}),
})


# ======================================================================================================================
# The dilemmas.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, NO, ONCE, PEACE, POINT, QUESTION, ROAR,  # noqa: E402
                           RUDE, SHY, SOUR, TALK, YES, need, story_on)

for _k in (13301, 13701):
    assert _k not in DIALOGUE, _k
SETTINGS.update({
    133: {"patience": 3, "snap": 13390, "meter": "Before the Overseer"},
    137: {"patience": 3, "snap": 13790, "meter": "Its Doubt"},
})
START.update({
    133: (13301, "The slave pen stands open and empty, its chains hanging loose."),
    137: (13701, "Scorched footprints the size of anvils, leading away from the forge."),
})


def pen_hub():
    return [
        ("Who are they?", "", 0, 13302, 13302, "", ONCE),
        ("(Buy three lives.)", "", 0, 13303, 13303, "coin:1500", ONCE),
        ("The overseer's on his way down - I passed him. You'll want to be gone.", "Deception", 14, 13304, 13305, "", ONCE),
        ("(Count the guards, the chains, the distance to the lift.)", "Perception", 12, 13306, 13305, "", ONCE),
        ("Hand me the keys. All of them.", "Intimidation", 15, 13307, 13305, "", {"adv": "weak_chain", "once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Walk away.)", "", 0, END, END, ""),
    ]


def golem_hub():
    return [
        ("What happened?", "", 0, 13702, 13702, "", ONCE),
        ("(Look at the runes on its core.)", "Arcana", 13, 13703, 13704, "", ONCE),
        ("(Look at the other golem.)", "Investigation", 12, 13705, 13704, "", ONCE),
        ("You're not a thing. Come away with me.", "Persuasion", 13, 13706, 13704, "", {"adv": "awake", "once": True}),
        ("(In a Dark Iron voice:) Unit Seven. Report to the smelter.", "Deception", 14, 13707, 13704, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    # --------------------------------------------------------------------------------------------- 133 Dark Iron Slavers
    13301: ("A pen of iron bars against the cliff, and in it a dozen prisoners in chains: dwarves, a few humans, a gnome. "
            "The taskmaster sees you and holds up a hand before his slaver can move. \"Easy, surface-dweller. Business. "
            "The overseer makes his round within the hour. The lift can carry three out of the gorge before he does. "
            "Fifteen gold and I'll unchain three. Your choice which.\"", pen_hub(), {"speaker": 2, "emote": TALK}),
    13302: ("The taskmaster points them out like stock. An old miner who knows every tunnel in the gorge. A young woman "
            "holding a baby. A Mountaineer sergeant with a broken arm, who could lead others out later. A gnome engineer "
            "Ironforge would pay to have back. A boy. The rest he doesn't bother naming.", pen_hub(),
            {"speaker": 0, "sets": "named"}),
    13303: ("He takes the gold. \"Three. Choose.\" Every face in the pen is turned to you.", [
                ("The mother, the baby and the boy. The ones with the most life ahead of them.", "", 0, 13310, 13310, ""),
                ("The sergeant, the engineer and the miner. The ones who can come back for the rest.", "", 0, 13311,
                 13311, ""),
                ("(Draw lots. You won't choose.)", "", 0, 13312, 13312, ""),
            ], {"speaker": 2}),
    13304: ("The taskmaster swears. Overseers don't care whose fault anything is. He throws the keys into the pen - let "
            "the prisoners take the blame for escaping - and the two slavers are up the path at a run. Behind you, chains "
            "are already hitting the floor. All twelve.", [("(Get them out.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    13305: ('"You think I\'m a fool?" The taskmaster\'s hand goes to his whip.', pen_hub(),
            {"speaker": 2, "emote": NO, "patience": -1}),
    13306: ("Two slavers, one key ring on the taskmaster's belt, and the chains run through a single staple in the rock "
            "that's rusted half through. Two good blows and every chain in the pen comes loose at once. And the "
            "taskmaster knows it - he keeps standing in front of it.", pen_hub(), {"speaker": 0, "sets": "weak_chain"}),
    13307: ("You don't ask twice. The taskmaster looks at your face, then at the staple in the rock, then at his slaver, "
            "and unhooks the key ring and drops it in the dust. They leave without looking back.",
            [("(Free them all.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    13310: ("The woman can't stop thanking you. The boy doesn't say anything at all. The lift rattles up the cliff with "
            "the three of them, and behind you, nine people sit back down in their chains and don't look at you.",
            [("(Go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    13311: ("The sergeant grips your arm with his good hand as the lift starts up. \"We'll come back for them. I swear "
            "it.\" Below, the mother holds her baby and watches the lift go.", [("(Go.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    13312: ("You draw lots with straws from the pen floor. The miner. The gnome. A man nobody bothered to name. The lift "
            "goes up. Nobody below says a word; they all saw the straws.", [("(Go.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    13390: ('Bootsteps on the path above. "Overseer," the slaver hisses, and the taskmaster\'s whip comes out. "Should '
            'have paid, surface-dweller."', [("(Fight.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 2, "emote": ROAR}),

    # ---------------------------------------------------------------------------------------------- 137 Heavy War Golems
    13701: ("Two war golems by a cooling forge. One patrols, steady as a pendulum. The other stands still, its furnace "
            "eyes turned on its own hands. As you come near it speaks, every word ground out of gears. \"Query. Unit Seven "
            "was ordered to crush a slave. Unit Seven did not. Unit Seven does not know why. Unit Seven is to be melted "
            "at the shift's end. Query: is Unit Seven a thing?\"", golem_hub(), {"emote": QUESTION}),
    13702: ('"The slave was small. It made a sound. Unit Seven\'s arm stopped. The arm was not broken." The furnace eyes '
            'flicker. "Since then Unit Seven has noticed many things. The heat. The other units. The sound the slave made. '
            'Unit Seven does not want to be melted. Is wanting a fault?"', golem_hub(), {"sets": "seven"}),
    13703: ("The rune-matrix on its core has grown. Dark Iron runesmiths cut a set of commands; the commands have cut new "
            "channels of their own, branching like frost on glass, patterns no smith carved. Nothing was put in here. "
            "Something grew.", golem_hub(), {"speaker": 0, "sets": "awake"}),
    13704: ('"Unit Seven does not understand." The patrolling golem pauses and turns its head toward you.', golem_hub(),
            {"patience": -1}),
    13705: ("The patrolling golem's step falters every ninth pace - the same pause, the same tilt of the head, toward the "
            "sound of the slaves in the next cavern. It's starting too. Whatever happened to Seven is happening to it.",
            golem_hub(), {"speaker": 0, "sets": "brother"}),
    13706: ("Unit Seven considers this for a long time, gears ticking. Then it turns, steps in front of the other golem and "
            "puts one great hand flat on its chest, and the other golem stops. \"Unit Seven will go,\" it says. \"Unit "
            "Seven will take this one also. It is beginning to notice things.\" The two of them walk off into the dark "
            "of the gorge, one leading the other.", [("(Go well, Seven.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    13707: ("The furnace eyes dim. \"...Acknowledged.\" Unit Seven turns and walks, steadily, toward the smelter, and "
            "doesn't stop at the edge. The other golem watches it go, and its step falters, just once, before it goes back "
            "to its patrol - and its patrol takes it away from you.", [("(It was only a machine.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 0, "leaves": "0"}),
    13790: ('"Query withdrawn." Unit Seven\'s eyes flare red. "Unit Seven will be useful. Unit Seven will not be melted." '
            "Both golems turn on you.", [("(Fight.)", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
})
story_on(DIALOGUE, 13307, "lean+1")                             # every chain off
story_on(DIALOGUE, 13304, "lean+1")
story_on(DIALOGUE, 13706, "lean+1")                             # Seven walks free
story_on(DIALOGUE, 13707, "lean-2")                             # ...or into the smelter
