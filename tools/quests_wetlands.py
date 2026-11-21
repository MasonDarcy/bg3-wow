"""SPOILERS. The Wetlands' quests (the framework: tools/quests.py). XP here: 760 of the zone's 3800 - its encounters pay
the other 3040 (tools/wetlands.py).

  The Chieftain's Table (main)       the Dragonmaw in the hills: the shut road, the burned farms, the high camp
  The Intrepid (main)                a ship lost off the point with every hand, and the dead who stayed at their posts
  A Clear Night (side)               who put the Intrepid on the reef
  A Silver a Day (side)              three dockhands who took an alchemist's tonic
  One Bone Each (side)               the gnolls on the messengers' road
  Letters from Thelgen Rock (side)   the League's dig, and the raptors round it
  Fire-Oil (side)                    a Dark Iron cauldron in the hills, and who was buying
  Where the Fish Went (side)         the murlocs off the point

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
(The Dragonmaw and the fire-oil were threads in tools/story.py; their OUTCOMES, STARTS and RUMORS stay there.)
"""
from quests import quest, stage, talk

# ================================================================== The Chieftain's Table
quest("nekrosh", 5, "main", "The Chieftain's Table", [
    stage("word", "count:story:q_murphy_barn|story:q_stoutfist_dragonmaw|resolved:58|resolved:63|resolved:64>=1", [
        ("", "The Dragonmaw were back in the Wetlands' hills - the clan that once held Grim Batol - and Menethil Harbor "
             "was holding its breath."),
        ("story:q_murphy_barn", "Murphy West's farm had been the first: the pigs taken, the barn burned, and the house "
                                "left standing for no reason anyone could see."),
        ("story:q_stoutfist_dragonmaw", "Captain Stoutfist of the Watch had more orcs than soldiers, and said so."),
    ], hints=["\"Murphy West's sleeping in town since the orcs burned his barn. Ask him. He'll tell you. He tells "
              "everyone.\""]),
    stage("road", "resolved:58", [
        ("", "Where the tunnel road from Loch Modan comes out above the marsh, Ma'ruk Wyrmscale held a cart across it for "
             "his chieftain."),
        ("found:dragonmaw_orders", "We'd read his orders before we met him."),
        ("story:maruk_gone,!story:maruk_dead", "He left the road with his banner under his arm. The carts come through "
                                               "from Ironforge again."),
        ("story:maruk_dead", "Ma'ruk is dead on his own road."),
    ], xp=40, hints=["\"Nothing's come down the tunnel road from Ironforge in a month. The Dragonmaw have a cart across "
                     "its mouth.\""]),
    stage("raiders", "resolved:63",
          "On a shelf of the hills, the Angerfang raiders who burned the farms south of Menethil sat round their fire. "
          "They won't be coming down to the farms again.",
          xp=40, hints=["\"The orcs that hit the farms came off the Angerfang shelf, up above the road. You can see their "
                        "fire at night.\""]),
    stage("camp", "resolved:64", [
        ("", "In the high camp, Chieftain Nek'rosh planned his raids at a table made of a door, wearing a necklace of "
             "dwarven rank badges."),
        ("found:war_writ", "We'd already read his war-writ: Menethil was to starve by the new moon."),
        ("story:dragonmaw_split", "His centurion wanted his seat. We said so out loud, and left them to it. The Dragonmaw "
                                  "who came out of that tent left the hills without a banner."),
        ("story:dragonmaw_retreat", "We told him Menethil was marching. He believed it, and struck the camp."),
        ("story:nekrosh_dead", "Nek'rosh is dead at his own table."),
        ("story:q_oil_buyer,story:oil_spoiled", "His raiders were to burn the supply carts with Dark Iron fire-oil. There "
                                                "was none to be had."),
    ], xp=90, hints=["\"Smoke from the high camp every night. The Chieftain's up there, they say, with a table and a "
                     "map.\""]),
    stage("told", "story:q_dragonmaw_told", [
        ("", "We told Captain Stoutfist the Dragonmaw were gone from the hills. He slept a whole night through for the "
             "first time in a month."),
        ("story:q_murphy_home", "Murphy West went home to build a barn."),
        ("story:runthak_heard", "In Orgrimmar, an old overlord who fought beside the Dragonmaw in the Second War heard how "
                                "they ended. He didn't mourn them."),
    ], xp=40, items=[(858, 2)],
       hints=["\"Stoutfist won't believe the hills are quiet till someone who's been up there tells him so to his "
              "face.\""]),
])

