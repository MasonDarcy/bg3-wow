"""The Watch (SPOILERS: who says what, and what they give). Dun Morogh's guard posts were dozens of identical
"Ironforge / Dun Morogh / Coldridge Mountaineers" and "Ironforge Guards"; one person now stands at each post, with their
own name, look and talk (a townsfolk role keyed to their name: tools/townsfolk.py builds the dialogue). Every other
copy is removed. Built into the world SQL by tools/make_world_sql.py (after the strip, like the shops).

guard: (spawn guid, stock entry it was, female?, name, title, (gift copper, item), card text, after text,
        greeting, [asides (question, answer)], [two checks (text, skill, dc)], win, lose)
"""

GENERIC = [727, 13076, 853, 5595]   # the copy-paste guards: every spawn of these in the area not listed below goes
ENTRY_BASE = 9101001                # the new creature_template entries, one per guard
MALE, FEMALE = 1598, 1608           # dwarf mountaineer models
GATE_MODELS = [3524, 3525, 3526, 3527]

GUARDS = [
    # ---------------------------------------------------------------- Coldridge Valley
    (327, 853, True, "Sergeant Hilde Brassjaw", "Coldridge Watch", (0, 118),
     "A healing draught from the sergeant's own belt.",
     '"Back again? Good. Means you\'re still breathing."',
     '"Halt. Name, business, and whether you\'ve been bitten by anything. ...Fine. What do you want?"',
     [("You run this post?", '"Run it, sweep it, cook for it and bury its dead, when it comes to that. Twelve of us '
                            'were posted here at first frost. You\'re looking at the ones who are left."'),
      ("Where did the rest go?", '"Some to the trolls. Some to the pass when the gates shut and nobody came to relieve '
                                 'us. I don\'t blame them. Much."')],
     [("(Snap to attention and give a crisp report on the valley.)", "Persuasion", 13),
      ("(Patch the split strap on her shield while she watches.)", "Sleight of Hand", 12)],
     'Brassjaw\'s mouth twitches - it might be a smile. She unhooks a red vial from her belt. "You\'ll need this more '
     'than me. Don\'t make me regret it."',
     '"Hm." She turns back to the road. "Dismissed."'),
    (329, 853, False, "Old Tam Kettlebeard", "Coldridge Watch", (600, 0),
     "A few coins - Tam's winnings from a card game he swears he didn't cheat at.",
     '"Ah, it\'s you. Come to hear the rest of the story? No? Pity."',
     '"Eh? Oh - a visitor. Sit, sit. Not on that, it\'s my lunch. What can old Tam do for you?"',
     [("How long have you been on the Watch?", '"Forty-one years. Started when the Anvilmar walls were new and my '
                                               'beard was red. Now look at the both of us."'),
      ("Any advice for someone new to the valley?", '"Never trust a quiet trogg, never pet a wolf, and never, ever '
                                                     'play cards with a gnome."')],
     [("(Let him tell the story about the yeti and the cheese wheel. All of it.)", "Insight", 12),
      ("(Recite the old Anvilmar founding-ballad with him, verse for verse.)", "Performance", 13)],
     'Tam wipes his eyes, laughing. "Nobody\'s sat through that whole thing in twenty years!" He presses some coins on '
     'you. "Here. For your patience. Gods know you earned it."',
     '"Eh, you young ones. No time for anything." He goes back to his lunch.'),
    (353, 853, True, "Brenna Stoutvale", "Coldridge Watch", (0, 2139),
     "Brenna's spare belt knife - a plain, well-kept dagger.",
     '"Road\'s quiet today. Let\'s keep it that way."',
     '"Hold up. You\'re walking like you\'ve somewhere to be. Where\'s that, then?"',
     [("What are you watching for?", '"Wolves crossing from the east slopes, mostly. They follow the road at dusk - '
                                    'easier walking than the drifts. Same as us."')],
     [("(Point out the fresh wolf tracks she missed crossing the road behind her.)", "Perception", 13),
      ("(Tell her which way the pack will move tonight, from the wind and the tracks.)", "Survival", 13)],
     'She crouches by the tracks and swears softly. "Missed that. Wouldn\'t have, an hour ago." She flips her belt '
     'knife and offers it hilt-first. "Take it. You\'ve sharper eyes than I have today."',
     '"Aye, well. I\'ve been watching this road three years. I think I\'d know." She waves you on.'),
    (410, 853, False, "Corporal Durn Ashgrip", "Coldridge Watch", (900, 0),
     "Durn's share of a toll the Watch hasn't been collecting.",
     '"Hearth\'s still lit. I checked."',
     '"Anvilmar\'s hall. Warm in here, at least - wipe your boots, the abbot\'s particular about his floors. What\'s '
     'your business?"',
     [("Is it always this busy?", '"Since the king shut the gates? Every cold soul in the valley ends up at our hearth. '
                                  'Can\'t say I blame them."'),
      ("Why the long face?", '"Because I\'m guarding a fireplace, friend. Nobody writes songs about that."')],
     [("(Convince him the Watch owes you a scout\'s fee for news from the valley.)", "Deception", 14),
      ("(Help him heave the frozen ale casks down the cellar stair.)", "Athletics", 12)],
     'Durn grins for the first time. "Fair\'s fair." He counts some coins out of a little tin. "Don\'t tell the '
     'sergeant where you got them."',
     '"Nice try." He leans back against the pillar. "Off you go."'),

    # ---------------------------------------------------------------- the roads of Dun Morogh
    (291, 727, False, "Gorrim Flintwhistle", "The Mountain Watch", (0, 118),
     "A healing draught, from Gorrim's 'emergency' pouch.",
     '"Still alive! Told you the road was the safe part."',
     '"Wheet-wheeoo! Ha - got you. Everyone jumps. What brings you up from the valley?"',
     [("What was that whistle?", '"Signal whistle. Three short means trolls, two long means troggs, one long and a '
                                 'warble means come and look at this marvellous bird I\'ve found."')],
     [("(Whistle the trolls-signal back at him, perfectly.)", "Performance", 12),
      ("(Spot the bird he\'s been looking for all morning.)", "Perception", 12),
      ],
     'Gorrim slaps his knee. "Ha! Someone with an ear!" He digs a red vial out of his pouch. "For emergencies. Like '
     'meeting someone with an ear."',
     '"Hm. Close. Not quite." He turns back to the sky, whistling.'),
    (229, 727, True, "Mira Coldforge", "The Mountain Watch", (1200, 0),
     "Mira's bounty money for a trogg she says you basically caught.",
     '"Any more trogg sign on your travels? No? Good."',
     '"You come up the west road? See anything with too many teeth and not enough manners?"',
     [("You've been hunting troggs?", '"One trogg. A big one, with a dented helm on its head - MY dented helm. Took it '
                                      'from my tent while I slept. I\'d like it back. With interest."')],
     [("(Work out from the scraps on the road which way the helm-thief went.)", "Investigation", 13),
      ("(Tell her where a trogg would take something shiny.)", "Survival", 13)],
     'Mira\'s eyes light up. "That\'s it - that\'s the hole!" She hands you a little purse. "The bounty. Half of it, '
     'anyway. I\'ll have the other half out of the trogg."',
     '"No... no, that\'s not it." She goes back to scanning the slopes.'),
    (212, 727, False, "Captain Bolvar Thaneshield", "The Mountain Watch", (2000, 0),
     "Watch pay, for an irregular the captain has decided to recognise.",
     '"Irregular. Good to see you."',
     '"I\'ve no time for idle travellers. If you\'re here to help, speak. If not, the tavern\'s that way."',
     [("What does the Watch need?", '"Eyes. Swords. Supplies. Relief from Ironforge, which isn\'t coming - not with a Dark Iron on the throne. '
                                    'Mostly, people who do what they say they\'ll do."'),
      ("What's happening in Ironforge?", '"A Dark Iron regent on the High Seat. I don\'t question it. Out loud."')],
     [("(Tell him plainly what you've seen in the valleys, and what you'll do about it.)", "Persuasion", 14),
      ("(Recite the Watch's old oath of the Mountain, word for word.)", "History", 13)],
     'Thaneshield studies you for a long moment, then nods once. "Irregulars get paid. Don\'t make me sorry." A purse '
     'of Watch silver lands in your hand.',
     '"Words are cheap. Come back when you\'ve done something." He turns to his maps.'),
    (4133, 727, True, "Ysolde Granitebrow", "The Mountain Watch", (0, 2504),
     "Ysolde's old hunting bow. She has a better one.",
     '"Keep your bowstring dry."',
     '"Slowly. I\'ve had an arrow on the string since you came over that rise. Who are you?"',
     [("You saw me coming?", '"From half a mile. You walk like a rockslide. Everyone down there does."')],
     [("(Step back out of her sight, and come back without her hearing you.)", "Stealth", 14),
      ("(Talk her into putting the arrow away.)", "Persuasion", 12)],
     'Ysolde laughs and unstrings a second bow from her pack. "Here. Something to practise with. Old, but it shoots '
     'true."',
     '"Hmph." The arrow doesn\'t move. "On your way, then."'),
    (4479, 727, False, "Brannoc Ironsong", "The Mountain Watch", (0, 858),
     "A potion of greater healing - Brannoc's last.",
     '"The road east is still shut, friend. For now."',
     '"East road\'s closed past here. You\'ll have to turn back - unless you\'ve something to say to me first."',
     [("Why is the east road closed?", '"Rockfalls on the old road, and worse things moving in the hills past them. '
                                       'Nobody goes through till the valleys behind us are quiet."'),
      ("You look tired.", '"Six days on, no relief. My partner walked to Kharanos for supplies. Four days ago."')],
     [("(Take his watch for an hour so he can sleep.)", "Perception", 13),
      ("(Look at the wound he's been hiding under his cloak.)", "Medicine", 13)],
     'Brannoc wakes stiff and grateful. "First real sleep in a week." He presses a heavy flask into your hands. '
     '"Greater draught. Keep it for something worse than me."',
     '"No. I\'ll manage." He pulls his cloak tighter.'),
    (4067, 727, True, "Kessa Hammerfall", "The Mountain Watch", (0, 2134),
     "A handaxe from the depot stores, no questions asked.",
     '"Depot\'s still standing. Thanks for asking."',
     '"Depot guard. If you\'re after the steam tank, it doesn\'t run. If you\'re after the stores, they\'re counted. '
     'What else is there?"',
     [("A steam tank?", '"A gnome left it here years ago and said he\'d be back for it. It\'s rusted to the rails now. '
                       'I\'ve grown fond of it."')],
     [("(Find what's actually missing from the depot's count.)", "Investigation", 12),
      ("(Get the old steam tank's whistle working again.)", "Athletics", 14)],
     'Kessa whoops. "THAT\'S what was short!" She unlocks a crate and hands you a handaxe. "Spare stock. Officially '
     'it was never here."',
     '"Hm. Count looks right to me." She locks the crate.'),
    (150, 727, False, "Dagran Stonefist", "The Mountain Watch", (700, 0),
     "Dagran's wager - a bet he lost fair and square.",
     '"Arm\'s still sore. Don\'t gloat."',
     '"Halt. This is the road to the city gates, and the gates are shut. What d\'you want?"',
     [("Why guard a shut gate?", '"Because if I stop, someone\'ll try it. And then I\'ll have to explain to the king '
                                 'why there\'s a fool stuck in his portcullis."')],
     [("(Bet him you can out-wrestle him.)", "Athletics", 14),
      ("(Bet him you can stare him down.)", "Intimidation", 13)],
     'Dagran blinks first - and roars laughing. "Done! Done, you win!" He pays up with good grace. "First time this '
     'month I\'ve lost. Feels good, actually."',
     '"HA!" He slaps you on the back hard enough to rattle teeth. "Better luck next time."'),
    (2283, 727, True, "Pell Brightanvil", "The Mountain Watch", (500, 118),
     "A healing draught and a few coins from Pell's patrol pay.",
     '"Same loop, same snow. Wouldn\'t have it any other way. Would have it SLIGHTLY other ways."',
     '"Oh! Hello! Sorry - I\'m on patrol, I have to keep walking. Walk with me?"',
     [("You walk the same loop every day?", '"Six years. I know every stone on it. I\'ve named most of them. That one\'s '
                                            'Gerald. Gerald\'s been moved, and I\'d like to know who by."')],
     [("(Work out who moved Gerald - and why.)", "Investigation", 13),
      ("(Keep pace with her all the way round without slipping.)", "Acrobatics", 12)],
     'Pell beams. "You\'re the first person who\'s kept up!" She digs in her pack. "Here - patrol rations. Well, the '
     'useful bits."',
     '"Oh. Well. Maybe next time!" She hurries on.'),
    (161007, 727, False, "Hrodar the Watcher", "The Mountain Watch", (1500, 0),
     "A bag of coins Hrodar says the mountain gave him.",
     '"The mountain remembers you."',
     '"You climbed all the way up here? Hm. Most turn back. Sit. Look. Tell me what you see."',
     [("Why are you posted so high?", '"From here I can see three valleys and the smoke of every troll fire in them. '
                                      'Nobody comes here but the wind. And now you."')],
     [("(Sit with him, and read the valleys below the way he does.)", "Perception", 13),
      ("(Tell him what the old runes on his lookout stone mean.)", "Religion", 13)],
     'Hrodar nods slowly. "You see it too." He presses a bag of coins into your hand. "Found them under that stone '
     'years back. The mountain gives. Pass it on."',
     '"Hm. Not yet." He turns back to the view.'),

    # ---------------------------------------------------------------- the city gates
    (145, 5595, False, "Warden Torvald Grimbrand", "Gate Warden", (0, 2362),
     "A Watch shield, slightly dented, entirely serviceable.",
     '"Mind the Dark Irons inside. They mind you."',
     '"The gates are open, citizen. By order of the regent." He says the word like it tastes of ash.',
     [("What happened in there?", '"The king\'s gone - turned to stone at the Great Forge, they say. And his '
                                  'daughter came up from Blackrock with an army of Anvilrage at her back and sat '
                                  'herself on the High Seat. We stand our posts. We wait."'),
      ("Whose side are you on?", '"The king\'s. Always the king\'s." He doesn\'t say which king.')],
     [("(Stand as still and silent as he does, for as long as he does.)", "Insight", 14),
      ("(Name every one of the old gate-kings carved above the arch.)", "History", 13)],
     'The warden\'s face doesn\'t move. Then he reaches behind him and hands you a shield. "Spare. From the gate '
     'stores. You\'ve the patience of a warden. Wear it like one."',
     '"Move along, citizen."'),
    (140, 5595, False, "Warden Brodd Ironhelm", "Gate Warden", (0, 118),
     "A healing draught from the gatehouse stores.",
     '"Still standing. For now."',
     '"Go in, if you must. The regent lets anyone in. It\'s getting out again that worries me."',
     [("Is it safe in there?", '"Safe? There\'s Anvilrage in the halls, cultists in the caves, gnomes starving in '
                               'Tinker Town and every faction in the world sharpening knives. But the beer\'s still '
                               'good."')],
     [("(Ask nicely. Very, very nicely.)", "Persuasion", 15),
      ("(Talk him into telling you a little of what goes on inside.)", "Deception", 13)],
     'Brodd snorts. "...Nobody\'s asked that nicely in months." He hands you a red vial. "Here. Still can\'t let you '
     'in. Sorry."',
     '"Nobody passes." He doesn\'t even blink.'),

    # ---------------------------------------------------------------- the eastern camps and the north
    (4471, 13076, True, "Aldrena Frostbeard", "The Mountain Watch", (0, 118),
     "A healing draught, with the camp's thanks.",
     '"Camp\'s holding. You helped."',
     '"Welcome to the camp. Mind the fire, mind the rams, and don\'t touch the stew. What do you need?"',
     [("What's this camp for?", '"Holding the road east. Feeding everyone who holds it. Mostly the second one."'),
      ("Is the stew that bad?", '"It\'s that good. There isn\'t enough of it."')],
     [("(Settle the argument between two mountaineers over the last bowl of stew.)", "Persuasion", 12),
      ("(Calm the restless ram that keeps kicking the supply cart.)", "Animal Handling", 12)],
     'Aldrena laughs. "Peace in camp. Rarer than gold." She gives you a vial from the camp stores. "Take it. You '
     'earned your bowl too, but you\'re not getting it."',
     '"Hmph. Leave it, I\'ll sort it." She goes back to the stew.'),
    (4159, 13076, False, "Olgar Deepbarrel", "The Mountain Watch", (800, 0),
     "Olgar's 'tax' on passing travellers, returned with interest.",
     '"Road\'s yours, friend. No toll for you."',
     '"Road toll! One copper per leg, two per wheel, three per... hm. What are you, exactly?"',
     [("There's a toll?", '"There is now. Captain doesn\'t know about it. The captain doesn\'t need to know about '
                          'everything."')],
     [("(Tell him you're the captain's inspector.)", "Deception", 13),
      ("(Make it very clear you won't be paying.)", "Intimidation", 13)],
     'Olgar goes pale, then red. "No toll! Never was a toll! Here - here, have it all back." He empties his tin into '
     'your hands.',
     '"Ha. Thought not." He folds his arms. "Pay or walk round."'),
    (6336, 13076, True, "Gilda Stormhammer", "The Mountain Watch", (0, 15807),
     "A light crossbow from the post's armoury.",
     '"Loch Modan waits beyond the hills. Earn it."',
     '"Far enough. Past this ridge is the road to Loch Modan, and it\'s not for the green. Prove you\'re not."',
     [("What's in Loch Modan?", '"Trouble that eats the green for breakfast. Clear Dun Morogh first. Then we\'ll talk."')],
     [("(Show her what you can do with a crossbow at fifty paces.)", "Athletics", 14),
      ("(Read her - is she really guarding the road, or waiting for someone?)", "Insight", 13)],
     'Gilda nods, impressed despite herself. "Fine. You\'ll need better than a stick when you go over." She hands you a '
     'light crossbow. "Bring it back with fewer bolts and more stories."',
     '"Not yet." She goes back to watching the ridge.'),
    (3028, 13076, False, "Borin Icewater", "The Mountain Watch", (1000, 0),
     "Coins from the bottom of the lake. Borin's fishing has its rewards.",
     '"Fish are biting! ...No they\'re not."',
     '"Shh! You\'ll scare the fish. ...There aren\'t any fish. But you might scare them anyway. What?"',
     [("You're fishing on watch?", '"I\'m WATCHING the lake. With a line in it. It\'s called multitasking, gnomes '
                                   'taught me that."')],
     [("(Work out from the cracks in the ice where anything would gather.)", "Investigation", 12),
      ("(Distract him while you pull up his line - and the thing caught on it.)", "Sleight of Hand", 13),
      ],
     'Up comes a little rusted coffer, tangled in the line. Borin whoops and splits the coins with you. "Best catch '
     'I\'ve had all winter!"',
     '"Hmph. Fish don\'t like you." He settles back down.'),
    (6358, 13076, True, "Ragna Steelbrow", "The Mountain Watch", (0, 2130),
     "A mace from Ragna's own kit.",
     '"Hold the line, friend."',
     '"North gate post. Nobody\'s come over that pass in a month except snow. What brings you?"',
     [("Why is it so quiet?", '"Because everything in the hills knows we\'re here, and everything in the hills is '
                              'waiting. That\'s my guess. I\'d love to be wrong."')],
     [("(Spar with her, mace against whatever you've got.)", "Athletics", 13),
      ("(Tell her a story that makes the long watch shorter.)", "Performance", 12)],
     'Ragna lowers her weapon, grinning. "That\'s the most fun I\'ve had in a month." She tosses you a mace. "Keep '
     'it. I\'ve two."',
     '"Hah. Go on, then." She leans on her mace and watches the pass.'),
]


