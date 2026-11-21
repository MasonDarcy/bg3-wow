"""Arathi Highlands' conversations (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

 75 The Witch Doctor's Circle   a Witherbark witch doctor hexing a captured farmhand's shadow (talk)
 77 The Boulderfist Outpost     ogres playing "throw the kobold", and arguing about who is boss (talk)
 78 Or'Kalar                    the ogre lord of Boulderfist Hall, taking lessons in cleverness from the Syndicate (talk)
 79 Highwaymen at Northfold     Syndicate bandits robbing a farmer's cart on the road (talk)
 81 The Syndicate Magus         a Syndicate sorceress breaking a Stromgarde ward to get at a family vault (talk)
 82 The Drywhisker Dig          kobolds who've dug into an old dwarven hall and are terrified of its "voice" (talk)
 85 The Cresting Exile          a water elemental bound in a failing circle, begging to be let go (talk; free way out)
Treats in tools/treats_arathi.py feed in as "found:<flag>" clues: fetish (75), tin_crown (77), syndicate_letter (78),
wanted_poster (79), trollbane_signet (81), echo_horn (82), binding_rune (85).
  80 Looters of Stromgarde  a ward on a chapel full of refugees, and the man who knows the word (talk)
  84 The Burning Exiles     two bound fires: one wants to go out, one doesn't (talk)
"""
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, ROAR, RUDE,
                           SHY, YES, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    75: {"patience": 2, "snap": 7590},
    77: {"patience": 3, "snap": 7790},
    78: {"patience": 3, "snap": 7890, "meter": "Patience"},
    79: {"patience": 2, "snap": 7990},
    81: {"patience": 2, "snap": 8190},
    82: {"patience": 3, "snap": 8290, "meter": "Nerve"},
    85: {"patience": 3, "snap": 8590, "meter": "Strain"},
}
START = {
    75: (7501, "A ring of scorched stones and a burned-out fire. Nobody is chanting here now."),
    77: (7701, "A trampled ring of dirt where the ogres played. The kobold is long gone."),
    78: (7801, "Boulderfist Hall is quiet. The great chair at the end of it is empty."),
    79: (7901, "Wheel ruts, and a farmer's hat in the ditch, and nothing else on the road."),
    81: (8101, "The vault door stands as the Trollbanes left it, the ward bright and whole."),
    82: (8201, "The tunnel mouth is quiet. Somewhere far down it, something hums to itself."),
    85: (8501, "The circle is cracked and dry. Whatever it held has gone back to the sea."),
}


