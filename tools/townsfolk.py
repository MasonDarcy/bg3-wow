"""Townsfolk: every friendly villager in Dun Morogh (Coldridge included, Ironforge not) can be talked to.

A right-click opens a short chat (DndDialogue.cpp, "townsfolk"): an opening line picked by spawn, one check offered two
ways (an open skill anyone can try, and a specialist one for the trained), a once-only aside, and goodbye. Winning
pays the role's gift once per character and villager; losing closes that villager's offer. No XP, no fights.
Built into the world SQL by tools/make_world_sql.py; the dialogue goes into the same tables as encounter talk.

Roles match by keyword against "name|title" (lower case), first match wins; "f<id>" is a faction, "*" anyone.
Also here: which WoW-only NPCs are pruned from the area, and the D&D titles some villagers get.
"""
from dialogue_defs import BOW, END, LAUGH, ONCE, PEACE, QUESTION, SOUR, TALK, YES, NO, SHY, POINT, EXCLAIM
import townsfolk_more

BASE = 9000          # dialogue node ids: BASE + 20 * role index + n (up to 10999: 99 roles)

# role: keywords, (gift copper, item), card text, after text, greetings, aside (question, answer), checks, win, lose
# checks: two (text, skill, dc) - different skills, at least one of them open (dialogue_defs.py)
ROLES = [
    ("healer", "physician,chirurgeon,healer,priest",
     (0, 118), "A healing draught from the chirurgeon's own shelf.",
     '"Mind you keep that draught for when it counts."',
     ['"Another one with frost-nip? No? Good - I\'ve enough of those. What is it, then?"',
      '"Hold still, let me look at you. Hm. You\'ll live. Most folk who come through here do."'],
     ("Busy season?", '"Troll arrows, trogg bites, and dwarves who think the cold can\'t touch them. It can. Half my '
                      'work is pulling toes back from the brink."'),
     [("(Help bind the patient groaning on the cot.)", "Medicine", 12),
      ("(Notice how tired they look.) You should sit down a moment.", "Insight", 13)],
     '"...Aye. Aye, I should." They sit, and for a moment don\'t say anything. Then they press a small red vial into '
     'your hand. "Here. You\'ve a kind eye. Use that before you need me."',
     '"Kind of you, but I\'ve work to do." They\'re already turning back to their shelves.'),
    ("inn", "innkeeper,tavern,barmaid,potboy",
     (300, 4540), "Bread for the road and a few coins from the till.",
     '"Room\'s warm and the stew\'s hot, if you want either."',
     ['"Welcome in, welcome in! Shut the door behind you - you\'re letting the winter in."',
      '"Mind the floor, it\'s just been swept. What\'ll it be?"'],
     ("What\'s the news?", '"News? Same as ever - the king\'s shut the gates, the trolls are bold and the troggs are '
                           'bolder. But folk still want feeding, so here I stand."'),
     [("(Take the stool by the fire and offer the room a song.)", "Performance", 12),
      ("Swap a tale from the road for a bite to eat?", "Persuasion", 13)],
     'That gets a laugh from the whole room. "Now that\'s worth paying for." A heel of bread and a few coins are '
     'pushed across the bar. "Come back and tell another."',
     '"Hm. Heard that one before, friend." The smile stays polite, but the bread stays where it is.'),
    ("noble", "senator,captain,elder,depot master,magistrate,chief engineer",
     (1500, 0), "A purse, pressed on you with official thanks.",
     '"Carry on. And keep your eyes open out there."',
     ['"You have the look of someone who\'s been doing something useful. That makes a change. Speak."',
      '"Ah. Another adventurer. Well? I haven\'t all day."'],
     ("What\'s keeping you busy?", '"Reports. Requisitions. Reports about requisitions. The valleys are in a state '
                                   'and everyone wants me to fix it with a quill."'),
     [("Make the case that the folk on the roads need supplying - starting with you.", "Persuasion", 13),
      ("(Name the old clan charter on their wall, and what it promises.)", "History", 13)],
     'They look at you properly for the first time. "...Yes. Yes, you\'re right, and it\'s shameful nobody else has '
     'said it." A purse is counted out. "For the road. Officially."',
     '"Very good. I\'ll be sure to file that." They\'ve already gone back to their papers.'),
    ("guard", "mountaineer,guard,rifleman,spotter,watch,warden,lookout,sentry",
     (0, 118), "A healing draught from the Watch's stores.",
     '"Stay on the roads where you can, and keep your back to the rocks."',
     ['"Keep moving, citizen - unless you\'ve something to report?"',
      '"Cold enough for you? I\'ve been stood here so long I\'ve forgotten what my feet look like."'],
     ("Anything I should know?", '"Trolls in the hills, troggs in the holes, and wolves anywhere in between. And '
                                 'Ironforge\'s shut tight, so nobody\'s coming to help. Stay sharp."'),
     [("The Watch must have spare draughts. I\'m out there doing your job for you.", "Persuasion", 13),
      ("Arm-wrestle you for one?", "Athletics", 13)],
     'They snort - and then grin. "Fair. Fair enough." A small red vial comes out of their pack. "Don\'t tell the '
     'captain. And don\'t waste it."',
     '"Ha! Nice try." They settle back to their watch. "Off with you."'),
    ("brewer", "brew,ale & wine,vintner,victualler,food & drink,cellar",
     (800, 0), "A brewer's thanks, in coin.",
     '"Next batch\'ll be better. They always are."',
     ['"Ah, a thirsty face! Or a curious one. Either\'s welcome at a brewer\'s door."',
      '"Careful where you step - that barrel\'s still working. Taste?"'],
     ("What are you brewing?", '"Winter stout. Dark as a mine, strong as a ram, and it\'ll keep you warm on a '
                               'night out on the Pass. Or so I\'m told - I never leave the cellar."'),
     [("(Take a sip and work out what\'s off about this batch.)", "Investigation", 13),
      ("(Raise the cup and lead the room in a proper dwarven toast.)", "Performance", 12)],
     '"Ha! Right you are!" A slap on the back nearly knocks you over, and coins jingle into your hand. "You\'ve a '
     'brewer\'s tongue in your head. Remember me when you\'re famous."',
     '"Hmph. Everyone\'s a critic." The cup is taken back rather pointedly.'),
    ("smith", "smith,armorer,forge,gunsmith,bowyer,macecrafter",
     (1000, 0), "Coin from the forge, for honest work.",
     '"Blade\'s only as good as the arm behind it. Look after yours."',
     ['"Mind the sparks. You want something mended, or are you just enjoying the heat?"',
      '"Hah - another one come to stand by the forge and thaw out. Go on, then. What\'s your business?"'],
     ("What\'s on the anvil?", '"Spearheads for the Watch. Hundreds of the things. You\'d think the trolls were made '
                               'of them, the rate they go."'),
     [("(Take a turn on the bellows and keep the fire roaring.)", "Athletics", 13),
      ("(Point out the maker\'s mark on the old blade on the wall.)", "History", 13)],
     '"Now there\'s someone who knows their business." The smith wipes their hands and digs out a few coins. "For '
     'your trouble. Don\'t spend it all on ale."',
     '"Not quite." The smith takes back the work with a shake of the head. "Leave it to the professionals."'),
    ("rancher", "ram,amberstill",
     (800, 0), "A rancher's thanks, and a few coins.",
     '"The rams like you. That\'s more than they say for most."',
     ['"Easy now - he kicks. What brings you out to the pens?"',
      '"Mind your fingers near that one. Can I help you?"'],
     ("How are the rams?", '"Skittish. Something\'s been prowling the fences at night - wolves, maybe, or worse. The '
                           'rams know before we do."'),
     [("(Calm the skittish ram stamping in its pen.)", "Animal Handling", 12),
      ("(Help wrestle the escaped ram back over the fence.)", "Athletics", 13)],
     'The ram settles, and the rancher lets out a long breath. "Well, I\'ll be. Here - you\'ve earned this." A few '
     'coins and a nod of real respect.',
     'The ram butts you flat on your back in the snow. "...Maybe leave it to me," says the rancher, trying not to '
     'laugh.'),
    ("miner", "miner,prospector,explorer,foreman,league",
     (1000, 0), "A miner's coin for a sharp eye.",
     '"If you ever want honest work, there\'s always a pick going spare."',
     ['"Watch your head - low ceilings and loose rock round here. What do you want?"',
      '"Hah! A surface-dweller, come to see real work. Go on, then."'],
     ("How\'s the digging?", '"Slow. Troggs in the lower tunnels, and the cold cracks the rock wrong. But there\'s '
                             'good stone in these hills, if you know where to look."'),
     [("(Look closely at the rock face and spot the vein they\'ve missed.)", "Perception", 13),
      ("(Tell them what the grey stone in their barrow really is.)", "Nature", 13)],
     '"By my beard - you\'re right!" They clap you on the shoulder. "Here. A finder\'s share. Don\'t tell the '
     'foreman."',
     '"Hah! Just rock, that. Stick to the surface, friend."'),
    ("tinker", "tinker,mechano,clockwork,engineer,sprocket,evacuee,leper,f875,f64",
     (1000, 0), "A gnome's grateful coins.",
     '"If it whistles, don\'t touch it. If it doesn\'t whistle, definitely don\'t touch it."',
     ['"Oh! Hello! Don\'t touch that. Or that. Actually, don\'t touch anything. How can I help?"',
      '"Hm? Oh, sorry, I was thinking about gears. I\'m always thinking about gears. What is it?"'],
     ("What happened to Gnomeregan?", '"We don\'t talk about it. Well, we do, constantly, but not to strangers. '
                                      'Radiation, troggs, and a very bad decision. Next question."'),
     [("(Take a look at the gadget that won\'t stop sparking and find the fault.)", "Investigation", 13),
      ("(Explain why the crystal in their device is humming.)", "Arcana", 13)],
     '"Of course! A reversed coil! Why didn\'t I see that?" The gnome beams up at you and presses some coins into '
     'your hand. "A consultant\'s fee! Very official."',
     'There\'s a small bang and a puff of smoke. The gnome looks at you, eyebrows singed. "...I\'ll take it from here."'),
    ("merchant", "provisioner,tanner,peddler,angler,supplies,merchant,goods,trader,clothier,baker",
     (700, 0), "A merchant's coins - and the start of a beautiful friendship.",
     "\"Come back when the roads are open. I'll have better stock by then. Probably.\"",
     ["\"Welcome, welcome! Stock's thin - nothing's come up the roads in weeks - but what I have, I'll sell.\"",
      '"A customer! Or a browser. Either way, mind the empty crates."'],
     ("Why is the stock so thin?", "\"Gates shut, roads dangerous, carts turned back at the trogg line. I've sold "
                                   "the best of it already, and I've had offers for the shelves.\""),
     [("Strike a deal: you'll send customers their way, for a small advance.", "Persuasion", 13),
      ("(Read what they're really worried about, and offer to help with it.)", "Insight", 13)],
     "\"Well now. That's good business.\" A few coins slide across the counter. \"Consider it an investment. In "
     "you.\"",
     "\"Ha! You're a haggler, I'll give you that. But no.\" They tap the counter. \"Prices are prices, "
     "friend.\""),
    ("folk", "*",
     (500, 0), "A few coins, given with thanks.",
     '"Mind how you go."',
     ['"Oh! Hello. Not many strangers come by these days. What can I do for you?"',
      '"Cold one today, isn\'t it? They\'re all cold ones. Can I help you with something?"'],
     ("How are folk holding up?", '"Not well. With the gates shut and the roads dangerous, nobody\'s getting what '
                                  'they need. But folk up here are tough - we\'ve lived through worse."'),
     [("(Notice what\'s really troubling them.) Something\'s on your mind.", "Insight", 13),
      ("Things will get better. People like me are out there making sure of it.", "Persuasion", 13)],
     'They smile, properly, for the first time. "...Thank you. That means more than you know." They press a few '
     'coins on you and won\'t hear no.',
     '"Aye. Maybe." They don\'t sound convinced, and the conversation drifts away.'),
]


