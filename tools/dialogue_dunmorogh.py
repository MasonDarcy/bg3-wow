"""Dun Morogh's encounters (SPOILERS: every scene and its solutions). Format: tools/dialogue_defs.py.

 10 Raiders at the Pass   trogg raiders round a fire with a helmet of loot; the boss fears fire
 11 Shimmer Ridge Vigil   three seers in a shimmerweed trance (talk)
 12 The Grizzled Den      a lame wendigo alpha and its pack
 13 Old Icebeard          an ancient yeti asleep in its cave (boss)
 14 Fimble's Folk         irradiated gnomes who've forgotten themselves (talk)
 15 Gol'Bolar Quarry      troggs working a chained dwarf - Thalgrim Coppervein
 16 Vejrek's War Camp     the Frostmane warlord (talk, boss)
 17 Ice Claw Den          a she-bear and her cub below old mine marks
 18 Snowstrider Hunt      a Frostmane hunting party that has lost its trail
 19 Winter Wolves         two wolves on a frozen elk
 20 Stalked               a pair of snow leopards pacing you along the rocks
 21 The Rampaging Boar    a huge crag boar maddened by arrowheads
 22 Trogg Trail           troggs waiting above a narrow trail
 23 Frostmane Outriders   trolls demanding a toll on "Vejrek's road" (talk)
 24 The Honey Thief       a young bear with its head in a hunter's pack
Treats in tools/treats_dunmorogh.py feed in as "found:<flag>" clues (advantage, or a way only they unlock).
Balance (tools/check_skills.py, tools/check_dialogue.py): wins DC 13+, about two per scene, few free ways out.
"""
from dialogue_defs import (AMBUSH, BOW, END, EXCLAIM, FIGHT, KNEEL, LAUGH, NO, ONCE, PEACE, POINT, QUESTION, ROAR,
                           RUDE, SHOUT, SHY, SOUR, need)

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    11: {"patience": 3, "snap": 1190},
    14: {"patience": 3, "snap": 1490},
    16: {"patience": 2, "snap": 1690},
    23: {"patience": 2, "snap": 2390},
}
START = {
    10: (1001, "The raiders' fire is cold ashes now."),
    11: (1101, "The seers' smoke has blown away on the wind."),
    12: (1201, "The den is quiet. Nothing moves in the dark."),
    13: (1301, "Old Icebeard's cave is silent and empty."),
    14: (1401, 'The gnome waves vaguely. "Fine. Everything\'s fine. Off you go."'),
    15: (1501, "The quarry is empty but for the wind and a broken chain."),
    16: (1601, "The skull throne stands empty."),
    17: (1701, "The bears' den is quiet."),
    18: (1801, "Only a muddle of tracks in the snow remains."),
    19: (1901, "The elk carcass has been picked clean."),
    20: (2001, "Nothing watches you from the rocks now."),
    21: (2101, "Broken fence posts and churned snow."),
    22: (2201, "The trail is quiet."),
    23: (2301, "The toll-stones by the road lie scattered."),
    24: (2401, "The torn pack lies empty in the snow."),
}


