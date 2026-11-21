"""The Undercity's conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

206 Bethor's Balcony          an old Kirin Tor mage, dead and bitter, who keeps the Magic Quarter (talk)
208 The Deathstalkers' Hall    an executor and two of the queen's knives, used as the Apothecaries' test subjects (talk)
209 Ravenholdt's Man          a rogue who is in the city for his own reasons (talk; free way out)
212 The Dreadlord's Offer     Varimathras, the queen's enslaved dreadlord, with a bargain (talk)
214 The Census                the Royal Overseer, who counts the dead and wants you counted (talk)
217 The Mourners' Corner      three Forsaken who remember being people (talk; free way out)
218 The New Plague            the Master Apothecary and his assistants at their vats (talk)
221 Sharlindra's Watch        a banshee of the queen's household, singing (talk)
Treats in tools/treats_undercity.py feed in as "found:<flag>" clues: bethor_journal (206), plague_orders (208),
ravenholdt_coin (209), dreadlord_letter (212), census_page (214), human_locket (217), plague_formula (218),
quel_thalas_ribbon (221). Clearing 212 or 218, either way, takes a piece of the queen's lair away (undercity.LAIR).
 219 The Cages            an apothecary testing a plague inoculation on the living (talk)
"""
from dialogue_defs import (BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, ROAR, RUDE, SHY, TALK, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    206: {"patience": 3, "snap": 20690, "meter": "Patience"},
    208: {"patience": 2, "snap": 20890, "meter": "Suspicion"},
    209: {"patience": 3, "snap": 20990, "meter": "Interest"},
    212: {"patience": 2, "snap": 21290, "meter": "Amusement"},
    214: {"patience": 3, "snap": 21490, "meter": "Patience"},
    217: {"patience": 3, "snap": 21790, "meter": "Trust"},
    218: {"patience": 2, "snap": 21890, "meter": "Patience"},
    221: {"patience": 2, "snap": 22190, "meter": "Calm"},
}
START = {
    206: (20601, "Bethor's balcony is empty. Frost has crept over the rail where he used to lean."),
    208: (20801, "The Deathstalkers' hall is dark and empty. The practice dummies have all had their throats cut."),
    209: (20901, "Andron Gant's corner is empty. A single black feather lies on the step."),
    212: (21201, "The dreadlord's chamber is empty. The air still smells faintly of brimstone."),
    214: (21401, "The census desk is empty. The ledger lies open at a blank page."),
    217: (21701, "The mourners' corner is quiet. Someone has left three candles burning."),
    218: (21801, "The vats are cold. Whatever was brewing here will never be finished."),
    221: (22101, "Nobody sings here any more. The silence is almost worse."),
}