talk("Murphy West", "!stage:nekrosh.word", "Who burned your barn?", [
    ("\"Dragonmaw.\" Murphy says it like a swear. \"Came down off the shelf a month back, in the dark. Took the pigs, "
     "every one. Burned the barn with the hay still in it.\" He stares at his hands. \"Left the house. Walked right past "
     "the house. Why would they leave the house?\"", "q_murphy_barn"),
    ("\"The Watch says they'll come back for it. The Watch says a lot of things.\"", ""),
])
talk("Captain Stoutfist", "!stage:nekrosh.camp", "How bad are the Dragonmaw?", [
    ("\"Bad.\" Stoutfist spreads a map on the barrel between you. \"A picket on the tunnel road, so nothing comes from "
     "Ironforge. Raiders on the Angerfang shelf, to burn the farms. And up here -\" a fist on the hills \"- the high "
     "camp, where their chieftain sits and thinks about my harbour.\"", "q_stoutfist_dragonmaw"),
    ("\"I've forty sentries, half of them with wet powder. I can hold the walls. I can't go up there.\" He rolls the "
     "map. \"Somebody ought to.\"", ""),
])
talk("Captain Stoutfist", "stage:nekrosh.camp,!stage:nekrosh.told", "The Dragonmaw high camp is broken.", [
    ("Stoutfist hears it all standing up, and doesn't interrupt once. When you're done he looks out of the window at the "
     "hills for a long time. \"Twenty years I've watched that ridge,\" he says. \"I'll have to find something else to "
     "look at.\"", "q_dragonmaw_told,rep:ironforge+1"),
    ("He fetches two draughts from the Watch's stores himself, which he never does. \"Don't argue. You'll need them "
     "more than the walls will.\"", ""),
])
talk("Murphy West", "stage:nekrosh.camp,!story:q_murphy_home", "The orcs are gone from the hills.", [
    ("Murphy looks at you as if you'd spoken in another language. Then he goes and gets his coat. \"I'll need timber,\" "
     "he says, to nobody. \"And pigs. Where does a man get pigs?\" He's halfway down the road before he remembers to "
     "say thank you, and shouts it back over his shoulder.", "q_murphy_home,lean+1"),
])

# ================================================================== The Intrepid
quest("intrepid", 5, "main", "The Intrepid", [
    stage("word", "count:story:q_sida_intrepid|story:q_barnaby_lights|resolved:59|resolved:60>=1", [
        ("", "Three years ago the Intrepid went down off the point with every hand. Menethil said it was the storm."),
        ("story:q_sida_intrepid", "Sida's husband was aboard. She keeps her fire lit for him, in case."),
        ("story:q_barnaby_lights", "Harlo Barnaby saw her go down from the deck of her sister ship, and swore he still "
                                   "saw her lights out there at night."),
    ], hints=["\"Old Barnaby swears he still sees the Intrepid's lights off the point. Buy him a drink and he'll tell "
              "you.\"",
              "\"Ask Sida why she keeps her fire lit. Or don't. It's a sad story.\""]),
    stage("crew", "resolved:59", [
        ("", "On the wreck, the drowned crew held a court-martial every night, and every night they hanged the boatswain, "
             "Wendel Hask, for putting her on the reef. It was a clear night, they said. There was no storm."),
        ("story:hask_cleared", "We showed them the lodestone wedged under the compass. Hask had steered true. The court "
                               "went with him, one by one."),
        ("story:crew_sang", "We hummed the shanty from the music-box, and the whole drowned crew sang it to the end. The "
                            "noose fell slack while nobody was looking."),
        ("story:court_adjourned", "A court-martial sits by the captain's warrant, and the captain wasn't there. They "
                                  "adjourned, and cut Hask down."),
        ("story:drowned_fought", "We put them back in the sea with steel."),
    ], xp=50, hints=["\"The fishermen say there's men on the wreck at low tide, standing about on the deck. I don't fish "
                     "that side any more.\""]),
    stage("captain", "resolved:60", [
        ("", "Up the shore, Captain Halyndor stood in the surf calling the roll of a crew that couldn't answer, with his "
             "first mate at his shoulder."),
        ("story:roll_answered", "We told him all hands were mustered. He rolled up his paper, and the tide took them "
                                "both."),
        ("story:captain_relieved", "We told him his watch was over. He let the roll fall, and the surf took it, and then "
                                   "them."),
        ("story:eight_bells", "We rang the Intrepid's own bell: eight bells, the end of the watch. He dismissed the "
                              "hands."),
        ("story:halyndor_fought", "He called us mutineers, and we had to fight him for the beach."),
    ], xp=50, hints=["\"Somebody calls out names on the beach at night, up the shore from the wreck. Same names, over "
                     "and over.\""]),
    stage("home", "story:q_intrepid_told", [
        ("", "We told Sida her husband's watch was over. She let the fire go out for the first time in three years, and "
             "slept."),
        ("story:samor_pays_sida", "A purse is left at her door every month now. She doesn't ask who from."),
    ], xp=40, items=[(13180, 2)],
       hints=["\"Sida's still keeping her fire lit. Somebody should tell her something. Anything.\""]),
])

