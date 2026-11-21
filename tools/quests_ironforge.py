"""SPOILERS. Ironforge's quests (the framework: tools/quests.py). XP here: 360 of the city's 1800 - its encounters pay
the other 1440 (tools/ironforge.py).

  The Crown of Ironforge (main)   the regent on the High Seat: her soldiers in the halls, her forger in the Vault, the
                                  loyalists who mean to kill her - and her
  The Stone King (main)           how Magni came to be diamond: the cult in the Forlorn Cavern, its ritual, its summoner
  Blades for the Regent (side)    the Great Forge worked under the whip
  Last Orders (side)              Dark Iron drunks holding the Stonefire Tavern
  Maps in the Dark (side)         somebody counting the city's guards
  The Forgotten Corner (side)     Gnomeregan's refugees in Tinker Town
  The Guardian Wakes (side)       the League's earthen guardian, off its plinth
  The Inside Man (side)           thieves in the Vault, and the door they didn't have to force

These replace the Ironforge parts of story.py's old threads (the Crown, the king's waking, and the city's scenes of the
Doors, the Twilight's Hammer, the Exiles, the Advance and the Drums - the rest of each thread stays there). Every stage
can also be reached by playing the city as it comes; the quest-givers and finds add what the party knows.
"""
from quests import quest, stage, talk

_COUNCIL = "story:moira_council,story:loyalists_stand_down,!story:regent_gone"

# ================================================================== The Crown of Ironforge
quest("crown", 4, "main", "The Crown of Ironforge", [
    stage("regency", "count:story:q_redstone_regency|resolved:150|resolved:152|resolved:160|resolved:163>=1", [
        ("", "In Ironforge, Moira Thaurissan - Magni's daughter, a Dark Iron by marriage and by blood - held the High "
             "Seat as regent, while her father stood turned to diamond behind the throne, and Anvilrage soldiers walked "
             "the halls."),
        ("story:q_redstone_regency", "Senator Barin Redstone told us how it stood: the senate supports whoever holds "
                                     "the seat, the city wants its king, and nobody dares say so above a whisper."),
    ], hints=["\"Senator Redstone talks to strangers, they say. Somebody should tell him it's dangerous. He knows.\""]),
    stage("streets", "count:resolved:152|resolved:160|resolved:163>=1", [
        ("resolved:152", "A regency patrol in the Commons will not be stopping anyone again."),
        ("resolved:160", "The Anvilrage checkpoint is gone, and folk walk past the spot without lowering their eyes."),
        ("resolved:163", "The regent's Dark Iron ambassador, and the soldiers who walked him through the halls, are "
                         "done with making speeches."),
    ], xp=15, hints=["\"Anvilrage on every corner. A patrol in the Commons, a checkpoint by the Military Ward, and that "
                     "ambassador of hers strutting about with an escort. You can't buy bread without being looked "
                     "at.\""]),
    stage("deeds", "resolved:162", [
        ("", "In the Vault, a Dark Iron senator sat forging deeds to the Bronzebeard clan's holdings, with a new name "
             "on every one."),
        ("story:forger_exposed", "The bankers have the true deeds now, and the forgeries went in the fire."),
        ("story:copperveins_avenged", "He was also the man who sold false claims in Kharanos. The Copperveins came for "
                                      "their reckoning, and he went out by the side door."),
        ("story:forger_shamed,!story:forger_exposed", "He put down his pen - for now."),
        ("story:forger_dead", "It came to fire and steel at the ledger-desk. The senator is dead."),
    ], xp=20, hints=["\"The bankers say a Dark Iron senator's been at a desk in the Vault for a week, copying. Copying "
                     "what, nobody will tell them.\""]),
    stage("loyalists", "resolved:158", [
        ("", "In the Military Ward, a cell of Bronzebeard loyalists was planning to kill the regent."),
        ("story:loyalists_signet", "We showed them the king's own signet, and they knelt to it."),
        ("story:loyalists_stand_down,!story:moira_murdered", "They stood down, to wait for the clans."),
        ("story:moira_murdered", "We left them to their plan, and they carried it out. Moira Thaurissan was killed at "
                                 "her evening audience; the loyalists hold the High Seat."),
        ("story:loyalists_dead", "It came to a fight in the Military Ward. The loyalist cell is no more."),
    ], xp=25, hints=["\"There's a corner of the Military Ward where the old Mountaineers drink and go quiet when you walk "
                     "in. Stormpike blue, all of them. Planning something.\""]),
    stage("seat", "count:resolved:150|story:moira_murdered>=1", [
        ("resolved:150", "We stood before Moira Thaurissan on the High Seat."),
        ("story:magni_hope", "We laid a shard of the king's diamond before her. Magni is alive in there, and Moira means "
                             "to find the way to bring him back."),
        ("story:moira_council", "She agreed to call the clans - Bronzebeard, Wildhammer and her own Dark Irons - to rule "
                                "together, as a council."),
        ("story:moira_dead", "We killed the regent on her own throne. Ironforge's High Seat stands empty."),
        (_COUNCIL, "The clans came. Muradin Bronzebeard and Falstad Wildhammer sit beside Moira now: the Council of Three "
                   "Hammers rules Ironforge."),
    ], xp=40, hints=["\"The regent gives audience in the throne room. Anyone may ask. Nobody does - not twice.\""]),
    stage("after", "story:q_redstone_after", [
        ("", "We told Senator Barin Redstone how the High Seat stands now."),
        ("story:envoy_recalled", "In Stormwind, the regent's envoy to Lady Prestor turned for home without a treaty."),
        ("story:refugees_home", "The mountaineers who fled the regency to Stormwind have gone home."),
    ], xp=20, items=[(858, 1)],
       hints=["\"Redstone's asking after whoever was in the throne room. The senate wants to know which way to bow.\""]),
])

