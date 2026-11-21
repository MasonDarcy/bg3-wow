"""SPOILERS. The Arathi Highlands' quests (the framework: tools/quests.py). XP here: 1500 of the zone's 7500 - its
encounters pay the other 6000 (tools/arathi.py).

  Stromgarde's Due (main)        the Syndicate in Arathi: the Northfold road, a chapel full of refugees, the Trollbane
                                 vault
  The Stolen Shadow (main)       a Dabyrie farmhand who walks east in his sleep, and the Witherbark who are calling him
  Or'Kalar's Lessons (side)      the Boulderfist ogres, and the tutor who taught their lord to count
  The Four Rings (side)          elementals the old mages bound on the hills, still bound
  The Voice in the Hall (side)   the Drywhisker kobolds' dig into an old dwarven hall
  Raptor Country (side)          the Dabyries' sheep, and the raptors that take them
  Test Flights (side)            a goblin professor's flying machine, and the buzzards of the mesa
  Hunters Who Don't Come Back (side)  the creepers' nest on the plain

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
(The Syndicate was the Grey Cloaks thread in tools/story.py, the kobolds' dig a part of the Deep Doors; their OUTCOMES,
STARTS and RUMORS stay there.)
"""
from quests import quest, stage, talk

# ================================================================== Stromgarde's Due
quest("stromgarde", 7, "main", "Stromgarde's Due", [
    stage("word", "count:story:q_galen_syndicate|resolved:79|resolved:80|resolved:81>=1", [
        ("", "The Syndicate held half of Stromgarde and all of its roads - the children of Alterac's nobles, turned "
             "brigand."),
        ("story:q_galen_syndicate", "Prince Galen Trollbane held the other half, one street at a time. The Syndicate "
                                    "were after more than streets, he said: his family's vault, high in the keep."),
    ], hints=["\"The Prince is in Stromgarde, holding a corner of his father's city with a handful of soldiers. Ask him "
              "about the Syndicate. He'll tell you. He doesn't talk about much else.\""]),
    stage("road", "resolved:79", [
        ("", "At Northfold, Syndicate highwaymen were robbing a farmer's cart on the road."),
        ("found:wanted_poster", "We'd found a wanted poster with their leader's face on it, and a large sum under it."),
        ("story:highwaymen_split", "His own men turned on him for the money."),
        ("story:highwaymen_quit", "They'd heard their magus had walked out, and gave up the road."),
        ("story:highwaymen_gone,!story:highwaymen_split,!story:highwaymen_quit,!story:highwaymen_dead",
         "They left the cart and ran."),
        ("story:highwaymen_dead", "They're dead on the road they robbed."),
    ], xp=110, hints=["\"The Northfold road's not safe. Carts go out full and come back empty, if they come back.\""]),
    stage("chapel", "resolved:80", [
        ("", "Outside Stromgarde, three Syndicate looters sat round a fire splitting candlesticks. Forty refugees slept in "
             "the old chapel on the hill, with a ward on its door set to burn at sundown - and only its maker knew the "
             "word."),
        ("story:thief_sister", "The thief among them had a sister in the chapel. She put a knife to the hedge-mage's "
                               "throat for the word."),
        ("story:chapel_forced", "We made him tell us. It didn't take long, and we'll remember all of it."),
        ("story:chapel_bought", "We bought the word with their freedom. They walked off laughing."),
        ("story:chapel_rode", "We read the word out of his own notebook, and rode for the chapel, and left them to "
                              "their candlesticks."),
        ("story:chapel_lost", "The sun went down before we had the word."),
        ("story:looters_fought,!story:chapel_lost", "We settled it with steel, and rode for the chapel with the word "
                                                    "off his body."),
    ], xp=140, hints=["\"The refugees from the lower city sleep in the old chapel on the hill now. Safest place in "
                      "Stromgarde, they say. I wouldn't know.\""]),
    stage("vault", "resolved:81", [
        ("", "High in the ruins of the keep, Elysa, the Syndicate's magus, was peeling the Trollbane blood-ward off the "
             "family vault, layer by layer."),
        ("found:trollbane_signet", "We'd found the Trollbane signet ring."),
        ("story:vault_sealed", "The ward closed again, whole. Whatever the Trollbanes left in there stays theirs."),
        ("story:magus_bluffed", "We told her a broken blood-ward takes the hill with it. She didn't want to bet the hill "
                                "on 'probably'."),
        ("story:magus_quit", "She dropped her grey cloak on the vault steps and walked away. The Syndicate pays nothing and "
                             "calls it a share."),
        ("story:magus_dead", "It came to a fight at the vault door."),
    ], xp=180, hints=["\"There's a light in the top of the keep every night. Blue. The soldiers say it's the Syndicate, "
                      "working at something. Every night.\""]),
    stage("told", "story:q_stromgarde_told", [
        ("", "We told Prince Galen Trollbane that his family's vault was shut and the Syndicate's road was open."),
        ("story:vault_sealed,story:highwaymen_gone", "The Syndicate has lost its magus and its road. Arathi is a little "
                                                     "quieter."),
        ("story:orkalar_letter", "With Or'Kalar's hall turned against them too, the Syndicate have nobody left in the "
                                 "highlands who'll let them past."),
    ], xp=70, items=[(1710, 2)],
       hints=["\"The Prince keeps asking if anyone's been up to the keep. He won't go himself. He says it's tactics. "
              "It's his father's door.\""]),
])

