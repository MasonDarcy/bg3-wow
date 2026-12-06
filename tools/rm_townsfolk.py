"""Razorman Christmas's townsfolk (tools/townsfolk.py reads these with --campaign razorman): every friendly villager of
the Barrens, Durotar and Orgrimmar can be talked to, as in the main campaign - but these are the Horde's towns in the
winter the Warchief cancelled Winter Veil, and the one talking to them is a quillboar. Not spoilers: the mood of the
road, never the way through an encounter.

ROLES: (role, keywords, (gift copper, item), gift card, after, greetings, aside(s), two checks, win, lose[, zone area])
       keywords match "name|title" in lower case, first match wins; "*" anyone. A role is named "rm_<kind>": its kind
       picks the extra gifts (GIFT_POOLS) and the tavern games (GAMES). The contacts' roles (tools/rm_villagers.py
       "like") catch nobody: their keywords are no stock villager's name.
(Imported by tools/townsfolk.py part-way through: nothing here may import it back.)
"""

ROLES = [
    ("rm_contact_razorfen", "thornfeast contact of the razorfen",
     (0, 118), "A healing draught, pressed into your hand by a Razorfen elder.",
     '"Agamaggan keep your tusks sharp, little one."',
     ['"Back from the road? Sit. Eat something. You look thin."',
      '"There you are. Tell me everything - slowly, my ears aren\'t what they were."'],
     [("How are the Downs holding up?", '"Cold, and quiet, and angry. But holding. We\'ve held through worse winters '
                                        'than this - just never one without Thornfeast."')],
     [("(Help carry the firewood in.)", "Athletics", 12),
      ("(Tell the pups a story about the road.)", "Performance", 12)],
     '"Good. Good." A little red flask comes out of a pouch. "For when the road bites back."',
     '"Hm. Another time." They go back to the fire.'),
    ("rm_contact_horde", "thornfeast contact of the horde",
     (0, 1710), "A red flask, kept back for emergencies.",
     '"Mind yourself out there. They\'re all watching."',
     ['"Quietly - there\'s a Kor\'kron on every corner this winter."',
      '"Still breathing? Good. That\'s rarer than you\'d think, round here."'],
     [("How bad is it, here?", '"No lanterns, no carols, no feast. And nobody will say why. That\'s the worst part."')],
     [("(Keep watch while they talk.)", "Perception", 14),
      ("(Tell them what you\'ve seen of the road so far.)", "Persuasion", 14)],
     'A nod, and a flask pushed into your hand. "For when it goes wrong. It will."',
     '"Later, then." Their eyes go back to the street.'),
    ("rm_healer", "healer,shaman,herbalist,apothecary,physician,reagent,poison,alchemist,witch doctor",
     (0, 118), "A healing draught from the healer's own shelf.",
     '"Keep that draught for when it counts."',
     ['"A quillboar. Hm. Hurt? No? Then what do you want?"',
      '"Hold still - let me look at you. You\'ll live. Most do."'],
     ("Busy season?", '"Frostbite. This winter\'s the coldest in years - and nobody\'s allowed a fire bigger than a '
                      'candle in case somebody calls it a Winter Veil fire."'),
     [("(Help them grind the dried herbs.)", "Medicine", 12),
      ("(Notice the empty space on the shelf where the holly used to hang.)", "Insight", 13)],
     '"...Aye. I used to hang holly there." A sigh, and a small red vial. "Here. You\'ve a kind eye for a boar."',
     '"I\'ve work to do." They turn back to the shelf.'),
    # the Razorfen's own camps on the road (tools/rm_endgame.py INNS): before rm_inn, whose "innkeeper" would catch them
    ("rm_camp_inn", "razorfen innkeeper",
     (300, 4540), "Roast tubers wrapped in a leaf, and a few coins from the camp's pot.",
     '"Sleep by the fire. The thorns keep the wind off, mostly."',
     ['"Another one of ours, on the road in this cold. Come in - well, there\'s no \'in\'. Come close."',
      '"Agamaggan keep you. There\'s a place by the fire and a hide to sleep on, and that\'s the whole inn."'],
     ("Why keep a camp out here?", '"Somebody has to. Razorfen on the road need a fire they can find - and a hearth '
                                   'to come back to when the road goes badly."'),
     [("(Help stack the brushwood for the night.)", "Athletics", 12),
      ("(Trade a story of the road for a share of the pot.)", "Performance", 12)],
     'A grunt that might be a laugh. A leaf-wrapped tuber and a few coins come your way. "Eat. You\'ve a long way '
     'north yet."',
     '"Hm. The pot\'s for those who pull their weight." The tubers stay in the coals.'),
    ("rm_inn", "innkeeper,tavern,barkeep,beverage,cook,baker,butcher",
     (300, 4540), "Bread for the road and a few coins from the till.",
     '"Room\'s warm. Stew\'s hot. Carols are forbidden."',
     ['"Wipe your hooves. Yes, you. What\'ll it be?"',
      '"A quillboar in my inn. In winter. The Warchief\'s decree doesn\'t say anything about quillboar, so - welcome."'],
     ("What\'s the news?", '"The Warchief\'s decree, the Kor\'kron, the decree, the cold, and the decree. Want '
                           'something cheerful? So do I."'),
     [("(Take the stool by the fire and hum the old Winter Veil tune, very quietly.)", "Performance", 12),
      ("Swap a tale from the road for a bite to eat?", "Persuasion", 13)],
     'A real laugh, the first one in a while by the sound of it. Bread and a few coins come across the bar. "Come back '
     'and tell another."',
     '"Heard that one." The bread stays where it is.'),
    ("rm_guard", "grunt,guard,brave,watch,sentry,kor'kron,warrior,scout,outrider,legionnaire",
     (0, 118), "A healing draught from the garrison's stores.",
     '"Stay on the road, boar, and stay out of trouble."',
     ['"Move along. Unless you\'ve got something to report?"',
      '"A quillboar who talks. Wonders never cease. What?"'],
     ("Anything I should know?", '"Centaurs on the Gold Road, harpies in the hills, and the Kor\'kron watching us '
                                 'watch them. Merry - nothing. Never mind."'),
     [("(Stand a watch with them in the cold.)", "Athletics", 13),
      ("(Read what they won\'t say about the decree.)", "Insight", 13)],
     '"...Huh." A grunt, and a flask from the belt. "Here. Don\'t tell the sergeant."',
     '"On your way." They turn back to the road.'),
    ("rm_merchant", "merchant,vendor,supplies,goods,trader,provision,general,weapon,armor,armour,smith,leather,bowyer,"
     "gunsmith,clothier,bags,tailor,banker,fisherman",
     (200, 0), "A few coins pressed on you for the company.",
     '"Come back when you\'re buying."',
     ['"Looking or buying? Looking\'s free. Mostly."',
      '"Quillboar coin\'s as good as anyone\'s. What do you need?"'],
     ("How\'s trade?", '"Dead. Winter Veil\'s our best month, and there isn\'t one. I\'ve a storeroom of ribbon nobody\'s '
                       'allowed to buy."'),
     [("(Help them stack the crates that came in this morning.)", "Athletics", 12),
      ("(Haggle, cheerfully, for nothing in particular.)", "Persuasion", 13)],
     'A grin. "You\'re all right, for a boar." A few coins slide across the counter.',
     '"Mm." They go back to counting.'),
    ("rm_rider", "wind rider,flight,stable,kodo,bat handler",
     (0, 118), "A healing draught from the rider's saddlebag.",
     '"The wind\'s from the north tonight. Cold one."',
     ['"Want a ride? You\'re not getting one. The Kor\'kron say so."',
      '"Mind the wyverns - they don\'t know what to make of quillboar either."'],
     ("Is anybody flying at all?", '"The Warchief\'s couriers. Nobody else. My wyverns are going mad in their pens."'),
     [("(Scratch a wyvern under the chin.)", "Animal Handling", 12),
      ("(Talk about the north wind.)", "Survival", 13)],
     '"She likes you. She never likes anyone." A flask from the saddlebag. "Here."',
     '"Go on, now. She\'s getting twitchy."'),
    ("rm_folk", "*",
     (200, 4536), "A shiny red apple and a few coins.",
     '"Mind how you go."',
     ['"Oh! A quillboar. A talking one. Hello?"',
      '"Cold, isn\'t it? Colder without Winter Veil."'],
     ("What\'s happening round here?", '"Nothing. That\'s what\'s happening. No feast, no lanterns, no carols. Just '
                                       'the Kor\'kron."'),
     [("(Give them a hand with what they\'re carrying.)", "Athletics", 11),
      ("(Make them laugh.)", "Performance", 12)],
     'A smile, a bit surprised at itself. "Here - it\'s not much." An apple and a few coins.',
     '"Never mind." They hurry on.'),
]