talk("Senator Barin Redstone", "!stage:crown.regency", "Who really rules Ironforge?", [
    ("Redstone glances at the nearest Anvilrage before he answers, and keeps his voice level. \"The regent. Moira "
     "Thaurissan. Magni's daughter - and Dagran Thaurissan's widow, which is the part nobody forgets.\"",
     "q_redstone_regency"),
    ("\"Her soldiers on every corner, her ambassador in the halls, her senators in our Vault. And her father, turned "
     "to diamond, behind the throne she sits on.\" He straightens his robe. \"The senate supports whoever holds the "
     "seat. That's the senate's whole trouble. Some of us remember the king.\"", ""),
])
talk("Senator Barin Redstone", "stage:crown.seat,!stage:crown.after," + _COUNCIL, "The clans are coming to the High Seat.", [
    ("Redstone has to sit down. \"A council. Bronzebeard, Wildhammer and Thaurissan, at one table.\" He laughs, "
     "helplessly. \"Three hundred years the senate's tried that. You did it in a week.\"", "q_redstone_after"),
    ("He presses a potion on you from his own cabinet. \"The senate's thanks. Unofficially. Officially we'll take the "
     "credit.\"", ""),
])
talk("Senator Barin Redstone", "stage:crown.seat,!stage:crown.after,story:regent_gone", "The regent is gone.", [
    ("Redstone listens with his eyes closed. \"Gone,\" he says. \"And the Dark Irons will want to know who did it, and "
     "the senate will want to know who sits next, and I'll be in the middle, as ever.\"", "q_redstone_after"),
    ("He presses a potion on you from his own cabinet. \"Take it. When Thaurissan sends someone to ask, you'll want "
     "it.\"", ""),
])
talk("Senator Barin Redstone", "stage:crown.seat,!stage:crown.after,!story:regent_gone,!story:moira_council",
     "I've spoken with the regent.", [
    ("You tell him. Redstone hears it all with his hands folded. \"Then she sits there still. Watching, and being "
     "watched.\" He sighs. \"It's something, to have looked her in the eye. Most of the senate can't manage it.\"",
     "q_redstone_after"),
    ("He presses a potion on you from his own cabinet. \"For whatever comes next. Something always does.\"", ""),
])

