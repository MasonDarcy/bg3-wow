"""The Tinker's Grudge - Coldridge Valley, encounter 8. A small mystery you can solve by listening.

Fizzik Sparkwrench (1), a gnome tinker, is sure a wizard stole his frost-coil schematics. The truth: his apprentice
Nim (2) took them to copy, with Fizzik's spare key, scribbling by lamplight all night. Brakk Ironsides (3) is hired
muscle who can't read.

Clues (each one a "clue" the engine remembers):
  ink        Fizzik: his frost-ink glows blue in the cold, so he never needs a lamp           (ask about the schematics)
  glow       a faint blue light leaks from the satchel Nim is clutching                       (look around the camp)
  scratching Brakk heard "the wee one" scratching away by lamplight all night                 (ask Brakk)
  askedwho   Fizzik dismisses Nim ("can barely read a pressure dial") - though Nim says he can (ask who else was there)
Solutions:
  ink + glow           "Why is Nim's satchel glowing?" - no roll at all
  scratching / glow    Persuasion or Intimidation on Nim, with advantage from the other clue
  askedwho + INT 14    point out that Nim is a trained tinker
  Arcana (design flaw) or Deception (blame a trogg): the problem goes away, the mystery doesn't get solved
Fizzik has 3 patience. Silly or insulting replies cost it; calming him restores it. At 0 he snaps (830): a fight.
A failed check is never shrugged off: every one ends in the fight, each with its own escalation - unless the problem
was already solved (the Arcana rune, 813): after that, a check gone wrong or lost patience ends at 831 instead
(no fight, half XP).
"""
from dialogue_defs import (APPLAUD, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, ROAR, RUDE, SHOUT, SHY,
                           SOUR, need)

SETTINGS = {"patience": 3, "snap": 830, "sour": 831}


def hub():
    return [
        ("I didn't take anything. Calm down and tell me exactly what happened.", "Persuasion", 14, 803, 804, "", ONCE),
        ("What exactly was in these schematics?", "", 0, 805, 805, "", ONCE),
        ("Who else was in camp last night?", "", 0, 806, 806, "", ONCE),
        ("Take a closer look at the camp.", "", 0, 808, 808, "", ONCE),
        ("Brakk. Did you see anything last night?", "", 0, 807, 807, "", need("askedwho", once=True)),
        ("You said your frost-ink glows blue in the cold. So why is Nim's satchel glowing?", "", 0, 810, 810, "",
         need("ink,glow")),
        ("Nim. What were you writing by lamplight all night?", "Insight", 15, 810, 811, "",
         need("scratching", adv="glow", once=True)),
        ("Out with it, Nim. What's in the satchel?", "Intimidation", 15, 810, 811, "",
         need("glow", adv="scratching", once=True)),
        ("Only a trained tinker can read frost-script, you said. You have an apprentice.", "", 0, 812, 812, "INT>=14",
         need("askedwho")),
        ("Fizzik. Friend. We'll solve this together.", "", 0, 826, 826, "CHA>=13", ONCE),
        ("One tinker to another: I've no use for anyone else's designs. I build my own.", "", 0, 819, 819, "Gnome", ONCE),
        ("Have you tried checking your other pockets?", "", 0, 817, 817, "", ONCE),
        ("It was the dwarf. Obviously. Look at him.", "", 0, 818, 818, "", need("askedwho", once=True)),
        ("You want a fight, tinker? You've got one.", "", 0, FIGHT, FIGHT, ""),
        ("I don't have time for this.", "", 0, END, END, ""),
    ]


BACK = 802

