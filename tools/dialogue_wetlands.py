"""The Wetlands' conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

 51 The Gobbler          a murloc that eats everything, and the two foragers feeding it (talk)
 53 The Slime Pools      what's left of an alchemist's paid volunteers (talk)
 56 Mosshide Camp        three gnolls dividing a kill, one of them cheating (talk; a free way out once you've watched)
 58 Ma'ruk's Patrol      the Dragonmaw picket closing the pass out of Dun Algaz (talk)
 59 The Drowned Crew     a court-martial of the dead that hangs the same man every night (talk)
 60 Captain Halyndor     a drowned captain calling the roll of a crew that can't answer (talk)
 61 Gnawbone's Pack      a gnoll who takes a bone from everyone who passes (talk)
 64 Chieftain Nek'rosh   the Dragonmaw chieftain at his war table (talk; no free way out)
 67 Balgaras the Foul    a Dark Iron brewing blasting-oil far too hot (talk)
Treats in tools/treats_wetlands.py feed in as "found:<flag>" clues: smoked_fish (51), gnoll_totem (56),
dragonmaw_orders (58), ships_bell (60), great_bone (61), war_writ (64), forge_seal (67).
"""
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, ROAR, RUDE,
                           SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    51: {"patience": 3, "snap": 5190, "meter": "Appetite"},
    56: {"patience": 3, "snap": 5690},
    58: {"patience": 2, "snap": 5890},
    60: {"patience": 3, "snap": 6090, "meter": "Composure"},
    61: {"patience": 3, "snap": 6190},
    64: {"patience": 2, "snap": 6490},
    67: {"patience": 2, "snap": 6790, "meter": "Temper"},
}
START = {
    51: (5101, "A trail of fish bones leads off into the reeds. Nothing else is left."),
    56: (5601, "A gnawed boar haunch and three sets of tracks, all going different ways."),
    58: (5801, "The pass stands open. Someone has kicked the Dragonmaw banner into the ditch."),
    60: (6001, "The tide has smoothed the sand where they stood. A gull sits where the captain was."),
    61: (6101, "A heap of old bones, and nobody sitting on it."),
    64: (6401, "The war table is overturned and the camp is cold."),
    67: (6701, "A cracked cauldron, a black scorch on the hillside, and a smell that will take years to leave."),
}