talk("Sida", "!stage:intrepid.word", "Who is the fire for?", [
    ("Sida looks at the fire, not at you. \"Tom. My husband. Bosun's mate on the Intrepid.\" She puts another stick on "
     "it, carefully. \"She went down off the point three years ago, in the storm. They never found anyone. Not one.\"",
     "q_sida_intrepid"),
    ("\"So I keep it lit. In case he's cold, wherever he is.\" She smiles, a little. \"Silly. I know.\"", ""),
])
talk("Harlo Barnaby", "!stage:intrepid.crew", "What lights do you see?", [
    ("\"Her lights. The Intrepid's.\" Barnaby leans in. \"I was on the Brightwater, her sister ship, a mile behind. Saw "
     "her go onto the reef. Saw her lanterns go under.\" He taps the side of his nose. \"And I see them still, some "
     "nights, low on the water off the point. Moving about. Like a crew at work.\"", "q_barnaby_lights"),
    ("He drains his cup. \"Storm, they said. Funny thing. I don't remember a storm.\"", ""),
])
talk("Sida", "stage:intrepid.captain,!stage:intrepid.home", "The Intrepid's crew are at rest.", [
    ("You tell her about the wreck, and the court, and the captain on the beach. Sida listens with her hands folded in "
     "her lap and doesn't cry until the very end, and then not for long. \"Tom would have stood his watch,\" she says. "
     "\"He'd have stood it forever, the fool.\"", "q_intrepid_told,lean+1"),
    ("She gets up and takes two little flasks off the mantel. \"Holy water. The priest gave them to me for the sea, "
     "years ago. I never knew what to do with them.\" She presses them on you. \"You'll know.\" Behind her, she lets the "
     "fire burn down.", ""),
])

# ================================================================== A Clear Night
quest("wreck", 5, "side", "A Clear Night", [
    stage("word", "count:story:lodestone_seen|story:q_mundar_wreck>=1", [
        ("", "The Intrepid went onto the reef on a clear night with a good wind, because somebody had wedged a lodestone "
             "under her compass."),
        ("story:q_mundar_wreck", "Hargin Mundar of the Watch knew what that meant: wreckers. The ship goes onto the "
                                 "rocks, and somebody's waiting with a boat for the cargo."),
    ], hints=["\"Mundar says there's no such thing as a wreck on a clear night. Mundar says a lot of things about the "
              "docks.\""]),
    stage("fence", "story:q_samor_salvage",
          "Samor Festivus sold the Intrepid's cargo that spring, by the crate: Stormwind silver plate and Theramore "
          "wine. He'd bought it from Selk, who kept the harbour light before Adam Lind, and who sailed for Theramore "
          "that same spring with a purse that clinked.",
          xp=25, hints=["\"If something fell off a ship in Menethil, Samor Festivus sold it. Mundar's been trying to prove "
                        "it for years.\""]),
    stage("verdict", "story:q_wreck_verdict", [
        ("story:selk_reported", "Mundar wrote to the harbour watch at Theramore, with Selk's name and the date of the "
                                "wreck. Forty men is a long time to wait for a letter, but it's on its way."),
        ("story:samor_pays_sida", "Samor Festivus pays what he made on the Intrepid's cargo to the families of her crew, "
                                  "a purse a month, for as long as it takes. Mundar counts it."),
        ("story:samor_taken", "Samor Festivus went to the cells for fencing the cargo of forty drowned men. He isn't the "
                              "one who drowned them, and Mundar knows it."),
    ], xp=25, hints=["\"Mundar's been looking at Samor Festivus all week like a cat at a fishmonger's.\""]),
])