# ================================================================== The Stone King
quest("stoneking", 4, "main", "The Stone King", [
    stage("word", "count:story:q_archesonus_stone|found:ritual_page|resolved:154>=1", [
        ("", "King Magni Bronzebeard was turned to diamond at the heart of the Great Forge. Half the city called it a "
             "curse, and the hungriest called it a sign."),
        ("story:q_archesonus_stone", "Royal Historian Archesonus said the histories have a word for a king turned to "
                                     "stone at an hour of somebody's choosing, and the word isn't 'sign'."),
    ], hints=["\"Archesonus has a theory about the king. Archesonus has a theory about everything, but this one he "
              "won't say out loud.\""]),
    stage("page", "count:found:ritual_page|resolved:154>=1", [
        ("found:ritual_page", "We found a page of a ritual - the binding of stone - with the king's name on it, in a "
                              "cultist's hand."),
        ("!found:ritual_page", "Whoever had done it, they were still in the city, and they were preaching."),
    ], xp=5, hints=["\"The Forlorn Cavern lot drop their papers everywhere. Wrapped my fish in one. Gave me "
                    "nightmares.\""]),
    stage("sermon", "resolved:154", [
        ("", "In the Forlorn Cavern, a Twilight preacher told the hungry that the king's turning to stone was a sign "
             "from the deep."),
        ("story:cult_doubted", "We named it a ritual, in front of his crowd. They stopped filling his bowl."),
        ("story:preacher_mocked", "We laughed him off his crate."),
        ("story:magni_ritual_known", "We read out the cult's own ritual: the king was turned to stone by their hands, at "
                                     "the Great Forge, at an hour they chose. The crowd chased them out of the cavern."),
        ("story:preacher_dead", "It came to blows in the cavern. The preacher is dead."),
    ], xp=25, hints=["\"There's a preacher in the Forlorn Cavern feeding folk soup and telling them the king's a sign. "
                     "The soup's good. The sermon isn't.\""]),
    stage("hall", "resolved:159",
          "In the Hall of Mysteries, under the priests' own roof, a Twilight shadowmage was calling things out of the "
          "void. He won't be calling any more.",
          xp=20, hints=["\"The priests in the Hall of Mysteries have locked the side chapel. Something in there hums at "
                        "night, and it isn't a hymn.\""]),
    stage("told", "story:q_archesonus_told", [
        ("", "We told Archesonus what the cult had done. He wrote it down for the histories, word for word."),
        ("story:magni_ritual_known", "The cult's own ritual says how the king was bound - and so, how he might be "
                                     "unbound."),
        ("story:magni_restored", "The priests of the vigil worked the ritual backwards for three days and nights. King "
                                 "Magni Bronzebeard is flesh again, and stands behind the High Seat."),
        ("story:magni_restored,story:moira_council", "He did not take the throne back. He took the fourth chair at his "
                                                     "daughter's council, and said it was the best seat in the house."),
    ], xp=20, items=[(955, 2)],
       hints=["\"Archesonus is asking everyone if they've been down to the Forlorn Cavern. He wants it for the "
              "histories. He wants everything for the histories.\""]),
])

talk("Royal Historian Archesonus", "!stage:stoneking.word", "What happened to the king?", [
    ("For once, Archesonus doesn't reach for a book. \"The histories have three kings turned to stone. Two were "
     "curses, laid by enemies, at an hour of the enemy's choosing. The third was a fable.\" He looks towards the Great "
     "Forge. \"None of them was a sign.\"", "q_archesonus_stone"),
    ("\"The Forlorn Cavern has a preacher who says otherwise. Folk who've lost a king like to be told it was meant. "
     "I would very much like to know who taught him his sermon.\"", ""),
])
talk("Royal Historian Archesonus", "stage:stoneking.hall,!stage:stoneking.told", "The cult in the Forlorn Cavern did it.", [
    ("Archesonus listens without interrupting, which is a first. Then he opens a fresh book, dips his pen, and says, "
     "\"Again. Slowly. From the beginning.\" You tell it slowly. He writes every word.", "q_archesonus_told"),
    ("When it's done he presses two scrolls on you from the archive's cabinet. \"Cure Wounds. The archive keeps them "
     "for the scholars, who are always cutting themselves on vellum. You've earned them more.\"", ""),
])

