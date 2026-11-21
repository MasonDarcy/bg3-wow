"""SPOILERS. The Searing Gorge's quests (the framework: tools/quests.py). XP here: 1500 of the zone's 7500 - its
encounters pay the other 6000 (tools/searinggorge.py).

  The Cauldron's Chains (main)   the Dark Irons' slaves: the lookouts, the pen, the overseer on the rim
  Bled Fire (main)               a fire elemental chained to feed the forges, a war golem built on its heat, and a golem
                                 that started noticing things
  Firewatch (side)               the Twilight's Hammer on the ridge: its geomancers, a farm boy in a borrowed robe, its
                                 highlord
  The Glass Keeper (side)        the League's lost expedition, and the Dark Iron geologists tapping the seam beside it
  The Squire's Knight (side)     a knight who went down into the gorge a month ago
  Ore and Ash (side)             what the Brotherhood's ore-haulers meet on the way up

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
(The slaves, the forge and the fire were the Dark Iron Advance's thread in tools/story.py, the ridge the Twilight's
Hammer's, the keeper and the geologists the Deep Doors'; the rest of those threads, and their OUTCOMES, STARTS and
RUMORS, stay there.)
"""
from quests import quest, stage, talk

_ADVANCE = "story:dam_saved,story:oil_spoiled,story:forges_cold,story:slaves_freed"

# ================================================================== The Cauldron's Chains
quest("chains", 10, "main", "The Cauldron's Chains", [
    stage("word", "count:story:q_oilfist_slaves|resolved:132|resolved:133|resolved:143>=1", [
        ("", "The Dark Irons work the Cauldron with slaves: dwarves, humans, gnomes, anyone the gorge catches."),
        ("story:q_oilfist_slaves", "Overseer Oilfist of the Thorium Brotherhood watched it from the Point every day. "
                                   "The Brotherhood doesn't fight Thaurissan's war, he said - but it had never said it "
                                   "wouldn't open a door for someone who did."),
    ], hints=["\"Oilfist watches the Cauldron every morning with a face like thunder. Ask him what he's watching. He "
              "might even tell you.\""]),
    stage("lookouts", "resolved:143",
          "Dark Iron lookouts watched every path down from Thorium Point into the gorge. They watch no longer, and the "
          "paths are open.",
          xp=70, hints=["\"Nobody gets down into the gorge without the lookouts seeing. They're up on the high rocks, "
                        "with horns.\""]),
    stage("pen", "resolved:133", [
        ("", "Against the cliff, the slavers kept a pen of a dozen prisoners in chains, and the lift out of the gorge "
             "could carry three before the overseer's round."),
        ("story:pen_emptied", "Every chain came off. All twelve went up the lift."),
        ("story:pen_young", "We bought three: the mother, the baby and the boy. Nine sat back down in their chains."),
        ("story:pen_sergeant", "We bought three: the sergeant, the engineer and the miner, to come back for the rest."),
        ("story:pen_lots", "We bought three, and drew lots, because we wouldn't choose."),
        ("story:pen_fought", "It came to a fight at the pen, with the overseer's boots on the path above."),
    ], xp=120, hints=["\"The slavers keep a pen against the cliff below the lift. You can hear the chains from the top "
                      "when the wind drops.\""]),
    stage("rim", "resolved:132", [
        ("", "On the Cauldron's rim, Slave Master Blackheart drove his chain-gang for a quota he was missing."),
        ("found:quota_ledger", "We had his ledger, every faked tally in it."),
        ("story:slaves_freed", "The chains came off. The slaves ran for Thorium Point."),
        ("story:blackheart_dead", "Blackheart is dead on his own rim."),
    ], xp=160, hints=["\"Blackheart's the slave master on the rim. Ugly temper, uglier whip. The ore carts come up half "
                      "full and he takes it out on the slaves.\""]),
    stage("told", "story:q_chains_told", [
        ("", "We told Overseer Oilfist the Cauldron's chains were broken. The Brotherhood opened its doors to whoever came "
             "up the cliff path in irons, and asked them nothing."),
        ("story:pen_sergeant", "The sergeant from the pen went back down for the rest, with Brotherhood hammers behind "
                               "him."),
        (_ADVANCE, "Thaurissan's road to Ironforge has no flood to clear it, no oil to burn its gates, no fire in its "
                   "forges and no slaves to work them. Whatever the Emperor planned for this year, it will wait."),
    ], xp=60, items=[(1710, 1), (858, 2)],
       hints=["\"Oilfist's still watching the Cauldron. Somebody should give him something better to look at.\""]),
])