talk("Prince Galen Trollbane", "!stage:stromgarde.word", "What does the Syndicate want here?", [
    ("\"Everything. They want it the way children want things - all of it, now, and it was never theirs.\" Galen "
     "looks up at the keep. \"The Syndicate are Alterac's noble houses, or their sons and daughters - the ones who "
     "sold their kingdom to the orcs and lost it anyway. Now they rob farmers on the Northfold road and loot my father's "
     "city.\"", "q_galen_syndicate"),
    ("\"And they want the vault. My family's, in the top of the keep, sealed with a ward in our blood. They've had a "
     "sorceress at it for a month.\" His jaw sets. \"It will hold. It has to hold.\"", ""),
])
talk("Prince Galen Trollbane", "stage:stromgarde.vault,!stage:stromgarde.told", "The vault is safe.", [
    ("You tell him about the road, and the chapel, and the sorceress at the door. Galen listens like a soldier taking "
     "a report, until the end, when he has to look away for a moment. \"My father's door,\" he says. \"Still shut. "
     "Still ours.\"", "q_stromgarde_told,rep:stormwind+1"),
    ("He presses two flasks into your hands from Stromgarde's own stores - the good ones, the last of them. \"Don't "
     "argue. A Trollbane pays his debts. We've had little else to pay them with, lately. Let it be these.\"", ""),
])

# ================================================================== The Stolen Shadow
quest("shadow", 7, "main", "The Stolen Shadow", [
    stage("word", "count:story:q_kenata_wiley|resolved:74|resolved:75>=1", [
        ("", "The Witherbark trolls held the eastern hills, and they had never been content with only the hills."),
        ("story:q_kenata_wiley", "At the Dabyrie farm, the farmhand Wiley had begun walking east in his sleep, every "
                                 "night a little further, toward the troll country. Kenata Dabyrie had cut a lock of "
                                 "his fair hair the week before, to send to his mother, and lost it the same day."),
    ], hints=["\"Something's wrong with the Dabyries' farmhand. Kenata won't say what. Ask her - she might tell "
              "someone who isn't from round here.\""]),
    stage("headhunters", "resolved:74",
          "In the eastern hills, Witherbark headhunters watched the paths down to the farms. They watch no longer.",
          xp=90, hints=["\"The Witherbark keep headhunters on the ridges east of the farms. You won't see them first.\""]),
    stage("circle", "resolved:75", [
        ("", "In a ring of stones, the witch doctor Vol'mun danced round a doll of straw with a lock of fair hair round "
             "its neck, and its shadow stretched toward him across the stones."),
        ("story:shadow_freed", "We knocked the doll out of the circle. Somewhere far off, a dog began to bark."),
        ("story:volmun_cowed", "We prayed louder than he did. His loa listened to us, and he ran."),
        ("story:fetish_broken", "We snapped his own fetish in front of him. His warriors looked at him as if he'd been "
                                "robbed of everything."),
        ("story:volmun_fought", "We fought him in his own circle."),
    ], xp=140, hints=["\"There's drumming in the eastern hills at night now. Not war drums. Something slower.\""]),
    stage("told", "story:q_shadow_told", [
        ("", "Wiley woke up in his own bed at the Dabyrie farm, with no idea where he'd been all month, and ate three "
             "breakfasts."),
        ("story:fetish_broken", "Vol'mun won't be hexing anyone. His own people won't let him near a fire."),
    ], xp=50, items=[(858, 2)],
       hints=["\"The Dabyries' farmhand still sleepwalks, Kenata says. Or he did. Ask her.\""]),
])