talk("Hargin Mundar", "stage:intrepid.crew,!stage:wreck.word", "The Intrepid went down on a clear night.", [
    ("Mundar stops scowling at the fog and scowls at you instead. \"Clear? It was the storm. Everyone says it was the "
     "storm.\" He thinks about it. \"...Everyone who wasn't out there.\"", ""),
    ("\"A clear night, a good wind, and a ship on the reef. That's not the sea. That's wreckers.\" He spits into the "
     "harbour. \"Put her on the rocks, row out for the cargo before dawn. And if forty men drown, well, they don't "
     "talk. Somebody in this town got rich that spring. Find out who sold the cargo.\"", "q_mundar_wreck"),
])
talk("Samor Festivus", "stage:wreck.word,!stage:wreck.fence", "Where did the Intrepid's cargo go?", [
    ("Samor's smile stays exactly where it is. The rest of his face leaves. \"I don't know what -\" You tell him about "
     "the lodestone, and the court on the wreck, and the forty. He sits down on a crate.", ""),
    ("\"I didn't know,\" he says. \"I swear it. Selk brought it to me - the old lamp-keeper, before Lind. Silver plate "
     "and wine, crates of it, and I didn't ask where from. I never ask.\" He swallows. \"He sailed for Theramore that "
     "spring. Paid his passage in coin. Selk never had coin in his life.\"", "q_samor_salvage"),
])
talk("Hargin Mundar", "stage:wreck.fence,!stage:wreck.verdict", "Samor Festivus fenced the Intrepid's cargo.", [
    ("\"I KNEW it.\" Mundar looks almost happy, and then he looks out at the point, and stops. \"Selk. The lamp-keeper. "
     "Gone three years.\" He turns back to you. \"Samor I can reach. Selk I can't, not from here. What's it to be?\"", ""),
], [
    ("Write to Theramore. Selk answers for forty men.", "",
     "\"Aye.\" Mundar writes it there and then, on the dock, with the paper on his knee: Selk's name, the ship, the date, "
     "the lodestone. He seals it with the Watch's seal and hands it to Captain Tidewater himself. \"First ship out,\" he "
     "says. \"I don't care what the weather's doing.\"", "q_wreck_verdict,selk_reported,rep:stormwind+1"),
    ("Samor pays it back - every copper he made, to the crew's families.", "story:q_samor_salvage",
     "Mundar considers it. \"Every month,\" he says slowly. \"To the widows. And I count it.\" He goes to tell Samor. "
     "You hear Samor's protests from the other end of the dock, and then you don't.", "q_wreck_verdict,samor_pays_sida,lean+1"),
    ("Lock Samor up. Somebody has to answer for it.", "",
     "\"Somebody.\" Mundar fetches the irons without enthusiasm. Samor goes to the cells without a word; he doesn't "
     "seem surprised. \"It's not the one who did it,\" Mundar says afterwards. \"But it's the one I've got.\"",
     "q_wreck_verdict,samor_taken"),
])