# Menethil Harbor (the Wetlands, zone 11): the town's own voices, ahead of the generic roles (a role tuple may end
# with a zone id: then only villagers standing in that zone get it). A port in a swamp: rain, rot, the Dragonmaw in
# the hills, a drowned ship off the coast, and the road to Ironforge only just open.
MENETHIL = 11
MENETHIL_ROLES = [
    ("harbor_healer", "physician,chirurgeon,healer,priest,alchemy,apothecary",
     (0, 118), "A healing draught from the apothecary's shelf.",
     '"Keep your feet dry and that draught handy."',
     ['"Fever, foot-rot or orc arrow? ...None of them? Then you\'re the healthiest soul in Menethil. What is it?"',
      '"Wipe your boots. No, properly. Half my patients brought the bog in with them."'],
     [("Busy season?", '"Every season is busy in a swamp. The damp gets into the lungs, the leeches get into '
                       'everything else, and the Dragonmaw send me the rest. I have not had a dry pair of socks since '
                       'spring."'),
      ("What do you know about the wreck off the coast?", '"The Intrepid. Went down in a storm with every hand. The '
                                                         'fishermen say you can hear the captain still calling the '
                                                         'roll on a still night. I say the fishermen drink."')],
     [("(Lend a hand dressing the fevered sailor on the cot.)", "Medicine", 12),
      ("(Notice the shake in their hands.) When did you last sleep?", "Insight", 13)],
     '"...Thursday, I think." They laugh, tiredly, and press a stoppered vial into your hand. "Here. You\'ll need '
     'it out there more than I need the shelf space."',
     '"Kindly meant, I\'m sure. Now, if you\'ll excuse me - the bog waits for no one."', MENETHIL),
    ("harbor_inn", "innkeeper,tavern,barmaid,potboy,cook",
     (300, 4540), "Bread for the road and a few coins from the till.",
     '"Fire\'s lit and the stew\'s fish. It\'s always fish."',
     ['"In you come, out of the wet! Hang your cloak by the fire - everyone\'s cloak is by the fire."',
      '"Mind the puddle by the door. It\'s not a leak. It\'s just Menethil."'],
     [("What\'s the news?", '"News? The road to Ironforge is open again, if you believe the mountaineers, and the '
                            'Dragonmaw are still up in the hills, if you believe your eyes. Ships come in half empty. '
                            'Folk drink to forget it."')],
     [("(Stand on a bench and lead the room in a sea shanty.)", "Performance", 12),
      ("Swap a tale from the mountains for a hot meal?", "Persuasion", 13)],
     'The whole common room joins the chorus, badly. "Now THAT\'s worth a bowl." A heel of bread and a few coins '
     'come across the bar. "Come back and sing another."',
     '"Hah. Maybe after a few more." The innkeeper is already turning to a sailor waving an empty mug.', MENETHIL),
    ("harbor_sailor", "sailor,first mate,captain,crewman,dock,fisher,harbor,quartermaster,navigator",
     (600, 0), "A sailor's tip, and a coin for luck.",
     '"Fair winds to you."',
     ['"Aye? Make it quick - tide turns within the hour and I\'ll not miss it for a landlubber."',
      '"Mind the ropes. If you trip on a line on this dock, nobody\'s fishing you out."'],
     [("Any ships going out?", '"Out? Few. The Intrepid going down put the fear in the crews, and the harbour master '
                               'won\'t clear anything past the point after dark. Some of the lads swear they\'ve seen '
                               'lights on the wreck."'),
      ("What lies past the harbour?", '"The Thandol Span, north - if it\'s still standing. Arathi beyond. Nobody\'s '
                                      'crossed it in months."')],
     [("(Help them haul the net in hand over hand.)", "Athletics", 12),
      ("(Read the sky.) Squall coming from the west - you\'ll want to sail early.", "Survival", 13)],
     'They squint at the horizon, then at you, and laugh. "Ye\'d make a fair hand." A coin spins across to you. '
     '"For luck. The sea takes the unlucky ones."',
     '"Aye, well. Plenty of folk think they know the sea." They turn back to their ropes.', MENETHIL),
    ("harbor_guard", "sentry,guard,watch,mountaineer,rifleman",
     (0, 118), "A healing draught from the watch's stores.",
     '"Stay out of the hills after dark."',
     ['"Halt - oh. Not an orc. Good. What\'s your business in Menethil?"',
      '"Wet, aren\'t I? Twelve hours on this wall and it hasn\'t stopped once."'],
     [("Anything I should know?", '"The Dragonmaw hold the high ground east of the road, and they raid the supply '
                                  'carts at the ford. Murlocs on the shore, gnolls in the reeds, and something big '
                                  'eating the crocolisks. Stay on the road and keep your blade dry."')],
     [("(Show them how you\'d hold this gate against a charge.)", "Athletics", 13),
      ("You look like you could use a hot meal. I\'ll stand your post a minute.", "Persuasion", 13)],
     'For the first time, the sentry grins. "Ye\'re all right." A red vial comes out of the guardhouse. "Watch '
     'stores. Don\'t tell the sergeant."',
     '"Nice try. Move along."', MENETHIL),
    ("harbor_merchant", "provisioner,tanner,peddler,supplies,merchant,goods,trader,clothier,baker,trade",
     (500, 0), "A few coins, from the trader's own purse.",
     '"Come back when the ships do."',
     ['"Welcome! Half the shelves are empty and the other half are damp, but take a look."',
      '"A customer! From the mountains, by the boots. Ironforge coin, I hope?"'],
     [("Why are the shelves so empty?", '"The supply carts from Dun Algaz get burned at the ford, and the ships '
                                        'won\'t sail past the wreck. Everything I sell came in a rowing boat or on '
                                        'somebody\'s back."')],
     [("Let me help you sort the damp stock from the dry.", "Investigation", 12),
      ("I\'ll put in a good word with the mountaineers about guarding your carts.", "Persuasion", 13)],
     '"Would you? Bless you." A few coins are counted into your hand. "That\'s a down payment on the good word."',
     '"Words are cheap. Carts aren\'t." They go back to wringing out a bolt of cloth.', MENETHIL),
    ("harbor_folk", "*",
     (500, 0), "A few coins, given with thanks.",
     '"Mind the bog."',
     ['"Oh! A traveller. We don\'t get many from the mountain road. What can I do for you?"',
      '"Wet one today, isn\'t it? They\'re all wet ones. Can I help you?"'],
     [("How are folk holding up?", '"Not well. The carts don\'t come, the ships don\'t go, and every night someone '
                                   'swears they hear a ship\'s bell out on the water. But we\'re harbour folk. We\'ve '
                                   'weathered worse."')],
     [("(Notice what\'s really troubling them.) Something\'s on your mind.", "Insight", 13),
      ("The road\'s open again. People like me are making sure it stays that way.", "Persuasion", 13)],
     'They smile, properly, for the first time. "...Thank you. That means more than you know." They press a few '
     'coins on you and won\'t hear no.',
     '"Aye. Maybe." They don\'t sound convinced, and the conversation drifts away.', MENETHIL),
]

