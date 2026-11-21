"""SPOILERS. Thunder Bluff's quests (the framework: tools/quests.py). An endgame capital: no XP - the stages pay
consumables, the city's encounters its rare items (tools/thunderbluff.py REWARDS). The quest-givers are the party's two
contacts by the portal keeper on the central rise (tools/villagers_capitals.py, tools/endgame.py CONTACTS).

  The War Drums (main)            a war made up on the Elder Rise, and the drums that beat for it
  The High Chieftain (main)       the druids, the roost and the Honor Guard, and Cairne Bloodhoof
  The Green Flask (side)          a slow poison behind the well, and where it was brewed
  The White Plainstrider (side)   a huntress's lifelong quarry, and the Hunter Rise

Every stage can also be reached by playing the city as it comes; the contacts and the finds add what the party knows.
(Baine and Magatha were the Drums of War thread in tools/story.py; its OUTCOMES, STARTS and RUMORS stay there, and so
does its ending.)
"""
from quests import quest, stage, talk

TB = 19

# ================================================================== The War Drums
quest("wardrums", TB, "main", "The War Drums", [
    stage("word", "count:story:q_thane_war|resolved:224|resolved:225|resolved:234>=1", [
        ("", "The tauren had been told the Alliance was marching on Mulgore, and Cairne Bloodhoof had called his braves "
             "to arms."),
        ("story:q_thane_war", "Envoy Garrel Thane had come from Theramore with Lady Proudmoore's word that no army was "
                              "coming. Nobody on the mesas would read it."),
    ], hints=["\"The Bluffwatchers have spears at every lift. Innkeeper Pala says she's never seen one at her door "
              "before - she'd know who started the talk.\""]),
    stage("lies", "count:resolved:224|resolved:225|resolved:231>=2", [
        ("", "On the central rise, every road the war talk had come down led back to one voice: Magatha Grimtotem's."),
        ("count:story:pala_fed|story:pala_trusts|story:pala_hearth>=1", "Innkeeper Pala fed us by her fire, and told us "
                                                                        "whose story the war was."),
        ("story:pala_drink", "We drank Pala's cup to the bottom and were still standing. She talked."),
        ("story:karn_to_cairne", "Karn Stonehoof saw the Grimtotem seal on his order for two hundred spearheads. He "
                                 "threw it in the forge and went to have a word with Cairne."),
        ("story:karn_grandfather", "We gave Karn his grandfather's hammer. He set down his war-hammer to think about "
                                   "ploughshares."),
        ("story:karn_smithfriend", "We drew a spearhead truer than Karn's, and he called us smith-friend."),
        ("story:pala_paid", "We lost Pala's drinking match, and paid for the drink and then some."),
        ("count:story:pala_fought|story:karn_fought>=1", "Not everyone on the central rise would talk. Some of it ended "
                                                         "in a fight."),
    ], items=[(3825, 1)],
       hints=["\"Karn Stonehoof's been hammering spearheads for a week straight. Ask him whose order's nailed to his "
              "post.\""]),
    stage("crone", "resolved:232", [
        ("", "On the Elder Rise, Magatha Grimtotem, the Elder Crone, sat in her smoky lodge behind all the talk of war."),
        ("story:magatha_exposed", "Her ledger told the rest: every Grimtotem warband from Stonetalon to Feralas, "
                                  "waiting for the night Cairne falls."),
        ("story:magatha_fled", "We named the vial in her sleeve. She ran, and the Grimtotem with her."),
        ("story:magatha_plan_known", "We played sellswords. She told us everything, and went to fetch our pay."),
        ("story:magatha_dead", "She died in her own poisoned smoke."),
    ], items=[(13454, 1)],
       hints=["\"The Elder Rise smells of Grimtotem herbs. Magatha's lodge is the one whose smoke never stops.\""]),
    stage("drums", "resolved:234", [
        ("", "Below the chieftain's lodge, Baine Bloodhoof kept the great war drum, at his father's word and Magatha's "
             "whispering."),
        ("story:drums_silenced", "The drums are silent. Baine laid the sticks down."),
        ("story:baine_father", "We gave Baine the kodo calf he had carved for his father as a child. He covered the "
                               "drum."),
        ("story:baine_respect", "We wrestled Baine tauren fashion and threw him fair. He would not sound the drums "
                                "against us."),
        ("story:baine_fought", "Baine struck the drum once, and fought us beside it."),
    ], items=[(1710, 1)],
       hints=["\"You can hear the great drum from the Mulgore plains. Baine keeps it, under his father's lodge.\""]),
    stage("told", "story:q_wardrums_told", [
        ("", "We told Envoy Thane what had become of the war talk. He wrote it all down for Theramore."),
        ("story:drums_silenced", "'The drums are silent,' he read back to us, and laughed for the first time in a "
                                 "month."),
    ], items=[(3825, 2)],
       hints=["\"The envoy from Theramore is still writing letters by the bank. He'd want to hear about the drums.\""]),
])

