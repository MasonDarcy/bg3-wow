"""SPOILERS. The Badlands' quests (the framework: tools/quests.py). XP here: 760 of the zone's 3800 - its encounters pay
the other 3040 (tools/badlands.py). No town: the quest-givers are the camps' people (tools/villagers_badlands.py).

  The Scratching in the Stone (main)  Hammertoe's lost dig, the walking stones, and what the shaft woke
  The Forgotten Garrison (main)       a burned Mountaineer outpost, conscripted boys, and Angor Fortress
  The Runaway (side)                  Lotwil's siege golem
  The Seventh Egg (side)              a black drake's clutch, and an inventor who wants one for a boiler
  Dry Springs (side)                  the drought since the quake, and the ogres it drove out of the hills
  Out of Uldaman (side)               the troggs coming up thin and thirsty
  The Scarred Lion (side)             an exile and the old lion of the ridges
  The Buzzard Queen (side)            whatever glints, the buzzards take - the League's finds too

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
(The dig and the giant were the Deep Doors thread in tools/story.py, the golem the Exiles', Angor the Dark Iron
Advance's, the drake the Lady's; their OUTCOMES, STARTS and RUMORS stay there.)
"""
from quests import quest, stage, talk

# ================================================================== The Scratching in the Stone
quest("scratching", 6, "main", "The Scratching in the Stone", [
    stage("word", "count:story:q_hammertoe_dig|resolved:114|resolved:117|resolved:124>=1", [
        ("", "In the Badlands the ground had been restless since the quake, and the Explorers' League had lost a dig."),
        ("story:q_hammertoe_dig", "Hammertoe Grez had found a titan lintel at the bottom of his shaft, and then a Dark "
                                  "Iron scholar had come with diggers and taken the whole dig off him. Hammertoe watched "
                                  "from the ridge, and listened to the rock."),
    ], hints=["\"Hammertoe Grez sits on the ridge above his old dig, writing down noises. Ask him what he's heard. He'll "
              "tell you. He'll tell you for an hour.\"",
              (3, "\"Hammertoe Grez lost his dig in the Badlands to the Dark Irons, they say. Took it hard. Took it very "
                   "quietly, which is worse.\"")]),
    stage("stones", "resolved:117",
          "On the plain, rocks had got up and started walking. Whatever was stirring under the Badlands, the stone "
          "itself had felt it first.",
          xp=30, hints=["\"There's boulders on the plain that weren't there last week. And weren't there yesterday, "
                        "either, in a different place.\""]),
    stage("dig", "resolved:114", [
        ("", "At Hammertoe's Dig, Magregan Deepshadow of the Shadowforge was cutting deeper, after a titan door he "
             "thought he understood."),
        ("found:hammertoe_map", "We'd found Hammertoe's own map, with the real vault marked on it, miles away."),
        ("story:dig_warded", "We showed him the keepers' mark on his own lintel. He stopped digging."),
        ("story:magregan_sent", "We gave him Hammertoe's map. He went off after the real vault, under the Uldaman road."),
        ("story:dig_abandoned", "He believed Hammertoe was coming back with forty rifles, and left."),
        ("story:magregan_dead", "It came to a fight at the dig. Magregan Deepshadow is dead."),
    ], xp=65, hints=["\"Somebody's been digging at Hammertoe's shaft day and night. You can hear the picks from the "
                     "ridge, and something under the picks.\""]),
    stage("giant", "resolved:124", [
        ("", "Further on, a ridge of red rock opened its eyes: a giant, asleep since the land was green, woken by shafts "
             "dug into its back."),
        ("story:anathemus_sleeps", "It went back to sleep."),
        ("story:dig_ended,story:anathemus_sleeps", "The scratching in its back had stopped. It thanked us, nearly."),
        ("story:anathemus_dead", "We fought a mountain, and won."),
    ], xp=65, hints=["\"That long red ridge east of the dig - has it always had a face? I swear it never had a face.\""]),
    stage("told", "story:q_hammertoe_told", [
        ("", "We told Hammertoe Grez what had been under his dig. He wrote it all down, closed his book, and said he'd "
             "find somewhere flatter to dig."),
        ("story:dig_ended,story:anathemus_sleeps", "The ground in the Badlands has stopped shaking. You'd almost think it "
                                                   "was asleep."),
    ], xp=40, items=[(4421, 1)],
       hints=["\"Hammertoe's still on the ridge, still listening. Somebody ought to tell him what he's listening to.\""]),
])

