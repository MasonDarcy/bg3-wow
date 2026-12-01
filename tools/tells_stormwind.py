"""SPOILERS. The tells for Stormwind City's scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # the Lady on the throne: law means nothing to her; only the truth of what she is corners her
    retell(dialogue, settings, 170, [
        (0, "She is perfectly at ease."),
        (14, "The torchlight throws her shadow up the wall behind the throne - and the shadow is the wrong shape. Long. "
             "Horned. Whatever sits on that throne, it isn't a woman.", "shadow"),
        (16, "The wrong shadow - and her black soldiers don't breathe. She doesn't care a straw for Stormwind's law; argue "
             "law and she'll be bored. Only the truth of what she is will corner her.", "shadow"),
    ], fits=[("Bolvar Fordragon is regent", "shadow"), ("(Hold up the black scale", None),
             ("(Signal the Archbishop's men", None)],
        clashes=["The House of Nobles never confirmed a Lord Protector."],
        traps=[("(Kneel.) The Lord Protector has my service, my lady.",
                "\"How sweet,\" she says, and means it the way a cat means it. \"Run along, little servant. I'll call when "
                "I need you.\" You find yourself outside the Keep with nothing changed at all.", SOUR)])

    # Lescovar's garden: someone in the hedge - press the nobleman, don't call out the knife
    retell(dialogue, settings, 172, [
        (0, "He isn't reading. His eyes haven't moved on the page since you came in."),
        (13, "The roses at one end of the bed are freshly trampled, and the shadow under the hedge is the wrong shape. "
             "Someone is crouched there, very still. Lescovar keeps not looking at it.", "marzon"),
    ], fits=[("Your friend in the hedge can come out", "marzon"), ("(Show him the letter you found", None)],
        traps=[("(To the hedge:) You. Come out where I can see you.",
                "The hedge comes out. It has two blades and no expression whatsoever. Lescovar scrambles behind the "
                "fountain.", FIGHT)])

    # the masons' picket: ignored for years - they want to be heard, not moved along
    retell(dialogue, settings, 173, [
        (0, "The cobbles at their feet aren't there for decoration."),
        (12, "Their painted boards are faded and the paint has run in old rain - they've stood here a long time, and "
             "nobody has listened. They want to be heard, not moved along.", "ignored"),
    ], fits=[("Give me your ledger.", "ignored"), ("(Show them the guild's wage-ledger", None)],
        traps=[("Step aside. I've business with the architect.",
                "\"BUSINESS,\" the leader says, and the others stoop for the cobbles. \"So did we. Two years of it.\"",
                "back")])

    # the Stockade: the witness was the killer
    retell(dialogue, settings, 174, [
        (0, "The boy keeps his eyes on the floor."),
        (13, "When the boy's crime comes up, Targorr's grin goes still for half a heartbeat, and his hand drifts to his belt "
             "- where a long knife used to hang.", "targorr_did"),
    ], fits=[("You killed the Ashford woman, Targorr.", "targorr_did"), ("Confess in writing", None),
             ("(Read the charge sheet", None)],
        traps=[("Let the boy go. Targorr - you can stay.",
                "Targorr laughs, and keeps laughing. \"And who's to make me?\" The keys swing in his fist like a mace.",
                "back")])

    # Bazil's toll: a strongman nobody ever asks - and a toll-taker afraid of the Blackwings
    retell(dialogue, settings, 175, [
        (0, "The big one keeps glancing at Bazil to see if he's doing it right."),
        (12, "Hamhock is enormous and slow and very proud of it - and nobody, ever, asks him to show it off.", "hamhock"),
        (15, "The proud big man - and Bazil flinches each time a black-armoured patrol crosses the bridge above. He's afraid "
             "of the Lady's soldiers.", "hamhock,blackwings"),
    ], fits=[("Arm-wrestle your friend.", "hamhock"), ("The Lady's Blackwings are sweeping", "blackwings"),
             ("(Show Bazil the Stockade warden's key", None)],
        traps=[("(Pay the ten silver.)",
                "Bazil pockets it without looking up. \"Pleasure.\" You walk on along the canal, ten silver lighter, and "
                "behind you he starts on the next one.", SOUR)])

    # the summoning in the Lamb: too big, and the elder doesn't know what he's calling
    retell(dialogue, settings, 176, [
        (0, "The young one keeps glancing at the size of the circle."),
        (13, "The circle is far too big for imps, and one arc is left open. The young one is frightened of it.", "circle"),
        (15, "Too big, half-open - and the elder keeps checking a folded sheet of instructions. He doesn't know what he's "
             "calling. Somebody hired him.", "circle,unknowing"),
    ], fits=[("Finish that circle and whatever comes through", "circle"), ("(Name the thing they're calling", "unknowing"),
             ("(Lay the binding sigil", None)],
        traps=[("(Step in and close the arc yourself, so it can't get out.)",
                "The chalk smokes under your boot as the circle closes - with you on the inside. Every candle flame turns "
                "black at once.", "back")])

    # SI:7 in the alley: they've had you followed since the gate
    retell(dialogue, settings, 177, [
        (0, "He doesn't bother hiding his knives."),
        (12, "A beggar three streets back had very good boots, and you've seen the same face twice since the gate. You've "
             "been followed. This is a test.", "tail"),
    ], fits=[("You're testing me.", "tail"), ("I'll carry it.", None), ("(Show him the SI:7 cipher-wheel", None)],
        traps=[("Prove you're SI:7 first.",
                "\"Prove?\" He grins, and doesn't move off the wall. \"The proof, friend, is that you're still walking.\"",
                "back")],
        checks=[("What does SI:7 want with me?", "Persuasion", 11,
                 "\"Later,\" he says. \"When I know you better.\" He doesn't elaborate.")])

    # the mountaineers: badges cut off - they fled, and fear being taken back
    retell(dialogue, settings, 178, [
        (0, "Their rifles are across their knees, and cocked."),
        (12, "Ironforge mountaineers' tabards - torn where the badges were cut off. They fled. They're frightened of being "
             "taken back.", "fled"),
    ], fits=[("Stormwind's no safer than Ironforge", None), ("(Show them the king's signet ring", None),
             ("(Tell them how things truly stand", "fled")],
        traps=[("I'm from Ironforge. The regent wants you home.",
                "Three rifles come up at once, and the eldest is on his feet. \"Then you can carry back our answer,\" he "
                "says. \"In you.\"", "back")],
        checks=[("What brings mountaineers this far", "Insight", 11,
                 "\"Business,\" says the eldest, and the rifles don't move.")])

    # the envoy: he doesn't want to be here
    retell(dialogue, settings, 180, [
        (0, "Crumbs on the bench. He's been waiting a long time."),
        (13, "Every time he looks up at the Keep, he grips the treaty tighter. He doesn't want to be here, and he doesn't "
             "want what's in that treaty.", "unwilling"),
    ], fits=[("Your regent's throne won't survive", "unwilling"), ("(Hand him the sealed dispatch", None)],
        clashes=["Stormwind hangs spies."],
        traps=[("Let me carry your treaty in to the Lord Protector for you.",
                "\"A thief, too,\" says the envoy, rolling the treaty tight. \"How very Stormwind.\" The bodyguard steps "
                "round the bench.", "back")])

    # the Pig and Whistle: Harry's ring is a soldier's, not a wedding ring
    retell(dialogue, settings, 183, [
        (0, "Harry has something on a string round his neck."),
        (12, "The ring on Harry's string has a regiment's crest on it - a soldier's ring, not a wedding ring.", "ring"),
    ], fits=[("Harry - what's that on the string", "ring"), ("(Hand Bartleby the wedding ring", None)],
        traps=[("Harry, just give him the ring and be done with it.",
                "\"It's MY ring!\" Harry roars, and Bartleby roars, and now they're both shouting at you.", "back")])