DIALOGUE = {
    801: ('{{"YOU! Robes, pointy hat, smug look - another wizard. Where are they? My frost-coil schematics vanished in the '
          'night, and the only people in this valley who could even READ them are me and... well. You."|'
          '"YOU! Sword, shield, hired-muscle swagger. Who sent you? My frost-coil schematics vanished in the night, and '
          'somebody paid somebody to fetch them. Somebody with a sword, I\'ll wager. Where are they?"}}',
          hub(), {"emote": POINT}),
    802: ('Fizzik drums his fingers on his tool belt. "Well? I\'m WAITING."', hub()),

    # ---- calming him down
    803: ('Fizzik takes a long, whistling breath through his nose. "Fine. FINE. I keep them in a locked case. This '
          'morning - open. No scratches, no forced latch. Whoever did it had a key, and I sleep with mine." He pats his '
          'belt. "There\'s a spare, of course. It\'s in my... it\'s..." He pats his belt again, slower. "...It\'s somewhere."', [
        ("Who else was in camp last night?", "", 0, 806, 806, "", need("!askedwho", once=True)),
        ("A missing spare key. Interesting.", "", 0, BACK, BACK, ""),
    ], {"emote": QUESTION, "patience": 1, "sets": "key"}),
    804: ('"DON\'T tell me to calm down! Telling a gnome to calm down is like telling a steam valve to relax - it only '
          'makes the whistling WORSE!" He jabs a finger at you. "Brakk! Hold this one down while I check their pockets!" / '
          'Brakk sighs, and hefts his hammer.', [
        ("Over my dead body.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),

    # ---- the schematics
    805: ('"A frost-coil! It keeps a forge-room as cold as a glacier in midsummer - the smiths of Ironforge will pay a '
          'FORTUNE for it." He lowers his voice. "Drawn in my own frost-ink, too. It glows blue whenever it\'s cold, so I '
          'can work all night without a lamp. Took me a month to brew."', [
        ("Frost-coils need a regulating rune or they freeze solid. Did yours have one?", "Arcana", 15, 813, 814, "", ONCE),
        ("Glowing ink. Very subtle, for a secret.", "", 0, 820, 820, ""),
        ("Let's get back to who took them.", "", 0, BACK, BACK, ""),
    ], {"emote": EXCLAIM, "sets": "ink"}),
    813: ('Fizzik freezes. "A regulating rune... no. No, it didn\'t have one." He goes pale - then starts to giggle. '
          '"So whoever builds from them turns into an ice sculpture! Ha! Let the thief keep them!" He wipes his eyes. '
          '{{"You\'ve a sharp mind, wizard. I take back the smug part. Mostly."|"You\'ve a sharp mind for a sellsword. I '
          'take back the swagger part. Mostly."}}', [
        ("Then we're done here. Good luck, tinker.", "", 0, PEACE, PEACE, ""),
        ("Still - aren't you curious who took them?", "", 0, BACK, BACK, ""),
    ], {"emote": LAUGH, "patience": 1}),
    814: ('"A regulating WHAT? There\'s no such thing!" Fizzik\'s face goes from pink to purple. "You\'re making it up - and '
          'only a thief would bluff that badly. Brakk - FLATTEN them!"', [
        ("I really should have read more.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
    820: ('Fizzik\'s ears go red. "It\'s SUBTLE to people who aren\'t SNOOPING."', [
        ("Of course.", "", 0, BACK, BACK, ""),
    ], {"emote": SHOUT, "patience": -1}),

    # ---- who else was there
    806: ('"Brakk - I pay him to stand there looking large - and my apprentice, Nim. Brakk can\'t read a tavern sign, and '
          'Nim-" / "I can read a little, master!" squeaks the apprentice. "You\'ve been teaching me!" / Fizzik doesn\'t even '
          'look round. "Nim can barely read a pressure dial. Which leaves YOU."', [
        ("Your apprentice just said he can read.", "", 0, 821, 821, "", ONCE),
        ("Maybe a trogg took them. I saw one running toward the caves last night.", "Deception", 16, 815, 816, "", ONCE),
        ("Let me ask around.", "", 0, BACK, BACK, ""),
    ], {"emote": POINT, "sets": "askedwho"}),
    821: ('Fizzik waves a hand. "He can read the word \'gear\'. Frost-script is another matter entirely - it took ME six '
          'years." / Nim stares very hard at his boots.', [
        ("If you say so.", "", 0, BACK, BACK, ""),
    ]),
    815: ('"A trogg? In the caves?" Fizzik is already stuffing tools into his pack. "Those filthy, illiterate... of COURSE. '
          'Brakk - lanterns! We\'re going trogg hunting!" / Behind his back, Nim sags with relief.', [
        ("Happy hunting.", "", 0, PEACE, PEACE, ""),
    ], {"emote": EXCLAIM}),
    816: ('"A trogg. Opened a LOCKED case. Without a scratch. And then read the labels to know which scrolls to take?" '
          'Fizzik\'s eye twitches. "Do I LOOK like an idiot to you? Brakk - this one\'s lying through their teeth!"', [
        ("It was worth a try.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),

    # ---- Brakk
    807: ('Brakk shrugs, which takes a while. "I don\'t see things, {{wizard|friend}}. I stand near things." He thinks about it. '
          '"Heard scratching all night, though. The wee one, up by lamplight. Figured it was mice in boots." / Behind him, '
          'Nim drops a wrench.', [
        ("Mice in boots. Of course.", "", 0, BACK, BACK, ""),
    ], {"speaker": 3, "sets": "scratching"}),
    818: ('"Me?" Brakk looks genuinely hurt. "I can\'t read me own name, {{wizard|friend}}. Want me to sign a confession? I\'ll use '
          'the hammer." / "He can\'t READ, you dolt," Fizzik snaps. "Do try to keep up."', [
        ("Right. Sorry, Brakk.", "", 0, BACK, BACK, ""),
    ], {"speaker": 3, "emote": ROAR, "patience": -2}),

    # ---- looking around
    808: ('You take in the camp. A cart of brass gears and copper coils. A cold firepit. Brakk, leaning on his warhammer, '
          'profoundly bored. Nim, hugging a leather satchel to his chest as if it might fly away. It\'s cold enough to see '
          'your breath - and from under the satchel\'s flap leaks a faint, steady blue light.', [
        ("Hm.", "", 0, BACK, BACK, ""),
    ], {"sets": "glow"}),

    # ---- leaning on Nim
    811: ('"W-writing? Nothing! Letters! To my mother!" Nim squeaks, clutching the satchel tighter - and bursts into tears. / '
          'Fizzik steps between you, trembling with rage. "First my schematics, now you\'re bullying my APPRENTICE? Brakk!"', [
        ("Wait - that's not what I-", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 2, "emote": NO}),
    812: ('Fizzik opens his mouth to snap at you - and stops. Slowly, very slowly, he turns to look at his apprentice. / '
          '"...Nim. You HAVE been studying frost-script. Haven\'t you." / Nim makes a noise like a kettle.', [
        ("Go on, Nim. Tell him.", "", 0, 810, 810, ""),
    ], {"emote": QUESTION}),

    # ---- the truth
    810: ('Every eye turns to Nim. The blue glow from his satchel is impossible to miss now. His lip trembles. / "I - I only '
          'wanted to COPY them, master! To learn! You never let me near the good stuff - it\'s always \'sweep the shop, Nim\', '
          '\'oil the gears, Nim\'..." He pulls out a roll of softly glowing schematics - and the spare key with it.', [
        ("Go easy on him, Fizzik. He wanted to learn from the best.", "Persuasion", 14, 822, 823, ""),
        ("He copied them by lamplight, onto plain paper - and still got them to glow. Look at his work.", "", 0, 825, 825,
         "INT>=14", need("scratching,ink")),
        ("Your apprentice is a thief. Deal with him however you like.", "", 0, 824, 824, ""),
    ], {"speaker": 2, "emote": SHY}),
    822: ('Fizzik opens his mouth to shout... then looks at the copy in Nim\'s shaking hands. The lines are neat. Careful. '
          'Almost as good as his own. / "...The best, eh?" He clears his throat. "Fine. FINE. From tomorrow you\'re on '
          'frost-coils, Nim. Under SUPERVISION." / Nim beams. Brakk, unexpectedly, claps.', [
        ("Glad that's settled.", "", 0, PEACE, PEACE, ""),
    ], {"emote": APPLAUD}),
    823: ('"Go EASY? He picked my LOCK - and you\'re taking his side?" Fizzik looks from Nim to you, and his eyes narrow. '
          '"Hold on. A {{wizard|sellsword}} turns up the very morning my schematics vanish, and defends the thief... You were in on it! '
          'Brakk - get them both!" / Nim dives behind the cart.', [
        ("This is a misunderstanding!", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
    824: ('Fizzik snatches the schematics and the key. "Brakk - take his tools." / Brakk does, gently. Nim doesn\'t say a word. '
          'Fizzik turns back to you, suddenly deflated. "...Thank you. I suppose. Go on."', [
        ("Right.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    825: ('Fizzik takes the copy and holds it up. Where Nim ran out of frost-ink he improvised - lamp-black and ground mica, '
          'by the look of it. It shouldn\'t work. It glows anyway. / Fizzik is quiet for a long moment. "...That\'s clever, '
          'Nim. That\'s actually clever." / Nim looks like he might faint.', [
        ("He learned from the best.", "", 0, PEACE, PEACE, ""),
    ], {"emote": APPLAUD}),

    # ---- gnome / charisma asides
    819: ('"Your own designs, eh?" Fizzik squints at your sleeves. "Gnomeregan school, by those burn marks. Hmph. A proper '
          'tinker doesn\'t steal - we merely improve upon." He sniffs. "Only Gnomeregan-trained hands can read frost-script '
          'anyway. Me. You. And..." He trails off, frowning at nothing in particular.', [
        ("And...?", "", 0, BACK, BACK, ""),
    ], {"emote": APPLAUD, "patience": 1}),
    826: ('You smile, and somehow it works. Fizzik deflates like a punctured bellows. "...Together. Yes. Fine. I\'m - sorry I '
          'shouted. It\'s been a long night."', [
        ("Let's start at the beginning.", "", 0, BACK, BACK, ""),
    ], {"patience": 2}),

    # ---- silliness
    817: ('"I have FOURTEEN pockets," Fizzik says through his teeth. "I have checked every one. Twice. Brakk checked the one '
          'I can\'t reach." / "Wasn\'t pleasant," Brakk adds.', [
        ("Fair enough.", "", 0, BACK, BACK, ""),
    ], {"emote": SHOUT, "patience": -1}),

    # ---- a solved problem, soured: after the Arcana rune (813) any failure or lost patience lands here, not in a fight
    831: ('Fizzik throws up his hands. "No. NO. You found the flaw - I\'m grateful, truly - and now you want to start '
          'interrogating my APPRENTICE?" He steps in front of Nim. "The schematics are worthless anyway. We\'re done. '
          'Off you go, {{wizard|sellsword}}." / Brakk shifts his hammer, meaningfully. Nim won\'t meet your eyes.', [
        ("...Fine. I'm going.", "", 0, SOUR, SOUR, ""),
    ], {"emote": RUDE}),

    # ---- out of patience
    830: ('"ENOUGH!" Fizzik\'s voice cracks into a squeak. "I\'ve wasted enough breath on you. Brakk - FLATTEN them!" / '
          'Brakk sighs, and lifts his hammer.', [
        ("So be it.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
}


# ---- the story: the Exiles of Gnomeregan (tools/story.py, thread "exiles")
from dialogue_defs import story_on as _story10  # noqa: E402
_story10(DIALOGUE, 813, "fizzik_flaw,fizzik_friend")
_story10(DIALOGUE, 815, "fizzik_friend")
_story10(DIALOGUE, 822, "nim_forgiven,fizzik_friend,lean+1")
_story10(DIALOGUE, 825, "nim_forgiven,fizzik_friend,lean+1")
_story10(DIALOGUE, 824, "nim_punished,fizzik_friend")