# ------------------------------------------------------------------ 75 The Witch Doctor's Circle
def circle_hub():
    return [
        ("(Watch the ritual from the edge of the firelight.)", "", 0, 7502, 7502, "", ONCE),
        ("(Kick the burning bundle out of the circle.)", "Acrobatics", 14, 7503, 7504, "", need("shadow", once=True)),
        ("Your loa is not listening, Vol'mun. Mine is.", "Religion", 14, 7505, 7504, "", ONCE),
        ("(Hold up the Witherbark fetish you found - and snap it.)", "", 0, 7506, 7506, "", need("found:fetish", once=True)),
        ("(Put a bolt of fire through the bundle on the stones.)", "", 0, 7503, 7503, "spell:Fire Bolt"),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away into the dark.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 77 The Boulderfist Outpost
def outpost_hub():
    return [
        ("Who's the boss here?", "", 0, 7702, 7702, "", ONCE),
        ("Put the kobold down. You're doing it wrong.", "Persuasion", 14, 7703, 7704, "", ONCE),
        ("(To the small ogre.) He calls YOU boss behind your back.", "Deception", 14, 7705, 7704, "",
         need("two_bosses", once=True)),
        ("(Crown yourself with the tin crown you found.)", "", 0, 7706, 7706, "", need("found:tin_crown", once=True)),
        ("(Catch the kobold the next time they throw it.)", "Athletics", 15, 7707, 7704, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their game.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 78 Or'Kalar
def hall_hub():
    return [
        ("Why does an ogre lord need a tutor?", "", 0, 7802, 7802, "", ONCE),
        ("A riddle, then. If you're so clever.", "Performance", 14, 7803, 7804, "", ONCE),
        ("Your tutor is selling you to Stromgarde. Ask him what's in his pockets.", "Insight", 15, 7805, 7804, "",
         need("tutor", once=True)),
        ("(Hand Or'Kalar the Syndicate letter you found.)", "", 0, 7806, 7806, "", need("found:syndicate_letter", once=True)),
        ("The clever thing is not to fight me. Ask your teacher what that's called.", "Intimidation", 16, 7807, 7804, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Bow, and leave the hall.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 79 Highwaymen at Northfold
def road_hub():
    return [
        ("(Size them up.)", "Insight", 12, 7902, 7903, "", ONCE),
        ("Refuge Pointe has riders on this road. Listen - that's them now.", "Deception", 14, 7904, 7905, "", ONCE),
        ("(To the hired sword.) You've not been paid, have you?", "Persuasion", 13, 7906, 7905, "",
         need("unpaid", once=True)),
        ("(Unroll the wanted poster you found - with the leader's face on it.)", "", 0, 7907, 7907, "",
         need("found:wanted_poster", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk on by.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 81 The Syndicate Magus
def vault_hub():
    return [
        ("(Study the ward she's working on.)", "Arcana", 13, 8102, 8103, "", ONCE),
        ("Stop. That ward is keyed to Trollbane blood - break it wrong and it takes the hill with it.", "Deception", 15,
         8104, 8105, "", ONCE),
        ("(Lay the Trollbane signet ring on the ward.)", "", 0, 8106, 8106, "", need("found:trollbane_signet", once=True)),
        ("The Syndicate is finished in Arathi. You can be finished with it.", "Persuasion", 15, 8107, 8105, "",
         need("weary", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave her to it.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 82 The Drywhisker Dig
def dig_hub():
    return [
        ("(Listen down the tunnel.)", "", 0, 8202, 8202, "", ONCE),
        ("It's only an echo. Listen.", "Persuasion", 13, 8203, 8204, "", need("echo", once=True)),
        ("THE VOICE SAYS: LEAVE. (Boom it down the tunnel.)", "Deception", 14, 8205, 8204, "", ONCE),
        ("(Blow the dwarven horn you found down the shaft.)", "", 0, 8206, 8206, "", need("found:echo_horn", once=True)),
        ("You want the candles? Here. Take mine and go.", "", 0, 8207, 8207, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to the dark.", "", 0, END, END, ""),
    ]


# ------------------------------------------------------------------ 85 The Cresting Exile
def binding_hub():
    return [
        ("Who bound you?", "", 0, 8502, 8502, "", ONCE),
        ("(Scuff out the last unbroken rune in the circle.)", "", 0, 8503, 8503, "", need("unbound", once=True)),
        ("(Mend the circle and bind it tighter.)", "Arcana", 16, 8504, 8505, "", ONCE),
        ("(Set the binding-rune you found in the circle's gap.)", "", 0, 8506, 8506, "", need("found:binding_rune", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave it in its circle.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 75 The Witch Doctor's Circle
    7501: ("A troll in a mask of bark and feathers dances round a fire inside a ring of stones, rattling a gourd. Two "
           "warriors watch the hills. On the flat stone in the middle of the circle lies a little bundle of straw and "
           "cloth, and a lock of fair human hair is tied round its neck. / \"Closer, closer, little farmer. Your shadow is "
           "mine now - and soon de rest of you will come walking after it.\"", circle_hub(), {"speaker": 1}),
    7502: ("The bundle on the stone is a doll, and the hair on it belongs to somebody at the Dabyrie farm. Every time "
           "the witch doctor rattles his gourd, the doll's shadow stretches toward him across the stones - further than "
           "the firelight could throw it. Break the doll's place in the circle and whatever he's pulling on comes loose. "
           "The warriors keep their eyes on the hills, not on the stone.", circle_hub(), narr(sets="shadow")),
    7503: ("The doll goes tumbling out of the ring in a spray of sparks. The fire gutters blue, then out. Somewhere far "
           "off across the farmland, a dog starts barking. The witch doctor stares at the empty stone - and his warriors "
           "stare at him, and back away, making signs against bad luck. He shrieks at them, and they run, and after a "
           "moment he runs too.",
           [("Not tonight, Vol'mun.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7504: ("The witch doctor stops dancing. \"You,\" he says, pointing the gourd. \"De loa want a second shadow.\"",
           circle_hub(), {"speaker": 1, "emote": POINT, "patience": -1}),
    7505: ("You speak, and the fire leans away from you. The warriors feel it; one of them takes a step back. Vol'mun "
           "laughs - and keeps laughing a moment too long. \"...Dis is not your loa's circle,\" he says, but the gourd is "
           "still, and the shadow on the stones has stopped stretching. He snatches up the doll and slips off into the "
           "dark, and the warriors are glad to follow.",
           [("Mine was listening.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    7506: ("He sees what you're holding before you snap it - his own fetish, the one that marks him as Witherbark's "
           "doctor - and he screams. The crack of the wood goes through the circle like a dropped plate. The fire dies. "
           "The doll on the stone is just straw. The warriors look at Vol'mun, and for the first time they look at him "
           "the way you'd look at a man who has been robbed of everything. He goes without a word.",
           [("(Toss the pieces in the fire.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7590: ("\"Enough.\" Vol'mun throws a fistful of powder in the fire and it flares green. \"Take it!\"",
           [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 77 The Boulderfist Outpost
    7701: ("Three ogres stand in a triangle outside a stockade of sharpened logs, throwing a kobold between them. The "
           "kobold is shrieking. The ogres are having a lovely time. The biggest one sees you and stops, with the kobold "
           "held upside down by one leg. / \"Little one want to play?\"", outpost_hub(), {"speaker": 1, "emote": LAUGH}),
    7702: ("\"ME boss,\" says the biggest one, at once. \"Me boss,\" says the next biggest, a moment later - and then "
           "they both look at each other, and the third ogre looks very carefully at the sky. Clearly this has come up "
           "before, and never been settled.", outpost_hub(), narr(sets="two_bosses")),
    7703: ("\"Wrong?\" The biggest ogre looks at the kobold, then at you. \"How is wrong?\" You explain that a kobold "
           "thrown *underhand* goes much further. They try it. It does. The kobold sails over the stockade, lands in a "
           "bush, and is never seen again - and the ogres are so impressed with this new game that they follow it into "
           "the hills to find another one.",
           [("Have fun.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7704: ("The biggest ogre drops the kobold on its head. \"Little one is not funny.\"",
           outpost_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    7705: ("The second ogre's face goes slowly purple. \"...You say WHAT?\" The biggest ogre opens his mouth to deny "
           "it, and is hit with a club before he gets there. The kobold scrambles away while they roll in the dirt, and "
           "the third ogre, very sensibly, sits down to watch. It is still going on when you are out of sight.",
           [("Settle it, lads.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7706: ("You set the tin crown on your head. All three ogres go perfectly still. They do not know what a crown is "
           "for, exactly, but they know who wears one: the boss of bosses. The biggest one puts the kobold down very "
           "gently, and pats it on the head. Then all three bow - badly - and back away into the stockade.",
           [("(Keep the crown on. It suits you.)", "", 0, PEACE, PEACE, "")], N),
    7707: ("The kobold flies. You leap, and catch it out of the air, and land, and set it on its feet. The kobold runs. "
           "The ogres stare at you with new respect - and then, slowly, at each other. \"Little one... good at game,\" "
           "says the biggest. \"Better than ME.\" The second ogre snorts. Clearly the question of who is boss has just "
           "got more complicated.", outpost_hub(), {"speaker": 1, "emote": YES, "sets": "two_bosses"}),
    7790: ("\"New game,\" says the biggest ogre, and drops the kobold. \"Throw little one.\"",
           [("Try it.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 78 Or'Kalar
    7801: ("At the end of Boulderfist Hall, on a chair made from a cart, sits the biggest ogre you have ever seen, with "
           "a slate in one hand and a stub of chalk in the other. A shaman and a guard stand either side of him. He "
           "looks up from his sums - they are wrong - and fixes you with one small, clever eye. / \"Or'Kalar is learning "
           "to be smart. You are interrupting the learning.\"", hall_hub(), {"speaker": 1}),
    7802: ("\"Ogres are strong,\" says Or'Kalar. \"Humans are weak and they have castles. Or'Kalar wants to know why. So "
           "the Syndicate man comes and teaches Or'Kalar to count, and to read, and Or'Kalar gives him gold and lets his "
           "men walk past the hall.\" He holds up the slate proudly. You notice the tutor isn't here. You notice, too, "
           "that the gold went one way and the lessons don't seem to be going anywhere.", hall_hub(),
           narr(sets="tutor", speaker=1)),
    7803: ("You give him one: what has a neck and no head, two arms and no hands? He thinks about it for a very long "
           "time. The guard thinks about it. The shaman thinks about it. Then Or'Kalar's face splits into a huge grin "
           "and he roars \"SHIRT!\" and bangs the slate on the arm of the chair. \"Or'Kalar IS smart. The teacher says "
           "so. The teacher says so every time Or'Kalar pays him.\" He says it proudly. You notice that the teacher "
           "isn't here.", hall_hub(), {"speaker": 1, "emote": LAUGH, "sets": "tutor"}),
    7804: ("Or'Kalar puts down the chalk. \"Or'Kalar is learning that some little ones talk too much.\"",
           hall_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    7805: ("Or'Kalar's eye narrows. He is slow, but he is not stupid, and he has been wondering the same thing. \"Bring "
           "the teacher,\" he says quietly, and the guard goes. When he comes back he is carrying a human by the collar, "
           "and the human's pockets are full of Boulderfist gold and a letter to Stromgarde. Or'Kalar reads it - slowly "
           "- and then looks at you. \"Or'Kalar learns a new word today.\" He does not say which one. You leave before "
           "he shows the tutor.",
           [("Class dismissed.", "", 0, PEACE, PEACE, "")], narr(speaker=1)),
    7806: ("He reads it with his finger, mouthing every word, and you watch his face change at each line - 'the ogre is "
           "a fool' - 'keep him counting' - 'when Stromgarde falls, we won't need him'. When he reaches the end he folds "
           "it, very carefully, and puts it inside his shirt. \"Or'Kalar has a lesson for the Syndicate,\" he says, and "
           "stands, and the whole hall shakes. He doesn't look at you again on the way out. He has somewhere to be.",
           [("Give them my regards.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    7807: ("It's a long, long silence. Or'Kalar looks at you; you look at Or'Kalar. Then he writes something on the "
           "slate - a large, wobbly word - and turns it to show you. It says SCARED, spelled wrong. He grins. \"Or'Kalar "
           "is not. But Or'Kalar is SMART.\" And he lets you go.",
           [("Smart enough.", "", 0, PEACE, PEACE, "")], {"speaker": 1, "emote": LAUGH}),
    7890: ("Or'Kalar throws the slate at the wall. \"No more learning. SMASHING.\"",
           [("Come on, then.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 79 Highwaymen at Northfold
    7901: ("A farmer's cart stands across the road, its horse shivering. Three Syndicate men surround it - one going "
           "through the sacks, one on the road with a hand crossbow, one up the bank with a bow. The farmer has already "
           "run. The one with the crossbow sweeps a bow to you, smiling. / \"Toll road, friend. Same price for "
           "everyone: everything.\"", road_hub(), {"speaker": 1, "emote": BOW}),
    7902: ("The leader is enjoying himself. The archer is watching the road behind you, nervous. And the hired sword "
           "going through the sacks keeps glancing at the leader's purse - a fat one - and then at his own empty belt. "
           "Somebody hasn't been paid in a while.", road_hub(), narr(sets="unpaid")),
    7903: ("Three of them, one of you. That's about as far as you get before the crossbow comes up.", road_hub(),
           narr(patience=-1)),
    7904: ("The archer is down the bank before you finish, staring up the road. The leader hesitates - and in that "
           "moment, from somewhere behind the hill, a horse whinnies. It's only the farmer's horse. It's enough. \"Leave "
           "it!\" The three of them are into the trees, and the cart is yours to drive back to Refuge Pointe.",
           [("(Take the reins.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7905: ("The leader's smile doesn't move. \"That's a no, then.\" The crossbow comes level with your chest.",
           road_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    7906: ("The hired sword straightens up slowly from the sacks. \"...Three weeks,\" he says. The leader laughs, a bit "
           "too loud. \"You'll get your share -\" \"Three WEEKS.\" The sword is out, but it's not pointed at you. The "
           "archer slips away into the trees. A moment later, the leader follows - at a run, his purse a good deal lighter "
           "than it was.", [("Collect your wages.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7907: ("The leader looks at his own face, drawn in charcoal, and the reward written under it in red ink, and so do "
           "the other two. The sum is large. The two of them look at each other, then at their leader, and you can see "
           "the arithmetic happening. The leader sees it too. He backs away up the road with the crossbow on them, not "
           "you - and as soon as he's out of sight, they go after him.",
           [("I'll keep this, then.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    7990: ("\"Shame,\" says the leader, and nods to the archer on the bank.",
           [("Here we go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": POINT}),

    # ------------------------------------------------------------------ 81 The Syndicate Magus
    8101: ("High in the ruins of Stromgarde Keep, a woman in a grey Syndicate cloak kneels before a vault door, working "
           "at a ward of pale blue light with a silver knife. Her apprentice holds a lantern for her. She doesn't look "
           "round. / \"If you're Ravenholdt, you're too late. If you're Stromgarde, you're far too late. If you're "
           "neither - go away, I'm counting.\"", vault_hub(), {"speaker": 1}),
    8102: ("A blood-ward: old, strong, and keyed to the Trollbane family - it will open for them and only them, and it "
           "punishes everyone else who tries. She's managed to peel back three of its seven layers, and the effort has "
           "drawn her face grey. Her hands shake. She's been at this for days, and she's tired - of the ward, of the "
           "cold, of the Syndicate.", vault_hub(), narr(sets="weary")),
    8103: ("A pretty light on a door. You stare at it until your eyes water, and she clicks her tongue at you.",
           vault_hub(), {"speaker": 1, "patience": -1}),
    8104: ("Her knife stops. She looks at the ward, then at the hill under her knees, then at you. \"...You're bluffing,\" "
           "she says. A long pause. \"You're probably bluffing.\" She doesn't want to bet the hill on probably. She gets "
           "up, very slowly, pockets the knife, and walks away down the stairs, with her apprentice scrambling after her.",
           [("Probably.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    8105: ("She stands, and the silver knife comes round to point at you. \"Witnesses,\" she sighs, \"are the worst part "
           "of this job.\"", vault_hub(), {"speaker": 1, "emote": NO, "patience": -1}),
    8106: ("The moment the ring touches the ward, the whole door lights up gold, and the layers she peeled away knit "
           "themselves back together in a blink. She snatches her hand back from it, swearing. Days of work, gone. She "
           "looks at the ring, at you, and something in her shoulders gives up. \"Trollbane's ring. Of course it is.\" She "
           "laughs, once, without humour. \"I'm going home.\" She means it.",
           [("Safe travels.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    8107: ("She sits back on her heels and looks at the ward for a long time. \"Do you know how much they pay me?\" she "
           "says at last. \"Nothing. They pay me nothing, and they call it a share.\" She gets up, pulls off the grey "
           "cloak, drops it on the vault steps, and walks away down the stairs in her shirtsleeves. Her apprentice looks "
           "at the cloak, at you, and runs after her.",
           [("Good choice.", "", 0, PEACE, PEACE, "")], narr(leaves="0", speaker=1)),
    8190: ("\"I warned you.\" She turns from the ward with frost already curling off her fingers.",
           [("Let's go.", "", 0, FIGHT, FIGHT, "")], {"speaker": 1, "emote": ROAR}),

    # ------------------------------------------------------------------ 82 The Drywhisker Dig
    8201: ("At the mouth of a tunnel cut into the hillside, three kobolds huddle round one candle, shaking. Their "
           "picks are thrown down in the dirt. From somewhere deep in the tunnel comes a low, slow, booming sound - "
           "and every time it comes, all three of them shriek. The one with the measuring rod sees you. / \"You! You "
           "big! You go see what VOICE wants! You not take candle!\"", dig_hub(), {"speaker": 1}),
    8202: ("You go a little way in and listen. The tunnel opens into a dwarven hall - very old, the stone smooth as "
           "glass - and the 'voice' is the wind across a broken air-shaft, booming round the hall like a drum. Every "
           "sound the kobolds make comes back to them louder. Including their own screaming.", dig_hub(),
           narr(sets="echo")),
    8203: ("You call a word down the tunnel, and it comes back to you, and again, and again. The kobolds stare. One of "
           "them tries it - \"...hello?\" - and the hall answers \"hello, hello, hello.\" The surveyor's ears go up. The "
           "next moment all three are taking turns shouting rude words down the tunnel and laughing, and then they "
           "pick up their picks and go back to work, and seem to have forgotten you entirely.",
           [("Glad I could help.", "", 0, PEACE, PEACE, "")], N),
    8204: ("The surveyor's whiskers flatten. \"You lie! VOICE angry now! Because of YOU!\"",
           dig_hub(), {"speaker": 1, "emote": RUDE, "patience": -1}),
    8205: ("Your voice rolls down the tunnel and comes back like the mountain itself speaking. LEAVE... leave... leave. "
           "The kobolds are gone before the last echo fades - picks, candle and all. You hear them for some time, "
           "squeaking away down the hillside.",
           [("...That was fun.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    8206: ("The horn's note goes down the shaft and the old hall takes it and makes it enormous: a long, deep dwarven "
           "call that shakes dust from the roof. The kobolds throw themselves flat. When it fades, they look at you as if "
           "you'd tamed a dragon. The surveyor presses his measuring rod into your hands like a holy relic, and the three "
           "of them back away down the hill, bowing.",
           [("(Keep the measuring rod.)", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    8207: ("You hold out a candle. The kobolds go quiet. The surveyor takes it, sniffs it, holds it up to his own - two "
           "flames now. Twice the light. Whatever is in the tunnel matters a great deal less with twice the light. They "
           "gather up their picks and go deeper, holding the candles high, and you hear them singing.",
           [("Mind the voice.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    8290: ("The voice booms again and the kobolds break - but towards you, picks up, shrieking, as if you were the "
           "thing in the dark.", [("Wait, wait!", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 85 The Cresting Exile
    8501: ("In a circle of carved stones on the hillside, two figures of living water heave and crash against nothing, "
           "as if the air at the circle's edge were glass. One stops when it sees you. Its voice is the sound of surf "
           "on shingle. / \"Mortal. Mortal. Break the ring. Let us go home to the sea.\"", binding_hub(), {"speaker": 1}),
    8502: ("\"The Shadowmages. Long ago, when the kings still ruled here. They called us up from the deep water to fight "
           "for them, and bound us in these rings so we could not go back. They are all dust now.\" It strikes the edge "
           "of the circle again, and you see the crack it has worn in one of the stones over all those years. One more "
           "rune unbroken, and that's all that holds it.", binding_hub(), narr(sets="unbound", speaker=1)),
    8503: ("You scrape your boot across the last rune and the circle goes dark. For a moment nothing happens. Then the "
           "two of them pour over the stones like a wave breaking, down the hill, across the grass, and away east toward "
           "the sea. The last thing you hear is the sound of surf, though the sea is miles off.",
           [("Go home.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    8504: ("You find the broken lines and chalk them whole. The circle flares. The two exiles shrink into themselves, "
           "smaller and slower, until they're two quiet pools in the bottom of the ring - held, now, for another hundred "
           "years. You don't feel good about it. But they won't trouble anyone.",
           [("Sleep, then.", "", 0, PEACE, PEACE, "")], N),
    8505: ("The circle flares the wrong way. The exiles howl, and for a moment the air at the edge of the circle "
           "bends outward toward you.", binding_hub(), {"speaker": 1, "emote": ROAR, "patience": -1}),
    8506: ("You set the rune-stone in the gap, but you turn it - the way the old marks on it show - so that it opens the "
           "circle instead of closing it. The two exiles go still. Then the larger one bows, all the way down, until it "
           "is just water on the grass, and the water runs away downhill toward the sea, singing. The second follows.",
           [("Fair tides.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    8590: ("The circle cracks right through. The exiles come out of it - but they have been caged too long to know "
           "friend from jailer.", [("Easy -!", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 7901, wager('Cut you for it. One hand of twenty-one: I win, the cart goes back to its farmer and I walk on.', "cards", 800, 7971, 7972))
DIALOGUE.update({
    7971: ('He looks at your cards, then at his. "Well, damn." He tips his hat. "A Syndicate man pays his debts. Mostly." He whistles, and the three of them melt into the trees.', [
        ("(Lead the horse home.)", "", 0, PEACE, PEACE, ""),
    ], {"emote": BOW}),
    7972: ('"Two purses it is." He pockets your silver. "And since you\'re so fond of paying..." Up the bank, the bowman draws.', [
        pay('(Pay him to let you and the cart go.)', 800, SOUR),
        wager('Double or nothing.', "cards", 1600, 7971, 7973, ONCE),
        ('(Draw before he looses.)', "", 0, FIGHT, FIGHT, ""),
        ('(Walk on by, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    7973: ('"You\'re the best customer this road\'s had all week." Both bows are up now. "Everything, friend. Remember?"', [
        pay('(Pay him to let you go.)', 800, SOUR),
        ('Not everything.', "", 0, FIGHT, FIGHT, ""),
        ('(Walk on by.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Deep Doors (tools/story.py, thread "doors")
from dialogue_defs import story_on as _story8  # noqa: E402
for _n in (8203, 8205, 8206, 8207):
    _story8(DIALOGUE, _n, "drywhisker_left")


# ---- the story: the Grey Cloaks (tools/story.py, thread "cloaks")
from dialogue_defs import PEACE as _P25, need as _need25, story_on as _story25  # noqa: E402
_story25(DIALOGUE, 8104, "magus_bluffed")
_story25(DIALOGUE, 8106, "vault_sealed,rep:syndicate-1")
_story25(DIALOGUE, 8107, "magus_quit,rep:syndicate-1,lean+1")
_story25(DIALOGUE, 7904, "highwaymen_gone")
_story25(DIALOGUE, 7906, "highwaymen_split,highwaymen_gone")
_story25(DIALOGUE, 7907, "highwaymen_split,highwaymen_gone")
_story25(DIALOGUE, 7971, "highwaymen_gone")
DIALOGUE.update({
    7908: ("A farmer's cart stands across the road, its horse shivering. Three Syndicate men surround it - but nobody is "
           "going through the sacks. They're sitting on the tailboard, passing a flask, and the leader has a grey cloak "
           "across his knees that isn't his. / \"Our magus walked out,\" he tells you, before you can ask. \"Left this "
           "on the vault steps. Stromgarde's off, the share's off, and I haven't been paid since spring.\" He looks at "
           "you sidelong. \"What do you want?\"", list(DIALOGUE[7901][1]), {"speaker": 1}),
    7909: ("The leader looks at the cloak a long time. Then he folds it, carefully, and lays it on the farmer's sacks, "
           "and gets down off the tailboard. \"Northfold's got an inn,\" he says, to the other two. \"I'm told they're "
           "hiring.\" They go off up the road together, and the farmer, very slowly, comes out from under his cart.", [
        ("(Help him with the horse.)", "", 0, _P25, _P25, ""),
    ], {"speaker": 1, "leaves": "0", "story": "highwaymen_quit,highwaymen_gone,lean+1"}),
})
_opts = list(DIALOGUE[7908][1])
_opts.insert(len(_opts) - 2, ("She was right to go. It's a good day to give up the road.", "", 0, 7909, 7909, "",
                              _need25("story:magus_quit", once=True)))
DIALOGUE[7908] = (DIALOGUE[7908][0], _opts) + tuple(DIALOGUE[7908][2:])


# ======================================================================================================================
# The dilemmas (a man who knows when the chapel burns; two fires on a mage's chain).
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, NO, ONCE, PEACE, POINT, QUESTION, ROAR,  # noqa: E402
                           RUDE, SHY, SOUR, TALK, YES, need, story_on)

for _k in (8001, 8401):
    assert _k not in DIALOGUE, _k
SETTINGS.update({
    80: {"patience": 3, "snap": 8090, "meter": "Daylight", "sour": 8091},
    84: {"patience": 3, "snap": 8490, "meter": "Their Flame"},
})
START.update({
    80: (8001, "Ashes of a campfire, and boot-prints leading off towards the Stromgarde road."),
    84: (8401, "A broken binding circle, scorched black. Nothing burns in it now."),
})


def chapel_hub():
    return [
        ("Why the chapel?", "", 0, 8002, 8002, "", ONCE),
        ("(Make him talk. Whatever it takes.)", "Intimidation", 13, 8003, 8004, "", ONCE),
        ("(Watch his crew while he gloats.)", "Insight", 12, 8005, 8004, "", ONCE),
        ("(To the thief:) Your sister's in that chapel, isn't she?", "Persuasion", 13, 8006, 8004, "",
         need("sister", once=True)),
        ("(Read the ward-glyph scrawled in his notebook.)", "Arcana", 13, 8007, 8004, "", ONCE),
        ("Give me the word and you can walk away. All of you.", "", 0, 8008, 8008, "", ONCE),
        ("(You have the word. Ride for the chapel; let them be.)", "", 0, 8091, 8091, "", need("word", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave them.)", "", 0, END, END, ""),
    ]


def exile_hub():
    return [
        ("What are you?", "", 0, 8402, 8402, "", ONCE),
        ("(Read the binding.)", "Arcana", 13, 8403, 8404, "", ONCE),
        ("(Is it the pain talking?)", "Insight", 12, 8405, 8404, "", ONCE),
        ("Do you truly want to go out?", "", 0, 8406, 8406, "", need("bound", once=True)),
        ("(To the second flame:) If I break only the first link, only your sibling goes out.", "Persuasion", 13, 8407,
         8404, "", need("disagree,lattice", once=True)),
        ("(Break the circle. Let them both go out.)", "", 0, 8408, 8408, "", need("bound,lucid", once=True)),
        ("(Feed them: dry heather and peat from the moor.)", "Nature", 12, 8409, 8404, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("(Leave them burning.)", "", 0, END, END, ""),
    ]


DIALOGUE.update({
    # --------------------------------------------------------------------------------------------- 80 Looters of Stromgarde
    8001: ("Three Syndicate looters round a campfire, splitting a sack of Stromgarde candlesticks. The one in the "
           "hedge-mage's coat sees you and doesn't bother to stand. \"You'll want to hurry, friend, if you're heading "
           "for the old chapel on the hill. Forty Stromgarde rats sleeping in it. And a little ward of mine on the door, "
           "that goes up at sundown.\" He smiles. \"Unless somebody says the word.\"", chapel_hub(),
           {"speaker": 3, "emote": TALK}),
    8002: ('"They informed on us. Told the militia where we camped. Lost three good lads on the gallows." He shrugs. '
           '"Rats in a nest. One spark."', chapel_hub(), {"speaker": 3, "emote": RUDE, "sets": "motive"}),
    8003: ("You do what it takes. It doesn't take long, and you'll remember all of it. When it's over the hedge-mage "
           "is weeping and telling you the word, again and again, and his crew are staring at you as if you're the "
           "monster at this fire. They don't stop you. They back away into the dark and go.",
           [("(Ride for the chapel.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    8004: ('"Clock\'s ticking, friend." The hedge-mage glances at the sinking sun and grins.', chapel_hub(),
           {"speaker": 3, "patience": -1}),
    8005: ("The thief hasn't touched her share of the candlesticks. She keeps looking at the chapel road, and every time "
           "the hedge-mage says 'sundown' her jaw tightens. Somebody she loves is up that hill.", chapel_hub(),
           {"speaker": 0, "sets": "sister"}),
    8006: ("The thief goes white. Then she's on her feet with a knife at the hedge-mage's throat. \"The word,\" she says. "
           "He tells her. She tells you - and then she's running for the chapel road herself, and the other two are "
           "running the other way.", [("(Follow her.)", "", 0, PEACE, PEACE, "")], {"speaker": 1, "leaves": "0"}),
    8007: ("A ward keyed to a word leaves an echo of it in the glyph, if you know how to listen. You do. The word is "
           "'Thoradin' - the old Arathi king. You could ride for the chapel and break it yourself, and leave these three "
           "to their candlesticks.", chapel_hub(), {"speaker": 0, "sets": "word"}),
    8008: ('"Deal." He says it at once, and you can see he\'d have sold it for less. "Thoradin. Pleasure doing business." '
           "They pick up their loot and stroll off down the road, laughing.", [("(Ride.)", "", 0, SOUR, SOUR, "")],
           {"speaker": 3, "leaves": "0"}),
    8090: ('The sun touches the hills. The hedge-mage stands, brushing off his coat. "There. Too late now. Shall we?"',
           [("(Make him pay for it.)", "", 0, FIGHT, FIGHT, "")], {"speaker": 3, "emote": RUDE}),
    8091: ("You don't wait to see what they do. You ride, and you reach the chapel with the sun on the hill, and you say "
           "the word to the door, and the ward goes out like a pinched candle. Nobody inside even woke.",
           [("(Enough.)", "", 0, SOUR, SOUR, "")], {"speaker": 0, "leaves": "0"}),

    # ----------------------------------------------------------------------------------------------- 84 The Burning Exiles
    8401: ("A ring of rune-cut stones in the heather, and in it two fires that should have gone out long ago: elementals, "
           "guttering blue at the edges, chained to the stones by threads of light. One turns toward you with a sound "
           "like a log settling. \"Traveller. Unmake us. We are fire with nothing left to burn, and the mage's chain "
           "will not let us go out.\"", exile_hub(), {"emote": TALK}),
    8402: ('"A magister of Dalaran called us, and bound us, to study how fire thinks. He has not come back in nine winters. '
           'The circle feeds us just enough to burn. Not enough to be fire."', exile_hub(), {"sets": "bound"}),
    8403: ("A good binding - a lattice, each elemental anchored by its own link. Break the whole circle and both go out. "
           "Break one link, carefully, and only that one does. There is no way to set either free and burning: the "
           "circle is all that's keeping them alight.", exile_hub(), {"speaker": 0, "sets": "lattice"}),
    8404: ('The fires sink lower. "You waste our burning," the first one hisses.', exile_hub(), {"patience": -1}),
    8405: ("It's lucid. It has been asking every traveller on this moor the same question, the same way, for nine years, "
           "and every one of them has walked past.", exile_hub(), {"speaker": 0, "sets": "lucid"}),
    8406: ('"Yes," says the first. Then the second flame speaks for the first time, low and small. "...No. Not yet. I '
           'have not finished thinking." The first turns on it with a crackle. "Thinking. On a chain."', exile_hub(),
           {"speaker": 2, "sets": "disagree"}),
    8407: ("You find the first link and work it loose, gently, while the second fire watches. The first elemental flares "
           "once, very bright - something like a sigh - and goes out. The second burns on in its circle, alone, thinking. "
           "\"...Thank you,\" it says at last. You're not sure which of you it means.",
           [("(Leave it to its thinking.)", "", 0, PEACE, PEACE, "")], {"speaker": 0, "leaves": "0"}),
    8408: ("You break the circle. Both fires flare - and the second one cries out, a thin crackling 'wait' - and then "
           "there is only smoke rising off the heather, and the smell of ash.", [("(It's done.)", "", 0, PEACE, PEACE, "")],
           {"speaker": 0, "leaves": "0"}),
    8409: ("You heap dry heather and peat into the circle, and the fires take it hungrily, and flare, and flare - and "
           "the binding was never meant to hold fire this strong. The threads of light snap. Two free elementals rise "
           "roaring off the moor and away east, towards the farms.", [("(...What have I done.)", "", 0, SOUR, SOUR, "")],
           {"speaker": 0, "leaves": "0"}),
    8490: ('The fires roar up, desperate. "If you will not unmake us, you will burn with us!"',
           [("(Put them out.)", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),
})
story_on(DIALOGUE, 8003, "lean-2")                              # the word, the hard way
story_on(DIALOGUE, 8006, "lean+1")                              # the thief saves her sister
story_on(DIALOGUE, 8407, "lean+1")                              # one goes out, one goes on
story_on(DIALOGUE, 8409, "lean-1")                              # life at any cost

# ---- the quests (tools/quests_arathi.py): how each scene ended, for the Journal
for _n, _f in [
        (7503, "shadow_freed"), (7505, "volmun_cowed"), (7506, "fetish_broken"),
        (7703, "kobold_thrown"), (7705, "bosses_brawl"), (7706, "tin_crowned"),
        (7805, "tutor_caught"), (7806, "orkalar_letter"), (7807, "orkalar_spared"),
        (8003, "chapel_forced"), (8006, "thief_sister"), (8008, "chapel_bought"), (8091, "chapel_rode"),
        (8090, "chapel_lost"),
        (8407, "one_flame"), (8408, "both_out"), (8409, "fires_loosed"),
        (8503, "water_home"), (8504, "water_rebound"), (8506, "water_home")]:
    story_on(DIALOGUE, _n, _f)
