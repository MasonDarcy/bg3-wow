"""SPOILERS. The Undercity's quests (the framework: tools/quests.py). An endgame capital: no XP (the levels stop at 6) -
the stages pay consumables instead, and the city's encounters its rare items (tools/undercity.py REWARDS). The
quest-givers are the party's two contacts by the portal keeper (tools/villagers_capitals.py, tools/endgame.py CONTACTS).

  The Copper Vats (main)          the Apothecarium's new plague, its test subjects, and the cages under it
  The Banshee Queen (main)        the dreadlord's bargain, the way into the Royal Quarter, the queen
  Late of Dalaran (side)          a dead Kirin Tor mage on a frosted balcony
  Candles for the Living (side)   the mourners of the lower ring, and the census that counts them
  The Raven's Way (side)          Ravenholdt's man in the city, and his way out
  The War Quarter (side)          the stitchworks, the pens and the summoning circle

Every stage can also be reached by playing the city as it comes; the contacts and the finds add what the party knows.
(The plague and the dreadlord were the Drums of War thread in tools/story.py; its OUTCOMES, STARTS and RUMORS stay there,
and so does its ending.)
"""
from quests import quest, stage, talk

UC = 17

# ================================================================== The Copper Vats
quest("vats", UC, "main", "The Copper Vats", [
    stage("word", "count:story:q_ilsabet_plague|resolved:208|resolved:214|resolved:218>=1", [
        ("", "The Royal Apothecary Society was brewing something new under the Undercity."),
        ("story:q_ilsabet_plague", "Magus Ilsabet Crane of the Kirin Tor, hiding in a room off the Magic Quarter, had "
                                   "seen the Apothecarium's shipping lists: copper vats, a great many of them, and "
                                   "sealed crates marked for Stormwind's harbour."),
    ], hints=["\"The Apothecarium's had its furnaces lit for a month. Something down there smells worse than usual - "
              "and that's saying something.\""]),
    stage("subjects", "count:resolved:208|resolved:214|found:plague_orders|found:census_page>=1", [
        ("", "A plague needs something to be tested on. The Apothecaries had been taking their subjects from the city "
             "itself."),
        ("story:deathstalkers_know", "The queen's own Deathstalkers had been scratched with it every week and told it "
                                     "was a ward. Their executor knows it now."),
        ("story:zygand_fooled", "We told the Deathstalkers' executor we were the queen's eyes from Tarren Mill. He "
                                "believed us, and his agents kept their sleeves pulled down."),
        ("story:deathstalkers_dead", "We fought the Deathstalkers in their hall."),
        ("story:bauhaus_totals", "The Royal Overseer had crossed three hundred and twelve citizens out of his census: "
                                 "'requisitioned, Apothecarium'. He took his totals to the queen."),
    ], items=[(9088, 1)],
       hints=["\"Ask the Overseer on the bank ring how many names he's crossed off this year. Or ask a Deathstalker why "
              "they all wear long sleeves lately.\""]),
    stage("vats", "resolved:218", [
        ("", "In the lowest hall of the Apothecarium, Master Apothecary Faranell stood over his copper vats."),
        ("story:zygand_at_vats", "The Deathstalkers came down the stair while we talked. The vats were in the drains "
                                 "before the first blade was drawn."),
        ("story:plague_flawed", "We showed him the flaw in his binding agent: it would have eaten every Forsaken it "
                                "touched. He emptied the vats himself."),
        ("story:plague_doubt", "We showed him the queen's own orders: Stormwind first, then any Forsaken who argued. "
                               "He emptied the vats, and sat down to think."),
        ("story:vats_tipped", "We tipped the biggest vat into the drain. It was the only batch."),
        ("story:faranell_fought", "It came to a fight among the vats, and the plague went into the drains with him."),
        ("", "The plague will not be leaving the Apothecarium. Not this year."),
    ], items=[(1710, 2)],
       hints=["\"The vats are in the lowest hall of the Apothecarium. Ilsabet says you can smell them from the canals, "
              "when the wind's wrong.\""]),
    stage("cages", "resolved:219", [
        ("", "Below the vats, an apothecary was testing an inoculation on twelve living prisoners in cages: Scarlet "
             "zealots, a farmer, a Gilnean woman and her son."),
        ("story:cages_volunteers", "We talked him round to volunteers, paid and told. He let three of the twelve go."),
        ("story:cages_opened", "We made him open every cage. Batch seven will be a year late."),
        ("story:cages_finished", "We told him to finish it. We stayed and watched, so that we would be sure."),
        ("story:cages_fought", "It ended in a fight among the cages, with the stitched thing he called subject "
                               "thirteen."),
    ], hints=["\"There's a stair below the Apothecarium nobody comes back up. Cages, Tobin says. With living people in "
              "them.\""]),
    stage("told", "story:q_vats_told", [
        ("", "We told Ilsabet Crane what had become of the Apothecarium's vats. She wrote it out for Dalaran in a cipher "
             "of her own, and burned her notes."),
    ], items=[(1712, 1)],
       hints=["\"Ilsabet's been pacing the portal room for days. She'll want to know about the vats.\""]),
])

