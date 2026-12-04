"""SPOILERS. Razorman Christmas, Act II - the Thorn Road (dnd zone 41, level 2; 600 XP) and Camp Taurajo (dnd zone 42,
level 3; 1800 XP).

North from the Downs, the trail crosses the southern Barrens: the other tribes' country. The Razormane want a war, not
a rescue; the Bristleback seer knows how to walk into a tauren camp unsmelled. Then Camp Taurajo, where Mangletooth the
toymaker sits in a cage waiting for the Warchief's escort, and the stolen gifts are stacked in a stockade for the road
north: a heist, a rescue, and a way out.

  306 The Razormane Warband     War-chief Kragtusk, who wants Taurajo burned (talk; the Razormane alliance)
  307 The Sunscale Run          raptors on the snow (fight)
  308 The Gift Wagon            a Kor'kron supply wagon stuck in a drift (talk; sacks back)
  309 The Bristleback Seer      Seer Hoggra, who brews the thorn-mud (talk; the Bristleback alliance)
  310 The Snowbound Pack        starving hyenas (fight)
  311 The Taurajo Gate          two uneasy braves on the gate (talk; the password, the thorn-mud)
  312 Mangletooth's Cage        Gorntusk the Gaoler and his prisoner (talk; the rescue)
  313 The Gift Stockade        the goblin quartermaster and her manifest (talk; where the tree went)
  314 The Commander's Doubt     Commander Ahanu Highwind, who doesn't like his orders (talk)
  315 The Kor'kron Escort       the escort come to take the toymaker north (fight; gone if the commander looks away)
  316 The Way Out               the kennelmaster on the north road, his hyenas, and the alarm going up behind you
                                (the act's climax: two steps to slip out, or a boss fight with a lair - LAIR below)
"""
from dialogue_defs import (END, FIGHT, PEACE, SOUR, AMBUSH, EXCLAIM, LAUGH, NO, ROAR, RUDE, BOW, ONCE, need,  # noqa: F401
                           wager, pay, retell)
from rm_defs import G, narr, say

NPCS = {
    9100011: (3459, "War-chief Kragtusk", "Razormane", [4751], (0, 0, 0)),
    9100012: (3265, "Razormane Tusker", "Razormane", [6094], (0, 0, 0)),
    9100013: (13418, "Wheelspin Gearnog", "Wagon Driver", [13342], (2715, 0, 0)),
    9100014: (3296, "Ugdak", "Kor'kron Wagon Guard", [4260], (2182, 0, 0)),
    9100015: (3262, "Seer Hoggra", "Bristleback", [6092], (0, 0, 0)),
    9100016: (3223, "Brave Stormhoof", "Camp Taurajo", [3784], (0, 0, 0)),
    9100017: (3223, "Brave Tallgrass", "Camp Taurajo", [3784], (0, 0, 0)),
    9100018: (3296, "Gorntusk the Gaoler", "Camp Taurajo", [4601], (2182, 0, 0)),
    9100019: (3430, "Mangletooth", "Toymaker", [1346], (0, 0, 0)),
    9100020: (13420, "Ledger Pinchcoin", "Quartermaster", [13344], (0, 0, 0)),
    9100021: (3223, "Commander Ahanu Highwind", "Camp Taurajo", [3784], (0, 0, 0)),
    9100022: (14304, "Kor'kron Escort", None, [14360, 14361], (0, 0, 0)),
    9100023: (3296, "Kennelmaster Grizzlerump", "Camp Taurajo", [4602], (0, 0, 0)),
}

STATS = {
    9100011: ("War-chief Kragtusk - a Razormane war-chief", 14, 22, 9, 16, 11, 14, 8, 10, 11, "Bone Axe", 5, "1d8+3",
              "Slashing", "Thrown Axe", 5, "1d6+3", "Slashing", 12, 100, ""),
    9100012: ("Razormane Tusker - a Razormane warrior", 13, 13, 9, 14, 12, 12, 7, 9, 7, "Tusk Spear", 4, "1d6+2",
              "Piercing", "Javelin", 4, "1d6+2", "Piercing", 12, 50, ""),
    3256: ("Sunscale Scytheclaw - a raptor", 13, 13, 12, 14, 15, 12, 2, 12, 5, "Scythe Claws", 4, "1d6+2", "Slashing",
           "", 0, "", "Slashing", 0, 50, ""),
    9100013: ("Wheelspin Gearnog - a goblin wagon driver", 12, 10, 9, 9, 14, 11, 12, 10, 11, "Whip", 4, "1d4+2",
              "Slashing", "Boom-Cracker", 4, "1d6+1", "Fire", 12, 25, ""),
    9100014: ("Ugdak - a Kor'kron wagon guard", 14, 18, 9, 15, 11, 14, 8, 9, 8, "Axe", 4, "1d8+2", "Slashing", "", 0,
              "", "Slashing", 0, 100, ""),
    9100015: ("Seer Hoggra - a Bristleback seer", 12, 16, 9, 10, 12, 12, 13, 15, 12, "Thorn Staff", 3, "1d6+1",
              "Bludgeoning", "Thorn Spray", 4, "2d4", "Piercing", 15, 100, "Poison"),
    4129: ("Hecklefang Snarler - a starving hyena", 12, 13, 12, 13, 14, 12, 2, 12, 6, "Bite", 4, "1d6+2", "Piercing", "",
           0, "", "Piercing", 0, 50, ""),
    9100016: ("Brave Stormhoof - a tauren brave", 14, 26, 9, 17, 10, 15, 9, 12, 9, "Totem Club", 5, "1d10+3",
              "Bludgeoning", "", 0, "", "Bludgeoning", 0, 200, ""),
    9100017: ("Brave Tallgrass - a tauren brave", 13, 22, 9, 16, 12, 14, 9, 12, 10, "Spear", 5, "1d8+3", "Piercing",
              "Javelin", 5, "1d6+3", "Piercing", 12, 150, ""),
    9100018: ("Gorntusk the Gaoler - an orc jailer", 15, 32, 9, 17, 10, 16, 8, 10, 9, "Chained Club", 5, "2d6+3",
              "Bludgeoning", "", 0, "", "Bludgeoning", 0, 300, ""),
    9100019: ("Mangletooth - the toymaker", 12, 14, 9, 10, 15, 12, 13, 12, 14, "Carving Knife", 4, "1d4+2", "Slashing",
              "", 0, "", "Slashing", 0, 0, ""),
    9100020: ("Ledger Pinchcoin - a goblin quartermaster", 13, 18, 9, 9, 15, 12, 15, 11, 13, "Letter Opener", 4,
              "1d4+2", "Piercing", "Spring Pistol", 4, "1d8+1", "Piercing", 15, 150, ""),
    9100021: ("Commander Ahanu Highwind - a tauren commander", 15, 38, 9, 18, 10, 16, 11, 14, 12, "Great Totem", 6,
              "2d6+4", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 400, ""),
    9100022: ("Kor'kron Escort - the Warchief's guard", 15, 26, 9, 16, 11, 14, 9, 10, 9, "Battle Axe", 5, "1d10+3",
              "Slashing", "Throwing Axe", 5, "1d6+3", "Slashing", 12, 200, ""),
    9100023: ("Kennelmaster Grizzlerump - an orc beast-keeper", 14, 42, 9, 16, 13, 15, 9, 13, 10, "Spiked Whip", 5,
              "1d8+3", "Slashing", "Net", 5, "1d4+1", "Bludgeoning", 9, 300, ""),
    4127: ("Hecklefang Hyena - a camp hyena", 12, 15, 12, 13, 14, 12, 2, 12, 6, "Bite", 4, "1d6+2", "Piercing", "", 0,
           "", "Piercing", 0, 50, ""),
}