talk("Hammertoe Grez", "!stage:scratching.word", "What do you hear in the rock?", [
    ("Hammertoe holds up a hand for quiet, and for a while there's only the wind. \"There. Did you hear it?\" You "
     "didn't. \"Picks. Day and night, in my shaft. A Dark Iron called Magregan took my dig - walked in with a book and "
     "two diggers and told my lads to go home.\"", "q_hammertoe_dig"),
    ("\"And under the picks...\" He shakes his head. \"I found a lintel down there, old as the world, with marks on it "
     "I couldn't read. Since then the ground hasn't stopped shifting. Stones walking about on the plain. I think we woke "
     "something. I think HE'S still waking it.\"", ""),
])
talk("Hammertoe Grez", "stage:scratching.giant,!stage:scratching.told", "There was a giant under your dig.", [
    ("You tell him. Hammertoe listens without writing anything down at first, which is how you know it matters, and "
     "then he writes down all of it, twice. \"A giant. Asleep since the land was green. And I put a shaft in its "
     "back.\" He closes the book. \"I'll find somewhere flatter to dig.\"", "q_hammertoe_told,rep:explorers+1"),
    ("He takes a scroll out of the dig's strongbox, wrapped in oilcloth. \"League issue. For bringing back the ones "
     "who shouldn't have died yet. Take it - I'm done going places where I'd need it.\"", ""),
])

# ================================================================== The Forgotten Garrison
quest("garrison", 6, "main", "The Forgotten Garrison", [
    stage("word", "count:story:q_pebblebitty_outpost|resolved:115|resolved:122>=1", [
        ("", "The Dark Irons were thick in the Badlands, and getting bolder."),
        ("story:q_pebblebitty_outpost", "Mountaineer Pebblebitty, on the lookout at the top of the pass, had watched "
                                        "smoke go up from the Mountaineers' outpost on the plain a week before. Nobody "
                                        "had come out of it."),
    ], hints=["\"Pebblebitty at the lookout saw the outpost burn. Hasn't stopped looking at the spot since.\"",
              (3, "\"We lost an outpost in the Badlands last week. Dark Irons. Pebblebitty saw the smoke from the "
                   "pass.\"")]),
    stage("tunnelers", "resolved:115", [
        ("", "In a cut through the hills, a Shadowforge darkweaver was driving two Dark Iron boys - fourteen winters and "
             "thirteen - to do his killing. They'd burned the outpost on his orders, people in it."),
        ("story:boys_pardoned", "We told the boy it was the darkweaver's crime, not his. They dropped their picks and ran "
                                "for Bronzebeard country, and we settled with the darkweaver."),
        ("story:boys_fled", "The boys ran, and the darkweaver stayed to answer for it."),
        ("story:boys_taken_back", "We told the darkweaver his orders had changed. He herded the boys back to the city."),
        ("story:boys_held", "We told the boy he'd answer for it. He chose to answer with his pick."),
        ("story:tunnelers_fought,!story:boys_pardoned,!story:boys_fled,!story:boys_held", "It ended with steel."),
    ], xp=45, hints=["\"Dark Irons in the cut past the dig, the Mountaineers say. Tunnelers. Young ones, someone said, "
                     "which can't be right.\""]),
    stage("angor", "resolved:122", [
        ("", "Angor Fortress squatted over its canyon, held by a Shadowforge commander and a thin garrison that nobody "
             "had relieved in more than a year."),
        ("story:dam_saved", "They'd been waiting for the Loch Modan charges, to march the day the dam went. The dam never "
                            "went."),
        ("found:sealed_orders", "We carried their recall orders in, eleven months late."),
        ("story:angor_to_gorge", "The garrison marched for the Searing Gorge."),
        ("story:angor_fallen", "Angor fell to us."),
    ], xp=65, hints=["\"There's a Dark Iron fortress on the canyon, south and east. Flag still flying. Nobody goes in or "
                     "out. Nobody's gone in or out in a year.\""]),
    stage("told", "story:q_garrison_told", [
        ("", "We told Mountaineer Pebblebitty that Angor was empty and the outpost answered for."),
        ("count:story:boys_pardoned|story:boys_fled>=1", "Pebblebitty had seen two Dark Iron boys come up the pass, "
                                                         "without picks, and sent them on to Thelsamar with a loaf and "
                                                         "a blanket. It's in nobody's report."),
    ], xp=30, items=[(118, 2)],
       hints=["\"Pebblebitty's still watching the plain, waiting for the next lot of smoke.\""]),
])

