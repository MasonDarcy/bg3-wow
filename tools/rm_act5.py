"""SPOILERS. Razorman Christmas, Act V - Orgrimmar (dnd zone 46, level 7; 11000 XP). The finale.

The heist on the Warchief's city on the night of his cancelled Winter Veil. The way in depends on the plan chosen at the
planning fire (story plan_*: tools/rm_act4.py): the gate opens on a different line for each (STARTS), the sappers come up
behind the Snowfall Sentries so that fight never happens (ABSENT), and Mankrik's rider pass and Gar'Thok's garrison
mark open the gate for anyone. Inside: the feast the Warchief confiscated, the presents fenced in the Drag, the real
Great-father Winter in a cage in the Valley of Spirits, old Eitrigg, who knows why Thrall cancelled it all, and the
quillboar's tree in the shadow of Grommash Hold.

  335 The Gate of Orgrimmar       Kor'kron Gatekeeper Durza (talk; four ways in)
  336 The Confiscated Feast       the Valley of Strength's feast-wardens (talk)
  337 The Drag Fence              Kizzle Quickfinger, selling the stolen presents (talk; presents_recovered)
  338 The Snowfall Sentries       Kor'kron on the inner wall (fight; gone for the sappers' road)
  339 The Great-father's Cage     the real Great-father Winter, under guard (talk; greatfather_bell, greatfather_with_us)
  340 Eitrigg's Watch             the old warrior knows the Warchief's heart (talk; thrall_heart_known, new_wolf)
  341 The Tree in the Hold        the quillboar's tree, wrapped for the Warchief (talk; tree_saved, tree_quiet)
  342 The Warchief of Winter      Thrall, in the Great-father's coat (talk or the boss fight: phases and a lair)

The heist pays off: every plan, friend and deed from the road opens a door in the city (options needing
story:plan_*, rider_pass, garthok_pass, toll_passed, wind_riders_free ...), so a well-prepared party walks through
scenes a bold one has to fight or roll for.

The Warchief can be redeemed, but only in two steps: by someone who learned why (Eitrigg), brought him what he lost
(Mangletooth's carved wolf: new_wolf) and talks him round (Persuasion DC 16; the orphans' letters, the Great-father's
bell and a good read of him give advantage) - and then answers what he asks next: what to do with the empty place at
his side (the Thornheart's bones, the Great-father, or one more check). Otherwise he can be faced down (Intimidation:
the tree back, grudgingly; easier for those who walked in by the front gate) or fought.
The fight is three stages (the coat, Thrall, the storm) and its lair is the rest of the campaign coming home: hazards
the party put right on the road are gone (the fireworks, the Kor'kron, the Burning Blade, the Great-father's cold, the
grief-wolves), and the friends they made come to help (aid / mend: the plan's own, the Great-father, the Greench,
Metzen, the wind riders). Titles for how it ended, and for the quiet ways through (REWARDS, tools/rm_titles.py).
"""
from dialogue_defs import (END, FIGHT, PEACE, SOUR, AMBUSH, EXCLAIM, LAUGH, NO, ROAR, BOW, CHEER, KNEEL, ONCE,  # noqa: F401
                           need, wager, pay, retell)
from rm_defs import G, narr, say

LEVELLED = True                 # a levelled zone (tools/endgame.py): encounters pay XP, REWARDS on top
ZONE = (46, "Orgrimmar", 7, "1637", "")

NPCS = {
    9100061: (3296, "Kor'kron Gatekeeper Durza", "Gate of Orgrimmar", [4601], (1905, 0, 2507)),
    9100062: (14304, "Kor'kron Gate Guard", None, [14360, 14361], (5289, 0, 0)),
    9100063: (3296, "Feast-Warden Grakka", "Warchief's Confiscations", [4602], (1905, 0, 0)),
    9100064: (3296, "Feast-Warden", "Warchief's Confiscations", [4259, 4260], (1905, 0, 0)),
    9100065: (15745, "Kizzle Quickfinger", "Discreet Goods", [15698], (0, 0, 0)),
    9100066: (14304, "Snowfall Sentry", "Kor'kron", [14362, 14363], (5289, 0, 2507)),
    9100067: (3296, "Jailer Gorka Icebrow", "Kor'kron", [4601], (1905, 0, 0)),
    9100068: (14304, "Kor'kron Cage-Warden", None, [14360], (5289, 0, 0)),
    9100070: (3144, "Eitrigg", "Warchief's Guard", [1619], (10612, 0, 0)),
    9100071: (14304, "Kor'kron Treewarden", None, [14361, 14362], (5289, 0, 0)),
    9100072: (15745, "Ribbonknot", "Warchief's Wrapper", [15698], (0, 0, 0)),
    9100089: (14304, "Kor'kron Honor Guard", None, [14363], (5289, 0, 0)),
    9100090: (4949, "The Warchief of Winter", None, [13370], (12183, 0, 0)),
    9100095: (29264, "Grief-Wolf", None, [21114], (0, 0, 0)),
}

STATS = {
    9100061: ("Kor'kron Gatekeeper Durza - the gate's captain", 17, 70, 9, 18, 12, 16, 10, 13, 12, "Gate-Axe", 7,
              "1d12+4", "Slashing", "Throwing Axe", 7, "1d6+4", "Slashing", 12, 1100, ""),
    9100062: ("Kor'kron Gate Guard", 16, 50, 9, 16, 12, 15, 9, 11, 9, "Halberd", 6, "1d10+3", "Slashing", "", 0, "",
              "Slashing", 0, 700, ""),
    9100063: ("Feast-Warden Grakka - keeper of the confiscated feast", 15, 60, 9, 17, 11, 16, 10, 12, 11, "Cleaver",
              7, "1d10+4", "Slashing", "Thrown Ladle", 5, "1d4+3", "Bludgeoning", 12, 1000, ""),
    9100064: ("Feast-Warden", 14, 45, 9, 15, 11, 14, 9, 10, 9, "Club", 5, "1d8+3", "Bludgeoning", "", 0, "",
              "Bludgeoning", 0, 600, ""),
    9100065: ("Kizzle Quickfinger - a Drag fence", 14, 45, 9, 9, 17, 13, 15, 12, 15, "Wrapped Shiv", 7, "1d6+4",
              "Piercing", "Popper Pistol", 7, "2d6+3", "Piercing", 15, 900, ""),
    9100066: ("Snowfall Sentry - a Kor'kron on the inner wall", 17, 55, 9, 17, 12, 16, 9, 12, 9, "Kor'kron Axe", 7,
              "1d12+3", "Slashing", "Crossbow", 6, "1d10+2", "Piercing", 24, 700, "Cold"),
    9100067: ("Jailer Gorka Icebrow - a Kor'kron jailer", 16, 60, 9, 17, 11, 16, 10, 12, 9, "Jailer's Flail", 7,
              "1d10+4", "Bludgeoning", "", 0, "", "Bludgeoning", 0, 900, "Cold"),
    9100068: ("Kor'kron Cage-Warden", 16, 50, 9, 16, 12, 15, 9, 11, 9, "Spear", 6, "1d8+4", "Piercing", "Spear", 6,
              "1d8+4", "Piercing", 12, 700, ""),
    9100070: ("Eitrigg - an old warrior of the Horde", 18, 80, 9, 19, 11, 16, 12, 15, 13, "Old Warblade", 8,
              "2d6+4", "Slashing", "", 0, "", "Slashing", 0, 1400, ""),
    9100071: ("Kor'kron Treewarden", 16, 55, 9, 17, 12, 15, 9, 11, 9, "Kor'kron Axe", 7, "1d12+3", "Slashing", "", 0,
              "", "Slashing", 0, 700, ""),
    9100072: ("Ribbonknot - the Warchief's wrapper", 14, 40, 9, 9, 17, 12, 14, 12, 14, "Scissors", 6, "1d6+3",
              "Slashing", "Ribbon Snare", 6, "2d6+2", "Bludgeoning", 15, 600, ""),
    9100089: ("Kor'kron Honor Guard - the Warchief's own", 17, 55, 9, 17, 12, 16, 9, 12, 10, "Kor'kron Axe", 7,
              "1d12+4", "Slashing", "", 0, "", "Slashing", 0, 700, ""),
    9100095: ("Grief-Wolf - the Warchief's storm in a wolf's shape", 14, 30, 12, 15, 15, 13, 3, 12, 6, "Frost Bite", 6,
              "2d6+3", "Cold", "", 0, "", "Cold", 0, 300, "Cold"),
    9100090: ("The Warchief of Winter - Thrall, in the Great-father's coat", 18, 180, 9, 20, 12, 18, 14, 17, 18,
              "Doomhammer", 9, "2d8+6", "Bludgeoning", "Lightning Bolt", 9, "3d8", "Lightning", 24, 1600,
              "Lightning"),
}