# Refuge Pointe (the Arathi Highlands, zone 45): the last Alliance foothold in a fallen kingdom - a walled camp on a
# hilltop, ringed by trolls, ogres and the Syndicate, with Stromgarde in ruins to the west and the Horde at Hammerfall
# (gone, here) to the east.
REFUGE = 45
REFUGE_ROLES = [
    ("refuge_guard", "defender,captain,commander,sentry,guard,marshal,sergeant,elite",
     (0, 118), "A healing draught from the camp's stores.",
     '"Keep your back to the wall out there."',
     ['"Another sword? Good. We need every one. State your business."',
      '"You came up the Thandol road? Alone? Either you\'re very good or very lucky."'],
     [("How bad is it out there?", '"Bad. Witherbark in the eastern hills, Boulderfist in the west, the Syndicate '
                                   'squatting in Stromgarde, and the Shadowmages\' old horrors walking the ridges. This '
                                   'wall is all that\'s left of Arathor, and some nights it doesn\'t feel like much."'),
      ("Why hold this hill at all?", '"Because if we give it up, there\'s nothing between the highlands and the '
                                     'Wetlands but a bridge. Stromgarde fell. We won\'t."')],
     [("(Walk the wall with them and point out the blind spot in the north watch.)", "Perception", 13),
      ("You\'ve been on this wall since dawn. Sit down - I\'ll watch a while.", "Persuasion", 13)],
     'For a moment the hard face cracks into something like a smile. A red vial is pressed into your hand. "From '
     'the stores. We\'ve few enough to spare - but you\'ll use it better than the rats will."',
     '"I\'ll manage, thank you." They turn back to the hills.', REFUGE),
    ("refuge_merchant", "supplies,goods,butcher,macecrafter,tradesman,merchant,trader,alchemy,leatherworking",
     (500, 0), "A few coins, from the trader's own purse.",
     '"Come back alive - I want your custom."',
     ['"A customer! Not many come up the hill who aren\'t carrying a spear. What do you need?"',
      '"Prices are high and I won\'t apologise for it. Everything here came over the bridge on someone\'s back."'],
     [("How do you stay in business up here?", '"Carefully. The carts from Menethil come when they can, and the '
                                               'Syndicate takes their cut of half of them on the road. I sell to '
                                               'soldiers, who don\'t haggle, because they might be dead tomorrow."')],
     [("(Help them sort out the spoiled stock from the good.)", "Investigation", 12),
      ("I\'ll be on the roads anyway. I could see your next cart in safe.", "Persuasion", 13)],
     '"Would you? Then here - for your trouble, in advance." A few coins come across the counter. "Don\'t make me '
     'regret it."',
     '"Kind of you. But I\'ve heard that from adventurers before." They go back to their tally.', REFUGE),
    ("refuge_folk", "*",
     (500, 0), "A few coins, given with thanks.",
     '"Light keep you, out there."',
     ['"Oh - you\'re new. We don\'t get many new faces that aren\'t refugees. What can I do for you?"',
      '"Mind the mud by the well. And the chickens. And the soldiers. Can I help you?"'],
     [("Where did all of you come from?", '"Everywhere. Stromgarde, when it fell. The farms, when the trolls came '
                                          'down. Dabyrie\'s, Go\'Shek, the Northfold. This hill was the only place '
                                          'that still had a wall."')],
     [("(Notice what\'s really troubling them.) You\'ve lost someone out there.", "Insight", 13),
      ("The highlands won\'t stay like this. I\'m going to see to it.", "Persuasion", 13)],
     'They look at you for a long moment, and then nod. "...Then the Light go with you." They press a few coins on '
     'you and won\'t hear no.',
     '"That\'s what the last one said." They don\'t say it unkindly, but they don\'t say any more.', REFUGE),
]

# The Badlands (zone 3): no town (Kargath is gone) - a Mountaineers' lookout at the pass, Hammertoe's camp, the League's
# tents on the Uldaman road, Lotwil's camp, an exile at the old trading post, and a hermit. Dust, drought, a restless
# ground.
BADLANDS = 3
BADLANDS_ROLES = [
    ("badlands_guard", "mountaineer,guard,lookout,sentry",
     (0, 118), "A healing draught from the post's stores.",
     '"Watch the ground. It moves, lately."',
     ['"Badlands. Last friendly face for a long way - make the most of it."',
      '"Water first, questions after. You look like you need both."'],
     [("What\'s it like down there?", '"Hot, dry, and everything bites. The quake split the old springs and now the '
                                     'whole country\'s thirsty - ogres, troggs and all. Thirsty things get bold."')],
     [("(Pick out what\'s moving on the plain below.)", "Perception", 13),
      ("(Spell them on the watch for an hour.)", "Persuasion", 12)],
     'A nod, and a red vial pressed into your hand. "From the stores. You\'ll need it more than I will."',
     '"I\'ll manage." Back to the watch.', BADLANDS),
    ("badlands_folk", "*",
     (500, 0), "A few coins, given with thanks.",
     '"Keep your waterskin full."',
     ['"Company! Out here! Sit down before you fall down."',
      '"You walked here? In this heat? Have some water. Not too much."'],
     [("How do you live out here?", '"Badly, and on purpose. Nobody bothers you in the Badlands - nobody who can talk, '
                                    'anyway."')],
     [("(Notice what they\'re short of, and help.)", "Insight", 13),
      ("(Carry the heavy water barrel into the shade for them.)", "Athletics", 12)],
     'A dusty grin, and a few coins pressed on you. "For the company. It\'s rarer than water out here."',
     '"Hm. Never mind." They go back to squinting at the horizon.', BADLANDS),
]

# The endgame capitals (the Undercity 1497, Thunder Bluff 1638, Orgrimmar 1637): cleared out whole, their only villagers
# the party's contacts by the portal keeper (tools/endgame.py CONTACTS; their own talk in villagers_capitals.py). These
# roles are what the contacts share - their gift - and catch nothing else: nobody else friendly stands in those cities.
CAPITAL_ROLES = [
    (role, "*", gift, gift_text,
     '"Keep your head down out there."',
     ['"Quietly. Everyone in this city would kill us both."',
      '"You came through the portal? Then you know where the door home is. Remember it."'],
     [("How do you stand it here?", '"Carefully. And not for long, I hope."')],
     [("(Keep watch on the way in while they talk.)", "Perception", 14),
      ("(Tell them what you have seen of the city so far.)", "Persuasion", 14)],
     'A nod, and something pressed into your hand. "For when it goes wrong. It will."',
     '"Hm. Later, then." Their eyes go back to the door.', area)
    for role, area, gift, gift_text in [
        ("undercity_contact", 1497, (0, 9088), "An Elixir of the Grave Ward, from a hidden pocket."),
        ("thunderbluff_contact", 1638, (0, 3825), "An Elixir of Vigour, from a travelling pack."),
        ("orgrimmar_contact", 1637, (0, 1710), "A Potion of Superior Healing, kept for emergencies."),
    ]
]