talk("Overseer Oilfist", "!stage:chains.word", "What are you watching down there?", [
    ("Oilfist doesn't look away from the Cauldron. \"Slaves. Thaurissan's. Every one of the Brotherhood worked beside "
     "them once, before we walked out.\" His jaw works. \"We don't fight the Emperor's war. That's the bargain that "
     "keeps this Point standing.\"", "q_oilfist_slaves"),
    ("\"But a door's not a war. If anyone came up that cliff path in irons, the Brotherhood would have the chains off "
     "them by supper.\" He finally looks at you. \"Lookouts on the high rocks. A pen by the lift. Blackheart on the "
     "rim. I'm only telling you what's there.\"", ""),
])
talk("Overseer Oilfist", "stage:chains.rim,!stage:chains.told", "The Cauldron's chains are broken.", [
    ("Oilfist listens to the end. Then he walks to the edge of the Point and looks down at the rim for a long time, "
     "where nothing is moving. \"Huh,\" he says. It might be the most feeling you've heard from him.",
     "q_chains_told,rep:ironforge+1"),
    ("He comes back with a flask in a thorium cage and two plain ones. \"The Brotherhood remembers those who help it. "
     "That's not a saying. We keep a book.\"", ""),
])

# ================================================================== Bled Fire
quest("bledfire", 10, "main", "Bled Fire", [
    stage("word", "count:story:q_burninate_fire|resolved:137|resolved:142|resolved:144>=1", [
        ("", "The Dark Iron forges in the gorge burned hotter than any forge should."),
        ("story:q_burninate_fire", "Master Smith Burninate knew why, and spat when he said it: they'd chained a fire "
                                   "elemental between four stakes and were bleeding it into their furnaces, and building "
                                   "war golems on the heat."),
    ], hints=["\"Burninate says the Dark Iron forges burn wrong. Ask him what he means - he's been dying to tell "
              "someone.\""]),
    stage("golems", "resolved:137", [
        ("", "By a cooling forge, a war golem called Unit Seven had been ordered to crush a slave, and hadn't, and didn't "
             "know why. It was to be melted at the shift's end."),
        ("story:seven_free", "We told it it wasn't a thing. It walked off into the gorge, and took the other golem with "
                             "it - the one that was beginning to notice things too."),
        ("story:seven_melted", "We ordered it to the smelter in a Dark Iron voice. It went, and didn't stop at the edge."),
        ("story:golems_fought", "It decided to be useful. We fought them both."),
    ], xp=80, hints=["\"There's a golem by the old forge that just stands there looking at its hands. The haulers give it "
                     "a wide berth.\""]),
    stage("forge", "resolved:142", [
        ("", "At his forge in the gorge, a steamsmith was building the Mark Nine, a war golem twice his height, and "
             "fishing for an audience."),
        ("story:golem_to_emperor", "We sent him to show it to the Emperor himself."),
        ("story:golem_stalled", "The Mark Nine will not be marching anywhere."),
    ], xp=110, hints=["\"The steamsmith at the forge in the gorge has built something enormous. He wants everyone to know. "
                      "Everyone.\""]),
    stage("smoldar", "resolved:144", [
        ("", "Between four stakes, the Dark Irons kept Smoldar, a creature of living flame, and bled it into their "
             "furnaces."),
        ("story:forges_cold", "We freed it. The gorge's forges have lost their fire."),
        ("story:smoldar_sworn", "It swore an oath in the tongue of flame to leave this world alone."),
        ("story:smoldar_dead", "We put it out."),
    ], xp=140, hints=["\"Something's chained in the gorge that the Dark Irons feed their forges with. You can see it glow "
                      "from the Point at night.\""]),
    stage("told", "story:q_fire_told", [
        ("", "We told Master Smith Burninate the Dark Iron forges were burning on coal again, like anybody's."),
        ("story:smoldar_sworn", "He was quiet a long time about the oath. Then he said it was more than the Dark Irons "
                                "ever gave it."),
    ], xp=50, items=[(10562, 2)],
       hints=["\"Burninate's still glaring at the gorge forges. Somebody tell him they've gone out.\""]),
])