# ------------------------------------------------------------------ 51 The Gobbler
def gobbler_hub():
    return [
        ("(Watch how the little ones feed it.)", "", 0, 5102, 5102, "", ONCE),
        ("(Hurl your ration bread as far into the reeds as you can.)", "Athletics", 12, 5103, 5104, "", ONCE),
        ("Mrrgl. Mrrrgl-gl! (Gargle back at it, with feeling.)", "Performance", 13, 5105, 5104, "", ONCE),
        ("(Point at the foragers.) THEY have more. Behind their backs.", "Deception", 14, 5107, 5104, "",
         need("feeders", once=True)),
        ("(Slide the basket of smoked fish you found across the mud.)", "", 0, 5106, 5106, "",
         need("found:smoked_fish", once=True)),
        ("(Cook the fish in its claws with a flick of fire.)", "", 0, 5108, 5108, "spell:Fire Bolt"),
        ("Draw your weapon.", "", 0, FIGHT, FIGHT, ""),
        ("Back away, slowly, pack first.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 56 Mosshide Camp
def camp_hub():
    return [
        ("(Watch the dividing.)", "", 0, 5602, 5602, "", ONCE),
        ("He's got the liver under his knee. Ask him.", "", 0, 5603, 5603, "", need("cheat", once=True)),
        ("(Walk in and pick up the haunch.) Mine now.", "Intimidation", 15, 5604, 5605, "", ONCE),
        ("(Throw back your head and howl like the Alpha is coming.)", "Deception", 13, 5606, 5605, "", ONCE),
        ("(Hold up the Mosshide totem you found.)", "", 0, 5607, 5607, "", need("found:gnoll_totem", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their dinner.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 58 Ma'ruk's Patrol
def pass_hub():
    return [
        ("By whose order is the road closed?", "", 0, 5802, 5802, "", ONCE),
        ("(Study the three of them.)", "Insight", 12, 5806, 5807, "", ONCE),
        ("Nek'rosh sent me. You're late with your report, Wyrmscale.", "Deception", 15, 5803, 5804, "",
         {"need": "nekrosh", "adv": "found:dragonmaw_orders", "once": True}),
        ("There's a column of mountaineers an hour behind me. Rifles. Go and count them.", "Intimidation", 14, 5805, 5804,
         "", ONCE),
        ("(To the grunt.) He'll spend you on this ditch. Walk away while you can.", "Persuasion", 13, 5808, 5804, "",
         need("grunt_scared", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn back down the tunnel.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 60 Captain Halyndor
def roll_hub():
    return [
        ("(Listen to the names.)", "", 0, 6002, 6002, "", ONCE),
        ("All hands accounted for, Captain. I counted them myself.", "Deception", 14, 6003, 6004, "",
         need("roll", once=True)),
        ("Your watch is over, Captain. Stand down. You brought them as far as anyone could.", "Persuasion", 15, 6005, 6004,
         "", ONCE),
        ("(Speak the rite for those lost at sea.)", "Religion", 13, 6005, 6004, "", ONCE),
        ("(Ring the ship's bell you found: eight bells, end of the watch.)", "", 0, 6006, 6006, "",
         need("found:ships_bell", once=True)),
        ("Draw your weapon.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to the tide.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 61 Gnawbone's Pack
def bone_hub():
    return [
        ("What kind of bone?", "", 0, 6102, 6102, "", ONCE),
        ("That one you're sitting on is cracked. Bad-luck bone. Curses the whole pack.", "Deception", 13, 6103, 6104, "",
         need("bigbone", once=True)),
        ("(Roll up a sleeve.) I'll wrestle your big one for the road.", "Athletics", 15, 6105, 6104, "", ONCE),
        ("(Palm a bone off the back of his own heap and present it.)", "Sleight of Hand", 14, 6106, 6104, "", ONCE),
        ("(Lay down the great thighbone you dug up.)", "", 0, 6107, 6107, "", need("found:great_bone", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Find another road.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 64 Chieftain Nek'rosh
def war_hub():
    return [
        ("(Stay in the shadow of the tents and listen.)", "Stealth", 13, 6402, 6403, "", ONCE),
        ("Your centurion wants your seat, Chieftain. Ask him where he was last night.", "Deception", 15, 6404, 6405, "",
         need("plan", once=True)),
        ("Menethil knows. The garrison marches at dawn. Be gone by then.", "Intimidation", 16, 6406, 6405, "",
         {"adv": "found:war_writ", "once": True}),
        ("You and me, Chieftain. Your warriors stay out of it - or are the Dragonmaw afraid of one traveller?",
         "Persuasion", 13, 6407, 6405, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Slip away before you're seen.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 67 Balgaras the Foul
def brew_hub():
    return [
        ("(Look at what he's brewing - from upwind.)", "Investigation", 12, 6702, 6703, "", ONCE),
        ("That's far too hot. One more ladle and you'll paint this hill with yourselves.", "", 0, 6704, 6704, "",
         need("unstable", once=True)),
        ("I'm the buyer. Where's my oil? I was told it would be ready.", "Deception", 14, 6705, 6706, "", ONCE),
        ("(While he rants, tip the whole sack of saltpetre in and run.)", "Stealth", 14, 6707, 6706, "",
         need("unstable", once=True)),
        ("(Show the Dark Iron forge-seal you found.)", "", 0, 6708, 6708, "", need("found:forge_seal", once=True)),
        ("(Put a bolt of fire into the cauldron.)", "", 0, 6707, 6707, "spell:Fire Bolt"),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk away - upwind.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 51 The Gobbler
    5101: ("A murloc the size of a rain barrel squats in the reeds, cramming fish into its mouth as fast as two smaller "
           "ones can carry them. They are running out of fish. It looks at your pack, then at you, in that order. / "
           "\"Mrrglgl?\"", gobbler_hub(), N),
    5102: ("The foragers never come within arm's reach. They toss each fish from as far away as they can and flinch when "
           "it lands. One of them is missing two fingers. Whatever drops in front of the big one, it eats - a fish, a "
           "crab, a boot - and whoever is nearest when the fish run out is going to have a very bad afternoon.",
           gobbler_hub(), narr(sets="feeders")),
    5103: ("The loaf sails over the reeds and lands with a splash. The big murloc is after it before the ripples spread, "
           "bulling through the mud like a cart with a broken axle. The two foragers look at each other, look at you - "
           "and run the other way, as fast as their flippers will take them.",
           [("Good luck to you both.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5104: ("The big murloc stops chewing. Its eyes roll toward you, one at a time. It has decided something.",
           gobbler_hub(), {"emote": ROAR, "patience": -1}),
    5105: ("You gargle. It is, by any standard, a terrible noise - and the big murloc goes perfectly still. Then it "
           "gargles back, lower, and the foragers stare at you with something like worship. Whatever you just said, it "
           "was either a blessing or a recipe. The big one heaves itself up and wades off down the channel, and the "
           "small ones follow it at a careful distance.",
           [("...Mrgl.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5106: ("The basket slides to a stop against its belly. It sniffs. It has never smelled smoke on a fish before. It "
           "eats the first one whole, then the second one slowly, then sits down in the mud with the basket in its lap "
           "and an expression of perfect peace. The foragers creep away on tiptoe. You do the same.",
           [("Enjoy.", "", 0, PEACE, PEACE, "")], N),
    5107: ("The big murloc turns its whole body to look at the foragers. The foragers show their empty claws, frantic. "
           "It does not believe them. They bolt into the reeds with the big one crashing after them, and the noise goes "
           "on for some time, getting further away.",
           [("Sorry, lads.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5108: ("A tongue of flame licks across the fish in its claws. The skin crackles. The big murloc looks at the fish. It "
           "sniffs. It takes one small, suspicious bite - and its eyes go wide. It holds the next fish out toward you, "
           "politely, and waits. You cook that one too. By the fifth, it is your friend for life, and too full to "
           "move.", [("That's the last one. Really.", "", 0, PEACE, PEACE, "")], N),
    5190: ("The last fish is gone. The big murloc looks at the foragers. The foragers point at you.",
           [("Oh, come on.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 56 Mosshide Camp
    5601: ("Three gnolls crouch round a boar haunch, dividing it with a great deal of snarling. The big one does the "
           "cutting. The two mongrels watch every slice and get, somehow, the gristle every time. One of them spots you "
           "and yips. / \"No share! No share for pink-skin!\"", camp_hub(), {"emote": RUDE}),
    5602: ("The big one cuts, hands out a scrap, cuts again - and every third slice goes not into a paw but down beside "
           "his leg. He's sitting on the best of it. The mongrels are so busy watching his knife that they've never once "
           "looked at his knee.", camp_hub(), narr(sets="cheat")),
    5603: ("The mongrels look at the big one's knee. The big one looks at you with pure hatred. Then one mongrel lunges "
           "for the liver, the other for the big one's ear, and the three of them go rolling through the fire in a ball "
           "of fur and teeth. By the time it breaks up they are all running in different directions, each with a piece "
           "of boar and none of them interested in you.",
           [("Share and share alike.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5604: ("You walk into the middle of them, pick up the haunch, and take a bite. Nobody moves. The big one's lip curls "
           "- and then, slowly, his ears go flat. He knows what a bigger dog looks like. The three of them back off into "
           "the reeds, whining, and leave you the camp.",
           [("(Put the haunch down. It's terrible.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5605: ("The big one's hackles go up, and the mongrels' follow. / \"Pink-skin thinks gnoll is stupid!\"",
           camp_hub(), {"emote": ROAR, "patience": -1}),
    5606: ("It's a good howl. All three gnolls freeze, ears swivelling. The big one stuffs the liver into his mouth - "
           "whole - and the mongrels see it, and for a moment it could go either way. Then fear of the Alpha wins. They "
           "scatter, leaving the haunch in the dirt.",
           [("Works every time.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5607: ("The mongrels see the totem first and drop flat on their bellies. The big one stares at it, then at you, "
           "working it out: whoever carries that carries the Alpha's word. He pushes the whole haunch toward you with "
           "one paw, very carefully, and backs away with his tail between his legs.",
           [("Tell the Alpha I said hello.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5690: ("\"ENOUGH TALK!\" The big one kicks the haunch aside and comes up with a spear in his paw. \"Pink-skin is "
           "share now!\"", [("So much for dinner.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 58 Ma'ruk's Patrol
    5801: ("Where the tunnel road comes out above the marsh, three Dragonmaw orcs have rolled a cart across it and "
           "planted a banner. The big one in the scale coat doesn't even stand up. / \"Road's shut. This is Dragonmaw "
           "land now, top to bottom. Turn round and walk back into your hole - or leave your boots and your blood "
           "here. I've no preference.\"", pass_hub(), {"emote": NO}),
    5802: ("\"Whose order?\" He spits. \"Nek'rosh's. The Chieftain. He holds the high camp, and every road through this "
           "swamp answers to him - and I answer for this one. Ma'ruk Wyrmscale. Remember it. You'll be saying it to the "
           "worms.\"", pass_hub(), narr(sets="nekrosh", speaker=1)),
    5803: ("Ma'ruk is on his feet before you finish. \"Late? I sent word two days - \" He stops. Looks at the scout. The "
           "scout looks at the ground. \"You never went.\" He rounds on the scout with a roar, and in the shouting that "
           "follows nobody is watching the road at all. Somewhere in it you hear: \"- to the high camp, ALL of us, "
           "and you'll tell him yourself!\" They leave the cart where it stands.",
           [("(Walk through.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5804: ("Ma'ruk laughs, short and ugly, and picks up his axe. \"Clever. I'll have that tongue for my belt.\"",
           pass_hub(), {"emote": LAUGH, "patience": -1}),
    5805: ("The scout is already looking back up the tunnel. The grunt has gone grey. Ma'ruk holds your eye for a long "
           "moment - and you don't blink. \"...Three of us,\" he says at last, \"to hold a ditch against a column. "
           "Nek'rosh can hold it himself.\" He pulls up the banner, and they go, not quite running.",
           [("Give him my regards.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    5806: ("The scout is bored. Ma'ruk is enjoying himself. But the grunt, the young one at the back, keeps glancing at "
           "the goat track that climbs away over the ridge - and every time Ma'ruk raises his voice, he flinches. He "
           "doesn't want to be here. He wants someone to give him a reason to go.", pass_hub(), narr(sets="grunt_scared")),
    5807: ("Three orcs, three axes, one cart. If there's more to see, Ma'ruk's glare doesn't give you time to see it.",
           pass_hub(), narr(patience=-1)),
    5808: ("The grunt looks at you. He looks at Ma'ruk's back. Then he sets his axe down on the cart, very quietly, and "
           "walks up the goat track without a word. He doesn't look round. It takes Ma'ruk a moment to notice. / "
           "\"...Where's he going? WHERE ARE YOU GOING?\"", pass_hub(), narr(leaves="3")),
    5890: ("\"I'm done listening.\" Ma'ruk rolls his shoulders and steps round the cart. \"Kill it.\"",
           [("Come on, then.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 60 Captain Halyndor
    6001: ("Two men stand at the edge of the surf, grey as driftwood, water running out of their coats and never "
           "stopping. The taller one holds a sodden roll of paper and reads from it in a voice like a hull scraping "
           "sand. The other stands at his shoulder, waiting. Nobody answers. / \"...Abel Marsh. Abel Marsh! - Corwin "
           "Tate. Corwin Tate!...\"", roll_hub(), N),
    6002: ("It's a muster roll. He calls each name twice, waits for the answer, and when none comes he makes a mark and "
           "goes on - and when he reaches the bottom, he turns the paper over and starts again from the top. He has been "
           "doing this since the ship went down. He is the captain, and he will not leave his post until every hand is "
           "accounted for. None of them ever will be.", roll_hub(), narr(sets="roll")),
    6003: ("The captain's head comes up. \"...All hands?\" / \"Aye, Captain. Mustered on the beach. Every one.\" / For a "
           "long moment he only looks at you, and the water runs out of his sleeves. Then he rolls up the paper, "
           "carefully, and hands it to the mate. \"Then we're done here, Mister Snellig.\" / \"Aye, sir.\" The tide "
           "comes in over their boots, and their knees, and when it draws back there is only sand.",
           [("Fair winds, Captain.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6004: ("The mate's head turns toward you with a sound like a wet rope. \"The Captain is calling the roll,\" he says. "
           "\"You will not interrupt the Captain.\"", roll_hub(), {"speaker": 2, "emote": NO, "patience": -1}),
    6005: ("The words carry further than they should over the water. The captain stops reading. He stands very "
           "straight, as if someone had finally come aboard to relieve him. \"...I had the watch,\" he says. \"I had the "
           "watch, and I lost them.\" / \"You kept it, sir,\" says the mate. \"Longer than anyone.\" / The captain "
           "nods, slowly. He lets the roll fall, and the surf takes it - and then, gently, them.",
           [("Rest easy.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6006: ("Eight strokes, in four pairs. On the last one the captain lowers the roll. The mate takes off his hat. "
           "\"Eight bells, sir,\" he says. \"End of the watch.\" / \"So it is, Mister Snellig. So it is.\" The captain "
           "looks out at the wreck one last time, and something in his drowned face comes loose and lets go. \"Dismiss "
           "the hands.\" / The next wave goes through them like smoke.",
           [("(Ring it once more, for the ones who never answered.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6090: ("The roll crumples in the captain's fist. \"MUTINY,\" he says, to nobody, to everybody. \"Mister Snellig - "
           "repel boarders.\"", [("I was afraid of that.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 61 Gnawbone's Pack
    6101: ("An old gnoll sits on a heap of bones as high as your chest, gnawing one. A brute and a narrow-eyed trapper "
           "stand either side of the track. The old one doesn't stop gnawing to speak. / \"Road is Gnawbone's. Everybody "
           "pay. Pay one bone.\" He looks you up and down. \"You have many bones. Pick.\"", bone_hub(), N),
    6102: ("\"BIG bone.\" He holds up the one he's working on - a thighbone as long as your arm, grooved by years of "
           "teeth. \"Bigger than this. Gnawbone has all the small bones. Gnawbone is tired of small bones.\" The brute "
           "nods as though this were wisdom. The heap, you notice, is nearly all cracked and split, and the old gnoll "
           "keeps shifting his seat as if it bothered him.", bone_hub(), narr(sets="bigbone", speaker=1)),
    6103: ("The old gnoll stops gnawing. He looks down. He pulls the thighbone out from under himself and turns it over, "
           "and there, where you pointed, is a hairline crack. The brute backs away from the heap. The trapper makes a "
           "sign against bad luck. \"...How long?\" whispers Gnawbone. \"How long has Gnawbone sat on the curse?\" They "
           "are gone into the marsh before you can answer, and they leave every bone behind.",
           [("Years, probably.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6104: ("The old gnoll's eyes narrow, and he takes the bone out of his mouth to point it at you. \"Gnawbone asks for "
           "bone. Gets talk. Talk is not bone.\"", bone_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    6105: ("The brute grins and plants his elbow on a stump. It takes a long time, and it is not pretty, and at the end "
           "of it the back of his paw hits the wood. Silence. Then the old gnoll wheezes - laughing - and waves a bone at "
           "the road. \"Strong bones. Keep them. Go.\" The brute is still staring at his own arm as you walk past.",
           [("Good match.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    6106: ("You hold it up with both hands, like an offering. The old gnoll takes it, sniffs it, turns it over. \"...Good "
           "bone,\" he admits. \"Old. Well gnawed.\" He adds it to the heap - a hand's width from where it was a moment "
           "ago - and waves you through. The trapper watches you go with a long, thoughtful look, and says nothing.",
           [("A pleasure doing business.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    6107: ("You lay it across the track. It is longer than he is. The old gnoll climbs down off his heap - his knees "
           "crack - and walks the length of it, touching it with one claw. When he looks up his eyes are wet. \"Gnawbone "
           "waited whole life for this bone.\" He drags it away himself and will not let the brute help, and the "
           "road stands empty behind him.",
           [("Mind your teeth on it.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6190: ("\"No bone.\" The old gnoll spits out a splinter and stands up on his heap. \"Then Gnawbone takes one. Hold "
           "it still.\"", [("You can try.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 64 Chieftain Nek'rosh
    6401: ("The heart of the Dragonmaw camp: a hide tent with the front rolled up, a table made of a door, and three "
           "orcs bent over a map held down with knives. The one at the head of it wears a necklace of dwarven rank "
           "badges. He hasn't seen you yet. / \"- the supply road, at dusk, when the carts bunch at the ford. Burn "
           "the lot. Menethil starves by the new moon.\"", war_hub(), {"speaker": 1}),
    6402: ("From the shadow of the next tent you hear all of it. The plan is the supply road at dusk. The seer in the "
           "black hood thinks it's too soon and says so, twice. And the centurion - the one with the good sword - agrees "
           "with the chieftain every time, a little too fast, and keeps one hand near the map as if it were already "
           "his. He was not in camp last night. The seer knows it. The chieftain doesn't.",
           war_hub(), narr(sets="plan")),
    6403: ("A tent peg turns under your boot. Three heads come up from the map.", war_hub(), narr(patience=-1)),
    6404: ("The chieftain turns his head, slowly, to look at the centurion. The centurion's hand is on his sword before "
           "he can stop it - and that is all the answer anyone needs. The table goes over. The seer steps back out of "
           "the way with the look of someone who has been waiting a long time for this.",
           [("(Strike while they're at each other's throats.)", "", 0, AMBUSH, AMBUSH, ""),
            ("(Slip away and let them tear the camp apart.)", "", 0, 6408, 6408, "")], {"speaker": 1, "emote": ROAR}),
    6405: ("\"A spy.\" The chieftain straightens, and he is a good deal bigger standing up. \"In my own tent. Somebody "
           "will lose skin for this - after you.\"", war_hub(), {"speaker": 1, "emote": POINT, "patience": -1}),
    6406: ("Nobody speaks. The seer is the first to move: he pulls his knife out of the map and begins to roll it up. "
           "\"I said it was too soon,\" he remarks, to the air. The chieftain's jaw works. He looks at the marsh, at the "
           "road to the pass, at you. \"...Strike the camp,\" he says, as though the words were being pulled out of him "
           "with tongs. \"We go north. This swamp isn't worth the men.\"",
           [("A wise choice, Chieftain.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6407: ("The centurion starts forward and the chieftain stops him with one arm. \"No. It asked for me.\" He takes his "
           "axe down from the tent pole and shrugs off his cloak. \"Stay out of it, both of you. When I've finished, "
           "hang what's left on the road where the dwarves can see it.\" The other two step back.",
           [("(Raise your weapon.)", "", 0, FIGHT, FIGHT, "")], narr(leaves="2,3", speaker=1)),
    6408: ("You are a hundred paces down the hill when the shouting turns into steel on steel. By the time it stops, "
           "there is smoke rising from the high camp, and a line of Dragonmaw filing north out of it without a banner. "
           "Whoever won, there are too few of them left to hold a road.",
           [("Menethil eats tonight.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    6490: ("The chieftain has heard enough. He sweeps the knives off the map with the back of his hand. \"Kill it. Then "
           "double the watch.\"", [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 67 Balgaras the Foul
    6701: ("You smell the place before you see it: rotten eggs, hot tar and something worse. A Dark Iron dwarf with a "
           "rag over his nose stirs a cauldron the size of a bathtub, feeding the fire with one hand and the pot with "
           "the other, while two more wait well back with empty casks. He sees you and jabs the ladle at you. / \"OFF my "
           "hill! This is delicate work! Ye'll put me off my count!\"", brew_hub(), {"speaker": 1, "emote": RUDE}),
    6702: ("Blasting-oil - a great deal of it. The surface is shivering, there's a yellow crust climbing the rim, and the "
           "fire under it is roaring. He keeps adding saltpetre by the ladle to make it stronger. The two with the casks "
           "have noticed what he hasn't: they've backed off another ten paces while you were looking. One more ladle "
           "and there will be nothing on this hill but a hole.", brew_hub(), narr(sets="unstable")),
    6703: ("You get one good lungful and spend the next minute coughing. Balgaras cackles behind his rag. \"Aye, she's "
           "ripe! Breathe deep!\"", brew_hub(), {"speaker": 1, "emote": LAUGH, "patience": -1}),
    6704: ("\"Too hot? I've brewed oil since before ye -\" He looks. The crust has reached the rim. A single slow bubble "
           "rises through the oil, the size of a fist. Balgaras puts the ladle down, extremely gently, and begins to "
           "walk backwards. The two with the casks have already gone. Halfway down the hill he breaks into a run.",
           [("(Kick the fire apart and leave it to cool.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6705: ("\"The buyer!\" He nearly drops the ladle. \"Nobody said - it's not - it'll be ready when it's READY!\" He "
           "rounds on the other two. \"You said next week!\" / \"We said the buyer'd come when he came!\" / Balgaras "
           "throws down his rag. \"I'll not be rushed and I'll not be blamed! Brew it yourselves!\" He stamps off over "
           "the hill, the other two hurrying after him with the casks, all three shouting at once.",
           [("...I'll come back next week, then.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6706: ("Balgaras squints at you over the rag. \"Ye're no buyer. Ye're not even singed.\" He lifts the ladle out of "
           "the pot, dripping, and it smokes where the drops land.", brew_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    6707: ("For one heartbeat, nothing. Then the cauldron makes a sound like the mountain clearing its throat, and the "
           "top of the hill goes white. When you can hear again, the three Dark Irons are picking themselves out of the "
           "heather, smoking gently, with no eyebrows and no idea which way is up.",
           [("(Finish it.)", "", 0, AMBUSH, AMBUSH, "")], narr(emote=ROAR)),
    6708: ("He sees the seal and his whole manner changes. \"Overseer! Nobody told us - \" He whips the rag off his face "
           "and stands to attention, which lets him smell his own work for the first time. \"...It's a wee bit strong, "
           "sir. I was just saying to the lads, it wants cooling. We'll take it back to the forge and do it properly. "
           "Lads! Douse that fire!\" They carry the cauldron away between them, very, very carefully.",
           [("See that you do.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    6790: ("\"I've lost my count,\" says Balgaras, with terrible calm, \"and it's YOUR fault.\" He dips a flask in the "
           "cauldron and stoppers it with his thumb. \"Lads. Show our guest what it does.\"",
           [("That's a terrible idea.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 5801, wager('A wager, Wyrmscale. Dice, in front of your grunts. I win, I walk your road. I lose, you keep my purse.', "dice", 800, 5871, 5872))
DIALOGUE.update({
    5871: ('He looks at the dice for a long moment. Then he laughs, short and hard. "Fair\'s fair. A Dragonmaw keeps a wager in front of his grunts." He jerks his head at the cart. "Go - before I think better of it."', [
        ("(Walk the road.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),
    5872: ('He scoops your silver into the scale coat. "My road, my dice, my silver. And you still owe me your boots."', [
        pay('(Pay him for the road as well.)', 800, SOUR),
        wager('Double or nothing.', "dice", 1600, 5871, 5873, ONCE),
        ('Come and take my boots.', "", 0, FIGHT, FIGHT, ""),
        ('(Back down the tunnel.)', "", 0, END, END, ""),
    ], {"emote": RUDE}),
    5873: ('"You gamble like a dwarf drinks - badly, and often." The grunts are laughing now. "Boots. Or blood."', [
        pay('(Pay him for the road.)', 800, SOUR),
        ('Blood, then.', "", 0, FIGHT, FIGHT, ""),
        ('(Back down the tunnel.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Dark Iron Advance (tools/story.py, thread "advance")
from dialogue_defs import story_on as _story13  # noqa: E402
_story13(DIALOGUE, 6704, "oil_spoiled")
_story13(DIALOGUE, 6705, "oil_spoiled")
_story13(DIALOGUE, 6707, "oil_spoiled")
_story13(DIALOGUE, 6708, "oil_to_forge")


# ---- the story: the Dragonmaw (tools/story.py, thread "dragonmaw")
from dialogue_defs import story_on as _story24  # noqa: E402
for _n in (5803, 5805, 5871):
    _story24(DIALOGUE, _n, "maruk_gone,rep:ironforge+1")
_story24(DIALOGUE, 6408, "dragonmaw_split,dragonmaw_broken,rep:ironforge+1")
_story24(DIALOGUE, 6406, "dragonmaw_retreat,dragonmaw_broken,rep:ironforge+1")
DIALOGUE.update({
    6409: ("The heart of the Dragonmaw camp: a hide tent with the front rolled up, a table made of a door - and the "
           "chieftain on his feet, roaring, with a map crumpled in his fist. / \"OPEN. The tunnel road is OPEN, and "
           "Ma'ruk is nowhere, and the dwarves are bringing carts through as if they owned the swamp!\" He hurls the "
           "map into the brazier. His centurion watches him do it, and says nothing, and keeps one hand near his "
           "sword.", list(DIALOGUE[6401][1]), {"speaker": 1}),
})


# ======================================================================================================================
# The darker scenes (what the alchemist left in the pools; a court of the drowned). Finds: alchemist_journal (53) in
# tools/treats_wetlands.py; shanty (59, the music-box from the washed-up footlocker).
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, NO, ONCE, PEACE, POINT, QUESTION, ROAR,  # noqa: E402
                           RUDE, SHY, TALK, YES, need, story_on)

SETTINGS.update({
    53: {"patience": 3, "snap": 5390, "meter": "His Mind"},
    59: {"patience": 3, "snap": 5990, "meter": "Court's Patience"},
})
START.update({
    53: (5301, "The pools are still. Whatever was in them has gone back to being water."),
    59: (5901, "The noose hangs slack from the yardarm, and the deck is empty."),
})


def ooze_hub():
    return [
        ("Who are you?", "", 0, 5302, 5302, "", ONCE),
        ("(Search what's left of the hut.)", "Investigation", 12, 5303, 5304, "", ONCE),
        ("(Look at him - at it - properly. Is there anything left to save?)", "Medicine", 13, 5305, 5304, "", ONCE),
        ("(The tonic was a working. Find the thread of it and unpick it.)", "Arcana", 14, 5309, 5304, "", ONCE),
        ("(Keep him talking - calm him - while you back away from the pools.)", "Persuasion", 13, 5310, 5304, "",
         {"adv": "dannel", "once": True}),
        ("(Read him the last page of the alchemist's journal: the antidote.)", "", 0, 5308, 5308, "",
         need("found:alchemist_journal", once=True)),
        ("Do you want to stay like this?", "", 0, 5306, 5306, "", need("dannel", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave the pools.)", "", 0, END, END, ""),
    ]


def court_hub():
    return [
        ("What happened to the ship?", "", 0, 5902, 5902, "", ONCE),
        ("(Watch the accused.)", "Insight", 12, 5903, 5904, "", ONCE),
        ("(Look at the wheel and the binnacle while they argue.)", "Investigation", 13, 5905, 5904, "", ONCE),
        ("Your court can't sit without its captain - and your captain is up the shore, calling the roll.", "History", 12,
         5908, 5904, "", ONCE),
        ("Wendel Hask didn't wreck this ship. Somebody put a lodestone by your compass.", "Persuasion", 13, 5906, 5904,
         "", need("compass", adv="hask", once=True)),
        ("(Hum the four notes from the music-box you found.)", "", 0, 5907, 5907, "", need("found:shanty", once=True)),
        ("(Draw steel on the court.)", "Intimidation", 15, AMBUSH, FIGHT, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave the dead to their business.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    # --------------------------------------------------------------------------------------------------- 53 Slime Pools
    5301: ("A hut has fallen into the pools: shattered glass everywhere, stained jars, a brass still gone green. Three "
           "oozes lie in the shallows - two black and blind, and one the colour of a raw wound. As you come close the red "
           "one heaves itself up, and something swims to the front of it: a face, more or less. A man's. Its mouth opens "
           "and a wet voice comes out. \"...Hrothgar? Is that you, sir? Did it work?\"", ooze_hub(), {"emote": QUESTION}),
    5302: ('"Dannel. Dock work, Menethil. The gentleman paid a silver a day, sir, just to drink his tonic and sit. Make '
           'us strong, he said. Never sick again." The face slides, and comes back. "Halvard went first. Then Mags. They '
           'stopped talking. I keep talking. If I keep talking I stay me." The black oozes stir in the shallows. "They\'re '
           'still in there, you know. Somewhere."', ooze_hub(), {"emote": TALK, "sets": "dannel"}),
    5303: ("Under the wreck of the still: a strongbox, burst open, and a ledger gone to pulp except the last pages. Names "
           "and dates and doses, and beside each a note in a neat hand - 'Subject H: speech gone, day 9. Subject M: day 12. "
           "Subject D retains speech. Remarkable. Must preserve D at all costs.' The last line is shakier. 'Pools "
           "breached. Leaving for Menethil. Will return for D.' He never came back.", ooze_hub(),
           {"speaker": 0, "sets": "ledger"}),
    5304: ("Glass crunches under your boot. The black oozes surge an inch toward the sound, and Dannel's face goes slack "
           "and blurred for a moment. \"...Sir? Who's there?\"", ooze_hub(), {"speaker": 0, "patience": -1}),
    5305: ("No. There's nothing to save - not a body, not anything a healer could put back together. What's holding Dannel "
           "together is the cold of the pools and his own stubbornness, and both are wearing thin. You could end it. Or "
           "leave him to it. That's all.", ooze_hub(), {"speaker": 0, "sets": "no_cure"}),
    5306: ('The face is quiet for a long time. "...No, sir. I don\'t. I\'m so tired of keeping talking." It looks at the '
           'black shapes in the water. "But them - if you end me, you end them too. And they never said they wanted that. '
           'Nobody asked them anything, did they. Not ever."', [
               ("(End it. As quickly as you can.)", "", 0, 5307, 5307, ""),
               ("(Leave them in peace - and take the ledger, so whoever did this answers for it.)", "", 0, 5311, 5311, "",
                need("ledger")),
               ("(Step back.)", "", 0, 5301, 5301, ""),
           ], {"emote": SHY}),
    5307: ("\"Thank you, sir,\" Dannel says, and the red shape goes still in the water so you can reach it. The black "
           "ones don't understand. They come anyway.", [("(Do it.)", "", 0, AMBUSH, AMBUSH, "")], {"emote": KNEEL}),
    5308: ("You read it aloud: the counter-draught - salt, ash and the silver from the still, poured into the pool. You "
           "find the silver in the wreck; the pools take it with a sound like a breath let out. The black oozes thin to "
           "water. Dannel's face holds a little longer than the rest. \"...Tell them in Menethil,\" he says, \"that "
           "Dannel kept talking.\" Then there are only pools.", [("(I will.)", "", 0, PEACE, PEACE, "")],
           {"speaker": 0, "leaves": "0"}),
    5309: ("The tonic was magic, wound tight through every drop of them - a crude working, a binding of flesh to water. "
           "You find the end of it and pull. It comes apart all at once. The oozes collapse into the pools with a sigh, "
           "and Dannel's last word, before his face goes, sounds a great deal like 'thanks'.",
           [("(Rest.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    5310: ("You keep your voice low and kind, and you keep him talking - about Menethil, the docks, his sister's boy - "
           "and all the while you back away, step by step. Dannel holds the black ones still with something like a hand. "
           "\"Mind the glass, sir,\" is the last thing he says, and he sinks back under.",
           [("(Goodbye, Dannel.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    5311: ("You wrap the ledger in oilcloth. \"Show them,\" Dannel says. \"Show them what a silver a day bought.\" The "
           "oozes settle back into the shallows, and you leave them the only thing anyone ever gave them for free: to be "
           "let alone.", [("(Go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    5390: ("Dannel's face smears and does not come back. What's left of him rises out of the pool with the others, and "
           "there's nobody in there any more to say sorry.", [("(No choice now.)", "", 0, FIGHT, FIGHT, "")],
           {"speaker": 0}),

    # ---------------------------------------------------------------------------------------------- 59 The Drowned Crew
    5901: ("The wreck lies tilted on the mud flats, and the deck is crowded with the dead. A drowned marine stands at the "
           "mainmast with a rusted sabre held point-down like a judge's staff. Two sailors flank him. From the yardarm "
           "hangs a noose, and under it, on a barrel, stands a sailor you can see the sky through, hands bound. \"This "
           "court-martial is in session,\" the marine says, water pouring from his mouth. \"The accused, boatswain Wendel "
           "Hask, is charged with putting this ship on the rocks. The witness will approach.\" He means you.",
           court_hub(), {"emote": POINT}),
    5902: ('"Hask had the wheel. Clear night, good wind, and he ran her straight onto the reef like he meant it. Forty '
           'souls." The marine\'s sabre taps the deck. "We hang him every night at eight bells. Every night he comes back. '
           'Every night we hang him again. Until justice is done." The ghost on the barrel doesn\'t look up.', court_hub(),
           {"emote": TALK, "sets": "charge"}),
    5903: ("Hask won't look at the court. He keeps looking at the binnacle - the compass housing by the wheel - and "
           "every time he does, his mouth works, as if there's something he's tried to say every night for years and "
           "nobody has ever let him finish.", court_hub(), {"speaker": 0, "sets": "hask"}),
    5904: ('"The witness will confine himself to the questions of the court!" The sabre bangs on the deck, and the two '
           'sailors close in a step.', court_hub(), {"emote": NO, "patience": -1}),
    5905: ("While they argue, you get a look at the binnacle. The brass is crusted, but the glass is whole - and tucked "
           "up underneath, where no helmsman would ever look, a black lump of lodestone, wedged in tight. A compass by a "
           "lodestone points wherever the lodestone tells it. Somebody wanted this ship on the reef, and it wasn't the "
           "man at the wheel.", court_hub(), {"speaker": 0, "sets": "compass"}),
    5906: ("You pry the lodestone out from under the binnacle and hold it up. The compass needle swings, and swings, and "
           "settles - forty degrees off from where it pointed a moment before. The court goes silent. The marine looks at "
           "the stone for a very long time. \"...Then he steered true,\" he says at last. \"He steered true, and we hanged "
           "him.\" The noose falls slack. Wendel Hask lifts his head, and smiles, and is gone - and the court, one by one, "
           "goes with him.", [("(Court is dismissed.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    5907: ("Four notes, a bit flat, the way the music-box played them. A sailor takes up the fifth note without "
           "thinking. Then the other. Then the marine, despite himself, in a deep cracked bass - and the whole drowned "
           "crew is singing, the old work-song, the one they sang hauling up anchor. Halfway through, the noose falls "
           "slack and nobody notices. When the song ends, the deck is empty.", [("(Hum the last line.)", "", 0, PEACE, PEACE, "")],
           {"speaker": 0, "leaves": "0"}),
    5908: ("The marine falters. \"The Articles...\" A court-martial sits by the captain's warrant, and the captain sits "
           "at its head - and he isn't here. Up the shore you can just hear him, calling names into the wind. \"He never "
           "convened us,\" the marine says slowly. \"We convened ourselves.\"", [
               ("Then this court has no right to hang anyone. Adjourn it.", "Persuasion", 13, 5909, 5904, "", ONCE),
               ("(Look at the wheel and the binnacle while they argue.)", "Investigation", 13, 5905, 5904, "", ONCE),
               ("Attack.", "", 0, FIGHT, FIGHT, ""),
           ], {"speaker": 0, "sets": "no_warrant"}),
    5909: ("The marine looks at the noose, and the barrel, and the man on it, for a long time. Then he reverses the sabre "
           "and drives it into the deck. \"This court is adjourned,\" he says, \"until the captain sits.\" The captain "
           "never will. The sailors cut Hask down. The dead stand about the deck a while, lost without a job to do, and "
           "then the light goes through them, and they're gone.", [("(Leave them their peace.)", "", 0, PEACE, PEACE, "")],
           {"speaker": 0, "leaves": "0"}),
    5990: ('"CONTEMPT!" The marine\'s sabre comes up. "The witness is found in contempt of this court - string him up '
           'beside the accused!"', [("(Not today.)", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
})

# the story: what these scenes do to the shared world
for _n in (5308, 5309, 5310, 5311):
    story_on(DIALOGUE, _n, "lean+1")                           # Dannel let go, or let be
for _n in (5906, 5907, 5909):
    story_on(DIALOGUE, _n, "lean+1")                           # Wendel Hask cut down at last

# ---- the quests (tools/quests_wetlands.py): how each scene ended, for the Journal
for _n, _f in [
        (5103, "gobbler_gone"), (5105, "gobbler_gone"), (5107, "gobbler_gone"),
        (5106, "gobbler_fed"), (5108, "gobbler_fed"),
        (5603, "mosshide_scattered"), (5604, "mosshide_scattered"), (5606, "mosshide_scattered"),
        (5607, "mosshide_scattered"),
        (6103, "gnawbone_cursed"), (6105, "gnawbone_wrestled"), (6106, "gnawbone_fooled"), (6107, "gnawbone_great_bone"),
        (5905, "lodestone_seen"), (5906, "lodestone_seen,hask_cleared"), (5907, "crew_sang"), (5909, "court_adjourned"),
        (6003, "roll_answered"), (6005, "captain_relieved"), (6006, "eight_bells"),
        (5308, "dannel_cured"), (5309, "dannel_unbound"), (5310, "dannel_left"), (5311, "ledger_taken")]:
    story_on(DIALOGUE, _n, _f)
