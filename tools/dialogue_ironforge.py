"""Ironforge's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

150 The High Seat              Moira Thaurissan, regent of a city that doesn't want her, holding the throne (talk)
151 The Great Forge            an Anvilrage overseer driving Ironforge's smiths to forge for the regency (talk)
153 The Deeprun Spies          a Forsaken spy cell mapping the city's defences from the tram tunnel (talk)
154 The Forlorn Cavern         a Twilight preacher telling the city that the king's petrification is a sign (talk)
155 Tinker Town Refugees       leper gnomes from Gnomeregan, desperate and scavenging (talk; free way out)
156 The League's Watcher       an earthen guardian woken by the ritual, guarding the Hall of Explorers (talk; free)
158 The Loyalist Cell          Bronzebeard loyalists plotting to kill the regent, sure you're her spy (talk)
161 The Stonefire Brawl        Dark Iron drunks wrecking the Stonefire Tavern (talk)
162 The Forger in the Vault    a Dark Iron senator forging deeds to the Bronzebeard clan's holdings (talk)
Treats in tools/treats_ironforge.py feed in as "found:<flag>" clues: diamond_shard (150), guild_hammer (151),
cipher_key (153), ritual_page (154), gnomish_salve (155), titan_disc (156), magni_signet (158),
grim_guzzler_song (161), true_deed (162).
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    150: {"patience": 3, "snap": 15090},
    151: {"patience": 2, "snap": 15190},
    153: {"patience": 2, "snap": 15390},
    154: {"patience": 3, "snap": 15490},
    155: {"patience": 3, "snap": 15590, "meter": "Desperation"},
    156: {"patience": 3, "snap": 15690, "meter": "Alarm"},
    158: {"patience": 2, "snap": 15890, "meter": "Suspicion"},
    161: {"patience": 3, "snap": 16190},
    162: {"patience": 2, "snap": 16290},
}
START = {
    150: (15001, "The High Seat is quiet. Whoever sits in it now, they've had their word with you."),
    151: (15101, "The Great Forge roars on, and nobody here is holding a whip."),
    153: (15301, "The tram tunnel is empty. A few chalk marks on the wall, rubbed half out."),
    154: (15401, "The Forlorn Cavern's pulpit-crate is overturned. The sermon is over."),
    155: (15501, "The refugees' corner is tidier than it was. Somebody has swept."),
    156: (15601, "The earthen guardian stands in its alcove like a statue, its eyes dim."),
    158: (15801, "The loyalists' corner of the Military Ward is empty. They've gone wherever loyalists go."),
    161: (16101, "The Stonefire Tavern has been put back together. Mostly."),
    162: (16201, "The vault's ledger-desk is cleared. Someone has put the real deeds back."),
}


# ------------------------------------------------------------------ 150 The High Seat
def seat_hub():
    return [
        ("(Watch the regent while she talks.)", "Insight", 13, 15002, 15003, "", ONCE),
        ("Call the clans. Bronzebeard, Wildhammer, Dark Iron - all three, at one table. Rule with them, not over them.",
         "Persuasion", 14, 15004, 15005, "", need("afraid", once=True)),
        ("(Lay the shard of the king's diamond before the High Seat.)", "", 0, 15006, 15006, "",
         need("found:diamond_shard", once=True)),
        ("Ironforge's law says a regent rules with the Council's consent. Where's the Council, Moira?", "History", 15,
         15007, 15005, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Bow, and take your leave.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 151 The Great Forge
def forge_hub():
    return [
        ("(Watch the smiths at work.)", "", 0, 15102, 15102, "", ONCE),
        ("These are Ironforge's master smiths. Treat them as slaves and you'll get slave's work - and slave's steel.",
         "Persuasion", 14, 15103, 15104, "", need("slowing", once=True)),
        ("(Raise the forgemasters' guild hammer you found, where every smith can see it.)", "", 0, 15105, 15105, "",
         need("found:guild_hammer", once=True)),
        ("(Take a hammer and show the overseer how it's done.)", "Athletics", 15, 15106, 15104, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the forge.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 153 The Deeprun Spies
def tunnel_hub():
    return [
        ("(Look at what they're drawing.)", "Investigation", 12, 15302, 15303, "", ONCE),
        ("Your contact isn't coming. The regency took him at dawn - you'll be next.", "Deception", 14, 15304, 15305, "",
         need("maps", once=True)),
        ("(Read their own cipher back to them, from the key you found.)", "", 0, 15306, 15306, "",
         need("found:cipher_key", once=True)),
        ("I could shout for the guards. Or you could be gone before I finish the word.", "Intimidation", 14, 15307,
         15305, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away into the tunnel.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 154 The Forlorn Cavern
def cavern_hub():
    return [
        ("What happened to the king?", "", 0, 15402, 15402, "", ONCE),
        ("The Earthmother turns nobody to stone as a 'sign'. That was a ritual, and you know who cast it.", "Religion",
         14, 15403, 15404, "", need("sign", once=True)),
        ("(Read aloud from the ritual page you found - in the cult's own hand.)", "", 0, 15405, 15405, "",
         need("found:ritual_page", once=True)),
        ("(Heckle the sermon until the crowd laughs.)", "Performance", 14, 15406, 15404, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the cavern.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 155 Tinker Town Refugees
def refugee_hub():
    return [
        ("What happened to you?", "", 0, 15502, 15502, "", ONCE),
        ("I'll speak to Mekkatorque for you. Today.", "", 0, 15503, 15503, "", need("forgotten", once=True)),
        ("(Hand over the jar of gnomish salve you found.)", "", 0, 15504, 15504, "", need("found:gnomish_salve", once=True)),
        ("(Fix the leaking pipe on the one with the breathing-mask.)", "Investigation", 13, 15505, 15506, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 156 The League's Watcher
def watcher_hub():
    return [
        ("(Read the League's brass plaque on the alcove.)", "", 0, 15602, 15602, "", ONCE),
        ("I am of the League. Keeper's word: 'The past is a door.'", "", 0, 15603, 15603, "", need("password", once=True)),
        ("(Hold up the titan disc you found.)", "", 0, 15604, 15604, "", need("found:titan_disc", once=True)),
        ("(Calm it with the old earthen hand-signs.)", "History", 15, 15605, 15606, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back out of the hall.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 158 The Loyalist Cell
def cell_hub():
    return [
        ("(Look at what's on their table.)", "Perception", 12, 15802, 15803, "", ONCE),
        ("Kill her and the Dark Irons burn this city to the ground. Wait. Get the clans behind you first.", "Persuasion",
         15, 15804, 15805, "", need("plot", once=True)),
        ("(Show them the king's own signet ring, which you found.)", "", 0, 15806, 15806, "",
         need("found:magni_signet", once=True)),
        ("If I were her spy, you'd all be in irons already. Think.", "Insight", 14, 15807, 15805, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave quietly.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 161 The Stonefire Brawl
def brawl_hub():
    return [
        ("(Get the barkeep's attention.)", "", 0, 16102, 16102, "", ONCE),
        ("Arm-wrestle you for it. I win, you pay up and leave.", "Athletics", 14, 16103, 16104, "", need("tab", once=True)),
        ("(Strike up the Grim Guzzler's old drinking song - the one you found.)", "", 0, 16105, 16105, "",
         need("found:grim_guzzler_song", once=True)),
        ("(Stand on the bar and out-shout the lot of them.)", "Intimidation", 15, 16106, 16104, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave before a chair hits you.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 162 The Forger in the Vault
def vault_hub():
    return [
        ("(Look over his shoulder at the deeds.)", "Investigation", 13, 16202, 16203, "", ONCE),
        ("Royal auditor. That ink is still wet, Senator. Shall we discuss it with the regent?", "Deception", 15, 16204,
         16205, "", need("forgery", once=True)),
        ("(Lay the true deed you found on top of his forgery.)", "", 0, 16206, 16206, "", need("found:true_deed", once=True)),
        ("Forgery's a hanging offence under any king. Even the regent's.", "Intimidation", 14, 16207, 16205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his paperwork.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 150 The High Seat
    15001: ("The throne room is lit red by the Great Forge below. On the High Seat sits a dwarf woman in black and gold, "
            "a slim crown on her brow, two Anvilrage wardens at her shoulders. Behind the throne, where Magni once "
            "stood, there is a shape under a heavy cloth - a shape the size of a dwarf, very still. She looks at you "
            "for a long moment. / \"Another adventurer. Have you come to kill me, or to kneel? Both have been tried "
            "this week.\"", seat_hub(), {"speaker": 1}),
    15002: ("She is very good at this - the cool voice, the steady hands. But she never once looks at the shape under "
            "the cloth, and her wardens are watching the doors, not you. She isn't ruling this city. She's holding it, "
            "with her fingertips, and she's terrified of what happens when she lets go: to her, and to her son, who "
            "would be king after her.", seat_hub(), narr(sets="afraid")),
    15003: ("A queen on a throne, guards at her side. Her face gives you nothing.", seat_hub(), narr(patience=-1)),
    15004: ("\"All three.\" She says it slowly, as if tasting it. \"The Wildhammers would spit on me. The Bronzebeards "
            "would rather die.\" A pause. \"...But they would come, if I asked. To see me humbled, if nothing else.\" "
            "She looks, at last, at the cloth. \"Father always said a king is the first among the clans, not over "
            "them.\" She rises. \"Send for the Wildhammer thane. And Muradin's people. Tell them the regent asks.\"",
            [("They'll come.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": BOW}),
    15005: ("Her eyes go cold. \"You presume a great deal.\" The wardens' hammers come up an inch.",
            seat_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    15006: ("The shard catches the forge-light: a sliver of diamond, and in it, unmistakable, the grain of a dwarf's "
            "beard. Moira's composure breaks for the first time. She comes down from the throne and kneels to look at "
            "it. \"He's in there. Still in there. I didn't...\" She stops. \"The ritual wasn't mine. I took the throne "
            "because someone had to. But if he can be woken...\" She looks up at you, and she isn't a regent now, only "
            "a daughter. \"Find who did it. Whatever you need, the wardens will not stop you.\"",
            [("I'll find them.", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    15007: ("\"The Council of Three Hammers,\" she says, \"is a dream my father had.\" But you see the wardens look at "
            "each other - they know the law as well as you do. Moira sees it too. \"...Very well. A council. Let them "
            "come and tell me to my face.\" She waves you away, and you go, and behind you she calls for a scribe.",
            [("A wise choice.", "", 0, PEACE, PEACE, "")], {"speaker": 1}),
    15090: ("\"Enough.\" Moira's hand closes on a dark gem at her throat. \"Wardens.\"",
            [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 151 The Great Forge
    15101: ("The Great Forge thunders. Bronzebeard smiths work at the anvils - grim, silent, sweating - while an "
            "Anvilrage overseer walks between them with a soldier at his back, checking every blade. He sees you and "
            "points with his hammer. / \"You. Can you swing a hammer? The regent needs a thousand blades by the "
            "month's end and these fools are giving me five a day.\"", forge_hub(), {"speaker": 1, "emote": POINT}),
    15102: ("They're slowing down on purpose. You can see it: a quench left a moment too long, a blade put back in the "
            "fire for no reason, an apprentice sent for coal three times. The smiths are working to rule, every one, "
            "and the overseer hasn't worked out why the numbers keep falling.", forge_hub(), narr(sets="slowing")),
    15103: ("The overseer opens his mouth to argue, and then looks at the rack of blades - and picks one up, and "
            "flexes it, and frowns. It's poor steel. All of it. \"...They'd do this to their own city?\" he says. "
            "\"To THEIR OWN weapons?\" He throws the blade down. \"Fine. Fair wages, and no whip. Tell them.\" And to "
            "your surprise, he goes, and the forge sounds different behind him.",
            [("They'll hear it.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15104: ("\"Get out of my forge,\" says the overseer, \"or get in a chain.\"",
            forge_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    15105: ("You raise the old hammer of the forgemasters' guild - lost the day the regency came - and the forge goes "
            "silent. One by one, every smith in the Great Forge puts down his tools and turns to face it. Then they "
            "turn to face the overseer. There are forty of them. He has one soldier. He leaves the hammer where it is "
            "and leaves the forge, slowly, and nobody stops him.",
            [("(Hand the hammer to the eldest smith.)", "", 0, PEACE, PEACE, "")], N),
    15106: ("You take a hammer and a bar of hot iron and work it the way the old smiths of Ironforge do - and when "
            "you're done the overseer turns it in his hands for a long time. \"...Huh,\" he says. He lets you go, and "
            "goes off muttering to watch the anvils more closely. Behind his back, the smiths are grinning.",
            [("Practice.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    15190: ("\"Saboteur!\" The overseer raises his hammer. \"Take this one!\"",
            [("Come on, then.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 153 The Deeprun Spies
    15301: ("In a side-tunnel off the Deeprun Tram, three figures crouch round a shuttered lantern: a Forsaken in a "
            "dark cloak, another with a coil of rope, and a huge orc squashed uncomfortably into a dwarf's coat. The "
            "Forsaken looks up, unhurried. / \"Ah. A tourist. You've taken a wrong turn, friend - the tram is that "
            "way. Go and catch it.\"", tunnel_hub(), {"speaker": 1}),
    15302: ("Maps. The Military Ward's guard posts, the Gates, the throne room, each one marked with times - patrols, "
            "changes of the watch. Someone has been very busy. And at the bottom of the sheet, a note: 'contact at the "
            "Stonefire, third bell, he'll bring the last of it'. They're waiting for someone, and he's late.",
            tunnel_hub(), narr(sets="maps")),
    15303: ("Scraps of paper. The orc shifts his bulk between you and them.", tunnel_hub(), narr(patience=-1)),
    15304: ("The Forsaken's face doesn't change - it can't, much - but the orc's does. \"I TOLD you,\" he hisses. "
            "\"I told you the dwarf was trouble -\" They're already packing. Two minutes later the tunnel is empty "
            "but for a scorched patch where they burned their maps.",
            [("Safe travels.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15305: ("The Forsaken sighs. \"And you were doing so well.\" A blade slides out of his sleeve.",
            tunnel_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    15306: ("You read the first line of their cipher aloud, in plain Common. The Forsaken goes very still. If you have "
            "the key, so might the regency - and every message they've sent for a month is an open book. \"Burn it "
            "all,\" he says quietly to the others, and they do, and go, and you never see them again.",
            [("(Watch the papers burn.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15307: ("You draw breath to shout. The orc's hand is already on the Forsaken's shoulder, pulling. \"Not worth "
            "it,\" he grunts. \"Not today.\" They go back up the tunnel toward the tram, fast.",
            [("Good call.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15390: ("\"Pity,\" says the Forsaken, and the orc's axe comes out from under the dwarf's coat.",
            [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 154 The Forlorn Cavern
    15401: ("In the Forlorn Cavern a robed figure stands on a crate, preaching to a small, hungry-looking crowd, two "
            "acolytes passing among them with a bowl. \"The king of stone! Do you not see? The deep earth has claimed "
            "him - the Old Gods have SPOKEN! And who will hear them next?\" He spots you. / \"A new face! Come, "
            "friend, listen. The end of the world is very good news, if you're on the right side of it.\"",
            cavern_hub(), {"speaker": 1, "emote": EXCLAIM}),
    15402: ("\"Turned to stone at the Great Forge's heart!\" the preacher cries. \"No mortal hand could do that - only "
            "the will of the deep.\" But as he says it, one of his acolytes looks quickly at the floor. Whatever "
            "happened to Magni, the cult knows more about it than a 'sign'.", cavern_hub(), narr(sets="sign", speaker=1)),
    15403: ("You say it plainly, loud enough for the crowd. A ritual. Cast by hands. The crowd murmurs. The acolyte "
            "who looked at the floor drops the collection bowl and bolts - and that's all the crowd needs. The "
            "preacher shouts after them about blasphemy, but nobody's listening, and in the end he climbs down off "
            "his crate and slips away into the dark.",
            [("Sermon's over.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15404: ("The preacher smiles thinly. \"The doubters are always the first into the fire, friend.\"",
            cavern_hub(), {"speaker": 1, "emote": POINT, "patience": -1}),
    15405: ("You read it out: the ritual of binding stone, written in the cult's own hand, with Magni's name and the "
            "Great Forge and the hour, and a list of the acolytes who stood the circle. One of the names is standing "
            "right in front of you, holding the collection bowl. The crowd turns. The preacher and his acolytes run, "
            "and the crowd chases them out of the cavern, and somewhere a city guard is going to have a very "
            "interesting afternoon.",
            [("(Keep the page.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    15406: ("Every grand line he delivers, you answer. The crowd starts laughing. Then the acolytes start laughing. "
            "The preacher tries to soldier on, purple-faced, and finally gives up and stamps off the crate, and the "
            "crowd claps - for you.",
            [("(Bow to the crowd.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": RUDE}),
    15490: ("\"Then be the first offering!\" The preacher's hands fill with violet fire.",
            [("Not likely.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 155 Tinker Town Refugees
    15501: ("In a corner of Tinker Town, three gnomes in patched coveralls and breathing-masks are going through a heap "
            "of scrap, pocketing anything that shines. Their skin has the grey-green tinge of Gnomeregan's poison. They "
            "freeze when they see you. The nearest raises a spanner like a sword. / \"It's OURS. We found it first. "
            "Go and find your own scrap.\"", refugee_hub(), {"speaker": 1}),
    15502: ("\"Gnomeregan happened,\" says the gnome, bitterly. \"Then the radiation happened. Then Ironforge "
            "happened - a corner and a blanket, and they'd rather we stayed in it. Now there's a regent, and the regent "
            "doesn't care about gnomes at all, and Mekkatorque's so busy with his plans he hasn't been down here in "
            "weeks. We're just... forgotten.\"", refugee_hub(), narr(sets="forgotten", speaker=1)),
    15503: ("They look at each other. \"...Would you?\" The spanner comes down. \"He listens to big folk. He never "
            "listens to us.\" They go back to their blankets, not to the scrap, and the oldest one even manages a "
            "smile. \"Tell him we've a design for a better air-filter. He'll want to hear about that.\"",
            [("I'll tell him.", "", 0, PEACE, PEACE, "")], N),
    15504: ("They know what it is the moment they see the label. One of them pulls off his mask and smears it on his "
            "face, his hands, and you watch the grey tinge fade a shade. \"That's - that's proper medicine. That's "
            "from the Gnomeregan infirmary.\" They divide it three ways, very carefully, and forget all about the "
            "scrap.",
            [("Use it well.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    15505: ("The mask's air-line has split and is hissing. You bind it with a strip of leather and a bit of wire, and "
            "the gnome takes a long, clear breath for the first time in days. After that, nobody's very interested in "
            "fighting over scrap.",
            [("Breathe easy.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": BOW}),
    15506: ("You make it worse. The pipe hisses louder. \"Get AWAY from it!\"",
            refugee_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    15590: ("\"Mine!\" shrieks the gnome, and swings the spanner, and the others pile in.",
            [("Easy -!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 156 The League's Watcher
    15601: ("At the back of the Hall of Explorers, a figure of carved stone has stepped down off its plinth. An earthen "
            "guardian, a museum piece for three hundred years - and now its eyes are lit like lamps and it stands across "
            "the corridor to the League's vaults. Its voice is two millstones turning. / \"THE MAKER'S SLEEP IS "
            "BROKEN. NONE PASS WITHOUT THE KEEPER'S WORD.\"", watcher_hub(), {"speaker": 1}),
    15602: ("The plaque reads: EARTHEN GUARDIAN, DISCOVERED ULDAMAN. DORMANT. DO NOT TOUCH. Underneath, a League "
            "scholar has added in pencil: 'Keeper's word, per the Uldaman tablets: The past is a door. (If it ever "
            "wakes up - which it won't.)' It has. Whatever was done to the king at the Great Forge woke it too.",
            watcher_hub(), narr(sets="password")),
    15603: ("A pause, long as a century. \"THE WORD IS SPOKEN.\" The guardian turns, steps back up onto its plinth, "
            "and is still. Its eyes dim to embers. The way to the vaults is open.",
            [("Rest well.", "", 0, PEACE, PEACE, "")], N),
    15604: ("The disc's runes flare when it sees them, and the guardian bows - all the way, until its stone brow "
            "almost touches the floor. \"A MAKER'S KEY. FORGIVE THE WATCHER.\" It retreats to its plinth, and you could "
            "swear it looks embarrassed.",
            [("No harm done.", "", 0, PEACE, PEACE, "")], N),
    15605: ("You make the old signs from the Uldaman friezes - slowly, carefully. The guardian watches your hands. "
            "Then it answers in kind, and steps aside.",
            [("(Pass.)", "", 0, PEACE, PEACE, "")], N),
    15606: ("Your hands say something they shouldn't. The guardian's eyes flare. \"FALSE SIGN.\"",
            watcher_hub(), {"speaker": 1, "emote": ROAR, "patience": -1}),
    15690: ("\"INTRUDER.\" The guardian raises two fists the size of anvils.",
            [("Wait -!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 158 The Loyalist Cell
    15801: ("In the back of the Military Ward, three dwarves in Stormpike blue crowd round a table. The captain looks up "
            "sharply, and a rifle comes up across the room. / \"Well, well. The regent sends her errand-runners "
            "further every day. Sit down, spy. Slowly.\"", cell_hub(), {"speaker": 1}),
    15802: ("A plan of the throne room, every warden's post marked. A sketch of the Great Forge's lift. And the hour "
            "of the regent's evening audience, underlined three times. These aren't loyalists waiting it out. They mean "
            "to kill Moira, and soon - and if they do, every Dark Iron in the city will rise.", cell_hub(),
            narr(sets="plot")),
    15803: ("A table, some papers they cover quickly. You don't get a good look.", cell_hub(), narr(patience=-1)),
    15804: ("The captain listens. He doesn't like it - but he isn't a fool, and he's seen what Dark Irons do to a city. "
            "\"...The clans,\" he says at last. \"Muradin. The Wildhammers.\" He rolls up the plan. \"If they come, we'll "
            "be ready. If they don't -\" He doesn't finish. But the rifle goes down.",
            [("They'll come.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": YES}),
    15805: ("\"That's what a spy would say,\" says the captain, and the rifle doesn't waver.",
            cell_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    15806: ("You put the ring on the table. The king's own seal - the one Magni wore every day of his reign, taken "
            "from the throne room the night of the ritual. The captain picks it up with shaking hands. All three of "
            "them go down on one knee - not to you, to the ring. \"Where did you find this?\" he whispers. You tell "
            "him. \"Then you're one of us. Whatever you need.\"",
            [("Keep it safe.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": BOW}),
    15807: ("He thinks about it. Then he lowers the rifle, slowly, and almost smiles. \"No. You'd be the worst spy in "
            "Ironforge.\" He waves you to the door. \"Go on. And if you see the regent - you never saw us.\"",
            [("Saw who?", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    15890: ("\"She sent you to kill us,\" the captain decides. \"Not tonight.\"",
            [("You've got it wrong -!", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 161 The Stonefire Brawl
    16101: ("The Stonefire Tavern is in ruins: chairs broken, a table upended, a barrel leaking ale across the floor. "
            "Three Dark Iron drunks have the place to themselves, singing tunelessly, while the barkeep cowers behind "
            "the bar. The loudest one swings round on his stool. / \"Shhh! SHHHH! Another one! Barkeep - a drink for "
            "our new friend. On YOUR tab.\" Great laughter.", brawl_hub(), {"speaker": 1, "emote": LAUGH}),
    16102: ("Bruuk leans over the bar, whispering. \"They've been here since noon. Haven't paid a copper. Say they're "
            "the regent's men and the regent pays. She doesn't. If they don't pay up soon, I'll lose the tavern.\" The "
            "drunks have run up a tab long enough to wallpaper the room.", brawl_hub(), narr(sets="tab")),
    16103: ("The loudest one cackles and slams his elbow down on the table. It's a long, grunting, red-faced minute. "
            "Then his knuckles hit the wood. He stares at them. His friends stare at him. \"...Fair's fair,\" he says "
            "thickly, and empties his purse on the bar, and the three of them stagger out into the Commons.",
            [("Come again.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    16104: ("\"Oh, THIS one's funny,\" says the loudest drunk, picking up a stool.",
            brawl_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    16105: ("The first line of the Grim Guzzler's song and all three of them go quiet. It's the song from home - from "
            "the Grim Guzzler, deep in Blackrock - and by the second verse they're singing along, tears in their "
            "beards. By the last, they're hugging you, and each other, and the barkeep. They pay their tab. They "
            "overpay. They leave singing.",
            [("(Wave them off.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    16106: ("You climb onto the bar and roar until the bottles rattle. When you stop, the three drunks are looking up "
            "at you with their mouths open. Then, very quietly, they put money on the bar and tiptoe out.",
            [("And STAY out.", "", 0, PEACE, PEACE, "")], N),
    16190: ("\"BRAWL!\" shouts the loudest drunk, delighted, and hurls a tankard.",
            [("Oh, fine.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 162 The Forger in the Vault
    16201: ("In the Vault of Ironforge, a Dark Iron in a senator's robe sits at the ledger-desk with a pot of ink, a "
            "stack of deeds and a clerk blotting each page. The bankers stand well back. He doesn't look up. / \"If "
            "you have business with the vault, take a number. The regency's affairs come first.\"",
            vault_hub(), {"speaker": 1}),
    16202: ("Deeds to Bronzebeard holdings - mines, halls, the clan's own vaults - being copied out with a new name "
            "at the bottom of each. The originals go into a sack at his feet. He is rewriting who owns half of "
            "Ironforge, page by page, and the ink on the top one isn't dry.", vault_hub(), narr(sets="forgery")),
    16203: ("Papers. Lots of papers. The clerk moves to block your view.", vault_hub(), narr(patience=-1)),
    16204: ("His pen stops. He looks at the wet ink, and at you, and does a sum in his head about how the regent "
            "would take this. \"...Clerical error,\" he says, and the originals come back out of the sack. \"Purely "
            "clerical.\" He leaves rather quickly, the clerk scurrying after him.",
            [("Purely.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    16205: ("The senator lays down his pen. \"Guards,\" he says mildly, to nobody in particular.",
            vault_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    16206: ("The true deed - the Bronzebeard clan's own, sealed by Magni himself - lies on top of the forgery, and "
            "every banker in the vault can see the difference. The senator looks at it for a long moment. Then he "
            "stands, gathers his robe, and walks out without a word. The bankers burn the forgeries.",
            [("(Hand the deed to the bankers.)", "", 0, PEACE, PEACE, "")], N),
    16207: ("\"Hanging?\" The senator laughs, but it comes out thin. He looks at the bankers, who are looking at him, "
            "and very slowly puts the cap back on his ink. \"Perhaps... this can wait for a more convenient day.\"",
            [("Perhaps it can.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    16290: ("\"How tiresome.\" The senator stands, and fire kindles in his palm.",
            [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 16101, wager("A drinking contest. Last one on his stool wins - and if it's me, you pay for the damage and go.", "drink", 1500, 16171, 16172))
DIALOGUE.update({
    16171: ('The loudest Dark Iron slides gently off his stool and doesn\'t get up. His friends look at him, at you, at the door. "He\'s... he\'s never lost," one whispers. They haul him out by the boots. The barkeep starts to cry.', [
        ("(Help the barkeep up.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": CHEER}),
    16172: ('You come round in a puddle of ale. The Dark Iron is standing on the bar, crowing. "Ha! Lightweight! Pay up - and buy the next round!"', [
        pay('(Pay for the round - and the damage.)', 1500, SOUR),
        wager('Again. Double or nothing.', "drink", 2500, 16171, 16173, ONCE),
        ('(Swing a stool at him.)', "", 0, FIGHT, FIGHT, ""),
        ('(Stagger out.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    16173: ('"Twice under the table!" The three of them are singing about you now. "Pay for the drinks, or we break YOU next."', [
        pay('(Pay for the drinks.)', 1500, SOUR),
        ('(Swing a stool.)', "", 0, FIGHT, FIGHT, ""),
        ('(Stagger out.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Crown of Ironforge (tools/story.py, thread "crown")
from dialogue_defs import need as _need, story_on  # noqa: E402
story_on(DIALOGUE, 15004, "moira_council,rep:darkiron+1,rep:ironforge+1,lean+1")
story_on(DIALOGUE, 15006, "magni_hope,rep:ironforge+2")
story_on(DIALOGUE, 15007, "moira_council,rep:ironforge+1")
story_on(DIALOGUE, 15804, "loyalists_stand_down,lean+1")
story_on(DIALOGUE, 15806, "loyalists_stand_down,loyalists_signet,rep:ironforge+1")
story_on(DIALOGUE, 15807, "moira_murdered,regent_gone,rep:darkiron-3")      # (left to their plan, they carry it out)
for _n in (16204, 16207):
    story_on(DIALOGUE, _n, "forger_shamed")
story_on(DIALOGUE, 16206, "forger_exposed,rep:ironforge+2,rep:darkiron-1")
# the Coppervein claim's end: two brothers are hunting the man who sold false claims in Kharanos
for _n in (16201, 16202, 16203, 16205):
    _opts = list(DIALOGUE[_n][1])
    _opts.insert(len(_opts) - 2, ("Two Copperveins are hunting a man who sold false claims in Kharanos. Shall I tell them "
                                  "where he sits?", "", 0, 16208, 16208, "", _need("story:copperveins_hunt", once=True)))
    DIALOGUE[_n] = (DIALOGUE[_n][0], _opts) + tuple(DIALOGUE[_n][2:])
DIALOGUE.update({
    16208: ("The pen stops. For the first time the senator looks up, and his eyes go to the vault doors - where two "
            "dwarves with picks on their shoulders have just come in, asking the bankers a question. / \"...The Coppervein "
            "matter,\" he says, very quietly. \"A misunderstanding.\" The originals come out of the sack, every one, and "
            "he is gone by the side door before the brothers reach the desk.", [
        ("(Let the Copperveins have the deeds.)", "", 0, PEACE, PEACE, ""),
    ], {"story": "copperveins_avenged,forger_exposed,rep:ironforge+1"}),
    15808: ("The cell's corner of the Military Ward has the look of a wake that turned into a party: an empty keg, a "
            "flag of the old Mountaineer companies hung on the wall. The captain raises a mug to you. / \"The regent's "
            "dead. Whoever did it, Ironforge owes them a drink.\"", [
        ("What happens now?", "", 0, 15810, 15810, ""),
    ], {"emote": CHEER}),
    15810: ("\"Now?\" He sets down the mug. \"Now we hold the city until the clans decide who sits in it. And we pray "
            "the Dark Irons don't come back for her.\"", [
        ("Hold it well.", "", 0, PEACE, PEACE, ""),
    ], {"story": "loyalists_stand_down"}),
    15809: ("The plan of the throne room is still on the table, but nobody is looking at it. The captain has a letter "
            "in his hand, its seal broken. / \"She's calling the clans. Muradin. The Wildhammers. A council.\" He turns "
            "the letter over as if the other side might say something different. \"If it's true, we don't need this.\"", [
        ("It's true. Put the knives away.", "", 0, 15811, 15811, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]),
    15811: ("He looks at the plan for a long moment, then rolls it up and holds it to a candle. \"For the clans, then. "
            "God help her if she's lying.\"", [
        ("She isn't.", "", 0, PEACE, PEACE, ""),
    ], {"story": "loyalists_stand_down,lean+1"}),
})


# ---- the story: the king's waking, the Deep Doors, the Twilight's Hammer, the Exiles, the Dark Iron Advance
from dialogue_defs import (BOW, CHEER, END, LAUGH, PEACE, KNEEL, add_to_hub as _hub5,  # noqa: E402
                           need as _need5, story_on as _story5)
# the king's waking
_hub5(DIALOGUE, 15001, ("(Lay the cult's ritual before the High Seat: the hour, the circle, the names.)", "", 0, 15008,
                        15008, "", _need5("story:magni_ritual_known", once=True)))
DIALOGUE.update({
    15008: ("Moira reads the first lines standing, and the rest sitting on the steps of the High Seat. When she looks up "
            "her face is wet. / \"The hour. The circle. The names.\" She stands. \"Whatever was bound by a ritual can be "
            "unbound by one. Wardens - fetch the priests of the vigil. All of them.\" She turns back to the shape under "
            "the cloth, and pulls the cloth away.", [
        ("(Stay for the working.)", "", 0, PEACE, PEACE, ""),
    ], {"speaker": 1, "emote": KNEEL, "story": "magni_hope,magni_restored,rep:ironforge+2,rep:darkiron+1"}),
    15009: ("The throne room is lit red by the Great Forge below, and the High Seat is not alone: behind it stands King "
            "Magni Bronzebeard, flesh again, one broad hand resting on his daughter's shoulder. Moira sits a little "
            "straighter than she did. / \"My father is listening,\" she says. \"Speak.\"", list(DIALOGUE[15001][1]),
            {"speaker": 1}),
})
# the Deep Doors: the earthen guardian
_story5(DIALOGUE, 15603, "watcher_rests,rep:explorers+1")
_story5(DIALOGUE, 15604, "watcher_rests,rep:explorers+2")
_story5(DIALOGUE, 15605, "watcher_rests,rep:explorers+1")
_hub5(DIALOGUE, 15601, ("Obsidion, the black-glass keeper of the Gorge dig, is relieved of its watch. So can you be.", "",
                        0, 15607, 15607, "", _need5("story:keeper_stood_down", once=True)))
DIALOGUE.update({
    15607: ("The lamps of its eyes turn on you, slowly. \"THE GLASS KEEPER. MADE BY SMALL HANDS, TO WATCH SMALL BONES.\" A "
            "long grinding pause, like a door deciding. \"IF A KEEPER MAY REST, A KEEPER MAY REST.\" It turns, and climbs "
            "back onto its plinth, and the light goes out of its eyes a little at a time.", [
        ("(Let it sleep.)", "", 0, PEACE, PEACE, ""),
    ], {"speaker": 1, "story": "watcher_rests,watcher_heard_keeper,rep:explorers+1"}),
})
# the Twilight's Hammer: the Forlorn Cavern
_story5(DIALOGUE, 15403, "cult_doubted")
_story5(DIALOGUE, 15405, "magni_ritual_known,rep:ironforge+1")
_story5(DIALOGUE, 15406, "preacher_mocked")
# the Exiles: Tinker Town
_story5(DIALOGUE, 15503, "refugees_promised,refugees_helped,rep:ironforge+1,lean+1")
_story5(DIALOGUE, 15504, "refugees_healed,refugees_helped,lean+1")
_story5(DIALOGUE, 15505, "refugees_helped")
_hub5(DIALOGUE, 15501, ("Lotwil Veriatus in the Badlands has his golem back, and more work than hands. He pays.", "", 0,
                        15510, 15510, "", _need5("story:golem_home", once=True)))
DIALOGUE.update({
    15508: ("In a corner of Tinker Town, gnomes in patched coveralls and breathing-masks are going through a heap of "
            "scrap - and among them, wrapped in a blanket and greener than the rest, is a face you know. Fimble looks up "
            "and his eyes are clear today. / \"That one,\" he tells the others, pointing his wrench at you. \"That one "
            "gave me back my name.\" The spanners don't come down, quite. But they waver.",
            list(DIALOGUE[15501][1]) + [], {"speaker": 1}),
    15509: ("The oldest of them looks at Fimble, and at you, and lowers his spanner. \"...Any friend of Fimble's.\" "
            "They make room for you on the scrap-heap, and someone finds a cup of something hot, and nobody talks about "
            "fighting.", [
        ("(Sit a while.)", "", 0, PEACE, PEACE, ""),
    ], {"speaker": 1, "story": "fimble_in_tinkertown,refugees_helped"}),
    15510: ("\"Veriatus? The one with the walking siege-engines?\" The gnome with the mask pushes it up onto his forehead. "
            "\"He blew up half a workshop at Gnomeregan once. Brilliant man.\" He looks at the scrap-heap, and at the "
            "others. \"...Pays, you said?\" By evening they've packed every tool they own.", [
        ("Tell him I sent you.", "", 0, PEACE, PEACE, ""),
    ], {"speaker": 1, "emote": CHEER, "story": "refugees_hired,refugees_helped,rep:ironforge+1"}),
})
_opts = list(DIALOGUE[15508][1])
_opts.insert(len(_opts) - 2, ("Fimble. Tell them who I am.", "", 0, 15509, 15509, "",
                              _need5("story:fimble_left", once=True)))
DIALOGUE[15508] = (DIALOGUE[15508][0], _opts) + tuple(DIALOGUE[15508][2:])
# the Dark Iron Advance: the Great Forge and the Stonefire
_story5(DIALOGUE, 15103, "forge_fair,rep:ironforge+1")
_story5(DIALOGUE, 15105, "forge_guild_rises,rep:ironforge+2")
_story5(DIALOGUE, 15106, "forge_smiths_grin")
_story5(DIALOGUE, 16103, "stonefire_paid")
_story5(DIALOGUE, 16105, "stonefire_sang,rep:darkiron+1")
_story5(DIALOGUE, 16106, "stonefire_paid")
DIALOGUE.update({
    15108: ("The Great Forge still thunders, but the rhythm has changed. The Anvilrage overseer is still walking between "
            "the anvils, still checking blades - but the soldier at his back is gone, and the smiths look up when he "
            "passes now. With the regent dead, nobody has told him who he works for. / He sees you, and grips his hammer "
            "a little tighter. \"You. Do you know who's paying for these blades now? Because I don't.\"",
            list(DIALOGUE[15101][1]), {"speaker": 1}),
    16108: ("The Stonefire Tavern is a wreck, and the three Dark Iron drunks at its one standing table are drinking like "
            "men at a wake. A black ribbon is tied round the neck of every bottle. / \"They killed her,\" says the loudest, "
            "to nobody. \"Our lass on the High Seat. Cut her down at her own audience.\" He swings round and sees you. "
            "\"...And what are YOU looking at?\"", list(DIALOGUE[16101][1]), {"speaker": 1}),
})


# ---- the story: the Drums of War, continued - the Deeprun spies (tools/story.py)
from dialogue_defs import story_on as _story28  # noqa: E402
_story28(DIALOGUE, 15304, "spies_gone")
_story28(DIALOGUE, 15306, "spies_gone,spies_cipher,rep:ironforge+1")
_story28(DIALOGUE, 15307, "spies_gone")


# ======================================================================================================================
# Crime and justice.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION,  # noqa: E402
                           ROAR, RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 15701 not in DIALOGUE
SETTINGS.update({157: {"patience": 3, "snap": 15790, "meter": "Their Nerve"}})
START.update({157: (15701, "The vault tunnel is empty, the dropped sacks long since carried back.")})


def vault_hub():
    return [
        ("Who let you in?", "", 0, 15702, 15702, "", ONCE),
        ("(Look at the vault door behind them.)", "Investigation", 12, 15703, 15704, "", ONCE),
        ("You built half of Stormwind and never got paid. I know the story.", "Persuasion", 13, 15705, 15704, "",
         {"adv": "masons", "once": True}),
        ("(Take the ringleader by the collar and make him talk - however long it takes.)", "Intimidation", 13, 15706,
         15704, "", ONCE),
        ("(Watch the two stonemasons while their ringleader talks.)", "Insight", 12, 15707, 15704, "", ONCE),
        ("Give me the inside man and you walk out with nothing but your lives.", "", 0, 15708, 15708, "",
         need("inside", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Let them go.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    15701: ("Three Defias in the vault tunnel, frozen halfway out with sacks over their shoulders - a sharp-faced "
            "ringleader and two big men with stonemasons' forearms. The ringleader lets his sack down slowly. "
            "\"Evening. We were just leaving. You weren't here, we weren't here. Everybody goes home.\"", vault_hub(),
            {"emote": TALK}),
    15702: ('"Let us in? Nobody let us in. We\'re very good." His eyes flick, just once, to the vault door behind him.',
            vault_hub(), {"emote": LAUGH}),
    15703: ("The vault door isn't forced. Not a scratch on the lock, not a mark on the hinges - it was opened with its "
            "own key, and the inner bar lifted from inside. Somebody in the bank opened this for them.", vault_hub(),
            {"speaker": 0, "sets": "inside"}),
    15704: ('"Careful," says the ringleader softly. The masons set down their sacks and pick up their hammers.',
            vault_hub(), {"patience": -1}),
    15705: ("The bigger mason looks at you for a long moment. \"Eleven years we worked on that city,\" he says. \"Then "
            "the House of Nobles said the treasury was empty and the Guild could whistle for it. And when we "
            "complained, they called us rebels.\" He sets down his sack. \"Bank's guild-ledger clerk, Fendwick. He gets "
            "a third. Take it to whoever you like.\" The ringleader swears at him, but the masons are already walking "
            "out empty-handed, and he goes with them.", [("(Go.)", "", 0, PEACE, PEACE, "")],
            {"speaker": 2, "leaves": "0"}),
    15706: ("You take him by the collar and you don't stop when he laughs, or when he swears, or when he begs. You stop "
            "when he gives you a name - Fendwick, the bank's ledger-clerk - and keeps giving it, over and over. The "
            "masons watch you do it and don't lift a hand. When you let go, all three of them run, and leave the sacks.",
            [("(Leave.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    15707: ("The masons aren't thieves by trade; they hold the sacks like they're something dirty. When the ringleader "
            "mentions Stormwind they both flinch. Whatever brought them here, it wasn't greed. It was a grudge, and an old "
            "one.", vault_hub(), {"speaker": 0, "sets": "masons"}),
    15708: ('The ringleader weighs it. "...Fendwick. Bank clerk. Ledgers. He takes a third and leaves the bar up." He drops '
            'his sack. "Pleasure." They go out of the tunnel without looking back, and you let them.',
            [("(Go.)", "", 0, SOUR, SOUR, "")], {"leaves": "0"}),
    15790: ('"Enough talk." The ringleader draws a knife. "Masons - bury it."', [("(Fight.)", "", 0, FIGHT, FIGHT, "")],
            {"emote": ROAR}),
})
story_on(DIALOGUE, 15706, "lean-2")                             # the name, the hard way
story_on(DIALOGUE, 15705, "lean+1,rep:syndicate+1")             # the masons heard out