ZONE_ID = 46
ENCOUNTERS = [
    (335, ZONE_ID, "The Gate of Orgrimmar", 11, 30, 1400, 0, "", [
        (G + 601, 9100061, 1517.0, -4419.0, 18.0, 3.10),
        (G + 602, 9100062, 1521.0, -4425.0, 18.0, 3.00),
    ]),
    (336, ZONE_ID, "The Confiscated Feast", 10, 28, 1300, 0, "", [
        (G + 611, 9100063, 1576.1, -4293.2, 26.0, 4.20),
        (G + 612, 9100064, 1578.2, -4297.0, 26.3, 4.10),
        (G + 613, 9100064, 1571.0, -4289.0, 26.0, 4.30),
    ]),
    (337, ZONE_ID, "The Drag Fence", 10, 28, 1300, 0, "", [
        (G + 621, 9100065, 1773.1, -4280.2, 7.9, 1.60),
    ]),
    (338, ZONE_ID, "The Snowfall Sentries", 13, 30, 1400, 0, "", [
        (G + 631, 9100066, 1892.0, -4322.1, 23.4, 1.90),
        (G + 632, 9100066, 1897.0, -4318.0, 23.4, 2.00),
    ]),
    (339, ZONE_ID, "The Great-father's Cage", 10, 28, 1300, 0, "", [
        (G + 641, 9100067, 1879.1, -4708.2, 40.1, 0.60),
        (G + 642, 9100068, 1884.0, -4712.0, 40.1, 0.80),
    ]),
    (340, ZONE_ID, "Eitrigg's Watch", 10, 28, 1400, 0, "", [
        (G + 651, 9100070, 2003.1, -4840.2, 52.0, 3.90),
    ]),
    (341, ZONE_ID, "The Tree in the Hold", 11, 28, 1300, 0, "", [
        (G + 661, 9100071, 1925.8, -4238.0, 42.1, 1.60),
        (G + 662, 9100072, 1930.0, -4233.0, 42.1, 1.70),
    ]),
    (342, ZONE_ID, "The Warchief of Winter", 12, 30, 1600, 0, "", [
        (G + 671, 9100090, 1919.8, -4124.7, 43.6, 4.70),
    ]),
]

# a big party brings the Warchief's honor guard down the stair
MINIONS = {342: 9100089}
LEGENDARY = {342: 2}

SETTINGS = {
    335: {"patience": 3, "snap": 33590, "meter": "Suspicion", "sour": 33580},
    336: {"patience": 3, "snap": 33690, "meter": "Temper", "sour": 33680},
    337: {"patience": 3, "snap": 33790, "meter": "Patience"},
    339: {"patience": 3, "snap": 33990, "meter": "Suspicion", "sour": 33980},
    340: {"patience": 3, "snap": 34090, "meter": "Patience", "sour": 34080},
    341: {"patience": 2, "snap": 34190, "meter": "Alarm"},
    342: {"patience": 3, "snap": 34290, "meter": "Wrath"},
}
START = {
    335: (33501, "The great gate of Orgrimmar stands open behind you."),
    336: (33601, "The Valley of Strength smells of roast boar and pine."),
    337: (33701, "Kizzle's stall in the Drag is shuttered, a 'GONE FISHING' sign on the door."),
    339: (33901, "The cage in the Valley of Spirits stands open and empty, frost still on the bars."),
    340: (34001, "Eitrigg stands at his post in the Valley of Honor, watching the hold."),
    341: (34101, "The courtyard is empty. Pine needles lie where the tree stood."),
    342: (34201, "Grommash Hold is quiet. The throne stands empty."),
}
# the plan chosen at the planning fire opens the gate on its own line (tools/story.py STARTS)
STARTS = {
    335: [("story:plan_masque", 33508), ("story:plan_gift", 33509), ("story:plan_sappers", 33510)],
}
# the sappers come up behind the inner wall: nobody meets the Snowfall Sentries
ABSENT = {338: "story:plan_sappers"}


def gate_passes():
    return [
        ("(Show Mankrik's wind rider pass.)", "", 0, 33504, 33504, "", need("story:rider_pass", once=True)),
        ("(Show Gar'Thok's garrison mark.)", "", 0, 33505, 33505, "", need("story:garthok_pass", once=True)),
    ]