# ================================================================== A Silver a Day
quest("dannel", 5, "side", "A Silver a Day", [
    stage("word", "count:story:q_junder_hands|found:alchemist_journal|resolved:53>=1", [
        ("", "Three of Menethil's dockhands had taken a gentleman's silver - a silver a day, to drink his tonic and sit - "
             "and gone off into the marsh with him."),
        ("story:q_junder_hands", "Junder Brokk had worked beside them for years: Halvard, Mags and Dannel. He'd told "
                                 "them it was too good to be true. They'd laughed at him."),
    ], hints=["\"Junder Brokk's three hands short on the docks. They took some gentleman's silver and went off into the "
              "swamp with him.\""]),
    stage("pools", "resolved:53", [
        ("", "In the slime pools, in the ruin of an alchemist's hut, we found them. The tonic had made them into something "
             "else, and only Dannel could still talk."),
        ("story:dannel_cured", "We read out the antidote from the alchemist's own journal. The pools took it, and they "
                               "went back to being water."),
        ("story:dannel_unbound", "We found the working in them and pulled it apart. Dannel said thanks."),
        ("story:dannel_left", "We kept him talking about Menethil while we backed away, and left them to the pools."),
        ("story:ledger_taken", "We left them their peace, and took the alchemist's ledger: names, doses, and 'Must "
                               "preserve D at all costs.'"),
        ("story:pools_fought", "There was nothing left to save. We made it quick."),
    ], xp=45, hints=["\"The slime pools off the road have been bubbling. Somebody had a hut out there. Somebody with a lot "
                     "of glass.\""]),
    stage("told", "story:q_dannel_told", [
        ("", "We told Junder Brokk what had become of his friends."),
        ("story:hrothgar_wanted", "Captain Stoutfist had the alchemist's ledger copied and nailed up on every harbour "
                                  "board from here to Theramore. Hrothgar's name is on all of them."),
    ], xp=30, items=[(858, 1)],
       hints=["\"Junder still sets out three extra cups at the dock-end of an evening.\""]),
])

talk("Junder Brokk", "!stage:dannel.word", "You look short of hands.", [
    ("\"Three short.\" Junder sets his bucket down. \"Halvard, Mags and Dannel. A gentleman came round the docks in a "
     "good coat - Hrothgar, he called himself - offering a silver a day to drink his tonic and sit about. Make you "
     "strong, he said. Never sick again.\"", "q_junder_hands"),
    ("\"A silver a day, for sitting.\" He picks the bucket up again. \"I told them nothing pays like that. They laughed "
     "and went off east with him, into the marsh. That was the spring.\"", ""),
])
talk("Junder Brokk", "stage:dannel.pools,!stage:dannel.told", "I found Halvard, Mags and Dannel.", [
    ("You tell him as gently as there is any way to tell it. Junder doesn't say anything for a long time. Then: \"Dannel "
     "kept talking. Course he did. Never shut up in his life.\" His voice goes, and comes back. \"Good. That's good.\"",
     "q_dannel_told"),
    ("He takes a little flask out of his coat and presses it on you. \"Bought it for them. Never got the chance. Take "
     "it.\"", ""),
])
talk("Captain Stoutfist", "stage:dannel.pools,count:story:ledger_taken|found:alchemist_journal>=1,!story:hrothgar_wanted",
     "An alchemist named Hrothgar did this to three of your dockhands.", [
    ("Stoutfist reads the pages you brought - the doses, the days, 'Must preserve D at all costs' - and his face goes "
     "from red to white. \"A silver a day,\" he says. \"On MY docks.\"", ""),
    ("\"Copies. On every harbour board from here to Theramore, and one to Stormwind for the Watch there.\" He's already "
     "shouting for a clerk. \"He'll never buy so much as a pie in a port again without someone reading his name.\"",
     "hrothgar_wanted,rep:stormwind+1"),
])

