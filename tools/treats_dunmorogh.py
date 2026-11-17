"""Dun Morogh's treats (SPOILERS: what's hidden where). Built by tools/make_treats_sql.py; format in treats_coldridge.py.

Anchors come from the zone's stripped spawn points away from towns (treat_anchors.anchors with town_radius=50).
Flags feed Dun Morogh's conversations (dialogue_dunmorogh.py); songbird (111) is the air the boundary stone (125) wants.
python tools/check_treats.py lints all three zones (texts, items, unused flags) and prints each zone's balance.
"""

TREATS = [
    {"id": 101, "anchor": "camp:319", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Gnawed bones and a trampled trogg nest, long abandoned.",
     "found": "Something metal is trodden into the floor of the nest.",
     "claim": "A mountaineer's signet ring, stamped with the Ironforge seal and a name: Thalgrim Coppervein. Kin of the "
              "prospector back in Coldridge, maybe - he never mentioned anyone missing.",
     "money": 800, "flag": "signet"},
    {"id": 102, "anchor": "go:9417", "tell": "crate", "game": "cipher", "kind": "active", "skill": "Investigation", "dc": 13,
     "free": "Gnome",
     "success": "A gnomish toolbox with a lettered clasp, the name 'Bink' etched into the lid. Under the wrenches: a radiation badge gone dark, "
                "and a letter - '...if anyone finds this, tell the others I made it out of Gnomeregan. Mostly.' A few coins "
                "are sewn into the lining.",
     "free_text": "Gnomish shorthand - you read it like your own mother's handwriting.",
     "fail": "Wrenches, gears and a sharp chemical smell. Nothing you can make sense of.",
     "money": 2500},
    {"id": 103, "anchor": "camp:2446", "tell": "mound", "game": "dig", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A low heap of stones and snow, too neat to be natural, marked with a bent spanner.",
     "found": "Poking out of the snow at the edge of the heap: the corner of a leather journal.",
     "claim": "A journal, the last pages in a shaking hand: 'Day forty outside. The others don't remember their names "
              "any more. I write mine every morning so I won't forget. Fimble. Fimble. Fimble.'",
     "flag": "fimble"},
    {"id": 104, "anchor": "go:9940", "tell": "chest", "game": "lock", "kind": "active", "skill": "Sleight of Hand", "dc": 14,
     "success": "The lock is troll-work, crude but clever - knucklebones for tumblers. It clicks. Inside, wrapped in "
                "hide: a little red vial and a handful of coins the Frostmane took off travellers.",
     "fail": "The lock bites back: a bone needle hidden in the hasp jabs your thumb. Whatever's inside, the trolls can "
             "keep it.",
     "money": 1800, "item": 118},
    {"id": 105, "anchor": "camp:2965", "tell": "skulls", "game": "mosaic", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A ring of troll skulls on stakes, their eye sockets packed with frost.",
     "found": "Something is tucked inside one of the skulls.",
     "claim": "A map painted on hide, cut into squares and laid back crooked. Turned right, it shows the Frostmane caves, and a chieftain's mark at the deepest "
              "point. Whoever leads the Frostmane, this is where they sleep.",
     "flag": "frostmane_map"},
    {"id": 106, "anchor": "go:10182", "tell": "campfire", "kind": "active", "skill": "Nature", "dc": 13,
     "success": "Around the cold fire, bundles of a pale blue weed hang drying on sticks. Shimmerweed - the Frostmane seers "
                "chew it before a vision. You take the cleanest bundle; an alchemist would pay well for it.",
     "fail": "Bundles of some pale weed drying by the fire. Medicine, poison or dinner - you couldn't say.",
     "money": 1200, "flag": "shimmerweed"},
    {"id": 107, "anchor": "go:29633", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 14,
     "success": "A dwarf hunter, picked over by wendigos - but not killed by them. The wound in his neck is too small and "
                "too neat. Something else got him first; the wendigos only found him after. His pouch is still on his "
                "belt, and in it his field book: thirty years of tracks, weather-signs and snow-craft in a tiny, "
                "careful hand. It reads like sitting by his fire.",
     "fail": "Bones and torn leather. The wendigos have been at him; there isn't much left to read.",
     "money": 2000, "flag": "neat_wound", "grant": "Survival"},
    {"id": 108, "anchor": "go:205281", "tell": "crate", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A heavy wooden locker, claw-scored and stinking of old meat.",
     "found": "Behind the locker, wedged deep against the rock, a glint of steel.",
     "claim": "A skinning knife with a Stormpike crest on the pommel, dropped by someone leaving in a great hurry - and "
              "no ordinary knife: the edge takes the light like water, and it has not a speck of rust on it. A note is "
              "wound round the handle: 'Whoever finds this - the beast sleeps by day. GO BY DAY.'",
     "item": 12259, "flag": "sleeps_by_day"},
    {"id": 109, "anchor": "camp:3140", "tell": "mound", "game": "tracks", "kind": "active", "skill": "Survival", "dc": 14,
     "success": "Huge splayed prints circle the heaped stones and lead off toward the caves - something far bigger than "
                "a wolf, on two legs, dragging its left foot. Under the snow: the remains of its last kill, and a "
                "hunter's pouch it had no use for.",
     "fail": "Prints everywhere, crossing and re-crossing - wolf, boar, something bigger. You lose the thread.",
     "money": 1500, "flag": "lame_beast"},
    {"id": 110, "anchor": "go:85764", "tell": "cart", "kind": "active", "skill": "Athletics", "dc": 11,
     "success": "You heave the overturned ore cart back onto its wheels. Beneath it, pressed flat into the snow, a miner's pack: fur-lined boots that never seem to sink in the snow, a candle stub, and his last week's pay.",
     "fail": "The cart doesn't budge. Whatever's under it is staying there.",
     "money": 3000, "item": 2569},
    {"id": 111, "anchor": "go:29343", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A trogg trophy pile: helmets, boots and a dented shield, all heaped together.",
     "found": "One of the helmets rattles when the wind catches it.",
     "claim": "Inside the dented helmet, a little brass box - and in it a clockwork songbird that still sings when you "
              "wind it: four notes, over and over, the first bar of an old Bronzebeard marching air. Someone made this "
              "for a child. By the third winding you could whistle it in your sleep.",
     "money": 500, "flag": "songbird"},
    {"id": 112, "anchor": "go:205249", "tell": "rune", "game": "runes", "kind": "active", "skill": "History", "dc": 13,
     "free": "Dwarf",
     "success": "Miners' marks, centuries old: a hammer, a crossed-out eye, and the rune that means 'beast below'. The "
                "old miners knew what slept under this mountain - and that it could barely see. Under the stone they "
                "left an offering for luck: coins gone green with age.",
     "free_text": "Your grandfather taught you these marks before you could hold a pick.",
     "fail": "Scratches and old marks. Miners' doodles, probably.",
     "money": 4000, "flag": "beast_below"},
    {"id": 113, "anchor": "go:205174", "tell": "campfire", "game": "pour", "kind": "active", "skill": "Nature", "dc": 10,
     "success": "A herbalist's camp, abandoned: drying racks and a broken mortar. Her last batch is still on the rack, half bottled, the measures scratched on the vials. You finish pouring it to her marks - peacebloom and silverleaf, by the smell.",
     "fail": "Dead leaves and a broken mortar. Whatever grew here, it's all brown now.",
     "item": 118},
    {"id": 114, "anchor": "go:10663", "tell": "crystal", "game": "tune", "kind": "passive", "skill": "Perception", "dc": 12,
     "look": "Frost-crystals have grown right over an old mountaineer ammo crate, and they hum when the wind rises.",
     "found": "The crate's lid is frozen shut under the crystals - but the hum changes when you lean on it.",
     "claim": "Set ringing together, the crystals shiver the ice off the lid in one sheet. Inside, in a nest of wadding: a "
              "powder horn engraved 'For Hegnar, from the lads at Steelgrill's'. Empty now, but beautifully made - and "
              "worth a round of drinks to the right dwarf.",
     "money": 900},
    {"id": 115, "anchor": "go:10850", "tell": "chest", "game": "dial", "kind": "active", "skill": "Sleight of Hand", "dc": 13,
     "success": "A miner's strongbox with a dial: trogg-proof, he thought, but not you-proof. Inside, his savings and a sealed red vial.",
     "fail": "The lock jams, and a trogg somewhere below hoots at the noise. Best leave it.",
     "money": 2500, "item": 118},
    {"id": 116, "anchor": "go:29334", "tell": "bones", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "The scattered leavings of a wendigo's meal.",
     "found": "Among the bones, a glint of metal - a ring, still on a finger.",
     "claim": "A plain silver band engraved inside: 'To Brann, from Hilda. Come home safe.' You take it, meaning to find "
              "Hilda one day.",
     "money": 1500},
    {"id": 117, "anchor": "camp:153429", "tell": "mound", "game": "stack", "kind": "active", "skill": "Religion", "dc": 13,
     "success": "Three low cairns, each marked with the hammer of the Explorers - the last one tumbled by the wind. You build it up again, stone on stone, and say the old words over them. The cold "
                "seems to ease a little, and at the foot of the last cairn you find an offering left by a mourner long "
                "ago - coins, for the ferryman.",
     "fail": "Three low cairns in the snow. You stand a while, but whoever lies here stays silent.",
     "money": 1800},
    {"id": 118, "anchor": "camp:2292", "tell": "ice", "game": "ice", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A block of ice where meltwater pooled and froze - with the splintered corner of a supply crate sticking "
             "out of it. A bear dragged it this far and gave up.",
     "found": "Something wrapped in waxed cloth is frozen in beside the crate.",
     "claim": "Two hard biscuits and a healing draught in waxed cloth - an Ironforge quartermaster's seal on the wrap, "
              "and not a drop spoiled.",
     "item": 118},
    {"id": 119, "anchor": "camp:2311", "tell": "cart", "game": "pry", "kind": "active", "skill": "Investigation", "dc": 13,
     "success": "The cart was carrying ore to Ironforge when something big stopped it. Under the seat, a drawer nailed shut: the "
                "carter's purse and a bill of lading signed by a very angry foreman.",
     "fail": "A wrecked cart. Whatever was worth having went with whoever got away.",
     "money": 2200},
    {"id": 120, "anchor": "camp:2407", "tell": "skulls", "kind": "passive", "skill": "Perception", "dc": 15,
     "look": "A snow leopard's den, strewn with the bones of its prey.",
     "found": "Deep in the den, something that isn't bone.",
     "claim": "A gnomish pocket-watch, still ticking, with 'GNOMEREGAN - PROPERTY OF THE TINKERS' COUNCIL' stamped on the "
              "back, and a fat purse the same unlucky gnome was carrying. The leopard must have liked how they shone.",
     "money": 3000},
    {"id": 121, "anchor": "camp:2958", "tell": "crate", "kind": "active", "skill": "Investigation", "dc": 12,
     "success": "A Frostmane supply cache: furs, bones - and a heavy pouch of grey rock salt, wrapped with great care. The "
                "trolls must value it. You take the salt.",
     "fail": "Furs and bones. Nothing you'd want to carry.",
     "flag": "salt"},
    {"id": 122, "anchor": "camp:3146", "tell": "mound", "game": "dig", "kind": "active", "skill": "Survival", "dc": 13,
     "success": "Somebody buried a cache here and marked it with three stones in a line. Under the snow: a hunter's spare "
                "kit and a little money.",
     "fail": "Snow, rocks and more snow.",
     "money": 1500, "item": 20906},
    {"id": 123, "anchor": "camp:3213", "tell": "campfire", "kind": "passive", "skill": "Perception", "dc": 11,
     "look": "A hunters' camp, long cold. A black bear has been nosing round it.",
     "found": "Hanging high in a tree, out of the bear's reach: a bundle.",
     "claim": "A smooth stone on a cord, rubbed bright by a prospector's thumb, wrapped in cloth - and a note: 'For whoever comes after. It always got me moving first.'",
     "item": 21934},
    {"id": 124, "anchor": "camp:4134", "tell": "bones", "kind": "active", "skill": "Medicine", "dc": 13,
     "success": "A ram, brought down by something that bit clean through its leg. Whatever it was, it's long gone - but the "
                "rider's saddlebag is still strapped to the carcass.",
     "fail": "A dead ram. You can't tell much more than that.",
     "money": 2000, "item": 118},
    {"id": 125, "anchor": "camp:4370", "tell": "rune", "game": "song", "hint": "songbird", "kind": "active",
     "skill": "History", "dc": 14, "free": "Dwarf",
     "success": "An old boundary stone from the Three Hammers days, carved with the clan marks of the Bronzebeards - and "
                "under them, a row of four small holes, like a flute's. A singing-lock. The soldiers who hid things "
                "behind stones like this opened them with a marching air.",
     "free_text": "Bronzebeard marks - every dwarf child knows them. The tune is another matter.",
     "fail": "An old stone with old carvings, too worn to read.",
     "money": 3500, "item": 858},
    {"id": 126, "anchor": "go:205375", "tell": "cart", "game": "geode", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "An abandoned prospector's barrow, tipped on its side, its ore spilled in the snow.",
     "found": "One lump of the spilled ore is the wrong shape - round, knobbly, and far too heavy.",
     "claim": "Not ore at all: a geode, packed with smoky crystal. The prospector never knew what he'd dug up. Under it "
              "lies the purse he dropped in his hurry, and a scrap of map with a seam marked on it.",
     "money": 1800},
    {"id": 127, "anchor": "go:205299", "tell": "campfire", "game": "smoke", "kind": "active", "skill": "Nature", "dc": 12,
     "success": "Bees have made a hive in the hollow of a dead tree beside the old fire. You smoke them sleepy with the "
                "embers and help yourself to a dripping honeycomb.",
     "fail": "Something buzzes angrily in the dead tree. You decide you don't want to know what.",
     "flag": "honeycomb"},
    {"id": 128, "anchor": "camp:86340", "tell": "crate", "game": "maze", "kind": "passive", "skill": "Perception", "dc": 14,
     "look": "A gnomish crate, its lid blown off from the inside.",
     "found": "Inside, a gnomish puzzle-tray: a marble, a field of holes, and something tiny whirring in the locked compartment at the end.",
     "claim": "A clockwork beetle, the size of your thumb, that walks in circles and then sits up and beeps. Utterly "
              "useless, utterly delightful.",
     "money": 800},
    # a trial (press your luck, DndTreats.cpp): read on, page after page, Wisdom saves against the book's pull
    {"id": 129, "anchor": "camp:4111", "tell": "chest", "kind": "passive", "skill": "Perception", "dc": 13,
     "look": "A battered chest, half-buried in a drift, its lid frozen shut at one corner.",
     "found": "Through the gap under the lid: the corner of a book, bound in grey hide, its pages stirring in no wind.",
     "claim": "A grimoire, cold as the snow around it. The first page is blank until you look at it - then the ink "
              "crawls up out of the paper to meet your eye. It wants to be read. Every page you take in pulls at your mind "
              "a little harder than the last.",
     "trial": {"check": "Wisdom save", "dcs": [11, 13, 15, 17], "rungs": [
         ("gold:1500", "The first page gives up a frost-mage's household notes - and a list of what the mage's things would "
                       "fetch. You copy it out: a dealer in Ironforge pays for this kind of thing."),
         ("item:1180", "The second page is a working: you feel it settle into a scroll you didn't know you were holding. "
                       "A blessing, ready to read aloud."),
         ("skill:Arcana", "Three pages in, the book stops showing you spells and starts showing you why they work. "
                          "You'll never look at magic the same way."),
         ("abil:WIS", "The last page is a mirror. You hold your own gaze until the book gives up - and close it knowing "
                      "something about yourself you can't put into words. You are wiser for it, for good."),
     ]}},
]

REMOVE_CREATURES = []