def gate_hub():
    return [
        ("(Watch the gate a while from the road.)", "Perception", 13, 33502, 33503, "", ONCE),
        *gate_passes(),
        ("We're quillboar, and we've come for our tree. Stand aside.", "Intimidation", 17, 33506, 33507, "", ONCE),
        ("(Slip through on the change of the watch.)", "Stealth", 16, 33511, 33507, "", need("", adv="gate_watch",
                                                                                              once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away down the road.", "", 0, END, END, ""),
    ]


def masque_hub():
    return [
        ("(Lead the troupe in 'The Kodo Who Ate Winter Veil', loud.)", "Performance", 14, 33512, 33514, "", ONCE),
        ("We're the Warchief's own revelers. Booked by the hold. Look, here's the bell.", "Deception", 15, 33512,
         33514, "", ONCE),
        *gate_passes(),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]


def gift_hub():
    return [
        ("A gift for the Warchief, from the Razormane of Durotar. To be opened by him and him alone.", "Deception",
         14, 33513, 33514, "", ONCE),
        ("(Put your shoulder to the cart and roll it through before anyone can think.)", "Athletics", 15, 33513,
         33514, "", ONCE),
        ("(Thump the box twice: Kreenig's band bursts out of it.)", "", 0, AMBUSH, AMBUSH, ""),
        *gate_passes(),
    ]


def sappers_hub():
    return [
        ("(Slip away into the crowd running toward the noise.)", "Stealth", 13, 33515, 33514, "", ONCE),
        ("(Fall on the gate guards before they turn round.)", "", 0, AMBUSH, AMBUSH, ""),
        ("Kor'kron! The tunnels are coming down - get to the Valley of Wisdom!", "Deception", 15, 33515, 33514, "",
         ONCE),
    ]


def feast_hub():
    return [
        ("(Watch the feast-wardens.)", "Insight", 14, 33602, 33603, "", ONCE),
        ("This is a Thornfeast table. Share it out, the way it should be.", "Persuasion", 16, 33604, 33605, "",
         need("", adv="wardens_hungry", once=True)),
        ("The Crossroads are singing again. Did nobody tell you?", "", 0, 33606, 33606, "",
         need("story:crossroads_rallied", once=True)),
        ("(Haul the laden tables out into the hungry crowd.)", "Athletics", 15, 33607, 33605, "", ONCE),
        ("(Sing the old Winter Veil carol, the one every orc grandmother knows.)", "Performance", 13, 33608, 33605,
         "", ONCE),
        ("(Strike up 'The Kodo Who Ate Winter Veil'. You're the feast's entertainment - booked by the hold, beards and "
         "all.)", "", 0, 33609, 33609, "", need("story:plan_masque", once=True)),
        ("(Eat an entire kodo rib in one go, Razormane-style, and hand Grakka the other one.)", "", 0, 33610, 33610,
         "Razormane", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the feast.", "", 0, END, END, ""),
    ]


def fence_hub():
    return [
        ("(Look over the presents on her stall.)", "Investigation", 14, 33702, 33703, "", ONCE),
        ("The Warchief would like to know who's selling his confiscations.", "Intimidation", 15, 33704, 33705, "",
         need("", adv="kizzle_seals", once=True)),
        ("Pinchcoin's ledger says these presents were sent to us. Here's the page.", "", 0, 33706, 33706, "",
         need("story:gifts_redirected", once=True)),
        pay("(Buy the lot.)", 4000, 33707, {"once": True}),
        wager("Highroll. Our presents against our purse.", "dice", 1500, 33707, 33705, {"once": True}),
        ("(While she haggles, fill a sack from the back of the stall.)", "Sleight of Hand", 16, 33708, 33705, "",
         ONCE),
        ("We're the Warchief's tithe-men. Taxmaster Grubjaw sends his regards, and he wants his cut of Discreet Goods.",
         "", 0, 33709, 33709, "", need("story:toll_passed", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her to her business.", "", 0, END, END, ""),
    ]


def cage_hub():
    return [
        ("(Look the jailers over.)", "Perception", 13, 33902, 33903, "", ONCE),
        ("Let him go, and the cold goes with him. You'll have your feet back.", "Persuasion", 15, 33904, 33905, "",
         need("", adv="jailer_cold", once=True)),
        ("Warchief's orders: the prisoner's to be brought to the hold. Now.", "Deception", 16, 33904, 33905, "",
         ONCE),
        ("(Pick the cage's lock behind the cage-warden's back.)", "Sleight of Hand", 15, 33906, 33905, "", ONCE),
        ("(Shake the sleigh bells you brought from Metzen.)", "", 0, 33907, 33907, "",
         need("story:metzen_freed", once=True)),
        ("(Pack the last fistful of Kul Tiran powder into the cage lock, and stand well back.)", "", 0, 33908, 33908,
         "", need("story:plan_sappers", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the cage.", "", 0, END, END, ""),
    ]


def eitrigg_hub():
    return [
        ("(Read the old warrior.)", "Insight", 14, 34002, 34003, "", ONCE),
        ("Why did he cancel it, Eitrigg? What happened to him?", "Persuasion", 16, 34004, 34005, "",
         need("", adv="eitrigg_grief", once=True)),
        ("(Show him the orphans' letters.)", "", 0, 34004, 34004, "", need("story:letters_carried", once=True)),
        ("You marched with him out of the camps. You must know.", "History", 14, 34004, 34005, "", ONCE),
        ("Tell us what's wrong with him, or we'll ask him ourselves - with our tusks.", "Intimidation", 17, 34006,
         34005, "", ONCE),
        ("Gar'Thok of Razor Hill sends his regards. He said you'd tell us the truth.", "", 0, 34004, 34004, "",
         need("story:garthok_pass", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him at his post.", "", 0, END, END, ""),
    ]


def tree_hub():
    return [
        ("(Watch the courtyard from the shadows.)", "Perception", 13, 34102, 34103, "", ONCE),
        ("(Creep in and cut the tree loose.)", "Stealth", 16, 34104, 34105, "", need("", adv="warden_dozing",
                                                                                      once=True)),
        ("We're here to carry the tree in for the Warchief's feast.", "Deception", 15, 34106, 34105, "", ONCE),
        ("Great-father Winter himself wants his tree back.", "", 0, 34107, 34107, "",
         need("story:greatfather_with_us", once=True)),
        ("(Grab the tree and run.)", "Athletics", 17, 34108, 34105, "", ONCE),
        ("(Wave over Kreenig's band, still in their bows and ribbon: 'Warchief's returns. This one's going back.')", "",
         0, 34109, 34109, "", need("story:plan_gift", once=True)),
        ("(Revelers, here to dress the Warchief's tree! It has to go to the dressing room first, obviously.)", "", 0,
         34110, 34110, "", need("story:plan_masque", once=True)),
        ("(Roll it down the sappers' tunnel, roots first. It's a tight fit. Quillboar are good at tight fits.)", "", 0,
         34111, 34111, "", need("story:plan_sappers", once=True)),
        ("(Wave at the sky. Sky-Captain Zuvrak said if you ever needed a lift...)", "", 0, 34112, 34112, "",
         need("story:wind_riders_free", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ]


def warchief_hub():
    return [
        ("(Read the Warchief.)", "Insight", 15, 34202, 34203, "", ONCE),
        ("(Put the orphans' letters in his hands.)", "", 0, 34204, 34204, "", need("story:letters_carried", once=True)),
        ("(Ring the Great-father's bell.)", "", 0, 34205, 34205, "", need("story:greatfather_bell", once=True)),
        ("(Give him Mangletooth's carved wolf.)", "", 0, 34206, 34206, "", need("story:new_wolf", once=True)),
        ("Give us back our tree and our friend's presents, Warchief, or we take them.", "Intimidation", 18, 34209,
         34210, "", need("", adv="story:plan_bold", once=True)),
        ("(Tell him what the bones on the Thornheart are for. Every Razorfen pup knows.)", "", 0, 34211, 34211,
         "Razorfen", need("story:tree_saved", once=True)),
        ("(Tell him what the bones on the Thornheart are for.)", "Religion", 13, 34211, 34212, "",
         need("story:tree_saved", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]



def empty_place_hub():
    # the second step: he'll come to the feast - and what does he do with the empty place beside him?
    return [
        ("(Hang the wolf on the Thornheart, with the bones of everyone the Razorfen have lost.)", "", 0, 34207, 34207,
         "", need("bones_told", once=True)),
        ("Let the old man answer that one.", "", 0, 34214, 34214, "", need("story:greatfather_with_us", once=True)),
        ("You keep it. You set her a bowl at the table. That's what the place is for.", "Persuasion", 15, 34207, 34208,
         "", need("", adv="softened", once=True)),
        ("(Say nothing. Sit down on the step beside him, and wait.)", "Insight", 14, 34207, 34208, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
    ]

DIALOGUE = {
    # ------------------------------------------------------------------ 335 The Gate of Orgrimmar
    33501: ("The great gate of Orgrimmar: iron spikes, red stone, and every brazier on the wall lit and no lantern "
            "anywhere. Kor'kron in black plate hold the way, and their captain plants her axe in the road in front of "
            "you. / \"Quillboar.\" Gatekeeper Durza looks you up and down as if you'd crawled out of her boot. \"On "
            "Winter Veil night. Which there isn't one of. Turn round.\"", gate_hub(), say()),
    33502: ("The Kor'kron change the watch on the hour, and they're sloppy about it: the old watch heads for the "
            "barracks fires before the new one has come down off the wall. For a dozen heartbeats, the gate holds only "
            "Durza and one guard, and Durza is always signing the book.", gate_hub(), narr(sets="gate_watch")),
    33503: ("A gate, a captain, a lot of iron.", gate_hub(), narr(patience=-1)),
    33504: ("Durza turns Mankrik's pass over in her fingers - the wind rider stamp of the Crossroads, his scrawl beneath "
            "it. \"Mankrik.\" She snorts. \"That old fool vouches for quillboar now.\" She hands it back. \"Fine. "
            "Through. And if you're trouble, it's his neck as well as yours.\"",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say()),
    33505: ("Durza looks at the slate with Gar'Thok's mark on it a long time. \"Old Gar'Thok,\" she says at last. \"I "
            "learned the axe from him.\" She steps aside. \"Whatever he sees in you - I hope it's there.\"",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say()),
    33506: ("You don't step back, and neither does anyone behind you. Durza looks along your line - tusks, bristles, "
            "the whole long road from the Downs in your faces - and then, very slowly, she pulls her axe out of the "
            "road. \"Your tree,\" she says. \"Gods. Go on, then. I never saw you.\"",
            [("(Go through.)", "", 0, PEACE, PEACE, "")], say()),
    33507: ("\"Kor'kron!\" Durza's axe comes up. \"Last warning, pigs.\"", gate_hub(), say(emote=ROAR, patience=-1)),
    33508: ("Down the road to the great gate comes a troupe of Winter Revelers - red coats, white beards, bells on every "
            "hoof, and tusks under the beards if you look. The Kor'kron look. Gatekeeper Durza plants her axe in the "
            "road. \"There's no Winter Veil,\" she says. \"Who booked you?\"", masque_hub(), say()),
    33509: ("A kodo plods up the road to the great gate, dragging a cart, and on the cart is a present the size of a "
            "hut: red paper, gold ribbon, a bow like a wind rider's wings, and a tag reading TO THE WARCHIEF. Something "
            "inside it sneezes. Gatekeeper Durza plants her axe in the road. \"What,\" she says, \"is THAT.\"",
            gift_hub(), say()),
    33510: ("The ground jumps. Somewhere under the Valley of Wisdom the Kul Tiran powder goes up with a roar, and the "
            "whole city turns to look - and you climb out of a collapsed cellar behind the great gate, coughing, "
            "covered in red dust, with the Kor'kron gate guards' backs to you.", sappers_hub(), narr()),
    33511: ("On the hour, the watch changes. The old watch heads for the fires, Durza bends over her book - and you're "
            "through, and in the shadows of the Valley of Strength, before the new watch is down off the wall.",
            [("(Into the city.)", "", 0, PEACE, PEACE, "")], narr()),
    33512: ("Durza listens to a whole verse with her arms folded. Then a second. Then, under the helmet, something "
            "might be a smile. \"Go on,\" she says. \"Go and sing at somebody else.\" The Kor'kron step aside, and one "
            "of them is humming.", [("(Sing your way in.)", "", 0, PEACE, PEACE, "")], say(emote=LAUGH)),
    33513: ("\"For the Warchief,\" Durza says. She looks at the bow. She looks at the cart. She decides, very visibly, "
            "that this is the hold's problem and not hers. \"Through. Straight to the Valley of Strength. Don't stop.\" "
            "The box gives a muffled, delighted snort as it rolls through the gate.",
            [("(Roll on in.)", "", 0, PEACE, PEACE, "")], say()),
    33514: ("\"Hold it.\" Durza's eyes narrow. The Kor'kron close in.", gate_hub(), say(emote=NO, patience=-1)),
    33515: ("The Kor'kron go pounding off toward the noise, shouting, and the gate is behind you and the city in front of "
            "you, and nobody looks twice at a few more dusty figures in the crowd.",
            [("(Into the city.)", "", 0, PEACE, PEACE, "")], narr()),
    33580: ("\"In,\" Durza says, sourly, \"and out of my sight.\" The Kor'kron watch you all the way to the Valley.",
            [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    33590: ("\"Enough! Take them!\" The Kor'kron charge.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 336 The Confiscated Feast
    33601: ("In the Valley of Strength, under the bank's arch, the Warchief's confiscations are piled high: roast boar, "
            "kodo ribs, barrels of grog, heaps of bread - every Winter Veil feast in the city, carried off on the "
            "Warchief's word. A ring of hungry orcs and trolls watches from the shadows. Three feast-wardens with "
            "cleavers walk round and round it. / \"Off,\" says Feast-Warden Grakka. \"Warchief's orders. Nobody eats "
            "it. Nobody even sniffs.\"", feast_hub(), say()),
    33602: ("Grakka's belly rumbles while she's talking. Her wardens keep looking at the boar. They've walked round this "
            "feast for three days on cold rations, and they hate it more than anyone watching does.", feast_hub(),
            narr(sets="wardens_hungry")),
    33603: ("Three cleavers and a lot of food.", feast_hub(), narr(patience=-1)),
    33604: ("Grakka looks at the feast. At the faces in the shadows. At her own wardens. \"Thornfeast,\" she says, "
            "trying the word. Then she takes her cleaver to the nearest boar. \"Oi! You lot! Plates!\" The Valley of "
            "Strength comes out of the shadows at a run.",
            [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")], say(emote=CHEER, story="valley_feast")),
    33605: ("\"I said OFF.\" Grakka raises her cleaver.", feast_hub(), say(emote=ROAR, patience=-1)),
    33606: ("\"Singing?\" Grakka stops walking. \"At the Crossroads? Under the decree?\" Behind her a warden lowers his "
            "club. \"If the Crossroads can sing...\" Grakka looks at the feast for a long moment, and then she starts "
            "carving.", [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")], say(story="valley_feast")),
    33607: ("You get your shoulder under the first table and heave it out into the crowd before anyone can stop you, "
            "and then the second, and then the crowd is doing it for you. The feast-wardens look at each other, and at "
            "the hundred hungry orcs now eating the Warchief's confiscations, and very sensibly join in.",
            [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")], narr(story="valley_feast")),
    33608: ("You start the old carol - the one about the kodo and the snow - and an old troll in the crowd picks it up, "
            "and then an orc grandmother, and then the whole Valley. Grakka stands it for two verses. Then she puts her "
            "cleaver down and carves the boar.", [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")],
            say(story="valley_feast")),
    33609: ("You strike up 'The Kodo Who Ate Winter Veil' - beards on, bells going - and Grakka's face lights up. \"The "
            "REVELERS! Finally! The hold's been asking where you'd got to all night!\" The wardens clear a space for "
            "you on the tables. By the second verse the Valley of Strength is singing along. By the third, somebody "
            "has started carving, and nobody can remember whose idea it was not to.",
            [("(Take a bow.)", "", 0, PEACE, PEACE, "")], say(emote=CHEER, story="valley_feast")),
    33610: ("You pick up a whole roast kodo rib, eat it in one go - bone, gristle and the little paper frill - and hold "
            "the other one out to Grakka. The feast-wardens stare. Grakka stares. Then Grakka, who has been walking "
            "round this food for three days on cold rations, takes the rib and bites into it, and something goes out "
            "of her shoulders. \"Oh, that's GOOD,\" she says, mouth full. \"Oi! You lot! Plates!\"",
            [("(Wipe your tusks.)", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, story="valley_feast")),
    33680: ("Grakka waves her cleaver. \"Just go. And take a roll. Nobody saw.\"", [("(Go.)", "", 0, SOUR, SOUR, "")],
            say()),
    33690: ("\"That's it!\" The feast-wardens come at you over the tables.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 337 The Drag Fence
    33701: ("Down in the Drag, under a sign reading DISCREET GOODS, a goblin in a green elf's hat sits behind a stall "
            "piled with presents. Some are wrapped in Smokywood paper. Some are wrapped in bark and tied with thorn "
            "twine, the way the Razorfen wrap them. / \"Kizzle Quickfinger, discreet goods, no questions.\" She looks "
            "at your tusks and her smile doesn't even flicker. \"Presents? Lovely presents? Very reasonable.\"",
            fence_hub(), say()),
    33702: ("Under the Smokywood tags and the bark there's a black wax seal on every present: the Warchief's own, the "
            "seal of the confiscations. Kizzle's selling the presents the Kor'kron took off the city - and yours, from "
            "the Downs - and the hold hasn't noticed.", fence_hub(), narr(sets="kizzle_seals")),
    33703: ("A stall of presents and a goblin's smile.", fence_hub(), narr(patience=-1)),
    33704: ("Kizzle's smile goes very still. \"The Warchief,\" she says, \"is a busy orc. Very busy. Far too busy to hear "
            "about a little stall in the Drag.\" She pushes the bark-wrapped presents across the counter. \"Yours, I "
            "think? Merry Winter Veil. Please go away.\"", [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")],
            say(story="presents_recovered")),
    33705: ("\"Ahem.\" Kizzle's hand goes under the counter, where something goes click.", fence_hub(),
            say(patience=-1)),
    33706: ("Kizzle reads Pinchcoin's page twice, and her face falls. \"That idiot wrote it DOWN?\" She shoves the "
            "bark-wrapped presents at you. \"Take them. Take them! And never show anyone that page.\"",
            [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")], say(story="presents_recovered")),
    33707: ("Kizzle sweeps the bark-wrapped presents into a sack and hands it over the counter. \"Pleasure doing "
            "business. Merry Winter Veil, from Discreet Goods.\"", [("Merry Winter Veil.", "", 0, PEACE, PEACE, "")],
            say(story="presents_recovered")),
    33708: ("By the time Kizzle has finished explaining why the price has doubled since you walked up, every "
            "bark-wrapped present on her stall is in your sack. You thank her kindly and leave her haggling.",
            [("(Go, quickly.)", "", 0, PEACE, PEACE, "")], narr(story="presents_recovered,lean-1")),
    33709: ("Kizzle goes the colour of old cheese. \"Grubjaw? He knows about Discreet Goods?\" She shoves the "
            "bark-wrapped presents across the counter before you've finished the sentence. \"These are his cut. These "
            "are ALL his cut. Tell him we're square. Tell him I said Merry Winter Veil. Tell him nothing.\"",
            [("(We'll tell him.)", "", 0, PEACE, PEACE, "")], say(story="presents_recovered")),
    33790: ("\"Thieves!\" Kizzle comes over the counter with a popper pistol.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),

    # ------------------------------------------------------------------ 339 The Great-father's Cage
    33901: ("In the Valley of Spirits, in a cage of black iron, a big old man with a white beard sits wrapped in a "
            "plain grey cloak. Frost spreads from the bars across the ground; the braziers round it have long since "
            "frozen out. Two Kor'kron stamp their feet beside it. Great-father Winter - the real one - looks up at you, "
            "and his eyes twinkle. / \"Clear off,\" says Jailer Gorka Icebrow, through chattering teeth. \"Warchief's "
            "prisoner.\"", cage_hub(), say()),
    33902: ("The jailers' braziers are frozen solid. Gorka can't feel his feet - he keeps stamping, and wincing. "
            "Everything within twenty paces of the cage has frosted over, and it isn't the Great-father doing it on "
            "purpose: it's just what happens when you lock up winter.", cage_hub(), narr(sets="jailer_cold")),
    33903: ("A cage, two jailers, a great deal of frost.", cage_hub(), narr(patience=-1)),
    33904: ("Gorka looks at the cage, at his frozen brazier, at his boots. \"...Fine,\" he says. \"FINE.\" He turns the "
            "key. The Great-father unfolds out of the cage, stretches until his back cracks, and hands you a small "
            "silver bell from his pocket. \"I believe,\" he says, \"the Warchief and I have something to talk about. "
            "Ring this when you see him.\"", [("We will.", "", 0, PEACE, PEACE, "")],
            say(story="greatfather_with_us,greatfather_bell")),
    33905: ("\"I said clear off.\" Gorka hefts his flail.", cage_hub(), say(emote=ROAR, patience=-1)),
    33906: ("The lock is cold enough to burn, and you work it anyway, while the cage-warden stamps his feet on the far "
            "side. Click. The Great-father steps out of the cage as quiet as snow falling, and presses a small silver "
            "bell into your hand. \"Ring it,\" he whispers, \"when you see him.\"",
            [("(Go, quietly.)", "", 0, PEACE, PEACE, "")], narr(story="greatfather_with_us,greatfather_bell")),
    33907: ("You shake Metzen's sleigh bells, and the Great-father's head comes up. He laughs - a great booming laugh "
            "that cracks the frost off the bars - and stands, and the cage simply opens, as if it had only been waiting "
            "for a reason. The jailers fall over backwards. \"Metzen!\" says the Great-father. \"Good. Then we're "
            "nearly all here.\" He gives you a small silver bell. \"For the Warchief.\"",
            [("Ho ho ho.", "", 0, PEACE, PEACE, "")], say(emote=LAUGH, story="greatfather_with_us,greatfather_bell")),
    33908: ("BANG. The lock is gone, and most of the cage door with it, and both jailers are sitting in the snow with "
            "their helmets on backwards. Great-father Winter steps out through the smoke, brushes soot off his beard, "
            "and laughs until the frost cracks off the bars. \"Subtle,\" he says. He presses a small silver bell into "
            "your hand. \"Ring it when you see him.\"", [("(Ears ringing, go.)", "", 0, PEACE, PEACE, "")],
            narr(story="greatfather_with_us,greatfather_bell")),
    33980: ("Gorka unlocks the cage with a curse and stomps off to find a fire. The Great-father shakes your hand, and "
            "goes his own way into the city.", [("(Go.)", "", 0, SOUR, SOUR, "")], say(story="greatfather_with_us")),
    33990: ("\"Prison break!\" Gorka swings his flail.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 340 Eitrigg's Watch
    34001: ("In the Valley of Honor, at the top of the stair that looks across to Grommash Hold, an old orc in battered "
            "plate stands at his post with his hands on the hilt of a notched sword. Eitrigg, who has served the "
            "Warchief since before there was a Warchief. He doesn't reach for the sword. / \"Quillboar,\" he says. "
            "\"Come for him, have you.\" He looks back at the hold. \"Perhaps somebody should.\"", eitrigg_hub(),
            say()),
    34002: ("He isn't angry. He's grieving - and not for himself. Every time he looks at the hold his shoulders drop "
            "a little. Whatever is wrong with the Warchief, the old warrior knows what it is, and he'd tell somebody if "
            "they only asked gently.", eitrigg_hub(), narr(sets="eitrigg_grief")),
    34003: ("An old warrior at his post.", eitrigg_hub(), narr(patience=-1)),
    34004: ("Eitrigg is quiet a long time. \"Snowsong,\" he says at last. \"His wolf. White as the first snow. She "
            "carried him out of Alterac when he was a boy with nothing, and she has run at his side ever since.\" He "
            "looks at the hold. \"She died at the first snowfall this year. In his arms. And the next morning he "
            "cancelled Winter Veil, and put on that old man's coat, and he has not taken it off since. He can't bear "
            "the season, little ones. That's all it is.\"", [
                ("(Ask Mangletooth to carve a wolf.)", "", 0, 34007, 34007, "",
                 need("story:mangletooth_freed", once=True)),
                ("Thank you, Eitrigg.", "", 0, PEACE, PEACE, ""),
            ], say(story="thrall_heart_known")),
    34005: ("\"Go away, quillboar.\" Eitrigg turns his back.", eitrigg_hub(), say(emote=NO, patience=-1)),
    34006: ("Eitrigg looks at you, and almost laughs. \"With your tusks.\" He shakes his head. \"His wolf died. "
            "Snowsong. At first snow. That's the whole of it.\" He turns back to his watch. \"Now go and do whatever "
            "you're going to do.\"", [("(Go.)", "", 0, SOUR, SOUR, "")], say(story="thrall_heart_known")),
    34007: ("Mangletooth sits down on Eitrigg's stair with his knife and a block of white pine he has carried all the "
            "way from the Downs, and the old orc watches him work in silence. When it's done it's a wolf: running, "
            "head up, every hair of her ruff picked out, so alive you'd swear she'd turn and look at you. Eitrigg takes "
            "it, turns it in his scarred hands - and gives it back. \"Not from me,\" he says, roughly. \"From you. He "
            "needs it from you.\"", [("We'll give it to him.", "", 0, PEACE, PEACE, "")], say(story="new_wolf")),
    34080: ("\"Enough,\" Eitrigg says. \"Go.\" He doesn't look round.", [("(Go.)", "", 0, SOUR, SOUR, "")], say()),
    34090: ("Eitrigg draws the notched sword. \"So be it.\"", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 341 The Tree in the Hold
    34101: ("In the courtyard below Grommash Hold stands your tree - the Razorfen's own thorn tree from the Downs, "
            "roots and all, its bones and berries stripped off and heaped in a crate. A goblin in a green hat is "
            "wrapping it in red paper, round and round, muttering. A Kor'kron treewarden leans on his axe beside it. / "
            "\"Hold it right there,\" says the goblin, through a mouthful of ribbon. \"This is the Warchief's. For the "
            "Great-father's throne.\"", tree_hub(), say(speaker=2)),
    34102: ("The treewarden's head keeps nodding forward onto his chest. He's been on his feet since dawn, and every "
            "time the goblin goes round the back of the tree with the paper, he dozes off. Every time. For about as "
            "long as it takes to cut a rope.", tree_hub(), narr(sets="warden_dozing")),
    34103: ("A tree, a goblin, a guard.", tree_hub(), narr(patience=-1)),
    34104: ("You wait for the goblin to go round the back, and the treewarden's head to nod, and then you're in and "
            "the ropes are cut and the tree is on your shoulders and out of the courtyard - and the goblin comes round "
            "the front with an armful of paper and wraps nothing at all, very carefully, for some time.",
            [("(Away with the tree.)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved,tree_quiet")),
    34105: ("\"Oi!\" The goblin spits out the ribbon. \"GUARD!\" The treewarden wakes up with a snort.", tree_hub(),
            say(speaker=2, patience=-1)),
    34106: ("\"For the feast? Oh, thank the stars.\" The goblin throws up his hands. \"Take it, take it, I've been "
            "wrapping it for an HOUR.\" The treewarden helps you lift it.", [("(Carry it off.)", "", 0, PEACE, PEACE,
                                                                               "")],
            say(speaker=2, story="tree_saved")),
    34107: ("At the courtyard gate stands a big old man with a white beard and a plain grey cloak, and when he says "
            "\"That's my tree, I think,\" in a voice like the first snow, the treewarden takes off his helmet and the "
            "goblin drops his ribbon. Nobody argues with the Great-father.",
            [("(Take the tree.)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved")),
    34108: ("You grab the trunk and run, and the tree comes with you, roots and paper and all, and the goblin comes "
            "after it shrieking and the treewarden after him - but you're quillboar, and you know how to run with a "
            "thorn tree, and they don't.", [("(Gone!)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved")),
    34109: ("You wave, and four Razormane in red bows and gold ribbon march into the courtyard in step. \"Warchief's "
            "returns department,\" Kreenig announces. \"This one's going back.\" Ribbonknot opens his mouth, closes it, "
            "and signs the docket Kreenig hands him. The treewarden helps them lift. Then the Razormane go back up to "
            "the hold to wait among the presents. \"Surprise,\" Kreenig whispers as he goes, \"is the whole point of a "
            "present.\"", [("(Away with the tree.)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved,tree_quiet")),
    34110: ("\"Revelers!\" Ribbonknot throws his arms in the air. \"Thank the stars - it can't go up in the hold "
            "looking like THIS.\" He helps you heave the tree onto your shoulders and waves you off toward the "
            "'dressing room'. Out in the street, the whole Valley watches a troupe of bearded singers carry a thorn tree "
            "away from Grommash Hold, and assumes it's part of the show.", [("(Sing as you go.)", "", 0, PEACE, PEACE,
                                                                               "")],
            narr(story="tree_saved")),
    34111: ("The sappers' tunnel comes up under the courtyard's drain, and the Thornheart goes down it roots first, "
            "with you pushing and a great deal of language. It's a tight fit. Quillboar are good at tight fits. The "
            "treewarden hears the scraping, looks down the drain, sees nothing but thorns, and decides it's rats.",
            [("(Push.)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved")),
    34112: ("You wave at the sky, and out of the snow-cloud over the city come three wind riders, low and fast. Zuvrak "
            "grins down from the lead. Ropes drop, you loop them round the trunk, and the Thornheart rises out of the "
            "courtyard and away over the walls like a very prickly kite, with Ribbonknot still clinging to the paper.",
            [("(Wave him down, eventually.)", "", 0, PEACE, PEACE, "")], narr(story="tree_saved")),
    34190: ("\"GUARD!\" The treewarden's axe comes up.", [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),

    # ------------------------------------------------------------------ 342 The Warchief of Winter
    34201: ("Grommash Hold. The great fire burns low. Round the walls are heaped every present and every wreath and "
            "every lantern taken from the Horde this winter, and on the throne sits a huge figure in Great-father "
            "Winter's red coat and white beard, with a hammer across his knees that is very much not a toy. / \"THERE "
            "IS NO WINTER VEIL.\" The Warchief of the Horde stands up, and the beard does not hide his eyes. \"Not "
            "this year. Not ever again. You've come a long way, quillboar. You should have stayed home.\"",
            warchief_hub(), say()),
    34202: ("He hasn't slept. Under the beard his face is grey, and his free hand keeps going to his side, where it "
            "would rest on the head of a wolf, if there were a wolf. He isn't angry with you. He's angry with the "
            "season, and you're the only thing in reach.", warchief_hub(), narr(sets="softened")),
    34203: ("A huge orc in a red coat, and a hammer.", warchief_hub(), narr(patience=-1)),
    34204: ("He takes the letters as if he didn't mean to. He reads one, and then another. 'Please make the Warchief "
            "happy again.' The hand holding them is shaking. \"Razor Hill,\" he says, to nobody. \"I used to go "
            "and see them.\"", warchief_hub(), say(sets="softened")),
    34205: ("The little silver bell rings, and somewhere outside, far off across the city, another bell answers it - and "
            "then another, and another, every bell in Orgrimmar, the way they used to ring on Winter Veil night. The "
            "Warchief goes very still. \"He's free, then,\" he says. \"The old man.\"", warchief_hub(),
            say(sets="softened")),
    34206: ("You hold out the carved wolf. Running, head up, white as the first snow. The Warchief stops in the middle "
            "of a word. He takes it in both hands, very carefully, and looks at it, and for a long moment Grommash Hold "
            "is utterly silent. / \"Snowsong,\" he says.", [
                ("It's Winter Veil, Warchief. She'd want you at the feast.", "Persuasion", 16, 34213, 34208, "",
                 need("", adv="softened")),
                ("Attack.", "", 0, FIGHT, FIGHT, ""),
            ], say()),
    34207: ("The Warchief sits down on the step of his throne, the wolf in his hands. After a while he takes off the "
            "white beard, and then the red coat, and he is just Thrall, tired and grieving, in his old armour. \"She "
            "would,\" he says. \"She'd have been first at the table.\" He stands up. \"Bring them in. All of them. "
            "Everybody. Take your tree home, quillboar - and tell your Downs that the Horde owes them a Winter Veil.\" "
            "Outside, the bells are still ringing.", [("Merry Winter Veil, Warchief.", "", 0, PEACE, PEACE, "")],
            say(emote=BOW)),
    34208: ("\"Words.\" The Warchief closes his hand on the wolf. \"You came all this way with WORDS.\" He sets the "
            "carving very gently on the throne, and picks up the Doomhammer.", [("Fight.", "", 0, FIGHT, FIGHT, "")],
            say(emote=ROAR)),
    34209: ("The Warchief looks at you - at all of you, quillboar, in his hold, not one step back - and something goes "
            "out of him. \"Take it,\" he says, and waves at the tree, at the presents, at all of it. \"Take it all. I "
            "don't care.\" He sits back down on the throne in the old man's coat. He doesn't look up as you go.",
            [("(Take the tree home.)", "", 0, SOUR, SOUR, "")], say()),
    34210: ("\"You DARE.\" The Doomhammer comes up, and the fire flares.", warchief_hub(), say(emote=ROAR, patience=-1)),
    34211: ("You tell him. When a Razorfen dies, the family keeps a bone - a knuckle, a tusk-tip - and at Thornfeast it "
            "hangs on the Thornheart among the berries, so the ones who are gone have a place at the feast too. That's "
            "what the bone-and-berry tinsel is. It always has been. The Warchief of the Horde is very quiet for a long "
            "time. \"You hang them on the tree,\" he says at last, \"so they're there.\"", warchief_hub(),
            say(sets="bones_told,softened")),
    34212: ("You start to explain, and lose the thread somewhere between knuckles and berries. The Warchief isn't "
            "listening any more.", warchief_hub(), narr(patience=-1)),
    34213: ("He sits down heavily on the step of his throne, the wolf in both hands, and for the first time he looks at "
            "you as if you were really there. \"She'd want me at the feast,\" he says. \"Yes. She would. First at the "
            "table.\" His thumb moves over the carved ruff. \"And when I sit down at it, quillboar, what do I do with the "
            "empty place beside me?\"", empty_place_hub(), say()),
    34214: ("Great-father Winter steps out of the shadows by the door, where nobody saw him come in, and sits down on "
            "the Warchief's other side; the step creaks. \"You fill it with stories, lad,\" he says. \"Every year. "
            "Loudly. Until the ones who never knew her know her too.\" The Warchief lets out a breath that might have "
            "been a laugh, a long way down.", [("(Let him answer.)", "", 0, 34207, 34207, "")], narr()),
    34290: ("\"ENOUGH!\" The Warchief of Winter brings the Doomhammer down, and the hold shakes.",
            [("Fight.", "", 0, FIGHT, FIGHT, "")], say(emote=ROAR)),
}

OUTCOMES = {
    335: {"fight": "gate_fought,lean-1"},
    336: {"fight": "valley_feast,lean-1"},
    337: {"fight": "presents_recovered"},
    339: {"fight": "greatfather_with_us,lean-1"},
    340: {"fight": "eitrigg_fought,lean-2"},
    341: {"fight": "tree_saved"},
    342: {"peace": "thrall_redeemed,tree_returned", "sour": "thrall_grudging,tree_returned",
          "fight": "thrall_beaten,tree_returned"},
}

# lair actions (format: tools/undercity.py LAIR; "phase" and "before:/after:" stops: tools/endgame.py)
LAIR = {
    342: [
        # the three stages: the coat (above 66%), Thrall (66-33%), the storm (under 33%)
        ("phase", "The Disguise Tears", "The red coat splits down the back and the white beard comes away in the "
         "Warchief's fist. Thrall throws it into the fire, and the hold goes dark and cold.", "2d10", "Cold", "DEX",
         0, 0.0, 4527, 66, ""),
        ("phase", "Winter's Wrath", "Thrall raises the Doomhammer to the roof and calls the storm, and the storm "
         "answers - snow and lightning together, howling round the hold in the shape of wolves.", "2d10", "Lightning",
         "DEX", 0, 0.0, 0, 33, ""),
        # his: each but the last two can be put right on the road
        ("burst", "Exploding Presents", "A heap of confiscated presents catches a spark from the fire, and goes up "
         "in a shower of paper and burning ribbon.", "3d6", "Fire", "DEX", 15, 3.0, 0, 0, "before:1"),
        ("call", "The Honor Guard", "Boots on the stair: a Kor'kron honor guard runs in to stand by his Warchief.", "",
         "Slashing", "DEX", 0, 0.0, 9100089, 2, "cleared:338,story:plan_sappers,story:valley_feast"),
        ("burst", "Feast-Breaker", "A crate of the Warchief's own fireworks - the Venture Co.'s finest - goes off "
         "under the tables.", "3d6", "Fire", "DEX", 15, 4.0, 0, 0, "cleared:327,story:fireworks_spoiled"),
        ("grip", "Winter's Grip", "Frost races out from the Great-father's coat across the floor, and freezes whoever "
         "stands on it to the stone.", "", "Cold", "STR", 15, 4.0, 0, 0, "after:1,story:greatfather_with_us"),
        ("burst", "Fel Fire", "Green fire licks up from a brazier no orc lit - the Burning Blade's gift to the hold.",
         "3d6", "Fire", "DEX", 15, 3.0, 0, 0, "cleared:333,story:blade_scattered"),
        ("burst", "Kor'kron Volley", "Crossbows from the gallery: the hold's Kor'kron shoot at anything small and "
         "bristly.", "2d8", "Piercing", "DEX", 14, 4.0, 0, 0, "story:plan_masque"),
        ("call", "Grief-Wolves", "The storm takes a wolf's shape, white as first snow, and runs at you howling.", "",
         "Cold", "DEX", 0, 0.0, 9100095, 2, "before:2,story:new_wolf"),
        ("burst", "Howl of the Storm", "The storm howls in a wolf's voice, and the cold of it goes straight to the "
         "heart.", "2d8", "Cold", "WIS", 14, 6.0, 0, 0, "before:2,story:new_wolf"),
        ("burst", "Chain Lightning", "Lightning leaps from the Doomhammer from one of you to the next.", "3d8",
         "Lightning", "DEX", 15, 3.0, 0, 0, "before:2"),
        ("burst", "The Doomhammer Falls", "Thrall brings the Doomhammer down on the floor of Grommash Hold, and the "
         "floor breaks.", "4d6", "Thunder", "DEX", 15, 3.0, 0, 0, "before:2"),
        # yours: the friends the road gave you, come to help
        ("aid", "Kreenig's Surprise", "One of the presents heaped round the hold - a big one, with a bow - bursts open, "
         "and Kreenig's Razormane come out of it swinging.", "3d8", "Slashing", "DEX", 0, 0.0, 0, 0, "if:plan_gift"),
        ("aid", "The Last Keg", "Under the hold's floor, the last keg of Kul Tiran powder goes up exactly where the "
         "sappers left it.", "4d6", "Fire", "DEX", 0, 0.0, 0, 0, "if:plan_sappers"),
        ("mend", "The Revelers' Chorus", "Your troupe, still in red coats and beards, strike up the carol from the "
         "doorway, and the hold's own guards forget to stop them.", "2d8", "Bludgeoning", "DEX", 0, 0.0, 0, 0,
         "if:plan_masque"),
        ("mend", "The City at the Door", "Half of Orgrimmar followed you up from the front gate to see what the "
         "quillboar would do. They're in the doorway now, cheering - and not for him.", "2d8", "Bludgeoning", "DEX", 0,
         0.0, 0, 0, "if:plan_bold"),
        ("mend", "The Great-father's Laugh", "Great-father Winter laughs from the doorway - the big laugh, the one that "
         "cracks the frost off windows - and the cold goes out of your bones.", "2d6", "Bludgeoning", "DEX", 0, 0.0, 0,
         0, "if:greatfather_with_us"),
        ("aid", "The Greench Drops In", "Something enormous and white drops through the smoke-hole, lands on whoever is "
         "nearest, and hugs them. The Abominable Greench has come to Winter Veil.", "3d10", "Bludgeoning", "DEX", 0,
         0.0, 0, 0, "if:greench_friend"),
        ("aid", "Metzen", "The hold's doors bang open and Metzen the reindeer comes through them antlers first, bells "
         "going like an alarm.", "2d10", "Piercing", "DEX", 0, 0.0, 0, 0, "if:metzen_freed"),
        ("aid", "Zuvrak's Wind Riders", "Wind riders wheel over the smoke-hole, and Sky-Captain Zuvrak's javelins come "
         "down through it.", "2d8", "Piercing", "DEX", 0, 0.0, 0, 0, "if:wind_riders_free"),
    ],
}

GP = 100     # copper
REWARDS = {
    336: [(21524, 1, 20 * GP, 0)],                      # Red Winter Hat
    337: [(17723, 1, 20 * GP, 0)],                      # Green Holiday Shirt
    339: [(17721, 1, 30 * GP, 0)],                      # Gloves of the Greatfather
    341: [(21525, 1, 30 * GP, 0), (0, 0, 0, 184, "story:tree_quiet")],      # Green Winter Hat; the Unseen
    342: [(17704, 1, 200 * GP, 181),                    # Edge of Winter; Thornfeast Hero
          (0, 0, 0, 182, "story:thrall_redeemed"),       # the Merry
          (0, 0, 0, 183, "story:thrall_beaten")],        # Bane of Winter's Warchief
}


def tells(dialogue, settings):
    retell(dialogue, settings, 335, [
        (0, "Every brazier on the wall is lit; not one lantern."),
        (13, "The old watch is already drifting toward the barracks fires before the new one is down off the wall.",
         "gate_watch"),
    ], fits=[("(Slip through on the change", "gate_watch"), ("(Show Gar'Thok's", None)])
    retell(dialogue, settings, 336, [
        (0, "A mountain of roast meat, and three wardens walking round it."),
        (14, "Grakka's belly rumbles in the middle of a sentence. Her wardens can't stop looking at the boar.",
         "wardens_hungry"),
    ], fits=[("This is a Thornfeast table", "wardens_hungry")], clashes=["(Haul the laden tables"])
    retell(dialogue, settings, 337, [
        (0, "Presents in Smokywood paper; presents in bark and thorn twine."),
        (14, "A black wax seal under every tag: the Warchief's own.", "kizzle_seals"),
    ], fits=[("The Warchief would like to know", "kizzle_seals")])
    retell(dialogue, settings, 339, [
        (0, "Frost spreads from the cage; the jailers stamp their feet."),
        (13, "The braziers have frozen solid. The jailer winces every time his boots hit the ground.", "jailer_cold"),
    ], fits=[("Let him go, and the cold", "jailer_cold")], clashes=["Warchief's orders: the prisoner"])
    retell(dialogue, settings, 340, [
        (0, "An old orc at his post; he doesn't reach for his sword."),
        (14, "Every time he looks at the hold his shoulders drop. He's grieving - and not for himself.",
         "eitrigg_grief"),
    ], fits=[("Why did he cancel it", "eitrigg_grief")], clashes=["Tell us what's wrong with him"])
    retell(dialogue, settings, 341, [
        (0, "The goblin goes round and round the tree with the paper."),
        (13, "Each time the goblin goes round the back, the treewarden's head nods onto his chest.", "warden_dozing"),
    ], fits=[("(Creep in and cut", "warden_dozing")], clashes=["(Grab the tree and run"])
    retell(dialogue, settings, 342, [
        (0, "The Great-father's coat, and the Doomhammer across its knees."),
        (15, "His free hand keeps dropping to his side, where a wolf's head would be.", "softened"),
    ], fits=[("(Give him Mangletooth's carved wolf", None), ("(Tell him what the bones", None)],
        clashes=["Give us back our tree"])