# ================================================================== Blades for the Regent
quest("blades", 4, "side", "Blades for the Regent", [
    stage("word", "count:story:q_dolman_blades|resolved:151>=1", [
        ("", "The Great Forge of Ironforge was working day and night for the regency."),
        ("story:q_dolman_blades", "Dolman Steelfury told us whose: a thousand blades for the regent, forged by "
                                  "Ironforge's own master smiths under an Anvilrage whip."),
    ], hints=["\"Dolman Steelfury's in a black mood. Something about the Forge. Ask him if you like being shouted at.\""]),
    stage("forge", "resolved:151", [
        ("", "At the Great Forge, an Anvilrage overseer drove the city's smiths to make blades for the regent - and the "
             "smiths were slowing down on purpose."),
        ("story:forge_fair", "He gave them fair wages and put the whip away."),
        ("story:forge_guild_rises", "We raised the forgemasters' old guild hammer, and forty smiths turned to face him. "
                                    "He left."),
        ("story:forge_smiths_grin", "We showed him how an Ironforge smith works iron. The smiths haven't stopped "
                                    "grinning."),
        ("story:forge_overseer_dead", "The overseer died among his own anvils."),
    ], xp=20, hints=["\"Hear the Forge? That's not the old rhythm. That's a whip's rhythm.\""]),
    stage("told", "story:q_dolman_told",
          "Dolman Steelfury heard the Great Forge was Ironforge's again, and hung a sign in his window: NO SALES TO "
          "ANVILRAGE.",
          xp=10, hints=["\"Dolman wants a word with whoever went down to the Forge.\""]),
])

talk("Dolman Steelfury", "!stage:blades.word", "Business good?", [
    ("\"Business?\" Dolman slams an axe down on the counter. \"The Great Forge is making a thousand blades for the "
     "regent. Ironforge's own master smiths, under an Anvilrage whip, making swords for Dark Irons.\"",
     "q_dolman_blades"),
    ("\"And they're doing it badly, bless them - slow as they dare. But an overseer can count, and one day he'll count "
     "right.\"", ""),
])
talk("Dolman Steelfury", "stage:blades.forge,!stage:blades.told", "The Great Forge answers to the smiths again.", [
    ("Dolman stares at you, then strides to his window and listens. The hammers below have found their old rhythm. "
     "He takes a board, writes on it in great square letters, and hangs it in the window: NO SALES TO ANVILRAGE.",
     "q_dolman_told"),
    ("\"There. Let them ban THAT.\"", ""),
])

# ================================================================== Last Orders
quest("stonefire", 4, "side", "Last Orders", [
    stage("word", "count:story:q_bruuk_drunks|resolved:161>=1", [
        ("", "Three Dark Iron drunks had the Stonefire Tavern to themselves."),
        ("story:q_bruuk_drunks", "Bruuk Barleybeard said they'd been there since noon, hadn't paid a copper, and called "
                                 "it the regent's due."),
    ], hints=["\"Don't go in the Stonefire. Three Dark Irons in there, wrecking the place. Bruuk's at his wits' end.\""]),
    stage("brawl", "resolved:161", [
        ("story:stonefire_sang", "We sang them the Grim Guzzler's song from home. They paid their tab and left in "
                                 "tears."),
        ("story:stonefire_paid", "They paid their tab and left, grumbling."),
        ("story:stonefire_brawl", "The Stonefire got its brawl."),
    ], xp=15, hints=["\"The Dark Irons in the Stonefire are on their fourth barrel. Somebody ought to stop them before "
                     "the fifth.\""]),
    stage("told", "story:q_bruuk_told", "Bruuk Barleybeard poured us a drink on the house, and then another, and then "
                                        "stopped counting.",
          xp=10, items=[(2287, 2)],
          hints=["\"Bruuk wants to stand a round for whoever cleared his tavern.\""]),
])