talk("Mountaineer Pebblebitty", "!stage:garrison.word", "What are you watching?", [
    ("\"That.\" A finger points down at the plain, at a black smudge where a building used to be. \"Our outpost. Four "
     "Mountaineers and a family who sold them bread. A week ago it went up in the night, and nobody came out.\"",
     "q_pebblebitty_outpost"),
    ("\"Dark Irons. Has to be. They're everywhere down there - in the cuts, in the old fortress on the canyon.\" The "
     "spyglass comes back up. \"I can see it all from here. I just can't do anything about any of it.\"", ""),
])
talk("Mountaineer Pebblebitty",
     "stage:garrison.angor,!stage:garrison.told,count:story:boys_pardoned|story:boys_fled>=1",
     "Angor is empty, and the outpost's answered for.", [
    ("Pebblebitty hears it all with the spyglass lowered. At the part about the boys there's a long pause. \"...Two lads "
     "came up the pass three days back. No picks. Terrified. I gave them a loaf and a blanket and pointed them at "
     "Thelsamar.\" A shrug. \"It's not in my report.\"", "q_garrison_told,rep:ironforge+1"),
    ("Two draughts come out of the post's stores. \"For the road. And thanks. For the four of ours, and the family.\"",
     ""),
])
talk("Mountaineer Pebblebitty",
     "stage:garrison.angor,!stage:garrison.told,!story:boys_pardoned,!story:boys_fled",
     "Angor is empty, and the outpost's answered for.", [
    ("Pebblebitty hears it all with the spyglass lowered, and then looks out at the black smudge on the plain for a "
     "long time. \"Answered for,\" comes the echo at last. \"Aye. I suppose that's what it is.\"",
     "q_garrison_told,rep:ironforge+1"),
    ("Two draughts come out of the post's stores. \"For the road. And thanks. For the four of ours, and the family.\"",
     ""),
])

# ================================================================== The Runaway
quest("runaway", 6, "side", "The Runaway", [
    stage("word", "count:story:q_lucien_golem|found:control_rod|resolved:120>=1", [
        ("", "Lotwil Veriatus, inventor, had built a siege golem in the Badlands, where there was nothing to knock over."),
        ("story:q_lucien_golem", "It had walked off. Lucien Tosselwrench, who reads the instructions, said it was stuck "
                                 "on its last order: GUARD. Guarding what, nobody knew."),
    ], hints=["\"Lotwil's lost his golem. Lucien's the one to ask - Lotwil will just tell you how brilliant it was.\""]),
    stage("golem", "resolved:120", [
        ("", "We found it standing in an empty patch of dust, guarding nothing, steam leaking from every seam."),
        ("found:control_rod", "We'd found its spare control rod, dropped on its long walk."),
        ("story:golem_home", "It went home to Lotwil's camp, in a perfectly straight line."),
        ("story:golem_scrapped", "We took it apart the hard way."),
    ], xp=40, hints=["\"Something big and steaming is standing in the dust west of Lotwil's camp, shouting HALT at "
                     "cactuses.\""]),
    stage("told", "story:q_golem_told", [
        ("", "We told Lotwil where his golem had got to."),
        ("story:golem_home", "He was already halfway through a list of improvements."),
        ("story:golem_scrapped", "He took it bravely, for an inventor, and asked for the pieces."),
        ("story:refugees_hired", "With Gnomeregan's refugees from Tinker Town working his camp, there'll be a Mark Two by "
                                 "spring."),
    ], xp=20, items=[(32413, 2)],
       hints=["\"Lotwil keeps looking west and sighing. Somebody should tell him what became of his golem.\""]),
])

