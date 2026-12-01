"""SPOILERS. The tells for the Wetlands' scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # the Gobbler: endlessly hungry; its feeders are terrified of it - and it's never smelled cooking
    retell(dialogue, settings, 51, [
        (0, "It eyes your pack before it eyes you."),
        (12, "The foragers never come within arm's reach of it, and one is missing fingers. It isn't cruel - just "
             "bottomlessly hungry. Food thrown far would take it far.", "feeders,hungry"),
        (15, "Bottomless, and its feeders terrified - and it keeps sniffing toward a cookfire smell drifting from somewhere, "
             "with real interest. It has never tasted anything cooked.", "feeders,hungry"),
    ], fits=[("(Hurl your ration bread", "hungry"), ("(Point at the foragers.)", "feeders"),
             ("(Slide the basket of smoked fish", None), ("(Cook the fish in its claws", None)],
        traps=[("(Snatch a fish from the foragers' basket and offer it up yourself.)",
                "The foragers squeal. The big murloc's eyes swivel from the fish in your hand to its terrified feeders "
                "and back. Someone is stealing from its supply. It heaves itself up out of the mud.", "back")],
        checks=[("(Watch how the little ones feed it.)", "Perception", 11,
                 "Fish go in. More fish go in. If there's a pattern to it, you can't see it.")])

    # Dannel in the pool: nothing left to save - kindness, not cures
    retell(dialogue, settings, 53, [
        (0, "The red ooze's face keeps sliding in and out of focus."),
        (12, "It's a man, or what's held together of one: a Menethil docker's tattoo floats in the red. He wants someone to "
             "tell him the tonic worked.", "dannel"),
        (15, "A docker named on the tattoo - Dannel - and there's no body left to save, only the cold of the pool holding "
             "the shape. A promise of a cure would be the cruellest thing you could say. He's tired.", "dannel,no_cure"),
    ], fits=[("(Keep him talking - calm him", "dannel"), ("Do you want to stay like this?", None),
             ("(Read him the last page of the alchemist's journal", None)],
        traps=[("Hold on, Dannel. I'll find a cure - I swear it.",
                "His face brightens - and the hope pulls him apart. The features slide, blur, come back wrong. \"A cure,\" "
                "it says, in two voices at once. \"A CURE.\" The black oozes surge toward the sound.", "back")],
        checks=[("Who are you?", "Insight", 11,
                 "\"I... who...\" The face slides away, and comes back blurred.")])

    # the Mosshide dinner: the big one is cheating his own pack
    retell(dialogue, settings, 56, [
        (0, "The mongrels watch every slice of the haunch."),
        (12, "Every third slice goes not into a paw but down beside the big one's leg - he's sitting on the best of it, and "
             "the mongrels haven't noticed.", "cheat"),
        (15, "Sitting on the liver - and the mongrels would turn on him in a heartbeat if they knew. Walk in and take the "
             "meat and all three turn on you.", "cheat"),
    ], fits=[("He's got the liver under his knee.", None), ("(Hold up the Mosshide totem", None),
             ("(Throw back your head and howl", "cheat")],
        clashes=["(Walk in and pick up the haunch.)"],
        traps=[("Let me do the cutting - I'll share it out fairly.",
                "\"Pink-skin wants the KNIFE.\" The big one's hand closes round it. All three gnolls are up now, and for "
                "once they agree about something.", "back")],
        checks=[("(Watch the dividing.)", "Perception", 12,
                 "Slices, snarls, gristle. Whatever's going on, it's too quick for you to follow.")])

    # Ma'ruk's road: a scared grunt, and a leader who answers to someone and fears being late
    retell(dialogue, settings, 58, [
        (0, "Ma'ruk doesn't stand up. He's enjoying this."),
        (12, "The young grunt at the back keeps glancing at the goat track that climbs away from the road. He doesn't want "
             "to be here.", "grunt_scared"),
        (15, "The grunt wants out - and Ma'ruk keeps touching a sealed pouch on his belt: orders, from higher up. He answers "
             "to someone, and he's afraid of being late.", "grunt_scared,nekrosh"),
    ], fits=[("(To the grunt.) He'll spend you", "grunt_scared"), ("Nek'rosh sent me.", "nekrosh")],
        traps=[("(To the grunt.) Your boss is a coward hiding behind a cart. Prove you're not - fight me.",
                "The grunt goes red, then white - and steps out from behind the cart with his axe, because now he has to. "
                "Ma'ruk laughs.", FIGHT)])

    # the drowned court: the accused keeps looking at the compass
    retell(dialogue, settings, 59, [
        (0, "The accused won't look at the court."),
        (12, "Hask keeps looking at the compass housing by the wheel, and his mouth works like a man trying to say something "
             "he's been told to keep quiet.", "hask"),
        (15, "Hask's eyes on the binnacle - and tucked up under it, where no helmsman would look, something dark against "
             "the brass. A stone. A compass can be made to lie.", "hask,compass"),
    ], fits=[("Wendel Hask didn't wreck this ship.", "hask"), ("(Hum the four notes", None),
             ("Your court can't sit without its captain", None)],
        clashes=["(Draw steel on the court.)"],
        traps=[("He's guilty - but forty souls is enough. Show mercy and cut him down.",
                "\"Mercy,\" says the marine, \"is not within this court's power.\" The sabre bangs once on the deck, and "
                "every drowned head turns toward you.", "back")])

    # the captain calling the roll: he's waiting to be relieved, not fought
    retell(dialogue, settings, 60, [
        (0, "The captain calls every name twice."),
        (12, "It's a muster roll - and when he reaches the end he starts again from the top. Nobody answers. Nobody ever "
             "will.", "roll"),
        (15, "He'll call that roll for ever, until someone tells him the watch is done. He's waiting to be relieved, not "
             "fought - and he knows every voice on that roll.", "roll,relieve"),
    ], fits=[("Your watch is over, Captain.", "relieve"), ("(Speak the rite for those lost at sea.)", "relieve"),
             ("(Ring the ship's bell", None)],
        traps=[("(Answer to the next name:) Aye, Captain! Present!",
                "The captain lowers the roll. \"That,\" he says, \"is not Corwin Tate's voice.\" The mate takes a step "
                "toward you, and the water runs faster from his coat.", "back")],
        checks=[("(Listen to the names.)", "Perception", 11,
                 "The surf takes half the names away. You catch a few, and lose the thread.")])

    # Gnawbone: proud of a bone that's cracked; off his own heap is the best bone there is
    retell(dialogue, settings, 61, [
        (0, "He gnaws without stopping, even to speak."),
        (12, "The great thighbone he's sitting on has a crack running down it. He hasn't seen it - he's too proud of it.",
         "bigbone"),
        (15, "The cracked thighbone - and the brute and the trapper watch his heap, not you. To Gnawbone, a bone off his "
             "own heap is the best bone there is; a small one would be an insult.", "bigbone"),
    ], fits=[("That one you're sitting on is cracked.", "bigbone"), ("(Palm a bone off the back of his own heap", "bigbone"),
             ("(Lay down the great thighbone", None)],
        traps=[("(Offer the little lucky bone from your charm-string.)",
                "He looks at it. He looks at you. \"SMALL bone,\" he says, with enormous contempt. \"Gnawbone is "
                "insulted.\" The brute cracks his knuckles.", "back")])

    # Nek'rosh: the centurion wants his seat
    retell(dialogue, settings, 64, [
        (0, "He hasn't seen you yet."),
        (13, "The centurion at his elbow keeps a hand near his sword, and watches his chieftain more than the map.", "rival"),
        (15, "The centurion watches his chief like a man measuring him - and the hooded seer thinks the plan is too soon; it's "
             "in every look he gives the map. This camp is held together by Nek'rosh alone.", "rival"),
    ], fits=[("Your centurion wants your seat", "rival"), ("Menethil knows.", "rival")],
        traps=[("(Walk in and salute:) Chieftain - a message from the high camp.",
                "Three heads come up. \"There is no higher camp,\" says Nek'rosh, \"than this one.\" He reaches for his "
                "axe.", FIGHT)])

    # Balgaras's cauldron: about to go off - and his helpers know it
    retell(dialogue, settings, 67, [
        (0, "He keeps one eye on the pot at all times."),
        (12, "A yellow crust is climbing the cauldron's rim, and the fire under it is roaring. That oil is very close to "
             "going off.", "unstable"),
        (15, "Close to going off - and his two helpers stand far further back than empty casks need. They know. One more "
             "stir, one more log, and the hill goes white.", "unstable"),
    ], fits=[("That's far too hot.", None), ("(Show the Dark Iron forge-seal", None)],
        traps=[("Let me stir for a bit - you look tired.",
                "\"Stir?\" Balgaras snatches the ladle back. \"Nobody stirs my oil! One wrong stroke and -\" The pot gives "
                "a deep, heavy gulp. Everyone goes very still.", "back")])