talk("Magus Ilsabet Crane", "!stage:vats.word", "Why is Dalaran watching the Undercity?", [
    ("\"Because of these.\" She unrolls a sheaf of stolen shipping lists. \"Copper vats. Forty of them, into the "
     "Apothecarium, in a month. And crates going out the other way - sealed, unlabelled, marked for Stormwind's "
     "harbour.\"", "q_ilsabet_plague"),
    ("\"The Apothecaries are brewing a plague, and they mean to try it on a city with living people in it. Dalaran "
     "wanted to know which. Now we know.\" She rolls the lists up again, very tightly. \"I can't get near the vats. I "
     "have to breathe, you see. So do you - but you can fight.\"", ""),
])
talk("Magus Ilsabet Crane", "stage:vats.cages,!stage:vats.told", "The vats are empty.", [
    ("Ilsabet listens to all of it - the vats, the drains, the cages under them - with her hands pressed flat on the "
     "table. At the end she lets out a long breath. \"Not this year,\" she says. \"Not Stormwind. Not this year.\"",
     "q_vats_told,rep:horde-1"),
    ("She writes it out in a cipher of her own, folds it into a paper bird, and sends it through the portal. Then she "
     "burns every note she has. \"Dalaran will want to thank you. Dalaran will take a year. Here - I won't.\" A "
     "scroll, sealed in violet wax.", ""),
])

# ================================================================== The Banshee Queen
quest("bansheequeen", UC, "main", "The Banshee Queen", [
    stage("word", "count:story:q_tobin_queen|resolved:212|resolved:220|resolved:221>=1", [
        ("", "At the heart of the Undercity, in the Royal Quarter, the Banshee Queen held her court."),
        ("story:q_tobin_queen", "Tobin Ashgrave had stood guard on the Royal Quarter once: Dreadguard at the gate, a "
                                "banshee singing in the arch, a dreadlord at the queen's side who smiled too much - and "
                                "the queen herself, who never seemed to sleep."),
    ], hints=["\"The Royal Quarter's at the bottom of everything. Tobin stood guard there once. Ask him - he won't go "
              "back, but he'll tell you.\""]),
    stage("dreadlord", "resolved:212", [
        ("", "Varimathras, the dreadlord she enslaved, offered us a bargain against her."),
        ("story:dreadlord_deal", "We took it. Her doors would be unwatched on the night we came for her."),
        ("story:dreadlord_leashed", "We hold a letter that would see him unmade if she read it. He kept out of our "
                                    "way."),
        ("story:dreadlord_away", "We named his master to his face. He found he had urgent business elsewhere."),
        ("story:dreadlord_dead", "We refused him the only way a dreadlord understands."),
    ], items=[(13445, 1)],
       hints=["\"The dreadlord walks the War Quarter at night, smiling. Tobin says never take what he offers - and never "
              "refuse it rudely, either.\""]),
    stage("arch", "count:resolved:220|resolved:221>=2", [
        ("", "The way into the Royal Quarter ran past the queen's Dreadguard and under Sharlindra's arch."),
        ("story:sharlindra_rests", "We sang Sharlindra's second verse with her, all the way to the end. She rested."),
        ("story:ribbon_given", "We held out a Farstrider's ribbon. She remembered having one, and let us pass."),
        ("story:sharlindra_stood", "We stood in front of her wail and didn't step back. She let us by, to see if we "
                                   "would stand in front of the queen."),
        ("story:sharlindra_fought", "Sharlindra sang her last in the arch."),
    ], items=[(9187, 1)],
       hints=["\"Go near the Royal Quarter and you'll hear singing. Thalassian, sad, beautiful. Don't stop to listen too "
              "long.\""]),
    stage("queen", "resolved:222", [
        ("", "On her dais in the Royal Quarter, the Banshee Queen fell."),
        ("story:dreadlord_deal", "Her doors were unwatched, as the dreadlord promised. Nobody has seen him since, "
                                 "either."),
        ("found:lordaeron_ash", "The city's unburied dead stayed in the ground: we carried the ash of Lordaeron."),
    ], hints=["\"The queen sits on her dais in the Royal Quarter and never leaves it. Waiting for something, Tobin "
              "says.\""]),
    stage("told", "story:q_bansheequeen_told", [
        ("", "We told Tobin Ashgrave the queen had fallen. He took off what was left of his Deathguard tabard, folded it "
             "very neatly, and left it on the floor."),
    ], items=[(13454, 1), (1710, 1)],
       hints=["\"Tobin keeps asking if there's news from the Royal Quarter. He says he doesn't care. He keeps "
              "asking.\""]),
])