talk("Kenata Dabyrie", "!stage:shadow.word", "Is something wrong at the farm?", [
    ("Kenata looks over her shoulder at the bunkhouse before she answers. \"Wiley. Our farmhand. Every night this "
     "month he's got up in his sleep and walked east, toward the troll hills. Every night a little further. Fardel "
     "tied him to the bed. He walked off with the bed.\"", "q_kenata_wiley"),
    ("\"And his hair. I cut him a lock for his mother, the week it started. It was gone off the table by evening, and "
     "there's not a soul out here who'd take it.\" She hugs herself. \"Not a soul.\"", ""),
])
talk("Kenata Dabyrie", "stage:shadow.circle,!stage:shadow.told", "Wiley's shadow is his own again.", [
    ("Kenata stares at you, and then runs for the bunkhouse. When she comes back she's laughing and crying at once. "
     "\"He's AWAKE. He's eating. He says he's had the strangest dream.\" She grabs both your hands. \"Whatever you did. "
     "Whatever it was.\"", "q_shadow_told,lean+1"),
    ("She presses two draughts on you from the farm's strongbox. \"For the troll country. Fardel bought them for "
     "raptors. Take them - we've a farmhand back.\"", ""),
])

# ================================================================== Or'Kalar's Lessons
quest("orkalar", 7, "side", "Or'Kalar's Lessons", [
    stage("word", "count:story:q_nials_ogres|resolved:76|resolved:77|resolved:78>=1", [
        ("", "The Boulderfist ogres had always raided the highlands. Lately they'd started doing it cleverly."),
        ("story:q_nials_ogres", "Captain Nials of Refuge Pointe said the Syndicate's men walked past the ogre hall "
                                "untouched, and his own patrols didn't. Somebody had made a deal with Or'Kalar."),
    ], hints=["\"Captain Nials has a map with ogre country on it and a great many crosses. Ask him about the "
              "Boulderfists.\""]),
    stage("brutes", "resolved:76",
          "Boulderfist brutes and their magus worked the hills west of the Pointe. That patrol won't come back short again.",
          xp=50, hints=["\"Brutes in the hills west of here, with an ogre mage. That's where the patrols go missing.\""]),
    stage("outpost", "resolved:77", [
        ("", "At the Boulderfist Outpost, three ogres were playing a game with a kobold, and couldn't agree who was boss."),
        ("story:kobold_thrown", "We taught them to throw it underhand. They went off into the hills to find another one."),
        ("story:bosses_brawl", "We told the second ogre what the first one called him. They're still settling it."),
        ("story:tin_crowned", "We wore the tin crown. They bowed, badly."),
        ("story:outpost_fought", "We broke up the game."),
    ], xp=60, hints=["\"There's an ogre outpost north of the road. You can hear them laughing from the hill. You don't "
                     "want to know what at.\""]),
    stage("hall", "resolved:78", [
        ("", "In Boulderfist Hall, Or'Kalar was learning to be clever, with a slate and a stub of chalk, from a Syndicate "
             "tutor who took his gold."),
        ("story:tutor_caught", "We told him to look in his tutor's pockets. Or'Kalar learned a new word that day."),
        ("story:orkalar_letter", "We gave him the Syndicate's letter. 'The ogre is a fool.' He went to give them a lesson."),
        ("story:orkalar_spared", "We convinced him that the clever thing was not to fight us. He wrote SCARED on his "
                                 "slate, spelled wrong, and let us go."),
        ("story:orkalar_dead", "Or'Kalar's lessons are over."),
    ], xp=100, hints=["\"The big one lives in a hall in the north hills. Or'Kalar. They say he's learning to read. That "
                      "frightens me more than the club.\""]),
    stage("told", "story:q_orkalar_told",
          "We told Captain Nials about Or'Kalar and his lessons. He crossed the hall off his map, then thought better of "
          "it and drew a question mark.",
          xp=40, items=[(3013, 1)],
          hints=["\"Nials is still drawing crosses on his ogre map. Somebody should give him something better to "
                 "draw.\""]),
])