def _role(g):
    """the guard as a tools/townsfolk.py role tuple (keyword = their unique name)"""
    guid, base, female, name, title, gift, card, after, greet, asides, checks, win, lose = g
    return (f"guard:{guid}", name.lower(), gift, card, after, [greet], asides, checks[:2], win, lose)


ROLES = [_role(g) for g in GUARDS]


def q(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def sql():
    names = [g[3] for g in GUARDS]
    assert len(set(names)) == len(names), "guard names must be unique"
    for a in names:
        for b in names:
            assert a == b or a.lower() not in b.lower(), f"{a} is part of {b}"
    import ironforge                  # Ironforge keeps a dozen of its own guards (sullen, under the regency)
    keep = ",".join(str(g) for g in [g[0] for g in GUARDS] + ironforge.KEEP_GUARDS)
    generic = ",".join(map(str, GENERIC))
    from townsfolk import AREA
    out = ["-- the Watch (tools/guards.py): one named guard per post instead of dozens of identical ones",
           f"DELETE c FROM `creature` c WHERE {AREA} AND c.`id` IN ({generic}) AND c.`guid` NOT IN ({keep});",
           "DELETE FROM `creature_addon` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);",
           "DELETE FROM `creature_formations` WHERE `memberGUID` NOT IN (SELECT `guid` FROM `creature`);",
           f"DELETE FROM `creature_template` WHERE `entry` BETWEEN {ENTRY_BASE} AND {ENTRY_BASE + 99};",
           f"DELETE FROM `creature_template_model` WHERE `CreatureID` BETWEEN {ENTRY_BASE} AND {ENTRY_BASE + 99};",
           f"DELETE FROM `creature_equip_template` WHERE `CreatureID` BETWEEN {ENTRY_BASE} AND {ENTRY_BASE + 99};"]
    for i, (guid, base, female, name, title, *_rest) in enumerate(GUARDS):
        entry = ENTRY_BASE + i
        model = GATE_MODELS[i % 4] if base == 5595 else (FEMALE if female else MALE)
        out += [f"CREATE TEMPORARY TABLE `dnd_tmp_ct` SELECT * FROM `creature_template` WHERE `entry` = {base};",
                f"UPDATE `dnd_tmp_ct` SET `entry` = {entry}, `name` = '{q(name)}', `subname` = '{q(title)}', `AIName` = '';",
                "INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_ct`;",
                "DROP TEMPORARY TABLE `dnd_tmp_ct`;",
                f"INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, "
                f"`Probability`, `VerifiedBuild`) VALUES ({entry}, 0, {model}, 1, 1, 0);",
                f"INSERT INTO `creature_equip_template` (`CreatureID`, `ID`, `ItemID1`, `ItemID2`, `ItemID3`, "
                f"`VerifiedBuild`) SELECT {entry}, `ID`, `ItemID1`, `ItemID2`, `ItemID3`, 0 FROM `creature_equip_template` "
                f"WHERE `CreatureID` = {base};",
                f"UPDATE `creature` SET `id` = {entry} WHERE `guid` = {guid};"]
    return "\n".join(out) + "\n"