# Thorium Point (the Searing Gorge, zone 51): the Thorium Brotherhood, Dark Iron smiths who broke with the Emperor,
# holding a camp on the Cauldron's lip with Blackrock Mountain on the horizon. Neutral, proud, glad of trade.
THORIUM = 51
THORIUM_ROLES = [
    ("thorium_guard", "lookout,captain,sentry,guard",
     (0, 118), "A healing draught from the Brotherhood's stores.",
     '"Keep your head below the ridgeline."',
     ['"Hold. Not Shadowforge, by the look of you - and not Horde. Good. What d\'you want?"',
      '"Eyes on the Cauldron, always. If the Emperor\'s lot come up that ramp, we\'ll want every hand."'],
     [("Why did the Brotherhood leave the Dark Irons?", '"Leave? We were thrown out. The Emperor wanted his smiths '
                                                       'to forge for Ragnaros. Some of us didn\'t fancy a master '
                                                       'made of fire. So here we are - on the doorstep, where '
                                                       'Thaurissan can see us every morning."'),
      ("What's down in the Cauldron?", '"Slaves, golems, overseers, and fire. The quarry\'s never stopped in two hundred '
                                       'years. Stay on the rim if you value your skin."')],
     [("(Spot the Dark Iron scouts on the far rim before they see you.)", "Perception", 13),
      ("You've stood this watch all night. Go and eat - I'll keep your eyes for you.", "Persuasion", 13)],
     'The lookout grunts, which from a Dark Iron is high praise. A red vial is pushed into your hand. "From the '
     'stores. Don\'t make a habit of needing it."',
     '"Hmph. I\'ll keep my own watch, thank you."', THORIUM),
    ("thorium_smith", "smith,heavyhands,sootsmoker,taskmaster,overseer,merchant",
     (500, 0), "A few coins, and a smith's nod.",
     '"Mind the slag on the way out."',
     ['"Outsider! Mind the forge - it bites. Come to buy, or to gawp?"',
      '"Thorium steel, the best in the world, and the Emperor can choke on it. What can the Brotherhood do for you?"'],
     [("What makes thorium so special?", '"It holds heat like nothing else and takes an edge like nothing else, and '
                                         'it\'s only found down here, next to the hottest forge in the world. The '
                                         'Emperor wants all of it. We\'d like him not to have it."')],
     [("(Work the bellows for them while they draw a blade.)", "Athletics", 12),
      ("(Judge the temper of the blade on the anvil by its colour.)", "Investigation", 13)],
     'The smith looks at you properly for the first time. "Huh. You\'ve a feel for it." A few coins clink onto the '
     'anvil. "For your trouble. Come back when you want real steel."',
     '"Leave the forge to the smiths, outsider." They turn back to the anvil.', THORIUM),
    ("thorium_folk", "*",
     (500, 0), "A few coins, given gruffly.",
     '"Watch the Cauldron."',
     ['"An outsider, up here? You\'re either brave or lost. Which?"',
      '"Mind your step. Half this camp\'s built on cooling slag."'],
     [("How does anyone live up here?", '"Badly. It\'s hot, the water tastes of sulphur, and the Emperor\'s men '
                                        'would love to see us all in chains again. But it\'s ours. Every stone of it."')],
     [("(Notice what's really troubling them.) You've family down there, haven't you.", "Insight", 13),
      ("The Dark Irons in the Cauldron won't have it their own way much longer. I'll see to that.", "Persuasion", 13)],
     'They look at you for a long time, and then nod once. "...Then good hunting." A few coins are pressed into your '
     'hand, gruffly.',
     '"Words. We\'ve had two hundred years of words." They turn away.', THORIUM),
]

# Ironforge (zone 1537) under the regency: King Magni turned to stone, Moira Thaurissan on the High Seat, Anvilrage
# soldiers in the halls, and everyone left in the city keeping their head down - or not (tools/ironforge.py).
IRONFORGE = 1537
IRONFORGE_ROLES = [
    ("if_guard", "gate warden,guard,warden",
     (0, 118), "A healing draught from the guardhouse, passed over quietly.",
     '"For the king. The real one."',
     ['"Citizen." A glance at the Anvilrage across the hall, and his voice drops. "Mind yourself. The regent\'s men '
      'are listening."',
      '"Still at my post. The king put me here. Only the king moves me." He says it a little too loudly.'],
     [("Why do you stay?", '"Because if we walk, the Dark Irons take the posts, and then it\'s their city for good. '
                           'So we stand here, and we take the regent\'s orders, and we wait for something to '
                           'change."'),
      ("What really happened to the king?", '"Stone. Solid stone, under a cloth behind the throne. Some say it was '
                                            'the Dark Irons. Some say it was the cultists. I say: somebody did it, '
                                            'and somebody\'ll pay."')],
     [("(Stand a turn at his post so he can get a hot meal.)", "Persuasion", 13),
      ("(Tell him which of the regent's soldiers have been watching him.)", "Perception", 13)],
     'The guard\'s jaw unclenches, just a little. A red vial goes from his belt to your hand without either of you '
     'looking at it. "Didn\'t get that from me."',
     '"I\'ll thank you not to stand so close. People talk." He turns back to the hall.', IRONFORGE),
    ("if_inn", "innkeeper,barmaid,bartender,tavern",
     (300, 4540), "A meal on the house and a few coins from the till.",
     '"Keep your head down and your mug full."',
     ['"Welcome, welcome - sit anywhere the Dark Irons aren\'t. They don\'t pay, you see. Regent\'s men. Everything\'s '
      'on the regent\'s tab, and the regent never settles."',
      '"A friendly face! Thank the Light. All I get these days are Anvilrage and gnomes who can\'t afford a drink."'],
     [("How's business?", '"Terrible. Half my regulars have gone to the hills or the Military Ward, and the other half '
                          'drink to forget. The regent\'s men drink to remember they won. Nobody\'s happy."')],
     [("(Stand on a chair and lead the room in 'The Bronzebeard Boast'.)", "Performance", 12),
      ("(Spot which of the drinkers is the regent's informer.)", "Insight", 13)],
     'The whole room roars the last line. The innkeeper is wiping their eyes. "We haven\'t sung that since - well." '
     'A plate of bread and a few coins come across the bar. "On the house. Come back and sing again."',
     '"Hush, now - not in here, not with ears about." They move off quickly down the bar.', IRONFORGE),
    ("if_merchant", "merchant,goods,banker,dealer,armor,weapon,gun",
     (500, 0), "A few coins, from the merchant's own purse.",
     '"Come back while there\'s still a market."',
     ['"Buying? Please be buying. The regency taxes everything twice and the Dark Irons pay in promises."',
      '"Ah, a customer. Keep your voice down if you want a fair price - the regent\'s clerks take a cut of every sale '
      'they see."'],
     [("How bad are the taxes?", '"A tenth for the regent, a tenth for the Anvilrage \'protecting\' my stall, a tenth '
                                 'for the senator who writes the receipt. What\'s left I can keep, until they think of '
                                 'another tenth."')],
     [("(Help them hide the good stock from the tax-clerk.)", "Sleight of Hand", 12),
      ("(Haggle them up, not down - and mean it.)", "Persuasion", 13)],
     '"You\'re a decent sort, for an adventurer." A few coins are pressed into your palm. "That\'s one tenth the '
     'regent won\'t see."',
     '"I\'ve no time for jokers, friend. Buy something or move along."', IRONFORGE),
    ("if_court", "explorer,curator,historian,senator,librarian,league",
     (600, 0), "A few coins, and a scholar's thanks.",
     '"History is watching us. Do try to behave."',
     ['"Ah - a visitor! We don\'t get many who aren\'t either Dark Irons or arrested. Do come in."',
      '"These are dangerous times to be curious. Which is, of course, exactly when one must be."'],
     [("Who rules Ironforge now?", '"Legally? Nobody. The king is not dead, merely... indisposed in diamond, and a '
                                   'regent rules without the Council\'s consent, which the old law does not allow. '
                                   'Practically? Whoever has the most hammers in the room."'),
      ("Could the king be saved?", '"If we knew what was done to him, perhaps. Somebody cast that spell. Somebody '
                                   'knows how it\'s undone."')],
     [("(Translate the old inscription on the wall for them.)", "History", 13),
      ("(Argue the law of succession with them - and win.)", "Investigation", 14)],
     'They beam like a teacher with a star pupil. "Remarkable. Quite remarkable." A small purse is produced from a '
     'drawer. "A scholarship. Spend it on something educational. Or not."',
     '"Hm. Well. Perhaps a little more reading." They go back to their books.', IRONFORGE),
    ("if_gnome", "tinker,mechanic,gnome,king of gnomes,citizen,mekkatorque,klockmort",
     (400, 118), "A few coins and a draught from the refugees' little store.",
     '"Mind the gears!"',
     ['"Oh! Hello! You\'re not a Dark Iron, are you? No, too tall. Or too short. Wrong colour, anyway. Hello!"',
      '"Welcome to Tinker Town - what\'s left of it. Mind the scrap. Mind the refugees. Mind the scrap the refugees '
      'are sleeping on."'],
     [("How are the gnomes faring?", '"Badly. Gnomeregan\'s still poisoned, Ironforge never really wanted us, and now '
                                     'the regent wants us even less. The High Tinker has a plan to take Gnomeregan back. '
                                     'He always has a plan. Plans don\'t feed anybody."')],
     [("(Fix the wobbly gear on their pocket-contraption.)", "Investigation", 12),
      ("(Promise the refugees won't be forgotten - and make them believe it.)", "Persuasion", 13)],
     '"Oh, splendid! Splendid!" They press a few coins and a little red vial on you. "From the store. Don\'t tell the '
     'High Tinker - he\'d want to make it explode."',
     '"Hmph. Big folk never listen." They go back to their tinkering.', IRONFORGE),
    ("if_folk", "*",
     (400, 0), "A few coins, given quietly.",
     '"Keep your head down."',
     ['"Oh - you\'re not one of the regent\'s, are you? Good. Good. Sorry. Everyone\'s jumpy these days."',
      '"The halls aren\'t what they were. But you\'re welcome in them, I suppose. Somebody should be."'],
     [("How is the city holding up?", '"The forge still burns. The beer still flows. The king\'s a statue and a Dark '
                                      'Iron sits on his throne. We get by."')],
     [("(Notice what's really troubling them.) You've lost someone to the Anvilrage.", "Insight", 13),
      ("This city will have its king back. I'll see to it.", "Persuasion", 13)],
     'They look at you for a long moment, and then their chin comes up. "...For Ironforge, then." A few coins are '
     'pressed into your hand.',
     '"Easy to say. Harder to do." They walk on.', IRONFORGE),
]