talk("Bruuk Barleybeard", "!stage:stonefire.word", "Quiet in here.", [
    ("\"Quiet? It's quiet because nobody'll come in.\" Bruuk jerks his head at the back room, where something breaks. "
     "\"Three Dark Irons. Since noon. Haven't paid a copper - say it's the regent's due.\"", "q_bruuk_drunks"),
    ("\"I'd throw them out, but they'd come back with Anvilrage, and then I'd have no tavern at all.\"", ""),
])
talk("Bruuk Barleybeard", "stage:stonefire.brawl,!stage:stonefire.told", "Your tavern's your own again.", [
    ("Bruuk looks round the Stonefire - the righted tables, the swept floor, the regulars drifting back in - and "
     "pours you a drink. Then another. \"On the house,\" he says, and then stops saying it, and just pours.",
     "q_bruuk_told"),
    ("When you leave, he wraps you something from the kitchen. \"For the road. The Stonefire looks after its own.\"",
     ""),
])

# ================================================================== Maps in the Dark
quest("spies", 4, "side", "Maps in the Dark", [
    stage("word", "count:story:q_gryth_counted|found:cipher_key|resolved:153>=1", [
        ("", "Somebody in Ironforge was taking an interest in its defences."),
        ("story:q_gryth_counted", "Gryth Thurden, the gryphon master, had seen a stranger counting the Gates' guards "
                                  "from the gryphon roost, and writing it down."),
        ("found:cipher_key", "We found a cipher key - a Horde cipher, of all things, in the middle of Ironforge."),
    ], hints=["\"Gryth at the roost's been jumpy all week. Says the gryphons don't like someone. Gryphons are good "
              "judges.\""]),
    stage("tunnel", "resolved:153", [
        ("", "In a side-tunnel off the Deeprun Tram, a Forsaken and an orc were drawing maps of Ironforge's guard "
             "posts."),
        ("story:spies_cipher", "We read their own cipher back to them. They burned everything and went home."),
        ("story:spies_gone,!story:spies_cipher", "Their maps never reached Orgrimmar."),
    ], xp=20, hints=["\"The tram workers say there's a light in one of the side-tunnels at night. Nobody's working "
                     "there.\""]),
    stage("told", "story:q_gryth_told", "We told Gryth Thurden what the counting was for. The gryphons were right.",
          xp=10, hints=["\"Gryth's still asking about the stranger at the roost.\""]),
])

talk("Gryth Thurden", "!stage:spies.word", "What's got the birds upset?", [
    ("\"A stranger.\" Gryth runs a hand down a gryphon's neck, and it settles. \"Hooded. Came up to the roost three "
     "evenings running, and stood at the rail counting the guards at the Gates. Wrote it down. Then went down - not "
     "out. Down, towards the tram.\"", "q_gryth_counted"),
    ("\"The birds hissed at him every time. They never hiss at a dwarf. Whatever's under that hood, it isn't one of "
     "ours.\"", ""),
])
talk("Gryth Thurden", "stage:spies.tunnel,!stage:spies.told", "Your stranger was a Horde spy.", [
    ("Gryth goes still. \"Horde. In the tunnels. Under our feet.\" The nearest gryphon clacks its beak, and Gryth "
     "laughs, short and grim. \"Aye, I know. You told me. I should listen to you more.\"", "q_gryth_told"),
])

