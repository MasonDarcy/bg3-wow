"""SPOILERS. The tells for Ironforge's scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # the regent: afraid, and alone with it - offer her company at the table; a lecture on the law reads as a threat
    retell(dialogue, settings, 150, [
        (0, "She never raises her voice."),
        (13, "She never once looks at the shape under the cloth, and her hands are steady only while they grip the arms of "
             "the throne. She's afraid - of what she's holding, and of holding it alone.", "afraid"),
        (16, "Afraid, and alone: her wardens watch the doors, not you - she fears a knife from her own city more than "
             "yours. Offer her allies and she might listen; lecture her on the law and she'll hear a threat.",
         "afraid,alone"),
    ], fits=[("Call the clans.", "alone"), ("(Lay the shard of the king's diamond", None),
             ("(Lay the cult's ritual before the High Seat", None)],
        clashes=["Ironforge's law says a regent rules"],
        traps=[("(Step up to the shape behind the throne and lift the cloth.)",
                "Your hand is on the cloth when the first warden's hammer takes you in the ribs. Moira is on her feet, "
                "white to the lips. \"NOBODY touches him.\"", FIGHT)])

    # the Great Forge: the smiths are slowing on purpose - give the overseer bad steel, not their names
    retell(dialogue, settings, 151, [
        (0, "The smiths work in a silence that's almost loud."),
        (12, "They're slowing down on purpose: a quench held a moment too long, a blade put back in the fire for no reason.",
         "slowing"),
        (15, "Slowing on purpose - and the steel shows it. The overseer only knows how to count blades; put a bad one in his "
             "hand and he'll see it. Name the smiths to him and he'll take it out of their hides.", "slowing,steel"),
    ], fits=[("These are Ironforge's master smiths.", "steel"), ("(Raise the forgemasters' guild hammer", None)],
        clashes=["(Take a hammer and show the overseer how it's done.)"],
        traps=[("Your smiths are slacking on purpose, overseer. I've watched them.",
                "The overseer's face lights up. \"On PURPOSE?\" He turns on the nearest smith with his hammer raised - and "
                "every smith in the forge turns on you.", FIGHT)],
        checks=[("(Watch the smiths at work.)", "Perception", 12,
                 "Hammers rise and fall. If anything's wrong with the work, it's beyond you - and the overseer has noticed "
                 "you loitering.")])

    # the Deeprun spies: the cool one won't crack; the orc is frightened
    retell(dialogue, settings, 153, [
        (0, "The Forsaken never stops smiling. The orc never stops looking at the tunnel mouth."),
        (12, "Maps under the lantern: guard posts, watch changes. They're waiting on someone - the orc keeps checking a "
             "pocket-watch.", "maps"),
        (15, "Waiting on a contact who's late - and the orc flinches at every footstep in the tunnel. He's scared. Push on "
             "his fear, not on the cool one's.", "maps,nervous"),
    ], fits=[("Your contact isn't coming.", "nervous"), ("(Read their own cipher back to them", None)],
        traps=[("(To the Forsaken) I want in. Name your price for those maps.",
                "\"Everyone has a price,\" the Forsaken agrees, smiling wider. \"Yours, I think, is a knife.\"", FIGHT)])

    # the preacher: his acolyte knows the truth, and the crowd half thinks he's mad
    retell(dialogue, settings, 154, [
        (0, "The crowd is thin and hungry. They came for the bowl, not the sermon."),
        (12, "One acolyte looks at the floor whenever the preacher talks about the king. He knows something the sermon "
             "doesn't say.", "sign"),
        (15, "The acolyte looks at the floor - and the crowd laughs, nervously, at the preacher's biggest lines. They half "
             "think he's mad. Mock him and they'll laugh with you.", "sign,doubt"),
    ], fits=[("The Earthmother turns nobody to stone", "sign"), ("(Heckle the sermon", "doubt"), ("(Read aloud from the ritual page", None)],
        traps=[("Tell them the truth: the king is gone. Stone, for ever.",
                "A woman in the crowd screams. Someone else starts to weep. \"You HEAR it?\" the preacher roars, "
                "delighted. \"Even the strangers know!\"", "back")],
        checks=[("What happened to the king?", "Insight", 12,
                 "He tells you a great deal about the deep earth and nothing at all about the king.")])

    # the refugees: a split air-line, and people who've been forgotten
    retell(dialogue, settings, 155, [
        (0, "Their breathing-masks hiss."),
        (12, "One mask's air-line has split and hisses with every breath, and the gnome wearing it is grey to the lips.",
         "leak"),
        (15, "The split air-line - and they aren't thieves by nature. They pocket the scrap like people who've given up "
             "waiting for anyone to come.", "leak,forgotten"),
    ], fits=[("(Fix the leaking pipe", "leak"), ("I'll speak to Mekkatorque for you.", None),
             ("(Hand over the jar of gnomish salve", None)],
        traps=[("Scavenging's for the guards to sort out. I'll fetch one.",
                "\"FETCH one,\" the gnome repeats. \"Fetch one! A year we've sat here, and NOW somebody fetches the "
                "guards.\" The spanner comes up, and this time it's meant.", "back")],
        checks=[("What happened to you?", "Persuasion", 11,
                 "\"What do YOU care?\" The spanner doesn't move an inch.")])

    # the League's guardian: a word is wanted - and it's written down, faintly
    retell(dialogue, settings, 156, [
        (0, "Its eyes are lit like lamps, and it doesn't blink."),
        (12, "There's a brass plaque on its empty alcove, and a line pencilled underneath it, small and faint."),
        (15, "From here you can just make out the pencil under the plaque: 'Keeper's word: The past is a door.' It wants a "
             "word, not a name.", "password"),
    ], fits=[("I am of the League. Keeper's word", None), ("(Hold up the titan disc", None),
             ("(Calm it with the old earthen hand-signs.)", None)],
        traps=[("I'm of the Explorers' League. Let me pass.",
                "\"A NAME IS NOT A WORD.\" Its eyes flare white, and the floor shakes as it takes one step toward you.",
                "back")],
        checks=[("(Read the League's brass plaque on the alcove.)", "Investigation", 11,
                 "The pencilled note is too faint to read from here - and the guardian's head turns to follow you.")])

    # the vault robbers: an inside job, and two masons who'd rather not be thieves
    retell(dialogue, settings, 157, [
        (0, "The ringleader's eyes flick, just once, to the vault door behind him."),
        (12, "The vault door isn't forced - not a scratch on the lock. Someone opened it from the inside.", "inside"),
        (15, "An inside job - and the two big men hold their sacks like something dirty, and flinch when Stormwind is "
             "mentioned. Stonemasons, not thieves. Grab their leader and they'll fight for him; talk to them and they "
             "might not.", "inside,masons"),
    ], fits=[("You built half of Stormwind", "masons"), ("Give me the inside man", None)],
        clashes=["(Take the ringleader by the collar"],
        traps=[("Drop the sacks and you can all walk. No questions.",
                "\"Generous,\" says the ringleader, and they drop the sacks and walk - and so does whoever left the bar "
                "up for them, never named.", SOUR)])

    # the loyalists: a soldier, afraid of what comes after - and a spy would ask for the plan
    retell(dialogue, settings, 158, [
        (0, "The rifle across the room doesn't waver."),
        (12, "Plans on the table: the throne room, every warden's post marked, the hour of the regent's audience "
             "underlined.", "plot"),
        (15, "The plan - and the captain keeps glancing at the Dark Iron quarter on the map. He's a soldier, not a "
             "murderer: it's what comes after that frightens him.", "plot,aftermath"),
    ], fits=[("Kill her and the Dark Irons burn this city", "aftermath"), ("(Show them the king's own signet", None)],
        traps=[("I'm on your side. Tell me the plan - I can help.",
                "\"That,\" says the captain, \"is exactly what a spy would say.\" The rifle comes up to his shoulder.",
                "back")])

    # the Stonefire drunks: braggarts who want a contest they can win, and a song from home
    retell(dialogue, settings, 161, [
        (0, "The barkeep is waving at you from behind the bar, very small."),
        (12, "Too drunk to stand straight, not too drunk to brag: the loudest one keeps flexing at his friends. He wants a "
             "contest he thinks he'll win.", "brag"),
        (15, "A braggart wanting a contest - and under the bawling, all three keep humming the same old tune. A drinking "
             "song from somewhere deep. They say they're the regent's men.", "brag"),
    ], fits=[("Arm-wrestle you for it.", "brag"), ("(Strike up the Grim Guzzler's old drinking song", None)],
        traps=[("The regent's men will be here any minute. You'd best be gone.",
                "The three of them look at each other - and roar with laughter. \"WE'RE the regent's men!\" The loudest "
                "one picks up a stool.", "back")])

    # the forger: what he fears is the regent finding out, not the law
    retell(dialogue, settings, 162, [
        (0, "He doesn't look up. His clerk blots every page twice."),
        (13, "The ink on the deeds is still wet, and the names at the bottom are new - in the same hand as the rest.",
         "forgery"),
        (15, "Forgeries, still wet - and he keeps glancing at the regent's seal on the desk. It isn't the law he fears. "
             "It's her.", "forgery,fears_regent"),
    ], fits=[("Royal auditor.", "fears_regent"), ("(Lay the true deed", None)],
        clashes=["Forgery's a hanging offence"])