talk("Tobin Ashgrave", "!stage:bansheequeen.word", "What's in the Royal Quarter?", [
    ("\"Her.\" He doesn't say the name. \"I stood at the gate for a year. Dreadguard - big, quiet, they don't talk to "
     "you. A banshee in the arch who sings all night. And Varimathras, who smiles at everyone like he's already eaten "
     "them.\"", "q_tobin_queen"),
    ("\"She never sleeps. I never saw her sleep, not once. She sits on the dais and listens to the city, and she "
     "knows.\" He pulls his hood further forward. \"If you're going down there, don't take the dreadlord's bargain "
     "without reading it twice.\"", ""),
])
talk("Tobin Ashgrave", "stage:bansheequeen.queen,!stage:bansheequeen.told", "The queen has fallen.", [
    ("Tobin is quiet for a long time. Then he unpins the scrap of Deathguard tabard still on his coat, folds it into a "
     "neat square, and puts it on the floor. \"There,\" he says. \"I'm not anyone's any more.\"",
     "q_bansheequeen_told"),
    ("He empties his pockets onto the table: a dark elixir, a red potion, the last things he took from his post. "
     "\"Somebody alive should have these. It's been a long time since that was me.\"", ""),
])

# ================================================================== Late of Dalaran
quest("lateofdalaran", UC, "side", "Late of Dalaran", [
    stage("word", "count:story:q_ilsabet_bethor|resolved:206>=1", [
        ("", "On a frosted balcony over the Magic Quarter, a dead Kirin Tor mage named Bethor Iceshard kept watch over "
             "nothing."),
        ("story:q_ilsabet_bethor", "Ilsabet Crane had sat in his lectures once, in Dalaran, when he was alive and "
                                   "vain and very good. She had not been able to make herself climb the stair to his "
                                   "balcony."),
    ], hints=["\"There's a balcony over the Magic Quarter with frost on it all year round. A Kirin Tor man lives up "
              "there. Lived. Whichever.\""]),
    stage("balcony", "resolved:206", [
        ("", "We climbed to Bethor's balcony."),
        ("story:bethor_let_be", "We said Antonidas's name to him. He remembered what he had been, and went away to be "
                                "alone with it."),
        ("story:bethor_reads", "We gave him his own notebook from Dalaran. He laughed at his own bad poetry, and kept "
                               "it."),
        ("story:bethor_bowed", "We duelled him the old Dalaran way, spell against spell and nobody hurt. He bowed the "
                               "full Kirin Tor bow."),
        ("story:bethor_fought", "It came to frost and steel on the balcony."),
    ], items=[(1478, 1)],
       hints=["\"The frost on Bethor's balcony is spreading. Ilsabet says that means he's remembering again.\""]),
    stage("told", "story:q_lateofdalaran_told", [
        ("", "We told Ilsabet about her old teacher. She said she would rather remember him as he was, and then asked "
             "for every detail anyway."),
    ], items=[(13454, 1)]),
])