# Stormwind (zone 1519) under the Lord Protector: the king away north, Lady Katrana Prestor on the throne, her black
# "Blackwings" in the Keep, the masons unpaid and the city fraying (tools/stormwind.py).
STORMWIND = 1519
STORMWIND_ROLES = [
    ("sw_guard", "guard,officer,major,watch",
     (0, 118), "A healing draught from the guardhouse, slipped across.",
     '"Light keep you. Somebody has to."',
     ['"Move along, citizen." Then, lower: "And keep clear of the Keep. Nobody who goes up there on business comes '
      'down the same."',
      '"Still on the wall. The Lady sent the Royal Guard home and kept us. Says a lot about what she thinks of us."'],
     [("What's wrong with the Lady's soldiers?", '"They don\'t eat. They don\'t sleep. They don\'t talk to us. I '
                                                'stood a night watch with two of them once, and in the morning there '
                                                'was frost on me and none on them." He shivers.'),
      ("Where's Bolvar?", '"Highlord Fordragon? Resting, she says. Nobody\'s seen him in a month. You don\'t rest a '
                          'month."')],
     [("(Stand his watch a while so he can eat.)", "Persuasion", 13),
      ("(Tell him which of the Lady's men has been watching his post.)", "Perception", 13)],
     'The guard lets out a breath. A red vial goes from his belt to your hand. "For the road. You didn\'t get it '
     'from me."',
     '"I\'ll thank you to move along. People are watching." He turns back to the street.', STORMWIND),
    ("sw_inn", "innkeeper,barmaid,bartender,tavern,barkeep",
     (300, 4540), "A meal on the house and a few coins from the till.",
     '"Mind how you go - and mind who\'s listening."',
     ['"Come in, come in, sit anywhere. Not by the window - the Lady\'s men walk past and count who\'s drinking."',
      '"A new face! Thank the Light. Half my regulars have gone to the Brotherhood and the other half daren\'t come '
      'out after dark."'],
     [("How's the city?", '"Rotten at the top and fraying everywhere else. The masons are picketing, the Stockade\'s '
                          'empty, there are dwarves sleeping in the alleys and the Lady\'s soldiers have eyes like '
                          'cats. Same as ever, really." They laugh, not happily.')],
     [("(Get the room singing the old Stormwind anthem.)", "Performance", 12),
      ("(Spot which drinker is the Lady's informer.)", "Insight", 13)],
     'The innkeeper beams. "Haven\'t heard that in this room since the rebuilding." A plate of bread and a few coins '
     'come across the bar. "On the house. Come back."',
     '"Hush, now. Not in here." They move off down the bar.', STORMWIND),
    ("sw_merchant", "merchant,goods,banker,supplies,vendor,dealer,gun,bow,armor,cheese,florist,wine,clothier,cobbler",
     (500, 0), "A few coins, from the merchant's own purse.",
     '"Come back while there\'s still a market."',
     ['"Buying? Please be buying. The Lady\'s tax-men take a third and the Brotherhood takes the rest off the carts."',
      '"Ah, a customer. Keep your voice down when you haggle - the Lord Protector\'s clerks get a cut of every sale '
      'they hear."'],
     [("How is trade?", '"The roads are Defias country, the harbour\'s full of wreckers, and the Lady has doubled the '
                        'tolls. I sell to the people who can still pay, which is fewer every week."')],
     [("(Help them hide the good stock from the tax-clerk.)", "Sleight of Hand", 12),
      ("(Haggle them up, not down - and mean it.)", "Persuasion", 13)],
     '"You\'re a decent sort." A few coins are pressed into your palm. "That\'s the Lady\'s third, and she\'s not '
     'getting it."',
     '"I\'ve no time for jokers. Buy something or move along."', STORMWIND),
    ("sw_court", "bishop,brother,nurse,count,lord,librarian,architect,archmage,sorcerer,priest,acolyte",
     (600, 0), "A few coins, and a scholar's - or a priest's - thanks.",
     '"The Light watches, even here. Especially here."',
     ['"Welcome, friend. These are hard days for anyone who asks questions in Stormwind. Ask yours quietly."',
      '"Ah - a visitor who isn\'t wearing black and gold. Come in, come in."'],
     [("Who rules Stormwind?", '"The king, by law, and he is at war in the north. His regent, by law, and no one has '
                               'seen him in a month. In practice? A woman the House of Nobles never confirmed, and '
                               'who - forgive me - does not cast a shadow quite as a woman should."'),
      ("What about the masons?", '"They rebuilt this city after the orcs burned it, and the Nobles voted not to pay '
                                 'them. It was a crime then. It is a disaster now - half of them have joined the '
                                 'Defias."')],
     [("(Read the old charter on the wall to them - every clause.)", "History", 13),
      ("(Argue the law of the regency with them - and win.)", "Investigation", 14)],
     'They smile like a teacher with a star pupil. A small purse is produced from a drawer. "For your studies. Or '
     'for your boots. The road is long."',
     '"Hm. Well. Perhaps a little more reading." They go back to their books.', STORMWIND),
    ("sw_dwarf", "longbeard,elmore,brohann,thistlenettle,league,deepforge,axehand,flintcrag",
     (400, 118), "A few coins and a draught from the dwarves' own store.",
     '"Mind yourself, lad - or lass. Mind yourself."',
     ['"Another one from the mountain? No? Well, you\'re welcome anyway. Half the Dwarven District\'s sleeping on '
      'the floor these days."',
      '"Ach, a friendly face. We\'ve had a lot of the other kind, lately - from home and from up the hill both."'],
     [("Why are so many dwarves here?", '"Ironforge. The king\'s a statue and Moira Thaurissan sits his throne, and '
                                        'when the Anvilrage came for the Mountaineer companies, folk ran. South, '
                                        'mostly. Here. And found the same rot on Stormwind\'s throne, just politer."')],
     [("(Swap stories of the mountain over a pint - and make them laugh.)", "Persuasion", 13),
      ("(Spot the loose rivet on their old rifle before it blows.)", "Investigation", 12)],
     '"Ha! Good." A few coins and a little red vial come your way. "From the store. For the road."',
     '"Hmph. Big folk. Never listen." They turn back to their pipe.', STORMWIND),
    ("sw_folk", "*",
     (400, 0), "A few coins, given quietly.",
     '"Keep your head down."',
     ['"Oh - you\'re not one of the Lady\'s, are you? Good. Sorry. Everyone\'s jumpy."',
      '"Stormwind\'s not what it was. But you\'re welcome in it, I suppose. Somebody should be."'],
     [("How is the city holding up?", '"The king\'s away, the Lady\'s on the throne, the masons are on the street and '
                                      'the Defias are in the hills. We get by. Mostly."')],
     [("(Notice what's really troubling them.) You've lost someone to the Brotherhood.", "Insight", 13),
      ("Stormwind will have its king's peace back. I'll see to it.", "Persuasion", 13)],
     'They look at you a long moment, and their chin comes up. "...For Stormwind, then." A few coins are pressed into '
     'your hand.',
     '"Easy to say." They walk on.', STORMWIND),
]