talk("Captain Nials", "!stage:orkalar.word", "Tell me about the Boulderfists.", [
    ("Nials unrolls a map with a great many crosses on it. \"Every one of those is a patrol that came back short. All "
     "in ogre country. And here's the thing.\" He taps the road. \"The Syndicate walk this road past Boulderfist Hall "
     "every week. Untouched. Ogres don't leave anybody untouched.\"", "q_nials_ogres"),
    ("\"Somebody's made a deal with Or'Kalar - the big one. I'd like to know what it is before it gets any cleverer.\"",
     ""),
])
talk("Captain Nials", "stage:orkalar.hall,!stage:orkalar.told", "Or'Kalar's lessons are finished.", [
    ("Nials listens with his pen hovering over the map. At the part about the slate he puts it down. \"Learning to READ. "
     "Light help us.\" He crosses out the hall, looks at it, and draws a question mark instead. \"Just in case.\"",
     "q_orkalar_told,rep:stormwind+1"),
    ("He hands you a scroll from the camp's armoury. \"Hold Person. For the next ogre that wants to talk. Or the next "
     "one that doesn't.\"", ""),
])

# ================================================================== The Four Rings
quest("rings", 7, "side", "The Four Rings", [
    stage("word", "count:story:q_kryten_rings|resolved:83|resolved:84|resolved:85|resolved:86>=1", [
        ("", "Mages had bound elementals on the Arathi hills, long ago, in rings of carved stone, and gone away and left "
             "them there."),
        ("story:q_kryten_rings", "Apprentice Kryten felt them through his ward over the gate: four rings, earth and fire "
                                 "and water and air, all four failing at once."),
    ], hints=["\"Kryten's ward flickers worse when the wind's from the hills. He says it's the rings. Ask him what "
              "rings.\""]),
    stage("two", "count:resolved:83|resolved:84|resolved:85|resolved:86>=2", [
        ("", "We'd found two of the rings, and what was left in them."),
        ("story:one_flame", "In the ring of fire, one flame wanted to go out and one did not. We broke one link, and "
                            "one went out, and one burns on, thinking."),
        ("story:both_out", "In the ring of fire, we broke the circle. Both flames went out - one of them wasn't ready."),
        ("story:fires_loosed", "In the ring of fire, we fed the flames until the binding broke. Two free fires went east "
                               "towards the farms."),
        ("story:water_home", "In the ring of water, we opened the circle. The water ran downhill to the sea, singing."),
        ("story:water_rebound", "In the ring of water, we chalked the circle whole, and bound them for another hundred "
                                "years."),
    ], xp=50, hints=["\"There are rings of standing stones up on the hills, and things moving inside them. The shepherds "
                     "keep their flocks well away.\""]),
    stage("four", "count:resolved:83|resolved:84|resolved:85|resolved:86>=4",
          "All four rings are quiet - earth, fire, water and air. Whatever the old mages bound on these hills is unbound "
          "now, or ended.",
          xp=70, hints=["\"Kryten says there's still a ring humming somewhere. He can feel it in his teeth.\""]),
    stage("told", "story:q_rings_told",
          "We told Apprentice Kryten the rings were quiet. His ward over the gate hasn't flickered since.",
          xp=40, items=[(4425, 1)],
          hints=["\"Kryten's ward is still flickering. He keeps looking at the hills.\""]),
])

talk("Apprentice Kryten", "!stage:rings.word", "Why does your ward flicker?", [
    ("\"Because something out there keeps PULLING on it.\" Kryten points at the hills. \"Bindings. Old ones. Four of "
     "them - earth, fire, water, air. I can feel them through the ward like toothache. The old mages bound elementals "
     "up there, in rings of stones, and never came back to let them go.\"", "q_kryten_rings"),
    ("\"And the rings are failing. All four at once.\" He swallows. \"I'm an apprentice. I hold one ward over one gate "
     "with spit and hope. I'm not going up there.\"", ""),
])
talk("Apprentice Kryten", "stage:rings.four,!stage:rings.told", "The four rings are quiet.", [
    ("Kryten closes his eyes and holds up a hand, as if feeling for a draught. Then his whole face changes. \"...It's "
     "GONE. The pull. It's gone.\" The ward over the gate settles into a steady glow. \"It's holding. It's holding by "
     "itself!\"", "q_rings_told"),
    ("He presses a scroll on you from his master's case. \"Dispel Magic. My master would want - well. My master isn't "
     "here. I want you to have it.\"", ""),
])