# the WoW-only folk who go from the campaign's towns (trainers, battlemasters and stable masters go anyway)
PRUNE = [3432, 3139]                     # stock Mankrik and Gar'Thok: the story has its own
AREA = ("c.`map` = 1 AND ((c.`position_x` BETWEEN -4800 AND 1200 AND c.`position_y` BETWEEN -3950 AND -1000)"   # Barrens
        " OR (c.`position_x` BETWEEN -1100 AND 1400 AND c.`position_y` BETWEEN -5600 AND -3950)"                # Durotar
        " OR (c.`position_x` BETWEEN 1350 AND 2100 AND c.`position_y` BETWEEN -4900 AND -4050))")              # Orgrimmar
TITLES = {}

GAMES = {"inn": "dice,cards", "camp_inn": "dice,cards"}
GIFT_POOLS = {
    "healer": [(0, 955, "A scroll of Cure Wounds, copied out in a careful hand."),
               (0, 954, "A scroll of Healing Word, the ink barely dry.")],
    "inn": [(300, 17197, "A gingerbread cookie from under the counter - baked anyway - and a few coins."),
            (300, 17198, "A mug of egg nog, strictly not for Winter Veil, and a few coins.")],
    "guard": [(600, 0, "A few coins from the garrison purse, for the trouble."),
              (0, 16005, "A flask of alchemist's fire from the armoury. \"Throw it. Don't drink it.\"")],
    "merchant": [(200, 118, "A few coins and a healing draught from the back of the stall."),
                 (300, 21254, "A Winter Veil cookie from a confiscated crate, and a few coins. \"Nobody's counting.\"")],
    "rider": [(400, 4540, "A heel of bread from the saddlebag, and a few coins.")],
    "folk": [(200, 4536, "A shiny red apple and a few coins."),
             (0, 17197, "A gingerbread cookie, a bit squashed. \"Don't tell.\""),
             (300, 4540, "A heel of bread and a few coins.")],
}