# Elwynn Forest (zone 12): Goldshire, Northshire Abbey, the Eastvale camp and the Westbrook garrison - a forest gone
# wild while the city looks the other way (tools/elwynn.py).
ELWYNN = 12
ELWYNN_ROLES = [
    ("el_inn", "innkeeper,barkeep,bartender,cook,butcher",
     (300, 4540), "A meal on the house and a few coins from the till.",
     '"Mind the roads. Mind the Defias. Mind your purse."',
     ['"Welcome to the Lion\'s Pride! Sit, sit. Not many travellers on the road these days - not many who arrive with '
      'their purse, anyway."',
      '"Ah, a fresh face. Supper\'s stew, and stew\'s all there is. The Brotherhood took the last cartload of '
      'everything else."'],
     [("How's Goldshire?", '"Frightened. The Defias rob the roads, Hogger\'s gnolls raid the western farms, and the '
                           'city sends nobody. The Marshal does what he can with four men and a horse."')],
     [("(Get the common room singing the shepherd's air.)", "Performance", 12),
      ("(Spot the Defias lookout pretending to drink in the corner.)", "Perception", 13)],
     'The innkeeper laughs and slaps the bar. "Haven\'t had a night like that since the harvest fair." A bowl of stew '
     'and a few coins come your way. "On the house."',
     '"Not tonight, friend. Not with the Brotherhood\'s ears about." They move off.', ELWYNN),
    ("el_merchant", "merchant,supplies,weaponsmith,armorer,bowyer,physician,lumberjack,breeder,trade",
     (500, 0), "A few coins, from the trader's own purse.",
     '"Safe roads, if there are any."',
     ['"Buying, I hope? The Defias took my last two carts, and the city won\'t send an escort."',
      '"Welcome, welcome. Prices are up - blame the Brotherhood. Everything that comes up the road comes up short."'],
     [("How bad are the roads?", '"Red bandanas at every bend. They call it a toll. I call it theft. The Marshal calls '
                                 'it \'under review\'."')],
     [("(Help them load the cart properly so it can outrun a robber.)", "Athletics", 12),
      ("(Haggle them up, not down - and mean it.)", "Persuasion", 13)],
     '"You\'re all right." A few coins are pressed into your palm. "Don\'t spend them on the road."',
     '"I\'ve no time for jokers. Buy or move along."', ELWYNN),
    ("el_guard", "guard,marshal,deputy,sergeant,quartermaster,officer",
     (0, 118), "A healing draught from the garrison's chest.",
     '"Stay on the road. And stay alive."',
     ['"Citizen. Mind the roads - the Defias have got bolder since the city stopped sending patrols."',
      '"Four of us to hold the whole valley. You don\'t happen to want a job, do you?"'],
     [("Why doesn't the city help?", '"The Lady sends word the matter is \'in hand\'. The Lady sends nobody. The Marshal '
                                     'writes to the Keep every week. The Keep never writes back."')],
     [("(Help them reset the fallen barricade.)", "Athletics", 13),
      ("(Point out where the Defias have been watching the road.)", "Perception", 13)],
     'They grin, the first in a while by the look of it. A red vial comes your way. "From the garrison chest. Don\'t '
     'tell the quartermaster."',
     '"I\'ve no time for this. Move along."', ELWYNN),
    ("el_abbey", "brother,priestess,librarian,paxton,neals",
     (600, 0), "A few coins and the Abbey's blessing.",
     '"The Light go with you on the road."',
     ['"Welcome to Northshire, traveller. You look tired. Rest a while - the Abbey turns no one away."',
      '"Peace, friend. We pray for the city, these days. It needs it more than the forest does."'],
     [("What's happening in Stormwind?", '"The Archbishop writes that the court is... not well. That is all he writes, '
                                         'and the Archbishop is a man who usually writes a great deal."')],
     [("(Help them copy the faded page of scripture.)", "Religion", 12),
      ("(Comfort the frightened novice at the gate.)", "Insight", 13)],
     'They bless you, and press a small purse into your hand. "For the road. The Light knows it is long."',
     '"Perhaps another time." They return to their prayers.', ELWYNN),
    ("el_folk", "*",
     (400, 0), "A few coins, given quietly.",
     '"Mind the roads."',
     ['"Oh - you\'re not Defias, are you? No. Too clean. Sorry - everyone\'s nervous."',
      '"Elwynn\'s a fine forest, when it\'s quiet. It hasn\'t been quiet for a while."'],
     [("How are things in the valley?", '"Gnolls in the west, Defias on the roads, kobolds in the mines and murlocs in '
                                        'the lakes. And Stormwind sits up there behind its walls and does nothing."')],
     [("(Notice what's really troubling them.) The Brotherhood took something from you.", "Insight", 13),
      ("The roads will be safe again. I'll see to it.", "Persuasion", 13)],
     'They look at you a long moment, and nod. "...All right. All right, then." A few coins are pressed into your '
     'hand.',
     '"Easy to say." They walk on.', ELWYNN),
]


def _build():
    dialogue, rows = {}, []
    for i, entry in enumerate(ROLES):
        role, keys, (money, item), gift, after, greets, asides, checks, win, lose = entry[:10]
        zone = entry[10] if len(entry) > 10 else 0
        b = BASE + 20 * i
        win_n, lose_n = b + 10, b + 11
        if isinstance(asides, tuple):
            asides = [asides]
        if zone == 0 and role in townsfolk_more.SETS:
            # several whole conversations (townsfolk_more.py), packed five nodes each into the role's twenty: two
            # openings, the aside's answer, the win, the lose. The server picks an opening by spawn, so each villager
            # gets one set - its own checks, aside and outcome lines
            sets = [(greets, asides[0], checks, win, lose)] + townsfolk_more.SETS[role]
            assert len(sets) * 5 <= 20, role
            starts = []
            for j, (gr, (ask, answer), chk, w, lo) in enumerate(sets):
                o = b + 5 * j
                (t1, s1, d1), (t2, s2, d2) = chk
                assert s1 != s2 and len(gr) == 2, (role, j)
                tries = [(t1, s1, d1, o + 3, o + 4, ""), (t2, s2, d2, o + 3, o + 4, "")]
                opts = tries + [(ask, "", 0, o + 2, o + 2, "", ONCE), ("Farewell.", "", 0, END, END, "")]
                for g, text in enumerate(gr):
                    dialogue[o + g] = (text, opts, {"emote": TALK})
                    starts.append(o + g)
                dialogue[o + 2] = (answer, opts, {"emote": TALK})
                dialogue[o + 3] = (w, [("Thank you.", "", 0, PEACE, PEACE, "")], {"emote": BOW})
                dialogue[o + 4] = (lo, [("Fair enough.", "", 0, SOUR, SOUR, "")], {"emote": NO})
            # interleaved (every set's first opening, then every second one): the pick is spawn % count, and
            # neighbouring villagers often have neighbouring spawn ids - four in a row get four different sets
            starts = starts[0::2] + starts[1::2]
            rows.append((i, role, keys, ",".join(map(str, starts)), money, item, gift, after, zone))
            continue
        assert len(greets) <= 10 and len(asides) <= 8
        (t1, s1, d1), (t2, s2, d2) = checks
        assert s1 != s2
        tries = [(t1, s1, d1, win_n, lose_n, ""), (t2, s2, d2, win_n, lose_n, "")]
        bye = ("Farewell.", "", 0, END, END, "")
        asks = [(ask, "", 0, b + 12 + n, b + 12 + n, "", ONCE) for n, (ask, _answer) in enumerate(asides)]
        starts = []
        for g, text in enumerate(greets):
            dialogue[b + g] = (text, tries + asks + [bye], {"emote": TALK})
            starts.append(b + g)
        for n, (_ask, answer) in enumerate(asides):
            dialogue[b + 12 + n] = (answer, tries + asks + [bye], {"emote": TALK})
        dialogue[win_n] = (win, [("Thank you.", "", 0, PEACE, PEACE, "")], {"emote": BOW})
        dialogue[lose_n] = (lose, [("Fair enough.", "", 0, SOUR, SOUR, "")], {"emote": NO})
        rows.append((i, role, keys, ",".join(map(str, starts)), money, item, gift, after, zone))
    return dialogue, rows


import guards  # noqa: E402  (named guards first: their names must match before the generic guard role)
import campaign  # noqa: E402
if campaign.RAZORMAN:
    # Razorman Christmas's own towns (tools/rm_townsfolk.py): the Barrens, Durotar and Orgrimmar's roles - the main
    # campaign's are written for the Alliance lands and never stand there
    import rm_townsfolk  # noqa: E402
    ROLES = rm_townsfolk.ROLES
else:
    ROLES = (guards.ROLES + MENETHIL_ROLES + REFUGE_ROLES + BADLANDS_ROLES + CAPITAL_ROLES + THORIUM_ROLES +
             IRONFORGE_ROLES + STORMWIND_ROLES + ELWYNN_ROLES + ROLES)

# Every one-of-a-kind villager's own talk, and the pools for a generic name spawned many times (villagers_*.py,
# SPOILERS). Keyed "=name" (an exact name match, DndDialogue.cpp TownRoleOf), ahead of every other role. Node ids:
# a person 100000 + 10 * n (two openings, two asides, win, lose), a pool 150000 + 50 * n (up to ten sets of five) -
# clear of the encounters' <id>01.. (ids under 1000, asserted in make_world_sql.py) and the roles' 9000-10999.
PEOPLE_BASE, POOL_BASE = 100000, 150000
QUEST_TALK_BASE, QUEST_TALK_SPAN = 170000, 20      # tools/quests.py talk(): a block of node ids each