# ================================================================== The Voice in the Hall
quest("voicehall", 7, "side", "The Voice in the Hall", [
    stage("word", "count:story:q_kinelory_hall|found:echo_horn|resolved:82>=1", [
        ("", "On the eastern hills, the Drywhisker kobolds had dug into an old dwarven hall, and something in it had "
             "spoken to them."),
        ("story:q_kinelory_hall", "Kinelory, the elf who studies the old stones, had heard it from the ridge: a slow "
                                  "booming, like a drum, from under the hill."),
    ], hints=["\"Kinelory asks everyone if they've heard the booming in the eastern hills. Nobody has. She has.\""]),
    stage("dig", "resolved:82", [
        ("", "At the Drywhisker dig, three kobolds huddled round one candle, terrified of a voice deep in the hall they'd "
             "broken into. It was the wind across an old air-shaft."),
        ("story:drywhisker_left", "The kobolds left for good. The old hall is quiet again."),
        ("!story:drywhisker_left", "They went back to work, after a fashion."),
        ("story:drywhisker_fought", "They came at us out of the dark, shrieking, as if we were the thing in the hall."),
    ], xp=60, hints=["\"Kobolds dug into the hill east of the farms. They've stopped digging. They've started "
                     "screaming.\""]),
    stage("told", "story:q_hall_told",
          "We told Kinelory the voice in the hill was the wind. She was a little disappointed, and then not at all, and "
          "went to see the hall for herself.",
          xp=30, items=[(2289, 1)],
          hints=["\"Kinelory's still listening to the eastern hills.\""]),
])

talk("Kinelory", "!stage:voicehall.word", "What are you listening to?", [
    ("Kinelory holds up a finger. Far off to the east, so faint you'd miss it, there's a slow boom - and again. \"That. "
     "It started when the kobolds dug into the hill. Something under there is speaking, very slowly.\"",
     "q_kinelory_hall"),
    ("\"The trolls built here, and the dwarves after them, and the old kings of Arathor after them. Whoever made a hall "
     "under that hill, they made it to last.\" She smiles. \"I'd like to know what it's saying.\"", ""),
])
talk("Kinelory", "stage:voicehall.dig,!stage:voicehall.told", "The voice in the hall is the wind.", [
    ("\"The WIND?\" Kinelory looks east for a long moment, a little crestfallen - and then her eyes light up. \"An "
     "air-shaft that still sings, after all these centuries. Built so well it still breathes.\" She's already packing "
     "her notebooks. \"I'm going to see it.\"", "q_hall_told"),
    ("She gives you a scroll before she goes. \"Shatter. For stone that doesn't want to move. I won't need it - I "
     "only ever look.\"", ""),
])

# ================================================================== Raptor Country
quest("raptors", 7, "side", "Raptor Country", [
    stage("word", "count:story:q_marcel_sheep|resolved:72|resolved:87>=1", [
        ("", "The Dabyries farm in raptor country, because a Dabyrie doesn't quit."),
        ("story:q_marcel_sheep", "Marcel Dabyrie, the sensible brother, counted the sheep every morning, and every "
                                 "morning there were fewer."),
    ], hints=["\"Marcel Dabyrie's set snares round the whole farm. Ask him what he's catching. Not raptors, I'll "
              "wager.\""]),
    stage("thrashers", "resolved:72",
          "The thrasher pack that hunted the plain below the farm hunts no more.",
          xp=40, hints=["\"Thrashers hunt the plain in threes. They're clever, and the sheep aren't.\""]),
    stage("ridge", "resolved:87",
          "On Fleshstalker Ridge, the old raptors who taught the young ones to hunt the farms met us instead.",
          xp=40, hints=["\"The old raptors den on the ridge. That's where the young ones learn it.\""]),
    stage("told", "story:q_sheep_told",
          "We told Marcel Dabyrie the raptors were thinned. He counted the sheep the next morning, and the morning after, "
          "and the count held.",
          xp=20, items=[(118, 2)],
          hints=["\"Marcel's still counting sheep at dawn. The count's still going down.\""]),
])

talk("Marcel Dabyrie", "!stage:raptors.word", "What are the snares for?", [
    ("\"Raptors. Not that they catch any.\" Marcel kicks one. \"Thirty sheep we had in spring. Twenty-two this "
     "morning. The thrashers take them off the plain, and the old ones on the ridge teach the young ones how.\"",
     "q_marcel_sheep"),
    ("\"I told Fardel. Don't farm in raptor country. He farms anyway. So I count sheep.\" He sighs. \"Twenty-two.\"",
     ""),
])
talk("Marcel Dabyrie", "stage:raptors.ridge,!stage:raptors.told", "The raptors have been thinned.", [
    ("Marcel looks at the plain, and the ridge, and then at the pen, and counts the sheep under his breath, though they "
     "were there this morning too. \"...Twenty-two,\" he says. \"Twenty-two, and staying twenty-two.\"",
     "q_sheep_told"),
    ("He presses two draughts on you. \"Fardel bought them for raptors. Sensible of him, for once.\"", ""),
])

