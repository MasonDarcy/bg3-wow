"""SPOILERS. Razorman Christmas, Act IV - Razor Hill and Durotar (dnd zone 45, level 6; 9000 XP).

Within sight of Orgrimmar's walls: the last preparations. The Durotar Razormane, Razor Hill's garrison, a Smokywood
wagon of costumes, Kul Tiran powder, the orphans' letters - and the Burning Blade, who'd like the Warchief's feast night
to go very badly for everyone. Then the planning fire, where the heroes choose how they go in (story flag plan_*), and
that choice is real: Act V opens on different lines, one encounter can vanish, and the doors that are easy for one plan
are shut to the others (tools/rm_act5.py).

  328 Kreenig's Band            the Durotar Razormane, starving and bitter (talk; the Giant Gift)
  329 Gar'Thok's Garrison       Razor Hill's commander, enforcing the decree (talk; the garrison pass)
  330 The Smokywood Wagon       a goblin with a wagon of costumes nobody can sell (talk; the Revelers' Masquerade)
  331 The Tiragarde Powder      Kul Tiran marines and their black powder (fight; the Sappers' Road)
  332 The Orphans' Letters      Razor Hill's orphans wrote to Great-father Winter (talk)
  333 The Dustwind Ritual       Searer Krazz and the Burning Blade, waiting for the feast night (the act's climax: a
                                boss fight with phases and a lair; clearing it takes a lair action off the Warchief)
  334 The Planning Fire         Old Quillmother Sowtusk and the choice (talk; plan_masque / plan_sappers / plan_gift /
                                plan_bold)
"""
from dialogue_defs import (END, FIGHT, PEACE, SOUR, AMBUSH, EXCLAIM, LAUGH, NO, ROAR, RUDE, BOW, CHEER, ONCE,  # noqa: F401
                           need, wager, pay, retell)
from rm_defs import G, narr, say

NPCS = {
    9100051: (3438, "Kreenig Snarlsnout", "Durotar Razormane", [6115], (0, 0, 0)),
    9100052: (3111, "Razormane Battleguard", "Durotar Razormane", [1218], (0, 0, 0)),
    9100053: (3139, "Gar'Thok", "Razor Hill", [3736], (0, 0, 0)),
    9100054: (13420, "Nixxie Copperpinch", "Smokywood Pastures", [13344], (0, 0, 0)),
    9100055: (14451, "Matron Gruffhild", "Razor Hill Orphanage", [14499], (0, 0, 0)),
    9100056: (4421, "Old Quillmother Sowtusk", "Razorfen", [4642], (0, 0, 0)),
    9100057: (3204, "Searer Krazz", "Burning Blade", [240], (0, 0, 0)),
}

