"""Stormwind's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

170 The Lord Protector        Lady Katrana Prestor on the throne, with the Keep full of her "Blackwings" (talk)
172 Lescovar's Garden          a noble selling the Keep's secrets to the Defias, his assassin in the hedge (talk)
173 The Stonemasons' Picket    the masons who rebuilt Stormwind and were never paid, picketing the architect (talk)
175 Bazil's Canal Crew         a Defias ringleader and his muscle, holding a stretch of canal (talk)
176 The Slaughtered Lamb       two shadow-dealers chalking a summoning circle in the Lamb's back room (talk)
177 SI:7's Offer               an SI:7 operative with a job for a stranger (talk; free way out)
178 The Ironforge Refugees     mountaineers who fled Moira's regency, jumpy and armed (talk; free way out)
180 The Dark Iron Envoy        Moira Thaurissan's envoy, come to make friends with the Lady (talk)
183 The Pig and Whistle        two drunks about to wreck Old Town's tavern over a ring (talk)
Treats in tools/treats_stormwind.py feed in as "found:<flag>" clues: dragon_scale (170), lescovar_letter (172),
wage_ledger (173), stockade_key (175), binding_sigil (176), shaw_cipher (177), sealed_dispatch (180),
bartleby_ring (183); and Ironforge's magni_signet (178).
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    170: {"patience": 3, "snap": 17090},
    172: {"patience": 2, "snap": 17290},
    173: {"patience": 3, "snap": 17390, "meter": "Anger"},
    175: {"patience": 2, "snap": 17590},
    176: {"patience": 2, "snap": 17690},
    177: {"patience": 3, "snap": 17790, "meter": "Doubt"},
    178: {"patience": 3, "snap": 17890, "meter": "Nerves"},
    180: {"patience": 2, "snap": 18090},
    183: {"patience": 3, "snap": 18390, "meter": "Temper"},
}
START = {
    170: (17001, "The throne room is quiet. Whatever sits on the throne now, it has had its word with you."),
    172: (17201, "Lescovar's garden is empty. The hedges have been cut back, hard."),
    173: (17301, "The picket's placards are stacked neatly by the architect's door."),
    175: (17501, "This stretch of canal is quiet. A crate of Defias red bandanas floats by, empty."),
    176: (17601, "The Lamb's back room smells of chalk and smoke. The circle has been scrubbed away."),
    177: (17701, "The SI:7 man is gone. Nobody in Old Town saw him leave. Nobody ever does."),
    178: (17801, "The mountaineers' corner of the Dwarven District is tidy and empty."),
    180: (18001, "The envoy's bench outside the House of Nobles is empty."),
    183: (18301, "The Pig and Whistle is quiet. Somebody has paid for the broken chairs."),
}


# ------------------------------------------------------------------ 170 The Lord Protector
def throne_hub():
    return [
        ("(Watch the Lady while she speaks.)", "Insight", 14, 17002, 17003, "", ONCE),
        ("Bolvar Fordragon is regent by the king's own word. Where is he, my lady? And where is the Royal Guard?",
         "Persuasion", 15, 17004, 17005, "", need("shadow", once=True)),
        ("(Hold up the black scale you found in the Keep.)", "", 0, 17006, 17006, "",
         need("found:dragon_scale", once=True)),
        ("The House of Nobles never confirmed a Lord Protector. By Stormwind's own law, you hold nothing.", "History",
         15, 17007, 17005, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Bow, and take your leave.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 172 Lescovar's Garden
def garden_hub():
    return [
        ("(Look around the garden.)", "Perception", 13, 17202, 17203, "", ONCE),
        ("Your friend in the hedge can come out, my lord. I know what you're selling - and to whom.", "Intimidation",
         14, 17204, 17205, "", need("marzon", once=True)),
        ("(Show him the letter you found, in his own hand, to the Defias.)", "", 0, 17206, 17206, "",
         need("found:lescovar_letter", once=True)),
        ("I'm the Brotherhood's new courier. The old drop is blown - give me the packet.", "Deception", 15, 17207, 17205,
         "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Admire the roses, and go.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 173 The Stonemasons' Picket
def picket_hub():
    return [
        ("What's the picket for?", "", 0, 17302, 17302, "", ONCE),
        ("Give me your ledger. I'll carry it to the architect myself - he pays, or the whole city hears he didn't.",
         "Persuasion", 14, 17303, 17304, "", need("wages", once=True)),
        ("(Show them the guild's wage-ledger you found - every unpaid day, in the city's own hand.)", "", 0, 17305,
         17305, "", need("found:wage_ledger", once=True)),
        ("(Take a mason's hammer and set a stone straighter than any of them.)", "Athletics", 15, 17306, 17304, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 175 Bazil's Canal Crew
def canal_hub():
    return [
        ("(Size up the big one.)", "Insight", 13, 17502, 17503, "", ONCE),
        ("Arm-wrestle your friend. I win, you clear off this canal.", "Athletics", 15, 17504, 17505, "",
         need("hamhock", once=True)),
        ("(Show Bazil the Stockade warden's key you found.)", "", 0, 17506, 17506, "",
         need("found:stockade_key", once=True)),
        ("The Lady's Blackwings are sweeping the canals tonight. I'd be gone by dark.", "Deception", 14, 17507, 17505,
         "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk on along the canal.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 176 The Slaughtered Lamb
def lamb_hub():
    return [
        ("(Study the circle chalked on the floor.)", "Investigation", 13, 17602, 17603, "", ONCE),
        ("Finish that circle and whatever comes through eats you first. Walk away while you still can.",
         "Intimidation", 14, 17604, 17605, "", need("circle", once=True)),
        ("(Lay the binding sigil you found across the circle's open edge.)", "", 0, 17606, 17606, "",
         need("found:binding_sigil", once=True)),
        ("(Name the thing they're calling - and the price it always takes.)", "Arcana", 14, 17607, 17605, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back out of the room.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 177 SI:7's Offer
def si7_hub():
    return [
        ("What does SI:7 want with me?", "", 0, 17702, 17702, "", ONCE),
        ("I'll carry it.", "", 0, 17703, 17703, "", need("offer", once=True)),
        ("(Show him the SI:7 cipher-wheel you found.)", "", 0, 17704, 17704, "", need("found:shaw_cipher", once=True)),
        ("You're testing me. You've had someone on my heels since the gate.", "Insight", 13, 17705, 17706, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Not interested.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 178 The Ironforge Refugees
def refugees_hub():
    return [
        ("What brings mountaineers this far from the mountain?", "", 0, 17802, 17802, "", ONCE),
        ("Stormwind's no safer than Ironforge just now. Lie low; I'll see your names reach the right people.", "", 0,
         17803, 17803, "", need("fled", once=True)),
        ("(Show them the king's signet ring you found in Ironforge.)", "", 0, 17804, 17804, "",
         need("found:magni_signet", once=True)),
        ("(Tell them how things truly stand in Ironforge.)", "Persuasion", 13, 17805, 17806, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 180 The Dark Iron Envoy
def envoy_hub():
    return [
        ("(Watch the envoy and his bodyguard.)", "Insight", 13, 18002, 18003, "", ONCE),
        ("Your regent's throne won't survive a friendship with that woman. Tell Moira what you've seen here.",
         "Persuasion", 15, 18004, 18005, "", need("unwilling", once=True)),
        ("(Hand him the sealed dispatch you found - Moira's own, never delivered.)", "", 0, 18006, 18006, "",
         need("found:sealed_dispatch", once=True)),
        ("Stormwind hangs spies. Envoys too, when nobody's looking.", "Intimidation", 15, 18007, 18005, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his waiting.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 183 The Pig and Whistle
def pig_hub():
    return [
        ("(Ask the tavernkeeper what the trouble is.)", "", 0, 18302, 18302, "", ONCE),
        ("Harry - what's that on the string round your neck?", "Perception", 13, 18303, 18304, "",
         need("ring", once=True)),
        ("(Hand Bartleby the wedding ring you found.)", "", 0, 18305, 18305, "", need("found:bartleby_ring", once=True)),
        ("(Strike up 'The Wedding at Goldshire' until they're both singing.)", "Performance", 13, 18306, 18304, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave before the chairs start flying.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 170 The Lord Protector
    17001: ("The throne room of Stormwind Keep. On the king's throne sits a tall, beautiful woman in black and gold, "
            "very much at her ease; two soldiers in black armour stand below her, and they do not move at all, not "
            "even to breathe. The Royal Guard is nowhere to be seen. / \"Another hero come to look at me,\" says Lady "
            "Katrana Prestor, warmly. \"Do come closer. The Lord Protector always has time for the little people.\"",
            throne_hub(), {"speaker": 1}),
    17002: ("She is perfect: the voice, the smile, the hands folded just so. But the torchlight throws her shadow up "
            "the wall behind the throne, and the shadow is wrong - too long in the neck, and something folded at its "
            "shoulders. Her soldiers' eyes catch the light like a cat's. Whatever holds Stormwind, it is not a woman, "
            "and it has sent away everyone who might have noticed.", throne_hub(), narr(sets="shadow")),
    17003: ("A great lady on a great throne. She smiles at you as if you were a child who has wandered in.",
            throne_hub(), narr(patience=-1)),
    17004: ("\"Bolvar is - resting,\" she says, and for the first time she has to think about her answer. You keep "
            "going: the Guard dismissed, the regent unseen, the Blackwings who never eat or sleep. Somewhere behind "
            "you a door opens - the City Guards on the stair have been listening. The Lady looks at them, and at you, "
            "and the warmth goes out of her face like a blown candle. \"Keep your little city, then,\" she says softly. "
            "\"For now.\" She rises, and her soldiers close about her, and they go out by the king's private stair, "
            "and when the Guard reach the top it is empty.",
            [("(Let her go - this time.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17005: ("\"How tiresome you are.\" Below her, the black soldiers turn their heads toward you, both at once.",
            throne_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    17006: ("You hold it up: a scale as long as your hand, black as a cooled forge, still faintly warm - found where "
            "no lizard ever crawled, in the Keep's own halls. The Lady's smile does not move, but her eyes do; they "
            "go gold, and the pupils narrow to slits, for one heartbeat, before she can stop them. Her soldiers have "
            "seen it. So have you. \"Clever,\" she whispers. \"Clever little thing.\" And she simply leaves - down "
            "the private stair, unhurried, her black soldiers behind her - as if the throne had never interested her "
            "at all.", [("(Keep the scale.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17007: ("You lay it out: no confirmation by the Nobles, no seal from the king, no regent's consent. A Lord "
            "Protector who protects nothing but herself. The Lady laughs - and keeps laughing - and then, quite "
            "suddenly, stops. \"Law,\" she says. \"How very human.\" She stands. \"Then let the Nobles have their "
            "chair. I have other errands.\" She goes, and the Blackwings with her, and nobody sees which way.",
            [("(Watch her go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17090: ("The Lady sighs. \"Enough.\" Something vast moves in her shadow on the wall. \"Kill it.\"",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 172 Lescovar's Garden
    17201: ("A walled garden behind the Keep: roses, a fountain, a stone bench. On the bench, reading - or pretending "
            "to - sits a thin nobleman in very good clothes. He looks up sharply. / \"These are private grounds. Lord "
            "Gregor Lescovar does not receive visitors without an appointment. Run along.\"", garden_hub(),
            {"speaker": 1}),
    17202: ("The roses have been trampled at one end of the bed, and the trampling is recent. In the shadow of the "
            "hedge, quite still, someone is crouching - a man in dark leathers and a red bandana, a knife across his "
            "knees, watching you. Lescovar isn't reading. He's waiting for a meeting, and his guest came early.",
            garden_hub(), narr(sets="marzon")),
    17203: ("Roses. A fountain. A nobleman who very much wants you gone.", garden_hub(), narr(patience=-1)),
    17204: ("Lescovar goes white. The man in the hedge doesn't wait to see how it ends - there's a rustle, and the "
            "hedge is empty. \"I - it was only the Keep's rotas,\" Lescovar stammers, \"nothing important, the Lady "
            "never pays us, the Brotherhood at least -\" He stops, and puts his face in his hands. \"Take it to SI:7, "
            "then. I'm finished either way.\"", [("You are.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17205: ("\"Guards!\" Lescovar is on his feet, and behind him the hedge moves.",
            garden_hub(), {"speaker": 1, "emote": EXCLAIM, "patience": -1}),
    17206: ("He reads the first line and knows his own hand. 'My friends of the Brotherhood - the Keep's watch changes "
            "at the ninth bell -' Lescovar sits down very slowly on the bench. In the hedge something goes away, fast. "
            "\"What do you want?\" he says at last. \"No. Don't tell me. I know what you want.\" He takes out a second "
            "letter, unsealed, and hands it to you. \"Every name. Take it to Shaw.\"",
            [("(Take the names.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17207: ("Lescovar hesitates - and then, with the relief of a man glad to be rid of it, hands you a fat oilcloth "
            "packet. \"Tell VanCleef this is the last,\" he hisses. \"Tell him I'm done.\" You walk out of the garden "
            "with the Keep's secrets under your arm, and by nightfall SI:7 has them, and Lescovar is gone from the "
            "city.", [("(Pocket the packet.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17290: ("A whistle from the hedge, and Marzon the Silent Blade steps out, smiling.",
            [("Come on, then.", "", 0, FIGHT, FIGHT, "")], {"speaker": 2, "emote": ROAR}),

    # ------------------------------------------------------------------ 173 The Stonemasons' Picket
    17301: ("Outside the city architect's office, a picket: three big men in mason's aprons and red bandanas, with "
            "painted boards - WE BUILT YOUR CITY, PAY US - and a heap of loose cobbles at their feet that are not "
            "there for decoration. The leader plants himself in your path. / \"Nobody goes in. Not till the city pays "
            "what it owes.\"", picket_hub(), {"speaker": 1}),
    17302: ("\"We rebuilt Stormwind,\" says the leader. \"After the orcs burned it. Every wall, every arch, every "
            "street. Two years' work. And the nobles voted not to pay us, and the Lady laughed, and the guild's "
            "gone over to Edwin VanCleef and the Brotherhood. We're the last ones still asking nicely.\" He hefts a "
            "cobble. \"Nicely-ish.\"", picket_hub(), narr(sets="wages", speaker=1)),
    17303: ("The leader looks at you for a long time. Then he hands over a battered ledger, every page a name and a "
            "number. \"Two hundred and six masons,\" he says. \"You tell him every one.\" You go in. The architect "
            "reads it, and goes grey, and signs a draft on the treasury with a shaking hand - and outside the "
            "placards go down, one by one.", [("Paid in full.", "", 0, PEACE, PEACE, "")], N),
    17304: ("\"Another one who thinks we're stupid,\" says the leader, and the others pick up cobbles.",
            picket_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    17305: ("It's the guild's own wage-ledger - the city's copy, with the treasury's seal on every page, and in the "
            "margin of the last one, in a clerk's neat hand: 'Payment refused by order of the Lord Protector.' The "
            "leader reads it twice. \"So it was HER,\" he says. \"Not the guild. Not the architect.\" He turns his "
            "picket round, very deliberately, to face the Keep. \"Come on, lads. Wrong door.\"",
            [("(Let them go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17306: ("You take a hammer and a chisel and set a cobble in the broken step, true and tight, and the masons "
            "gather round in spite of themselves. \"Who taught you that?\" the leader demands - and then he laughs, "
            "the first time in two years, by the sound of it. \"All right. All right. We'll talk to him. Nicely.\"",
            [("(Hand back the hammer.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    17390: ("\"That's it. Bricks, lads!\"", [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 175 Bazil's Canal Crew
    17501: ("On the canal walk, a thin man in a red bandana is counting coins out of a strongbox, and beside him "
            "stands the biggest human being you have ever seen, holding the lid. The thin one doesn't look up. / "
            "\"Toll's ten silver for this stretch. Hamhock here collects. Or you can swim - Hamhock likes it when "
            "people swim.\"", canal_hub(), {"speaker": 1}),
    17502: ("Hamhock is enormous, and slow, and very proud of being enormous. He keeps glancing at Bazil to see "
            "whether he's doing it right. He's never lost a fight in his life - you can see it - and he's never once "
            "been asked to fight fair.", canal_hub(), narr(sets="hamhock")),
    17503: ("A small man and a very large one. The large one cracks his knuckles.", canal_hub(), narr(patience=-1)),
    17504: ("Hamhock beams. Nobody ever asks Hamhock to arm-wrestle. You set your elbows on a crate, and it takes "
            "a long, long minute - but his arm goes down, and Hamhock looks at it in wonder. \"Fair's fair, Baz,\" he "
            "rumbles, and picks up the strongbox, and walks off with it, and Bazil has no choice but to follow.",
            [("Good match.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17505: ("\"Wrong answer,\" says Bazil, and Hamhock puts down the lid.",
            canal_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    17506: ("Bazil stops counting. The key is the Stockade warden's own, the big iron one - and Bazil's brother has "
            "been in the Stockade three years. \"Where did you get that?\" he says, and doesn't wait for an answer. "
            "He snatches it, and slams the strongbox shut, and he and Hamhock are gone down the canal steps before "
            "you can say another word.", [("(Let them run.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17507: ("Bazil goes still. He's heard what happens to the people the Blackwings sweep up. \"...Dark, you say.\" "
            "He's already packing the strongbox. \"Hamhock. We're moving house.\"",
            [("Wise.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17590: ("\"Hamhock. Swimming lesson.\"", [("Try it.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": POINT}),

    # ------------------------------------------------------------------ 176 The Slaughtered Lamb
    17601: ("The Slaughtered Lamb's back room. The tables have been pushed to the walls and a circle chalked on the "
            "floorboards, and two robed figures are bent over it with candles, arguing in whispers. They straighten "
            "up fast. / \"Private function,\" says the elder, a red-robed man with ink on his fingers. \"The bar is "
            "upstairs. Go and drink something.\"", lamb_hub(), {"speaker": 1}),
    17602: ("It's a summoning circle - and a big one, far too big for the imps the Lamb's warlocks usually deal in. "
            "It isn't finished: one arc is left open, the way you leave a door open for a guest. The younger one keeps "
            "looking at the gap and swallowing. Somebody paid them to call this, and they're more afraid of it than "
            "you are.", lamb_hub(), narr(sets="circle")),
    17603: ("Chalk and candles. They watch you look, and don't like it.", lamb_hub(), narr(patience=-1)),
    17604: ("The young one breaks first. \"I SAID it was too big -\" he says, and kicks over a candle, and smears the "
            "chalk with his boot. The elder rounds on him - and then looks at the circle, and at you, and lets out a "
            "long breath. \"...Fine. Fine. The client can find someone else.\" They gather their things and go up the "
            "stairs, and the circle is only chalk again.", [("(Scrub out the rest.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    17605: ("\"Then you can be the first thing it eats,\" says the elder, and his candle-flame turns black.",
            lamb_hub(), {"speaker": 1, "emote": POINT, "patience": -1}),
    17606: ("You lay the iron sigil across the open arc. The chalk smokes. The candles gutter, every one, and from "
            "somewhere much further away than the cellar something roars, thwarted, and is gone. The two warlocks "
            "stare at the sigil, then at each other. \"That,\" says the younger one faintly, \"is a Kirin Tor seal.\" "
            "They leave - quickly - and they don't come back.", [("(Take back the sigil.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    17607: ("You name it - its true name, and the price its kind always take: the summoner, first. The elder's face "
            "changes. He didn't know. Whoever hired them didn't tell them. \"...We're leaving,\" he says, and they do, "
            "and he stops at the door to say, quietly, \"The client wore black and gold.\"",
            [("I thought so.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17690: ("The elder spits a word, and the chalk circle flares violet.",
            [("Not today.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 177 SI:7's Offer
    17701: ("In an alley off Old Town a lean man in grey leathers is leaning on the wall as if he'd always been there. "
            "He has a knife in each boot and doesn't bother to hide either. / \"You're the new one. Don't look so "
            "surprised - the whole city knows you came through the gate. SI:7 has a job for someone nobody knows.\"",
            si7_hub(), {"speaker": 1}),
    17702: ("\"The Lady,\" says Renzik, very quietly, \"is not a lady. We know it. We can't prove it - not to the "
            "Archbishop, not to the Nobles. Every agent we send near the Keep doesn't come back. But a stranger, "
            "running an errand to the Cathedral with a sealed letter, who'd notice? You'd be doing your city a "
            "service. You'd also be doing it for free.\" He grins.", si7_hub(), narr(sets="offer", speaker=1)),
    17703: ("\"Good.\" A sealed letter goes from his sleeve to your hand. \"Archbishop Benedictus. Nobody else. If "
            "anyone in black and gold asks, you're delivering a sermon.\" He's gone before you look up.",
            [("(Pocket the letter.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17704: ("He sees the brass cipher-wheel and stops grinning. \"That's Shaw's. That's from the dead drop under the "
            "canal bridge - nobody knows that drop.\" He looks at you with new respect, and something like alarm. "
            "\"All right. You're in. Bring that to the Cathedral with this,\" - a letter - \"and then forget my face.\"",
            [("What face?", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17705: ("He laughs, delighted. \"Three streets back, the beggar with the good boots. Not bad.\" He pushes off "
            "the wall. \"You'll do. When the time comes, SI:7 will remember you.\" And he's gone, and so is the "
            "beggar with the good boots.", [("I'll hold you to it.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    17706: ("\"Testing you? Friend, if I were testing you, you'd have failed already.\"",
            si7_hub(), {"speaker": 1, "emote": LAUGH, "patience": -1}),
    17790: ("\"Pity. Can't have you remembering my face, then.\" Both knives come out of his boots.",
            [("Come on.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 178 The Ironforge Refugees
    17801: ("In a corner of the Dwarven District three dwarf mountaineers have made a camp of crates and bedrolls, "
            "and they have their rifles across their knees. All three come up at once when they see you. / \"That's "
            "close enough. Who sent you? The regent? The Lady? We're not going back, and we're not going quietly.\"",
            refugees_hub(), {"speaker": 1}),
    17802: ("\"Ironforge,\" says the eldest, as if the word tastes of ash. \"The king's a statue and Moira Thaurissan "
            "sits on his throne, and when the Anvilrage came for the old Mountaineer companies, we ran. Thought "
            "Stormwind would take us in. Then we got here and found the same rot on the throne, just with nicer "
            "manners.\" He looks at his rifle. \"So we sit. And we wait. And we jump at shadows.\"", refugees_hub(),
            narr(sets="fled", speaker=1)),
    17803: ("The rifles come down. \"...Aye,\" says the eldest. \"Aye, that's all we're asking.\" They give you their "
            "names, and their companies, and the name of a captain in Thelsamar who'll vouch for them, and for the "
            "first time since you walked up, they sit back down.", [("I'll see to it.", "", 0, PEACE, PEACE, "")], N),
    17804: ("They know it on sight - every dwarf in Khaz Modan would. The Bronzebeard signet, warm from your pocket. "
            "The eldest takes it in both hands and holds it to his brow. \"You've been in the city,\" he says. \"You "
            "stood in the throne room. Then there's hope.\" He gives it back, carefully. \"When you go back, tell "
            "them the Third Company is waiting for the word.\"", [("I'll tell them.", "", 0, PEACE, PEACE, "")], N),
    17805: ("You tell them: the factions, the loyalists, the regent who is less sure of her throne than she looks. "
            "They listen like men drinking water. \"Then it's not over,\" the youngest says. The eldest nods slowly. "
            "\"Not over. Right.\" They put the rifles away.", [("Not over.", "", 0, PEACE, PEACE, "")], N),
    17806: ("\"You don't know anything,\" the eldest snaps. \"You're guessing.\"",
            refugees_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    17890: ("\"She sent you. I KNEW she'd send someone.\" The rifles come up.",
            [("Wait -", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 180 The Dark Iron Envoy
    18001: ("On a bench outside the House of Nobles sits a Dark Iron dwarf in court finery, a rolled treaty in his "
            "lap, and behind him stands a bodyguard built like a furnace door. The envoy looks up with a diplomat's "
            "smile. / \"A citizen! How charming. I am here on behalf of Her Majesty the Regent of Ironforge, to "
            "present our friendship to the Lord Protector. One regent to another. You'll excuse me - I'm expected.\"",
            envoy_hub(), {"speaker": 1}),
    18002: ("He's been expected for three days, by the look of the crumbs on the bench. He keeps glancing up at the "
            "Keep, and every time he does, he grips the treaty a little tighter. He's seen the Blackwings. He's "
            "smelled the throne room. The envoy is terrified of the friend he's been sent to make - and he daren't go "
            "home without the treaty signed.", envoy_hub(), narr(sets="unwilling")),
    18003: ("A dwarf and his treaty. The bodyguard's knuckles crack like kindling.", envoy_hub(), narr(patience=-1)),
    18004: ("The smile slips. \"She - the Regent - wanted allies,\" he says, very low. \"Anyone. Ironforge is hers "
            "by a thread.\" He looks at the Keep again. \"But that... that isn't an ally. That's a mouth.\" He rolls "
            "up the treaty and puts it away. \"I will tell her. Every word. Bruegal - we're going home.\"",
            [("Safe journey.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    18005: ("\"I think we're done talking,\" says the envoy, and the bodyguard steps forward.",
            envoy_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    18006: ("He knows the seal - Moira's own, the black anvil and the crown - and breaks it with shaking hands. It's "
            "the dispatch that should have reached him a week ago: 'Make no treaty. The woman in Stormwind is not what "
            "she seems. Come home.' The envoy reads it three times, and then laughs, a high, cracked laugh of pure "
            "relief. \"Bruegal! Pack the bags!\"", [("(Wave them off.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    18007: ("The envoy looks at you, and at the empty square, and at the Keep. He has no protection here at all, "
            "and he knows it. \"...A diplomat knows when he is not welcome,\" he says stiffly, and goes, and his "
            "bodyguard goes with him, glaring.", [("Goodbye.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    18090: ("\"Bruegal. Remove this person.\"", [("Try it.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": POINT}),

    # ------------------------------------------------------------------ 183 The Pig and Whistle
    18301: ("The Pig and Whistle in Old Town, and a fight about to happen: a huge, very drunk man and a grizzled "
            "old soldier nose to nose in the middle of the floor, and everyone else edging toward the walls. / "
            "\"THIEF!\" roars the drunk. \"He took my ring! My WEDDING ring!\" The old soldier squares up. \"Say that "
            "again, Bartleby. Go on.\"", pig_hub(), {"speaker": 1, "emote": EXCLAIM}),
    18302: ("The tavernkeeper wrings a cloth. \"Bartleby lost his wedding ring - again - and Harry's wearing a ring "
            "on a string, and Bartleby's decided it's his. It isn't. Harry's had that since the Second War. Nobody "
            "can get Bartleby to listen, and Harry won't show him, on principle.\"", pig_hub(), narr(sets="ring")),
    18303: ("You point at the string round Harry's neck. Harry glares - and then, grudgingly, pulls it out: a soldier's "
            "ring, a regiment's crest, nothing like a wedding band. Bartleby stares at it. \"...Oh,\" he says. His "
            "great shoulders sag. \"Oh. Sorry, Harry.\" Harry buys him a drink. The room breathes out.",
            [("(Leave them to it.)", "", 0, PEACE, PEACE, "")], {"speaker": 2}),
    18304: ("\"Stay out of it!\" they both shout at once.", pig_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    18305: ("Bartleby sees the ring in your palm and goes perfectly still. Then he picks it up as if it might break, "
            "and puts it on, and bursts into tears, and hugs Harry, who puts up with it. \"Drinks are on Bartleby,\" "
            "the tavernkeeper announces, to cheers, and Bartleby is too happy to argue.",
            [("(Accept a drink.)", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    18306: ("By the second verse Bartleby is singing along. By the third, so is Harry, despite himself. By the end "
            "the whole tavern is roaring the chorus and nobody remembers what the fight was about.",
            [("(Bow.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    18390: ("Bartleby swings. Harry ducks. You're in the way.", [("Of course.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 18301, wager('(Slap the silver on a table.) Bartleby! Dice with me. Win, and I buy you a new ring. Lose, and you sit down.', "dice", 1500, 18371, 18372))
DIALOGUE.update({
    18371: ('Bartleby squints at the dice, roars with laughter and slaps Harry on the back. "Can\'t argue with DICE!" Harry sighs, rubs his neck, and buys him an ale.', [
        ("(Buy the old soldier one too.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),
    18372: ('Bartleby wins, and it only makes him angrier. "Even the DICE are thieves in here!" He turns back to Harry with his fists up.', [
        pay('(Buy the whole house a round to calm it.)', 1500, SOUR),
        wager('Double or nothing, Bartleby!', "dice", 2500, 18371, 18373, ONCE),
        ('(Get between them.)', "", 0, FIGHT, FIGHT, ""),
        ('(Slip out.)', "", 0, END, END, ""),
    ], {"emote": SHOUT}),
    18373: ('"THIEVES! ALL OF YOU!" A chair goes over. The room is a held breath.', [
        pay('(Buy the whole house a round.)', 1500, SOUR),
        ('(Get between them.)', "", 0, FIGHT, FIGHT, ""),
        ('(Slip out.)', "", 0, END, END, ""),
    ], {"emote": SHOUT}),
})


# ---- the story: the Crown of Ironforge (tools/story.py, thread "crown")
from dialogue_defs import story_on  # noqa: E402
story_on(DIALOGUE, 17804, "refugees_hope")
story_on(DIALOGUE, 17805, "refugees_hope")
story_on(DIALOGUE, 18004, "envoy_recalled,rep:darkiron+1")
story_on(DIALOGUE, 18006, "envoy_recalled,rep:darkiron+1")
story_on(DIALOGUE, 18007, "envoy_fled")
DIALOGUE.update({
    17807: ("The camp of crates is half packed. The eldest of the mountaineers is rolling his bedroll, and for the first "
            "time he looks pleased to see you. / \"Word came down from Thelsamar - a council! Bronzebeard, Wildhammer and "
            "Thaurissan at one table.\" He shakes his head. \"Never thought I'd see the day. We're going home.\"", [
        ("Safe road.", "", 0, PEACE, PEACE, ""),
    ], {"story": "refugees_home,rep:ironforge+1", "emote": CHEER}),
    17808: ("The mountaineers are sitting very still among their crates. The youngest has a broadsheet in his hands. / "
            "\"The regent's dead,\" says the eldest. \"There's no one sitting on the Seat that sent us running.\" He "
            "gets to his feet. \"Whatever comes next, it's ours to face. We're going home.\"", [
        ("Go well.", "", 0, PEACE, PEACE, ""),
    ], {"story": "refugees_home"}),
})


# ---- the story: the Lady of Stormwind (tools/story.py, thread "lady")
from dialogue_defs import add_to_hub as _hub, need as _need2, story_on as _story  # noqa: E402
_story(DIALOGUE, 17004, "lady_fled,lady_gone,rep:stormwind+2")
_story(DIALOGUE, 17006, "lady_fled,lady_gone,lady_seen,rep:stormwind+1")
_story(DIALOGUE, 17007, "lady_fled,lady_gone,rep:stormwind+1")
_story(DIALOGUE, 17703, "si7_letter")
_story(DIALOGUE, 17704, "si7_trusted")
_story(DIALOGUE, 17204, "lescovar_names,rep:stormwind+1")
_story(DIALOGUE, 17206, "lescovar_names,rep:stormwind+1")
_story(DIALOGUE, 17207, "keep_secrets")
_story(DIALOGUE, 17506, "bazil_brother_freed,rep:syndicate+1,rep:stormwind-1")
DIALOGUE.update({
    17008: ("The throne room of Stormwind Keep. The woman on the throne watches you cross the whole length of the floor "
            "before she speaks, and she does not smile. / \"You killed one of mine in Lethlor Ravine,\" says the Lady "
            "Prestor. \"A mother, at her nest. I have been so looking forward to meeting you.\"", list(DIALOGUE[17001][1]),
            {"emote": POINT}),
    17009: ("The throne room of Stormwind Keep. The woman on the throne tilts her head as you come in, as if you were "
            "a puzzle. / \"A little thing gave a drake in Lethlor her egg back,\" says the Lady Prestor. \"Word travels, "
            "among my kind. I wondered what you would look like.\" Her black soldiers, for once, do not move.",
            list(DIALOGUE[17001][1])),
    17010: ("You raise a hand, and the doors behind you open: the Archbishop's priests, a dozen of them, and the light "
            "they carry pours across the floor and up the wall behind the throne. The shadow it throws there is not a "
            "woman's. Every guard on the stair sees the long neck, the folded wings. / The Lady's face twists, once - and "
            "then there is a sound like a forge bursting, and black wings fill the throne room, and the great window is "
            "a hole full of wind. Below, the whole city is screaming.", [
        ("(Let the light have the room.)", "", 0, PEACE, PEACE, ""),
    ], {"story": "lady_unmasked,lady_gone,rep:stormwind+3", "speaker": 0}),
    17707: ("Renzik turns the packet of rotas over in his hands and laughs out loud. \"Lescovar's sale to VanCleef. Every "
            "watch change at the Keep for a month.\" He tucks it away. \"You don't wait to be asked, do you? SI:7 likes "
            "that.\"", [
        ("Glad to help.", "", 0, PEACE, PEACE, ""),
    ], {"story": "si7_trusted,rep:stormwind+1", "emote": LAUGH}),
})
_hub(DIALOGUE, 17001, ("(Signal the Archbishop's men at the door.) Your shadow is showing, my lady.", "", 0, 17010, 17010,
                       "", _need2("story:si7_letter,found:dragon_scale")))
_hub(DIALOGUE, 17701, ("I have the Keep's watch rotas - the ones Lescovar sold to VanCleef.", "", 0, 17707, 17707, "",
                       _need2("story:keep_secrets", once=True)))


# ---- the story: the Twilight's Hammer (tools/story.py, thread "twilight")
from dialogue_defs import story_on as _story9  # noqa: E402
_story9(DIALOGUE, 17604, "circle_broken")
_story9(DIALOGUE, 17606, "circle_broken,rep:stormwind+1")
_story9(DIALOGUE, 17607, "circle_broken,lamb_client")


# ---- the story: the Stonemasons' Due (tools/story.py, thread "masons")
from dialogue_defs import CHEER as _CH22, PEACE as _P22, need as _need22, story_on as _story22  # noqa: E402
_story22(DIALOGUE, 17303, "masons_paid,rep:stormwind+1,lean+1")
_story22(DIALOGUE, 17305, "masons_proof,rep:syndicate-1")
_story22(DIALOGUE, 17306, "masons_respect")
DIALOGUE.update({
    17308: ("Outside the city architect's office, the masons' picket is still there - but the boards are leaning "
            "against the wall, and the three big men in red bandanas are arguing with each other instead of the door. "
            "/ \"They say Bolvar's on the throne again,\" the leader tells you. \"Reading petitions. Seeing people.\" He "
            "turns a cobble over in his hand. \"Two years we've asked nicely. You think he'd listen?\"",
            list(DIALOGUE[17301][1]), {"speaker": 1}),
    17309: ("You walk the ledger up to the Keep yourself, the three masons behind you in their aprons. The Highlord reads "
            "it in front of the whole court - every name, every unpaid day - and when he reaches the margin his face "
            "goes hard. He signs the draft on the treasury with his own hand, and then, unasked, he stands up and shakes "
            "the mason's hand. / Outside, the placards go down one by one.", [
        ("Paid in full.", "", 0, _P22, _P22, ""),
    ], {"speaker": 0, "emote": _CH22, "story": "masons_paid,rep:stormwind+2,rep:syndicate-1,lean+1"}),
})
_opts = list(DIALOGUE[17308][1])
_opts.insert(len(_opts) - 2, ("He'll listen. Bring your ledger - we're going to the Keep, not the architect.", "", 0,
                              17309, 17309, "", _need22("story:lady_gone,!story:masons_paid", once=True)))
DIALOGUE[17308] = (DIALOGUE[17308][0], _opts) + tuple(DIALOGUE[17308][2:])


# ======================================================================================================================
# Crime and justice.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 17401 not in DIALOGUE
SETTINGS.update({174: {"patience": 3, "snap": 17490, "meter": "Before the Guards Come"}})
START.update({174: (17401, "The cell block is quiet again; every door is locked.")})


def cell_hub():
    return [
        ("Who's the boy?", "", 0, 17402, 17402, "", ONCE),
        ("(Watch Targorr when the boy's crime comes up.)", "Insight", 13, 17403, 17404, "", ONCE),
        ("Back in your cells. All of you.", "Intimidation", 15, 17405, 17404, "", ONCE),
        ("(Read the charge sheet pinned to the boy's cell door.)", "Investigation", 12, 17406, 17404, "", ONCE),
        ("You killed the Ashford woman, Targorr. Confess it, and he lives.", "Persuasion", 13, 17407, 17404, "",
         need("targorr_did", once=True)),
        ("Confess in writing and I'll look the other way while you walk.", "", 0, 17408, 17408, "",
         need("targorr_did", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Back away.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    17401: ("Cell doors hang open. A huge scarred man with a guard's keys in his fist - Targorr the Dread, who hangs at "
            "dawn - and two loose prisoners behind him: a hard-faced Defias, and a thin boy who looks as if he'd rather "
            "be back in his cell. Targorr grins at you. \"Turn around, and you never saw us. That's the best offer you'll "
            "get tonight.\"", cell_hub(), {"emote": RUDE}),
    17402: ('"Pell? Pell hangs tomorrow too. Killed a woman in Ashford, the magistrate said. Slit her throat for a purse." '
            'Targorr laughs. The boy says, very quietly, "I never. I found her. I was getting help."', cell_hub(),
            {"speaker": 3, "sets": "pell"}),
    17403: ("When the boy says 'I found her', Targorr's grin goes still for half a heartbeat - and his hand drifts to his "
            "belt, where a long knife used to hang before they took it. He knows exactly what happened in Ashford. He was "
            "there.", cell_hub(), {"speaker": 0, "sets": "targorr_did"}),
    17404: ('"Clock\'s running," Targorr says. Somewhere above, a door bangs.', cell_hub(), {"patience": -1}),
    17405: ("Targorr measures you. Then, with a great show of boredom, he tosses the keys at your feet. \"Another night, "
            "then.\" They go back into their cells, and you turn the keys on all three - and you notice the boy goes "
            "into his like a man going to his grave.", [("(Lock them in.)", "", 0, PEACE, PEACE, "")],
            {"emote": NO, "leaves": "0"}),
    17406: ("'Pell Ashby, 16. Murder of Ilsa Vane, Ashford, the 3rd. Witness: one T. Gorr, saw the accused flee the house.' "
            "T. Gorr. Targorr gave the evidence that's hanging the boy.", cell_hub(), {"speaker": 0, "sets": "targorr_did"}),
    17407: ("You lay it out: the witness who was the killer, the knife, the purse. Targorr's grin goes away entirely. "
            "\"...And if I say it, they hang me twice?\" He looks at the boy, and something old and almost human crosses "
            "his face. \"I hang at dawn anyway. Fine. Fetch a priest and a quill.\" Pell sits down in the corridor and "
            "cries. The guards, when they come, find Targorr dictating.", [("(Justice, of a kind.)", "", 0, PEACE, PEACE, "")],
            {"leaves": "0"}),
    17408: ("Targorr writes it out in a big careful hand on the back of the charge sheet - Ashford, the woman, the purse - "
            "and signs it. Then he walks out of the Stockade with the Defias at his heels. The boy holds the confession "
            "like it's made of glass. Somewhere out there tonight, a murderer is free, and a boy will live.",
            [("(Was that right?)", "", 0, SOUR, SOUR, "")], {"leaves": "0"}),
    17490: ('Boots on the stairs. "Guards!" Targorr roars, and swings the key ring like a mace. "Through them, lads!"',
            [("(Fight.)", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
})
story_on(DIALOGUE, 17407, "lean+1,rep:stormwind+1")             # the true confession
story_on(DIALOGUE, 17408, "lean+1,rep:stormwind-1")             # the boy saved, the killer loose