talk("Lucien Tosselwrench", "!stage:runaway.word", "Where's the golem?", [
    ("Lucien pinches the bridge of his nose. \"Lotwil gave it an order: GUARD. And then he went for his tea without "
     "giving it the next one. It's been guarding ever since. It walked off guarding. It's probably guarding a rock.\"",
     "q_lucien_golem"),
    ("\"The stand-down's on the brass plate on its chest, if you can get close enough to read it. Don't get closer than "
     "that.\"", ""),
])
talk("Lotwil Veriatus", "stage:runaway.golem,!stage:runaway.told", "I found your golem.", [
    ("\"You found - Lucien! LUCIEN! They found it!\" Lotwil listens to the whole story bouncing on his toes, and at the "
     "end of it he's already sketching. \"A governor lever WITHIN REACH. Of course. Of course it was. Mark Two will "
     "have it on the inside.\"", "q_golem_told"),
    ("He presses two bombs on you, rimed with frost, from a crate marked DO NOT DROP. \"Prototypes. They work! Mostly. "
     "Throw them AWAY from yourself.\"", ""),
])

# ================================================================== The Seventh Egg
quest("seventhegg", 6, "side", "The Seventh Egg", [
    stage("word", "count:story:q_lotwil_egg|found:drake_egg|resolved:118|resolved:119>=1", [
        ("", "In Lethlor Ravine, the black dragonflight kept a brood."),
        ("story:q_lotwil_egg", "Lotwil Veriatus wanted a black dragon's egg, for a boiler that would never go cold. "
                               "He'd paid a prospector to fetch him one out of Lethlor Ravine. The prospector never came "
                               "back."),
    ], hints=["\"Lotwil's been on about dragon eggs. For a BOILER. Ask him, if you've an hour.\""]),
    stage("whelps", "resolved:119",
          "At the mouth of the ravine, scalding whelps hunted the rocks, as if they were looking for something.",
          xp=20, hints=["\"The whelps are out of the ravine in daylight. They never used to come so far out.\""]),
    stage("guardian", "resolved:118", [
        ("", "In Lethlor Ravine, a black drake was missing one egg from her clutch of seven."),
        ("story:drake_egg_returned", "We gave the egg back. She curled round all seven, and let us go."),
        ("story:drake_spared,!story:drake_egg_returned", "She looked into us, and decided we were fools, not thieves."),
        ("story:drake_sent_on_ogres", "We told her the ogres had taken it. The Dustbelchers will be counting their dead."),
        ("story:drake_slain", "We killed her in the ravine."),
    ], xp=45, hints=["\"Something in Lethlor Ravine is very, very angry. You can feel the heat of it from the road.\""]),
    stage("told", "story:q_egg_told", [
        ("", "We told Lotwil there would be no egg. Not from us."),
        ("story:drake_egg_returned", "He sulked for an hour, and then drew up a boiler that runs on sunlight instead."),
    ], xp=15, items=[(2517, 3)],
       hints=["\"Lotwil's still waiting on his egg. He's built the boiler already. It's very sad to look at.\""]),
])

talk("Lotwil Veriatus", "!stage:seventhegg.word", "What are you building now?", [
    ("\"A boiler that never goes cold!\" Lotwil whips a sheet off something round and brass with a hollow in the "
     "middle. \"The heart of it: one black dragon's egg. They stay hot for a CENTURY before they hatch. Free steam, "
     "for a hundred years!\"", "q_lotwil_egg"),
    ("His face falls a little. \"I paid a prospector to fetch me one out of Lethlor Ravine. A week ago. He hasn't "
     "come back.\" He pats the boiler. \"And the ravine's full of whelps now, Lucien says. Looking for something.\"", ""),
])
talk("Lotwil Veriatus", "stage:seventhegg.guardian,!stage:seventhegg.told", "There's no dragon's egg for your boiler.", [
    ("Lotwil hears you out, and his shoulders droop. \"She counted them. Of course she counted them. I'd count "
     "them.\" He looks at his boiler with its empty heart for a long moment, and then, slowly, brightens. \"...The "
     "SUN is hot. The sun is VERY hot. Lucien! Mirrors!\"", "q_egg_told"),
    ("He presses a bundle of arrows on you, tipped with something that frosts the air. \"Cold-shot. Failed boiler "
     "experiment. Excellent arrows. Take them - I've a new boiler to build.\"", ""),
])