STATS = {
    9100051: ("Kreenig Snarlsnout - a Razormane war-boss", 16, 60, 9, 18, 12, 16, 9, 11, 12, "Tusked Glaive", 7,
              "1d10+4", "Slashing", "Javelin", 6, "1d6+4", "Piercing", 12, 700, ""),
    9100052: ("Razormane Battleguard - a Durotar Razormane", 15, 45, 9, 16, 12, 15, 8, 10, 8, "Spear", 6, "1d8+4",
              "Piercing", "Javelin", 6, "1d6+4", "Piercing", 12, 450, ""),
    9100053: ("Gar'Thok - Razor Hill's commander", 17, 65, 9, 18, 11, 16, 11, 13, 13, "Greataxe", 7, "1d12+4",
              "Slashing", "", 0, "", "Slashing", 0, 1100, ""),
    9100054: ("Nixxie Copperpinch - a Smokywood goblin", 13, 35, 9, 9, 16, 12, 14, 12, 15, "Candy-Cane Shiv", 6,
              "1d4+3", "Piercing", "Popper Pistol", 6, "1d8+3", "Piercing", 15, 450, ""),
    3129: ("Kul Tiras Marine - a Tiragarde marine", 16, 45, 9, 16, 12, 15, 10, 11, 10, "Cutlass", 6, "1d8+4",
           "Slashing", "Musket", 6, "1d10+2", "Piercing", 24, 500, ""),
    3128: ("Kul Tiras Sailor - a Tiragarde sailor", 14, 38, 9, 15, 13, 14, 9, 10, 10, "Boarding Axe", 6, "1d8+3",
           "Slashing", "", 0, "", "Slashing", 0, 400, ""),
    9100055: ("Matron Gruffhild - keeper of Razor Hill's orphans", 13, 40, 9, 15, 10, 14, 11, 15, 14, "Ladle", 5,
              "1d6+3", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 450, ""),
    3197: ("Burning Blade Fanatic - a fire-cultist", 15, 50, 9, 16, 13, 15, 10, 10, 11, "Burning Blade", 7, "1d10+4",
           "Slashing", "", 0, "", "Slashing", 0, 450, "Fire"),
    3198: ("Burning Blade Apprentice - a fel caster", 13, 40, 9, 10, 14, 13, 16, 12, 13, "Dagger", 5, "1d4+3",
           "Piercing", "Fel Bolt", 7, "3d8", "Fire", 18, 450, "Fire"),
    9100057: ("Searer Krazz - the Burning Blade's fire-priest in Dustwind Cave", 15, 85, 9, 14, 14, 15, 13, 12, 16,
              "Burning Blade", 7, "1d10+4", "Fire", "Fel Bolt", 7, "3d8", "Fire", 18, 1200, "Fire"),
    9100056: ("Old Quillmother Sowtusk - a Razorfen elder", 13, 40, 9, 9, 11, 13, 14, 17, 15, "Thorn Staff", 4, "1d6+1",
              "Bludgeoning", "Bramble Bolt", 7, "3d8", "Piercing", 18, 600, ""),
}

ZONE_ID = 45
ENCOUNTERS = [
    (328, ZONE_ID, "Kreenig's Band", 11, 30, 1300, 0, "", [
        (G + 501, 9100051, 461.1, -4298.4, 25.2, 1.50),
        (G + 502, 9100052, 467.0, -4303.0, 25.2, 1.60),
        (G + 503, 9100052, 455.0, -4293.0, 25.2, 1.40),
    ]),
    (329, ZONE_ID, "Gar'Thok's Garrison", 10, 30, 1300, 0, "", [
        (G + 511, 9100053, 217.1, -4716.4, 15.5, 0.10),
    ]),
    (330, ZONE_ID, "The Smokywood Wagon", 10, 28, 1200, 0, "", [
        (G + 521, 9100054, 442.7, -4846.0, 27.9, 2.60),
    ]),
    (331, ZONE_ID, "The Tiragarde Powder", 13, 30, 1300, 0, "", [
        (G + 531, 3129, -271.6, -5116.3, 21.1, 1.20),     # the courtyard, not the keep's upper floor (a stair
        (G + 532, 3128, -268.2, -5120.5, 24.3, 1.40),     # climb mid-fight stalled the playthrough at round 79)
    ]),
    (332, ZONE_ID, "The Orphans' Letters", 10, 28, 1100, 0, "", [
        (G + 541, 9100055, 219.7, -4614.9, 17.0, 4.70),
    ]),
    (333, ZONE_ID, "The Dustwind Ritual", 13, 30, 1800, 0, "", [
        (G + 553, 9100057, 784.0, -4775.5, 36.7, 2.70),
        (G + 551, 3197, 781.0, -4772.9, 36.7, 2.80),
        (G + 552, 3198, 787.0, -4778.0, 36.7, 2.60),
    ]),
    (334, ZONE_ID, "The Planning Fire", 10, 28, 1000, 0, "", [
        (G + 561, 9100056, 51.0, -4468.1, 48.8, 4.70),
    ]),
]

SETTINGS = {
    328: {"patience": 2, "snap": 32890, "meter": "Hunger", "sour": 32880},
    329: {"patience": 3, "snap": 32990, "meter": "Suspicion", "sour": 32980},
    330: {"patience": 3, "snap": 33090, "meter": "Patience"},
    332: {"patience": 3, "snap": 33290, "meter": "Trust", "sour": 33280},
    334: {"patience": 9, "snap": 33490, "meter": "Night"},
}
START = {
    328: (32801, "Kreenig's fire is banked. The Razormane are sharpening spears."),
    329: (32901, "The west gate stands open. The garrison is at its fires."),
    330: (33001, "The Smokywood wagon has gone; wheel-ruts lead toward Orgrimmar."),
    332: (33201, "The orphanage window is lit. Somebody inside is singing."),
    334: (33401, "The planning fire has burned down to embers. The plan is made."),
}