# ------------------------------------------------------------------ 206 Bethor's Balcony
def bethor_hub():
    return [
        ("(Look around his balcony.)", "Investigation", 15, 20602, 20603, "", ONCE),
        ("Antonidas would weep to see you here, Bethor. You were Kirin Tor once. Remember it.", "Persuasion", 16, 20604,
         20605, "", need("dalaran", once=True)),
        ("(Hand him the journal you found - his own, from Dalaran.)", "", 0, 20606, 20606, "",
         need("found:bethor_journal", once=True)),
        ("(Answer his frost with a duel of the old Dalaran kind: spell against spell, nobody hurt.)", "Arcana", 15,
         20607, 20605, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to his view.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 208 The Deathstalkers' Hall
def stalker_hub():
    return [
        ("(Watch the agents while the executor talks.)", "Perception", 15, 20802, 20803, "", ONCE),
        ("The Apothecaries are testing their plague on you. Look at your own arms, Executor.", "Persuasion", 16, 20804,
         20805, "", need("scars", once=True)),
        ("(Show him the Apothecarium's orders you found - with his agents' names on them.)", "", 0, 20806, 20806, "",
         need("found:plague_orders", once=True)),
        ("We're the queen's new eyes from Tarren Mill. The word tonight is 'ashes'.", "Deception", 16, 20807, 20805, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back out of the hall.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 209 Ravenholdt's Man
def andron_hub():
    return [
        ("What does Ravenholdt want down here?", "", 0, 20902, 20902, "", ONCE),
        ("Then we want the same thing. Go about your business - I never saw you.", "", 0, 20903, 20903, "",
         need("ravenholdt", once=True)),
        ("(Show him the black coin you found.)", "", 0, 20904, 20904, "", need("found:ravenholdt_coin", once=True)),
        ("You're no Forsaken. I can see your breath.", "Insight", 15, 20905, 20906, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him in his corner.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 212 The Dreadlord's Offer
def dread_hub():
    return [
        ("(Watch him while he talks.)", "Insight", 15, 21202, 21203, "", ONCE),
        ("You'd turn on her the moment she fell - and on us after. Swear by your master. Swear by Balnazzar.",
         "Intimidation", 16, 21204, 21205, "", need("lies", once=True)),
        ("(Show him the letter you found, under a dreadlord's seal.)", "", 0, 21206, 21206, "",
         need("found:dreadlord_letter", once=True)),
        ("Agreed. Keep her guard from her door, and she's yours to mourn.", "Deception", 15, 21207, 21205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Refuse him, and go.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 214 The Census
def census_hub():
    return [
        ("(Read his ledger upside down.)", "Investigation", 14, 21402, 21403, "", ONCE),
        ("Your census is three hundred names short, Overseer. The Apothecarium took them. Does the queen know?",
         "Intimidation", 16, 21404, 21405, "", need("gaps", once=True)),
        ("(Hand him the stamped census page you found.)", "", 0, 21406, 21406, "",
         need("found:census_page", once=True)),
        ("Register us, then. Names, causes of death - we'll give you all of it.", "Deception", 15, 21407, 21405, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Decline to be counted, and go.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 217 The Mourners' Corner
def mourn_hub():
    return [
        ("Who are you mourning?", "", 0, 21702, 21702, "", ONCE),
        ("(Sit down with them, and listen.)", "", 0, 21703, 21703, "", need("mourning", once=True)),
        ("(Show them the locket you found.)", "", 0, 21704, 21704, "", need("found:human_locket", once=True)),
        ("(Tell them about Lordaeron as it is now - the towns, the fields, who still lives there.)", "Persuasion", 14,
         21705, 21706, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their candles.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 218 The New Plague
def plague_hub():
    return [
        ("(Look over the vats and the notes pinned beside them.)", "Perception", 15, 21802, 21803, "", ONCE),
        ("Your binding agent is wrong. This won't stop at the living - it'll rot every Forsaken it touches.",
         "Medicine", 16, 21804, 21805, "", need("flaw", once=True)),
        ("(Show him the page of the formula you found - in the queen's own hand.)", "", 0, 21806, 21806, "",
         need("found:plague_formula", once=True)),
        ("(Put your shoulder to the big vat and tip it into the drain.)", "Athletics", 16, 21807, 21805, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away from the vats.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 221 Sharlindra's Watch
def shar_hub():
    return [
        ("(Listen to her song.)", "Insight", 15, 22102, 22103, "", ONCE),
        ("(Take up the song where she left it - the second verse, the one about the river.)", "Performance", 15, 22104,
         22105, "", need("grief", once=True)),
        ("(Hold out the blue ribbon you found.)", "", 0, 22106, 22106, "", need("found:quel_thalas_ribbon", once=True)),
        ("(Stand in front of her wail, and don't step back.)", "Intimidation", 16, 22107, 22105, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her singing.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 206 Bethor's Balcony
    20601: ("A balcony over the Magic Quarter, rimed with frost. A gaunt figure in faded violet robes leans on the rail, "
            "looking down at nothing. The robes were Kirin Tor once; the man in them has been dead a long time. He "
            "speaks without turning round. / \"Living things. Here. How novel.\" Frost creeps out from his feet across "
            "the stones toward you. \"Bethor Iceshard. Late of Dalaran. Very late. What do you want?\"",
            bethor_hub(), {"speaker": 1}),
    20602: ("Among the frost on the balcony: a dried violet flower pressed under a stone, a cracked Kirin Tor brooch, a "
            "chalk outline on the wall that is - you look again - the skyline of Dalaran, drawn over and over, each "
            "one a little less sure than the last. He still remembers. He is trying very hard not to.",
            bethor_hub(), narr(sets="dalaran")),
    20603: ("Frost, a rail, a dead man in old robes. The cold is getting into your fingers.",
            bethor_hub(), narr(patience=-1)),
    20604: ("At the name, Bethor's shoulders go stiff. For a long moment there is only the drip of the canals below. "
            "\"He made me an archmage's apprentice,\" he says at last, very quietly. \"He died at the Violet Citadel, "
            "and I died in the street outside, and I came back and he didn't.\" The frost on the stones begins, slowly, "
            "to melt. \"Go on, then. Do whatever you came to do. I find I don't care to stop you.\" He turns back to "
            "his view, and when you look again the balcony is empty.",
            [("(Leave him his memories.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20605: ("\"Tiresome.\" The frost on the stones thickens, and climbs.",
            bethor_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    20606: ("He takes the little book as if it might bite. It's his own hand, from before: lecture notes, a list of "
            "books to borrow, a page of bad poetry about a girl in the Eventide quarter. Bethor reads the poem twice. "
            "Then he laughs - a cracked, dusty sound nobody has heard in this city for years. \"Terrible,\" he says. "
            "\"Truly terrible. Thank you.\" He tucks the book into his robe. \"Whatever you're here for - I didn't see "
            "you. I was reading.\"", [("(Let him read.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20607: ("You trade cantrips across the balcony the way apprentices once did in Dalaran's courtyards - a spark "
            "here, a shimmer of frost there, a flourish for style. Bethor's answers are sharp, and old-fashioned, and "
            "beautiful; yours hold. At the end he bows, stiffly, the full Kirin Tor bow nobody makes any more. "
            "\"{{Well cast, colleague|Not bad, for someone who swings things}},\" he says. \"I'd forgotten. Go on - I "
            "won't stand in your way.\"", [("(Return the bow.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20690: ("\"Enough.\" Bethor turns at last, and his eyes are two chips of blue ice. \"I'll add you to the view.\"",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 208 The Deathstalkers' Hall
    20801: ("A long hall in the Rogues' Quarter, hung with black cloth. Two agents in Deathstalker leathers stand by "
            "the practice dummies, hoods up, very still. Their captain, an executor with a long pale face, looks you "
            "over without hurry. / \"The living don't walk the Undercity, so you must be lost. Or very stupid. Executor "
            "Zygand. Speak, before my agents decide which.\"", stalker_hub(), {"speaker": 1}),
    20802: ("The agents keep their sleeves pulled down, but one of them reaches for a dagger and the cuff rides up: "
            "the dead grey skin of his wrist is blistered green, in neat rows, the way a needle leaves marks. Testing "
            "marks. The other one has them too, and scratches at them when she thinks nobody's looking. Whoever's been "
            "trying out new brews on the queen's own knives, it isn't the enemy.", stalker_hub(), narr(sets="scars")),
    20803: ("Two hooded agents, one executor, and a hall that smells of oil and steel.", stalker_hub(),
            narr(patience=-1)),
    20804: ("Zygand's eyes go to his agent's wrist, and stay there. The agent tugs his sleeve down - too late. \"The "
            "Apothecaries said it was a ward against the Scourge's plague,\" he mutters. \"Every week. Just a scratch.\" "
            "The executor is very quiet. Then he picks up his blades. \"The Master Apothecary and I are going to have a "
            "talk,\" he says, and goes out, and his agents go with him, and none of them look back at you at all.",
            [("(Let them go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20805: ("\"Wrong answer.\" The two agents step apart, to come at you from both sides.",
            stalker_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    20806: ("Zygand reads the orders through. They're the Apothecarium's, sealed and signed: 'Subjects for the third "
            "trial: Deathstalker Agents ...' and a list of names, and two of the names are standing behind him. He "
            "folds the paper very small. \"You'll forgive me,\" he says, in a voice like a closing door. \"I have "
            "business in the Apothecarium.\" He leaves, and his agents with him.",
            [("(Keep out of their way.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20807: ("The executor studies you for a long, cold moment. \"Ashes,\" he says. \"Tarren Mill always did send odd "
            "ones.\" He waves his agents off. \"The queen keeps no audience before the late bell. Don't touch anything "
            "in the Apothecarium, and don't let the Overseer count you.\" He goes back to his dummies.",
            [("(Nod, and go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20890: ("\"Enough talk.\" Zygand's blades are out. \"Make it quick - the queen dislikes a mess.\"",
            [("Here they come.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 209 Ravenholdt's Man
    20901: ("A shadowed corner by the Apothecarium's doors. A man in dark leathers sits on the steps, "
            "sharpening a knife, a black feather in his hat. He's grey-faced like the Forsaken - but the grey is "
            "powder, and it's starting to streak. / \"Well. Two people in this city who aren't dead.\" He doesn't stop "
            "sharpening. \"Andron Gant. Let's not make each other's lives difficult.\"", andron_hub(), {"speaker": 1}),
    20902: ("\"What everybody wants. Knowing things.\" He tests the knife's edge on his thumb. \"Ravenholdt likes to "
            "know what the Apothecaries are brewing before they pour it into somebody's well. Whoever's well it is. "
            "We're not particular about kingdoms, only about not being surprised.\" He shrugs. \"You're here for the "
            "same thing, near enough. I can tell by the way you keep looking at those doors.\"",
            andron_hub(), {"speaker": 1, "sets": "ravenholdt"}),
    20903: ("\"Now that,\" says Andron Gant, \"is the most sensible thing anyone's said to me in a month.\" He sheathes "
            "the knife, pulls his hood down over the streaking powder, and gets up. \"The Apothecaries keep their notes "
            "pinned up by the vats, if you're the reading sort. Good luck. I'll tell Ravenholdt you were polite.\" "
            "He's gone through the Apothecarium's doors before you can answer.", [("(Watch him go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    20904: ("He looks at the coin - black, with a raven stamped on both faces - and then at you, with new respect. "
            "\"Where did you get that?\" Then: \"No. Don't tell me. If you've got one, somebody in Ravenholdt thought "
            "you were worth one.\" He gets up and bows, very slightly. \"Then I'm off. Mind the Master Apothecary - he "
            "bites.\"", [("(Pocket the coin.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20905: ("He stops sharpening. \"Sharp eyes.\" A pause. \"So: you could shout. I could put this knife in you. Or we "
            "could both go on not being noticed, which I find is the healthiest thing in this city.\" He stands, slow "
            "and careful, hands open. \"I'll take that as a yes.\" He backs into the shadows by the doors, and is "
            "gone.", [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    20906: ("\"Something on your mind?\" The knife has stopped moving. He's watching your hands.",
            andron_hub(), {"speaker": 1, "patience": -1}),
    20990: ("\"Shame.\" He's up and moving before you see him rise. \"I did like you.\"",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": RUDE}),

    # ------------------------------------------------------------------ 212 The Dreadlord's Offer
    21201: ("A chamber off the War Quarter, too warm for the Undercity. A dreadlord fills it: tall, bat-winged, "
            "horned, his hooves clicking on the stone as he paces. He stops when he sees you, and smiles with far too "
            "many teeth. / \"Visitors! The living, in my lady's city.\" A bow, beautifully done. \"Varimathras, at your "
            "service. And I do mean that. I think you and I want the same thing - for once.\"", dread_hub(),
            {"speaker": 1}),
    21202: ("He talks beautifully about the queen's cruelty, about the chains she put on him, about freedom. He never "
            "once says what he would do with it. And every time he speaks her name, his claws curl - not in fear. In "
            "appetite. Whatever he offers you, he means to take the city when she falls, and the people who helped him "
            "will be the first loose end.", dread_hub(), narr(sets="lies")),
    21203: ("A dreadlord, smiling. You can't read him at all, and he knows it.", dread_hub(), narr(patience=-1)),
    21204: ("At the name the smile falters - the first honest thing his face has done. \"You know a great deal for a "
            "mortal,\" he says softly. \"Very well. I swear nothing. But I find I have urgent business in the War "
            "Quarter tonight, and the Dreadguard will be wherever I tell them. She'll have nobody at her door.\" He "
            "bows again, and the shadows in the corner swallow him.", [("(Let him go.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    21205: ("\"How disappointing.\" Varimathras stops pacing, and the air in the chamber gets very hot.",
            dread_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    21206: ("He reads the letter, and every line of him goes still. It's in his own hand, addressed to his brother "
            "Balnazzar, laying out exactly how he means to betray the queen - and who to. \"Where did you -\" He stops. "
            "\"No matter. If she sees this, I burn.\" He holds out a claw, and you don't give it to him. After a moment "
            "he laughs. \"Very well. I will be elsewhere tonight. So will her guard. Keep that letter somewhere safe, "
            "little mortal.\" He's gone in a swirl of shadow.", [("(Keep the letter.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    21207: ("\"Splendid.\" He actually claps. \"I knew we'd understand each other. The Dreadguard will find themselves "
            "very busy in the War Quarter tonight, and my lady will find her doors unwatched. Do try to win.\" He bows "
            "you out, and when you glance back the chamber is empty and smells of brimstone.",
            [("(Leave, quickly.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21290: ("\"No? Then you are simply in the way.\" Varimathras spreads his wings, and the chamber fills with them.",
            [("Here he comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 214 The Census
    21401: ("A desk on the bank ring, buried in ledgers. Behind it a fussy little Forsaken in a tall collar dips his "
            "quill and looks up. / \"Name? Date of death? Cause?\" He peers at you. \"Hm. Not dead. Most irregular. "
            "Royal Overseer Bauhaus, Undercity Census. Everyone in the city is counted. Everyone.\" His quill hovers. "
            "\"So. Name?\"", census_hub(), {"speaker": 1}),
    21402: ("You read the open page upside down while he fusses with his ink. Name after name, with dates of death and "
            "trades - and through a third of them, a neat red line, and in the margin the same note again and again: "
            "'requisitioned, Apothecarium'. Whole streets of the city have been crossed off and handed to the "
            "Apothecaries. The Overseer has been very careful not to wonder why.", census_hub(), narr(sets="gaps")),
    21403: ("Ledgers, ink, and an Overseer who would very much like your name.", census_hub(), narr(patience=-1)),
    21404: ("Bauhaus goes, if it's possible, paler. \"Those were - the Master Apothecary assured me - royal "
            "authority -\" He looks at the red lines as if seeing them for the first time. \"Three hundred and "
            "twelve,\" he whispers. \"I counted them. I counted every one.\" He gathers his ledgers to his chest. \"I "
            "must - the queen must see the totals. Excuse me.\" He scurries away without counting you at all.",
            [("(Let him go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21405: ("\"Irregular,\" he snaps. \"Most irregular. Guards!\"", census_hub(),
            {"speaker": 1, "emote": EXCLAIM, "patience": -1}),
    21406: ("He takes the page, adjusts his spectacles, and reads. It's a census entry, filled in, stamped with his own "
            "seal: two citizens of the Undercity, in good standing, deceased. Your descriptions are a little vague. "
            "\"Well,\" he says, \"well, why didn't you say you were already counted?\" He files it with a happy little "
            "sigh. \"Carry on, citizens. Mind the canals.\"", [("(Carry on.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    21407: ("You give him names - not your own - and dates of death, and causes, the more gruesome the better. "
            "\"Eaten by a ghoul,\" he murmurs happily, writing. \"Very good. Very regular.\" He stamps the page with a "
            "flourish. \"Welcome to the Undercity, citizens. Do try not to breathe where people can see.\" He goes back "
            "to his ledgers, and forgets you.", [("(Go, before he notices.)", "", 0, PEACE, PEACE, "")],
            narr(leaves="0")),
    21490: ("\"Uncountable!\" the Overseer shrieks. \"Uncountable! Someone deal with these!\"",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": EXCLAIM}),

    # ------------------------------------------------------------------ 217 The Mourners' Corner
    21701: ("A quiet corner of the lower ring, out of the way. Three Forsaken sit on the steps around a little row of "
            "candle stubs: a woman in a mended dress, a big man with a shovel across his knees, an old man leaning on a "
            "cane. They look up when you come, but nobody reaches for a weapon. / \"You're alive,\" the woman says, "
            "wondering. \"Oh. Oh, come and sit. We won't bite. We're not that sort.\"", mourn_hub(), {"speaker": 1}),
    21702: ("\"Ourselves,\" says the old man simply. \"Who we were.\" The woman nods. \"I was a schoolmistress in "
            "Andorhal. Davitt dug the graves at Brill - and then, well.\" The big man smiles, embarrassed. \"Reginald "
            "kept the lamps on the Lordaeron road. We come here and light a candle for the people we were. Nobody else "
            "will. The queen says we should forget them. We're not very good at forgetting.\"",
            mourn_hub(), {"speaker": 1, "sets": "mourning"}),
    21703: ("You sit on the cold step and let them talk. About Andorhal's school, and the smell of turned earth at "
            "Brill, and the lamps going on one by one along the road at dusk. About people whose names nobody else "
            "remembers. When the candles gutter, the woman takes your hand in her cold one. \"Thank you,\" she says. "
            "\"We'll not say we saw you. Go carefully.\" They blow out the candles, and go.",
            [("(Say goodbye.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21704: ("The woman takes the locket, and opens it, and makes a small sound. Inside are two little painted faces: a "
            "young woman in a schoolmistress's collar, and a girl. \"That's me,\" she says. \"That was me. And that's "
            "my -\" She can't finish. The two men put their arms round her. When she looks up, her dead face is "
            "somehow wet. \"Go,\" she says. \"Go and do whatever you came for. You've done enough for us.\"",
            [("(Leave them together.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21705: ("You tell them: the fields around Andorhal are wild now, but the farmhouses still stand; the Argent Dawn "
            "keeps the road at Light's Hope; somewhere a schoolhouse has living children in it again. They listen like "
            "people hearing about a country they once visited. \"Then it's not all gone,\" the old man says at last. "
            "\"Good. That's good.\" They blow out their candles, one by one, and go home.",
            [("(Watch them go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21706: ("They listen politely, but your words go past them. The candles burn down.",
            mourn_hub(), narr(patience=-1)),
    21790: ("\"You're like the rest of them,\" the big man says heavily, and stands, and the shovel comes up.",
            [("Defend yourself.", "", 0, FIGHT, FIGHT, "")], {"speaker": 2, "emote": NO}),

    # ------------------------------------------------------------------ 218 The New Plague
    21801: ("The lowest hall of the Apothecarium, green-lit and stinking. Great copper vats bubble along the walls. A "
            "hunched Forsaken in a stained leather apron looks up from a flask; two assistants freeze at their stations. "
            "/ \"The living! In my Apothecarium!\" Master Apothecary Faranell sets the flask down, very gently. \"Do "
            "you know, I was just wishing for fresh subjects. Don't touch the vats, there's a dear. They're nearly "
            "ready.\"", plague_hub(), {"speaker": 1}),
    21802: ("The notes are pinned up beside the vats, the way a cook pins a recipe. You read the formula over Zinge's "
            "shoulder: the plague itself, and a binding agent to stop it spreading where it isn't wanted. Except the "
            "binding agent is wrong - a step copied out of order. As written, this plague would spread to the dead as "
            "happily as the living. Nobody in this room has noticed.", plague_hub(), narr(sets="flaw")),
    21803: ("Vats, flasks, and three Apothecaries watching your every move.", plague_hub(), narr(patience=-1)),
    21804: ("You walk him through it, step by step: the binding agent, the order it's mixed in, what it would do to "
            "Forsaken flesh. Faranell snatches the notes off the wall, reads, re-reads. \"Zinge,\" he says, in a "
            "terrible voice. \"Zinge, you copied this.\" The assistant backs away. Faranell turns to the vats. \"It "
            "would have eaten us,\" he whispers. \"The whole city.\" He pulls a lever, and with a great gurgle the vats "
            "empty into the drains. \"Get out,\" he says, not looking at you. \"Get out. I have work to start again.\"",
            [("(Get out.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21805: ("\"Subjects,\" Faranell says pleasantly, \"do not argue.\" His assistants reach for their flasks.",
            plague_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    21806: ("Faranell reads the page, and his hands begin to shake. It's in the queen's own elegant hand: her orders "
            "for the plague, once it's done. Stormwind first. Then the Forsaken who argue with her. Then - she isn't "
            "particular - anyone she finds tiresome. His name is on the list. Faranell sits down heavily on an upturned "
            "crate. \"I'm going to need some time to think,\" he says at last. He pulls the lever that empties the vats, "
            "and doesn't watch them drain.", [("(Leave him thinking.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21807: ("You set your shoulder against the biggest vat and heave. It rocks, groans on its stand - and goes over, a "
            "green tide sloshing across the floor and gurgling away down the drain. Months of work, gone. Faranell "
            "stares at it. His assistants stare at him. \"That,\" he says faintly, \"was the only batch.\" They flee "
            "up the stair before you can turn round, and he goes after them, shrieking.",
            [("(Wipe your hands.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    21890: ("\"Enough.\" Faranell uncorks a flask, and the smell alone makes your eyes stream. \"Hold them still.\"",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 221 Sharlindra's Watch
    22101: ("A dark arch on the way into the Royal Quarter. Something pale drifts there, a hand's breadth off the "
            "ground: a banshee, long hair floating as if under water, singing in Thalassian - a slow, sad song, "
            "beautiful and horrible at once. The song stops when she sees you. / \"Living,\" she breathes. \"Do you "
            "know how long it has been since I saw living eyes? Sharlindra, of the queen's household. Why have you "
            "come to make me sing louder?\"", shar_hub(), {"speaker": 1}),
    22102: ("You listen while she sings it again, and catch some of the words: a river, a summer, a city of white "
            "towers, a girl who swam in the river and wanted to be a ranger when she grew up. She isn't singing for "
            "the queen. She's singing for that girl, and she breaks off every time before the second verse, as if she "
            "can't bear to reach it.", shar_hub(), narr(sets="grief")),
    22103: ("A banshee, a song in a language you don't know, and a cold that goes into your bones.", shar_hub(),
            narr(patience=-1)),
    22104: ("You take up the second verse - the river in autumn, the girl grown up and gone to the rangers, the white "
            "towers waiting for her to come home. Your voice is rough and the tune is half-guessed. Sharlindra sings "
            "with you, and then, quietly, without you, all the way to the end, for the first time in years. When she's "
            "done she is very faint. \"Thank you,\" she says. \"I can rest now, I think.\" She fades into the dark of "
            "the arch.", [("(Let her rest.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22105: ("Her song rises to a shriek, and the stones crack with frost.", shar_hub(),
            {"speaker": 1, "emote": NO, "patience": -1}),
    22106: ("It's a ranger's ribbon, the blue of Quel'Thalas, faded nearly white - the kind the Farstriders tied in "
            "their hair. Sharlindra reaches for it with fingers that can't quite hold anything, and it passes through "
            "them. She doesn't seem to mind. \"I had one like that,\" she says. \"Before.\" She looks at you for a long "
            "time. \"The queen is through there. I won't call her. Go, before I remember I should.\" She drifts away "
            "into the dark.", [("(Go.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22107: ("She wails, and it's like being hit by a winter storm, and you stand there and take it - and don't step "
            "back. When the scream finally dies she's looking at you with something like respect. \"The queen stood "
            "like that once,\" she says, \"at the gates of Silvermoon.\" She drifts aside. \"Go on, then. Let's see if "
            "you stand in front of her.\"", [("(Go on.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    22190: ("\"Then join the song.\" Sharlindra's mouth opens far too wide.",
            [("Here it comes.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 20901, wager("A gentleman's wager, Gant. One hand. I win, we never met.", "cards", 2000, 20971, 20972))
DIALOGUE.update({
    20971: ('Gant turns your cards over himself, slowly, and nods. "Clean. I\'d have bet my feather on a marked deck." He sheathes the knife. "We never met."', [
        ("(Leave him to his corner.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": BOW}),
    20972: ('"House rules - Ravenholdt\'s house." He fans your silver like a hand of cards. "Now. What else have you got that I want?"', [
        pay('(Buy his silence.)', 2000, SOUR),
        wager('Double or nothing.', "cards", 2500, 20971, 20973, ONCE),
        ('My blade, if you want it.', "", 0, FIGHT, FIGHT, ""),
        ('(Walk away, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    20973: ('"You\'d be a fine mark, if you weren\'t such a poor one." The knife stops moving. "Silence costs. Pay it."', [
        pay('(Buy his silence.)', 2000, SOUR),
        ('No.', "", 0, FIGHT, FIGHT, ""),
        ('(Walk away.)', "", 0, END, END, ""),
    ], {"emote": RUDE}),
})


# ---- the story: the Drums of War (tools/story.py, thread "drums")
from dialogue_defs import story_on as _story  # noqa: E402
_story(DIALOGUE, 21804, "plague_stopped,rep:horde+1")
_story(DIALOGUE, 21806, "plague_doubt,plague_stopped")
_story(DIALOGUE, 21807, "plague_stopped,rep:horde-1")
_story(DIALOGUE, 21204, "dreadlord_away")
_story(DIALOGUE, 21206, "dreadlord_leashed")
_story(DIALOGUE, 21207, "dreadlord_deal,lean-1")


# ---- the story: the Drums of War, continued (tools/story.py)
from dialogue_defs import PEACE as _P27, add_to_hub as _hub27, need as _need27, story_on as _story27  # noqa: E402
_story27(DIALOGUE, 20804, "deathstalkers_know,rep:horde+1")
_story27(DIALOGUE, 20806, "deathstalkers_know,rep:horde+1")
_hub27(DIALOGUE, 21801, ("Executor Zygand has read your list of subjects, Master Apothecary. I believe he's on the stair.",
                         "", 0, 21808, 21808, "", _need27("story:deathstalkers_know", once=True)))
DIALOGUE.update({
    21808: ("Faranell's hands stop over the flask. He hears it before you do: boots on the stair, a lot of them, and "
            "the soft sound of blades being drawn. / \"Zinge,\" he says, without looking round. \"The drains. All of "
            "it. Now.\" The assistants are already at the vats. By the time the Deathstalkers come through the door, "
            "months of work are gurgling away under the city, and the Master Apothecary is standing in a green puddle "
            "with his hands open and empty.", [
        ("(Leave them to talk.)", "", 0, _P27, _P27, ""),
    ], {"speaker": 0, "story": "plague_stopped,zygand_at_vats"}),
})


# ======================================================================================================================
# The dilemmas.
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, NO, ONCE, PEACE, POINT, QUESTION, ROAR,  # noqa: E402
                           RUDE, SHY, SOUR, TALK, YES, need, story_on)

assert 21901 not in DIALOGUE
SETTINGS.update({219: {"patience": 3, "snap": 21990, "meter": "His Patience"}})
START.update({219: (21901, "The cages stand open. The bench is cleared, and the ledgers are gone.")})


def cages_hub():
    return [
        ("What are you testing?", "", 0, 21902, 21902, "", ONCE),
        ("(Look at the subjects' sores.)", "Medicine", 13, 21903, 21904, "", ONCE),
        ("(Read the ledgers on his bench.)", "Investigation", 12, 21905, 21904, "", ONCE),
        ("Ask for volunteers. Pay them. Tell them the truth.", "Persuasion", 13, 21906, 21904, "",
         need("ledger", once=True)),
        ("Open the cages. Now.", "Intimidation", 14, 21907, 21904, "", ONCE),
        ("Then finish it. If it saves a kingdom, finish it.", "", 0, 21908, 21908, "", need("ledger", once=True)),
        ("This isn't a cure. You're making a better plague.", "", 0, 21909, 21909, "", need("weapon", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave him to his work.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    21901: ("Twelve cages along a dripping wall, and in them the living: Scarlet zealots, a farmer, a Gilnean woman and "
            "her son. At a bench of glassware an apothecary in a stained apron turns, a dripping syringe in his bone "
            "fingers, and behind him something vast and stitched shifts its weight. \"A visitor. Good. You can be a "
            "witness to history. This batch may protect every living soul in Lordaeron from the plague. Or it kills "
            "these twelve. Twelve, against millions.\"", cages_hub(), {"emote": TALK}),
    21902: ('"An inoculation. The living die of the plague, and the Queen has living allies she would rather keep. So: '
            'a weakened strain, a resistance, a test." He taps the syringe. "Living tissue is the only honest test. '
            'Animals lie. Volunteers lie about their health. These cannot lie."', cages_hub(), {"sets": "inoculation"}),
    21903: ("The sores are in the wrong places. A weakened strain would raise a mild rash on the arm where it went in; "
            "these are spreading from the lungs. The farmer is coughing blood. Whatever this is, it isn't making them "
            "resistant to anything.", cages_hub(), {"speaker": 0, "sets": "weapon"}),
    21904: ('"Mm." The apothecary returns to his glassware. Behind him the monstrosity shifts and drips.', cages_hub(),
            {"patience": -1}),
    21905: ("The ledgers are meticulous. Batch one: all subjects dead. Batch four: two survived the fever and never caught "
            "the plague after, in a cellar full of it. Batch seven, the one in his syringe, is a refinement of four. "
            "It might really work. It might really save thousands. And forty-one people are already dead in these "
            "pages getting this far.", cages_hub(), {"speaker": 0, "sets": "ledger"}),
    21906: ('He laughs - a dry, rattling sound. Then he looks at the ledger in your hand, and at batch four, and stops '
            'laughing. "...Volunteers. Paid. Told." He writes something down. "Slower. Much slower. But the Queen did '
            'say living allies." He unlocks the woman and her son, and the farmer. "These three may go. The zealots '
            'volunteered for nothing; they stay."', [("(That will have to do.)", "", 0, PEACE, PEACE, "")],
            {"emote": TALK}),
    21907: ("Something in your voice makes the monstrosity stop shifting. The apothecary looks at it, then at you, and "
            "very slowly sets down the syringe and takes the keys from his apron. \"Batch seven will be delayed a year,\" "
            "he says, unlocking the cages. \"Remember that, when the plague comes north.\"",
            [("(Open them all.)", "", 0, PEACE, PEACE, "")], {"emote": NO}),
    21908: ("He inclines his head, almost respectfully. \"A witness with a head on their shoulders.\" He turns to the "
            "first cage. You make yourself watch. You make yourself stay until it's done, because if it works, you'll "
            "want to have been sure.", [("(Leave.)", "", 0, PEACE, PEACE, "")], {"emote": BOW}),
    21909: ('The apothecary sets down the syringe. "...Clever. The Queen\'s allies are not the only ones who will want '
            'this, when it is finished." He doesn\'t raise his voice. He doesn\'t need to. The monstrosity comes forward.',
            [("(Then it ends here.)", "", 0, FIGHT, FIGHT, "")], {"emote": RUDE}),
    21990: ('"Enough interruptions." The apothecary nods to the stitched thing behind him. "Subject thirteen."',
            [("(Fight.)", "", 0, FIGHT, FIGHT, "")], {"emote": POINT}),
})
story_on(DIALOGUE, 21906, "lean+1")                             # volunteers, paid and told
story_on(DIALOGUE, 21907, "lean+1")                             # every cage opened
story_on(DIALOGUE, 21908, "lean-2")                             # twelve against millions


# ---- the quests (tools/quests_undercity.py): how each scene ended, for the Journal
story_on(DIALOGUE, 20604, "bethor_let_be")
story_on(DIALOGUE, 20606, "bethor_reads")
story_on(DIALOGUE, 20607, "bethor_bowed")
story_on(DIALOGUE, 20807, "zygand_fooled")
story_on(DIALOGUE, 20903, "gant_allied")
story_on(DIALOGUE, 20904, "gant_coin")
story_on(DIALOGUE, 20905, "gant_slipped")
story_on(DIALOGUE, 20971, "gant_wager")
story_on(DIALOGUE, 21404, "bauhaus_totals")
story_on(DIALOGUE, 21406, "census_filed")
story_on(DIALOGUE, 21407, "census_counted")
story_on(DIALOGUE, 21703, "mourners_heard")
story_on(DIALOGUE, 21704, "locket_home")
story_on(DIALOGUE, 21705, "mourners_told")
story_on(DIALOGUE, 21906, "cages_volunteers")
story_on(DIALOGUE, 21907, "cages_opened")
story_on(DIALOGUE, 21908, "cages_finished")
story_on(DIALOGUE, 22104, "sharlindra_rests")
story_on(DIALOGUE, 22106, "ribbon_given")
story_on(DIALOGUE, 22107, "sharlindra_stood")
story_on(DIALOGUE, 21804, "plague_flawed")
story_on(DIALOGUE, 21807, "vats_tipped")