# ================================================================== Test Flights
quest("flights", 7, "side", "Test Flights", [
    stage("word", "count:story:q_phizzle_buzzards|resolved:73>=1", [
        ("", "Professor Phizzlethorpe of the Blackwater Raiders was building a flying machine on the Arathi wind."),
        ("story:q_phizzle_buzzards", "Every test flight so far had ended the same way: in the mesa, with the buzzards. "
                                     "The buzzards, the professor maintained, had started it."),
    ], hints=["\"The goblin professor out on the plain swears the buzzards are sabotaging his machine. Ask him. Bring "
              "earplugs.\""]),
    stage("mesa", "resolved:73",
          "The mesa buzzards that went after anything in the air - test flights included - are gone.",
          xp=35, hints=["\"The buzzards on the mesa go for anything that flies. Including, apparently, goblins.\""]),
    stage("told", "story:q_flights_told",
          "We told Professor Phizzlethorpe the sky was clear. The next test flight went much further, and ended in a "
          "lake.",
          xp=25, items=[(3012, 1)],
          hints=["\"The professor hasn't flown since the last time. Somebody should tell him the mesa's clear.\""]),
])

talk("Professor Phizzlethorpe", "!stage:flights.word", "How are the test flights going?", [
    ("\"MAGNIFICENTLY, until the buzzards!\" The professor waves at a heap of scorched wreckage. \"Up she goes, beautiful, "
     "the wind takes her over the mesa - and then BUZZARDS. Dozens! They think it's a big bird. They attack it. It "
     "falls. Every time!\"", "q_phizzle_buzzards"),
    ("\"Science requires an empty sky. The mesa is not providing one.\"", ""),
])
talk("Professor Phizzlethorpe", "stage:flights.mesa,!stage:flights.told", "The mesa's clear of buzzards.", [
    ("\"CLEAR?\" The professor is already hauling the machine upright. \"Then science resumes! Stand back! Further! "
     "FURTHER!\" It flies. It flies a long way. It comes down in a lake, but the professor counts this as a triumph.",
     "q_flights_told"),
    ("A soggy scroll is pressed into your hands. \"Misty Step! For getting out of a machine in a hurry. I've three. "
     "I've needed all of them.\"", ""),
])

# ================================================================== Hunters Who Don't Come Back
quest("creepers", 7, "side", "Hunters Who Don't Come Back", [
    stage("word", "count:story:q_narj_hunters|resolved:71>=1", [
        ("", "Refuge Pointe eats what its hunters bring in from the plain."),
        ("story:q_narj_hunters", "Narj Deepslice, who butchers what they bring, said two hunters had gone out on the "
                                 "plain south of the Pointe this month and not come back - and their snares had been "
                                 "found wrapped in silk."),
    ], hints=["\"Narj at the butcher's block is short of meat and short of hunters. Ask why. It's not a nice why.\""]),
    stage("nest", "resolved:71",
          "On the plain, a brood mother of the plains creepers had made her nest where the hunters set their snares. "
          "What was in the silk, we buried.",
          xp=40, hints=["\"There's silk in the long grass south of the Pointe, strung between the rocks. Don't go "
                        "through it.\""]),
    stage("told", "story:q_hunters_told",
          "We told Narj Deepslice what had happened to the hunters. The meat came back the next week, and so did the "
          "hunters, warily.",
          xp=20, items=[(2287, 3)],
          hints=["\"Narj is still short of meat.\""]),
])

talk("Narj Deepslice", "!stage:creepers.word", "Meat's scarce?", [
    ("\"Meat's scarce because hunters are scarce.\" Narj wipes the cleaver. \"Two went out on the south plain this "
     "month. Neither came back. We found their snares, though. Wrapped up in silk, tight as a parcel.\"",
     "q_narj_hunters"),
    ("\"Spiders. Big ones. Nobody'll hunt the south plain now, so nobody eats.\"", ""),
])
talk("Narj Deepslice", "stage:creepers.nest,!stage:creepers.told", "The spiders' nest on the south plain is gone.", [
    ("Narj sets down the cleaver. \"And the two?\" You tell the truth. Narj nods slowly. \"Good men. I'll tell their "
     "families they've been buried proper. That's something.\"", "q_hunters_told"),
    ("A parcel of dried strider meat is pushed across the block at you. \"Last of it. There'll be more now. Take it.\"",
     ""),
])