def kreenig_hub():
    return [
        ("(Look round the Razormane camp.)", "Perception", 13, 32802, 32803, "", ONCE),
        ("Kragtusk of the Barrens Razormane rides with us. Will Durotar's Razormane sit by the fire?", "Persuasion",
         16, 32804, 32805, "", need("story:razormane_allied", once=True)),
        ("(Open one of the rescued Thornfeast food sacks and share it out.)", "", 0, 32806, 32806, "",
         need("hungry", once=True)),
        ("Orgrimmar has your tree too, Kreenig - every tree in the Barrens, if the Warchief gets his way.",
         "Deception", 16, 32807, 32805, "", ONCE),
        ("(Challenge him to the Razormane spear-dance.)", "Acrobatics", 16, 32808, 32805, "", ONCE),
        ("(Start the Razormane hunger-song. Every Razormane pup knows it. It is mostly growling.)", "", 0, 32809,
         32809, "Razormane", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the Razormane be.", "", 0, END, END, ""),
    ]


def garthok_hub():
    return [
        ("(Read the old orc.)", "Insight", 14, 32902, 32903, "", ONCE),
        ("Grunt Thokk is home in Razor Hill because we bound his ankle and sent him. Ask him.", "", 0, 32904, 32904, "",
         need("story:thokk_spared", once=True)),
        ("You stood at the Warchief's side at Durnholde. He never cancelled anything then.", "History", 15, 32905,
         32906, "", ONCE),
        ("We're carters for Smokywood. The Warchief's ordered his feast goods back. Here are our papers.", "Deception",
         17, 32907, 32906, "", ONCE),
        ("Your grunts want their Winter Veil. So do you. Give us a pass and we'll see they get it.", "Persuasion", 16,
         32908, 32906, "", need("", adv="tired", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the garrison.", "", 0, END, END, ""),
    ]


def nixxie_hub():
    return [
        ("(Look over the wagon's stock.)", "Investigation", 13, 33002, 33003, "", ONCE),
        pay("(Buy a crate of Winter Reveler costumes.)", 3000, 33004, {"once": True}),
        wager("Twenty-one, for the costumes.", "cards", 1000, 33004, 33005, {"once": True}),
        ("The Crossroads is singing again, decree or no decree. They'll buy every lantern you've got.", "", 0, 33006,
         33006, "", need("story:crossroads_rallied", once=True)),
        ("End the decree and Smokywood sells out by midnight. Help us do it.", "Persuasion", 15, 33007, 33005, "",
         need("", adv="stuck", once=True)),
        ("(While she counts, lift a crate off the back.)", "Sleight of Hand", 16, 33008, 33005, "", ONCE),
        ("(Try on a Winter Reveler costume. Quills through the beard and all. Strike a pose.)", "", 0, 33009, 33009,
         "Bristleback", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her to her wagon.", "", 0, END, END, ""),
    ]


def matron_hub():
    return [
        ("(Look at the letters on her table.)", "Perception", 12, 33202, 33203, "", ONCE),
        ("We're going to Orgrimmar. We'll put the letters in the Warchief's own hands.", "Persuasion", 15, 33204,
         33205, "", need("", adv="letters", once=True)),
        ("(Play Great-father Winter for the children - beard of snow, voice of thunder.)", "Performance", 14, 33206,
         33205, "", ONCE),
        ("(Ask Mangletooth to carve a toy for every child at the window.)", "", 0, 33207, 33207, "",
         need("story:mangletooth_freed", once=True)),
        ("(Look the matron in the eye: you're not here to hurt anyone.)", "Insight", 14, 33208, 33205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the orphans in peace.", "", 0, END, END, ""),
    ]


def planning_hub():
    return [
        ("(Ask the Quillmother what each way in will cost.)", "", 0, 33402, 33402, "", ONCE),
        ("The Revelers' Masquerade: we walk in at the gate in Smokywood's costumes, singing.", "", 0, 33403, 33403, "",
         need("story:reveler_costumes", once=True)),
        ("The Sappers' Road: Kul Tiran powder under the Valley of Wisdom, and up through the floor.", "", 0, 33404,
         33404, "", need("story:black_powder", once=True)),
        ("The Giant Gift: a present the size of a kodo for the Warchief, with Kreenig's band inside.", "", 0, 33405,
         33405, "", need("story:durotar_razormane", once=True)),
        ("We go in by the front gate, as we are, and trust our tusks.", "", 0, 33406, 33406, "", ONCE),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 328 Kreenig's Band
    32801: ("A Razormane camp in the red rocks north of Razor Hill: lean warriors, a thin fire, and a big boar with a "
            "scarred snout sitting in front of it, gnawing a bone that's long since given up. / \"Razorfen.\" Kreenig "
            "Snarlsnout doesn't stand. \"Long way from your Downs. The orcs have chased us off every good spring in "
            "Durotar, and they'll do the same to you. What do you want?\"", kreenig_hub(), say()),
    32802: ("There's no meat in the camp. None. The pups are gnawing roots. The warriors' bristles have gone thin. "
            "Whatever Kreenig says, his band won't last the winter - and he knows it.", kreenig_hub(),
            narr(sets="hungry")),
    32803: ("A thin camp in the rocks.", kreenig_hub(), narr(patience=-1)),
    32804: ("Kreenig's ears come up. \"Kragtusk? That old bloodbristle? With RAZORFEN?\" He laughs, and his warriors "
            "with him, and something changes round the fire. \"Then Durotar can't sit it out, can it. We're with you. "
            "Whatever you need carrying, smashing or shouting at - the Razormane will do it.\"",
            [("Glad to have you.", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, story="durotar_razormane")),
    32805: ("Kreenig spits into the fire. \"Talk. Everybody talks.\"", kreenig_hub(), say(emote=RUDE, patience=-1)),
    32806: ("You open the sack. Thornfeast bread, dried berries, smoked roots - and every snout in the camp lifts. You "
            "share it out, pup first, and Kreenig watches you do it without a word. When it's gone he stands up at "
            "last. \"Thornfeast,\" he says. \"I'd forgotten.\" He looks north at Orgrimmar. \"Whatever you're doing. "
            "Count us in.\"", [("Thornfeast, Kreenig.", "", 0, PEACE, PEACE, "")], say(story="durotar_razormane")),
    32807: ("\"Every tree?\" Kreenig looks at the little thorn bush by his fire - somebody has hung bones and berries "
            "on it, the way the pups do. \"...Fine. FINE. We'll help.\" But he doesn't look you in the eye.",
            [("(Good enough.)", "", 0, SOUR, SOUR, "")], say(story="durotar_razormane")),
    32808: ("You take up the spears and dance - the old Razormane dance, the one where the spears never stop moving and "
            "neither do you - and you don't drop one, and the band beats the rhythm on their shields. Kreenig is on his "
            "feet before you've finished. \"Where did a Razorfen learn THAT?\" He grips your arm. \"Anything you need.\"",
            [("Thornfeast, Kreenig.", "", 0, PEACE, PEACE, "")], say(emote=CHEER, story="durotar_razormane")),
    32809: ("You start the hunger-song - low, then lower, the growl every Razormane pup learns before it can walk - and "
            "on the second verse a battleguard joins in, then another, then the whole thin camp, until the red rocks "
            "hum with it. Kreenig growls the last line himself, eyes shut. When it's done he looks at you a long time. "
            "\"Razorfen don't know that song,\" he says. \"You do. So you're ours, whatever bristles you wear.\" He "
            "stands. \"Whatever you need carrying, smashing or shouting at. We're in.\"",
            [("Thornfeast, Kreenig.", "", 0, PEACE, PEACE, "")], say(emote=ROAR, story="durotar_razormane")),
    32880: ("\"Go away, Razorfen.\" Kreenig turns back to his bone.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    32890: ("\"Enough!\" Kreenig comes up off the ground with his glaive.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 329 Gar'Thok's Garrison
    32901: ("Razor Hill's west gate. A grizzled orc in battered plate stands in the middle of the road with his arms "
            "folded, and grunts at his back. Behind them, the town is dark - not a lantern lit. / \"Gar'Thok. "
            "Commander of Razor Hill.\" He looks at your tusks. \"Quillboar. On my road. On Winter Veil, which there "
            "isn't any of this year. You've got one chance to tell me why I shouldn't run you off.\"", garthok_hub(),
            say()),
    32902: ("He's tired. Under the hard voice he's an old soldier who's spent a winter tearing down his own grunts' "
            "decorations on orders he doesn't understand. His eyes keep going to the dark town.", garthok_hub(),
            narr(sets="tired")),
    32903: ("An old commander and a dark town.", garthok_hub(), narr(patience=-1)),
    32904: ("\"Thokk.\" Gar'Thok's face changes. \"The pup who came home on a strapped ankle, telling everyone the "
            "quillboar were kind to him. Aye. I've heard.\" He unfolds his arms. \"His mother cried for an hour.\" He "
            "writes on a slate and hands it to you. \"Garrison pass. Shows the Orgrimmar gate I vouch for you. Don't "
            "make me sorry.\"", [("You won't be.", "", 0, PEACE, PEACE, "")], say(story="garthok_pass")),
    32905: ("Gar'Thok is quiet a long moment. \"Durnholde,\" he says. \"He was a boy who'd never had anything. When "
            "we broke the camps, he gave the children of the Horde the first Winter Veil they ever had.\" He rubs his "
            "face. \"I don't know what happened to him this year.\" He scratches a pass on a slate. \"Find out.\"",
            [("We will.", "", 0, PEACE, PEACE, "")], say(story="garthok_pass")),
    32906: ("\"No.\" His grunts shift their axes.", garthok_hub(), say(emote=NO, patience=-1)),
    32907: ("He looks at the papers a long time - long enough to know exactly what they are. \"Smokywood,\" he says "
            "flatly. Then he shrugs. \"Fine. Carters. Go on. I've enough to do.\" No pass - but no grunts on your heels.",
            [("(Go on.)", "", 0, SOUR, SOUR, "")], say()),
    32908: ("Gar'Thok looks back at his dark town, and lets out a breath. \"They do,\" he says. \"Gods help me, so do "
            "I.\" He scratches a pass on a slate. \"Garrison pass. The Orgrimmar gate knows my mark. Whatever you're "
            "doing - be quick.\"", [("We will.", "", 0, PEACE, PEACE, "")], say(story="garthok_pass")),
    32980: ("\"On your way,\" Gar'Thok says, \"and stay off my road.\"", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    32990: ("\"Run them off!\" Gar'Thok's greataxe comes up.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 330 The Smokywood Wagon
    33001: ("A Smokywood Pastures wagon stands by the road south of Razor Hill, piled to the canvas with crates: "
            "lanterns, wreaths, candy, and costumes - red coats, white beards, jingling caps. A goblin in a green velvet "
            "hat sits on the box, chin on her fists. / \"Nixxie Copperpinch. Smokywood Pastures.\" She doesn't even try "
            "to sell you anything. \"Want a costume? Course you don't. Nobody does. There's no Winter Veil this year. I "
            "am going bankrupt in the most festive possible way.\"", nixxie_hub(), say()),
    33002: ("Crates of Winter Reveler costumes - red coats, white beards, bells - enough for a whole troupe. Under the "
            "seat, a stack of unpaid invoices from Orgrimmar with the decree pinned on top. She's stuck: she can't sell "
            "a thing until the decree's lifted, and she can't go home with nothing.", nixxie_hub(), narr(sets="stuck")),
    33003: ("A wagon full of Winter Veil nobody's allowed to buy.", nixxie_hub(), narr(patience=-1)),
    33004: ("Nixxie hauls a crate down off the wagon. \"Winter Revelers, deluxe, one troupe's worth. Beards, coats, "
            "bells, the works.\" She brightens. \"Hey - you're going to Orgrimmar in these, aren't you. Singing. Under "
            "the decree.\" She grins all the way to her ears. \"Oh, I hope I'm there to see it.\"",
            [("You might be.", "", 0, PEACE, PEACE, "")], say(story="reveler_costumes")),
    33005: ("\"Ahem.\" Nixxie's hand goes under her seat, where a popper pistol lives.", nixxie_hub(),
            say(patience=-1)),
    33006: ("\"Singing?\" Nixxie is up on the box. \"In the CROSSROADS?\" She's already turning the wagon. \"Lanterns! "
            "Wreaths! Candy!\" She stops, and pitches a crate down to you. \"Revelers' costumes, one troupe. On the "
            "house. Consider it a finder's fee.\"", [("Merry Winter Veil, Nixxie.", "", 0, PEACE, PEACE, "")],
            say(story="reveler_costumes")),
    33007: ("She looks at you, at the decree, at her invoices. \"End it,\" she says. \"Really end it?\" She hands down a "
            "crate. \"Revelers' costumes. Wear them in Orgrimmar, and when it's over, you tell everyone where you got "
            "them.\"", [("Deal.", "", 0, PEACE, PEACE, "")], say(story="reveler_costumes")),
    33008: ("A crate of costumes comes off the back of the wagon while she's licking her pencil. She never notices. You "
            "almost feel bad about it.", [("(Almost.)", "", 0, PEACE, PEACE, "")], narr(story="reveler_costumes,lean-1")),
    33009: ("You pull on a red coat, a white beard and a cap with a bell on, quills sticking out through all of it, and "
            "strike a pose on the wagon's tailboard. Nixxie stares. Then she laughs so hard she falls off the box. "
            "\"That's it,\" she wheezes from the snow. \"That's the ADVERT. 'Smokywood Pastures: so festive, even the "
            "quillboar want in.'\" She shoves a whole crate at you. \"Take them. Wear them in Orgrimmar. Stand where the "
            "light's good.\"", [("(Hold the pose.)", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, story="reveler_costumes")),
    33090: ("\"Thieves!\" Nixxie's popper pistol comes out from under the seat, spitting candy-striped shot.",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 332 The Orphans' Letters
    33201: ("A low house at the edge of Razor Hill with a light in the window. Small faces press against the glass. A "
            "broad orc woman in an apron stands in the doorway with a ladle, and a stack of folded paper on the table "
            "behind her. / \"Matron Gruffhild.\" She looks at your tusks, and doesn't move from the door. \"There's no "
            "Great-father Winter this year. The decree says so. So these little ones have written their letters for "
            "nothing. Is that what you came to see?\"", matron_hub(), say()),
    33202: ("The letters are addressed in big crooked writing: DEAR GRATE-FATHER WINTER. One has slid open. 'I dont "
            "want anything,' it says. 'Please make the Warchief happy again. He used to come and see us and now he "
            "doesnt.' There are a lot of letters. Most of them say something like that.", matron_hub(),
            narr(sets="letters")),
    33203: ("A matron, a doorway, a lot of small faces.", matron_hub(), narr(patience=-1)),
    33204: ("She looks at you for a long time. Then she picks up the stack of letters, and ties it with a ribbon, and "
            "puts it in your hands as if it weighed more than it does. \"His own hands,\" she says. \"Promise me.\"",
            [("We promise.", "", 0, PEACE, PEACE, "")], say(story="letters_carried")),
    33205: ("The matron's grip tightens on the ladle. Behind her the faces vanish from the window.", matron_hub(),
            say(patience=-1)),
    33206: ("You heap snow on your chin for a beard and boom HO HO HO at the window, and the faces come back, and then "
            "the door's full of children, and then you're sitting in the snow with five of them on you. The matron "
            "watches with her arms folded and her mouth twitching. When you go she gives you the letters. \"Since "
            "you're Great-father Winter,\" she says. \"Take your post.\"", [("Ho ho ho.", "", 0, PEACE, PEACE, "")],
            say(story="letters_carried")),
    33207: ("Mangletooth sits down on the step with his knife and a pile of kindling, and the children crowd round, and "
            "one by one the kindling turns into wolves and kodos and raptors and a very small Warchief with a very "
            "large hammer. The matron sits down on the step beside him. \"Take the letters,\" she says, quietly. \"Take "
            "them to him.\"", [("We will.", "", 0, PEACE, PEACE, "")], say(story="letters_carried")),
    33208: ("You look at her steadily, and let her look back, and you don't reach for anything. After a while she "
            "steps aside. \"Come in out of the snow, then,\" she says. Later, by the fire, she gives you the letters.",
            [("(Take them.)", "", 0, PEACE, PEACE, "")], say(story="letters_carried")),
    33280: ("\"Go on with you,\" she says, and shuts the door.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    33290: ("\"Not one step nearer these children!\" The matron swings the ladle.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 334 The Planning Fire
    33401: ("In the red rocks west of Razor Hill, under an overhang out of the wind, the Razorfen have made a camp. "
            "Old Quillmother Sowtusk - the eldest of the Downs, carried all the way here in a litter by four pups who "
            "would like that noted - sits by the fire wrapped in hides. In front of her, drawn in the mud with a stick, "
            "is Orgrimmar: the gate is a twig, the Kor'kron are acorns, and Grommash Hold is a pine cone with a very "
            "small paper crown on it. Somebody keeps eating the acorns. / \"Well, little ones.\" The Quillmother taps "
            "the pine cone with her staff. \"The Warchief has every tree and every present in the Horde in there. We "
            "want ours back. This is the plan.\" She pauses. \"This WILL be the plan, once you've told me what it is. "
            "How do we go in?\"", planning_hub(), say()),
    33402: ("\"The masquerade,\" she says, \"is quiet, if your nerve holds - singing past the gate, smiles all the way to "
            "the Valley of Strength. The sappers' road takes you under the Valley of Wisdom, past the Warchief's "
            "sentries without a blow struck - but the noise when you come up. The Giant Gift walks you through the front "
            "gate with Kreenig's band hidden in the box, ready to burst out where you need them. And going in as you "
            "are...\" She shakes her old head. \"Brave. Hard. Everything in the city will be looking at you.\" She "
            "sweeps the staff across the mud map. \"And mind this, all of you: every friend you made on the road is a "
            "door that opens in there, and every trouble you put right on the road is one that won't be waiting for "
            "you in the hold. The Warchief has walls. We have the whole Barrens.\" A pup eats another acorn.",
            planning_hub(), say()),
    33403: ("\"The masquerade, then.\" Sowtusk cackles. \"Red coats and white beards and bells on your hooves. The "
            "Kor'kron will hold the gate open for you.\" She points her staff at you. \"Sing well.\"",
            [("We will.", "", 0, PEACE, PEACE, "")], say(story="plan_masque")),
    33404: ("\"The sappers' road.\" She nods slowly. \"Under the Valley of Wisdom, then, and up into the light where "
            "they least expect it. Mind the powder.\" She pats the keg. \"Agamaggan loves a tunnel.\"",
            [("Under, then.", "", 0, PEACE, PEACE, "")], say(story="plan_sappers")),
    33405: ("\"The Giant Gift!\" The whole fire laughs. Kreenig's band are already measuring each other for the box. "
            "\"Paper and ribbon and a bow as big as a wind rider. The Warchief will have to open it himself.\"",
            [("He will.", "", 0, PEACE, PEACE, "")], say(story="plan_gift")),
    33406: ("Sowtusk looks at you a long time. \"As you are,\" she says. \"Quillboar, at the gate of Orgrimmar, on the "
            "Warchief's cancelled Winter Veil.\" Then she laughs, delighted. \"Agamaggan's tusks. Go on, then. Go and "
            "knock.\"", [("We'll knock.", "", 0, PEACE, PEACE, "")], say(story="plan_bold")),
    33490: ("The night is too long. The fire dies, and you go in as you are.", [("(Go.)", "", 0, PEACE, PEACE, "")],
            narr(story="plan_bold")),
}

OUTCOMES = {
    328: {"fight": "kreenig_fought,lean-1"},
    329: {"fight": "garthok_fought,lean-1"},
    330: {"fight": "reveler_costumes,lean-1"},
    331: {"fight": "black_powder", "peace": "black_powder"},
    332: {"fight": "lean-2"},
    333: {"fight": "blade_scattered", "peace": "blade_scattered"},
}


def tells(dialogue, settings):
    retell(dialogue, settings, 328, [
        (0, "A thin fire, lean warriors, and a big boar gnawing a bare bone."),
        (13, "There's no meat anywhere in the camp. The pups are gnawing roots.", "hungry"),
    ], fits=[("(Open one of the rescued Thornfeast", None)], clashes=["Orgrimmar has your tree too"])
    retell(dialogue, settings, 329, [
        (0, "Razor Hill is dark behind its commander: not a lantern lit."),
        (14, "His eyes keep going back to the dark town. He tore those lanterns down himself, on orders he doesn't "
             "understand, and he hates it.", "tired"),
    ], fits=[("Your grunts want their Winter Veil", "tired")],
        clashes=["We're carters for Smokywood"])
    retell(dialogue, settings, 330, [
        (0, "A wagon piled with lanterns, wreaths and costumes nobody can buy."),
        (13, "A stack of unpaid Orgrimmar invoices under the seat, the decree pinned on top. She's stuck until it's "
             "lifted.", "stuck"),
    ], fits=[("End the decree and Smokywood", "stuck"), ("The Crossroads is singing again", None)])
    retell(dialogue, settings, 332, [
        (0, "A stack of folded letters on the table behind the matron."),
        (12, "'Please make the Warchief happy again,' says one, in big crooked letters.", "letters"),
    ], fits=[("We're going to Orgrimmar", "letters"), ("(Ask Mangletooth to carve", None)])

# a levelled zone with a reward on top (tools/endgame.py): the title for bringing all three tribes to the fire
LEVELLED = True
LAIR = {
    # the act's climax: the Burning Blade's feast-night ritual in Dustwind Cave
    333: [
        ("phase", "The Fel Gate Opens", "Krazz drags his blade through the brazier and the cave wall splits along a "
         "seam of green fire. Something on the other side is very pleased to see you.", "2d8", "Fire", "DEX", 0, 0.0, 0,
         50, ""),
        ("burst", "Fel Fire", "Green fire licks up out of the cracks in the cave floor.", "3d6", "Fire", "DEX", 14, 3.0,
         0, 0, ""),
        ("grip", "Shadow Chains", "Chains of black smoke lash out of the brazier and wrap round someone.", "",
         "Necrotic", "STR", 14, 3.0, 0, 0, "before:1"),
        ("burst", "Dust Devil", "The Dustwind lives up to its name: grit, flung hard enough to strip bark.", "2d6",
         "Bludgeoning", "DEX", 13, 4.0, 0, 0, ""),
        ("call", "Blade Initiates", "Another hooded apprentice comes up out of the dark of the cave.", "", "Fire",
         "DEX", 0, 0.0, 3198, 1, ""),
        ("aid", "Kreenig's Battleguards", "The Durotar Razormane come down into the cave behind you, spears first. "
         "Kreenig said anything you needed smashing.", "2d8", "Piercing", "DEX", 0, 0.0, 0, 0, "if:durotar_razormane"),
        ("aid", "Razor Hill's Grunts", "A squad of Gar'Thok's grunts pile in at the cave mouth. He never liked the "
         "Blade, and he likes you.", "2d8", "Slashing", "DEX", 0, 0.0, 0, 0, "if:garthok_pass"),
        ("mend", "The Orphans' Lucky Charms", "The little clay charms the Razor Hill orphans pressed into your hands "
         "have gone warm. It's ridiculous. It helps anyway.", "2d4", "Bludgeoning", "DEX", 0, 0.0, 0, 0,
         "if:letters_carried"),
    ],
}
REWARDS = {334: [(0, 0, 0, 186, "story:razormane_allied,story:bristleback_allied,story:durotar_razormane")]}