# ================================================================== Dry Springs
quest("drysprings", 6, "side", "Dry Springs", [
    stage("word", "count:story:q_theldurin_springs|resolved:112|resolved:113>=1", [
        ("", "Since the quake last spring the Badlands had gone dry, and everything hungry had come down out of the "
             "hills."),
        ("story:q_theldurin_springs", "Theldurin the Lost, who's lived out here longer than anyone, said the old springs "
                                      "had split and gone dry, and the ogres were starving. Starving ogres don't stay in "
                                      "their hills."),
    ], hints=["\"Old Theldurin knows where the water was, and where it went. He's the only one who does.\""]),
    stage("camp", "resolved:113", [
        ("", "In a dry wash, two starving Dustbelchers sat over a cookfire, and on the spit was one of their own."),
        ("story:ogres_north", "We told them where the springs had gone. They went north, to water and goats."),
        ("story:ogres_fed", "We gave them our food and our coin, and they went to the Kargath road."),
        ("story:grok_avenged", "Old Murg hadn't starved. We showed Grok the back of his skull, and the brute ran with "
                               "Grok after him."),
        ("story:ogres_scared", "We showed them what eats ogres. They took what was on the spit and ran."),
        ("story:hungry_fought", "It ended in a fight over the fire."),
    ], xp=30, hints=["\"There's smoke from a cookfire in the wash to the south. Ogres, by the smell - and nothing's "
                     "grazing out there to cook.\""]),
    stage("boss", "resolved:112", [
        ("", "On the road, Boss Tho'grun of the Dustbelchers levied a toll on everyone who passed, with a jaw swollen up "
             "like a melon."),
        ("story:tooth_pulled", "We pulled his tooth. He gave it to us as a great honour."),
        ("story:thogrun_inspected", "We told him we were the tax inspector. He paid next time."),
        ("story:thogrun_ale", "We rolled him a keg of fire ale. The road is open for ever."),
        ("story:thogrun_paid", "We paid his toll."),
        ("story:thogrun_fought", "We paid him in steel."),
    ], xp=40, hints=["\"An ogre's taking a toll on the north road. Pay it, the shepherds say, and don't look at his "
                     "face. He's in a mood.\""]),
    stage("told", "story:q_springs_told", [
        ("", "We told Theldurin what had become of the hungry ogres."),
        ("count:story:ogres_north|story:ogres_fed>=1", "He nodded, as if he'd expected better of the world and been "
                                                        "proved right for once."),
    ], xp=15, items=[(2287, 3)],
       hints=["\"Theldurin's asking after the ogres. Says he's not worried about them. Keeps asking.\""]),
])

talk("Theldurin the Lost", "!stage:drysprings.word", "Has it always been this dry?", [
    ("\"No.\" Theldurin points his stick at the hills. \"The quake last spring split the old springs. Water's still "
     "down there - it just runs somewhere else now. The goats found it. The ogres haven't.\"", "q_theldurin_springs"),
    ("\"So they're starving, up in their hills. And a starving ogre comes down and sits on the road and makes everyone "
     "pay for being alive.\" He scratches his beard. \"Can't blame them. Can't like them. Can't blame them.\"", ""),
])
talk("Theldurin the Lost", "stage:drysprings.boss,!stage:drysprings.told", "The ogres won't trouble the road again.", [
    ("You tell him about the wash and the spit, and the boss on the road. Theldurin listens with his eyes shut. "
     "\"Thirst,\" he says, when you're done. \"Thirst makes monsters of everyone. Even ogres. Especially ogres.\"",
     "q_springs_told"),
    ("He gives you a parcel of dried meat and hard bread, enough for days. \"I've plenty. Out here you learn to keep "
     "plenty.\"", ""),
])