def raiders_hub():
    return [
        ("Hold still in the rocks and watch them.", "", 0, 1002, 1002, "", ONCE),
        ("Creep round behind the boulders for an ambush.", "Stealth", 14, 1003, 1004, "", ONCE),
        ("Snatch a burning board from their fire and shove it at the boss.", "Intimidation", 15, 1005, 1006, "",
         {"adv": "firefear", "once": True}),
        ("Let a flame roar up in your palm, right in the boss's face.", "", 0, 1005, 1005, "spell:Fire Bolt",
         need("firefear", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ]


def seer_hub():
    return [
        ("What are the loa telling you?", "", 0, 1102, 1102, "", ONCE),
        ("Breathe in the smoke with them.", "Religion", 14, 1103, 1104, "", ONCE),
        ("That's shimmerweed. Chewed raw like that, it rots the mind.", "Medicine", 15, 1105, 1106, "",
         {"adv": "found:shimmerweed", "once": True}),
        ("(Hold out the bundle of shimmerweed you found.)", "", 0, 1107, 1107, "", need("found:shimmerweed")),
        ("The loa sent me. I'm the stranger who lives.", "Deception", 16, 1108, 1109, "", ONCE),
        ("Nice bowl. Can I have a go?", "", 0, 1110, 1110, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their visions.", "", 0, END, END, ""),
    ]


def leper_hub():
    return [
        ("Easy. I'm not an inspector. What's your name?", "", 0, 1402, 1402, "", ONCE),
        ("...Fimble?", "", 0, 1403, 1403, "", need("found:fimble")),
        ("Engineer, report! Name, rank and the state of your readings!", "Persuasion", 13, 1404, 1405, "Gnome", ONCE),
        ("Your readings are fine. Inspection passed. Carry on.", "Deception", 14, 1408, 1409, "", ONCE),
        ("The sickness is in your blood. You need clean air, away from Gnomeregan.", "Medicine", 15, 1406, 1407, "",
         ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ]


def vejrek_hub():
    return [
        ("(Unroll the hide map.) Your bed's at the back of the deepest cave. I could have come at night.",
         "Intimidation", 13, 1602, 1603, "", need("found:frostmane_map", once=True)),
        ("A hunter out by the wendigo den died of a needle, not claws. You keep a knife in your boot, chief.",
         "Insight", 14, 1604, 1605, "", need("found:neat_wound", once=True)),
        ("Grik'nir's weak. The tribe needs a real chief - you.", "Persuasion", 16, 1608, 1609, "", ONCE),
        ("(Kneel.)", "", 0, 1610, 1610, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ]


DIALOGUE = {
    # ------------------------------------------------------------------ 10 Raiders at the Pass
    1001: ("Three Rockjaw raiders squat round a fire of broken cart boards, gnawing on something you'd rather not look "
           "at too closely. A dented mountaineer's helmet sits upturned between them, brim-full of coins, buttons and "
           "bottle caps. The biggest one keeps a hand on it - and keeps glancing at the trail you came down.",
           raiders_hub(), N),
    1007: ("The raiders squabble over the helmet. None of them has seen you yet.", raiders_hub(), N),
    1002: ("You watch. They take turns staring at the trail, and the boss doesn't let anyone else near the helmet. When "
           "a log in the fire spits, he flinches back so hard he nearly drops it - and the other two snicker behind his "
           "back. He's terrified of the flames.", [
        ("Interesting.", "", 0, 1007, 1007, ""),
    ], narr(sets="firefear")),
    1003: ("You ease from boulder to boulder until you're right behind them. Not one of them has turned round.", [
        ("Strike first!", "", 0, AMBUSH, AMBUSH, ""),
        ("Think better of it and slip away.", "", 0, END, END, ""),
    ], N),
    1004: ("A raider's nose twitches. Then all three are on their feet, clubs up, howling.", [
        ("So much for that.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    1005: ("The boss shrieks at the flame, clutches his helmet of treasures to his chest and bolts up the trail. The other "
           "two scramble after him, leaving the fire to gutter out.", [
        ("Fire works.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    1006: ("The boss squints at your little flame, then at his own roaring fire - and laughs a wet trogg laugh. All "
           "three reach for their clubs.", [
        ("Bigger fire next time.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=LAUGH)),

    # ------------------------------------------------------------------ 11 Shimmer Ridge Vigil
    1101: ('"Shhh." Three Frostmane seers kneel round a smoking clay bowl, eyes rolled back, lips stained blue. The '
           'eldest opens one eye - it glows faintly - and fixes it on you. "De loa be talking, little one. Dey say a '
           'stranger come. Dey say maybe de stranger die. Maybe not. Sit. Or go. Or die."', seer_hub(), {"emote": QUESTION}),
    1111: ('The eldest seer sways. "De smoke is waiting. So are we."', seer_hub()),
    1102: ('"De loa show us de cold one, dying in de little valley. Good. He was loud." The seer smiles with blue teeth. '
           '"And dey show us a chief in de north who wear a crown of bone. He want de seers to read only good omens '
           'for him. We read what de loa SAY."', [
        ("A chief who doesn't like bad news.", "", 0, 1111, 1111, ""),
    ], {"emote": QUESTION}),
    1103: ("The smoke takes you. A troll in a crown of frozen bone, asleep on a throne of ram skulls, an axe across his "
           "knees - and the ice cracking beneath his feet. When you come back, the eldest seer is staring at you. / "
           '"You SAW." He bows his head. "De loa show you de chief, and de cracks. We not fight one de loa favour. Go."',
           [("I'll go.", "", 0, PEACE, PEACE, "")], {"emote": BOW}),
    1104: ("The smoke hits the back of your throat like a fist. You cough, splutter and sneeze - and blow half the bowl's "
           'ashes across the eldest seer\'s face. / "...De loa," he says, very quietly, "do not like you."',
           [("Sorry. Sorry.", "", 0, 1111, 1111, "")], {"emote": RUDE, "patience": -2}),
    1105: ('The eldest seer looks down at the blue paste on his fingers. Then at the youngest, who is shaking and '
           'whispering to his own hands. "...De chief send us dis weed. More every moon." His face hardens. "Den de '
           'chief can read his own omens." He sweeps the bowl into the snow and the three of them walk off into the '
           "wind.", [("Good luck to you.", "", 0, PEACE, PEACE, "")], {"emote": NO, "leaves": "0"}),
    1106: ('"You call de loa\'s gift POISON?" All three seers rise at once, frost crackling around their staves.',
           [("That's not what I-", "", 0, FIGHT, FIGHT, "")], {"emote": SHOUT}),
    1107: ('The youngest seer gasps. "Clean weed. CLEAN. Not de black stuff de chief send." The eldest takes the bundle '
           'in both hands as if it were gold. "Dis is a true gift. De loa see it." He presses a cold finger to your '
           'brow. "Walk safe, gift-giver."', [("And you.", "", 0, PEACE, PEACE, "")], {"emote": BOW}),
    1108: ('The seers look at each other. The eldest leans close, sniffing. "...De stranger who lives." A slow smile. '
           '"Den you live. Go, before de loa change dey mind."', [("Thank the loa for me.", "", 0, PEACE, PEACE, "")],
           {"emote": BOW}),
    1109: ('"De loa send no one." The eldest seer\'s eye blazes. "But dey tell us when someone LIE."',
           [("...They really do talk to you.", "", 0, FIGHT, FIGHT, "")], {"emote": POINT}),
    1110: ('"Ha." The seer pulls the bowl closer. "No."', [("Fair.", "", 0, 1111, 1111, "")],
           {"emote": LAUGH, "patience": -1}),
    1190: ('The eldest seer stands, and the smoke stands with him. "ENOUGH. De loa say: dis one goes in de bowl."',
           [("So be it.", "", 0, FIGHT, FIGHT, "")], {"emote": SHOUT}),

    # ------------------------------------------------------------------ 12 The Grizzled Den
    1201: ("The den stinks of wet fur and old blood. Two wendigos crouch over a ram carcass just inside, and behind them, "
           "in the dark, something much bigger shifts its weight with a grunt of pain: a great white wendigo, one hind "
           "leg bound in a filthy crust of ice. It lifts its head, and the others go quiet.", [
        ("Study the big one from the mouth of the den.", "", 0, 1202, 1202, "", ONCE),
        ("Back away from their kill, slow and low.", "Animal Handling", 16, 1203, 1204, "",
         {"adv": "found:lame_beast", "once": True}),
        ("Circle round to its bad side and wait for an opening.", "Stealth", 15, 1205, 1206, "",
         {"adv": "lame", "once": True}),
        ("Hold out your hands. That crust of ice could be cut away, the wound cleaned.", "Medicine", 17, 1207, 1208, "",
         {"adv": "found:lame_beast", "once": True}),
        ("Pound the cave wall and roar - be the bigger beast.", "Intimidation", 17, 1210, 1204, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the den.", "", 0, END, END, ""),
    ], N),
    1209: ("The pack watches you. The big one's breath steams in the cold.", [
        ("Back away from their kill, slow and low.", "Animal Handling", 16, 1203, 1204, "",
         {"adv": "found:lame_beast", "once": True}),
        ("Circle round to its bad side and wait for an opening.", "Stealth", 15, 1205, 1206, "",
         {"adv": "lame", "once": True}),
        ("Hold out your hands. That crust of ice could be cut away, the wound cleaned.", "Medicine", 17, 1207, 1208, "",
         {"adv": "found:lame_beast", "once": True}),
        ("Pound the cave wall and roar - be the bigger beast.", "Intimidation", 17, 1210, 1204, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave the den.", "", 0, END, END, ""),
    ], N),
    1210: ("You beat your fists against the rock and roar until your throat burns. The two at the carcass flinch back. "
           "The big one stares at you for a long, long moment - then, with a grunt of pain, it turns away into the dark, "
           "and the pack follows it.", [
        ("That's right.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    1202: ("Its left hind leg won't take its weight - an old trap wound, festering under the ice. It's the pack's leader, "
           "and it's hurting, and every time it shifts the others flinch. They're watching it, not you.", [
        ("Hm.", "", 0, 1209, 1209, ""),
    ], narr(sets="lame")),
    1203: ("You sink down and edge backwards, never turning your back, never looking at the kill. The big one watches you "
           "all the way out. At the last moment it lowers its head and goes back to the ram.", [
        ("Easy, now.", "", 0, PEACE, PEACE, ""),
    ], N),
    1204: ("Your boot scrapes on the stone. The big one roars, and the two at the carcass come at you.", [
        ("Here they come!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    1205: ("You slide along the wall into the dark at its left side, where the bad leg can't turn it round in time.", [
        ("Strike!", "", 0, AMBUSH, AMBUSH, ""),
        ("Lose your nerve and slip out.", "", 0, END, END, ""),
    ], N),
    1206: ("A loose stone skitters across the floor. Three white heads swing toward you at once.", [
        ("Ah.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    1207: ("It growls the whole time - a sound you feel in your teeth - but it lets you. The ice comes away, then the rot "
           "beneath, and you pack the wound with snow. When you step back the big one stands on all four legs for the "
           "first time in who knows how long. It looks at you, then limps deeper into the den, and the pack follows.", [
        ("Go on.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    1208: ("You touch the ice and it roars - pain and fury together - and the pack comes boiling out of the dark.", [
        ("I was trying to help!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 13 Old Icebeard
    1301: ("The cave is cold enough to crack teeth. Bones carpet the floor - ram, boar, and some that were never animals. "
           "At the back, curled on a heap of stolen hides, lies the biggest yeti you have ever seen: white fur gone "
           "yellow with age, a frozen beard hanging from its jaw like icicles. Its chest rises and falls. Slowly. For "
           "now.", [
        ("Look around the cave without waking it.", "", 0, 1305, 1305, "", ONCE),
        ("(The miners' marks: a crossed-out eye.) Look at its eyes.", "", 0, 1308, 1308, "", need("found:beast_below", once=True)),
        ("Wait for the deep sleep, then slip past to the back of the cave.", "", 0, 1302, 1302, "",
         need("found:sleeps_by_day", once=True)),
        ("Creep close and strike while it sleeps.", "Stealth", 16, 1304, 1303, "",
         {"adv": "found:sleeps_by_day", "once": True}),
        ("Wake it and fight.", "", 0, FIGHT, FIGHT, ""),
        ("Back away before it wakes.", "", 0, END, END, ""),
    ], N),
    1306: ("Old Icebeard snores, a sound like grinding ice.", [
        ("(The miners' marks: a crossed-out eye.) Look at its eyes.", "", 0, 1308, 1308, "", need("found:beast_below", once=True)),
        ("Wait for the deep sleep, then slip past to the back of the cave.", "", 0, 1302, 1302, "",
         need("found:sleeps_by_day", once=True)),
        ("Bring the ice ledge down on it.", "Athletics", 15, 1307, 1303, "", need("ice_ledge", once=True)),
        ("Crack the ice ledge with a bolt of fire.", "", 0, 1307, 1307, "spell:Fire Bolt", need("ice_ledge", once=True)),
        ("Creep close and strike while it sleeps.", "Stealth", 16, 1304, 1303, "",
         {"adv": "found:sleeps_by_day", "once": True}),
        ("Wake it and fight.", "", 0, FIGHT, FIGHT, ""),
        ("Back away before it wakes.", "", 0, END, END, ""),
    ], N),
    1305: ("Among the bones: a broken hunting spear, a dented Stormpike buckler, fresh drag marks. It has been feeding "
           "well. And right above the sleeping beast, a great ledge of old ice hangs from the cave roof, cracked through "
           "at its base.", [
        ("Hm.", "", 0, 1306, 1306, ""),
    ], narr(sets="ice_ledge")),
    1302: ("You time your steps to its snores. At the back of the cave, under the hides, you find what it has been "
           "guarding: a hunter's pack, still buckled, and a Stormpike signal horn. You're out in the daylight again before "
           "the snoring even changes.", [
        ("Not today, old one.", "", 0, PEACE, PEACE, ""),
    ], N),
    1303: ("A bone cracks under your boot. The snoring stops. One huge pale eye opens - and Old Icebeard rises, and "
           "rises, and rises.", [
        ("Oh no.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    1308: ("One lid has slipped half open in its sleep. The eye beneath is milk-white, clouded right across - and the "
           "other, when it twitches, is little better. The old miners had it right: the beast below hunts by sound and "
           "smell. Come at it from downwind, on the side of the dead eye, and it will never know you were there until "
           "you want it to.", [
        ("Circle round to its blind side and close in.", "Stealth", 11, 1304, 1303, ""),
        ("Think again.", "", 0, 1306, 1306, ""),
    ], N),
    1304: ("You're close enough to smell its breath. It hasn't moved.", [
        ("Now!", "", 0, AMBUSH, AMBUSH, ""),
        ("Think better of it and back away.", "", 0, END, END, ""),
    ], N),
    1307: ("The ledge gives with a crack like thunder and comes down on the sleeping yeti in a roar of ice. When the "
           "powder settles, Old Icebeard is half buried, dazed and bleeding - and furious.", [
        ("Finish it!", "", 0, AMBUSH, AMBUSH, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 14 Fimble's Folk
    1401: ('"Who - who goes there? Friend? Foe? INSPECTOR?" A gnome in rags waves a wrench at you, his skin blotched '
           'and faintly glowing green. Two more crouch behind him, muttering to a broken gear. "No inspectors! The '
           'readings are FINE. Everything is FINE!" His eyes keep sliding off your face, as if he can\'t quite hold on to '
           "it.", leper_hub(), {"emote": POINT}),
    1411: ('"Well? Well? Speak up, the readings won\'t take themselves!"', leper_hub()),
    1402: ('"My name?" He looks stricken. "My name is... it\'s..." He pats his pockets, one after another, faster and '
           'faster. "I had one. I KEEP it somewhere. I write it down so I won\'t - so I won\'t -" / He trails off.',
           [("It's all right.", "", 0, 1411, 1411, "")], {"emote": QUESTION}),
    1403: ('He goes very still. "...Fimble." He says it again, tasting it. "Fimble. FIMBLE. That\'s me. That\'s ME." For '
           'a moment his eyes are clear. "Thank you. I - you should go, before I lose it again." He turns to the others, '
           'gentler now. "Come on, lads. Away from the cave. The air\'s better away from the cave."',
           [("Take care, Fimble.", "", 0, PEACE, PEACE, "")], {"emote": BOW, "leaves": "0"}),
    1404: ('He snaps upright so fast he nearly falls over. "Engineer Third Class, sir! Readings are... readings are..." '
           'His face crumples. "The readings were never fine, sir." He salutes with the wrench. "Permission to stand down '
           'and go somewhere warm?" / You give it. The three of them shuffle away down the slope, arm in arm.',
           [("Permission granted.", "", 0, PEACE, PEACE, "")], {"emote": KNEEL, "leaves": "0"}),
    1405: ('"Third CLASS? I was FIRST class! Inspector, inspector, this one\'s a filthy INSPECTOR!"',
           [("I'm really not.", "", 0, FIGHT, FIGHT, "")], {"emote": SHOUT}),
    1406: ('"Away?" The gnome blinks, and some of the madness drains out of him. "Away. The air IS cleaner away. Fimble - '
           'no - someone said that. Someone said that." He takes the others by the hand and leads them off, still '
           'muttering numbers.', [("Go on.", "", 0, PEACE, PEACE, "")], {"leaves": "0"}),
    1407: ('"Blood? Sickness? You sound like an INSPECTOR."', [("No, no -", "", 0, 1411, 1411, "")],
           {"emote": SHOUT, "patience": -2}),
    1408: ('All three sag with relief. "Passed! We PASSED!" One of them bursts into tears. The leader pumps your hand. '
           '"Carry on, carry on! We\'ll just - carry on!" They wander off, still beaming.',
           [("Carry on.", "", 0, PEACE, PEACE, "")], {"emote": EXCLAIM, "leaves": "0"}),
    1409: ('The gnome\'s face twists. "That\'s what they said LAST time. Right before the doors closed." He raises the '
           "wrench.", [("Wait -", "", 0, FIGHT, FIGHT, "")], {"emote": SHOUT}),
    1490: ('"INSPECTOR! INSPECTOR! GET THE GADGETS!"', [("So be it.", "", 0, FIGHT, FIGHT, "")], {"emote": SHOUT}),

    # ------------------------------------------------------------------ 15 Gol'Bolar Quarry
    1501: ("The quarry floor is a maze of half-cut stone. Three Rockjaw troggs are prodding a dwarf in a torn "
           "mountaineer's tabard toward an ore cart, hooting every time he stumbles. He's chained to it by the ankle. / "
           "\"Keep yer filthy paws - OW - I'm goin', I'm goin'!\"", [
        ("Watch for a moment.", "", 0, 1502, 1502, "", ONCE),
        ("(Hold up the signet ring.) Thalgrim Coppervein!", "", 0, 1505, 1505, "", need("found:signet", once=True)),
        ("Bellow a dwarven war-cry down from the rim.", "Intimidation", 16, 1506, 1507, "", ONCE),
        ("Roll a boulder down the slope at them.", "Athletics", 16, 1508, 1509, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to it.", "", 0, END, END, ""),
    ], N),
    1510: ("The troggs shove the dwarf toward the cliff again.", [
        ("Slip down and pull the pin on his chain.", "Sleight of Hand", 15, 1503, 1504, "", need("pin", once=True)),
        ("(Hold up the signet ring.) Thalgrim Coppervein!", "", 0, 1505, 1505, "", need("found:signet", once=True)),
        ("Bellow a dwarven war-cry down from the rim.", "Intimidation", 16, 1506, 1507, "", ONCE),
        ("Roll a boulder down the slope at them.", "Athletics", 16, 1508, 1509, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave him to it.", "", 0, END, END, ""),
    ], N),
    1502: ("The troggs make the dwarf haul the cart to a crack in the cliff and tip the ore down into the dark. They "
           "aren't mining - they're filling something in. And the chain on his ankle is fixed to the cart by a single "
           "rusted pin.", [("Hm.", "", 0, 1510, 1510, "")], narr(sets="pin")),
    1503: ("You slide down behind the cart while the troggs argue and work the pin loose. The dwarf feels the chain go "
           "slack, looks down at you, and grins through a split lip. Then he picks up the cart handle.", [
        ("Now!", "", 0, AMBUSH, AMBUSH, ""),
    ], N),
    1504: ("The pin won't budge - and the nearest trogg turns round and finds you crouched at its feet.", [
        ("Hello.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    1505: ("The dwarf's head snaps up. \"That's me RING! Where'd ye -\" / Every trogg turns to stare at you. Which is "
           "exactly when Thalgrim Coppervein brings the cart handle down on the nearest one's head.", [
        ("Get them!", "", 0, AMBUSH, AMBUSH, ""),
    ], narr(emote=EXCLAIM)),
    1506: ("Your war-cry rolls round the quarry walls until it sounds like a whole company coming. The troggs drop "
           "everything and scramble for the tunnels. The dwarf sits down hard on his cart and laughs until he cries.", [
        ("Are you hurt?", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    1507: ("It comes out more squeak than roar. The troggs look up at you, then at each other, and start climbing.", [
        ("Right.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=LAUGH)),
    1508: ("The boulder bounds down the slope in a spray of scree and smashes into the ore cart. The troggs scatter, "
           "shrieking - straight into the tunnels - and the dwarf, still chained to what's left of the cart, cheers.", [
        ("Sorry about the cart.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    1509: ("The boulder won't budge. A trogg, attracted by your grunting, looks up.", [
        ("...Hi.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 16 Vejrek's War Camp
    1601: ('"Another one." A huge Frostmane troll lounges on a throne of stacked ram skulls, a frost-bitten axe across '
           'his knees and a crown of frozen bone on his brow. Two hide-skinners flank him, scraping a fresh pelt. "You '
           'come to kneel to Vejrek - or to be a coat. Choose quick, little one."', vejrek_hub(), {"emote": POINT}),
    1611: ('Vejrek drums his fingers on the axe. "Vejrek is waiting."', vejrek_hub()),
    1602: ('Vejrek looks at the map for a long moment. The hide-skinners have stopped scraping. "...You been in my cave." '
           'He rolls his shoulders. "Little ghost. Vejrek respect a ghost who could have killed him and didn\'t." He '
           'waves the axe at the trail. "Go. And do not come back at night."',
           [("Sleep well, chief.", "", 0, PEACE, PEACE, "")], {"emote": NO}),
    1603: ('"A MAP?" Vejrek laughs. "You think Vejrek sleep where a map say? Skin dis one."',
           [("Worth a try.", "", 0, FIGHT, FIGHT, "")], {"emote": LAUGH}),
    1604: ('Vejrek\'s grin goes very wide. "Clever little one. Yes. Rivals do not get de axe - dey get de needle, in de '
           'dark." He stands, and nods to his hide-skinners, who leave without a word. "But you, Vejrek kill with de axe. '
           'In de light. Dat is respect."', [("Then come on.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR, "leaves": "2,3"}),
    1605: ('"Needle?" Vejrek spits. "Vejrek fight with AXE. And you insult Vejrek."',
           [("Ah.", "", 0, FIGHT, FIGHT, "")], {"emote": RUDE}),
    1606: ('The camp goes silent. Then Vejrek throws his head back and laughs until the skulls rattle. "De little one '
           'want de crown! Good! Good!" He waves the hide-skinners away. "Nobody help. Vejrek want to enjoy dis."',
           [("Let's dance.", "", 0, FIGHT, FIGHT, "")], {"emote": LAUGH, "leaves": "2,3"}),
    1607: ('"Crown?" Vejrek doesn\'t even stand. "Skin it."', [("Fine.", "", 0, FIGHT, FIGHT, "")], {"emote": POINT}),
    1608: ('Vejrek\'s eyes narrow - then glitter. "Grik\'nir IS weak. Everyone know it." He strokes the crown. "Go, '
           'little one. Tell de valley Vejrek is coming. Tell dem to be ready." He laughs. "Dey will not be."',
           [("I'll tell them.", "", 0, PEACE, PEACE, "")], {"emote": LAUGH}),
    1609: ('"Vejrek know what de tribe need. Vejrek do not need little ones telling him."',
           [("Of course.", "", 0, 1611, 1611, "")], {"emote": RUDE, "patience": -1}),
    1610: ('You kneel in the snow. Vejrek leans forward, enjoying it, and lets you stay there a long, cold moment. "Good. '
           'Smart." He spits beside your knee. "Go. Tell dem down south dat Vejrek let you crawl away."',
           [("...Thank you, chief.", "", 0, SOUR, SOUR, "")], {"emote": LAUGH}),
    1690: ('"ENOUGH." Vejrek rises, and keeps rising. "Skin it."', [("So be it.", "", 0, FIGHT, FIGHT, "")],
           {"emote": ROAR}),

    # ------------------------------------------------------------------ 17 Ice Claw Den
    1701: ("Below a ledge of old mine-workings, a she-bear the colour of dirty snow is digging at the frozen ground while "
           "a half-grown cub tumbles round her feet. She's seen you. She rears up, huffing, and the cub scrambles behind "
           "her.", [
        ("Lower your eyes and back away slowly.", "Animal Handling", 15, 1702, 1703, "", ONCE),
        ("Read the old marks carved into the ledge.", "History", 13, 1704, 1705, "", ONCE),
        ("Climb up onto the ledge and wait for her to settle.", "Athletics", 14, 1706, 1707, "",
         need("den_below", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ], N),
    1708: ("The she-bear huffs and paws the snow, watching you.", [
        ("Lower your eyes and back away slowly.", "Animal Handling", 15, 1702, 1703, "", ONCE),
        ("Climb up onto the ledge and wait for her to settle.", "Athletics", 14, 1706, 1707, "",
         need("den_below", once=True)),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ], N),
    1702: ("You drop your gaze and step back, then again. She drops to all fours with a final huff and goes back to her "
           "digging. The cub peeks out at you from behind her leg.", [("Easy, mother.", "", 0, PEACE, PEACE, "")], N),
    1703: ("You meet her eye for a heartbeat too long. She charges.", [("Here she comes!", "", 0, FIGHT, FIGHT, "")],
           narr(emote=ROAR)),
    1704: ("Old miners' runes: 'beast below' - a den this bears' family has held for generations. Up on the ledge, out of "
           "her reach and out of her way, is where the old miners waited for her to settle each spring.", [
        ("Hm.", "", 0, 1708, 1708, ""),
    ], narr(sets="den_below")),
    1705: ("Scratches and old marks. They mean nothing to you - and while you squint at them, the bear takes a step "
           "closer.", [("Uh.", "", 0, 1708, 1708, "")], N),
    1706: ("You haul yourself up onto the ledge and sit very still. After a while the she-bear stops huffing, nudges the "
           "cub ahead of her and lumbers off into the den below. The way is clear.", [("Good.", "", 0, PEACE, PEACE, "")],
           narr(leaves="0")),
    1707: ("Your hand slips on the ice and you tumble back down - right at her feet.", [
        ("...Hello.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 18 Snowstrider Hunt
    1801: ("A Frostmane hunting party - two lean snowstriders and a headhunter with a string of fresh scalps at his belt "
           "- crouches over a set of tracks, arguing in Zandali and jabbing their spears in different directions. "
           "Whatever they were tracking, they've lost it.", [
        ("Scuff a false trail away into the trees.", "Survival", 15, 1802, 1803, "", ONCE),
        ("Call out in broken Zandali: 'The prey went NORTH!'", "Deception", 16, 1804, 1805, "", ONCE),
        ("Burrow into a snowdrift and let them come to you.", "Stealth", 15, 1806, 1807, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their hunt.", "", 0, END, END, ""),
    ], N),
    1802: ("You drag a branch through the snow and leave a trail even a Frostmane couldn't miss, away into the pines. "
           "Before long the hunters pick it up, whooping, and lope away after it.", [("Happy hunting.", "", 0, PEACE, PEACE, "")],
           narr(leaves="0")),
    1803: ("You look up from your fake tracks to find the headhunter watching you, head on one side.", [
        ("Ah.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
    1804: ("A pause. Then the headhunter bellows something and all three are off northwards at a run, spears high.", [
        ("Good luck with that.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    1805: ("Your Zandali comes out as something rude about the headhunter's mother. He seems to understand that part "
           "perfectly.", [("Sorry!", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
    1806: ("You burrow into the drift. The hunters argue their way right up to you, and stop with their backs turned.", [
        ("Strike!", "", 0, AMBUSH, AMBUSH, ""),
        ("Stay hidden and let them go.", "", 0, END, END, ""),
    ], N),
    1807: ("The drift collapses on top of you with a soft whump. When you dig your way out, three spears are pointed at "
           "your nose.", [("...Morning.", "", 0, FIGHT, FIGHT, "")], narr(emote=LAUGH)),

    # ------------------------------------------------------------------ 19 Winter Wolves
    1901: ("Two winter wolves, white as the drifts, worry at a frozen elk carcass in a hollow below the trail. One lifts "
           "its head, nose working, and the other stops chewing.", [
        ("Wet a finger and check the wind.", "Survival", 12, 1902, 1903, "", ONCE),
        ("Toss them the dried meat from your pack and back away.", "Animal Handling", 14, 1904, 1905, "", ONCE),
        ("Rise up, roar, and make yourself as big as you can.", "Intimidation", 15, 1906, 1905, "", ONCE),
        ("Skirt the hollow, low and quiet, and get behind them.", "Stealth", 15, 1907, 1908, "",
         {"adv": "downwind", "once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their meal.", "", 0, END, END, ""),
    ], N),
    1909: ("The wolves go back to the elk, but one keeps an ear turned your way.", [
        ("Toss them the dried meat from your pack and back away.", "Animal Handling", 14, 1904, 1905, "", ONCE),
        ("Rise up, roar, and make yourself as big as you can.", "Intimidation", 15, 1906, 1905, "", ONCE),
        ("Skirt the hollow, low and quiet, and get behind them.", "Stealth", 15, 1907, 1908, "",
         {"adv": "downwind", "once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to their meal.", "", 0, END, END, ""),
    ], N),
    1902: ("The wind's coming up the hollow toward you. They can't smell you - not yet.", [("Good.", "", 0, 1909, 1909, "")],
           narr(sets="downwind")),
    1903: ("You lick a finger and hold it up. Somewhere below, a wolf sneezes - and looks straight at you.",
           [("...Hello.", "", 0, 1909, 1909, "")], N),
    1904: ("The meat lands in the snow. Both wolves look at it, then at you, then back at the meat. Food that isn't "
           "frozen solid wins. You back away while they squabble over it.", [("Enjoy.", "", 0, PEACE, PEACE, "")], N),
    1905: ("The wolves don't take it the way you meant. Hackles up, they come for you.",
           [("Here they come!", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
    1906: ("You throw your arms wide and roar. The wolves weigh up the elk against you - and drag what's left of the elk "
           "off into the trees.", [("And stay off my trail.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    1907: ("You work your way round the lip of the hollow until you're right behind them.", [
        ("Strike!", "", 0, AMBUSH, AMBUSH, ""),
        ("Leave them be and slip away.", "", 0, END, END, ""),
    ], N),
    1908: ("Snow crunches under your boot. Two white heads snap round.", [("Ah.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 20 Stalked
    2001: ("You've had the feeling of being watched for a while now. Then you see them: two snow leopards on the rocks "
           "above the path, tails twitching, pacing you step for step.", [
        ("Stop, and work out where they'd jump from.", "Perception", 13, 2002, 2003, "", ONCE),
        ("Recall what you know of hunting cats.", "Nature", 13, 2004, 2005, "", ONCE),
        ("Put your back to a boulder and stare them down.", "Intimidation", 16, 2006, 2007, "",
         {"adv": "pounce", "once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk on and hope.", "", 0, END, END, ""),
    ], N),
    2008: ("The leopards keep pace above you, closer now.", [
        ("Recall what you know of hunting cats.", "Nature", 13, 2004, 2005, "", ONCE),
        ("Put your back to a boulder and stare them down.", "Intimidation", 16, 2006, 2007, "",
         {"adv": "pounce", "once": True}),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk on and hope.", "", 0, END, END, ""),
    ], N),
    2002: ("There - a ledge just ahead where the path pinches in. That's where they mean to drop on you. With your back to "
           "the big boulder short of it, they'd have to come at you head on.", [("Then that's where I stand.", "", 0, 2008, 2008, "")],
           narr(sets="pounce")),
    2003: ("You stop to look - and lose sight of one of them altogether.", [("Not good.", "", 0, 2008, 2008, "")], N),
    2004: ("Big cats stalk the weak and the lame. Stand tall, walk steady, never run. You square your shoulders and walk on "
           "at an even pace - and after a while, first one and then the other peels away into the rocks.",
           [("Good kitties.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2005: ("Was it 'run' or 'don't run'? While you're thinking, they drop.", [("Wait -", "", 0, FIGHT, FIGHT, "")],
           narr(emote=ROAR)),
    2006: ("You set your back to the rock and meet their eyes, one and then the other. A long, cold minute. Then they decide "
           "you're not worth the trouble.", [("Not today.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2007: ("You stare. They stare. Then they jump.", [("Of course.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 21 The Rampaging Boar
    2101: ("A crag boar the size of a pony is tearing up the snow where a farmer's fence used to be, its hide bristling with "
           "broken arrows. It stops. It has seen you. It lowers its head and paws the ground.", [
        ("Talk low and steady, and get close enough to pull the arrowheads.", "Medicine", 15, 2102, 2103, "", ONCE),
        ("Grab it by the tusks and wrestle it to a standstill.", "Athletics", 16, 2104, 2103, "", ONCE),
        ("Wait for the charge, then sidestep at the last moment.", "Acrobatics", 14, 2105, 2106, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back off slowly.", "", 0, END, END, ""),
    ], N),
    2102: ("It huffs and trembles, but it lets you work. One by one the arrowheads come out. When the last one is gone it "
           "shakes itself like a dog, gives you a long look, and trots away, limping only a little.",
           [("Mind the farmers.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2103: ("The boar squeals with rage and comes at you.", [("Here it comes!", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
    2104: ("You catch the tusks and plant your feet. It drives you back a yard, two yards - and stops, sides heaving. You let "
           "go. It decides, wisely, to be somewhere else.", [("Good choice.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2105: ("It charges. You step aside at the last instant and it thunders past into a boulder with a crack you feel in your "
           "teeth. It staggers, dazed.", [("Now!", "", 0, AMBUSH, AMBUSH, "")], narr(emote=EXCLAIM)),
    2106: ("You step aside a moment too late.", [("Oof.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 22 Trogg Trail
    2201: ("The trail narrows between two boulders, with a scree slope rising on your left. It's too quiet. A pebble "
           "rattles down the slope and stops at your feet.", [
        ("Stop and look up the slope.", "Perception", 14, 2202, 2203, "", ONCE),
        ("Check the trail for tracks.", "Investigation", 13, 2202, 2203, "", ONCE),
        ("Bellow up at the rocks: 'I see you!'", "Intimidation", 16, 2204, 2205, "", ONCE),
        ("Walk on.", "", 0, 2205, 2205, ""),
        ("Turn back.", "", 0, END, END, ""),
    ], N),
    2202: ("There: two troggs flattened behind a ridge of rock above you, armfuls of stones ready.", [
        ("Shout 'Ambush! Spread out and surround them, lads!' as if you weren't alone.", "Deception", 15, 2204, 2205, "", ONCE),
        ("Circle up the slope behind them.", "Stealth", 15, 2206, 2205, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn back.", "", 0, END, END, ""),
    ], narr(sets="spotted")),
    2203: ("Nothing. Probably nothing. Probably.", [
        ("Bellow up at the rocks: 'I see you!'", "Intimidation", 16, 2204, 2205, "", ONCE),
        ("Walk on.", "", 0, 2205, 2205, ""),
        ("Turn back.", "", 0, END, END, ""),
    ], N),
    2204: ("A startled hoot from above, the clatter of dropped stones - and two troggs scramble away over the ridge.",
           [("Thought so.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2205: ("Stones come down like hail and two troggs come down after them.", [("Ambush!", "", 0, FIGHT, FIGHT, "")],
           narr(emote=ROAR)),
    2206: ("You come up behind them while they're still watching the trail.", [
        ("Strike!", "", 0, AMBUSH, AMBUSH, ""),
        ("Leave them waiting and slip away.", "", 0, END, END, ""),
    ], N),

    # ------------------------------------------------------------------ 23 Frostmane Outriders
    2301: ('"Halt, little one." A Frostmane headhunter steps into the road, a troll outrider at his shoulder. "Dis be '
           'Vejrek\'s road now. Everybody pay de toll."', [
        ("What toll?", "", 0, 2302, 2302, "", ONCE),
        ("The toll's paid. Vejrek's own seer waved me through.", "Deception", 15, 2303, 2304, "", ONCE),
        ("Frostmane tolls are paid in salt, not coin. That's the old custom.", "History", 14, 2305, 2306, "", ONCE),
        ("(Hand over the pouch of rock salt.)", "", 0, 2309, 2309, "", need("found:salt", once=True)),
        ("(Pay them.)", "", 0, 2307, 2307, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn back.", "", 0, END, END, ""),
    ], {"emote": POINT}),
    2308: ('"Well?" The headhunter taps his axe on his palm.', [
        ("The toll's paid. Vejrek's own seer waved me through.", "Deception", 15, 2303, 2304, "", ONCE),
        ("Frostmane tolls are paid in salt, not coin. That's the old custom.", "History", 14, 2305, 2306, "", ONCE),
        ("(Hand over the pouch of rock salt.)", "", 0, 2309, 2309, "", need("found:salt", once=True)),
        ("(Pay them.)", "", 0, 2307, 2307, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Turn back.", "", 0, END, END, ""),
    ]),
    2302: ('"Everything you carry," the headhunter says pleasantly. "And maybe de {{robe. Vejrek like a nice robe|shiny shield. Vejrek like a nice shield}}."',
           [("I see.", "", 0, 2308, 2308, "")], {"emote": LAUGH, "patience": -1}),
    2303: ('The outrider mutters something in Zandali. The headhunter scowls. "...De seer, eh? Fine. Go. And tell de seer '
           'we want our cut."', [("I'll tell them.", "", 0, PEACE, PEACE, "")], {"emote": NO}),
    2304: ('"De seers do not wave anybody anywhere." The headhunter grins. "Liar pay double."',
           [("Ah.", "", 0, FIGHT, FIGHT, "")], {"emote": POINT}),
    2305: ('The headhunter blinks. The outrider snorts with laughter. "...Salt. Dis one know de salt-toll." He shakes his head, '
           'half amused. "Nobody know de salt-toll any more. Go on, salt-knower."', [("Thank you.", "", 0, PEACE, PEACE, "")],
           {"emote": LAUGH}),
    2306: ('"SALT?" The headhunter looks at you as if you\'ve lost your mind. "De toll is EVERYTHING, little one."',
           [("Worth a try.", "", 0, 2308, 2308, "")], {"emote": RUDE, "patience": -1}),
    2307: ("You hand over a fistful of coins. The headhunter bites one, pockets the lot, and waves you past with a mocking "
           'bow. "Vejrek thank you for your gift."', [("...You're welcome.", "", 0, SOUR, SOUR, "")], {"emote": BOW}),
    2309: ('The headhunter opens the pouch, sniffs, and his eyebrows climb. "...Real salt. Old-way toll." He tucks it away '
           'almost reverently and stands aside. "You pay proper, little one. Go."', [("Thank you.", "", 0, PEACE, PEACE, "")],
           {"emote": BOW}),
    2390: ('"Enough talk." The headhunter hefts his axe. "We take de toll from de body."',
           [("So be it.", "", 0, FIGHT, FIGHT, "")], {"emote": ROAR}),

    # ------------------------------------------------------------------ 24 The Honey Thief
    2401: ("A young black bear has its whole head stuffed inside an abandoned hunter's pack, rooting for something sweet. "
           "Its rump is towards you and its stubby tail is wagging. It hasn't noticed you at all.", [
        ("Tiptoe past.", "Stealth", 13, 2402, 2403, "", ONCE),
        ("Make a low, calm noise so it knows you're there.", "Animal Handling", 13, 2404, 2405, "", ONCE),
        ("Toss the honeycomb you found well away from the trail.", "", 0, 2406, 2406, "", need("found:honeycomb", once=True)),
        ("Throw a stone at it.", "", 0, 2405, 2405, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave it to its feast.", "", 0, END, END, ""),
    ], N),
    2402: ("You ease past with your heart in your mouth. The bear keeps rooting. Behind you, you hear a happy, muffled "
           "slurp.", [("Enjoy your honey.", "", 0, PEACE, PEACE, "")], N),
    2403: ("A stick snaps. The bear's head comes out of the pack, sticky with honey, and it is NOT pleased to be "
           "interrupted.", [("Sorry!", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
    2404: ("You hum, low and steady. The bear's ears twitch. It backs out of the pack, looks at you with honey dripping off "
           "its nose, decides you're not worth the bother, and ambles off with the honeycomb in its jaws.",
           [("Fair trade.", "", 0, PEACE, PEACE, "")], narr(leaves="0")),
    2406: ("The honeycomb lands in the snow with a soft thump. The bear's head comes out of the pack, nose working. It "
           "looks at the honeycomb, looks at you, and lollops off after the better prize.", [("Enjoy.", "", 0, PEACE, PEACE, "")],
           narr(leaves="0")),
    2405: ("The bear spins round, honey everywhere, and charges.", [("Oh no.", "", 0, FIGHT, FIGHT, "")], narr(emote=ROAR)),
}


# ---- the wager: a game of chance instead of a fight (dialogue_defs.wager; DndTavern.cpp OpenWager)
from dialogue_defs import (BOW, CHEER, END, FIGHT, LAUGH, NO, ONCE, PEACE, QUESTION, ROAR, RUDE, SHOUT,  # noqa: E402
                           SOUR, add_to_hub, pay, wager)
add_to_hub(DIALOGUE, 2301, wager('Roll you for the toll. I win, I walk free. You win, you take my silver.', "dice", 300, 2371, 2372))
DIALOGUE.update({
    2371: ('The headhunter stares at the bones, then spits in the snow. "De spirits be cursed today." He waves you past. "Go on, little one. Vejrek never hear \'bout dis."', [
        ("My thanks to the spirits.", "", 0, PEACE, PEACE, ""),
    ], {"emote": NO}),
    2372: ('"De spirits be wit\' me!" He sweeps up your silver. "An\' de toll still be owed, mon."', [
        pay('(Pay the toll on top.)', 300, SOUR),
        wager('Double or nothing.', "dice", 600, 2371, 2373, ONCE),
        ('Then I take it back.', "", 0, FIGHT, FIGHT, ""),
        ('(Turn back, lighter.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
    2373: ('"Ya keep bringin\' me silver, I keep takin\' it." His outrider grins. "Now pay de toll - or bleed."', [
        pay('(Pay the toll.)', 300, SOUR),
        ('Bleed, then.', "", 0, FIGHT, FIGHT, ""),
        ('(Turn back.)', "", 0, END, END, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Coppervein claim (tools/story.py, thread "copperveins"). A peaceful rescue at the quarry ends in
# a word with the freed dwarf, who is Grumbold's brother; what you can tell him depends on how things went at the claim.
from dialogue_defs import need as _need  # noqa: E402
DIALOGUE[1506] = (DIALOGUE[1506][0], [("Are you hurt?", "", 0, 1511, 1511, "")], DIALOGUE[1506][2])
DIALOGUE[1508] = (DIALOGUE[1508][0], [("Sorry about the cart.", "", 0, 1511, 1511, "")], DIALOGUE[1508][2])
DIALOGUE.update({
    1511: ("\"Hurt? Me pride, mostly.\" He works the shackle off his ankle and rubs the red ring under it. \"Thalgrim "
           "Coppervein, and in yer debt. Me brother Grumbold'll not believe a word o' this. He's off in Coldridge, sittin' "
           "on a claim he paid every coin he had for - bought it off some smooth-tongued fella in Kharanos.\"", [
        ("Grumbold's claim is fool's gold. He knows now - he's gone after the man who sold it.", "", 0, 1512, 1512, "",
         _need("story:grumbold_knows")),
        ("Grumbold is dead. It came to a fight at his claim.", "", 0, 1513, 1513, "", _need("story:grumbold_dead")),
        ("I met your brother. He thought I was kin, and went back to his digging.", "", 0, 1514, 1514, "",
         _need("story:grumbold_kin")),
        ("Get yourself home, Thalgrim.", "", 0, PEACE, PEACE, ""),
    ], {"story": "thalgrim_freed,lean+1"}),
    1512: ("Thalgrim's face goes still, and then very hard. \"Fool's gold. And a fella who 'left in a hurry'.\" He "
           "picks the cart handle up again and weighs it. \"Then Grumbold'll not be lookin' alone. Two Copperveins "
           "make a lot o' noise, friend. Someone in Kharanos is about to hear it.\"", [
        ("Good hunting.", "", 0, PEACE, PEACE, ""),
    ], {"story": "copperveins_hunt"}),
    1513: ("For a long moment Thalgrim says nothing at all. Then he sets the cart handle down, very carefully, as if it "
           "might break. / \"He always did dig in where he wasn't wanted.\" He doesn't look at you again. \"Thank ye for "
           "the chain. I'll find me own way home.\"", [
        ("I'm sorry.", "", 0, PEACE, PEACE, ""),
    ], {"story": "thalgrim_mourns,rep:ironforge-1", "emote": NO}),
    1514: ("\"Kin, was it?\" Thalgrim barks a laugh. \"That'd be Grumbold - he'd call a yeti cousin if it bought him "
           "an ale.\" He spits. \"Still diggin', though. Somebody ought to look at that seam o' his with clear eyes.\"", [
        ("Somebody ought to.", "", 0, PEACE, PEACE, ""),
    ], {"emote": LAUGH}),
})


# ---- the story: the Exiles of Gnomeregan (tools/story.py, thread "exiles")
from dialogue_defs import PEACE as _P11, add_to_hub as _hub11, need as _need11, story_on as _story11  # noqa: E402
_story11(DIALOGUE, 1403, "fimble_left,lean+1")
_story11(DIALOGUE, 1406, "fimble_left")
_hub11(DIALOGUE, 1401, ("There's a tinker in Coldridge called Fizzik. Warm camp, hot food, and he needs hands that know "
                        "a spanner.", "", 0, 1412, 1412, "", _need11("story:fizzik_friend", once=True)))
DIALOGUE.update({
    1412: ("\"A tinker?\" The gnome lowers the wrench an inch. \"A real one? With a workshop?\" Behind him the other two "
           "have stopped muttering. \"Hot food,\" one of them says, wonderingly, as if it's a word from a language he "
           "used to speak. The leader looks at them, and at the cave, and makes up what's left of his mind. \"Coldridge. "
           "Right. Which way is Coldridge?\"", [
        ("(Point the way.)", "", 0, _P11, _P11, ""),
    ], {"leaves": "0", "story": "fimble_to_fizzik,lean+1"}),
})


# ---- the story: the Frostmane (tools/story.py, thread "frostmane")
from dialogue_defs import (EXCLAIM as _EX20, PEACE as _P20, add_to_hub as _hub20, need as _need20,  # noqa: E402
                           story_on as _story20)
_story20(DIALOGUE, 1103, "seers_vision")
_story20(DIALOGUE, 1105, "seers_turn,rep:frostmane+1")
_story20(DIALOGUE, 1107, "seers_turn,rep:frostmane+2,lean+1")
_story20(DIALOGUE, 1108, "seers_fooled")
_story20(DIALOGUE, 1602, "vejrek_respects_you")
_story20(DIALOGUE, 1608, "vejrek_rises,lean-1")
_story20(DIALOGUE, 1610, "vejrek_mocks_you")
for _n in (2305, 2309):
    _story20(DIALOGUE, _n, "salt_toll,rep:frostmane+1")
_story20(DIALOGUE, 2307, "toll_paid")
_hub20(DIALOGUE, 1601, ("Your seers on Shimmer Ridge know what's in the weed you send them, Vejrek. Soon the whole tribe "
                        "will.", "", 0, 1613, 1613, "", _need20("story:seers_turn", once=True)))
DIALOGUE.update({
    1612: ("A huge Frostmane troll lounges on a throne of stacked ram skulls - and round his neck, on a thong, hang a "
           "set of long, frost-white claws. Grik'nir's. / \"Some little liar tell Grik'nir dat Vejrek be chief,\" he "
           "says, and grins. \"So Grik'nir come here to kill Vejrek. Now Vejrek IS chief.\" He strokes the claws. "
           "\"Vejrek should thank de little liar. Was it you?\"", list(DIALOGUE[1601][1]), {"emote": _EX20}),
    1613: ("Vejrek laughs - and then sees the hide-skinners. They have stopped scraping. They are looking at him the way "
           "the seers looked at their bowl, the morning they understood. / \"De black weed,\" says one, slowly. \"From "
           "you. For de seers.\" They put down their knives and walk out of the camp without another word. Vejrek "
           "watches them go. He looks at his crown, and at you, and for the first time he looks small. When you come "
           "back past the camp later, the throne of skulls is empty.", [
        ("(Leave him to it.)", "", 0, _P20, _P20, ""),
    ], {"leaves": "0", "story": "vejrek_shamed,vejrek_gone,rep:frostmane+1"}),
    2310: ("A Frostmane headhunter steps into the road, a troll outrider at his shoulder - and then just stands there, "
           "as if he's forgotten the words. / \"Dis be...\" He looks at the outrider. The outrider shrugs. \"Dis be "
           "nobody's road now, little one. Vejrek be gone.\" He scratches his tusk. \"Still. A toll be a toll. "
           "Probably.\"", list(DIALOGUE[2301][1])),
})