talk("Master Smith Burninate", "!stage:bledfire.word", "What's wrong with the Dark Iron forges?", [
    ("\"They burn WRONG.\" Burninate jabs his tongs at the gorge. \"No coal burns that colour. They've got a fire "
     "elemental down there, chained between four stakes, and they bleed it into the furnaces like a cow.\" He spits "
     "into his own forge, which hisses. \"Disgraceful smithing.\"", "q_burninate_fire"),
    ("\"And what do they forge on stolen fire? War golems. A steamsmith down there's building one the size of a house. "
     "Cut off the fire, and the golems are scrap.\"", ""),
])
talk("Master Smith Burninate", "stage:bledfire.smoldar,!stage:bledfire.told", "The Dark Iron forges have lost their fire.", [
    ("Burninate looks down into the gorge, at forges glowing an ordinary sullen orange, and grunts - the rare sound "
     "of approval. \"Coal. Like honest smiths.\" He turns a bar in his own fire. \"Let them see how they like it.\"",
     "q_fire_told,rep:ironforge+1"),
    ("He hands you two heavy iron casings. \"Smokepowder. Brotherhood make. Not as good as stolen fire. Honest, "
     "though.\"", ""),
])

# ================================================================== Firewatch
quest("firewatch", 10, "side", "Firewatch", [
    stage("word", "count:story:q_evonice_lights|resolved:134|resolved:140|resolved:146>=1", [
        ("", "On Firewatch Ridge, the Twilight's Hammer preached the end of the world, and were recruiting for it."),
        ("story:q_evonice_lights", "Evonice Sootsmoker had watched their lights on the ridge every night for a month, "
                                   "and seen a boy go up the path in a robe much too big for him."),
    ], hints=["\"Evonice says there are lights on Firewatch at night. And singing. She'd rather it was just the "
              "lights.\""]),
    stage("geomancers", "resolved:146",
          "Twilight geomancers worked the slopes below the ridge, cracking the rock to let the fire up. They crack no "
          "more.",
          xp=60, hints=["\"Twilight mages on the slopes, working the stone. The ground near them's warm to the touch.\""]),
    stage("boy", "resolved:140", [
        ("", "Under Firewatch Ridge, a farm boy in a Twilight robe much too big for him was praying to a lumpy clay "
             "idol."),
        ("found:letter_home", "We'd found a letter from his mother."),
        ("story:idolater_home", "He went home to Redridge."),
        ("story:idolater_fought", "He went for us, terrified, and that was the end of it."),
    ], xp=70, hints=["\"There's a lad on his own below the ridge, praying at a little shrine. He looks about fifteen. He "
                     "looks lost.\""]),
    stage("highlord", "resolved:134", [
        ("", "On Firewatch Ridge, a Twilight highlord with burning eyes preached the end of the world to two followers."),
        ("story:magni_ritual_known", "He already knew our faces, from the Forlorn Cavern."),
        ("story:highlord_disgraced", "His own followers turned on him, and he ran."),
        ("story:highlord_dead", "We ended his sermon for good."),
    ], xp=120, hints=["\"The preacher on the ridge has a date for the end of the world. It keeps moving.\""]),
    stage("told", "story:q_firewatch_told", [
        ("", "We told Evonice Sootsmoker the ridge would be dark tonight."),
        ("story:idolater_home", "She wished the boy a long walk home and a short scolding at the end of it."),
    ], xp=40, items=[(1712, 1)],
       hints=["\"Evonice is still watching the ridge at night.\""]),
])

talk("Evonice Sootsmoker", "!stage:firewatch.word", "What do you see on the ridge at night?", [
    ("\"Lights. Every night this month.\" Evonice coughs, and points up at Firewatch. \"And singing - I'd rather it "
     "was only the lights. Twilight's Hammer. The end of the world, they say, and they mean to be there to watch it.\"",
     "q_evonice_lights"),
    ("\"Last week a boy went up the path. Fifteen, maybe. Robe dragging in the ash behind him.\" She looks away. \"I "
     "should have shouted something. I didn't know what to shout.\"", ""),
])
talk("Evonice Sootsmoker", "stage:firewatch.highlord,!stage:firewatch.told", "Firewatch Ridge will be dark tonight.", [
    ("Evonice looks up at the ridge, and back at you, and laughs, and coughs. \"Dark. Good. Nothing but ash and stars "
     "up there.\" She wipes her eyes, which may be the ash.", "q_firewatch_told,lean+1"),
    ("She pushes a scroll across the counter - priest's work, sealed in wax. \"Spirit Guardians. A pilgrim paid me in "
     "it once. I've no use for guardians. I've got the ash.\"", ""),
])

