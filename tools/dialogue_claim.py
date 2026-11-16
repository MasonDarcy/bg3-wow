"""Claim Jumpers - Coldridge Valley, encounter 7. Grumbold Coppervein (1), a surly dwarf prospector, and two hired
diggers (2, 3) are sure you've come to steal their gold.

The truth: the "gold" is pyrite. Grumbold bought the claim from a stranger in Kharanos who left in a hurry.
Clues:
  bought   the seller was "in an awful hurry to leave"                         (ask what they're digging for)
  pyrite   the "gold" grows in neat cubes, crumbles black, and stinks of sulfur (look at the seam)
  unpaid   the diggers haven't seen a copper in three weeks                     (ask the diggers)
Paths (every one earned with a clue): spot the pyrite (Investigation to study the seam, then Persuasion to convince him - or
Fire Bolt a cube); History - the seller's claim was never on the rolls; turn the unpaid diggers (they walk, and Grumbold
loses heart); the dwarf kinship line. Failed checks start the fight or cost patience; Grumbold has 3 patience.
"""
from dialogue_defs import END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, RUDE, SHOUT, need

SETTINGS = {7: {"patience": 3, "snap": 790}}
START = {7: (701, 'Grumbold grunts without looking up. "Still here? Go on, I\'ve diggin\' to do."')}