def _quest_talks(name, back):
    """a villager's quest talks (tools/quests.py TALKS): (options for their hub, the nodes they open)"""
    import quests
    quests._load()
    opts, nodes = [], {}
    for need, option, pages, choices in quests.TALKS.get(name.lower(), []):
        k = _quest_talks.next
        _quest_talks.next += 1
        b = QUEST_TALK_BASE + QUEST_TALK_SPAN * k
        assert len(pages) <= 8 and len(choices) <= 8, f"{name}: a quest talk of at most 8 pages and 8 choices"
        opts.append((option, "", 0, b, b, "", {"need": need, "once": True} if need else {"once": True}))
        for i, (text, effects) in enumerate(pages):
            last = i == len(pages) - 1
            if not last:
                nxt = [("Go on.", "", 0, b + i + 1, b + i + 1, "")]
            elif choices:
                nxt = [(c_text, "", 0, b + 10 + j, b + 10 + j, "", {"need": c_need} if c_need else {})
                       for j, (c_text, c_need, _r, _e) in enumerate(choices)]
            else:
                nxt = [("(Back.)", "", 0, back, back, ""), ("Farewell.", "", 0, END, END, "")]
            extra = {"emote": TALK}
            if effects:
                extra["story"] = effects
            nodes[b + i] = (text, nxt, extra)
        for j, (_t, _n, reply, effects) in enumerate(choices):
            extra = {"emote": TALK}
            if effects:
                extra["story"] = effects
            nodes[b + 10 + j] = (reply, [("(Back.)", "", 0, back, back, ""), ("Farewell.", "", 0, END, END, "")], extra)
    return opts, nodes


_quest_talks.next = 0
QUEST_HUBS = {}          # role row ("folk#12") -> its quest-only opening (a settled talk's way back in)


def _role_like(like):
    for r in ROLES:
        if r[0] == like:
            return r
    raise KeyError(f"no townsfolk role {like!r} to be like")


def _build_people():
    import villagers
    dialogue, rows = {}, []
    names = set()
    for n, v in enumerate(villagers.PEOPLE):
        assert v["name"].lower() not in names, f"two talks for {v['name']}"
        names.add(v["name"].lower())
        like = _role_like(v["like"])
        money, item = v.get("gift", like[2])
        card, after = v.get("card", like[3]), v["after"]
        o = PEOPLE_BASE + 10 * n
        (t1, s1, d1), (t2, s2, d2) = v["checks"]
        assert s1 != s2, v["name"]
        assert 1 <= len(v["greets"]) <= 2 and 1 <= len(v["asides"]) <= 2, v["name"]
        opts = [(t1, s1, d1, o + 4, o + 5, ""), (t2, s2, d2, o + 4, o + 5, "")]
        opts += [(ask, "", 0, o + 2 + a, o + 2 + a, "", ONCE) for a, (ask, _ans) in enumerate(v["asides"])]
        q_opts, q_nodes = _quest_talks(v["name"], o)      # what they have to say about a quest (tools/quests.py)
        opts = q_opts + opts
        dialogue.update(q_nodes)
        opts += [("Farewell.", "", 0, END, END, "")]
        if q_opts:
            # once their own talk is settled (won or lost) they still have this to say: a screen of the quest options
            # alone, opened when one of them is there to be taken (DndDialogue.cpp StartTownTalk)
            dialogue[o + 6] = (v["after"], q_opts + [("Farewell.", "", 0, END, END, "")], {"emote": TALK})
            QUEST_HUBS[f"{v['like']}#{n}"] = o + 6
        starts = []
        for g, text in enumerate(v["greets"]):
            dialogue[o + g] = (text, opts, {"emote": TALK})
            starts.append(o + g)
        for a, (_ask, ans) in enumerate(v["asides"]):
            dialogue[o + 2 + a] = (ans, opts, {"emote": TALK})
        dialogue[o + 4] = (v["win"], [("Thank you.", "", 0, PEACE, PEACE, "")], {"emote": BOW})
        dialogue[o + 5] = (v["lose"], [("Fair enough.", "", 0, SOUR, SOUR, "")], {"emote": NO})
        rows.append((f"{v['like']}#{n}", "=" + v["name"].lower(), ",".join(map(str, starts)), money, item, card, after))
    for n, (name, p) in enumerate(villagers.POOLS.items()):
        assert name.lower() not in names, f"{name} is both a person and a pool"
        names.add(name.lower())
        like = _role_like(p["like"])
        money, item = p.get("gift", like[2])
        card, after = p.get("card", like[3]), p["after"]
        b = POOL_BASE + 50 * n
        assert 2 <= len(p["sets"]) <= 10, name
        starts = []
        for j, (gr, (ask, answer), chk, w, lo) in enumerate(p["sets"]):
            o = b + 5 * j
            (t1, s1, d1), (t2, s2, d2) = chk
            assert s1 != s2 and len(gr) == 2, (name, j)
            opts = [(t1, s1, d1, o + 3, o + 4, ""), (t2, s2, d2, o + 3, o + 4, ""),
                    (ask, "", 0, o + 2, o + 2, "", ONCE), ("Farewell.", "", 0, END, END, "")]
            for g, text in enumerate(gr):
                dialogue[o + g] = (text, opts, {"emote": TALK})
                starts.append(o + g)
            dialogue[o + 2] = (answer, opts, {"emote": TALK})
            dialogue[o + 3] = (w, [("Thank you.", "", 0, PEACE, PEACE, "")], {"emote": BOW})
            dialogue[o + 4] = (lo, [("Fair enough.", "", 0, SOUR, SOUR, "")], {"emote": NO})
        starts = starts[0::2] + starts[1::2]          # neighbouring spawns get different sets (see _build)
        rows.append((f"{p['like']}#p{n}", "=" + name.lower(), ",".join(map(str, starts)), money, item, card, after))
    import quests
    unknown = set(quests.TALKS) - {v["name"].lower() for v in villagers.PEOPLE}
    assert not unknown, f"quest talks for villagers who don't exist (villagers_*.py names): {sorted(unknown)}"
    return dialogue, rows


DIALOGUE, ROLE_ROWS = _build()
_people_dialogue, _people_rows = _build_people()
assert not set(_people_dialogue) & set(DIALOGUE), "villager node ids clash with the roles'"
DIALOGUE.update(_people_dialogue)
# the people and pools first (an exact name beats any keyword), then the roles as before
ROLE_ROWS = ([(o, r, k, n, m, it, g, a, 0) for o, (r, k, n, m, it, g, a) in enumerate(_people_rows)] +
             [(len(_people_rows) + o, r, k, n, m, it, g, a, z) for o, r, k, n, m, it, g, a, z in ROLE_ROWS])
# 9000-10999: encounters 90-109 are never used, so their <id>01.. dialogue block is the townsfolk's (asserted in
# make_world_sql.py)
assert len(ROLES) * 20 < 2000, "townsfolk node ids run into the next block"

# WoW-only NPCs that clash with the D&D lands (class and profession trainers, PvP, the gnome tank range); all spawns
# of seasonal events in the area go too. Only inside AREA: Ironforge and the rest of the world are untouched.
PRUNE = [895, 916, 944, 926, 912, 2878, 460, 837,                 # class and pet trainers
         1355, 1701, 4772, 1241, 1700, 1702, 9980,               # profession / riding trainers, stable master
         26007, 26760, 26012, 39678,                             # arena, battlemasters, the speechwriter
         39349, 39263, 39711, 39715, 39716, 39717, 39396, 39420, 39368, 39386, 39675, 39275,   # the tank range
         15127, 15130, 14983, 14984, 15124,                      # Refuge Pointe: Arathi Basin's League, Smokywood
         26724, 26738, 26739, 26740, 26741, 26742, 26743, 26744, 26745, 26747, 26748, 26749, 26751, 26752, 26753,
         26754, 26755, 26756, 26757, 26758, 26759, 26765,        # Elwynn: the tournament's reward pedestals
         26307, 26309, 26324, 26325, 26326, 26327, 26328, 26329, 26330, 26331, 26332, 26075]   # and its trainers
AREA = ("c.`map` = 0 AND ((c.`position_x` BETWEEN -6500 AND -4700 AND c.`position_y` BETWEEN -2700 AND 1000 "
        "AND NOT (c.`position_x` > -5080 AND c.`position_y` < -620))"                      # Dun Morogh, not Ironforge
        " OR (c.`position_x` BETWEEN -5960 AND -4600 AND c.`position_y` BETWEEN -4450 AND -2400)"    # Loch Modan
        " OR (c.`position_x` BETWEEN -4150 AND -2250 AND c.`position_y` BETWEEN -3700 AND -450)"     # the Wetlands
        " OR (c.`position_x` BETWEEN -2300 AND -550 AND c.`position_y` BETWEEN -4000 AND -1450)"    # Arathi
        " OR (c.`position_x` BETWEEN -7300 AND -5990 AND c.`position_y` BETWEEN -4500 AND -2100)"   # the Badlands
        " OR (c.`position_x` BETWEEN -7150 AND -6300 AND c.`position_y` BETWEEN -2050 AND -450)"     # Searing Gorge
        " OR (c.`position_x` BETWEEN -5080 AND -4550 AND c.`position_y` BETWEEN -1330 AND -845)"    # Ironforge
        " OR (c.`position_x` BETWEEN -9120 AND -8250 AND c.`position_y` BETWEEN 260 AND 1450)"      # Stormwind
        " OR (c.`position_x` BETWEEN -10120 AND -8650 AND c.`position_y` BETWEEN -1350 AND 950))")  # Elwynn

