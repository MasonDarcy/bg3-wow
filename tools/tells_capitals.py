"""SPOILERS. The tells for the Horde capitals' scenes - the Undercity, Thunder Bluff, Orgrimmar (dialogue_defs.retell;
DndDialogue.cpp ReadTheScene) - see tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # ================================================================ the Undercity
    retell(dialogue, settings, 206, [
        (0, "Frost creeps from his feet across the stones toward you."),
        (13, "Chalk sketches of Dalaran's skyline cover the wall, drawn over and over, each one a little less sure. He "
             "remembers, and he is trying very hard not to.", "dalaran"),
        (15, "Dalaran on the walls - and a cracked Kirin Tor brooch under a stone. He was proud of his order once. Scorn "
             "would only feed the frost; respect, of the old kind, might thaw it.", "dalaran,proud"),
    ], fits=[("Antonidas would weep", "dalaran"), ("(Answer his frost with a duel", "proud"), ("(Hand him the journal", None)],
        traps=[("Dalaran is rubble, Bethor. Nobody remembers you.",
                "\"Nobody,\" he agrees, very quietly, and the frost on the stones climbs to your knees.", "back")])
    retell(dialogue, settings, 208, [
        (0, "The agents keep their sleeves pulled down."),
        (13, "One agent's cuff rides up: the grey skin of his wrist is blistered green in neat rows - needle marks. The "
             "other scratches at hers when she thinks nobody's looking. Someone has been testing on them.", "scars"),
    ], fits=[("The Apothecaries are testing their plague on you.", "scars"), ("(Show him the Apothecarium's orders", None)])
    retell(dialogue, settings, 209, [
        (0, "He's grey-faced, like the Forsaken."),
        (12, "The grey on his face is powder, streaking where he sweats - and he breathes, when he forgets not to. A living "
             "man, in this city, alone.", "breath"),
    ], fits=[("You're no Forsaken.", "breath"), ("(Show him the black coin", None)],
        traps=[("(Shout for the guards: there's a living spy here!)",
                "The shout echoes off the canals - and every head on the bank ring turns, and the first thing they see is "
                "you, breathing. Gant is already gone. You are not.", FIGHT)],
        checks=[("What does Ravenholdt want down here?", "Persuasion", 11,
                 "\"Ravenholdt?\" He tests the knife's edge on his thumb. \"Never heard of it.\"")])
    retell(dialogue, settings, 212, [
        (0, "He smiles with far too many teeth."),
        (13, "Every time he says the queen's name his claws curl - not in fear: in appetite. Whatever he offers, he means "
             "to take the city when she falls, and loose ends come first.", "lies"),
        (15, "Appetite, and a plan for loose ends - and one name makes his smile falter: his brother's. He fears his own "
             "kind more than he fears her.", "lies,brother"),
    ], fits=[("You'd turn on her the moment she fell", "brother"), ("(Show him the letter you found", None)])
    retell(dialogue, settings, 214, [
        (0, "His quill hovers over the page."),
        (12, "Upside down, the open page shows a red line through a third of the names, and the same note in the margin, "
             "again and again: 'requisitioned, Apothecarium'.", "gaps"),
    ], fits=[("Your census is three hundred names short", "gaps"), ("(Hand him the stamped census page", None)],
        traps=[("Write it down: alive, and proud of it.",
                "\"ALIVE?\" His quill snaps. \"Most irregular! Most IRREGULAR! Guards!\"", "back")])
    retell(dialogue, settings, 217, [
        (0, "Nobody reaches for a weapon."),
        (12, "Three candle stubs, and a little marker by each: a schoolhouse slate, a gravedigger's spade, a lamplighter's "
             "hook. They're mourning who they were.", "mourning"),
    ], fits=[("(Sit down with them, and listen.)", None), ("(Show them the locket", None),
             ("(Tell them about Lordaeron", "mourning")],
        traps=[("The queen's right. You should forget all that.",
                "The woman flinches as if you'd struck her. The big man's hand closes on his shovel.", "back")],
        checks=[("Who are you mourning?", "Insight", 11,
                 "\"Nobody,\" says the woman, too quickly, and shields the candles with her hands.")])
    retell(dialogue, settings, 218, [
        (0, "The vats bubble. The assistants freeze at their stations."),
        (12, "The formula is pinned up by the vats like a cook's recipe - and the binding agent's steps are copied out of "
             "order. As written, this plague would spread to the dead as happily as the living.", "flaw"),
    ], fits=[("Your binding agent is wrong.", "flaw"), ("(Show him the page of the formula", None)],
        traps=[("Show me how it works, Master Apothecary. I could use a plague of my own.",
                "\"A fellow enthusiast!\" Faranell beams. \"How lovely. Zinge - fetch a fresh subject.\" He looks at you. "
                "\"Ah. Never mind. One has arrived.\"", "back")])
    retell(dialogue, settings, 221, [
        (0, "She sings in Thalassian, slow and sad."),
        (13, "She breaks off every time before the second verse, as if she can't bear to reach it. She's singing for "
             "someone, not to the queen.", "grief"),
        (15, "She can't reach the second verse - and a ranger's ribbon-tie is still knotted in her floating hair. She was "
             "a Farstrider, once, before she was this.", "grief"),
    ], fits=[("(Take up the song where she left it", "grief"), ("(Hold out the blue ribbon", None)],
        traps=[("Sing louder, then. For your queen.",
                "The song rises to a shriek, and the stones crack with frost.", "back")])

    # ================================================================ Thunder Bluff
    retell(dialogue, settings, 224, [
        (0, "Her hand rests near the big iron ladle."),
        (12, "She keeps glancing at the spear propped by her door as if it offends her. She doesn't want this war - and "
             "the fire, she said, doesn't ask who you are.", "rumour"),
    ], fits=[("We're not here to burn anything.", None), ("(Show her the little carved hearthstone", None),
             ("(Tell her honestly why you came", "rumour")],
        checks=[("Why is everyone on the rise carrying a spear?", "Insight", 11,
                 "\"Ask the chieftain,\" says Pala, and stirs the kettle, and says nothing more.")])
    retell(dialogue, settings, 225, [
        (0, "He won't stop hammering."),
        (12, "The order nailed by his anvil is sealed with a black totem - the Grimtotem mark - not the Bloodhoof bull. "
             "Cairne never signed it.", "seal"),
    ], fits=[("That's Magatha's seal", "seal"), ("(Hand him the old forge hammer", None)],
        traps=[("These spearheads are poor work, smith.",
                "Clang. \"Talk, talk.\" The hammer comes up, and it isn't pointed at the anvil.", "back")])
    retell(dialogue, settings, 227, [
        (0, "She has an arrow nocked before you've said a word."),
        (12, "Every pole is hung full of trophies but one, in the place of honour, bare but for a faded tag: 'the white "
             "plainstrider'. She's hunted it her whole life.", "stag"),
    ], fits=[("I've seen your white plainstrider's tracks", "stag"), ("(Hold out the white feather", None)],
        traps=[("I'll hunt your plainstrider for you, and bring you its tail.",
                "\"MY hunt,\" Hesuwa says, and the bowstring creaks all the way back.", "back")])
    retell(dialogue, settings, 229, [
        (0, "She keeps herself between you and one flask."),
        (12, "One dark green flask is labelled in an Apothecary's neat hand: 'to be applied to the blade - for the Elder "
             "Crone, to her order'. She's terrified of being caught with it.", "poison"),
    ], fits=[("That brew is for Cairne's runespear.", "poison"), ("(Hand her the sealed letter", None)],
        traps=[("Hand me that green flask. Now.",
                "\"No - NO!\" She snatches it up and holds it out at arm's length toward you, unstoppered, and the fumes "
                "sting your eyes.", "back")])
    retell(dialogue, settings, 230, [
        (0, "He leans on his staff, unhurried."),
        (12, "He looks up at the chieftain's lodge with sorrow, not anger. He doesn't believe a word of this war, and he's "
             "tired of arguing it alone.", "doubt"),
    ], fits=[("Then help us end this", None), ("(Give him the seed", None), ("You don't believe a word", "doubt")],
        traps=[("Tell Cairne to call off his war, druid - or we'll make him.",
                "\"Make him.\" The old druid's eyes narrow, and the leaves in his antlers rustle without any wind.",
                "back")],
        checks=[("What troubles the Arch Druid?", "Persuasion", 11,
                 "\"Many things,\" he says, and nothing more. The wind keeps its own counsel.")])
    retell(dialogue, settings, 231, [
        (0, "The shaman's smile is too pleasant."),
        (12, "The shaman's fingertips are stained a dull yellow-green - deathcap and nightshade, boiled down. And the "
             "younger clansman keeps looking at the well, and he doesn't like it at all.", "poison,doubter"),
    ], fits=[("(To the younger brute:) Cairne fed", "doubter"), ("I know what's in the gourd.", "poison")])
    retell(dialogue, settings, 232, [
        (0, "She smiles at you. It isn't nice."),
        (13, "While she talks, she tucks a small green vial deeper into her sleeve - the same green as the Apothecaries' "
             "brews. Whatever's in it, she doesn't want it seen.", "vial"),
    ], fits=[("That vial in your sleeve is for Cairne.", "vial"), ("(Show her the Grimtotem war-ledger", None)],
        traps=[("Your war is wise, Elder. The Alliance IS coming.",
                "Magatha cackles until she coughs. \"Of course it is, child. Of COURSE it is.\" She leans closer. \"And "
                "here you are - the first of it.\"", "back")])
    retell(dialogue, settings, 234, [
        (0, "His hand is tight on his mace."),
        (12, "Every time he mentions Magatha his jaw tightens. He doesn't believe in this war; he's trying to, for his "
             "father's sake, and he'd never hear a word against his father.", "doubt"),
    ], fits=[("Your father was lied to.", "doubt"), ("(Hand him the little kodo carving", None)],
        traps=[("Your father's a fool to listen to that crone.",
                "\"I've heard enough.\" Baine's hand goes to the drumsticks at his belt.", "back")])

    # ================================================================ Orgrimmar
    retell(dialogue, settings, 238, [
        (0, "Old banners, and older trophies."),
        (12, "He keeps glancing toward Grommash Hold. Everyone he fought beside went on there, and he was left minding a "
             "gate. He wants, badly, to matter again.", "vain"),
    ], fits=[("Your Warchief's guard stands in the hold", "vain"), ("(Hand him the old campaign medal", None)],
        traps=[("Go home and rest, old orc. Your war's over.",
                "\"OVER?\" Runthak's greatsword is out before the word has finished echoing. \"FIGHT ME, and see!\"",
                FIGHT)])
    retell(dialogue, settings, 239, [
        (0, "Small faces peer out round her legs."),
        (12, "Every one of those children lost their parents to a war. She'll die in that doorway before anyone passes - "
             "and she'd sooner close the door than fight.", "orphans"),
    ], fits=[("We're not here for the children.", None), ("(Hold out the little rag doll", None),
             ("(Crouch down to the children", "orphans")],
        traps=[("Step aside, matron. We're only passing through.",
                "\"Passing THROUGH,\" she says, and the rolling pin comes up. \"Through my door. With my children behind "
                "it.\"", "back")],
        checks=[("Why are you standing in the door like that?", "Insight", 11,
                 "\"Because I am,\" says the matron, and doesn't move an inch.")])
    retell(dialogue, settings, 240, [
        (0, "His eyes are a little too bright."),
        (12, "Behind a cloth at the back of the stall: felblood, soul-ash, demon salt - and the mark of a flaming sword, "
             "half-sanded off the panel. And Kor'kron patrols pass the mouth of the Cleft every few minutes.", "fel"),
    ], fits=[("Felblood, soul-ash and demon salt.", "fel"), ("(Lay the Burning Blade sigil", None)],
        traps=[("I'll take a jar of that felblood at the back.",
                "Neeru's smile doesn't move, but his eyes do - to the Kor'kron at the Cleft's mouth, and back. \"Neeru "
                "sells HERBS,\" he says loudly. His hands begin to glow.", "back")])
    retell(dialogue, settings, 242, [
        (0, "The thug with the pliers shouts every question."),
        (12, "Fresh ink on the pliers-thug's hands - Kor'kron dispatch ink - and he's working hardest of all to make the "
             "peon confess. A man who's afraid of being found out makes very sure someone else gets the blame.",
         "informer"),
    ], fits=[("Your informer isn't in that chair.", None)])
    retell(dialogue, settings, 243, [
        (0, "He doesn't raise the glaive."),
        (13, "Twice he mentions Hellscream, and both times his lip curls. He's loyal to Thrall and no friend to war for its "
             "own sake - and he respects straight talk.", "honour"),
    ], fits=[("Hellscream wants this war, not you.", "honour"), ("(Give him the Darkspear mask", None)],
        traps=[("Stand with us against Thrall, Vol'jin. The Darkspear deserve better.",
                "\"Wrong words, mon.\" The glaive comes up. \"De Darkspear be Thrall's. Always.\"", "back")])
    retell(dialogue, settings, 246, [
        (0, "He finishes the form before he looks at you."),
        (12, "Round his neck on a leather cord hangs something no orc warrior should wear: a silver token of the Silver "
             "Hand. A human paladin's. He touches it when he looks at you.", "tirion"),
    ], fits=[("A human paladin once saved your life", "tirion"), ("(Hand him the letter you found, signed", None)],
        traps=[("You serve a warmonger now, old warrior.",
                "\"Enough.\" Eitrigg turns from the dummy, and the axe in his hand is not a training blade.", "back")])
    retell(dialogue, settings, 248, [
        (0, "He paces like a caged wolf."),
        (13, "Every time he says 'son of Grom', his voice tightens. He doesn't want your blood. He wants an enemy big "
             "enough to make him a hero - and he'd die before he'd hear his father mocked.", "pride"),
    ], fits=[("You want a real enemy, Hellscream?", "pride"), ("(Show him the pendant", None)],
        traps=[("Your father would be ashamed of you, Hellscream.",
                "Garrosh goes very still. Then Gorehowl comes off his shoulders with a scream of its own.", FIGHT)])
    retell(dialogue, settings, 249, [
        (0, "The wind always seems to blow where he sits."),
        (12, "His totems lean away from Grommash Hold, the way trees lean from a hard wind. The spirits are uneasy at being "
             "called on as weapons.", "uneasy"),
    ], fits=[("Then ask them to keep out", None), ("(Give him the spirit totem", None), ("You don't believe the Warchief", "uneasy")],
        checks=[("What do the spirits tell you, Far Seer?", "Persuasion", 11,
                 "He opens one eye, looks at you a while, and closes it again. The wind says nothing either.")])