# ================================================================== One Bone Each
quest("bones", 5, "side", "One Bone Each", [
    stage("word", "count:story:q_einar_road|resolved:56|resolved:61>=1", [
        ("", "Mosshide gnolls had the messengers' road through the middle of the marsh."),
        ("story:q_einar_road", "Einar Stonegrip ran messages along it, until an old gnoll called Gnawbone started asking "
                               "everyone who passed for a bone. Einar took the long way now, through the Dragonmaw's "
                               "hills, and thought that was the safer road."),
    ], hints=["\"Einar Stonegrip runs the hill road past the orcs now. Ask him why. Go on, ask him.\""]),
    stage("camp", "resolved:56", [
        ("", "In the reeds by the road, three Mosshide gnolls were dividing a boar, and the big one was cheating."),
        ("story:mosshide_scattered", "They scattered into the reeds and left us the camp."),
        ("story:mosshide_fought", "Supper ended with steel."),
    ], xp=25, hints=["\"Gnolls camp in the reeds off the marsh road. Noisy at supper, and supper's whenever they catch "
                     "something.\""]),
    stage("gnawbone", "resolved:61", [
        ("", "By the road, Gnawbone sat on a heap of bones as high as a dwarf and took one from everyone who passed."),
        ("story:gnawbone_cursed", "We told him the bone he sat on was cracked - bad luck. The whole pack ran, and left "
                                  "the heap behind."),
        ("story:gnawbone_wrestled", "We out-wrestled his brute for the road. He laughed till he wheezed."),
        ("story:gnawbone_fooled", "We paid him a bone off the back of his own heap."),
        ("story:gnawbone_great_bone", "We gave him the great thighbone we'd dug up. He'd waited his whole life for that "
                                      "bone."),
        ("story:gnawbone_fought", "We took the road from him by force."),
    ], xp=35, hints=["\"There's a gnoll by the marsh road wants a bone off everyone. EVERYONE. Ask Einar.\""]),
    stage("told", "story:q_einar_told",
          "Einar Stonegrip runs the marsh road again. He gets to Menethil an hour sooner, and sweats a good deal less.",
          xp=20, items=[(3012, 1)],
          hints=["\"Einar's still taking the hill road. Nobody's told him it's safe to go the short way.\""]),
])

talk("Einar Stonegrip", "!stage:bones.word", "Why run the hill road, past the orcs?", [
    ("\"Because the marsh road's got Gnawbone on it.\" Einar shudders. \"Old gnoll. Sits on a heap of bones by the "
     "track and wants one from everyone who passes. One BONE. I gave him a ham bone the first time. Then a soup bone. "
     "Last week he looked at me and said, 'Your bones. Pick.'\"", "q_einar_road"),
    ("\"So now I go past the Dragonmaw instead. Orcs just want to kill you. That I understand.\"", ""),
])
talk("Einar Stonegrip", "stage:bones.gnawbone,!stage:bones.told", "The marsh road's clear.", [
    ("Einar looks at you, then at the marsh road, then down at himself, as if counting. \"All of them? I can keep all of "
     "them?\" He laughs, a little wildly. \"I'm taking the short way. I'm taking it twice.\"", "q_einar_told"),
    ("He pushes a scroll into your hand from his satchel. \"A wizard paid me in these once. Gets you out of a tight spot "
     "in a hurry. I'd rather you had it. I won't need it now.\"", ""),
])

# ================================================================== Letters from Thelgen Rock
quest("thelgen", 5, "side", "Letters from Thelgen Rock", [
    stage("word", "count:story:q_tarrel_letters|resolved:54|resolved:55>=1", [
        ("", "The Explorers' League were digging out old dwarven halls at Thelgen Rock, with raptors in the long grass "
             "all round them."),
        ("story:q_tarrel_letters", "Tarrel Rockweaver hadn't had a letter from his sister Merrin at the dig in three "
                                   "weeks. She always wrote."),
    ], hints=["\"Tarrel Rockweaver meets every runner in from the hills. Waiting on a letter from the dig. It never "
              "comes.\""]),
    stage("pack", "resolved:54",
          "Mottled raptors hunted the grass between the dig and the road. They'd learned that travellers carry food, "
          "and then that travellers are food. That pack has hunted its last.",
          xp=20, hints=["\"The League's runners won't cross the long grass any more. Raptors. They hunt in threes.\""]),
    stage("sarltooth", "resolved:55",
          "On the high ground above the dig, Sarltooth - the oldest raptor anyone at Thelgen Rock had seen - and his mate "
          "had been taking the League's runners on the way down. Nothing got a letter past them. Nothing has to now.",
          xp=35, hints=["\"The runners talk about an old raptor up by the rock. Scarred, big as a horse, and cleverer "
                        "than the dig's guards.\""]),
    stage("merrin", "story:q_merrin_letters",
          "Merrin Rockweaver was fine - she always was - with three weeks of letters to her brother in a bundle that "
          "nobody could carry down.",
          xp=10, hints=["\"Nobody's come down from Thelgen Rock in weeks. They'll have a mailbag up there the size of a "
                        "pony.\""]),
    stage("home", "story:q_tarrel_home",
          "We brought Tarrel his sister's letters. He read every one of them standing on the dock, in the rain.",
          xp=15, items=[(118, 2)],
          hints=["\"Tarrel's still waiting on that letter.\""]),
])