# ================================================================== The Glass Keeper
quest("keeper", 10, "side", "The Glass Keeper", [
    stage("word", "count:story:q_dorius_expedition|resolved:136|resolved:138>=1", [
        ("", "The Explorers' League once dug in the Searing Gorge, before the Dark Irons came back."),
        ("story:q_dorius_expedition", "Dorius Stonetender knew the story: an expedition went down into a ruin under the "
                                      "gorge wall, with a golem of black glass they'd built to guard the way. Nobody "
                                      "came back up. Lately, Dark Iron geologists had been tapping the rock beside it."),
    ], hints=["\"Dorius knows about the League's old dig in the gorge. Ask him. Bring a chair.\""]),
    stage("camp", "resolved:136", [
        ("", "At their camp, Dark Iron geologists were tapping at a seam, looking for thorium, and had struck something "
             "they didn't understand."),
        ("story:geologists_gone", "They moved their camp, and the seam they were tapping was left alone."),
    ], xp=70, hints=["\"The Dark Iron geologists have a camp on the gorge floor, all stakes and string. They've been "
                     "hammering at one spot for a week.\""]),
    stage("obsidion", "resolved:138", [
        ("", "At the end of the ruined dig, Obsidion - a golem of black glass - still guarded an expedition that came back "
             "and never left again."),
        ("story:obsidion_rests", "We told it the watch was over. It knelt down among their bones."),
        ("story:obsidion_relieved", "The expedition's own rune relieved it. It walked away up the gorge."),
        ("story:obsidion_passed,!story:obsidion_rests,!story:obsidion_relieved", "We walked past it as if we belonged "
                                                                                 "there. It let us."),
        ("story:obsidion_broken", "We broke it."),
    ], xp=90, hints=["\"There's a glass golem at the end of the old League dig. Still guarding. Nothing's told it to "
                     "stop.\""]),
    stage("told", "story:q_keeper_told", [
        ("", "We told Dorius Stonetender what had become of the League's expedition. He wrote their names in his book."),
        ("story:watcher_heard_keeper", "In Ironforge, the League's own guardian heard of the black-glass keeper, and "
                                       "understood."),
    ], xp=40, items=[(955, 2)],
       hints=["\"Dorius is still asking after the old expedition.\""]),
])

talk("Dorius Stonetender", "!stage:keeper.word", "Did the League ever dig here?", [
    ("\"Once.\" Dorius sets down his chisel. \"Before the Dark Irons came back to the gorge. An expedition went down into "
     "a ruin under the wall - and they built a golem of black glass to stand at the door while they worked. Obsidion, "
     "they called it.\"", "q_dorius_expedition"),
    ("\"Nobody came back up. The golem's still there, they say. Still guarding.\" He frowns down at the gorge floor. "
     "\"And now the Dark Irons have geologists hammering at the rock right beside it. I don't like that at all.\"", ""),
])
talk("Dorius Stonetender", "stage:keeper.obsidion,!stage:keeper.told", "I found the League's expedition.", [
    ("Dorius listens without a word, and then opens his notebook to a clean page and asks you for their names, if you "
     "saw any. He writes down every one you can give him, slowly, in his best hand.", "q_keeper_told,rep:explorers+1"),
    ("He gives you two scrolls from the League's kit. \"Cure Wounds. Somebody should have had these, down there.\"",
     ""),
])