# ================================================================== The Forgotten Corner
quest("tinker", 4, "side", "The Forgotten Corner", [
    stage("word", "count:story:q_castpipe_corner|resolved:155>=1", [
        ("", "Gnomeregan's survivors had found a corner of Ironforge to live in."),
        ("story:q_castpipe_corner", "Master Mechanic Castpipe told us not all of them had found it: the sickest were "
                                    "picking through a scrap heap at the end of Tinker Town, and nobody went down "
                                    "there."),
    ], hints=["\"Castpipe's always on about the scrap-heap gnomes. The sick ones. Nobody else will be.\""]),
    stage("refugees", "resolved:155", [
        ("", "In Tinker Town, refugees in breathing-masks were picking through scrap, forgotten by everyone, "
             "Mekkatorque included."),
        ("story:fimble_in_tinkertown", "Fimble's folk had made it there. He vouched for us."),
        ("story:refugees_promised", "We promised to speak to Mekkatorque for them."),
        ("story:refugees_healed", "We gave them a jar of real Gnomeregan salve."),
        ("story:refugees_hired", "We sent them to Lotwil Veriatus in the Badlands, who has his golem back and more "
                                 "work than hands."),
        ("story:refugees_fought", "It came to spanners and blood in the scrap heap."),
    ], xp=20, hints=["\"At the far end of Tinker Town there's a scrap heap, and in it there are gnomes. Bring something "
                     "for them, if you go.\""]),
    stage("mekkatorque", "story:q_mekka_told", [
        ("!story:refugees_fought", "High Tinker Mekkatorque went down to the scrap heap himself, and sat with them, and "
                                   "came back with a list."),
        ("story:refugees_fought", "High Tinker Mekkatorque heard what had happened in the scrap heap, and said nothing "
                                  "for a long time."),
    ], xp=10, hints=["\"Somebody ought to tell the High Tinker about the scrap heap. He's always so busy.\""]),
])

talk("Master Mechanic Castpipe", "!stage:tinker.word", "Everyone in Tinker Town all right?", [
    ("\"All right? Nobody's all right. But most of us have a roof.\" Castpipe points a wrench at the far end of Tinker "
     "Town. \"Not them. The ones who came out of Gnomeregan last, and sickest. They live in the scrap heap, in their "
     "breathing-masks, and pick through it for anything that still works.\"", "q_castpipe_corner"),
    ("\"The High Tinker means to see to them. He means to see to everything. He's one gnome.\"", ""),
])
talk("High Tinker Mekkatorque", "stage:tinker.refugees,!stage:tinker.mekkatorque,!story:refugees_fought",
     "Your people in the scrap heap need you.", [
    ("Mekkatorque goes quiet. \"The scrap heap,\" he says. \"I - I thought someone had seen to the scrap heap.\" He "
     "puts down his blueprints. \"Someone. That's what a leader says when he means nobody.\"", "q_mekka_told"),
    ("He goes down himself, that evening, and sits with them on the heap until late, and comes back with a list "
     "written on the back of a blueprint.", ""),
])
talk("High Tinker Mekkatorque", "stage:tinker.refugees,!stage:tinker.mekkatorque,story:refugees_fought",
     "There was a fight in the scrap heap.", [
    ("Mekkatorque hears it all, and for a long time says nothing. \"They were frightened,\" he says at last. \"And "
     "sick. And I hadn't been down there in a month.\" He takes off his spectacles and cleans them, very carefully, "
     "for no reason. \"That is mine to carry, not yours.\"", "q_mekka_told"),
])

# ================================================================== The Guardian Wakes
quest("guardian", 4, "side", "The Guardian Wakes", [
    stage("word", "count:story:q_thorius_watcher|found:titan_disc|resolved:156>=1", [
        ("", "The Hall of Explorers was closed, and the League wasn't saying why."),
        ("story:q_thorius_watcher", "Curator Thorius said why, in a whisper: the earthen guardian from Uldaman, a "
                                    "museum piece for three hundred years, stepped off its plinth the day the king was "
                                    "turned to stone."),
    ], hints=["\"The League's closed its hall. Curator Thorius looks like he's seen a ghost. A big, stone ghost.\""]),
    stage("watcher", "resolved:156", [
        ("", "At the back of the Hall of Explorers, the earthen guardian stood guard over nothing anyone could see."),
        ("story:watcher_rests", "It went back to its plinth."),
        ("story:watcher_broken", "It came to blows in the Hall. The guardian is rubble."),
    ], xp=15, hints=["\"Something heavy walks about in the Hall of Explorers at night. You can feel it through the "
                     "floor.\""]),
    stage("told", "story:q_magellas_told", [
        ("story:watcher_rests", "High Explorer Magellas wrote it all down, and reopened the Hall."),
        ("story:watcher_broken", "High Explorer Magellas wrote it all down, and had the pieces swept into a crate "
                                 "marked DO NOT OPEN."),
    ], xp=10, hints=["\"Magellas wants to hear from whoever went into the Hall. For the records.\""]),
])