talk("Envoy Garrel Thane", "!stage:wardrums.word", "What are you doing in Thunder Bluff?", [
    ("\"Failing, mostly.\" He holds up a sealed letter. \"Lady Proudmoore's own hand: Theramore is not marching on "
     "Mulgore, Stormwind is not marching on Mulgore, nobody is marching on Mulgore. I've tried to deliver it eleven "
     "times.\"", "q_thane_war"),
    ("\"Someone told Cairne we were coming, and told it well. The braves are arming, the smiths are working all "
     "night, and the drums -\" He nods toward the high rise, where the great drum is booming. \"Find out who's doing "
     "the talking. I can't get past the lift.\"", ""),
])
talk("Envoy Garrel Thane", "stage:wardrums.drums,!stage:wardrums.told", "We found out who was doing the talking.", [
    ("Thane writes it all down as you talk: the inn, the forge, the Elder Rise, the drum. He reads it back to "
     "himself, twice, and then he starts to laugh - a tired, astonished laugh. \"Jaina will think I made this up.\"",
     "q_wardrums_told,rep:stormwind+1"),
    ("He presses two flasks on you from his pack. \"Theramore issue. If anyone asks, I lost them in the line of "
     "duty. Which is true.\"", ""),
])

# ================================================================== The High Chieftain
quest("highchieftain", TB, "main", "The High Chieftain", [
    stage("word", "count:story:q_talo_cairne|resolved:230|resolved:235|resolved:236>=1", [
        ("", "Cairne Bloodhoof, High Chieftain of the tauren, sat in his lodge on the high rise and would hear no "
             "outsider."),
        ("story:q_talo_cairne", "Talo Mistrunner of the Cenarion Circle had watched his braves gather. She said he "
                                "would sooner talk than fight, if anyone could reach him - and that nobody could."),
    ], hints=["\"The High Chieftain's on the high rise, with all his braves between him and the world. Talo says he's "
              "a good bull. A good bull who's been lied to.\""]),
    stage("druids", "resolved:230", [
        ("", "Hamuul Runetotem, the Arch Druid, kept the lift between the rises, and didn't believe a word of "
             "Magatha's war."),
        ("story:druids_stand_aside", "The druids stayed in their grove. Whatever happened on the high rise, they would "
                                     "not be part of it."),
        ("story:hamuul_fought", "We fought the Arch Druid at the head of his lift."),
    ], items=[(9187, 1)],
       hints=["\"The Arch Druid keeps to his lift. Talo says he argued with Cairne about the war, and lost.\""]),
    stage("guard", "count:resolved:233|resolved:235>=2", [
        ("", "The wind riders on their roost and the Honor Guard at their muster stood between the rises and the "
             "chieftain's lodge. We went through both."),
        ("found:stillwind_totem", "We carried the stillwind totem. The gales off the mesa would not come when the "
                                  "chieftain called."),
    ], items=[(13445, 1)],
       hints=["\"The Honor Guard muster below the chieftain's lodge every dawn. And the wind riders on the roost see "
              "everything that moves on the mesas.\""]),
    stage("cairne", "resolved:236", [
        ("", "In his lodge on the high rise, the High Chieftain fell."),
        ("story:drums_silenced", "He had heard his son. He fought anyway, because a chieftain must."),
        ("count:story:magatha_exposed|story:magatha_fled|story:magatha_dead>=1",
         "Magatha's poison was never in his cup. Whatever became of Cairne, it was not her doing."),
    ], hints=["\"The chieftain's lodge is the big one on the high rise. You can't miss it. You can't get near it, "
              "either.\""]),
    stage("told", "story:q_highchieftain_told", [
        ("", "We told Talo Mistrunner. She went out to the edge of the mesa and sang to the wind for a long time."),
    ], items=[(1710, 2)]),
])

talk("Talo Mistrunner", "!stage:highchieftain.word", "What kind of leader is Cairne?", [
    ("\"An old one. A good one.\" She looks up toward the high rise. \"He fought beside Thrall to bring the tauren "
     "here, and he has never once wanted a war he didn't have to fight. He would talk to you. He would listen.\"",
     "q_talo_cairne"),
    ("\"But someone has told him the Alliance is coming to burn Mulgore, and now there are braves on every lift and "
     "the Honor Guard at his door, and the Arch Druid's argued himself hoarse.\" She shakes her head. \"Nobody reaches "
     "him now.\"", ""),
])
talk("Talo Mistrunner", "stage:highchieftain.cairne,!stage:highchieftain.told", "The High Chieftain has fallen.", [
    ("Talo says nothing at all. She walks out past the bank to the very edge of the mesa, where the wind comes up off "
     "the plains, and sings to it - a long, low song with no words in it you know.", "q_highchieftain_told"),
    ("When she comes back her eyes are dry. \"The Earth Mother takes everyone home,\" she says. \"Even bulls. Here - "
     "the land will still need tending. So will you.\" Two red flasks.", ""),
])