talk("Tarrel Rockweaver", "!stage:thelgen.word", "No letter today?", [
    ("\"No letter any day.\" Tarrel turns his empty hands over. \"Three weeks. Merrin writes every week, rain or Dragonmaw "
     "- about rocks, mostly, pages of rocks. And now nothing. The runners say the grass round the dig is thick with "
     "raptors.\"", "q_tarrel_letters"),
    ("\"She'll be fine. She's always fine.\" He doesn't sound as if he believes it. \"It's me that isn't.\"", ""),
])
talk("Merrin Rockweaver", "stage:thelgen.sarltooth,!stage:thelgen.merrin", "Your brother's worried sick about you.", [
    ("\"Tarrel? He's ALWAYS worried sick.\" Merrin puts down her brush, though, and looks down the hill toward the "
     "harbour. \"...Three weeks. The runners stopped coming. I didn't think.\" She digs in a satchel and comes up with a "
     "bundle of letters tied with string, thick as a brick.", "q_merrin_letters"),
    ("\"Rocks, mostly,\" she admits. \"Take them down to him? And tell him I'm fine. He won't believe it from the "
     "letters.\"", ""),
])
talk("Tarrel Rockweaver", "stage:thelgen.merrin,!stage:thelgen.home", "Letters from Merrin.", [
    ("Tarrel takes the bundle in both hands as though it might break. He opens the first one right there on the dock, in "
     "the rain, and reads it with his lips moving. \"Rocks,\" he says, and laughs, and wipes his eyes. \"Pages of "
     "rocks.\"", "q_tarrel_home"),
    ("He presses two draughts on you from his pack. \"I bought them for the walk up there. I was going to go myself. "
     "Tomorrow. I was going to go tomorrow, I swear.\"", ""),
])

# ================================================================== Fire-Oil
quest("fireoil", 5, "side", "Fire-Oil", [
    stage("word", "count:story:q_comar_smell|found:forge_seal|resolved:67>=1", [
        ("", "There was a smell on the hills over Dun Modr: rotten eggs and hot tar."),
        ("story:q_comar_smell", "Comar Villard, Stormwind's scout on the south road, knew it from the war: Dark Iron "
                                "blasting-oil, brewed in the open, and a great deal of it."),
    ], hints=["\"Comar Villard hides in the reeds by Dun Modr, watching the Dark Irons. Everyone knows where he is. Don't "
              "tell him.\""]),
    stage("buyer", "count:story:q_oil_buyer|resolved:67>=1", [
        ("story:q_oil_buyer", "The Dark Iron trader in the marsh knew who was buying it, and was offended nobody had "
                              "asked: the Dragonmaw, a cart a week, up the hill road. Fire-oil, to burn Menethil's supply "
                              "carts at the ford."),
        ("!story:q_oil_buyer", "Whoever was buying, they wanted a great deal of it."),
    ], xp=15, hints=["\"A Dark Iron who sells things will know who else is buying. If anyone thought to ask him.\""]),
    stage("hill", "resolved:67", [
        ("", "On a hilltop, Balgaras the Foul stirred a cauldron the size of a bathtub, adding saltpetre by the ladle to "
             "make it stronger."),
        ("story:oil_spoiled", "There will be no oil from that cauldron."),
        ("story:oil_to_forge", "They carried it back to their forge, to brew it properly. We let them."),
    ], xp=35, hints=["\"When the wind's wrong you can smell the Dark Irons' cauldron from the bridge. It's on a hill to "
                     "the south. Follow your nose, then stop following it.\""]),
    stage("told", "story:q_comar_told", [
        ("", "We told Comar Villard about the cauldron. He wrote it all down for Stormwind, in very small writing."),
        ("story:q_oil_buyer", "He wrote down who was buying, twice, and underlined it."),
    ], xp=15, items=[(16005, 2)],
       hints=["\"Comar's still in the reeds, sniffing the wind. Somebody should tell him he can stop.\""]),
])

