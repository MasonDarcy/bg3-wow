"""SPOILERS. The tells for the Arathi Highlands' scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # the witch doctor's circle: the doll is the curse's anchor - don't touch it, knock it out of the ring
    retell(dialogue, settings, 75, [
        (0, "The doll on the stone has a lock of fair human hair tied round its neck."),
        (12, "Every rattle of the gourd, the doll on the stone twitches. It's the anchor of the curse - out of the circle, "
             "it's only straw. In a bare hand, it's a second shadow for him.", "shadow"),
    ], fits=[("(Kick the burning bundle out of the circle.)", "shadow"), ("(Put a bolt of fire through the bundle", None),
             ("(Hold up the Witherbark fetish", None)],
        traps=[("(Snatch the doll off the stone with your bare hand.)",
                "Your hand closes on the straw and the cold of it runs up your arm to the shoulder. Vol'mun laughs and "
                "laughs. \"TWO shadows now,\" he sings.", "back")],
        checks=[("(Watch the ritual from the edge of the firelight.)", "Perception", 11,
                 "Fire, dancing, a gourd. Whatever the doll is for, you can't make it out from here.")])

    # the Boulderfist outpost: two ogres who both think they're boss
    retell(dialogue, settings, 77, [
        (0, "They're having far too much fun."),
        (12, "Two of them keep calling themselves 'boss' - and glaring at each other every time the other one does it.",
         "two_bosses"),
    ], fits=[("(To the small ogre.) He calls YOU boss", "two_bosses"), ("(Crown yourself with the tin crown", None)],
        traps=[("Put him down. I'm the boss of this road now.",
                "For a moment the two would-be bosses look at each other, and agree on something for the first time in "
                "their lives. \"Little one,\" says the biggest, \"is NOT boss.\"", "back")],
        checks=[("Who's the boss here?", "Insight", 11,
                 "\"ME boss,\" says the biggest, and that seems to be the end of it.")])

    # Or'Kalar: he wants to be thought clever, and he's wondering about his tutor
    retell(dialogue, settings, 78, [
        (0, "His sums on the slate are wrong."),
        (13, "He keeps glancing at the empty stool beside his chair, where a tutor would sit, and frowning. He's been "
             "wondering about his teacher.", "tutor"),
        (15, "Wondering about the tutor - and wanting, more than anything, to be thought clever. A riddle would delight "
             "him. Being told he's wrong, in his own hall, would not.", "tutor,clever"),
    ], fits=[("Your tutor is selling you to Stromgarde.", "tutor"), ("A riddle, then.", "clever"),
             ("(Hand Or'Kalar the Syndicate letter", None)],
        clashes=["The clever thing is not to fight me."],
        traps=[("Your sums are wrong, you know. All of them.",
                "The chalk snaps in his fingers. \"Or'Kalar KNOWS,\" he says, very quietly. The guard shifts his grip on "
                "his club.", "back")])

    # the Northfold highwaymen: a nervous archer, an unpaid sword
    retell(dialogue, settings, 79, [
        (0, "The leader is enjoying himself."),
        (12, "The archer keeps watching the road behind you, nervous of riders. And the hired sword going through the sacks "
             "keeps glancing at the leader's fat purse.", "unpaid,nervous"),
    ], fits=[("(To the hired sword.)", "unpaid"), ("Refuge Pointe has riders", "nervous"),
             ("(Unroll the wanted poster", None)],
        traps=[("(Hand over your purse. Three against one isn't worth it.)",
                "The leader weighs your purse and smiles. \"Sensible.\" They take the cart, the horse, and your silver, "
                "and they're gone up the road before you've thought better of it.", SOUR)])

    # the chapel looters: the thief's sister is inside - and the word is written in his own notebook
    retell(dialogue, settings, 80, [
        (0, "The hedge-mage keeps glancing at the sinking sun."),
        (12, "The thief hasn't touched her share of the candlesticks. She keeps looking at the chapel road, and flinches "
             "every time he says 'sundown'.", "sister"),
        (15, "The thief flinches at 'sundown' - and the hedge-mage's notebook lies open by the fire, a ward-glyph scrawled "
             "across the page. A ward keyed to a word leaves an echo of it in the glyph.", "sister,glyph"),
    ], fits=[("(To the thief:) Your sister's in that chapel", "sister"), ("(Read the ward-glyph", "glyph")],
        clashes=["(Make him talk. Whatever it takes.)"])

    # the Syndicate magus: tired - of the vault, and of the Syndicate
    retell(dialogue, settings, 81, [
        (0, "Her hands never stop moving on the ward."),
        (13, "Candle stubs by the dozen round her - she's been at this ward for days. She's tired, and not only of the "
             "door.", "weary"),
    ], fits=[("The Syndicate is finished in Arathi.", "weary"), ("(Lay the Trollbane signet ring", None)],
        traps=[("I can help you crack it. For a share.",
                "\"Partners,\" she says, without turning round, \"are worse than witnesses.\" The silver knife leaves the "
                "ward and turns in her hand.", "back")])

    # the Drywhisker dig: an echo, not a voice
    retell(dialogue, settings, 82, [
        (0, "Every boom from the tunnel sends them shrieking."),
        (12, "The booming comes in time with the gusts over the hillside - wind, in some old hall deep in the hill. Not a "
             "voice at all.", "echo"),
    ], fits=[("It's only an echo.", "echo"), ("THE VOICE SAYS: LEAVE.", "echo"), ("(Blow the dwarven horn", None)],
        traps=[("(Stride into the tunnel and shout at the voice to be quiet.)",
                "Your shout goes down the hall and comes back huge - QUIET... quiet... quiet - and the kobolds hear the "
                "VOICE answer you, and scream, and scramble over each other to get away from you.", "back")],
        checks=[("(Listen down the tunnel.)", "Perception", 11,
                 "BOOM. Then nothing. Then BOOM. It's dark, and it's loud, and that's all you can tell."),
                ("You want the candles? Here. Take mine and go.", "Insight", 10,
                 "You hold out the candle a moment too fast. The surveyor snatches at it, the VOICE booms, and he drops it "
                 "in the dirt and shrieks as if you'd thrown it at him.")])

    # the burning exiles: the second flame isn't ready to go out
    retell(dialogue, settings, 84, [
        (0, "Two fires, guttering blue at the edges."),
        (12, "Only the first flame speaks. The second flickers away from it each time it asks to be put out - it doesn't "
             "want what the first one wants.", "disagree"),
        (15, "They don't agree - and the binding is a lattice, each flame on a thread of its own. You could cut one and "
             "leave the other.", "disagree,lattice"),
    ], fits=[("(To the second flame:) If I break only the first link", "lattice"), ("(Is it the pain talking?)", None)],
        clashes=["(Feed them: dry heather"])

    # the cresting exiles: one rune left unbroken
    retell(dialogue, settings, 85, [
        (0, "They heave and crash against the air at the circle's edge."),
        (12, "Every rune in the ring is worn smooth but one. One unbroken line is all that holds them.", "unbound"),
    ], fits=[("(Scuff out the last unbroken rune", None), ("(Set the binding-rune you found", None)],
        checks=[("Who bound you?", "Insight", 11,
                 "\"Let us GO,\" is all the surf says, over and over.")])