talk("Magus Ilsabet Crane", "!stage:lateofdalaran.word", "Do you know anyone else here from Dalaran?", [
    ("She hesitates. \"One. Bethor Iceshard. He taught the third-year evocation lectures - vain, brilliant, wrote "
     "dreadful poetry and read it aloud.\" She looks toward the Magic Quarter. \"He died in the street outside the "
     "Violet Citadel. He didn't stay dead.\"", "q_ilsabet_bethor"),
    ("\"He keeps a balcony up there now. Frost all round it. I've been to the bottom of the stair four times.\" A thin "
     "smile. \"Never the top.\"", ""),
])
talk("Magus Ilsabet Crane", "stage:lateofdalaran.balcony,!stage:lateofdalaran.told", "We met Bethor Iceshard.", [
    ("\"Don't -\" She stops herself. \"No. Tell me. All of it.\" You tell her. She listens with her eyes closed, and at "
     "the end she says only, \"He always did hold a grudge against the stairs.\"", "q_lateofdalaran_told"),
    ("She presses an elixir into your hand. \"For clear heads. He'd have said you needed one, going up there.\"", ""),
])

# ================================================================== Candles for the Living
quest("candles", UC, "side", "Candles for the Living", [
    stage("word", "count:story:q_tobin_mourners|resolved:217>=1", [
        ("", "In a quiet corner of the lower ring, three Forsaken lit candles for the people they had been."),
        ("story:q_tobin_mourners", "Tobin Ashgrave knew them: a schoolmistress from Andorhal, a gravedigger from "
                                   "Brill, a lamplighter from the Lordaeron road. The queen said they should forget. "
                                   "They were not very good at forgetting."),
    ], hints=["\"Someone's been lighting candles on the lower ring, against the queen's word. Tobin goes and looks at "
              "them sometimes, from a distance.\""]),
    stage("corner", "resolved:217", [
        ("", "We went to the mourners' corner."),
        ("story:mourners_heard", "We sat on the cold step and listened until the candles guttered."),
        ("story:locket_home", "We gave the schoolmistress back her locket: her own painted face, and her daughter's."),
        ("story:mourners_told", "We told them about Lordaeron as it is now: wild fields, standing farmhouses, a "
                                "schoolhouse with living children in it again."),
        ("story:mourners_fought", "It came to a fight, and the candles went out."),
    ], items=[(3825, 1)]),
    stage("census", "resolved:214", [
        ("", "On the bank ring, the Royal Overseer counted every soul in the city, living or otherwise."),
        ("story:bauhaus_totals", "We showed him the red lines in his own ledger. He went to the queen with the "
                                 "totals."),
        ("story:census_filed", "We gave him a census page, already stamped. He filed it with a happy little sigh."),
        ("story:census_counted", "We let him count us, under other people's names and other people's deaths."),
        ("story:census_fought", "He shrieked for help, and got some."),
    ], hints=["\"The Overseer's still counting. Every name, every death. He'd count you, if you let him.\""]),
    stage("told", "story:q_candles_told", [
        ("", "We told Tobin about the candles and the census. He said he might go and sit with the mourners some "
             "evening, if he ever stops hiding."),
    ], items=[(9088, 1)]),
])

talk("Tobin Ashgrave", "!stage:candles.word", "Is anyone in this city like you?", [
    ("\"A few.\" He thinks about it. \"There's three of them light candles on the lower ring, in a corner where the "
     "patrols don't go. A schoolmistress, a gravedigger, an old lamplighter. Lighting candles for who they were.\"",
     "q_tobin_mourners"),
    ("\"The queen says we should forget all that. Forsaken, she calls us - forsaken by the living, so forsake them "
     "back.\" He shrugs. \"Some of us never got the hang of it. And the Overseer's been counting the ones who go "
     "missing. Nobody asks him why.\"", ""),
])
talk("Tobin Ashgrave", "stage:candles.census,!stage:candles.told", "We sat with the mourners.", [
    ("Tobin listens with his head bowed. \"Andorhal,\" he says. \"I took my mother to market there, once.\" He's quiet a "
     "while. \"Maybe I'll go and sit with them. Some evening. If I ever stop hiding.\"", "q_candles_told"),
    ("A small dark bottle, pushed across the table. \"Grave Ward. You keep going places that would kill you.\"", ""),
])

