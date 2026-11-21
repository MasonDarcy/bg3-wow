"""Orgrimmar's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

238 The Overlord's Hall       a vain old overlord stuck in the Valley of Strength (talk)
239 The Orphanage             the matron standing in the orphanage door (talk; free way out)
240 The Reagent Seller        the Cleft of Shadow's reagent seller, who is more than that (talk)
243 The Darkspear Chieftain   Vol'jin, among his people in the Valley of Spirits (talk)
246 The Old Warrior           Eitrigg, the Warchief's old friend, who commands his guard (talk)
248 Hellscream's Challenge    Garrosh, spoiling for a war (talk)
249 The Far Seer              the Elder Far Seer, whose spirits answer the Warchief (talk; free way out)
Treats in tools/treats_orgrimmar.py feed in as "found:<flag>" clues: runthak_medal (238), orphan_doll (239),
burning_blade_sigil (240), darkspear_mask (243), fordring_letter (246), hellscream_pendant (248), spirit_totem (249).
Clearing 240, 246 or 249, either way, takes a piece of the Warchief's lair away (orgrimmar.LAIR).
"""
from dialogue_defs import (END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, ROAR, RUDE, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    238: {"patience": 3, "snap": 23890, "meter": "Temper"},
    239: {"patience": 3, "snap": 23990, "meter": "Trust"},
    240: {"patience": 2, "snap": 24090, "meter": "Suspicion"},
    243: {"patience": 2, "snap": 24390, "meter": "Patience"},
    246: {"patience": 3, "snap": 24690, "meter": "Patience"},
    248: {"patience": 2, "snap": 24890, "meter": "Temper"},
    249: {"patience": 3, "snap": 24990, "meter": "Patience"},
}
START = {
    238: (23801, "The overlord's hall is empty. His banners have been taken down."),
    239: (23901, "The orphanage door is shut. Behind it, children are singing."),
    240: (24001, "The reagent stall in the Cleft is bare. Somebody has scrubbed a burnt sigil off the wall."),
    243: (24301, "Vol'jin's place in the Valley of Spirits is empty. A voodoo charm swings from a post."),
    246: (24601, "The old warrior's training dummy stands alone, notched by a thousand blows."),
    248: (24801, "Hellscream's corner of the valley is empty. The ground is scarred where he paced."),
    249: (24901, "The Far Seer has gone. The wind still smells of rain where he stood."),
}