def hub():
    return [
        ("What are you digging for?", "", 0, 710, 710, "", ONCE),
        ("Take a close look at the seam.", "Investigation", 12, 711, 723, "", ONCE),
        ("Those cubes crumble black and the air stinks of sulfur. That's pyrite. Fool's gold.", "Persuasion", 14, 706, 719, "",
         need("pyrite", once=True)),
        ("Touch a flame to one of the cubes. Gold melts; pyrite smokes.", "", 0, 720, 720, "spell:Fire Bolt",
         need("pyrite")),
        ("Every Coppervein claim is on the rolls in the Hall of Explorers. This one isn't. He had nothing to sell.",
         "History", 15, 721, 722, "", need("bought", once=True)),
        ("Ask the diggers how the work is going.", "", 0, 712, 712, "", ONCE),
        ("(To the diggers) No gold, no pay. Is a pick-fight with {{a wizard|an armed fighter}} in your contract?", "Intimidation", 14, 713, 717, "",
         need("unpaid", once=True)),
        ("Clan Coppervein? My granda drank with yer granda. Put the pick down, cousin.", "", 0, 708, 708, "Dwarf", ONCE),
        ("Is that gold? Can I have some?", "", 0, 715, 715, "", ONCE),
        ("Enough talk. Draw your weapon.", "", 0, FIGHT, FIGHT, ""),
        ("I'll leave you to your digging.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    701: ("Oi! You there, wee one - that's far enough. This seam's staked an' sealed by Clan Coppervein, and every "
          "claim-jumpin' sneak in the valley's been sniffin' round it. You've the look of a sneak about ye.",
          hub(), {"emote": POINT}),
    716: ('Grumbold folds his arms. "Well? Say yer piece or clear off."', hub()),

    702: ('Grumbold looks you up and down. "Hmph. Ye don\'t look like ye could lift a pick, never mind haul off a cart o\' '
          'ore. Fine. Off with ye - and if ye see any Rockjaws, send \'em my way."', [
        ("Good luck with the digging.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    703: ('"Passin\' through, is it? That\'s what the last one said, right before me best pick went missin\'." He cracks his '
          'knuckles. "Lads - teach this one some manners."', [
        ("Have it your way.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": RUDE}),
    704: ("Grumbold's eyes flick to the frost crackling over your fingertips, then to his diggers. Nobody moves. "
          '"...Bah. Not worth the trouble. Go on, then. Git."', [
        ("Wise choice.", "", 0, PEACE, PEACE, ""),
    ]),
    705: ('He laughs - a deep, nasty sound. "Ye hear that, lads? The wee thing\'s threatenin\' us!" The diggers level their '
          'blunderbusses.', [
        ("So be it.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": LAUGH}),
    706: ('Grumbold squints at the rock, then at the yellow cubes, then at you. He scrapes one with his thumbnail. It '
          'crumbles to black dust. His face falls. / "...Pyrite. Three weeks diggin\' fool\'s gold." He spits. "Ye\'ve an '
          'eye on ye, wee one. Go on - I\'ve a fella in Kharanos to find."', [
        ("Better luck with the next seam.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    707: ('You point at a glittering streak. Grumbold\'s eyes go wide. "That\'s the good stuff, ye daft wee thing - that\'s '
          'GOLD!" He hefts his pick. "And now ye know where it is. Can\'t have that."', [
        ("...Oops.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": EXCLAIM}),
    708: ('"Ye\'re kin?" He peers at your beard, then roars with laughter. "Ha! Why didn\'t ye say so? Any friend o\' the clan '
          'can walk where they like. Mind the troggs, cousin."', [
        ("Stone keep you, cousin.", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),

    710: ('"Gold, wee one! A seam of it - glitters like a king\'s teeth." He thumps the rock face proudly. "Bought the claim '
          'off a fella in Kharanos for every coin I had." He frowns. "Fella seemed in an awful hurry to leave, now I think '
          'on it."', [
        ("Did he.", "", 0, 716, 716, ""),
    ], {"emote": POINT, "sets": "bought"}),
    711: ('You look past Grumbold at the rock face. It glitters gold, all right - in neat little cubes, too square to be '
          'natural-looking. The air down here stinks of rotten eggs, and where his pick has scraped, the "gold" has '
          'crumbled to greenish-black dust.', [
        ("Hm.", "", 0, 716, 716, ""),
    ], {"speaker": 0, "sets": "pyrite"}),
    712: ('"Work\'s fine," the digger mutters, with a glance at Grumbold. "Pay\'s not. Three weeks and not a copper. He says we '
          'get paid when the gold comes out."', [
        ("And when's that?", "", 0, 718, 718, ""),
    ], {"speaker": 2, "emote": RUDE, "sets": "unpaid"}),
    718: ('The digger shrugs. "Ask him." / Grumbold doesn\'t meet anyone\'s eye.', [
        ("I see.", "", 0, 716, 716, ""),
    ], {"speaker": 2}),
    713: ('The diggers look at each other, then at Grumbold. "...Three weeks," one says. "Not a copper." They shoulder their '
          'blunderbusses and walk off down the valley. / Grumbold watches them go, then sits down heavily on a rock. "Well. '
          'That\'s that, then." He looks very old, suddenly.', [
        ("Just you now, Grumbold. Still want to fight?", "", 0, 714, 714, ""),
    ], {"speaker": 2, "leaves": "2,3"}),
    714: ('"Fight?" Grumbold laughs without any humour in it. "No, lass, lad, whatever ye are. I want a drink." He waves you '
          'on. "Go. Leave an old fool to his rocks."', [
        ("Take care of yourself.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    717: ('"Our contract," the digger says slowly, "says we fight whoever he points at." Grumbold points at you.', [
        ("Ah.", "", 0, FIGHT, FIGHT, ""),
    ], {"speaker": 2, "emote": POINT}),
    715: ('Grumbold\'s knuckles whiten on his pick. "Ye SEE, lads? SNEAK!"', [
        ("I was joking!", "", 0, 716, 716, ""),
    ], {"emote": SHOUT, "patience": -2}),
    719: ('"Pyrite?" Grumbold goes purple. "PYRITE? I\'ve been diggin\' rock since before yer granda grew his first '
          'whisker! Don\'t ye tell ME what\'s gold!" / He jabs a stubby finger at the seam. You can\'t quite get the words '
          'out to explain it, and the diggers are fingering their blunderbusses.', [
        ("...Forget I said anything.", "", 0, 716, 716, ""),
    ], {"emote": SHOUT, "patience": -2}),
    720: ('A spark leaps from your finger to the nearest cube. It doesn\'t melt - it hisses, spits, and gives off a stinking '
          'yellow smoke. Grumbold reels back, coughing. / "...That\'s no gold." He prods the blackened lump with his pick. '
          '"That\'s rotten-egg rock. Three weeks diggin\' fool\'s gold." He spits. "Go on, wee one. I\'ve a fella in '
          'Kharanos to find."', [
        ("Better luck with the next seam.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    721: ('Grumbold opens his mouth to argue - and shuts it again. "...Not on the rolls." He sits down hard on the cart. '
          '"Every coin I had. For a claim he never owned." He looks up at you, and the fight\'s gone out of him. "Go on, '
          'wee one. I\'ve a fella in Kharanos to find, and a long walk to think about what I\'ll say to him."', [
        ("Good luck finding him.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    722: ('You reach for the details - which hall, which roll, who keeps it - and come up empty. "The ROLLS?" '
          'Grumbold\'s beard bristles. "Ye think a Coppervein doesn\'t know his own clan\'s business? Ye\'ve '
          'never set foot in the Hall o\' Explorers in yer life!" / The diggers snicker.', [
        ("...Maybe not.", "", 0, 716, 716, ""),
    ], {"emote": SHOUT, "patience": -2}),
    723: ('You squint past Grumbold at the rock face. It glitters gold in the lamplight - a lot of it. As far as you can '
          'tell, the old dwarf has struck it rich.', [
        ("Hm.", "", 0, 716, 716, ""),
    ], {"speaker": 0}),
    790: ('"That\'s IT." Grumbold hefts his pick. "Lads - teach this one some manners!"', [
        ("So be it.", "", 0, FIGHT, FIGHT, ""),
    ], {"emote": SHOUT}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 701, wager('Dice, then. Three each, high roll. I win, you let me be - you win, you keep my silver.', "dice", 200, 771, 772))
DIALOGUE.update({
    771: ('Grumbold glares at the dice as if they\'d bitten him. "Bah! Dice never did like me." He spits. "A wager\'s a wager, wee one. Off wi\' ye."', [
        ("Pleasure doing business.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    772: ('"Ha! Yer silver\'s mine, sneak!" He bites the coin. "Now clear off - or would ye like to lose the rest the hard way?"', [
        pay('(Hand him two silver more to forget he saw you.)', 200, SOUR),
        wager('Double or nothing.', "dice", 400, 771, 773, ONCE),
        ("I'll take it back with steel.", "", 0, FIGHT, FIGHT, ""),
        ('(Leave, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    773: ('"Two in a row! The stone loves me today." He pockets the lot. "Now git, before I lose me temper."', [
        pay('(Pay him two silver more to be left alone.)', 200, SOUR),
        ("Then I'll have it back the hard way.", "", 0, FIGHT, FIGHT, ""),
        ('(Leave, lighter still.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Coppervein claim (tools/story.py, thread "copperveins")
from dialogue_defs import story_on  # noqa: E402
for _n in (706, 720, 721):
    story_on(DIALOGUE, _n, "grumbold_knows,lean+1")      # he learns the truth: fool's gold, a swindler
story_on(DIALOGUE, 708, "grumbold_kin")                  # kin: he lets you pass, still digging
story_on(DIALOGUE, 714, "grumbold_broke")                # his diggers walk out on him