talk("Curator Thorius", "!stage:guardian.word", "Why is the hall really closed?", [
    ("Thorius looks over his shoulder before answering, which in the Hall of Explorers means at a great many old "
     "things. \"The guardian. From Uldaman. Three hundred years on its plinth, dormant, and the day the king was "
     "turned to stone, it stepped down.\"", "q_thorius_watcher"),
    ("\"It hasn't hurt anybody. It just... stands there. At the back. Guarding. We don't know what. The League's word "
     "might calm it - the old keeper's word, on the plaque - if anyone could get close enough to say it.\"", ""),
])
talk("High Explorer Magellas", "stage:guardian.watcher,!stage:guardian.told", "About the guardian in your hall.", [
    ("Magellas pulls out a notebook before you've finished the sentence. \"Everything. Times, words, what it did with "
     "its hands.\" You tell him everything. He writes it all down, and underlines a good deal of it.",
     "q_magellas_told"),
    ("\"The League thanks you. The League will also be putting a second lock on that alcove.\"", ""),
])

# ================================================================== The Inside Man
quest("vault", 4, "side", "The Inside Man", [
    stage("word", "count:story:q_bailey_vault|resolved:157>=1", [
        ("", "Somebody was robbing the Vault of Ironforge."),
        ("story:q_bailey_vault", "Bailey Stonemantle swore no one could force the Vault's doors. She was right. Nobody "
                                 "had."),
    ], hints=["\"The Stonemantles have been counting the vault three times a day. The numbers keep coming out "
              "different.\""]),
    stage("robbers", "resolved:157", [
        ("", "In the vault tunnel, three Defias were halfway out with sacks over their shoulders - a sharp ringleader, "
             "and two stonemasons who had once rebuilt Stormwind and never been paid."),
        ("story:masons_heard", "We heard the masons out. They left the sacks and walked away empty-handed."),
        ("story:fendwick_named", "They gave us the inside man: Fendwick, the bank's own ledger-clerk."),
        ("story:vault_fought", "It came to knives in the vault tunnel."),
    ], xp=20, hints=["\"Stonemasons in Ironforge, with Stormwind accents. Asking about the Vault's shifts. Odd sort of "
                     "masons.\""]),
    stage("told", "story:q_bailey_told", [
        ("story:fendwick_named", "Bailey Stonemantle went very quiet when she heard Fendwick's name, and then went to "
                                 "find him."),
        ("!story:fendwick_named", "Bailey Stonemantle changed every lock in the Vault, and watched her clerks very "
                                  "closely."),
    ], xp=10, hints=["\"Bailey Stonemantle wants a word with whoever was in the vault tunnel.\""]),
])

talk("Bailey Stonemantle", "!stage:vault.word", "Is the Vault really safe?", [
    ("Bailey's mouth goes thin. \"The doors are safe. Three hundred feet of granite and a Stonemantle lock.\" She "
     "lowers her voice. \"And yet the counts are short. Gold, deeds, a box of gems - a little every week. The doors "
     "have never once been forced.\"", "q_bailey_vault"),
    ("\"Which means somebody is opening them. And I have eleven clerks, and I trust every one of them, and one of "
     "them is lying to me.\"", ""),
])
talk("Bailey Stonemantle", "stage:vault.robbers,!stage:vault.told,story:fendwick_named", "Your inside man is Fendwick.", [
    ("\"Fendwick.\" Bailey says it once, very quietly, and puts down her pen. \"Fendwick, who brings me tea. Fendwick, "
     "who I put forward for the guild.\" She stands, smooths her coat, and walks towards the clerks' office. You don't "
     "follow. You don't want to.", "q_bailey_told"),
])
talk("Bailey Stonemantle", "stage:vault.robbers,!stage:vault.told,!story:fendwick_named", "Your thieves are gone.", [
    ("Bailey hears it out. \"Opened with its own key, and the bar lifted from inside.\" She makes a note. \"Then every "
     "lock in the Vault is changed tonight, and every clerk works in pairs from now on.\" She looks at her clerks "
     "through the glass. \"One of them will slip. They always do.\"", "q_bailey_told"),
])