def runthak_hub():
    return [
        ("(Size him up.)", "Insight", 15, 23802, 23803, "", ONCE),
        ("Your Warchief's guard stands in the hold and you're stuck minding a gate. Go and claim your place - or let "
         "Hellscream have it.", "Persuasion", 16, 23804, 23805, "", need("vain", once=True)),
        ("(Hand him the old campaign medal you found, with his name on it.)", "", 0, 23806, 23806, "",
         need("found:runthak_medal", once=True)),
        ("Overlord! Grunts brawling at the Valley of Honor - they're asking for you by name!", "Deception", 15, 23807,
         23805, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave his hall.", "", 0, END, END, ""),
    ]


def orphan_hub():
    return [
        ("Why are you standing in the door like that?", "", 0, 23902, 23902, "", ONCE),
        ("We're not here for the children. Close the door - we'll go the long way round.", "", 0, 23903, 23903, "",
         need("orphans", once=True)),
        ("(Hold out the little rag doll you found.)", "", 0, 23904, 23904, "", need("found:orphan_doll", once=True)),
        ("(Crouch down to the children peeking round her legs and promise them nobody's getting hurt today.)",
         "Persuasion", 14, 23905, 23906, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]


def neeru_hub():
    return [
        ("(Look over the reagents on his stall.)", "Investigation", 15, 24002, 24003, "", ONCE),
        ("Felblood, soul-ash and demon salt. You're the Burning Blade's man, and the Warchief burns cultists.",
         "Intimidation", 16, 24004, 24005, "", need("fel", once=True)),
        ("(Lay the Burning Blade sigil you found on his counter.)", "", 0, 24006, 24006, "",
         need("found:burning_blade_sigil", once=True)),
        ("The Blade sent me. The ritual's blown - the Kor'kron know. Get out while you can.", "Deception", 16, 24007,
         24005, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Buy nothing, and go.", "", 0, END, END, ""),
    ]


def voljin_hub():
    return [
        ("(Read his face while he talks.)", "Insight", 15, 24302, 24303, "", ONCE),
        ("Hellscream wants this war, not you. Your people need this city at peace more than anyone in it.",
         "Persuasion", 16, 24304, 24305, "", need("honour", once=True)),
        ("(Give him the Darkspear mask you found.)", "", 0, 24306, 24306, "", need("found:darkspear_mask", once=True)),
        ("(Meet his voodoo stare, and don't blink first.)", "Intimidation", 16, 24307, 24305, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the Darkspear to their valley.", "", 0, END, END, ""),
    ]


def eitrigg_hub():
    return [
        ("(Watch him at the training dummy.)", "Perception", 15, 24602, 24603, "", ONCE),
        ("A human paladin once saved your life, old warrior - Tirion Fordring. Is this how you repay him?",
         "Persuasion", 16, 24604, 24605, "", need("tirion", once=True)),
        ("(Hand him the letter you found, signed by Tirion Fordring.)", "", 0, 24606, 24606, "",
         need("found:fordring_letter", once=True)),
        ("(Pick up a training blade and spar with him.)", "Athletics", 16, 24607, 24605, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his practice.", "", 0, END, END, ""),
    ]


def garrosh_hub():
    return [
        ("(Size him up.)", "Insight", 15, 24802, 24803, "", ONCE),
        ("You want a real enemy, Hellscream? The Burning Blade is in your city's gut, and you're shouting at strangers.",
         "Intimidation", 17, 24804, 24805, "", need("pride", once=True)),
        ("(Show him the pendant you found - his father's.)", "", 0, 24806, 24806, "",
         need("found:hellscream_pendant", once=True)),
        ("The Warchief has sent for you. Now. He sounded angry.", "Deception", 16, 24807, 24805, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk away from him.", "", 0, END, END, ""),
    ]


def farseer_hub():
    return [
        ("What do the spirits tell you, Far Seer?", "", 0, 24902, 24902, "", ONCE),
        ("Then ask them to keep out of what comes next. Let it be between us and the Warchief.", "", 0, 24903, 24903,
         "", need("uneasy", once=True)),
        ("(Give him the spirit totem you found.)", "", 0, 24904, 24904, "", need("found:spirit_totem", once=True)),
        ("You don't believe the Warchief should be fighting us at all.", "Insight", 15, 24905, 24906, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to the wind.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 238 The Overlord's Hall
    23801: ("A hall off the Valley of Strength, hung with old banners and older trophies. A grizzled orc in battered "
            "plate stands under them, arms folded, scowling. / \"Alliance! In my valley!\" He doesn't sound angry, "
            "exactly. He sounds pleased. \"Overlord Runthak. I've waited twenty years for someone worth fighting to "
            "walk through that gate. Speak, before I decide you're it.\"", runthak_hub(), {"speaker": 1}),
    23802: ("The banners are from the Second War. The trophies are old. Everyone who fought beside him has gone on "
            "to Grommash Hold or the Valley of Honor, and he's been left here minding the gate. He keeps glancing "
            "toward the hold when he thinks you're not looking. He wants to matter again - very badly.", runthak_hub(),
            narr(sets="vain")),
    23803: ("An old orc in old armour, very eager for a fight.", runthak_hub(), narr(patience=-1)),
    23804: ("Runthak's face goes through anger, doubt and wounded pride in about a heartbeat. \"Hellscream,\" he "
            "growls. \"That pup.\" He straps on his sword. \"You're right. A real overlord stands at the Warchief's "
            "side, not at a gate.\" He storms out toward the Valley of Honor to have it out with Garrosh, and forgets "
            "all about you.", [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23805: ("\"Enough talk!\" Runthak draws his greatsword with a roar.", runthak_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    23806: ("He takes the medal - old iron, a Horde crest, his name stamped on the back - and turns it over and over. "
            "\"Hillsbrad,\" he says. \"I lost this at Hillsbrad. Twenty years.\" He pins it to his chest with shaking "
            "fingers. \"Anyone who'd bring this back to an old orc isn't here to murder babies in their beds.\" He waves "
            "you on, gruff. \"Go on. I didn't see you.\"", [("(Go on.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23807: ("\"By name?\" His chest swells. \"Of course by name.\" He's out of the hall at a run before you've finished "
            "lying, roaring for his guards, off to the Valley of Honor to break up a brawl that isn't happening.",
            [("(Wave him off.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23890: ("\"FIGHT ME!\" Runthak charges, delighted.", [("Here he comes.", "", 0, FIGHT, FIGHT, "")],
            {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 239 The Orphanage
    23901: ("The orphanage, a low building in the Valley of Honor. A broad orc woman fills the doorway, a rolling pin "
            "in one fist. Behind her legs, small green and grey faces peer out at you. / \"No,\" she says. \"Whatever "
            "you're here for, no. Orphan Matron Battlewail. These children have lost enough to soldiers already.\"",
            orphan_hub(), {"speaker": 1}),
    23902: ("\"Because every one of these little ones lost their parents to a war. Orc, troll, Forsaken - doesn't "
            "matter. And now there's Alliance in the city and the grunts are shouting about another one.\" She grips "
            "the rolling pin. \"You'll not get past this door without going through me, and I promise you I'm "
            "harder to go through than I look.\"", orphan_hub(), {"speaker": 1, "sets": "orphans"}),
    23903: ("She studies you for a long moment. Then she nods, once, and steps back inside, and you hear the bar drop "
            "across the door. Through the shutters, faintly, she starts the children singing - something loud, to "
            "cover whatever happens outside.", [("(Go the long way round.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    23904: ("A small orc girl darts out from behind the matron and snatches the doll from your hand - a rag doll with "
            "button eyes and a tiny wooden axe. \"Grommy!\" She hugs it fiercely. The matron looks at you, and something "
            "in her face softens. \"She's cried for that doll for a month,\" she says. \"Go on, then. And thank you.\" "
            "She shoos the children in and shuts the door.", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23905: ("You crouch down and talk to the children - about nothing, mostly: what their names are, which of them is "
            "fastest, whether the matron's porridge is as bad as it smells. Somewhere in it they start to giggle. The "
            "matron lowers her rolling pin. \"Well,\" she says. \"That's more than any grunt's ever managed.\" She takes "
            "them in and shuts the door, gently.", [("(Wave goodbye.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    23906: ("The children shrink back behind her skirts. The matron's knuckles whiten on the rolling pin.",
            orphan_hub(), narr(patience=-1)),
    23990: ("\"Not one step closer to these children.\" The matron bellows for the guard, and swings.",
            [("Defend yourself.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 240 The Reagent Seller
    24001: ("The Cleft of Shadow: a dark gorge under the city, full of smoke and whispered bargains. A gaunt orc in "
            "red robes tends a stall of jars and pouches, and greets you with a merchant's smile. / \"Customers! From "
            "so very far away.\" His eyes are a little too bright. \"Neeru Fireblade, humble seller of reagents. "
            "Whatever you need, Neeru has it. Whatever you're running from, Neeru never saw you.\"", neeru_hub(),
            {"speaker": 1}),
    24002: ("Most of the stall is honest stock: herbs, ink, candles. But at the back, half-hidden behind a cloth, are "
            "jars no honest reagent seller keeps - felblood, soul-ash, demon salt, the makings of a summoning. And "
            "burnt into the wood of the stall's back panel, half-sanded away, the mark of a flaming sword. The Burning "
            "Blade.", neeru_hub(), narr(sets="fel")),
    24003: ("Jars, pouches, and a merchant whose smile never reaches his eyes.", neeru_hub(), narr(patience=-1)),
    24004: ("The smile goes out like a snuffed candle. Neeru looks at you, at the Kor'kron patrol passing the mouth "
            "of the Cleft, and back. \"You'll never prove it,\" he says softly. Then he sweeps the back jars into a "
            "sack and is gone into the smoke, and by morning his stall is bare and the Blade's man is out of the city.",
            [("(Let him run.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24005: ("\"Pity.\" Neeru's hands start to glow a sickly green. \"I did so hope you'd buy something.\"",
            neeru_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    24006: ("You lay the sigil on the counter: an iron flame, the Burning Blade's own token, the kind its leaders "
            "carry. Neeru stares at it, and you watch him do the sums. Someone else knows. Someone else has one. \"I "
            "see,\" he says carefully. \"Then I have urgent business elsewhere.\" He leaves the stall exactly as it "
            "stands and walks out of the Cleft without looking back.", [("(Keep the sigil.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24007: ("Neeru goes grey. \"Blown?\" He doesn't ask how you know the password - he's too busy packing. \"Tell the "
            "Master I did everything he asked,\" he babbles, stuffing jars into a sack. \"Everything!\" He's gone into "
            "the smoke before you can answer.", [("(Watch him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24090: ("\"Then burn.\" Neeru's robes catch green fire, and the smoke in the Cleft starts to move.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 243 The Darkspear Chieftain
    24301: ("The Valley of Spirits, high on its ledge: drums, smoke, hanging charms. A tall troll with tusks bound in "
            "silver leans on a glaive, watching you climb up with cool, amused eyes. / \"Mon, de Alliance be gettin' "
            "bold.\" He doesn't raise the glaive. \"Vol'jin, of de Darkspear. Dis my valley. Speak true, or speak "
            "never again.\"", voljin_hub(), {"speaker": 1}),
    24302: ("He talks easily, but there's steel under it. Twice he mentions Garrosh Hellscream, and both times his lip "
            "curls. He's loyal to Thrall - you can hear that - but he has no love for war for its own sake, and none "
            "at all for the young warlord who wants one. He respects straight talk. He's waiting to see if you have "
            "any.", voljin_hub(), narr(sets="honour")),
    24303: ("A troll chieftain, a glaive, and a stare you can't read.", voljin_hub(), narr(patience=-1)),
    24304: ("Vol'jin is quiet for a while. Then he laughs, low. \"You see it too, eh? Dat boy would burn de whole "
            "Horde for a song about it.\" He shoulders his glaive. \"De Darkspear stay in de valley tonight. What "
            "happen in de hold be between you and Thrall.\" He turns away. \"Don' make me regret it, mon.\"",
            [("(Leave him his valley.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24305: ("\"Wrong words, mon.\" The glaive comes up.", voljin_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    24306: ("He takes the mask - an old Darkspear spirit mask, painted in faded colours, the kind carried off the Echo "
            "Isles when the trolls were driven out. He runs his thumb along it. \"Dis be my father's tribe's,\" he says "
            "slowly. \"Lost when we fled.\" He hangs it on the post beside him. \"De loa brought you, maybe. Go. De "
            "Darkspear won' stand in your way.\"", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24307: ("He stares. You stare back. Somewhere in it the drums stop. The smoke drifts. You don't blink. Finally "
            "Vol'jin grins, tusks and all. \"Strong spirit,\" he says. \"De loa like dat.\" He steps aside. \"Go on, "
            "strong spirit. Let's see if Thrall like it too.\"", [("(Go on.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24390: ("\"So be it.\" Vol'jin whistles, and a raptor answers from below the ledge.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 246 The Old Warrior
    24601: ("The training grounds of the Valley of Honor. An old orc, grey-bearded and scarred, works a training "
            "dummy with slow, perfect strokes. He finishes the form before he looks at you. / \"Alliance.\" He doesn't "
            "sound surprised. \"I am Eitrigg. I command the Warchief's guard, for my sins. Say what you came to say, "
            "and then we'll see.\"", eitrigg_hub(), {"speaker": 1}),
    24602: ("He moves like a soldier, but tired - a soldier who has fought too many wars to enjoy another. And round "
            "his neck, on a leather cord, hangs something no orc warrior should wear: a small silver token of the "
            "Order of the Silver Hand. A human paladin's. He touches it, without thinking, when he looks at you.",
            eitrigg_hub(), narr(sets="tirion")),
    24603: ("An old warrior, a training dummy, and a patience that won't last forever.", eitrigg_hub(),
            narr(patience=-1)),
    24604: ("The old orc stops. His hand closes on the silver token. \"Tirion,\" he says, very quietly. \"He gave up "
            "everything for me. His lands, his order, his name.\" He looks at you for a long time. \"The Kor'kron will "
            "be at drill in the Valley of Honor tonight,\" he says at last. \"All of them. Whatever happens in the "
            "hold - they won't hear it.\" He goes back to his dummy.", [("(Thank him.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24605: ("\"Enough.\" Eitrigg turns from the dummy, and his axe is no training blade.", eitrigg_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    24606: ("He reads the letter twice. It's addressed to him, in a firm human hand: 'Old friend - if this finds you, "
            "know that I am well, and that I think of the day we met. I hope there will never be war between our "
            "peoples again. - T. F.' Eitrigg folds it very carefully and puts it inside his armour. \"The Kor'kron will "
            "be elsewhere tonight,\" he says, and his voice is rough. \"Go.\"", [("(Go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24607: ("He tosses you a training blade, and you go at it on the sand - and he's old, but he's good, and you're "
            "just good enough. When it's done you're both breathing hard. \"Hah,\" says Eitrigg. \"You fight like a "
            "Silver Hand. Honest.\" He hangs up the blades. \"The guard drills in the valley tonight. You never heard "
            "it from me.\"", [("(Hand back the blade.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24690: ("\"So be it.\" Eitrigg raises his axe in the old salute, and then attacks.",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 248 Hellscream's Challenge
    24801: ("A young orc paces at the edge of the Valley of Honor like a caged wolf: brown-skinned, tattooed jaw, a "
            "great axe across his shoulders. He stops dead when he sees you, and his face splits in a fierce grin. / "
            "\"Finally! The Alliance comes to Orgrimmar!\" He hefts the axe. \"Garrosh Hellscream, son of Grom. Thrall "
            "would talk to you. I'd rather see what you're made of.\"", garrosh_hub(), {"speaker": 1}),
    24802: ("He wants a war the way a starving wolf wants meat. But under it, there's something else: every time he "
            "mentions Thrall his voice tightens, and when he says 'son of Grom' he says it like a man who's afraid "
            "he'll never measure up. He doesn't want your blood. He wants an enemy big enough to make him a hero.",
            garrosh_hub(), narr(sets="pride")),
    24803: ("A young orc with a very large axe and no patience at all.", garrosh_hub(), narr(patience=-1)),
    24804: ("\"The Burning Blade?\" Garrosh's grin vanishes. \"In my city?\" You tell him where: the Cleft of Shadow, "
            "the reagent stalls, the felblood jars. His knuckles go white on the axe. \"Demon-worshippers. The ones my "
            "father died to free us from.\" He turns and strides toward the Drag without another word, and anyone in "
            "the Cleft tonight is going to have a very bad evening.", [("(Let him go hunting.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24805: ("\"Talk!\" Garrosh spits. \"Your kind always talks.\" The axe comes off his shoulders.", garrosh_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    24806: ("He snatches it from your hand: a tusk pendant on a worn thong, carved with the Warsong mark. He knows it "
            "at once. \"My father's,\" he says hoarsely. \"Where did -\" He stares at you, and for a moment he looks very "
            "young. Then he closes his fist on it and turns away. \"Go,\" he says. \"Before I change my mind. I owe you "
            "this one, Alliance. Only this one.\"", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24807: ("\"Now?\" Garrosh scowls. \"He never sends for me unless -\" He breaks off, already striding away toward "
            "the hold, muttering. By the time he finds out nobody sent for him, he'll be nowhere near you.",
            [("(Watch him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24890: ("\"FOR THE HORDE!\" Garrosh charges, and Gorehowl screams through the air.",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 249 The Far Seer
    24901: ("A quiet corner of the Valley of Wisdom, where the wind always seems to blow. An old orc shaman sits "
            "cross-legged on a mat, eyes closed, totems standing around him. He opens one eye. / \"Ah. The strangers.\" "
            "His voice is calm and dry. \"Zor Lonetree, Far Seer. The spirits said you would come. They said a great "
            "many things. Sit, if you like.\"", farseer_hub(), {"speaker": 1}),
    24902: ("\"The spirits are uneasy.\" He frowns at the wind. \"The Warchief calls them in anger now - against you, "
            "against the cult in the Cleft, against shadows. They answer, because he is Thrall. But they do not like "
            "to be a weapon. Earth, wind and fire are not soldiers.\" He sighs. \"I have told him so. He is very "
            "tired, and very angry, and he does not hear me.\"", farseer_hub(), {"speaker": 1, "sets": "uneasy"}),
    24903: ("The old shaman closes his eyes and is silent a long while. The wind shifts, and drops, and is still. "
            "\"They agree,\" he says at last. \"Tonight the storm will not come when the Warchief calls it. Whatever "
            "happens in the hold will be between living hands.\" He opens his eyes. \"Go gently, if you can.\"",
            [("(Thank him.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24904: ("He takes the little totem - an old wind-totem, feathers and bone, the kind a shaman makes once and keeps "
            "for life. \"Drek'Thar's,\" he says, wondering. \"I'd know his knots anywhere.\" He plants it in the earth "
            "beside him, and the wind quiets around it. \"The spirits will rest tonight. Go.\"",
            [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    24905: ("The Far Seer smiles - just a little. \"No,\" he says. \"I don't. He built this city for peace, and now "
            "he would bleed it for a quarrel with strangers who came through a hole in the air.\" He closes his eyes. "
            "\"Go on. I will ask the spirits to sit this one out.\"", [("(Go on.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    24906: ("He closes his eye again. The wind picks up.", farseer_hub(), {"speaker": 1, "patience": -1}),
    24990: ("\"Then let the spirits judge you.\" The Far Seer rises, and lightning crackles between his totems.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 24001, wager('A game, Neeru. Dice. You win my silver; I win, you never saw me.', "dice", 2000, 24071, 24072))
DIALOGUE.update({
    24071: ('Neeru\'s too-bright eyes flick from the dice to you. "The Blade is... generous today." He bows. "Neeru never saw you. Neeru never sees anyone."', [
        ("(Leave the Cleft.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": BOW}),
    24072: ('"Ahh, the shadows favour Neeru." Your silver vanishes into his sleeve. "And now you owe Neeru more than coin. Your silence, perhaps. Or your blood."', [
        pay('(Buy his silence.)', 2000, SOUR),
        wager('Double or nothing.', "dice", 2500, 24071, 24073, ONCE),
        ('Blood it is.', "", 0, FIGHT, FIGHT, ""),
        ('(Leave, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    24073: ('"Again! You are Neeru\'s favourite customer." Behind the stall, something in a jar moves. "Silence, or blood?"', [
        pay('(Buy his silence.)', 2000, SOUR),
        ('Blood.', "", 0, FIGHT, FIGHT, ""),
        ('(Leave.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Drums of War (tools/story.py, thread "drums")
from dialogue_defs import story_on as _story  # noqa: E402
_story(DIALOGUE, 24804, "garrosh_hunts_blade,rep:horde+1")
_story(DIALOGUE, 24806, "garrosh_father,rep:horde+1,lean+1")
_story(DIALOGUE, 24807, "garrosh_tricked")
for _n in (24604, 24606, 24607):
    _story(DIALOGUE, _n, "eitrigg_peace,rep:horde+1")


# ---- the story: the Drums of War, continued, and the Dragonmaw (tools/story.py)
from dialogue_defs import PEACE as _P26, add_to_hub as _hub26, need as _need26, story_on as _story26  # noqa: E402
_story26(DIALOGUE, 23804, "runthak_to_garrosh")
_story26(DIALOGUE, 23806, "runthak_medal,rep:horde+1")
_story26(DIALOGUE, 24304, "voljin_stays,rep:horde+1")
_story26(DIALOGUE, 24306, "voljin_stays,rep:horde+2")
_story26(DIALOGUE, 24307, "voljin_respect")
_hub26(DIALOGUE, 23801, ("The Dragonmaw in the Wetlands are finished, Overlord. Nek'rosh's camp is smoke.", "", 0, 23808,
                         23808, "", _need26("story:dragonmaw_broken", once=True)))
DIALOGUE.update({
    23808: ("Runthak's arms come unfolded. \"Nek'rosh.\" He says it like a name off a grave. \"I knew him at Grim Batol, "
            "when we kept the dragons in chains and called it a victory.\" He looks up at his old banners for a long "
            "moment. \"The Warchief told them the war was over. They wouldn't hear it.\" He turns his back on you, "
            "which from an orc is a kind of courtesy. \"Go on. I didn't see you.\"", [
        ("(Go on.)", "", 0, _P26, _P26, ""),
    ], {"speaker": 1, "story": "runthak_heard"}),
})


# ======================================================================================================================
# Crime and justice.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 24201 not in DIALOGUE
SETTINGS.update({242: {"patience": 3, "snap": 24290, "meter": "Their Temper"}})
START.update({242: (24201, "The alley is empty. A broken chair, and a dark stain someone has tried to scrub away.")})


def drag_hub():
    return [
        ("What did he do?", "", 0, 24202, 24202, "", ONCE),
        ("(Watch the thugs while the peon screams.)", "Insight", 13, 24203, 24204, "", ONCE),
        ("(Look at the peon's hands.)", "Medicine", 12, 24205, 24204, "", ONCE),
        ("The Kor'kron are on their way down the Drag. Somebody tipped them off. Again.", "Deception", 14, 24206, 24204,
         "", ONCE),
        ("Your informer isn't in that chair. He's the one holding the pliers.", "", 0, 24207, 24207, "",
         need("informer", once=True)),
        ("(Step between them and the chair.)", "Intimidation", 14, 24208, 24204, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(This isn't your business.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    24201: ("In a back alley off the Drag, a peon is tied to a chair. Two Burning Blade thugs are taking turns at him, "
            "and their bruiser leans on the wall, watching. One thug has pliers. \"Last time, rat,\" says the bruiser. "
            "\"Who've you been talking to?\" The peon sobs that he doesn't know, doesn't know. The bruiser notices you. "
            "\"Keep walking, stranger. Family business.\"", drag_hub(), {"emote": RUDE}),
    24202: ('"Somebody\'s been telling the Kor\'kron where we meet. Three raids in a month. This one sweeps the floor '
            'in our hall. Who else hears everything?" The bruiser shrugs. "He\'ll tell us. Or he won\'t, and the '
            'next one will."', drag_hub(), {"emote": TALK}),
    24203: ("The thug with the pliers is working hardest of all - too hard, shouting every question, never giving the "
            "peon time to answer one. And every time the bruiser says 'Kor'kron' he sweats. A man who's terrified of being "
            "found out makes very sure somebody else gets the blame.", drag_hub(), {"speaker": 0, "sets": "informer"}),
    24204: ('"I said keep walking." The bruiser pushes off the wall.', drag_hub(), {"patience": -1}),
    24205: ("Cracked nails and calluses - a sweeper's hands, a peon's. And on the thug's hands, holding the pliers: ink. "
            "Fresh ink, the kind on a Kor'kron dispatch tablet. Somebody in this alley writes letters, and it isn't the "
            "peon.", drag_hub(), {"speaker": 0, "sets": "informer"}),
    24206: ("The bruiser swears and is moving before you've finished - and the thugs after him - and the peon is left "
            "tied to his chair, weeping with relief. You cut him loose. He's gone before you can say a word.",
            [("(Go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    24207: ("The bruiser turns, slowly, and looks at the thug with the pliers. Looks at the ink on his hands. The thug "
            "drops the pliers and runs, and the bruiser and the other thug go after him like dogs after a hare. Nobody "
            "remembers the peon. You cut him free; he kisses your hand and runs the other way.",
            [("(Go.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    24208: ("You step in front of the chair and don't move. The thugs look at the bruiser. The bruiser looks at you for "
            "a long time, and decides a peon isn't worth it tonight. They go. The peon doesn't stop shaking until you've "
            "cut every rope.", [("(It's over.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    24290: ('"Fine." The bruiser cracks his knuckles. "Two chairs, then."', [("(Fight.)", "", 0, FIGHT, FIGHT, "")],
            {"emote": ROAR}),
})
story_on(DIALOGUE, 24207, "lean+1")                              # the real informer named
story_on(DIALOGUE, 24208, "lean+1")


# ---- the quests (tools/quests_orgrimmar.py): how each scene ended, for the Journal
story_on(DIALOGUE, 23807, "runthak_fooled")
story_on(DIALOGUE, 23903, "orphans_door")
story_on(DIALOGUE, 23904, "orphan_doll_home")
story_on(DIALOGUE, 23905, "orphans_giggled")
story_on(DIALOGUE, 24004, "neeru_fled")
story_on(DIALOGUE, 24006, "neeru_sigil")
story_on(DIALOGUE, 24007, "neeru_fooled")
story_on(DIALOGUE, 24071, "neeru_wager")
story_on(DIALOGUE, 24206, "drag_scattered")
story_on(DIALOGUE, 24207, "informer_named")
story_on(DIALOGUE, 24208, "peon_shielded")
for _n in (24903, 24904, 24905):
    story_on(DIALOGUE, _n, "spirits_rest")