# ================================================================== The Green Flask
quest("greenflask", TB, "side", "The Green Flask", [
    stage("word", "count:story:q_talo_well|resolved:229|resolved:231>=1", [
        ("", "Someone in Thunder Bluff was carrying poison."),
        ("story:q_talo_well", "Talo Mistrunner had smelled it on the wind by the high rise's well: deathcap and "
                              "nightshade, boiled down together - a poison that looks, to anyone watching, like an old "
                              "bull failing."),
    ], hints=["\"Three Grimtotem have been loitering behind the well on the high rise. Talo doesn't like the way the "
              "water smells.\""]),
    stage("well", "resolved:231", [
        ("", "Behind the well, a Grimtotem shaman and two clansmen kept their voices low and a stoppered gourd close."),
        ("story:plot_turned", "We reminded the younger clansman who had fed his family through the bad winter. He "
                              "knocked the gourd out of the shaman's hand, and went to the Bluffwatch himself."),
        ("story:plot_gourd", "We named what was in the gourd. They left it on the well's rim and walked."),
        ("story:plotters_fought", "It came to a fight behind the well."),
    ], items=[(9088, 1)]),
    stage("pools", "resolved:229", [
        ("", "In the Pools of Vision, a Forsaken apothecary named Zamah had been brewing for Magatha: a green tincture "
             "for a blade."),
        ("story:zamah_fled", "We showed her who would be blamed when the chieftain died of it. She poured it into the "
                             "pool and fled the mesas."),
        ("story:zamah_recalled", "We gave her the Society's recall. She went home, and poured the green flask out "
                                 "first."),
        ("story:zamah_fooled", "We told her the queen wanted her home. She went, gladly, the wrong way."),
        ("story:zamah_fought", "She hurled the flask and called for the Bluffwatch."),
    ], items=[(9088, 1)],
       hints=["\"There's a Forsaken in the Pools of Vision. The tauren let her stay. Talo says she's been buying "
              "Grimtotem herbs.\""]),
    stage("told", "story:q_greenflask_told", [
        ("", "We told Talo where the poison had come from and where it had gone. She drew fresh water up the well with "
             "her own hands, and blessed it."),
    ], items=[(1710, 1)]),
])

talk("Talo Mistrunner", "!stage:greenflask.word", "Something's troubling you.", [
    ("\"The well on the high rise.\" She wrinkles her nose. \"The wind comes past it and brings me deathcap and "
     "nightshade, boiled down together. That's not a healer's brew. That's a slow poison - a little more each day, "
     "until an old bull just... fails.\"", "q_talo_well"),
    ("\"Three Grimtotem stand behind that well every afternoon. And someone has been buying the herbs from the "
     "Spirit Rise traders - someone who doesn't breathe.\"", ""),
])
talk("Talo Mistrunner", "stage:greenflask.pools,!stage:greenflask.told", "The poison's gone.", [
    ("You tell her about the gourd and the green flask. Talo goes to the well herself, draws up a bucket, and pours it "
     "out on the ground with a few quiet words. Then she draws another, and drinks. \"Clean,\" she says.",
     "q_greenflask_told,rep:horde+1"),
    ("A red flask from her pack. \"Moonglade-brewed. Better than anything that came out of those pools.\"", ""),
])

# ================================================================== The White Plainstrider
quest("whitestrider", TB, "side", "The White Plainstrider", [
    stage("word", "count:story:q_talo_hunt|resolved:227>=1", [
        ("", "On the Hunter Rise, Hesuwa Thunderhorn kept a pole for every beast she had ever hunted, and one left "
             "bare."),
        ("story:q_talo_hunt", "Talo Mistrunner knew the story: a white plainstrider, seen once in a generation, that "
                              "Hesuwa had chased her whole life and never caught."),
    ], hints=["\"Hesuwa Thunderhorn on the Hunter Rise has one empty pole among all her trophies. Ask Talo why.\""]),
    stage("hesuwa", "resolved:227", [
        ("", "We met Hesuwa Thunderhorn among her trophies."),
        ("story:hesuwa_hunts", "We had seen the white plainstrider's tracks. She ran down the rise after it and forgot "
                               "all about us."),
        ("story:hesuwa_feather", "We gave her a white tail-plume. She tied it into her hair."),
        ("story:hesuwa_raced", "We raced her to the far totem and back, and won by a hair."),
        ("story:hesuwa_fought", "She whistled down a cloud serpent, and we fought them both."),
    ], items=[(3031, 5)]),
    stage("rise", "count:resolved:226|resolved:228>=2", [
        ("", "The cloud serpents' roost and the training grounds of the Hunter Rise were quiet after we passed."),
    ], items=[(32413, 2)],
       hints=["\"The cloud serpents nest above the Hunter Rise. The young hunters train below them, to get used to the "
              "noise.\""]),
])

talk("Talo Mistrunner", "!stage:whitestrider.word", "Who are the best hunters on the mesas?", [
    ("\"Hesuwa Thunderhorn, on the Hunter Rise. Nobody else comes close.\" Talo smiles. \"She has a trophy for every "
     "beast in Kalimdor, and one empty pole: the white plainstrider. A spirit beast, they say - seen once in a "
     "generation.\"", "q_talo_hunt"),
    ("\"She's chased it since she was a calf. Sightings, tracks, a feather once. Never the beast. If you ever want her "
     "to put her bow down, talk to her about that plainstrider.\"", ""),
])