talk("Comar Villard", "!stage:fireoil.word", "What's that smell on the wind?", [
    ("Comar sniffs, and his face sours. \"Blasting-oil. Dark Iron. I smelled it at Grim Batol, in the war, the day they "
     "brought the gate down.\" He points south, over the bridge. \"Somebody's brewing it in the open, up in the hills. "
     "A lot of it. More than they'd need for digging.\"", "q_comar_smell"),
    ("\"Stormwind wants to know who for. So do I.\"", ""),
])
talk("Dark Iron Entrepreneur", "stage:fireoil.word,!stage:fireoil.buyer", "Who's buying Dark Iron fire-oil?", [
    ("The Dark Iron looks wounded. \"Not ME. I sell silk. Fire-oil's for amateurs.\" He lowers his voice. \"The "
     "Dragonmaw. A cart a week, up the hill road, paid in dwarven rank badges - they've a lot of those. My cousin "
     "Balgaras brews it.\"", "q_oil_buyer"),
    ("\"They mean to burn Menethil's supply carts at the ford, I hear. Bad for business. Everyone's business.\" He "
     "spreads his hands. \"I'm a dwarf of commerce. A harbour that starves doesn't buy silk.\"", ""),
])
talk("Comar Villard", "stage:fireoil.hill,!stage:fireoil.told", "The cauldron on the hill is finished.", [
    ("Comar writes it down as you talk, in a tiny cramped hand, filling a page and turning it over. \"Good,\" he keeps "
     "saying. \"Good. Good.\" When you're done he reads it all back to himself and nods.", "q_comar_told,rep:stormwind+1"),
    ("He hands you two flasks from his kit, wrapped in oilcloth. \"Alchemist's fire. Ours, not theirs - it only burns "
     "what you throw it at. Mostly.\"", ""),
])

# ================================================================== Where the Fish Went
quest("fish", 5, "side", "Where the Fish Went", [
    stage("word", "count:story:q_halloran_fish|resolved:50|resolved:51>=1", [
        ("", "The fish had gone from off Menethil's point, and Menethil lives on fish."),
        ("story:q_halloran_fish", "James Halloran had three children, a wife who kept the house standing, and empty "
                                  "nets."),
    ], hints=["\"Ask James Halloran how the fishing is. Actually, don't. He's had a hard month.\""]),
    stage("shallows", "resolved:50",
          "Bluegill murlocs had the shallows up the shore, spearing everything that swam. Not any more.",
          xp=15, hints=["\"The murlocs have come down the coast into the shallows. They take the fish right out of the "
                        "nets.\""]),
    stage("gobbler", "resolved:51", [
        ("", "Further along, two murlocs were feeding a third the size of a rain barrel - fish, crabs, boots, anything. "
             "That was where the fish had gone."),
        ("story:gobbler_fed", "We fed it until it couldn't move. It may never move again."),
        ("story:gobbler_gone", "It went off down the channel, and took its appetite with it."),
        ("story:gobbler_fought", "It ate its last."),
    ], xp=30, hints=["\"Something up the coast eats fish faster than the murlocs can catch them, and they catch them "
                     "fast.\""]),
    stage("told", "story:q_fish_told",
          "We told James Halloran where the fish had gone. Andrea wanted every detail. Jesse wanted to know if the big "
          "one was still hungry.",
          xp=15, items=[(2287, 3)],
          hints=["\"The fish are coming back to the point, slowly. James Halloran doesn't know why yet.\""]),
])

talk("James Halloran", "!stage:fish.word", "How's the fishing?", [
    ("\"What fishing?\" James holds up an empty net. \"There's nothing off the point. Nothing. Thirty years my father "
     "fished it and never came home empty, and I've come home empty a month.\" He drops the net. \"Regina's making soup "
     "out of the soup.\"", "q_halloran_fish"),
    ("\"The old men say the murlocs have come down the coast. Murlocs eat fish. But not ALL the fish.\"", ""),
])
talk("James Halloran", "stage:fish.gobbler,!stage:fish.told", "I know where the fish went.", [
    ("James listens with his mouth slowly opening. \"A murloc. The size of a BARREL.\" Behind him, Andrea has crept up "
     "to listen and Jesse is pretending he hasn't. \"Eating everything. And the little ones feeding it.\"",
     "q_fish_told"),
    ("He laughs, the first time you've heard him. \"Regina! The fish are coming back!\" He presses a parcel of smoked "
     "fish on you, the last of the winter's. \"Go on. I'll have more by the week's end.\"", ""),
])
