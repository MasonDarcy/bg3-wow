"""SPOILERS. The tells for the Badlands' scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # Tho'grun's toll: a rotten tooth, and pride that won't admit it
    retell(dialogue, settings, 112, [
        (0, "He winces every time he talks."),
        (12, "The cloth round his jaw is soaked through, and one side of his face is swollen like a ripe melon: a rotten "
             "tooth. He's in agony, and pretending not to be.", "tooth"),
    ], fits=[("Hold still. That tooth's coming out.", "tooth"), ("(Roll out the keg of fire ale", None)],
        traps=[("That jaw looks sore. Here - something to chew on.",
                "He bites down on your hard biscuit before he thinks. The roar shakes dust off the hills, and when it stops "
                "he is looking at you as if you did it on purpose.", "back")])

    # the Dustbelcher fire: the drought is the story; the brute is fat, and old Murg's skull is broken
    retell(dialogue, settings, 113, [
        (0, "The small one's voice cracks when he says the old ogre's name."),
        (12, "The small one is starving, skin hanging in folds. The brute behind him isn't - his belly is round. Somebody "
             "here has been eating well through the drought."),
        (15, "The brute's round belly - and on the spit, the back of old Murg's skull is caved in. Nobody starved to death "
             "with a wound like that.", "murdered"),
    ], fits=[("Murg didn't starve.", None), ("Go north.", "springs"), ("(Share your rations", None)],
        clashes=["(Show them what eats ogres.)"],
        traps=[("(To the brute) You did right to eat. The strong ones should live.",
                "The brute grins with all his teeth. The small one looks at him, then at you, and his face closes up like "
                "a fist. \"Strong ones,\" he says slowly. \"Murg was not strong.\"", "back")])

    # Magregan's dig: a scholar reading his book, not the lintel - and no fighter
    retell(dialogue, settings, 114, [
        (0, "He never lets go of the book."),
        (13, "The lintel he keeps tapping carries a mark the League dug carefully around - a warding-mark. He hasn't read "
             "it. He's reading his book.", "wardmark"),
        (15, "The warding-mark he's missed - and he's no fighter: his eyes go north up the road every time the wind moves. "
             "He's waiting for someone to come and take his dig back.", "wardmark,timid"),
    ], fits=[("Dig any deeper and the old wards wake.", "wardmark"), ("Hammertoe's coming back", "timid"),
             ("(Unroll Hammertoe's map", None)],
        traps=[("I'll help you dig - for a share of whatever's down there.",
                "\"How generous,\" says Magregan, and doesn't look up. \"Diggers - our new friend will be taking the "
                "deepest end. Hand him a pick. And watch his back. Closely.\"", "back")])

    # the tunneler boys: afraid of their master, not of you - and longing for a way home
    retell(dialogue, settings, 115, [
        (0, "The boys' picks are shaking."),
        (12, "Every time the darkweaver moves, both boys flinch. They aren't afraid of you at all.", "afraid"),
        (15, "Afraid of him, not you - and they keep glancing back down the cut toward Bronzebeard country, the way a dog "
             "looks at a door. Threaten them and they'll do what they're told; offer them that door and they'll run "
             "through it.", "afraid,run"),
    ], fits=[("(To the boys:) Run.", "run"), ("Ironforge pardons any Dark Iron", "run"),
             ("The outpost you burned.", None)],
        traps=[("(To the boys:) Drop those picks or I'll cut you down where you stand.",
                "Kel bursts into tears. Brekk raises his pick, because that's what he's always told to do when someone "
                "shouts at him. The darkweaver laughs.", FIGHT)],
        checks=[("How old are you?", "Perception", 11,
                 "\"Old enough,\" the darkweaver answers for them, pleasantly. The boys say nothing.")])

    # Murdaloc's warren: thirst, not hunger
    retell(dialogue, settings, 116, [
        (0, "Their ribs show, every one of them."),
        (12, "The pool at the back of the cave is a crust of cracked mud, and the mushroom-beds have shrivelled. They're "
             "dying of thirst, not hunger.", "thirst"),
    ], fits=[("(Show them where the water runs", "thirst"), ("(Set the stone idol", None)],
        traps=[("(Toss them everything edible in your pack.)",
                "The troggs fall on the food - and then on each other over it - and then, dry-mouthed and choking on it, "
                "look at you for more. Murdaloc's maul comes up.", "back")])

    # the drake of Lethlor: a stolen egg - and she smells lies
    retell(dialogue, settings, 118, [
        (0, "It keeps one eye on a hollow in the rock behind it."),
        (12, "Six black eggs steam in the hollow, and there's a seventh space, empty. It isn't hunting you. It's hunting a "
             "thief.", "egg"),
        (15, "Hunting a thief - and its nostrils flare at every word you say, tasting it. It can smell a lie.",
         "egg,smells_lies"),
    ], fits=[("I didn't take your egg.", "smells_lies"), ("(Hold out the warm black egg", None)],
        clashes=["The ogres took it."],
        traps=[("I'm a tracker. Let me find your egg and bring it back.",
                "\"Little thieves,\" the drake says, very softly, \"always promise to bring things back.\" Smoke curls up "
                "out of its nostrils.", "back")],
        checks=[("I'm only passing through. Why so angry?", "Insight", 11,
                 "\"THIEF,\" is all it says. Smoke curls from its nostrils.")])

    # Lotwil's golem: it wants the owner's authorisation, exactly
    retell(dialogue, settings, 120, [
        (0, "It guards an empty patch of dust, very thoroughly."),
        (12, "A brass plate is riveted to its chest, half rubbed out by sand."),
        (15, "From here you can make out the brass plate: PROPERTY OF L. VERIATUS - IN EVENT OF MALFUNCTION, ISSUE STAND-DOWN "
             "WITH OWNER AUTHORISATION. It wants a name, said the right way.", "plate"),
    ], fits=[("STAND DOWN, AUTHORISATION VERIATUS.", None), ("(Slot the control rod", None),
             ("(Duck under the ram", None)],
        traps=[("STAND DOWN. THAT'S AN ORDER.",
                "\"AUTHORISATION REQUIRED.\" Steam shrieks out of every seam, and the ram-arm comes round in a long, "
                "grinding arc.", "back")],
        checks=[("(Read the brass plate riveted to its chest.)", "Investigation", 11,
                 "Sand has scoured the plate nearly blank. Something about a malfunction. The golem's head swivels to "
                 "watch you.")])

    # Angor's garrison: forgotten, and hungry, and proud
    retell(dialogue, settings, 122, [
        (0, "Their armour is polished bright."),
        (12, "Polished - but their belts have been taken in, and the chanter's robe is patched with sacking. Nobody has "
             "relieved this garrison in a long time. They're proud; they'd sooner die than surrender.", "forgotten"),
    ], fits=[("Shadowforge has forgotten you", "forgotten"), ("(Hand over the sealed orders", None),
             ("Your sappers at the Stonewrought Dam", None)],
        traps=[("Surrender the fortress to Ironforge and I'll see your men fed.",
                "\"Surrender.\" The commander tastes the word like something gone off. \"To BRONZEBEARDS.\" The two "
                "soldiers behind him lift their weapons.", "back")])

    # Anathemus: a sleeper prodded awake - it wants the digging stopped, not a fight
    retell(dialogue, settings, 124, [
        (0, "Dust pours off its shoulders with every word."),
        (13, "It sounds more aggrieved than angry - like a sleeper prodded awake. It wants the scratching in its back to "
             "stop, and then to sleep. Shouting at a mountain only wakes it further.", "dreamer"),
    ], fits=[("I'll see the shafts are filled.", None), ("(Sing the old song back to it", None),
             ("The digging in your back has stopped.", None)],
        clashes=["(Stand your ground and shout it down.)"],
        traps=[("Then go back to sleep, mountain.",
                "\"SLEEP,\" it rumbles, \"WITH THE SCRATCHING?\" It heaves higher, and rocks the size of carts crack off "
                "its shoulders.", "back")],
        checks=[("(Speak to the mountain.)", "Persuasion", 12,
                 "\"WHO... DIGS... IN ME?\" it asks again, louder, as if you hadn't spoken at all.")])