# ================================================================== The Raven's Way
quest("ravensway", UC, "side", "The Raven's Way", [
    stage("word", "count:story:q_tobin_gant|resolved:209>=1", [
        ("", "By the Apothecarium's doors, a man in grey powder and dark leathers sat on the steps, sharpening a "
             "knife."),
        ("story:q_tobin_gant", "Tobin Ashgrave had noticed him first: a Forsaken who breathed, when he forgot not to. "
                               "Ravenholdt, Tobin thought. They always had someone in the city."),
    ], hints=["\"There's a man by the Apothecarium's doors with a feather in his hat. Tobin swears he saw him "
              "breathe.\""]),
    stage("gant", "resolved:209", [
        ("", "Andron Gant was Ravenholdt's man, there to learn what the Apothecaries were brewing before it was poured "
             "into somebody's well."),
        ("story:gant_allied", "We agreed we wanted the same thing. He told us where the Apothecaries pin their notes, "
                              "and went in ahead of us."),
        ("story:gant_coin", "We showed him Ravenholdt's black coin. He bowed, very slightly, and left."),
        ("story:gant_slipped", "We saw his breath. He saw that we'd seen it, and was gone into the dark."),
        ("story:gant_wager", "We played him one hand with a clean deck, and won. He kept his word."),
        ("story:gant_paid", "We paid for his silence."),
        ("story:gant_fought", "It came to knives on the Apothecarium steps."),
    ], items=[(16005, 2)]),
    stage("canals", "count:resolved:215|resolved:216>=2", [
        ("", "Ravenholdt's way in and out of the Undercity ran past the bat roost and through the canals. We cleared "
             "both - for Gant, or for whoever comes after us."),
    ], items=[(2103, 5)],
       hints=["\"The canals breed things - big, green, hungry things. And the bat handler on the Trade Quarter doesn't "
              "like visitors.\""]),
])

talk("Tobin Ashgrave", "!stage:ravensway.word", "Who else in this city shouldn't be here?", [
    ("\"Besides you?\" Almost a smile. \"There's a fellow by the Apothecarium doors. Grey face, black feather. Sits on "
     "the steps sharpening a knife all day. Powder on his face - it streaks when he sweats. We don't sweat.\"",
     "q_tobin_gant"),
    ("\"Ravenholdt, I'd guess. They like to know things. He's not my business. Might be yours.\"", ""),
])

# ================================================================== The War Quarter
quest("warquarter", UC, "side", "The War Quarter", [
    stage("word", "count:story:q_tobin_war|resolved:207|resolved:210|resolved:211>=1", [
        ("", "In the War Quarter and the Rogues' Quarter, the Undercity made its soldiers - stitched, summoned and "
             "trained."),
        ("story:q_tobin_war", "Tobin Ashgrave said the abominations were sewn together in a workshop by the "
                              "Deathstalkers' hall, trained in pens off the War Quarter, and that the warlocks in the "
                              "Magic Quarter called up worse."),
    ], hints=["\"You hear the abominations in their pens at night, Tobin says. Like a lot of people humming, and none of "
              "them happy.\""]),
    stage("stitchwork", "count:resolved:210|resolved:211>=2", [
        ("", "We broke the bone workshop and emptied the abomination pens."),
    ], items=[(1710, 1)]),
    stage("circle", "resolved:207", [
        ("", "In the Magic Quarter, a warlock's summoning circle went dark."),
    ], items=[(1711, 1)],
       hints=["\"There's a warlock in the Magic Quarter who keeps gargoyles. Stone things with wings. They watch the "
              "door.\""]),
    stage("range", "resolved:213", [
        ("", "On the dark rangers' range, the queen's risen rangers would not be drawing a bow on anyone again."),
    ], items=[(3031, 5)],
       hints=["\"The dark rangers practise in the War Quarter. They never miss. Tobin says they never did, even "
              "alive.\""]),
])

talk("Tobin Ashgrave", "!stage:warquarter.word", "What's the Undercity's army like?", [
    ("\"Stitched.\" He says it flatly. \"Abominations, sewn together in a workshop by the Deathstalkers' hall, out of "
     "whatever comes down from the Apothecarium. They train them in pens off the War Quarter, with ghouls for "
     "practice.\"", "q_tobin_war"),
    ("\"And the warlocks call up worse in the Magic Quarter, and the dark rangers on their range never miss.\" He "
     "rubs his face. \"I used to think I was a soldier. Then I saw what they make soldiers out of now.\"", ""),
])