ROAD, TAURAJO = 41, 42
ENCOUNTERS = [
    # ---- the Thorn Road
    (306, ROAD, "The Razormane Warband", 11, 30, 130, 0, "", [
        (G + 101, 9100011, -3929.6, -1674.1, 92.2, 0.70),
        (G + 102, 9100012, -3922.0, -1680.0, 92.4, 1.20),
        (G + 103, 9100012, -3934.0, -1666.0, 92.3, 0.20),
    ]),
    (307, ROAD, "The Sunscale Run", 13, 30, 100, 0, "", [
        (G + 111, 3256, -3789.7, -1870.4, 93.8, 2.64),
        (G + 112, 3256, -3795.0, -1864.0, 93.0, 2.20),
    ]),
    (308, ROAD, "The Gift Wagon", 10, 30, 130, 0, "", [
        (G + 121, 9100013, -4070.9, -1817.0, 92.6, 1.02),
        (G + 122, 9100014, -4065.0, -1822.0, 92.8, 1.60),
    ]),
    (309, ROAD, "The Bristleback Seer", 10, 28, 100, 0, "", [
        (G + 131, 9100015, -3739.8, -1617.2, 93.4, 4.75),
    ]),
    (310, ROAD, "The Snowbound Pack", 13, 30, 140, 0, "", [
        (G + 141, 4129, -3953.7, -1846.5, 91.8, 5.31),
        (G + 142, 4129, -3945.5, -1848.5, 94.2, 5.00),
        (G + 143, 4129, -3959.0, -1840.0, 91.8, 5.60),
    ]),
    # ---- Camp Taurajo
    (311, TAURAJO, "The Taurajo Gate", 11, 30, 250, 0, "", [
        (G + 151, 9100016, -2448.3, -2063.5, 96.7, 1.00),
        (G + 152, 9100017, -2443.2, -2056.0, 97.7, 1.20),
    ]),
    (312, TAURAJO, "Mangletooth's Cage", 10, 30, 400, 0, "", [
        (G + 161, 9100018, -2386.0, -1896.0, 95.9, 2.60),
        (G + 162, 9100019, -2388.6, -1891.1, 95.8, 5.80),
    ]),
    (313, TAURAJO, "The Gift Stockade", 10, 30, 250, 0, "", [
        (G + 171, 9100020, -2318.2, -2004.1, 95.8, 2.40),
    ]),
    (314, TAURAJO, "The Commander's Doubt", 10, 30, 250, 0, "", [
        (G + 181, 9100021, -2255.2, -1925.3, 92.3, 3.30),
    ]),
    (315, TAURAJO, "The Kor'kron Escort", 13, 30, 300, 0, "", [
        (G + 191, 9100022, -2227.5, -1758.6, 91.8, 3.80),
        (G + 192, 9100022, -2222.0, -1764.0, 91.8, 3.80),
    ]),
    (316, TAURAJO, "The Way Out", 11, 30, 350, 0, "", [
        (G + 201, 9100023, -2486.0, -1782.4, 93.3, 0.20),
        (G + 202, 4127, -2481.0, -1777.0, 93.3, 0.20),
        (G + 203, 4127, -2481.0, -1788.0, 93.3, 0.20),
    ]),
]

SETTINGS = {
    306: {"patience": 2, "snap": 30690, "meter": "Fury"},
    308: {"patience": 3, "snap": 30890, "meter": "Suspicion", "sour": 30880},
    309: {"patience": 3, "snap": 30990, "meter": "Trust"},
    311: {"patience": 3, "snap": 31190, "meter": "Suspicion", "sour": 31180},
    312: {"patience": 3, "snap": 31290, "meter": "Temper"},
    313: {"patience": 2, "snap": 31390, "meter": "Patience"},
    314: {"patience": 3, "snap": 31490, "meter": "Patience", "sour": 31480},
    316: {"patience": 3, "snap": 31690, "meter": "The Alarm"},
}
START = {
    306: (30601, "The Razormane fire is cold. Spears are stacked by it, waiting."),
    308: (30801, "The wagon's ruts are filling with snow."),
    309: (30901, "The seer's mud-pots stand cooling in a row."),
    311: (31101, "The gate stands open; the braves have gone to their fires."),
    312: (31201, "The cage stands empty, its door hanging open."),
    313: (31301, "The stockade is bare. Pine needles and tinsel on the frozen ground."),
    314: (31401, "The commander's tent is quiet. Somebody has left a lantern burning."),
    316: (31601, "The kennel is empty. The north road lies open."),
}