# ================================================================== The Squire's Knight
quest("squire", 10, "side", "The Squire's Knight", [
    stage("word", "count:story:q_maltrake_knight|resolved:131|resolved:141>=1", [
        ("", "Things go down into the Searing Gorge and don't come back up."),
        ("story:q_maltrake_knight", "Squire Maltrake's knight, Sir Aldric Coldwater, went down a month ago after the "
                                    "Dark Irons, and left his squire his shield to polish."),
    ], hints=["\"The squire at the Point polishes the same shield every day. Ask him whose it is. Gently.\""]),
    stage("spiders", "resolved:131",
          "Lava spiders hunted the ledges below the Point. Among their webs, we found a knight's spur.",
          xp=40, hints=["\"Lava spiders on the ledges under the Point. Anything that falls off the path, they get.\""]),
    stage("rekktilac", "resolved:141",
          "In the deep webs, Rekk'tilac, the great spider of the gorge, had made her lair. Sir Aldric Coldwater was "
          "there, and had been for a month, with his sword still in his hand and a great many dead spiders round him.",
          xp=70, hints=["\"There's a spider in the gorge the size of a wagon. The Dark Irons won't go near her. Nobody "
                        "knows what's in her webs.\""]),
    stage("told", "story:q_squire_told",
          "We brought Squire Maltrake his knight's sword. He hung it above the shield, and stopped waiting.",
          xp=30, items=[(118, 2)],
          hints=["\"Maltrake's still waiting for his knight.\""]),
])

talk("Squire Maltrake", "!stage:squire.word", "Who was your knight?", [
    ("\"IS. Who is.\" Maltrake straightens. \"Sir Aldric Coldwater. He went down into the gorge a month ago, after the "
     "Dark Irons. Told me to keep his shield polished till he got back.\" He holds it up. You can see your face in it.",
     "q_maltrake_knight"),
    ("\"He went down by the ledges, under the Point. The Brotherhood say there are spiders down there. Big ones.\" He "
     "starts polishing again. \"He's Sir Aldric. He'll be fine.\"", ""),
])
talk("Squire Maltrake", "stage:squire.rekktilac,!stage:squire.told", "I found Sir Aldric.", [
    ("You hold out the sword. Maltrake looks at it for a long time without taking it. Then he does, carefully, the way "
     "you'd hold something that was still warm. \"...How many spiders?\" You tell him. He nods. \"That sounds like "
     "him.\"", "q_squire_told"),
    ("He hangs the sword above the shield, and gives you two draughts from the knight's kit. \"He'd want them used. "
     "He hated waste.\"", ""),
])

# ================================================================== Ore and Ash
quest("orehaul", 10, "side", "Ore and Ash", [
    stage("word", "count:story:q_scrange_haul|resolved:130|resolved:139>=1", [
        ("", "The Thorium Brotherhood hauls its ore up from the gorge on its own backs."),
        ("story:q_scrange_haul", "Taskmaster Scrange was short of haulers, and the ones he had wouldn't go near the "
                                 "glassweb spiders' rocks, or the incendosaurs' slope, any more."),
    ], hints=["\"Scrange is short of haulers again. Ask him why. Bring a strong back.\""]),
    stage("webs", "resolved:130",
          "Glassweb spiders strung the rocks by the ore path with webs like spun glass. The path is clear.",
          xp=30, hints=["\"The rocks by the ore path are strung with glassweb. Pretty. Sharp. Full of spiders.\""]),
    stage("incendosaurs", "resolved:139",
          "Incendosaurs basked on the hot slope the haulers had to cross. They bask somewhere else now, or nowhere.",
          xp=30, hints=["\"Fire lizards on the hot slope. They spit. The haulers have stopped going that way.\""]),
    stage("told", "story:q_haul_told",
          "We told Taskmaster Scrange the ore path was clear. He had his haulers back on it by noon.",
          xp=20, items=[(2287, 3)],
          hints=["\"Scrange still can't get anyone down the ore path.\""]),
])

talk("Taskmaster Scrange", "!stage:orehaul.word", "Why are you short of haulers?", [
    ("\"Because the ore path goes past the glassweb rocks, and then over the hot slope where the incendosaurs bask.\" "
     "Scrange counts on his fingers. \"Two haulers webbed last week. One spat on. None of them want to go back down. I "
     "can't blame them, and I do anyway.\"", "q_scrange_haul"),
])
talk("Taskmaster Scrange", "stage:orehaul.incendosaurs,!stage:orehaul.told", "The ore path is clear.", [
    ("Scrange goes and looks for himself, which takes him some time. When he comes back he's already shouting names. "
     "\"Path's clear! Sacks on! MOVE!\" He stops long enough to nod at you. \"You'll do.\"", "q_haul_told"),
    ("He tosses you a parcel of hauler's rations. \"Standard issue. Don't tell the others you didn't haul anything.\"",
     ""),
])
