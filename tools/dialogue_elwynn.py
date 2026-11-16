"""Elwynn Forest's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

191 Narg the Taskmaster        Fargodeep's kobold boss, who wants his candles and fears what's below (talk)
193 Gruff Swiftbite's Pack     a Riverpaw pack leader who'd rather not die for Hogger (talk)
196 The Crystal Lake Tidecaller  murlocs come up the stream, wary and hungry (talk; free way out)
197 Morgaine the Sly           a Defias spymistress running the roads round Goldshire (talk)
199 The Rogue Wizards          spell-sellers who left the Tower of Azora, their magic going wrong (talk)
204 Garrick Padfoot            a Defias holding Northshire's vineyard - and its vintner's daughter's wages (talk)
Treats in tools/treats_elwynn.py feed in as "found:<flag>" clues: big_candle (191), riverpaw_totem (193),
murloc_charm (196), defias_orders (197), azora_seal (199), vineyard_deed (204).
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    191: {"patience": 2, "snap": 19190, "meter": "Candle"},
    193: {"patience": 3, "snap": 19390},
    196: {"patience": 3, "snap": 19690, "meter": "Wariness"},
    197: {"patience": 2, "snap": 19790},
    199: {"patience": 3, "snap": 19990},
    204: {"patience": 2, "snap": 20490},
}
START = {
    191: (19101, "Fargodeep's foreman's ledge is empty. A stub of candle burns there, on its own."),
    193: (19301, "The gnoll camp at the forest's edge is cold. Paw-prints lead away west."),
    196: (19601, "The stream mouth is quiet. A ring of pebbles on the bank, carefully arranged."),
    197: (19701, "The Defias lookout post is empty. Somebody left in a hurry, and tidily."),
    199: (19901, "The rogue wizards' camp is struck. A scorch mark where their circle was."),
    204: (20401, "The vineyard is quiet. The vines have been tied up properly, for once."),
}


# ------------------------------------------------------------------ 191 Narg the Taskmaster
def narg_hub():
    return [
        ("(Watch the miners while Narg shouts.)", "Insight", 13, 19102, 19103, "", ONCE),
        ("Something's down there that scares you more than I do. Let me deal with it - and you stay out of the "
         "farms.", "Persuasion", 14, 19104, 19105, "", need("deep", once=True)),
        ("(Hold out the great candle you found - a real one, fat and new.)", "", 0, 19106, 19106, "",
         need("found:big_candle", once=True)),
        ("YOU take MY candle? No. I take YOURS.", "Intimidation", 15, 19107, 19105, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the kobolds to their digging.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 193 Gruff Swiftbite's Pack
def gruff_hub():
    return [
        ("(Look the pack over.)", "Perception", 12, 19302, 19303, "", ONCE),
        ("Hogger takes the meat and leaves you the bones. Go west, where the hunting's good, and stop dying for him.",
         "Persuasion", 15, 19304, 19305, "", need("hungry", once=True)),
        ("(Hold up the Riverpaw totem you found - the old one, the pack's own.)", "", 0, 19306, 19306, "",
         need("found:riverpaw_totem", once=True)),
        ("(Show your teeth, the way a pack leader does - and don't blink first.)", "Intimidation", 14, 19307, 19305,
         "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away slowly.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 196 The Crystal Lake Tidecaller
def tide_hub():
    return [
        ("(Watch what they're doing at the stream mouth.)", "", 0, 19602, 19602, "", ONCE),
        ("(Set down food from your pack, and step back.)", "", 0, 19603, 19603, "", need("starving", once=True)),
        ("(Show the tidecaller the fin-charm you found.)", "", 0, 19604, 19604, "", need("found:murloc_charm", once=True)),
        ("(Gurgle back at them, the way a big murloc chief would.)", "Deception", 14, 19605, 19606, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 197 Morgaine the Sly
def morgaine_hub():
    return [
        ("(Watch her while she talks.)", "Insight", 14, 19702, 19703, "", ONCE),
        ("The Brotherhood will hang you for what you've been skimming. Unless you're gone before they find out.",
         "Deception", 14, 19704, 19705, "", need("skimming", once=True)),
        ("(Hand her the Brotherhood orders you found - with her name in them.)", "", 0, 19706, 19706, "",
         need("found:defias_orders", once=True)),
        ("(Spot which of her lookouts is really in charge.)", "Perception", 15, 19707, 19705, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Keep walking.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 199 The Rogue Wizards
def wizard_hub():
    return [
        ("(Look at the circle they're working in.)", "Investigation", 13, 19902, 19903, "", ONCE),
        ("That circle's going to take your hands off. Go back to Azora and ask Theocritus to fix it - he will.",
         "Persuasion", 14, 19904, 19905, "", need("unstable", once=True)),
        ("(Show them the seal of the Tower of Azora you found.)", "", 0, 19906, 19906, "",
         need("found:azora_seal", once=True)),
        ("(Close the broken ward-line for them before it blows.)", "Arcana", 15, 19907, 19905, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their spells.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 204 Garrick Padfoot
def garrick_hub():
    return [
        ("(Look around the vineyard.)", "Perception", 13, 20402, 20403, "", ONCE),
        ("The Abbey knows you're here, Garrick. The Marshal's on his way up the valley right now.", "Deception", 15,
         20404, 20405, "", need("abbey", once=True)),
        ("(Show him the vineyard's deed you found - the real one.)", "", 0, 20406, 20406, "",
         need("found:vineyard_deed", once=True)),
        ("(Walk straight up to him, close enough to count his teeth.)", "Intimidation", 14, 20407, 20405, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the vineyard.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 191 Narg the Taskmaster
    19101: ("At the mouth of Fargodeep Mine, on a ledge above the cart-track, a big kobold with a whip and a candle on "
            "his head is screaming at two miners hauling ore. He sees you and points the whip. / \"YOU! You no take "
            "candle! Narg see you looking at candle! Nobody take Narg's candle!\"", narg_hub(),
            {"speaker": 1, "emote": POINT}),
    19102: ("The miners aren't working because Narg shouts. They keep glancing back down the shaft, into the dark, "
            "and every so often a sound comes up out of it - a long, low scraping, like something very big turning "
            "over in its sleep. They've dug too deep. Narg's shouting because he's scared too.",
            narg_hub(), narr(sets="deep")),
    19103: ("Kobolds, a cart, and a lot of shouting. The candle wobbles.", narg_hub(), narr(patience=-1)),
    19104: ("Narg goes quiet. The miners look at him. \"...Big thing,\" Narg says at last, much smaller. \"Big thing "
            "below. Eat Grik. Eat Tobb.\" He sniffs. \"You go. You fight big thing. Narg keep kobolds in mine. No "
            "farms.\" He holds out a grubby paw to shake. It's the most solemn thing you've ever seen.",
            [("Deal.", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    19105: ("\"NO! Lies! You want CANDLE!\" Narg cracks the whip.", narg_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    19106: ("Narg's eyes go huge. It's a proper candle - fat, white, Goldshire-made, the kind kobolds dream about. "
            "He takes it with both paws as if it were a crown. \"...For Narg?\" You nod. The miners crowd round to "
            "look. Nobody cares about the farms any more. Nobody cares about anything but the candle.",
            [("(Leave them admiring it.)", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    19107: ("You reach for his candle. Narg shrieks, clutches it to his head with both paws, and bolts down the "
            "shaft, and his miners go after him, and the farms of the Fargodeep road have a quiet night.",
            [("Huh.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19190: ("\"CANDLE THIEF!\" Narg shrieks, and the miners come at you with picks.",
            [("I never wanted your candle.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 193 Gruff Swiftbite's Pack
    19301: ("At the forest's western edge, a gnoll camp: hides on poles, a cold firepit, and three Riverpaw gnolls "
            "who come up snarling. The biggest, grey-muzzled, holds the others back with one paw. / \"Man-thing. "
            "This Hogger's forest. You go now, or Gruff tells Hogger, and Hogger eats you.\"", gruff_hub(),
            {"speaker": 1, "emote": ROAR}),
    19302: ("They're thin. All three of them - ribs showing through the fur, the runts worst of all. There's a fresh "
            "kill hanging in the camp, but it's untouched, and it's marked with Hogger's sign: his. The pack hunts; "
            "Hogger eats; the pack starves. Gruff keeps looking at the kill.", gruff_hub(), narr(sets="hungry")),
    19303: ("Three gnolls with spears. None of them blinks.", gruff_hub(), narr(patience=-1)),
    19304: ("Gruff looks at the kill for a long time. Then he takes it down, and tears it in three, and gives the "
            "biggest pieces to the runts. \"...West,\" he says. \"Westfall. Good hunting, no Hogger.\" He picks up his "
            "spear. \"You tell Hogger Gruff gone. Tell him Gruff say: eat your own bones.\" The pack goes.",
            [("I'll tell him.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19305: ("\"Man-thing talks too much,\" Gruff growls, and lets go of the runts.",
            gruff_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    19306: ("It's the old totem - the skull and feathers the Riverpaw carried before Hogger came, the one Hogger threw "
            "in the river. Gruff drops his spear. The runts whine and crowd round it. \"Old pack,\" Gruff says, very "
            "softly. \"Before Hogger.\" He takes it from you, and holds it high, and the three of them go off into the "
            "trees together, singing - if gnolls can be said to sing.", [("(Watch them go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    19307: ("You show your teeth and hold his eye, and hold it, and hold it - and Gruff looks away first. The runts "
            "see it. In gnoll terms you've just won the argument, and possibly the pack. Gruff grumbles something and "
            "leads them off into the forest, west, away from the farms.", [("Good dog.", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    19390: ("\"Enough talk! Hogger's forest!\" The pack attacks.", [("Here they come.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 196 The Crystal Lake Tidecaller
    19601: ("Where the stream runs out of Crystal Lake, three murlocs have come up onto the bank. Two crouch over "
            "the water with spears; the third, taller, with shells braided into its fins, raises a staff of driftwood "
            "and gurgles at you, very loudly. / \"MRRRGLL! Mrgl mrgl - NRGLLL!\"", tide_hub(),
            {"speaker": 1, "emote": EXCLAIM}),
    19602: ("They're fishing. Badly. The stream's fished out - there's a dead weir of farmers' nets across it lower "
            "down - and the two with spears are thin as reeds. The tidecaller is shouting at you, but it keeps looking "
            "at your pack. It can smell your food from here.", tide_hub(), narr(sets="starving")),
    19603: ("You set out what you have on a flat stone and step well back. For a long moment nothing happens. Then "
            "the smallest murloc darts in, grabs, and darts back - and then all three are eating, and gurgling, "
            "and the tidecaller makes a sound at you that is very nearly polite. When they go back into the lake, "
            "they leave a ring of pretty pebbles on the bank, for you.", [("(Wave.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    19604: ("The tidecaller freezes. Then it throws back its head and makes a noise like a kettle - delight, you "
            "think - and snatches the charm and presses it to its forehead, and the others bow. Whatever it is, it "
            "matters to them more than the stream. They take it back down into the lake, and you never see them on "
            "the bank again.", [("(Bow back.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19605: ("You puff up, and gurgle, as deep and wet and rude as you can manage. The murlocs stare. Then the "
            "tidecaller gurgles back - and you answer - and it goes on for some time - and finally it lowers its "
            "staff and leads the others back into the lake, looking over its shoulder at you with something like "
            "respect.", [("Mrgl.", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    19606: ("Whatever you just said in Murloc, it wasn't good. The spears come up.",
            tide_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    19690: ("\"MRRRAAAGL!\" The tidecaller points its staff, and the spears come at you.",
            [("Mrgl yourself.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 197 Morgaine the Sly
    19701: ("At a bend in the road above Goldshire, a woman in a red bandana sits on a fence-rail, swinging her boots, "
            "while two lookouts lounge nearby with crossbows. She smiles like a cat. / \"Well now. Another traveller "
            "on the Brotherhood's road. There's a toll, of course. But you look interesting. Interesting people pay "
            "in other ways.\"", morgaine_hub(), {"speaker": 1}),
    19702: ("She's good - easy, charming, dangerous. But her purse is too heavy for a road-toll collector's, and her "
            "boots are new Stormwind leather, and when she speaks of 'the Brotherhood' her mouth twists. She's "
            "skimming. A lot. And she's afraid of the day VanCleef counts the takings.", morgaine_hub(),
            narr(sets="skimming")),
    19703: ("A pretty smile and two crossbows.", morgaine_hub(), narr(patience=-1)),
    19704: ("The smile freezes. For a second she looks at her lookouts, wondering how much they've heard. \"...You're "
            "bluffing,\" she says. Then: \"But I wasn't planning on staying in Elwynn forever.\" She hops off the "
            "fence and goes, fast, with her heavy purse - and her lookouts go after her, shouting for their share.",
            [("Bye.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19705: ("\"And here I thought you were interesting.\" She snaps her fingers. The crossbows come up.",
            morgaine_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    19706: ("She reads the orders - VanCleef's own hand, a list of collectors to be 'retired' for theft, her name the "
            "first on it - and laughs, not happily. \"Well. That settles it.\" She tears the paper up and lets it blow "
            "away. \"Tell anyone who asks that Morgaine the Sly went to Booty Bay and took up knitting.\" She's gone "
            "before you can answer, and her lookouts are too confused to follow.",
            [("Enjoy the knitting.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19707: ("You look past her, to the older lookout who hasn't said a word - the one Morgaine keeps glancing at - "
            "and you address him instead. He grins, and nods, and makes a sign. \"Let 'em through, Morgaine. "
            "Brotherhood's got bigger fish.\" She glares, but she lets you go - and that night the post is "
            "abandoned.", [("Thank you.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19790: ("\"Shame,\" says Morgaine, and the crossbows fire.", [("Here we go.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 199 The Rogue Wizards
    19901: ("In a clearing south of the river, two Defias in mage's robes are working over a circle of stones. The "
            "air above it shimmers and crackles, and frost keeps forming on the grass. One looks up, irritated. / "
            "\"We're not open for business. Come back tomorrow. Or don't. Spells for hire - fair rates - but not "
            "today.\"", wizard_hub(), {"speaker": 1}),
    19902: ("The circle's wrong. One of the ward-stones has cracked, and the power that should be going round is "
            "leaking out of the gap - that's the frost. Every time they cast, it gets worse. The younger wizard's "
            "fingertips are already white with frostbite. They learned at Azora, and left before they'd finished "
            "learning.", wizard_hub(), narr(sets="unstable")),
    19903: ("Stones in a ring. Something hums. They want you gone.", wizard_hub(), narr(patience=-1)),
    19904: ("The younger one looks at her hands, and then at her partner. \"...He would,\" she says. \"Theocritus "
            "always said we'd come crawling back.\" The elder sighs. \"Better crawling than handless.\" They kick the "
            "stones apart and set off down the road toward the Tower, arguing all the way.",
            [("Good luck.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19905: ("\"Everyone's an expert,\" snaps the elder, and frost runs up his staff.",
            wizard_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    19906: ("They know the seal - every apprentice at Azora does. Theocritus's own, and with it a pardon, unsealed, "
            "never sent: 'Come home. All is forgiven. Bring the good teapot.' The elder reads it twice and sits down "
            "on a ward-stone. \"The teapot,\" he says faintly. \"He remembered the teapot.\" They pack up that hour.",
            [("(Hand them the seal.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19907: ("You kneel and set the cracked stone right, and trace the broken line closed. The shimmer steadies; the "
            "frost melts. The two wizards stare at you. \"Where did you study?\" the elder demands. You don't answer. "
            "He grumbles, but he packs up the circle and leaves the road alone after that.",
            [("(Dust off your hands.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    19990: ("\"Fine. Free sample.\" The air goes white with frost.", [("Here we go.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 204 Garrick Padfoot
    20401: ("In the vineyard below Northshire Abbey, a lanky man in a red bandana is sitting on a wine barrel, eating "
            "grapes, while two thugs pull the vines about. He waves a bunch at you. / \"Garrick Padfoot, proprietor. "
            "Brotherhood property now, this. Tasting's free. Everything else costs.\"", garrick_hub(), {"speaker": 1}),
    20402: ("The vines are being ruined, not harvested. And up the valley, through the trees, you can see the Abbey's "
            "bell-tower - close enough that a shout would carry. Garrick keeps one eye on it. He's set up camp in "
            "sight of the Abbey's walls, and he knows exactly how bad an idea that is.", garrick_hub(),
            narr(sets="abbey")),
    20403: ("Grapes, barrels, and a man who thinks he's funny.", garrick_hub(), narr(patience=-1)),
    20404: ("Garrick stops chewing. He looks at the bell-tower. \"...The Marshal,\" he says. \"McBride.\" He spits out "
            "the grapes. \"Lads. Lads! We're leaving.\" They go, at a run, and leave the barrel and the grapes behind.",
            [("(Help yourself to a grape.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20405: ("\"I think that's enough free tasting,\" says Garrick, and drops off the barrel.",
            garrick_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    20406: ("It's the vineyard's deed, under the Abbey's seal, made over to the old vintner's daughter - the girl the "
            "Brotherhood told she'd lost it. Garrick reads it and his ears go red. \"She said it was hers. I told the "
            "lads she was lying.\" He gets up. \"...I'm a thief. I'm not a thief of orphans.\" He takes his thugs and "
            "goes.", [("(Keep the deed for her.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20407: ("You walk right up to him, close, and say nothing at all. Garrick stops smiling. His thugs stop pulling "
            "vines. \"...Right,\" he says. \"Right. Harvest's over, lads.\"", [("It is.", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    20490: ("\"Tasting's over.\" Garrick draws, and his thugs come at you.", [("Come on.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 19701, wager('Cards, then. One hand of twenty-one - my silver against your road.', "cards", 800, 19771, 19772))
DIALOGUE.update({
    19771: ('She stares at your hand, and for once she isn\'t smiling. Then she laughs, delighted. "Oh, I like you. Nobody beats me at my own game." She waves the lookouts back. "Go on, interesting person. The road\'s yours."', [
        ("(Tip your hat and go.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),
    19772: ('"Ah, the house always wins." She tucks your silver into her boot. "Again? Or shall my friends search you for the rest?"', [
        pay('(Pay the toll and be done with her.)', 800, SOUR),
        wager('Again. Double or nothing.', "cards", 1600, 19771, 19773, ONCE),
        ('Let them try.', "", 0, FIGHT, FIGHT, ""),
        ('(Keep walking, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    19773: ('"You really should stop playing with me, darling." The crossbows come up. "Pay, or my friends start searching."', [
        pay('(Pay the toll.)', 800, SOUR),
        ('Let them try.', "", 0, FIGHT, FIGHT, ""),
        ('(Keep walking.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Lady of Stormwind (tools/story.py, thread "lady")
from dialogue_defs import story_on as _story  # noqa: E402
_story(DIALOGUE, 19704, "morgaine_fled,rep:syndicate-1")
_story(DIALOGUE, 19706, "morgaine_retired,rep:syndicate-1")
_story(DIALOGUE, 19771, "morgaine_likes_you,rep:syndicate+1")


# ---- the story: the Stonemasons' Due (tools/story.py, thread "masons")
from dialogue_defs import story_on as _story23  # noqa: E402
_story23(DIALOGUE, 20404, "garrick_fled")
_story23(DIALOGUE, 20406, "vineyard_returned,garrick_fled,rep:stormwind+1,lean+1")
_story23(DIALOGUE, 20407, "garrick_fled")
_story23(DIALOGUE, 19904, "wizards_home")
_story23(DIALOGUE, 19906, "wizards_home,lean+1")
_story23(DIALOGUE, 19907, "wizards_impressed")
_story23(DIALOGUE, 19104, "narg_deal")
_story23(DIALOGUE, 19106, "narg_friend,narg_deal,lean+1")
_story23(DIALOGUE, 19107, "narg_fled")