def kragtusk_hub():
    return [
        ("(Watch Kragtusk while his warriors shout.)", "Insight", 12, 30602, 30603, "", ONCE),
        ("Mangletooth carved for every pup in the Barrens - yours too. Help us bring him home, not burn Taurajo.",
         "Persuasion", 14, 30604, 30605, "", need("", adv="kragtusk_pup", once=True)),
        ("(Lock tusks with him, Razormane-fashion, in front of his warband.)", "Athletics", 14, 30606, 30605, "",
         ONCE),
        ("(Set the Razormane war-totem you found at his feet.)", "", 0, 30607, 30607, "",
         need("found:razormane_totem", once=True)),
        ("The Warchief himself sent us to talk peace with the Razormane.", "Deception", 14, 30608, 30605, "", ONCE),
        ("(Spit on his snow. Then bow. Razormane manners, both halves.)", "", 0, 30609, 30609, "Razormane", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the Razormane to their war.", "", 0, END, END, ""),
    ]


def wagon_hub():
    return [
        ("(Watch the driver and the guard.)", "Perception", 11, 30802, 30803, "", ONCE),
        ("We'll mind your wagon. Go and get warm at Taurajo - nobody's stealing anything in this.", "", 0, 30804, 30804,
         "", need("ugdak_cold", once=True)),
        ("(Slip round the back and lift the sacks while they argue.)", "Stealth", 14, 30805, 30806, "",
         need("", adv="argue", once=True)),
        ("(Sing a Thornfeast carol, loud and long, until they come to see who's making the noise.)", "Performance", 12,
         30807, 30806, "", ONCE),
        ("These sacks are quillboar gifts, stitched with thorns. Ask yourself who's getting the coin for them.",
         "Persuasion", 14, 30808, 30806, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them stuck.", "", 0, END, END, ""),
    ]


def hoggra_hub():
    return [
        ("(Name the herbs drying on her rack.)", "Nature", 12, 30902, 30903, "", ONCE),
        ("(Ask Agamaggan's blessing on her fire, the old way.)", "Religion", 13, 30904, 30903, "", ONCE),
        ("You brew thorn-mud. Hyenas can't smell a quillboar under it. We need to walk into Camp Taurajo.",
         "Persuasion", 14, 30905, 30906, "", need("", adv="mud", once=True)),
        ("(Show her Mangletooth's little carved boar from the feast clearing.)", "", 0, 30907, 30907, "",
         need("found:carved_boar", once=True)),
        ("(Help her stir the mud-pots - they're heavy and she's old.)", "Athletics", 13, 30908, 30906, "", ONCE),
        ("(Taste the thorn-mud. Critically.)", "", 0, 30909, 30909, "Bristleback", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the seer to her brewing.", "", 0, END, END, ""),
    ]


def gate_hub():
    return [
        ("(Listen to the braves talk.)", "Perception", 12, 31102, 31103, "", ONCE),
        ("Frostfire.", "", 0, 31104, 31104, "", need("taurajo_password", once=True)),
        ("(Smear on the thorn-mud and walk in among the kodo herd.)", "", 0, 31105, 31105, "",
         need("thorn_mud", once=True)),
        ("We're the Winter Revelers, come to sing for the camp. Didn't anyone tell you?", "Deception", 14, 31106,
         31107, "", ONCE),
        ("(Go round the palisade, away from the torches.)", "Stealth", 13, 31108, 31107, "", ONCE),
        ("A toymaker in a cage on Winter Veil. Is that the Earthmother's way?", "Persuasion", 15, 31109, 31107, "",
         need("", adv="uneasy", once=True)),
        ("(Explain, very slowly, that you are a large and unusually bristly tauren calf.)", "", 0, 31110, 31110,
         "Bristleback", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away from the gate.", "", 0, END, END, ""),
    ]


def cage_hub():
    return [
        ("(Watch Gorntusk.)", "Perception", 12, 31202, 31203, "", ONCE),
        ("(While his back's turned, pick the cage lock.)", "Sleight of Hand", 14, 31204, 31205, "",
         need("", adv="keys_habit", once=True)),
        ("(Start a Thornfeast carol. Mangletooth will know it.)", "Performance", 13, 31206, 31205, "", ONCE),
        ("It's Winter Veil. Every prisoner goes free tonight - the Warchief's own amnesty.", "Deception", 15, 31207,
         31205, "", ONCE),
        ("(Slam an elbow on the barrel: arm-wrestle for the keys.)", "Athletics", 15, 31208, 31205, "", ONCE),
        ("Grunt Thokk got home safe to Razor Hill. The toymaker's carved wolf kept him going.", "", 0, 31209, 31209,
         "", need("story:thokk_spared", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the cage for now.", "", 0, END, END, ""),
    ]


def stockade_hub():
    return [
        ("(Read her ledger upside down while she talks.)", "Investigation", 13, 31302, 31303, "", ONCE),
        ("(Swap the tags on the gift crates: north becomes south, Orgrimmar becomes the Downs.)", "Sleight of Hand", 14,
         31304, 31305, "", ONCE),
        ("Who's paying you? The Warchief's banned the feast. No feast, no bonus.", "Persuasion", 14, 31306, 31305, "",
         need("", adv="unpaid", once=True)),
        ("Smokywood never got paid for the sled run either. Check your own contract.", "", 0, 31307, 31307, "",
         need("contract", once=True)),
        wager("Cards, then. Your manifest against our coin.", "cards", 500, 31308, 31309, {"once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her to her sums.", "", 0, END, END, ""),
    ]


def ahanu_hub():
    return [
        ("(Read him.)", "Insight", 13, 31402, 31403, "", ONCE),
        ("You don't like this order. Then don't carry it out. Look away until dawn.", "Persuasion", 15, 31404, 31405,
         "", need("", adv="doubt", once=True)),
        ("The quillboar are Agamaggan's children, as the tauren are the Earthmother's. Ask her what she thinks of cages.",
         "Religion", 13, 31406, 31405, "", ONCE),
        ("When the centaur drove your people across the Barrens, who stood aside to let you pass? The quillboar.",
         "History", 14, 31407, 31405, "", ONCE),
        ("Stand aside, or we go through you.", "Intimidation", 15, 31408, 31405, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his doubts.", "", 0, END, END, ""),
    ]


def kennel_hub():
    return [
        ("(Watch the hyenas.)", "Animal Handling", 12, 31602, 31603, "", ONCE),
        ("(Walk past downwind, under the thorn-mud.)", "Stealth", 12, 31604, 31607, "",
         need("thorn_mud", adv="thorn_mud", once=True)),
        ("(Let Mangletooth wind up the clockwork boar he's been carving and send it rattling into the dark.)", "", 0,
         31605, 31605, "", need("story:mangletooth_freed", once=True)),
        ("(Roll in the kennel straw until you smell exactly like a hyena.)", "", 0, 31609, 31609, "Bristleback",
         ONCE),
        ("Escort's late, kennelmaster. We're taking the prisoner on ourselves. Warchief's orders.", "Deception", 15,
         31606, 31607, "", ONCE),
        ("(Keep to the shadows of the kennel wall.)", "Acrobatics", 14, 31608, 31607, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Wait for a better moment.", "", 0, END, END, ""),
    ]


def last_stretch_hub():
    # the second step: the north road is right there, and the camp's alarm drum has started
    return [
        ("(Run for it - Mangletooth on your back, and don't look round.)", "Athletics", 14, 31621, 31625, "", ONCE),
        ("(Point back at the camp: 'The prisoner's loose! He went THAT way!')", "Deception", 14, 31622, 31625, "",
         need("", adv="distract", once=True)),
        ("(Unclip the hyenas' chains from the post as you pass.)", "Sleight of Hand", 13, 31623, 31625, "", ONCE),
        ("(Give the Razormane war-cry. Kragtusk's warband is out there in the dark.)", "", 0, 31624, 31624, "",
         need("story:razormane_allied", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 306 The Razormane Warband
    30601: ("A Razormane war-fire burns in the snow, ringed with spears. Warriors stamp and bellow round it, and in the "
            "middle stands a huge boar with bristles dyed red: War-chief Kragtusk. He sees you and spits. / \"Razorfen. "
            "Come to beg? The Horde stole from you, and you whimper about a tree.\" He raises his axe to the north. \"We "
            "march on Taurajo at dawn. We burn it. Join us - or get off our snow.\"", kragtusk_hub(), say(emote=ROAR)),
    30602: ("He's loud, but his eyes aren't on his warriors. They keep going to a little wooden boar hung on a thong at "
            "his neck - quillboar carving, old and worn smooth with handling. A toy. The kind Mangletooth gives every "
            "pup at Thornfeast. Kragtusk was a pup once.", kragtusk_hub(), narr(sets="kragtusk_pup")),
    30603: ("A war-chief working his warriors up for a fight.", kragtusk_hub(), narr(patience=-1)),
    30604: ("Kragtusk's hand goes to the little boar at his neck. For a long breath the war-fire crackles and nobody "
            "speaks. \"He made me this,\" he says at last, gruff. \"I was four winters old.\" He turns on his warriors. "
            "\"Hear me! We don't burn Taurajo. We bring the old toymaker home.\" A roar. \"Razorfen. When you go in, the "
            "Razormane will be at your back.\"", [("Lok'tar, Razormane.", "", 0, PEACE, PEACE, "")],
            say(emote=ROAR, story="razormane_allied")),
    30605: ("\"Words!\" Kragtusk's warriors jeer and rattle their spears.", kragtusk_hub(), say(emote=RUDE, patience=-1)),
    30606: ("You step into the ring and lock tusks with him. He's strong - stronger - but you plant your hooves and "
            "don't give, and don't give, and the warriors fall silent, and then Kragtusk laughs and lets go. \"Razorfen "
            "with a spine! Fine. We'll do it your way, tusk-sister. We'll bring the toymaker home - and if anyone gets "
            "in the way, then we burn something.\"", [("Deal.", "", 0, PEACE, PEACE, "")],
            say(emote=LAUGH, story="razormane_allied")),
    30607: ("The warriors go silent at the sight of it: the Razormane war-totem, lost in the autumn raids, its feathers "
            "frost-stiff. Kragtusk lifts it like a newborn. \"Where - \" He looks at you differently. \"The Razormane "
            "don't forget a debt. Whatever you're doing, Razorfen, we're with you.\"",
            [("Then come with us.", "", 0, PEACE, PEACE, "")], say(emote=BOW, story="razormane_allied")),
    30608: ("\"The WARCHIEF?\" Kragtusk's laugh is ugly. \"Then the Warchief can talk to my axe.\" But he's thinking now, "
            "and he lowers it. \"Get out of my sight. We'll do our own talking at Taurajo.\" The Razormane go back to "
            "their fire, and nobody marches anywhere tonight.", [("(Go.)", "", 0, SOUR, SOUR, "")], say(emote=RUDE)),
    30609: ("You spit on Kragtusk's snow. The war-fire goes silent; spears come up all round. Then you bow - deep, the "
            "old way, tusks to the ground. A long moment. Kragtusk's face does something complicated. \"Spit and "
            "bow,\" he says. \"Spit and BOW. Nobody's done that since my grandsire's day.\" He hauls you up by the "
            "shoulder and roars at his warriors. \"This one has MANNERS! We don't burn Taurajo - we fetch the old "
            "toymaker home. Razorfen: when you go in, the Razormane are at your back.\"",
            [("Lok'tar, Razormane.", "", 0, PEACE, PEACE, "")], say(emote=ROAR, story="razormane_allied")),
    30690: ("\"ENOUGH!\" Kragtusk roars, and his warband comes for you.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 308 The Gift Wagon
    30801: ("A wagon lies axle-deep in a drift, a kodo team steaming in the traces. On the back, lashed under canvas, "
            "quillboar gift sacks stitched with thorns. A goblin driver is shouting at the kodos; a Kor'kron guard is "
            "shouting at the goblin. / \"You!\" The guard swings round. \"Ugdak. Kor'kron. You haven't seen a wagon. "
            "Move along.\"", wagon_hub(), say(emote=EXCLAIM)),
    30802: ("They're not watching the cargo; they're watching each other. The goblin wants to dig it out, the orc wants "
            "to leave it, and every time the wind gusts the orc hunches into his cloak and swears about the cold, and "
            "about Taurajo's fires, and about how he never wanted to be posted to the Barrens.", wagon_hub(),
            narr(sets="argue,ugdak_cold")),
    30803: ("Two people shouting over a stuck wagon.", wagon_hub(), narr(patience=-1)),
    30804: ("Ugdak looks at you, at the snow, at the faint glow of Taurajo's fires on the clouds. \"...You'd mind it?\" "
            "He doesn't wait for an answer. \"Wheelspin! We're going to get warm.\" They trudge off toward the camp, and "
            "the wagon - and every gift sack on it - is yours.", [("(Unload the sacks.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="wagon_sacks")),
    30805: ("While they bellow at each other you work the lashings loose, one knot at a time, and pass the sacks down "
            "into the snow and away. By the time they've agreed on anything, the canvas is flat over nothing at all.",
            [("(Slip away with the sacks.)", "", 0, PEACE, PEACE, "")], narr(story="wagon_sacks")),
    30806: ("\"Oi!\" Ugdak's axe comes off his back. \"What are you doing?\"", wagon_hub(), say(emote=NO, patience=-1)),
    30807: ("You sing it - the old Thornfeast carol, all eleven verses, at the top of your lungs - and both of them come "
            "stamping round the wagon to make you stop. You keep singing, and backing round the wagon, and working the "
            "lashings loose behind your back, and the sacks go off into the dark one by one. When you finally stop, the wagon's "
            "empty, and Ugdak is too cold to care.", [("(Bow.)", "", 0, PEACE, PEACE, "")],
            narr(story="wagon_sacks")),
    30808: ("Wheelspin stops shouting. \"Who's getting the coin?\" he says slowly. \"Not me. I'm on a flat fee.\" He "
            "looks at Ugdak. \"Are you getting the coin?\" Ugdak isn't. A long silence, and then the goblin starts "
            "unlashing the sacks himself. \"Take 'em. If I'm not getting paid, nobody's getting paid.\"",
            [("(Take the sacks.)", "", 0, PEACE, PEACE, "")], say(story="wagon_sacks")),
    30880: ("\"Just go,\" Ugdak growls, and stamps his feet against the cold.", [("(Go.)", "", 0, SOUR, SOUR, "")],
            say()),
    30890: ("Ugdak's had enough. \"Thieves!\" The axe comes round.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 309 The Bristleback Seer
    30901: ("Under a hide awning, an old Bristleback seer stirs three steaming pots of grey mud with a thorn staff. The "
            "smell is extraordinary. She doesn't look round. / \"Razorfen.\" She sniffs. \"You stink of the Downs. "
            "Everyone stinks of something - that's the trouble.\" She taps a pot. \"Seer Hoggra. If you're here to ask "
            "for something, ask. If you're here to stare, the mud doesn't like it.\"", hoggra_hub(), say()),
    30902: ("Bloodthistle, kingsblood root, crushed earthroot and a bundle of something you only know from your elders' "
            "stories: stinkhorn bark. Bristleback thorn-mud. Rub it in your hide and you smell of nothing but the "
            "Barrens - nothing a hyena would lift its nose for.", hoggra_hub(), narr(sets="mud")),
    30903: ("Mud, and a seer who's beginning to find you tiresome.", hoggra_hub(), narr(patience=-1)),
    30904: ("You speak the old words over her fire - Agamaggan's words, from before the tribes split. Hoggra's stirring "
            "stops. \"Nobody's said those at my fire in thirty winters,\" she says. She ladles mud into a gourd and "
            "presses it on you. \"Thorn-mud. Rub it in, and the hyenas of Taurajo will smell the Barrens and nothing "
            "else. The Bristleback will help bring the old toymaker home.\"",
            [("Agamaggan's tusks guard you, seer.", "", 0, PEACE, PEACE, "")],
            say(emote=BOW, sets="thorn_mud", story="bristleback_allied")),
    30905: ("\"Taurajo.\" She thinks about it, stirring. \"For the toymaker? Hm. He made my grandsow a rattle once.\" "
            "She ladles a gourd full. \"Rub it in your bristles, all of it, and don't wash. You'll walk past a hyena's "
            "nose like a puff of wind.\" She grins, all tusk. \"Tell the Razorfen the Bristleback remember.\"",
            [("We'll tell them.", "", 0, PEACE, PEACE, "")], say(sets="thorn_mud", story="bristleback_allied")),
    30906: ("\"Hmph.\" She goes back to her stirring as if you've gone.", hoggra_hub(), say(emote=NO, patience=-1)),
    30907: ("Hoggra takes the little carved boar and turns it in her fingers. \"His work,\" she says. \"Nobody else "
            "carves the bristles one by one.\" She's quiet a while. Then she fills a gourd with mud and puts it in your "
            "hands with both of hers. \"Bring him home. The mud will get you in. The Bristleback will help you out.\"",
            [("We will.", "", 0, PEACE, PEACE, "")], say(sets="thorn_mud", story="bristleback_allied")),
    30908: ("The pots are heavy iron, and you heave them round the fire for her, one by one, while she directs you "
            "with her staff. When it's done she sits, puffing, and looks at you properly. \"Strong back, good manners. "
            "What do you want, Razorfen?\" You tell her. She hands you a gourd of mud without a word.",
            [("Thank you, seer.", "", 0, PEACE, PEACE, "")], say(sets="thorn_mud", story="bristleback_allied")),
    30909: ("You dip a finger in the thorn-mud and taste it. Thoughtfully. It tastes like a swamp died in a boot. "
            "\"Needs more beetle,\" you say. Hoggra stares at you - and then cackles until she has to sit down. \"It's "
            "for WEARING, you lump. Rub it in your bristles.\" She ladles you a gourd anyway, still wheezing. \"More "
            "beetle. Hah! A Bristleback after my own heart. Tell the Razorfen the Bristleback remember.\"",
            [("(More beetle next time.)", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, sets="thorn_mud",
                                                                       story="bristleback_allied")),
    30990: ("\"Enough!\" Hoggra flicks her staff, and boiling mud comes flying.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 311 The Taurajo Gate
    31101: ("Camp Taurajo's south gate: a palisade of whole tree-trunks, torches spitting in the snow. Two tauren braves "
            "lean on their spears beside it. Somebody has hung a single sprig of mistletoe on the gatepost, and somebody "
            "else has torn it half down. / \"Halt.\" The bigger one straightens. \"Brave Stormhoof. Camp's closed. "
            "Warchief's orders. Who are you, and what do you want at this hour?\"", gate_hub(), say()),
    31102: ("They talk low while they watch you. \"...in a cage, Tallgrass. On Winter Veil.\" \"Orders.\" \"I know "
            "they're orders.\" Neither of them likes it. Neither of them is going to say so to a stranger - but the "
            "unease is there, under every word.", gate_hub(), narr(sets="uneasy")),
    31103: ("Two braves, and the wind in the torches.", gate_hub(), narr(patience=-1)),
    31104: ("\"Frostfire,\" Stormhoof repeats, and lets out a breath. \"Goblin's word. Fine.\" He waves you through "
            "without looking at you - which, you suspect, is the point.",
            [("(Walk in.)", "", 0, PEACE, PEACE, "")], say(story="gate_quiet")),
    31105: ("You smear the grey mud through your bristles, gagging, and fall in among the kodos coming in from the "
            "night pasture. The braves count kodos. They do not count kodos very carefully. You're inside.",
            [("(Inside.)", "", 0, PEACE, PEACE, "")], narr(story="gate_quiet")),
    31106: ("Stormhoof looks at you for a long, long moment. Then at Tallgrass. \"Nobody tells us anything,\" Tallgrass "
            "says gloomily, and they let you in.", [("(In you go.)", "", 0, PEACE, PEACE, "")], say(story="gate_quiet")),
    31107: ("\"Hold it.\" Stormhoof's spear comes down across the gate.", gate_hub(), say(emote=NO, patience=-1)),
    31108: ("Round the back of the palisade, where the torchlight doesn't reach, there's a gap where a trunk has rotted. "
            "You squeeze through into the dark between two tents.", [("(Inside.)", "", 0, PEACE, PEACE, "")],
            narr(story="gate_quiet")),
    31109: ("Stormhoof's face works. Tallgrass looks at the ground. \"The Earthmother,\" Stormhoof says at last, "
            "\"doesn't keep cages.\" He steps aside. \"We didn't see you. We didn't see anything tonight.\"",
            [("Thank you, brave.", "", 0, PEACE, PEACE, "")], say(story="gate_quiet")),
    31110: ("You explain, very slowly and clearly, that you are a tauren calf. A large one. Unusually bristly. The braves "
            "look at you. They look at each other. \"He has got horns,\" Tallgrass says doubtfully. \"Those are tusks.\" "
            "\"Same thing, near enough.\" Stormhoof rubs his eyes. \"Nobody tells us anything. In you go, calf.\"",
            [("(Moo, gratefully.)", "", 0, PEACE, PEACE, "")], say(story="gate_quiet")),
    31180: ("\"Go away,\" Stormhoof says, tired. \"Please.\" You go round, the long way.",
            [("(Go round.)", "", 0, SOUR, SOUR, "")], say()),
    31190: ("\"Intruders!\" Stormhoof bellows, and the braves come at you.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 312 Mangletooth's Cage
    31201: ("In the middle of the camp, by the trading post, a wooden cage hangs from a post. Inside it, an old "
            "quillboar in a leather apron sits whittling a stick with a blunt knife: Mangletooth. He sees you and his "
            "whole face lights. Beside the cage, a broad orc gaoler sits on a barrel, a ring of keys at his belt. / "
            "\"Gorntusk. Gaoler.\" He doesn't get up. \"Prisoner's for the Warchief's escort. Nobody talks to him, "
            "nobody feeds him, and nobody sings. You. Move along.\"", cage_hub(), say()),
    31202: ("Gorntusk can't sit still. Every little while he stands, stamps the cold out of his feet, turns his back to "
            "warm his hands at the brazier - and the keys swing on his belt where anyone could see them. Mangletooth "
            "has noticed too. He winks.", cage_hub(), narr(sets="keys_habit")),
    31203: ("An orc on a barrel, a cage, and an old friend inside it.", cage_hub(), narr(patience=-1)),
    31204: ("Next time Gorntusk turns to the brazier you're at the cage. The lock is old and simple, and Mangletooth "
            "holds his breath while you work it. Click. He's out and gone into the dark between the tents before the "
            "gaoler's hands are warm, and you're a pace behind him.",
            [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="mangletooth_freed,cage_quiet")),
    31205: ("Gorntusk is on his feet. \"I said MOVE ALONG.\"", cage_hub(), say(emote=NO, patience=-1)),
    31206: ("You start the carol - the old one, the one every Barrens pup learns - and from the cage, croaky and "
            "delighted, Mangletooth joins in. Gorntusk stands up to stop you, and doesn't. By the fourth verse he's "
            "staring at his boots. By the sixth he unlocks the cage without a word, sits back on his barrel and covers "
            "his face. \"My mother used to sing that,\" he says. \"Go on. Get out.\"",
            [("(Go, gently.)", "", 0, PEACE, PEACE, "")], say(leaves="2", story="mangletooth_freed,cage_quiet")),
    31207: ("\"Amnesty?\" Gorntusk frowns. \"Nobody told me about any amnesty.\" But it IS Winter Veil, and nobody ever "
            "tells him anything. He grumbles, and unlocks the cage. \"If anyone asks, you showed me papers.\"",
            [("(Lead Mangletooth out.)", "", 0, PEACE, PEACE, "")], say(leaves="2", story="mangletooth_freed,cage_quiet")),
    31208: ("You slam your elbow down on the barrel. Gorntusk grins, and grips. It is a very long minute. The barrel "
            "groans. And then his arm goes over, and he laughs out loud and throws you the keys. \"Fair's fair! Get him "
            "out of here before the escort comes.\"", [("(Unlock the cage.)", "", 0, PEACE, PEACE, "")],
            say(emote=LAUGH, leaves="2", story="mangletooth_freed,cage_quiet")),
    31209: ("Gorntusk goes very still. \"Thokk? Little Thokk?\" He stands up. \"He's my sister's boy. They told me he "
            "was left in the snow.\" He looks at Mangletooth. Mangletooth nods: the wolf, the tent-peg, the cage on the "
            "sledge. The gaoler unlocks the cage with shaking hands. \"Go,\" he says. \"Before I think about it.\"",
            [("Thank you, Gorntusk.", "", 0, PEACE, PEACE, "")], say(leaves="2", story="mangletooth_freed,cage_quiet")),
    31290: ("\"Guards!\" Gorntusk swings his chained club off the barrel.", [("Fight him.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 313 The Gift Stockade
    31301: ("A stockade of sharpened stakes, piled to the top with stolen gifts: quillboar sacks, wrapped boxes, toys "
            "still smelling of fresh-cut wood. A goblin in spectacles sits on a crate with a ledger, ticking things off. "
            "/ \"Ledger Pinchcoin, quartermaster.\" She doesn't look up. \"If it's not on the manifest it doesn't exist, "
            "and you're not on the manifest. Good evening.\"", stockade_hub(), say()),
    31302: ("Upside down, the ledger reads: 'Thornfeast goods, held at Taurajo for onward shipment. Tree (one, large) "
            "sent ahead by the Gold Road, Far Watch toll, to ORGRIMMAR - Warchief's order.' Under it, in red: 'NB: "
            "payment due on delivery. NB: no payment received.' She's been underlining that line very hard.",
            stockade_hub(), narr(sets="manifest,unpaid")),
    31303: ("A goblin, a ledger, a hill of stolen presents.", stockade_hub(), narr(patience=-1)),
    31304: ("While she totals a column you work along the stack, tag by tag. 'ORGRIMMAR' comes off; 'RAZORFEN DOWNS' "
            "goes on. When the morning carts come, the gifts will go home - and Pinchcoin's own ledger says, in her own "
            "hand, where the tree went: north, by the Gold Road, to Orgrimmar.",
            [("(Slip out.)", "", 0, PEACE, PEACE, "")], narr(story="gifts_redirected,manifest_read")),
    31305: ("\"Ahem.\" She looks at you over her spectacles. \"Hands where I can see them.\"", stockade_hub(),
            say(patience=-1)),
    31306: ("Pinchcoin's pencil stops. She looks at the red line she's been underlining all week. \"No feast,\" she "
            "says. \"No feast, no bonus.\" She closes the ledger with a snap. \"You know what? The gifts are going "
            "south. Clerical error. And the tree went north, by the Gold Road, to Orgrimmar, if anybody asks. Which they "
            "won't, because I'm going home.\"", [("Good choice.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", story="gifts_redirected,manifest_read")),
    31307: ("She pulls out her own contract, reads it, and goes grey. 'Payment on delivery.' Same as the sledgers. "
            "Same as everyone. \"He's not going to pay ANY of us.\" She stands, ledger under her arm. \"The gifts can go "
            "back where they came from. The tree's gone north to Orgrimmar by the Gold Road. Tell him Pinchcoin sends "
            "her compliments.\"", [("We will.", "", 0, PEACE, PEACE, "")],
            say(leaves="0", story="gifts_redirected,manifest_read")),
    31308: ("Twenty-one. She looks at your cards, at hers, and sighs like a bellows. \"Fine. A deal's a deal.\" She "
            "tears the manifest out of the ledger and hands it over, and marks the whole stack 'RETURN TO SENDER'. "
            "\"The tree went to Orgrimmar. Gold Road. Don't tell anyone I lost at cards.\"",
            [("(Take the manifest.)", "", 0, PEACE, PEACE, "")], say(story="gifts_redirected,manifest_read")),
    31309: ("She sweeps up your coin. \"Pleasure. The manifest stays where it is.\"", stockade_hub(),
            say(emote=LAUGH, patience=-1)),
    31390: ("\"Thief!\" Pinchcoin produces a spring pistol from somewhere in her ledger.",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 314 The Commander's Doubt
    31401: ("A big tent at the edge of the camp, its flap tied back. Inside, an old tauren in a commander's mantle sits "
            "with a message tube on the table in front of him, unopened, and stares at it. He doesn't seem surprised to "
            "see quillboar at his door. / \"Commander Ahanu Highwind.\" His voice is a low rumble. \"I suppose you've "
            "come for the old toymaker. Sit, if you're going to talk.\"", ahanu_hub(), say()),
    31402: ("The message tube is sealed with the Warchief's wolf. It's the escort's orders - and he hasn't opened it. "
            "There's a little painted wooden kodo on his table, the paint worn thin. Quillboar work. He keeps touching "
            "it.", ahanu_hub(), narr(sets="doubt")),
    31403: ("An old commander and an unopened message.", ahanu_hub(), narr(patience=-1)),
    31404: ("Ahanu looks at the tube for a long time. Then he picks it up and drops it, still sealed, into the brazier. "
            "\"The escort's orders were lost in the snow,\" he says. \"They'll be looking for the camp on the wrong road "
            "until noon.\" He picks up the little kodo. \"My daughter's. The toymaker made it. Go.\"",
            [("Thank you, commander.", "", 0, PEACE, PEACE, "")], say(story="taurajo_looks_away")),
    31405: ("\"Hm.\" The rumble is colder now.", ahanu_hub(), say(emote=NO, patience=-1)),
    31406: ("He's quiet. \"She would ask me why the cage was there in the first place.\" He stands, slowly. \"The "
            "escort's orders have gone astray. A great pity. I'll see that the braves on the north road are watching "
            "the wrong way until dawn.\"", [("Earthmother keep you.", "", 0, PEACE, PEACE, "")],
            say(story="taurajo_looks_away")),
    31407: ("\"Thunder Bluff remembers,\" he says slowly. \"Old debts.\" He takes the sealed tube and turns it over. "
            "\"I didn't open this. I don't know what it says.\" He puts it in his coat. \"And I won't, until noon.\"",
            [("Thank you.", "", 0, PEACE, PEACE, "")], say(story="taurajo_looks_away")),
    31408: ("Ahanu rises to his full height, and his face closes. \"You will try.\" But he doesn't call his braves. "
            "\"Take your toymaker and go. I won't help you. I won't stop you.\"", [("(Go.)", "", 0, SOUR, SOUR, "")],
            say()),
    31480: ("\"Leave me be,\" Ahanu says, and turns back to the tube.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    31490: ("The old commander sighs, and takes up his great totem. \"So be it.\"", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 316 The Way Out
    31601: ("The north road out of Taurajo runs past the kennels. A broad orc in a hide coat leans on the kennel post, "
            "and two hyenas pace at the end of their chains, noses working at the wind. / \"Kennelmaster Grizzlerump.\" "
            "He scratches a hyena's ears. \"Nobody leaves the camp tonight. The girls here will tell me if anybody tries.\"",
            kennel_hub(), say()),
    31602: ("The hyenas aren't straining at the chain for blood: they're cold, and bored, and they're fixed on anything "
            "that moves. Something small rolling past in the dark would have them off after it in a heartbeat - and "
            "their master with them.", kennel_hub(), narr(sets="distract")),
    31603: ("Two hyenas, a lot of teeth, and a man who loves them.", kennel_hub(), narr(patience=-1)),
    31604: ("You pass the kennel downwind under the stinking thorn-mud, close enough to touch. The hyenas lift their "
            "noses, sniff - Barrens, grass, nothing - and settle again. You're past. And then, behind you in the camp, "
            "the alarm drum starts: somebody has found the empty cage.", last_stretch_hub(), narr()),
    31605: ("Mangletooth grins and winds the little clockwork boar - a whittled thing with a spring from a goblin "
            "lantern - and sets it down on the road. It goes rattling off into the dark squeaking. Both hyenas go after "
            "it in a frenzy. The kennelmaster doesn't. He watches them go, sighs, and turns back to the road - and to "
            "you. Behind you, in the camp, the alarm drum starts up.", last_stretch_hub(), narr(sets="distract")),
    31606: ("\"Warchief's orders?\" Grizzlerump frowns, then shrugs. \"Better you than me. It's bitter out there.\" "
            "He hauls the hyenas aside - and then the alarm drum starts up in the camp behind you, and he frowns. "
            "\"Hang on. Where's your writ?\"", last_stretch_hub(), say()),
    31607: ("A hyena's head snaps round. Its hackles rise.", kennel_hub(), narr(patience=-1)),
    31608: ("You keep to the black shadow of the kennel wall, one step at a time, and the hyenas never turn their "
            "heads. You're past - and behind you the alarm drum starts up. The camp is waking.", last_stretch_hub(),
            narr()),
    31609: ("You roll in the kennel straw until your eyes water. The hyenas lift their heads, sniff, and decide you are "
            "a very large, very ugly hyena with poor manners. One of them licks your ear. Grizzlerump looks straight at "
            "you, shrugs, and goes back to whittling. You're past - and then the alarm drum starts up behind you.",
            last_stretch_hub(), narr()),
    31621: ("You run. Mangletooth clings to your bristles, whooping like a pup. Behind you the drum booms, torches "
            "swing, somebody shouts - and then there's nothing behind you but snow, and the north road, and the stars.",
            [("(North.)", "", 0, PEACE, PEACE, "")], narr(story="escaped_quiet")),
    31622: ("\"THAT way?\" Grizzlerump spins round, sees the torches, sees the empty cage, and is off toward it at a "
            "run with both hyenas yelping at his heels. You walk out of Taurajo with the man who's looking for you "
            "running the other way.", [("(Walk.)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="escaped_quiet")),
    31623: ("Two clips, as you pass. The hyenas notice they're free a heartbeat after you do, and go off after anything "
            "that smells of supper - which is the camp's smokehouse. Grizzlerump goes after them, howling their names. "
            "Nobody is guarding the road at all.", [("(Out.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0", story="escaped_quiet")),
    31624: ("Your war-cry goes out over the snow, and from the dark the Razormane answer it - and come, a whole warband "
            "of red-dyed bristles, howling, through the kennel fence and out the other side, kicking over everything a "
            "kennel has. This is the most fun Kragtusk has had all winter. In the chaos, you walk out of Taurajo.",
            [("(Lok'tar, Razormane!)", "", 0, PEACE, PEACE, "")], narr(leaves="0", story="escaped_quiet")),
    31625: ("A hyena yelps. Grizzlerump's head comes round. The drum is louder.", last_stretch_hub(),
            narr(patience=-1)),
    31690: ("\"Get 'em, girls!\" The chains come off, and the alarm drum booms behind you.",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),
}

OUTCOMES = {
    306: {"fight": "razormane_broken,lean-1"},
    309: {"fight": "lean-1"},
    312: {"fight": "mangletooth_freed,cage_bloody,lean-1"},
    313: {"fight": "manifest_read"},
    314: {"fight": "ahanu_fought,lean-1"},
    316: {"fight": "escaped_loud"},
}
# if the commander looks away, the escort is on the wrong road until noon: nobody has to fight it
ABSENT = {315: "story:taurajo_looks_away"}


def tells(dialogue, settings):
    retell(dialogue, settings, 306, [
        (0, "Kragtusk's warriors bellow; he shouts loudest."),
        (12, "A little wooden boar hangs at the war-chief's neck, worn smooth. His hand keeps finding it.", "kragtusk_pup"),
    ], fits=[("Mangletooth carved for every pup", "kragtusk_pup")], clashes=["The Warchief himself sent us"])
    retell(dialogue, settings, 308, [
        (0, "The kodos steam; the driver and the guard shout."),
        (11, "The guard hunches into his cloak at every gust and keeps looking at Taurajo's fires. He hates the cold more "
             "than he loves his orders.", "ugdak_cold,argue"),
    ], fits=[("We'll mind your wagon", None), ("(Slip round the back", "argue")])
    retell(dialogue, settings, 309, [
        (0, "Three pots of grey mud steam under the awning."),
        (13, "The seer's hands are cracked from the mud, and her eyes are kind, and very tired. She respects the old "
             "ways and a strong back more than any argument.", "mud"),
    ], fits=[("(Ask Agamaggan's blessing", None), ("(Help her stir", None)])
    retell(dialogue, settings, 311, [
        (0, "Two braves at the gate; a sprig of mistletoe, half torn down."),
        (12, "\"...in a cage, on Winter Veil.\" They don't like it. Neither of them meets your eye.", "uneasy"),
    ], fits=[("A toymaker in a cage", "uneasy")], clashes=["We're the Winter Revelers"])
    retell(dialogue, settings, 312, [
        (0, "The gaoler sits on his barrel; the keys hang at his belt."),
        (12, "Every little while he turns his back to warm his hands at the brazier, and the keys swing.", "keys_habit"),
        (15, "He warms his hands, he hums under his breath - an old carol, half-remembered - and stops himself when he "
             "notices. He was somebody's child, once, at Winter Veil.", "keys_habit,carol"),
    ], fits=[("(While his back's turned", "keys_habit"), ("(Start a Thornfeast carol", "carol")],
        clashes=["It's Winter Veil. Every prisoner"])
    retell(dialogue, settings, 313, [
        (0, "The quartermaster ticks her ledger; one line has been underlined over and over."),
        (13, "The underlined line is in red: 'No payment received.' She's furious, and has nobody to be furious at.",
         "unpaid"),
    ], fits=[("Who's paying you?", "unpaid")])
    retell(dialogue, settings, 314, [
        (0, "A message tube lies on the commander's table, sealed."),
        (13, "The seal is unbroken. He's been looking at it a long time - and at a little painted kodo beside it, quillboar "
             "work, worn with love.", "doubt"),
    ], fits=[("You don't like this order", "doubt"), ("The quillboar are Agamaggan's children", None)],
        clashes=["Stand aside, or we go through you."])
    retell(dialogue, settings, 316, [
        (0, "Two hyenas pace at the end of their chains."),
        (12, "Their noses work at the wind, and they jerk round at anything that moves - bored, and cold.", "distract"),
    ], fits=[("(Let Mangletooth wind up", "distract")], clashes=["(Keep to the shadows"])

# a levelled zone with a reward on top (tools/endgame.py): the title for getting Mangletooth out without a fight, and
# however he got out, the Spirit of the Wind - his thanks: Agamaggan's wind at the heroes' backs
LEVELLED = True
LAIR = {
    # the act's climax: the way out of Taurajo, with the camp waking behind you
    316: [
        ("phase", "Off the Chains", "Grizzlerump kicks the kennel gate wide open, and everything inside it with teeth "
         "comes out.", "1d8", "Piercing", "DEX", 0, 0.0, 0, 50, ""),
        ("burst", "Taurajo Wakes", "Arrows from the stockade wall, loosed at the noise by braves who can't see what "
         "they're shooting at.", "2d6", "Piercing", "DEX", 12, 3.0, 0, 0, "story:taurajo_looks_away"),
        ("grip", "Snare Chain", "A loose kennel chain whips across the snow and snarls round someone's legs.", "",
         "Bludgeoning", "STR", 12, 3.0, 0, 0, ""),
        ("burst", "The Pack Piles In", "The freed hyenas go for whoever is nearest, all at once.", "2d6", "Piercing",
         "DEX", 12, 2.5, 0, 0, "before:1"),
        ("call", "The Kennel Empties", "Another hyena slinks out of the kennel, grinning.", "", "Piercing", "DEX", 0,
         0.0, 4127, 2, "before:1"),
        ("aid", "Kragtusk's Warband", "Razormane war-cries from the dark: Kragtusk's tuskers hit the kennel fence from "
         "the other side.", "2d6", "Slashing", "DEX", 0, 0.0, 0, 0, "if:razormane_allied"),
        ("aid", "The Clockwork Boar", "Mangletooth winds his little clockwork boar and sends it squealing across the "
         "snow. The hyena that catches it gets a spring in the face.", "1d8", "Bludgeoning", "DEX", 0, 0.0, 0, 0,
         "if:mangletooth_freed"),
        ("mend", "Hoggra's Poultice", "The thorn-mud Seer Hoggra gave you stings like fury and closes cuts like "
         "stitches.", "1d6+1", "Bludgeoning", "DEX", 0, 0.0, 0, 0, "if:bristleback_allied"),
    ],
}
REWARDS = {312: [(0, 0, 0, 185, "story:cage_quiet"),                 # Friend of Mangletooth
                 (0, 0, 0, 0, "story:mangletooth_freed", 202001)]}  # Spirit of the Wind (tools/endgame.py SPIRIT_OF_THE_WIND)