# ================================================================== Out of Uldaman
quest("uldaman", 6, "side", "Out of Uldaman", [
    stage("word", "count:story:q_sigrun_troggs|resolved:116|resolved:126>=1", [
        ("", "Troggs were coming up out of Uldaman, more every month, and thinner."),
        ("story:q_sigrun_troggs", "Sigrun Ironhew kept the League camp on the Uldaman road, and counted them: thirsty, "
                                  "starving, and getting braver about the camp's water."),
    ], hints=["\"Ask Sigrun at the League camp about the troggs. She counts them. It's the sort of thing she does.\""]),
    stage("seers", "resolved:126",
          "Stonevault seers had come up into the hills, throwing earth-shocks at anything that came near their "
          "lookout. They throw no more.",
          xp=25, hints=["\"Trogg seers up on the high ground east of the camp. They've been throwing rocks with their "
                        "minds. Ryedol thinks it's fascinating.\""]),
    stage("warren", "resolved:116", [
        ("", "At a dried-up warren, Murdaloc's tribe was starving, and the war-chief was deciding whether we were food."),
        ("story:warren_water", "We showed them where the water ran, under the east ridge. They dug, and drank, and "
                               "forgot about us."),
        ("story:warren_idol", "We set the earthen idol in front of the war-chief. They knelt, and backed into the dark "
                              "with it."),
        ("story:murdaloc_cowed", "We roared louder than the war-chief. He let us through."),
        ("story:warren_fought", "We fought our way through the starving warren."),
    ], xp=40, hints=["\"The troggs have a warren in the hills south of the dig. Their pool's dried up. That's not good "
                     "for anyone near them.\""]),
    stage("told", "story:q_troggs_told", [
        ("", "We told Sigrun Ironhew about the warren. She took the trogg count off her board."),
        ("story:warren_water", "The troggs had their own water now. The League camp keeps its own."),
    ], xp=15, items=[(858, 1)],
       hints=["\"Sigrun's still counting troggs on her board. The numbers haven't gone down yet. Not that she's "
              "heard.\""]),
])

talk("Sigrun Ironhew", "!stage:uldaman.word", "Trouble with the troggs?", [
    ("Sigrun taps a board nailed to the tent post, covered in tally marks. \"Troggs out of Uldaman, by the week. More "
     "every week. Thinner every week. They've drunk their warren dry and now they're looking at OUR water.\"",
     "q_sigrun_troggs"),
    ("\"Ryedol says they're fascinating. Ryedol sleeps with his back to the tent wall. I sleep with an axe.\"", ""),
])
talk("Sigrun Ironhew", "stage:uldaman.warren,!stage:uldaman.told", "The trogg warren won't trouble your water.", [
    ("Sigrun listens, then goes to the board, looks at the tally marks a long moment, and wipes them off with her "
     "sleeve. \"Ryedol!\" she shouts into the tent. \"You can sleep with your back wherever you like!\"",
     "q_troggs_told,rep:explorers+1"),
    ("She digs out a draught from the camp's stores. \"Don't tell Ryedol. He'd want it catalogued.\"", ""),
])

# ================================================================== The Scarred Lion
quest("brokentooth", 6, "side", "The Scarred Lion", [
    stage("word", "count:story:q_martek_lion|resolved:111|resolved:127>=1", [
        ("", "The great cats of the Badlands' ridges had a king, of a sort."),
        ("story:q_martek_lion", "Martek the Exiled knew him: Broken Tooth, an old lion scarred as badly as Martek was, "
                                "who'd been driven off by the young cats of his pride and hunted alone now, wherever he "
                                "liked."),
    ], hints=["\"Martek at the trading post talks about the old lion like it's family. Ask him. He doesn't talk about "
              "much else.\""]),
    stage("stalkers", "resolved:111",
          "Ridge stalkers hunted the hills in a pride, led by an old patriarch. The young ones that drove Broken Tooth "
          "out hunt no more.",
          xp=15, hints=["\"The hill cats hunt in a pride north of the post. You don't see them until you see all of "
                        "them.\""]),
    stage("tooth", "resolved:127",
          "Broken Tooth, the scarred old lion of the ridges, met us in the open and fought like a king.",
          xp=30, hints=["\"There's a lion on the southern ridges with half a jaw and no fear in him. Martek calls him "
                        "Broken Tooth.\""]),
    stage("told", "story:q_martek_told",
          "We told Martek the Exiled how Broken Tooth ended. He was quiet for a long time, and then said it was a "
          "better end than most exiles get.",
          xp=15, items=[(2514, 3)],
          hints=["\"Martek keeps looking at the south ridges. Waiting for something.\""]),
])

