"""The Frostmane trolls of Coldridge Valley: they talk (in their own accent), and they can be talked out of things.

  6 Frostmane Scouts  a troll novice (1) drawing a ritual circle for Grik'nir, two bored whelps (2, 3) on guard.
                      Clues: a whelp's foot has scuffed the chalk; the whelps were promised a raid, not guard duty.
                      Paths: point out the broken circle (Arcana) or the scuff (no roll); lure the whelps off to an
                      unguarded supply crate, then face the novice alone; bluff that Grik'nir sent you.
  9 Grik'nir's Camp   the boss (1) and two whelps (2, 3) who are terrified of him.
                      Clue (Insight): fresh frost-burns on the whelps - from their master's claws.
                      Paths: turn the whelps against him (they desert, the boss fights alone); an ambush; one very
                      hard bluff (DC 18) that sends him storming home.
"""
from dialogue_defs import AMBUSH, END, EXCLAIM, FIGHT, LAUGH, ONCE, PEACE, POINT, QUESTION, ROAR, RUDE, SHOUT, need

SETTINGS = {
    6: {"patience": 3, "snap": 690},
    9: {"patience": 2, "snap": 990},
}
START = {
    6: (601, "The ritual circle is cold and empty."),
    9: (901, "Grik'nir's bone throne sits empty."),
}


