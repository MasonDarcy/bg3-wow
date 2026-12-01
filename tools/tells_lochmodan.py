"""SPOILERS. The tells for Loch Modan's scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does. Reading closely is the game: the detail points at what works, gives away
the trap that sounds as good, and a mid-level read can point at the obvious answer.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # the kobolds' candle: it's not the wax they're guarding, it's the dark they're afraid of
    retell(dialogue, settings, 31, [
        (0, "The geomancer's paws shake around his little knife."),
        (12, "Every kobold here is staring at the candle, not at you. Old wax stubs line the wall behind them, burned "
             "out."),
        (15, "They're terrified of the dark - that little flame is all that stands between them and it. Threaten the "
             "flame and they'd break and run; give them light and they're yours. Promises they've heard before.",
         "dark"),
    ], fits=[("(Loom over the candle and blow gently on the flame.)", "dark"),
             ("(Light the dead wax stubs along the wall", None), ("(Set down one of the miners' candles", None)],
        traps=[("(Snuff the candle out, so they've nothing left to fight over.)",
                "The flame dies between your fingers. In the sudden dark three kobolds shriek as one - and come at the "
                "last place they saw you, knives first.", FIGHT)],
        checks=[("I'll leave. Your candle is safe.", "Persuasion", 11,
                 "\"Everybody say that,\" the geomancer whispers, and curls tighter round the flame. The knives come out "
                 "a little further.")])

    # the Mo'grosh toll: two ogres who can't count past their fingers - and won't be shown up about it
    retell(dialogue, settings, 32, [
        (0, "The bigger one keeps glancing down at his own fingers."),
        (12, "When the small one mutters the toll, the big one's lips move along with him - and lose the place. Neither "
             "of them can count past their fingers, and they know it.", "cant_count"),
        (15, "Neither can count, and it shames them: hand them a sum and they'll have to pretend they understand it. "
             "Help them count, and you're the cleverest small thing they ever met.", "cant_count"),
    ], fits=[("Let me count your takings", "cant_count"), ("(Hand over the 'toll' you found", None)],
        traps=[("Pay them in silver - here, count it, it's all there.",
                "Gor'mul stares at the coins in his palm. His lips move. His face goes darker and darker. \"Small thing "
                "TRICK Gor'mul,\" he decides. \"Not enough.\"", "back")])

    # Chok'sul's court: the shaman took the toll himself - and the chieftain wants a proper court
    retell(dialogue, settings, 33, [
        (0, "The trussed dwarf keeps looking at the shaman, not the chieftain."),
        (12, "The shaman's belt pouch is fat and clinks when he moves, and he twitches the rope whenever the dwarf tries "
             "to speak.", "shaman_took"),
        (15, "The shaman's pouch clinks - and Chok'sul preens at every 'court' and 'justice', a chieftain playing at being "
             "a great one. Do this with ceremony and he'll listen; hand it to the shaman and the dwarf is supper.",
         "shaman_took,ceremony"),
    ], fits=[("Every accused gets someone to speak for him.", "ceremony"), ("Ogre custom has an old way", "ceremony"),
             ("(Hold up the tally stick", None)],
        traps=[("Let your wise shaman judge it, great Chok'sul - he knows the law.",
                "Chok'sul shrugs, pleased to be spared the thinking. The shaman smiles with all of his teeth. \"Guilty,\" "
                "he says, before the word 'law' has finished. \"Supper.\" And then he looks at you. \"And dessert.\"",
                FIGHT)])

    # the powder by the dam: the FUSES are wet, not the powder - and they fear the Emperor more than you
    retell(dialogue, settings, 34, [
        (0, "The sapper keeps his body between you and the crate."),
        (12, "The fuse cords coiled on top of the crate are dark and limp, dripping. The powder in the casings looks dry "
             "enough.", "wet_fuse"),
        (15, "The fuses are soaked; the powder isn't. And the insurgent's eyes keep going to the anvil stamped on the crate: "
             "he fears his Emperor a great deal more than he fears you.", "wet_fuse,fear_emperor"),
    ], fits=[("Your fuses are soaked through.", None), ("Thaurissan sent me", "fear_emperor"),
             ("(Show them their own orders", None)],
        traps=[("Your powder's soaked through. Look at it.",
                "The sapper plunges a fist into the casing and holds it up: black powder, bone dry, trickling between his "
                "fingers. \"Soaked,\" he says. \"Aye. Course it is.\" The hammer comes up.", "back")])

    # the murdered collector: a purse untouched says it wasn't a robbery
    retell(dialogue, settings, 40, [
        (0, "The buzzard on the ground hasn't touched him yet. It's waiting for you to go."),
        (12, "His purse still hangs fat on his belt. Whoever did this didn't want his money.", "coins"),
        (15, "The purse untouched - and in the grass, two sets of boots came in side by side, unhurried. He walked here with "
             "someone he knew. Only one set goes back.", "coins"),
    ], fits=[("(Think it through: who would do this", None)],
        traps=[("(Think it through:) A robbery gone wrong - some footpad off the road.",
                "It fits, if you don't look too hard. You don't. A buzzard drops onto the body with a thump while you're "
                "still deciding which footpad.", "back")])

    # the web: the lurkers are gorged - they won't chase what doesn't come at them
    retell(dialogue, settings, 41, [
        (0, "The lurkers move slowly over the web, unhurried."),
        (12, "They're bloated and slow, feeding at leisure. A lurker this full won't chase anything that doesn't come at "
             "it.", "fed"),
        (15, "Gorged - they won't move for anything that leaves their web alone. And the dead man's coat is torn at the "
             "chest round something dark: the shaft of a crossbow bolt.", "fed,bolt_wound"),
    ], fits=[("(Slip in while they feed", "fed"), ("(Send a lick of flame up the web.)", None)],
        traps=[("(Hack through the web to get at him.)",
                "The first cut sends a shiver through the whole web. Three gorged lurkers find they are hungry after all.",
                FIGHT)])

    # the storm circle: the shamans are holding on, not worshipping - and the voice wants you closer
    retell(dialogue, settings, 42, [
        (0, "The two shamans at the edge of the ring are shaking."),
        (12, "One shaman has bitten through its own lip; their claws are clenched bloody. They aren't worshipping - they're "
             "holding on to something they can't let go of.", "afraid"),
        (15, "Holding on, terrified. And one stone hums lower than the rest - a note under the note - and the sound runs out "
             "of it into the others. The voice wants you closer, and every step closer it gets warmer.",
         "afraid,keystone"),
    ], fits=[("(To the shamans:) You don't have to hold it.", "afraid"), ("(Find the stone the whole ring hangs on", "keystone"),
             ("(Hold up the stone figurine", None)],
        clashes=["(Play along with it:)"],
        traps=[("(Step into the ring. It wants you closer - so go closer, and see.)",
                "Warm. So warm. The voice is behind your eyes now, telling you about the dark under the mountains, how "
                "restful it is. It takes a long time to remember to step back.", "back")])