# D&D titles under the names (creature_template.subname); these villagers live only in Dun Morogh
TITLES = {
    829: "Provisioner", 836: "Tanner", 3162: "Tanner", 1694: "Tinker", 2326: "Chirurgeon", 1237: "Victualler",
    1697: "Vintner", 8508: "Angler", 1690: "Smith's Supplies", 1692: "Peddler", 6806: "Tavern Hand",
    7954: "Clockwork Steeds", 7955: "Clockwork Steeds", 727: "The Mountain Watch", 13076: "The Mountain Watch",
    853: "Coldridge Watch", 5595: "Gate Warden", 1267: "Brewmaster", 1373: "Cellarer", 1374: "Brewer", 1375: "Brewer",
    1376: "Depot Master", 1104: "Armorer", 945: "Weaponsmith",
}
if campaign.RAZORMAN:               # its own towns' area, prunes, titles and gifts (tools/rm_townsfolk.py)
    PRUNE, AREA, TITLES = rm_townsfolk.PRUNE, rm_townsfolk.AREA, rm_townsfolk.TITLES


def q(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def strip_sql(custom_guid):
    titles = "\n".join(f"UPDATE `creature_template` SET `subname` = '{q(t)}' WHERE `entry` = {e};" for e, t in TITLES.items())
    return f"""-- townsfolk (tools/townsfolk.py): WoW-only NPCs leave Dun Morogh; seasonal event crowds too
DELETE c FROM `creature` c JOIN `creature_template` t ON t.`entry` = c.`id`
 WHERE {AREA} AND c.`guid` < {custom_guid}
   AND (c.`id` IN ({",".join(map(str, PRUNE))}) OR t.`subname` LIKE '%Trainer%' OR t.`subname` LIKE '%Battlemaster%'
        OR t.`subname` = 'Stable Master');
DELETE c FROM `creature` c JOIN `game_event_creature` g ON g.`guid` = c.`guid`
 WHERE {AREA} AND c.`guid` < {custom_guid};
DELETE FROM `creature_addon` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `creature_formations` WHERE `memberGUID` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `pool_creature` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `game_event_creature` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `game_event_model_equip` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `game_event_npc_vendor` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
DELETE FROM `game_event_npcflag` WHERE `guid` NOT IN (SELECT `guid` FROM `creature`);
-- D&D titles
{titles}
"""


# tavern games per role (DndTavern.cpp; the table: addon DnDTavern.lua) - innkeepers deal and roll, brewers drink
GAMES = {"inn": "dice,cards", "brewer": "drink"}

# What else a villager might give for being won round, besides the role's own gift: one of them all is picked for each
# talk (DndDialogue.cpp TownResult), so not every healer hands over the same draught. Keyed like GAMES ("harbor_healer"
# and "inn#3" are a healer and an innkeeper); a villager with a gift of its own (named guards, villagers_*.py "gift")
# keeps it. Each about the worth of the role's own gift - consumables and coin, never gear.
#   kind: [(copper, item, card text), ...]
GIFT_POOLS = {
    "healer": [(0, 955, "A scroll of Cure Wounds, copied out in a careful hand."),
               (0, 954, "A scroll of Healing Word, the ink barely dry.")],
    "inn": [(300, 414, "A wedge of sharp cheese for the road and a few coins from the till."),
            (300, 3770, "A mutton chop wrapped in cloth, still warm, and a few coins from the till.")],
    "guard": [(600, 0, "A few coins from the watch's purse, for the trouble."),
              (0, 16005, "A flask of alchemist's fire from the armoury. \"Throw it. Don't drink it.\"")],
    "noble": [(0, 1180, "A scroll of Bless, sealed with wax and someone's signet."),
              (1000, 9355, "A smaller purse - and a fine earring, pressed on you as an afterthought.")],
    "brewer": [(400, 2070, "A round of cheese from the cellar, and a few coins.")],
    "smith": [(0, 18512, "A stoppered vial of etching acid from the bench. \"Mind your fingers.\"")],
    "rancher": [(300, 3770, "A mutton chop from the smokehouse, and a few coins.")],
    "miner": [(0, 10562, "A smokepowder charge in oilcloth, the kind they use on stubborn rock.")],
    "tinker": [(0, 10562, "A smokepowder bomb of their own design. \"Probably stable.\"")],
    "merchant": [(200, 118, "A few coins and a healing draught from the back of the stall."),
                 (300, 4541, "Fresh bread from the morning's batch, and a few coins.")],
    "sailor": [(300, 4592, "A dried snapper from the galley, and a few coins.")],
    "court": [(0, 2290, "A scroll of Magic Missile from the archive's spare shelf."),
              (0, 1180, "A scroll of Bless, given with a quiet word.")],
    "abbey": [(0, 955, "A scroll of Cure Wounds from the abbey's stores."),
              (0, 1180, "A scroll of Bless, given with a quiet word.")],
    "gnome": [(400, 10562, "A few coins and a smokepowder bomb. \"Gnomeregan's last export.\"")],
    "dwarf": [(400, 414, "A few coins and a wedge of good dwarven cheese.")],
    "folk": [(200, 4536, "A shiny red apple and a few coins."),
             (0, 5115, "A dried wishbone, for luck. It's what they have."),
             (300, 4540, "A heel of bread and a few coins.")],
}


if campaign.RAZORMAN:
    GIFT_POOLS = rm_townsfolk.GIFT_POOLS
    GAMES = rm_townsfolk.GAMES


def gift_kind(role):
    return role.split("#")[0].split("_", 1)[-1]


def gifts_sql():
    """the other gifts each role's villagers may give (GIFT_POOLS), for every role whose gift is its kind's own"""
    base = {r[0]: r[2] for r in ROLES}                    # (money, item) as the role was written
    rows = []
    for o, r, k, n, m, it, g, a, z in ROLE_ROWS:
        kind = gift_kind(r)
        own = base.get(r.split("#")[0])
        if kind not in GIFT_POOLS or (own is not None and (m, it) != tuple(own)):
            continue                                     # a gift of its own: kept
        for money, item, text in GIFT_POOLS[kind]:
            assert len(text) <= 255, text
            rows.append(f"({o}, {money}, {item}, '{q(text)}')")
    return f"""-- other gifts a role's villagers may give (tools/townsfolk.py GIFT_POOLS): one of these or the role's own
DROP TABLE IF EXISTS `dnd_townsfolk_gift`;
CREATE TABLE `dnd_townsfolk_gift` (
  `ord` INT UNSIGNED NOT NULL,
  `money` INT UNSIGNED NOT NULL DEFAULT 0,
  `item` INT UNSIGNED NOT NULL DEFAULT 0,
  `gift` VARCHAR(255) NOT NULL DEFAULT '',
  KEY (`ord`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
INSERT INTO `dnd_townsfolk_gift` (`ord`, `money`, `item`, `gift`) VALUES
{",".join(chr(10) + r for r in rows).lstrip(",")};
"""


def roles_sql():
    rows = ",\n".join(f"({o}, '{r}', '{q(k)}', '{n}', {m}, {it}, '{q(g)}', '{q(a)}', "
                      f"'{GAMES.get(r.split('#')[0].split('_', 1)[-1], '')}', {z}, {QUEST_HUBS.get(r, 0)})"
                      for o, r, k, n, m, it, g, a, z in ROLE_ROWS)
    return f"""-- townsfolk roles (tools/townsfolk.py): who says what, and the gift for winning them round
DROP TABLE IF EXISTS `dnd_townsfolk_role`;
CREATE TABLE `dnd_townsfolk_role` (
  `ord` INT UNSIGNED NOT NULL,
  `role` VARCHAR(32) NOT NULL,
  `keywords` VARCHAR(255) NOT NULL DEFAULT '',
  `nodes` VARCHAR(255) NOT NULL DEFAULT '',
  `money` INT UNSIGNED NOT NULL DEFAULT 0,
  `item` INT UNSIGNED NOT NULL DEFAULT 0,
  `gift` VARCHAR(255) NOT NULL DEFAULT '',
  `after_text` VARCHAR(255) NOT NULL DEFAULT '',
  `games` VARCHAR(32) NOT NULL DEFAULT '',
  `zone` INT UNSIGNED NOT NULL DEFAULT 0,
  `quest_node` INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY (`ord`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
INSERT INTO `dnd_townsfolk_role` (`ord`, `role`, `keywords`, `nodes`, `money`, `item`, `gift`, `after_text`, `games`, `zone`, `quest_node`) VALUES
{rows};
"""