def scouts_hub():
    return [
        ("What's the ritual for?", "", 0, 602, 602, "", ONCE),
        ("Study the markings in the frost-chalk.", "Religion", 12, 619, 620, "", ONCE),
        ("Your circle is broken. The loa won't answer a broken circle - they'll take the caller instead.", "Intimidation", 15,
         603, 604, "", need("circle", adv="loa", once=True)),
        ("Lay a line of fresh frost over the smeared chalk and close the circle for him.", "", 0, 618, 618,
         "spell:Ray of Frost", need("circle", once=True)),
        ("Ask the whelps how they're enjoying guard duty.", "", 0, 606, 606, "", ONCE),
        ("There's an unguarded mountaineer crate just east of here. Much more fun than chalk.", "Persuasion", 14, 607, 608, "",
         need("bored", once=True)),
        ("Grik'nir sent me. He's tired of waiting for his ritual.", "Deception", 17, 609, 610, "", ONCE),
        ("Frostmane ground? These hills were Ironforge's when your grandfather's grandfather was an egg.", "", 0, 614, 614,
         "Dwarf", ONCE),
        ("Nice drawing.", "", 0, 611, 611, "", ONCE),
        ("Can I join in?", "", 0, 613, 613, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave.", "", 0, END, END, ""),
    ]


def griknir_hub():
    return [
        ("Watch the whelps while he gloats.", "Insight", 13, 902, 903, "", {"once": True, "adv": "found:frostburn"}),
        ("(To the whelps) He burns you for sport. You don't have to die for him.", "Persuasion", 15, 904, 911, "",
         need("fear,!found:whelptoken", once=True)),
        ("(To the whelps) Hold up the little carved wolf you found among his offerings.", "Persuasion", 12, 904, 911, "",
         need("fear,found:whelptoken", once=True)),
        ("(To the whelps) Run. Or freeze with him.", "Intimidation", 16, 904, 911, "", need("fear", once=True)),
        ("The trolls at Frostmane Hold have named a new chief. They say you're too weak to come back.", "Deception", 18,
         906, 907, "", ONCE),
        ("Slip behind the bone pile while he gloats.", "Stealth", 15, 908, 909, "", {"once": True, "adv": "found:lookout"}),
        ("Beg? Sure. Please don't hurt me.", "", 0, 910, 910, "", ONCE),
        ("I came to end you, Grik'nir.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 6 Frostmane Scouts
    601: ('"Stop dere, little one. Dis be Frostmane ground now." A troll novice kneels in a circle of frost-chalk, a bone '
          'fetish in each hand. Two whelps lounge behind him with spears, looking bored out of their minds. "Grik\'nir want '
          'dis ritual done by moonrise. You interrupt, you become part of it."', scouts_hub(), {"emote": POINT}),
    612: ('"Well?" the novice hisses. "Speak or go. Moonrise be coming."', scouts_hub()),
    602: ('"Grik\'nir call de cold. De cold call de spirits. De spirits make de Frostmane strong." He shakes a fetish at '
          'you. "If de circle be whole." / His eyes flick, just for a moment, to the edge of the circle - where one of the '
          'whelps is standing, and the chalk line is smeared under his foot.', [
        ("Go on.", "", 0, 612, 612, ""),
    ], {"emote": QUESTION, "sets": "circle"}),
    603: ('The novice goes grey. "Broken? No. No no no-" He scrabbles at the chalk on hands and knees. "Go! Go, before de '
          'spirits come and I have to explain YOU!"', [
        ("Good luck with that.", "", 0, PEACE, PEACE, ""),
    ], {"emote": EXCLAIM}),
    604: ('"You lie! Dere be NOTHING wrong wit\' my circle!" The novice leaps up, frost crackling around his fetishes. '
          '"Whelps! Dis one want to be a sacrifice!"', [
        ("Wait-", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
    605: ('The novice follows your finger to the smeared chalk under the whelp\'s foot. There is a terrible silence. / '
          '"YOU." He rounds on the whelps, screeching in Zandali. They back away, then turn and slink off into the trees, '
          'leaving the novice alone in his broken circle with you.', [
        ("I'll leave you to fix that.", "", 0, PEACE, PEACE, ""),
        ("Just the two of us now. Shall we?", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT, "leaves": "2,3"}),
    606: ('"Guard duty," the whelp spits. "Grik\'nir promise us RAIDING. Instead we watch de chalk-man draw pictures in de '
          'snow." / The other whelp snickers. The novice pretends not to hear.', [
        ("Sounds dull.", "", 0, 612, 612, ""),
    ], {"speaker": 2, "emote": RUDE, "sets": "bored"}),
    607: ('The whelps exchange a look. "Unguarded?" "East?" / They\'re gone before the novice can open his mouth. He watches '
          'them go, then turns back to you, very much alone. "...Dis be your fault."', [
        ("It's just you now, shaman. Walk away.", "Intimidation", 13, 615, 616, ""),
        ("Then let's settle it.", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 2, "emote": EXCLAIM, "leaves": "2,3"}),
    608: ('The whelps exchange a look - then level their spears at you. "Nice try, little one. We take de crate AFTER we take '
          'you."', [
        ("Worth a shot.", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 2, "emote": LAUGH}),
    609: ('The novice blanches. "Tired? Already?" He sweeps the fetishes into a pouch. "Whelps - we go. NOW. Before he come '
          'himself." / All three trolls hurry off toward the caves, the whelps casting suspicious looks back at you.', [
        ("Tell him I said hello.", "", 0, PEACE, PEACE, ""),
    ], {"emote": EXCLAIM, "leaves": "0"}),
    610: ('"Grik\'nir send YOU?" The novice laughs, high and ugly. "Grik\'nir EAT little ones like you! Whelps - kill it!"', [
        ("Rude.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": LAUGH}),
    611: ('"Dis no DRAWING!" The novice\'s voice cracks. "Dis be SACRED!"', [
        ("Sorry. Nice... sacred drawing.", "", 0, 612, 612, ""),
    ], {"emote": SHOUT, "patience": -2}),
    613: ('"Ha!" The novice grins, showing every tusk. "Maybe. As de offering."', [
        ("I'll pass.", "", 0, 612, 612, ""),
    ], {"emote": LAUGH, "patience": -1}),
    614: ('Every troll in the camp goes very still. The novice stands up. "Ironforge," he says softly, "be a long way from '
          'here, stunty."', [
        ("I may have misjudged the room.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": ROAR}),
    615: ('The novice weighs his chances, alone, against you. He does not like the answer. Muttering curses in Zandali, he '
          'gathers his fetishes and stalks off after the whelps.', [
        ("Wise.", "", 0, PEACE, PEACE, ""),
    ], {"emote": RUDE, "leaves": "1"}),
    616: ('"Walk away? From a little one?" The novice laughs and raises his fetishes. Frost blooms in the air around him.', [
        ("Have it your way.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": LAUGH}),
    617: ('You point - at a perfectly good stretch of chalk. The novice looks, sees nothing wrong, and looks back at you '
          'with narrowed eyes. "You mock de circle, little one? You mock GRIK\'NIR?" / The whelps perk up. Finally, '
          'something to do.', [
        ("I meant the OTHER bit-", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
    618: ('A thin ribbon of cold runs from your fingertips along the smeared line. The chalk frosts over, glittering, and '
          'the circle is whole. The novice stares at it, then at you. / "...Dat be GOOD frost." He bows - just a little. '
          '"Go, frost-friend. Grik\'nir no need to know a little one fix his circle."', [
        ("Our secret.", "", 0, PEACE, PEACE, ""),
    ], {"emote": EXCLAIM}),
    619: ('You know these marks: Zandali loa-script, a calling circle. Every line has to close - a single break and '
          'whatever answers the call takes the caller instead of the offering. The novice would know that too, if he '
          'stopped to look.', [
        ("Interesting.", "", 0, 612, 612, ""),
    ], {"speaker": 0, "sets": "loa"}),
    620: ('Squiggles and bones in the snow. Whatever they mean, it\'s lost on you - and the novice has noticed you '
          'staring at his work. "Eyes OFF, little one."', [
        ("Sorry.", "", 0, 612, 612, ""),
    ], {"emote": RUDE, "patience": -1}),
    690: ('"ENOUGH talk!" The novice leaps to his feet. "Whelps - kill it!"', [
        ("So be it.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),

    # ------------------------------------------------------------------ 9 Grik'nir's Camp
    901: ('"So. De little ones send a little hero." Grik\'nir the Cold rises from a throne of frozen bones, frost curling '
          'off his claws. Behind him, two whelps flinch at the sound of his voice. "You come to die cold - or you come to '
          'beg?"', griknir_hub(), {"emote": POINT}),
    905: ('"Talk, talk," Grik\'nir growls. "My claws get cold waiting."', griknir_hub()),
    902: ('You watch the whelps. One has fresh frost-burns down his arm - the kind that come from a master\'s claws. The '
          'other won\'t look at Grik\'nir at all. They aren\'t loyal. They\'re terrified.', [
        ("I see.", "", 0, 905, 905, ""),
    ], {"speaker": 0, "sets": "fear"}),
    903: ('Grik\'nir laughs. "You look at my whelps? Den dey look at YOU." He points a frozen claw. "Kill it."', [
        ("Here we go.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": POINT}),
    904: ('The whelps look at each other, then at the burns on their arms. One throws down his spear. Then the other. They '
          'run. / Grik\'nir screams after them, frost exploding from his claws - and then turns slowly back to you, alone.', [
        ("Your move, Grik'nir.", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 0, "leaves": "2,3"}),
    911: ('The whelps look at each other - and then at Grik\'nir, who is smiling. They raise their spears.', [
        ("It was worth a try.", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 0}),
    906: ('Grik\'nir goes perfectly still. "...A new chief." Frost spreads across the ground from his feet. "WHO?" He doesn\'t '
          'wait for an answer - he\'s already storming off toward Frostmane Hold, howling, the whelps scrambling after him.', [
        ("Have fun with that.", "", 0, PEACE, PEACE, ""),
    ], {"emote": ROAR, "leaves": "0"}),
    907: ('"Lies!" Grik\'nir bares his tusks. "I KNOW lies, little one. I tell dem every day." He spreads his claws. "Now '
          'you die cold."', [
        ("Fine.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": LAUGH}),
    908: ('While Grik\'nir gloats to his whelps, you slip around the pile of frozen bones. You\'re right behind him.', [
        ("Strike!", "", 0, AMBUSH, AMBUSH, ""),
        ("Lose your nerve and step back out.", "", 0, 905, 905, ""),
    ], {"speaker": 0}),
    909: ('A frozen bone cracks under your foot. Grik\'nir spins around, grinning. "Sneaky. I like sneaky. Sneaky taste '
          'better."', [
        ("Ugh.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": LAUGH}),
    910: ('"Ha! Dat I like." Grik\'nir licks his tusks, considering you. "...No."', [
        ("Worth a try.", "", 0, 905, 905, ""),
    ], {"emote": LAUGH, "patience": -1}),
    990: ('"ENOUGH!" Frost explodes from Grik\'nir\'s claws. "Now you die cold!"', [
        ("Bring it.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": ROAR}),
}


# ---- the story: the Frostmane (tools/story.py, thread "frostmane")
from dialogue_defs import story_on as _story21  # noqa: E402
for _n in (603, 605, 615, 618):
    _story21(DIALOGUE, _n, "scouts_gone")
_story21(DIALOGUE, 618, "rep:frostmane+1")
_story21(DIALOGUE, 609, "scouts_gone,grik_hurried")
_story21(DIALOGUE, 904, "whelps_fled,lean+1")
_story21(DIALOGUE, 906, "grik_hunts_vejrek")
