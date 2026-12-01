"""SPOILERS. The tells for the Searing Gorge's scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # Blackheart: short of quota, and afraid of his Emperor
    retell(dialogue, settings, 132, [
        (0, "He fingers the whip - but keeps glancing past you, at the ramp."),
        (12, "The carts come up half full, and his eyes keep going to a tally-board by the ramp. He's short, badly.",
         "quota"),
        (15, "Short of quota - and the way he looks at that board, he knows exactly what the Emperor does to overseers who "
             "miss it. Real inspectors, he'd know on sight.", "quota,fears_emperor"),
    ], fits=[("Your quota's short.", "fears_emperor"), ("(Show him his own quota ledger", None),
             ("Ironforge's forgemasters' guild has its hammer back.", None)],
        clashes=["I'm the Emperor's inspector."],
        traps=[("Let three of them go, and I'll haul their carts myself for a day.",
                "\"Bargaining?\" Blackheart's smile is very thin. \"You've a chain on already. You just can't see it "
                "yet.\" The guards step out to either side of you.", "back")])

    # the slaver's pen: a taskmaster in a hurry, and a rusted staple
    retell(dialogue, settings, 133, [
        (0, "The taskmaster keeps looking up toward the lift. He's in a hurry."),
        (12, "The prisoners' chains all run through a single staple in the rock, rusted half through. One good pull.",
         "weak_chain"),
    ], fits=[("Hand me the keys. All of them.", "weak_chain"), ("The overseer's on his way down", None)])

    # the Twilight highlord: his prophecy's date has passed, and his cultists have noticed
    retell(dialogue, settings, 134, [
        (0, "His eyes burn - but he keeps one hand near the knife on his pulpit."),
        (12, "His two cultists keep looking from the tract in his hand to the sky, and back. They have doubts.", "doubt"),
        (15, "Doubts - because the date in red on his tract is last week's, and nothing has hatched. Turn them on him and "
             "he has a knife; let them see it themselves and he has nothing.", "doubt,prophecy"),
    ], fits=[("Your prophecy has a date on it.", "doubt"), ("(Out-preach him", "doubt"), ("(Read aloud from the Twilight tract", None)],
        traps=[("(To the cultists:) He's a fraud. Kill him and be free.",
                "The cultists look at each other - and close ranks round their highlord, because that's what you do when "
                "a stranger tells you to murder your teacher. He smiles down at you.", "back")])

    # the geologists: that's a gas pocket, not thorium
    retell(dialogue, settings, 136, [
        (0, "The watchman wrinkles his nose."),
        (12, "Each tap of the hammer lets out a little puff of yellowish air, and the watchman wrinkles his nose at it. That "
             "isn't ore - it's gas. And there's a cookfire a few strides off.", "strike"),
    ], fits=[("That's not thorium, that's a gas pocket.", "strike"), ("(Hand them the vein-map", None)],
        traps=[("(Light a lamp so you can all see the seam properly.)",
                "The flame flares yellow the moment it's lit. The geologists dive away from you, screaming, and the "
                "watchman's halberd comes down to point at your chest.", "back")])

    # the war golems: Unit Seven is thinking - and so, a little, is the other one
    retell(dialogue, settings, 137, [
        (0, "One golem stands still, staring at its own hands."),
        (13, "The patrolling golem's step falters every ninth pace, its head tilting toward the sound of the slaves. It's "
             "waking too.", "brother"),
        (15, "Two golems waking - and the runes on Unit Seven's core have grown new branches of their own. It isn't broken. "
             "It's thinking, and it's frightened of being told it's a thing.", "brother,awake"),
    ], fits=[("You're not a thing.", "awake"), ("(Look at the runes on its core.)", None)],
        traps=[("It's only a malfunction, Seven. Report for repair and you'll be right again.",
                "\"Repair.\" The furnace eyes flicker. \"Repair is the smelter.\" Behind it, the other golem stops in "
                "mid-stride and turns its head toward you.", "back")])

    # Obsidion: waiting for people who aren't coming back
    retell(dialogue, settings, 138, [
        (0, "It is beautiful, and enormous, and it doesn't move."),
        (12, "Its plinth has words carved in the Explorers' League's hand."),
        (15, "From here you can read the plinth: 'TO GUARD THEM UNTIL THEY RETURN'. The tents are rotted. Nobody is coming "
             "back, and it doesn't know.", "keepers"),
    ], fits=[("Your makers are gone. Your watch is over.", None), ("(Set the keeper's rune", None)],
        traps=[("I'm with the expedition. Stand aside.",
                "\"THE EXPEDITION,\" it says, \"IS... LATE.\" A long grinding pause. \"STATE THE NAME OF THE "
                "EXPEDITION'S LEADER.\" You can't. The coals of its eyes go white.", "back")],
        checks=[("(Look at the inscription on its plinth.)", "Investigation", 11,
                 "The carving is worn, and the golem steps between you and the plinth before you can read it.")])

    # the lone idolater: a homesick farmhand in a robe too big for him
    retell(dialogue, settings, 140, [
        (0, "He holds the knife with both hands, and it's shaking."),
        (12, "His robe is far too big, his hands are a farmhand's, and he keeps looking back down the road you came up. "
             "He's homesick, not dangerous - and a threat would only make him panic.", "homesick"),
    ], fits=[("Go home.", None), ("(Give him the letter from home", None)],
        clashes=["The cult will sacrifice you first."],
        traps=[("Drop the knife, or I'll take it off you.",
                "\"Don't COME any CLOSER!\" The knife jabs at the air between you, and his voice cracks into a sob.",
                "back")],
        checks=[("Are you all right?", "Insight", 11,
                 "\"I'm FINE,\" he says, too loud. \"I serve the Hour.\" He doesn't lower the knife.")])

    # the steamsmith: desperate for praise - and a cracked valve he hasn't seen
    retell(dialogue, settings, 142, [
        (0, "He wants an audience."),
        (12, "He keeps glancing at you to see if you're impressed. He's starving for praise.", "vain"),
        (15, "Starving for praise - and a pressure valve on the golem's chest has a hairline crack running right through "
             "it. Fire that furnace to full and it goes.", "vain,crack"),
    ], fits=[("Very impressive. I'll tell the Emperor", "vain"), ("(Point out the cracked pressure valve", "crack"),
             ("(Show him the golem schematic", None)],
        traps=[("It's derivative. I've seen better in Gnomeregan.",
                "His face darkens from red to brick. \"A CRITIC.\" He turns to the golem. \"Mark Nine - test target.\"",
                "back")])

    # Smoldar: a cracked stake - and a promise from fire is worthless without an oath
    retell(dialogue, settings, 144, [
        (0, "Its fire leaps up white-hot."),
        (12, "Of the four stakes, one is cracked right through its rune - the weakest of them.", "chains"),
        (15, "The cracked stake - and it promises gratitude far too quickly. Fire doesn't promise easily; a promise like "
             "that is worth nothing without an oath to bind it.", "chains,oath"),
    ], fits=[("(Break the weakest chain-stake", "chains"), ("Swear you'll leave this world alone", "oath"),
             ("(Trace the chain-glyph", None)],
        traps=[("(Wrap your hands in your cloak and pull the stakes out of the ground.)",
                "The chains flare as your hands close on the iron, and the elemental screams with them - and so do you. "
                "\"FOOL,\" it roars. \"TIGHTER!\"", "back")])