talk("Martek the Exiled", "!stage:brokentooth.word", "You watch the ridges a great deal.", [
    ("\"I watch the lion.\" Martek nods south. \"Broken Tooth. Old, half his jaw gone, more scars than hide. The young "
     "males of his pride drove him out two summers ago. He hunts alone now. Wherever he likes.\"", "q_martek_lion"),
    ("\"An exile. Like me.\" He doesn't smile. \"One day he'll meet something that's his match. I hope it's something "
     "worth meeting.\"", ""),
])
talk("Martek the Exiled", "stage:brokentooth.tooth,!stage:brokentooth.told", "Broken Tooth is gone.", [
    ("Martek listens without moving. When you're done he's quiet a long while. \"He met something worth meeting,\" he "
     "says at last. \"That is a better end than most exiles get.\"", "q_martek_told"),
    ("He hands you a bundle of arrows with red-lacquered heads. \"I made these for the day I'd go after him myself. I "
     "won't need them now.\"", ""),
])

# ================================================================== The Buzzard Queen
quest("buzzards", 6, "side", "The Buzzard Queen", [
    stage("word", "count:story:q_ryedol_buzzards|resolved:121|resolved:125>=1", [
        ("", "The Badlands' buzzards take whatever glints."),
        ("story:q_ryedol_buzzards", "Prospector Ryedol of the League had lost a gold disc from Uldaman to them, "
                                    "snatched off his sorting table in broad daylight, and was sure that somewhere out "
                                    "there was a nest with half his finds in it."),
    ], hints=["\"Ryedol's been shaking his fist at the sky again. Ask him what the buzzards took this week.\""]),
    stage("circling", "resolved:121",
          "Buzzards circled the plain north of the post, waiting on anything that stopped moving. They wait no more.",
          xp=15, hints=["\"Buzzards circling north of the post. They're not waiting for anything dead. They're waiting "
                        "for anything at all.\""]),
    stage("queen", "resolved:125",
          "In the south, Zaricotl - the biggest buzzard anyone at the post had seen - sat on a roost lined with "
          "everything that ever glinted in the Badlands.",
          xp=25, hints=["\"The big buzzard roosts in the south, they say. Ryedol calls her the Queen. He has other "
                        "names for her too.\""]),
    stage("told", "story:q_ryedol_told",
          "We told Ryedol his disc was avenged. He said he'd settle for that, since we hadn't brought the disc.",
          xp=15, items=[(18512, 2)],
          hints=["\"Ryedol still throws a blanket over his finds every time a shadow goes over.\""]),
])

talk("Prospector Ryedol", "!stage:buzzards.word", "What did the buzzards take?", [
    ("\"A disc! Gold, Uldaman work, this big, with the titans' marks round the rim. I had it on my sorting table for "
     "ONE minute.\" Ryedol glares at the sky. \"They take anything that shines. Buckles. Spoons. Sigrun's good "
     "needle.\"", "q_ryedol_buzzards"),
    ("\"There's a big one, roosts somewhere south. They all take it back to her. Somewhere out there is a nest with "
     "half the League's finds in it, and I'm not allowed to go and look.\"", ""),
])
talk("Prospector Ryedol", "stage:buzzards.queen,!stage:buzzards.told", "The buzzard queen is dead.", [
    ("Ryedol's grin goes all the way round. \"The Queen! Dead!\" He very nearly dances. Then: \"...You didn't bring "
     "the disc, did you.\" You didn't. \"Eh. Avenged's almost as good. Almost.\"", "q_ryedol_told"),
    ("He gives you two vials from the League's kit that hiss faintly. \"Acid. For cleaning finds. Works on buzzards "
     "too, I expect.\"", ""),
])
