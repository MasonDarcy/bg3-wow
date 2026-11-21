"""SPOILERS. Loch Modan's quests (the framework: tools/quests.py). XP here: 360 of the zone's 1800 - its encounters pay
the other 1440 (tools/lochmodan.py).

  Powder and Water (main)         the dam the engineer swears is fine: a kobold's warning, the Mountaineers, Dark Iron
                                  charges by the water
  Coal-Skins Go Home (main)       a Dark Iron smith who'd become a citizen of Ironforge, dead in the webs - and who in
                                  Thelsamar wanted him gone
  Chok'sul's Toll (side)          a digger sent up the ogres' road with the toll, and an ogre court
  Bad Debts (side)                the debt collector the buzzards found
  The Voice Under the Stones (side)  the League's carved rock, a humming circle, the troggs' seer
  The Stranded Caravan (side)     the wagons the troggs stripped on the eastern road
  The Old King (side)             the Farstriders' bears

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
"""
from quests import place, quest, stage, talk

# the hum of the standing stones, heard from the hillside before the circle is in sight (well outside its aggro range)
place("storm_hum", 0, -4979.9, -3450.4, 304.1, 18.0, "",
      "A hum on the wind, low and steady, like a bell that was struck and never stopped ringing. It comes from the "
      "south, where standing stones break the line of the hill.")

# ================================================================== Powder and Water
quest("powder", 3, "main", "Powder and Water", [
    stage("word", "count:story:q_hinderweir_mortar|resolved:31|resolved:34>=1", [
        ("", "In Loch Modan, the Stonewrought Dam holds back the whole loch, and Chief Engineer Hinderweir swore to "
             "anyone who'd listen that it was fine."),
        ("story:q_hinderweir_mortar", "It was, he admitted, except that someone had been chipping at the mortar low "
                                      "down by the water - neatly, dwarven-neatly - and putting it back."),
    ], hints=["\"Ask Hinderweir if the dam's fine. Go on. Then try to leave. I'll wait.\""]),
    stage("kobolds", "count:story:kobold_warned|resolved:31|resolved:34>=1", [
        ("", "Something had been moving by the dam at night. The hills had seen it before Thelsamar did."),
        ("story:kobold_warned", "A kobold geomancer, guarding a candle stub with his life, told us who: Dark Iron, with "
                                "boom-powder, by the big wall of water."),
        ("story:candle_gift", "We gave the kobolds a fat miner's candle of their own. As kobolds go, they think well "
                              "of us."),
        ("story:candle_maker", "We lit every dead stub on their wall at once. The kobolds may be worshipping us."),
    ], xp=20, hints=["\"The kobolds up by Ironband's dig see everything that moves at night. Pity nobody can stand to "
                     "talk to them. Pity they keep stealing candles.\""]),
    stage("orders", "count:found:dam_orders|story:q_kadrell_powder|resolved:34>=1", [
        ("story:q_kadrell_powder", "We took the kobold's word to Mountaineer Kadrell. He laughed, and then stopped "
                                   "laughing, and put a man on the dam at night."),
        ("found:dam_orders", "In a Dark Iron cache we found their orders, written out plain: charges on the dam, to be "
                             "set before the next moon."),
        ("!story:q_kadrell_powder,!found:dam_orders", "Nobody in Thelsamar believed it until they saw it."),
    ], xp=15, hints=["\"Kadrell's the one to tell, if anyone's seen anything by the dam. He'll laugh at you. Then "
                     "he'll do something about it.\"",
                     "\"The Dark Irons are clever with powder and stupid with paper. They write everything down.\""]),
    stage("dam", "resolved:34", [
        ("", "By the water, two Dark Irons were packing powder into iron casings stamped with the anvil of Thaurissan."),
        ("story:dam_bluffed", "We told them the Emperor was cross with them. They believed it, and ran."),
        ("story:dam_fuses", "While they argued, we took every fuse cord out of their crate. They went home to explain "
                            "it to their masters."),
        ("story:dam_wet", "Their fuses were soaked through. They blamed each other all the way home."),
        ("story:dam_exposed", "We showed them their own orders with the Mountaineers' seal across them. They ran as if "
                              "the whole Watch were behind them."),
        ("story:saboteurs_dead", "We cut them down beside their own crate."),
        ("story:dam_saved", "The charges were never set. The dam stands."),
    ], xp=40, hints=["\"Somebody's been seen on the shore by the dam, after dark. Short, broad, and nobody we know.\""]),
    stage("told", "story:q_dam_told", [
        ("", "We told Chief Engineer Hinderweir how close it had come. He sat down on the spot."),
        ("story:q_dam_told", "The engineers repacked the Dark Iron powder into something a person can throw, and gave "
                             "it to us. It seemed only fair."),
    ], xp=25, items=[(10562, 2)],
       hints=["\"Hinderweir's checking the cracks six times a day now. Somebody ought to tell him what was in that "
              "crate, so he can check them seven.\""]),
])

talk("Chief Engineer Hinderweir VII", "!stage:powder.word", "Has anything odd happened at the dam?", [
    ("\"Odd? No. Nothing odd. The dam is FINE.\" Hinderweir looks over his shoulder at it, as if it might contradict "
     "him. \"Well. My cracks have been... tidied. Low down, by the water. Someone's been chipping out the mortar and "
     "packing it back in. Neat work. Dwarven work.\"", "q_hinderweir_mortar"),
    ("\"I've told the Mountaineers. Kadrell says it's the frost. It is NOT the frost. I know my mortar.\" He wipes his "
     "hands on his coat, which doesn't help either of them. \"It's fine. It's FINE. But if you're going down that way "
     "after dark - look.\"", ""),
])
talk("Mountaineer Kadrell", "stage:powder.kobolds,!stage:powder.orders,story:kobold_warned",
     "A kobold told me there's Dark Iron powder by the dam.", [
    ("Kadrell laughs so hard his moustache shakes. \"A KOBOLD. Told you. Did it want a candle for it?\" Then he stops "
     "laughing, and looks out of the window at the dam for a long time. \"...Hinderweir's been on at me about his "
     "mortar for a month.\"", "q_kadrell_powder"),
    ("\"I'll put a man on the dam at night. And if you go down there, go careful - and if you find anything written "
     "down, bring it here and I'll stamp it. Nothing frightens a Dark Iron like finding out the Mountaineers already "
     "know.\"", ""),
])
talk("Chief Engineer Hinderweir VII", "stage:powder.dam,!stage:powder.told", "Your dam was nearly blown up.", [
    ("You tell him about the crate, and the anvil stamp, and the casings. Hinderweir listens to every word, then sits "
     "down on the ground, quite suddenly, as if his knees had been told something first. \"It's fine,\" he says, very "
     "quietly. \"It's fine. It's fine.\"", ""),
    ("After a while he gets up, brushes himself off, and goes and fetches something from the engineers' store. \"The "
     "powder from that crate. My lads repacked it into something you can throw.\" He presses it on you. \"Better in "
     "your hands than theirs. Better a long way from my dam.\"", "q_dam_told"),
])

# ================================================================== Coal-Skins Go Home
quest("coalskins", 3, "main", "Coal-Skins Go Home", [
    stage("missing", "count:story:q_vidra_ketil|found:coalskin_pamphlet|resolved:41>=1", [
        ("", "Not everyone in Thelsamar was glad of every neighbour."),
        ("story:q_vidra_ketil", "Ketil Ashvein, a smith, had stopped coming to the inn for his supper. He'd been a Dark "
                                "Iron once, and was a citizen of Ironforge now, with the brand to prove it; some of "
                                "the regulars had never let him forget the first."),
    ], hints=["\"Vidra at the inn's been asking after one of her regulars. The quiet one in the corner.\""]),
    stage("pamphlets", "count:found:coalskin_pamphlet|resolved:41>=1", [
        ("found:coalskin_pamphlet", "In the pines we found a militia crate under a tarp: a crossbow, red-fletched bolts "
                                    "with one missing, and pamphlets, printed badly and often - THELSAMAR FOR "
                                    "BRONZEBEARDS. COAL-SKINS GO HOME."),
        ("!found:coalskin_pamphlet", "Somebody in Thelsamar had a crossbow, and a reason."),
    ], xp=15, hints=["\"There's a lot of talk on the green about 'Bronzebeard's Thelsamar'. Mostly from people who "
                     "couldn't tell you who Bronzebeard is. They drill in the woods with crossbows, I hear.\""]),
    stage("webs", "resolved:41", [
        ("", "We found Ketil Ashvein in the woods, under a spider's web. The spiders hadn't killed him."),
        ("story:exile_carried", "We carried him out, to be buried as what he'd chosen to be: one of Ironforge's."),
        ("story:shooter_known", "The bolt in his back was fletched in red, the same red as the bolts in the militia's "
                                "crate."),
        ("story:web_fought", "We had to cut our way to him through the lurkers."),
    ], xp=35, hints=["\"The lurkers in the pines north of the road have been fat and slow this week. That's never good "
                     "news for somebody.\""]),
    stage("verdict", "story:q_ketil_verdict", [
        ("story:ketil_justice", "Magistrate Bluntnose turned out the Thelsamar 'militia' - six of them, and one crossbow "
                                "short a bolt. Its owner went to Ironforge in irons, and the pamphlets went in the "
                                "fire."),
        ("story:ketil_buried_here", "Ketil Ashvein was buried in Thelsamar's own yard, by the green, where everyone who "
                                    "printed a pamphlet has to walk past him every day."),
        ("story:ketil_sent_home", "Ketil Ashvein went home to Ironforge with a Mountaineer's honour guard, a citizen "
                                  "buried among citizens."),
    ], xp=30, items=[(1180, 1)],
       hints=["\"The Magistrate's heard there's been a death in the woods. He's asking who brought the body in.\""]),
])

talk("Vidra Hearthstove", "!stage:coalskins.missing", "Your regulars all present tonight?", [
    ("Vidra glances at the corner table, which is empty, and keeps her voice down. \"All but one. Ketil. Smith. Paid "
     "for his ale, said thank you, sat in the corner and bothered nobody.\" She polishes a mug that's already clean. "
     "\"Three nights now. Ketil never missed a supper in his life.\"", "q_vidra_ketil"),
    ("\"He was Dark Iron, once. Came over the mountains with a bag of tools and a letter, and Ironforge gave him a "
     "brand on his hand and a house here. Some of the regulars never forgave him the first part.\" She sets the mug "
     "down, hard. \"Said so, loudly, at my bar. I threw them out. Maybe I shouldn't have. Maybe they went looking for "
     "him.\"", ""),
])
talk("Magistrate Bluntnose", "stage:coalskins.webs,!stage:coalskins.verdict", "Ketil Ashvein was murdered.", [
    ("Bluntnose hears you out without a word. \"Ketil Ashvein. Ironforge citizen, stamped and sealed. I signed his "
     "papers myself.\" He rubs his face. \"And somebody in my town put a bolt in his back for it. What would you have "
     "me do?\"", ""),
], [
    ("The bolt matches a militia crate in the woods. Find whose crossbow it is.", "found:coalskin_pamphlet",
     "\"The militia.\" Bluntnose says it like a curse. \"Six fools who drill on the green on rest-days and print "
     "pamphlets.\" He's already reaching for his coat. \"Every crossbow they own, on my table, by sundown.\" By sundown "
     "there are six on the table, and one quiver is a bolt short. Its owner goes to Ironforge in irons, and the "
     "pamphlets go in the fire.", "q_ketil_verdict,ketil_justice,rep:ironforge+1"),
    ("Bury him here, by the green, where they'll all have to walk past him.", "",
     "Bluntnose is quiet for a while. Then, slowly: \"Aye. Aye, I think he'd like that. He liked to be looked at - it "
     "meant he was here.\" Ketil is buried at the edge of the green with Thelsamar's whole council standing round him, "
     "and a stone with his name and his citizenship on it.", "q_ketil_verdict,ketil_buried_here"),
    ("Send him home to Ironforge. He earned that.", "",
     "\"He did.\" Bluntnose writes a letter, seals it, and calls two Mountaineers in. Ketil goes home under a flag, on "
     "a cart with an honour guard, and the whole town watches him go - some of them with their eyes on the ground.",
     "q_ketil_verdict,ketil_sent_home,rep:ironforge+1"),
])

# ================================================================== Chok'sul's Toll
quest("toll", 3, "side", "Chok'sul's Toll", [
    stage("word", "count:story:q_ironband_digger|resolved:32|resolved:33>=1", [
        ("", "The Mo'grosh ogres in the south hills had decided the road was theirs, and wanted paying for it."),
        ("story:q_ironband_digger", "Prospector Ironband had paid - sent one of his diggers up the road with the month's "
                                    "toll in a bag. The digger hadn't come back."),
    ], hints=["\"Ironband's lost a digger on the ogres' road. Sent him up with the toll, like you're meant to. "
              "That's the trouble with paying ogres.\""]),
    stage("road", "resolved:32", [
        ("", "On the road, two ogres stood collecting Chok'sul's toll."),
        ("story:toll_to_chief", "We told them their chief had already taken it. They went to ask him about that."),
        ("story:toll_counted", "We counted their takings for them, and made them rich."),
        ("story:toll_pebbles", "We paid them in shiny pebbles. They were delighted."),
        ("story:toll_drunk", "We drank Gor'mul under the table, and walked on over him."),
        ("story:mogrosh_paid", "We paid the toll. It's cheaper than a fight, they say."),
        ("story:toll_fought", "We paid them in blows."),
    ], xp=15, hints=["\"Two ogres on the south road, taking a toll for their chief. Don't argue numbers with them. "
                     "They can't count, and they hate that.\""]),
    stage("court", "resolved:33", [
        ("", "At his ring of stones, Chok'sul held court, with Ironband's digger on a rope and a pot on the fire."),
        ("found:toll_tally", "The digger had paid. The ogres' tally stick said so, notched in the shaman's own mark - "
                             "the toll had never reached the chief."),
        ("story:miner_bought", "We paid the gift-price, before witnesses, and Chok'sul let him go a generous man."),
        ("story:shaman_exposed", "The shaman had kept the toll. Chok'sul chased him into the hills, and the digger ran "
                                 "for home."),
        ("story:miner_offered", "We offered ourselves for the pot instead. The digger ran, and the ogres came for us."),
        ("story:court_fought,!story:miner_offered", "We broke up the court with weapons."),
    ], xp=25, hints=["\"The ogres have a dwarf in their camp. Tied up, the herders say. Next to a pot.\""]),
    stage("home", "story:q_digger_home",
          "Prospector Ironband got his digger back, and swore to dig his own road before he paid an ogre again.",
          xp=15, items=[(118, 2)],
          hints=["\"Ironband's digger walked in this morning, white as chalk. Ironband wants to know who to thank.\""]),
])

talk("Prospector Ironband", "!stage:toll.word", "You seem short of hands.", [
    ("\"Short of ONE hand.\" Ironband jabs a finger south. \"The Mo'grosh want a toll for the road now. Fine. Cheaper "
     "than a war. I sent my best digger up with the month's money in a bag and told him to be polite.\"",
     "q_ironband_digger"),
    ("\"That was five days ago. Polite.\" He goes back to his maps, but he isn't reading them. \"I told him to be "
     "polite.\"", ""),
])
talk("Prospector Ironband", "stage:toll.court,!stage:toll.home", "Your digger's on his way home.", [
    ("Ironband stares at you, then out at the road, then at you again. \"He's alive? He's - ALIVE?\" He sits down on "
     "a crate of candles, which is a thing he never lets anyone do. \"I'll dig my own road to Ironforge with a spoon "
     "before I pay another ogre.\"", "q_digger_home"),
    ("He presses two draughts from the dig's stores on you. \"For whoever brings my people home. Don't argue - "
     "it's my dig, my rules.\"", ""),
])

# ================================================================== Bad Debts
quest("debts", 3, "side", "Bad Debts", [
    stage("word", "count:story:q_kadrell_collector|resolved:40>=1", [
        ("", "Buzzards circled over a meadow outside Thelsamar."),
        ("story:q_kadrell_collector", "Odric, the town's debt collector, hadn't come back from his rounds. Mountaineer "
                                      "Kadrell had nobody to spare to look for him."),
    ], hints=["\"Odric hasn't been round for my payment this week. I'm not complaining. But it's not like him.\""]),
    stage("scene", "resolved:40", [
        ("", "Under the buzzards lay Odric, one blow to the back of the head, his purse still full."),
        ("story:named_hamm", "We read the scene to the end: a friend at his side, a faked limp, the partnership "
                             "accounts torn out. His partner, Hamm Stonebrow."),
        ("story:suspect_hamm", "We suspected his partner, Hamm Stonebrow, but couldn't prove it."),
        ("story:named_pike", "We named the miner Gorrin Pike, who owed the most."),
        ("story:named_widow", "We named the widow Brassmoor. Even we weren't sure why."),
        ("story:scene_lost", "The buzzards spoiled the scene before we could read it."),
        ("story:birds_fought", "We drove the buzzards off him with steel."),
    ], xp=20, hints=["\"The buzzards are down in the meadow west of town. Whatever they've found, it's big.\""]),
    stage("verdict", "story:q_odric_verdict", [
        ("story:named_hamm", "Hamm Stonebrow confessed before Kadrell had finished asking. He'd wanted the business."),
        ("story:named_pike", "Gorrin Pike went to the cells, protesting. Some in Thelsamar wonder about it still."),
        ("story:named_widow", "Kadrell let the widow Brassmoor go home. The killer is still somewhere in Thelsamar."),
        ("!story:named_hamm,!story:named_pike,!story:named_widow", "Kadrell took what we'd seen, and promised to keep "
                                                                  "asking."),
    ], xp=15, hints=["\"Kadrell wants a word with whoever found Odric.\""]),
])

talk("Mountaineer Kadrell", "!stage:debts.word", "Quiet day on the post?", [
    ("\"Quiet? I've three men to watch a town and a dam, and now my debt collector's gone missing.\" Kadrell pulls at "
     "his moustache. \"Odric. Went out on his rounds two days ago and never came back. He's not popular, a collector, "
     "but folk don't usually go as far as losing him.\"", "q_kadrell_collector"),
    ("\"If you're out on the meadows west of town, keep an eye on the sky. Buzzards find things before we do.\"", ""),
])
talk("Mountaineer Kadrell", "stage:debts.scene,!stage:debts.verdict,story:named_hamm", "Hamm Stonebrow killed Odric.", [
    ("Kadrell listens, and his face goes very still. \"His partner. His PARTNER.\" He takes his axe off the wall. "
     "Hamm Stonebrow confesses before Kadrell has got to the end of the first question - and he holds his cup in his "
     "left hand the whole time.", "q_odric_verdict,rep:ironforge+1"),
])
talk("Mountaineer Kadrell", "stage:debts.scene,!stage:debts.verdict,story:named_pike", "Gorrin Pike killed Odric.", [
    ("\"Gorrin.\" Kadrell sighs. \"He owed the most, aye. And his boots.\" He fetches the irons. Gorrin Pike goes to "
     "the cells protesting every step, limping badly; Kadrell watches him limp, and frowns, and says nothing.",
     "q_odric_verdict"),
])
talk("Mountaineer Kadrell", "stage:debts.scene,!stage:debts.verdict,story:named_widow", "The widow Brassmoor killed Odric.", [
    ("Kadrell looks at you for a long moment. \"The widow Brassmoor is ninety-one years old,\" he says, \"and she owed "
     "him four coppers.\" He writes something down anyway, out of politeness. \"I'll keep asking about.\"",
     "q_odric_verdict"),
])
talk("Mountaineer Kadrell",
     "stage:debts.scene,!stage:debts.verdict,!story:named_hamm,!story:named_pike,!story:named_widow",
     "I found Odric.", [
    ("You tell him what you saw. Kadrell writes it all down, slowly, in a hand like a hammer's. \"Not robbed. Somebody "
     "he knew.\" He sets down the pen. \"That narrows it to everyone in Thelsamar. I'll keep asking.\"",
     "q_odric_verdict"),
])

# ================================================================== The Voice Under the Stones
quest("voice", 3, "side", "The Voice Under the Stones", [
    stage("word", "count:story:q_torren_carving|reached:storm_hum|found:earthen_idol|resolved:42>=1", [
        ("", "Something in the hills of Loch Modan was humming."),
        ("story:q_torren_carving", "Torren Squarejaw of the Explorers' League showed us a carving older than Ironforge: "
                                   "seven stones in a ring, and under them, a thing with too many mouths. Jern thought "
                                   "it was a map. Torren thought it was a warning."),
    ], hints=["\"Torren from the League's been showing everyone his rock. Ask him. Everyone else has.\""]),
    stage("hum", "count:reached:storm_hum|found:earthen_idol|resolved:42>=1", [
        ("reached:storm_hum", "On the hillside we heard it: a hum like a bell struck and never stilled, from a ring of "
                              "standing stones."),
        ("found:earthen_idol", "At an old cairn we found a granite figure of the earthen, the stone-folk the Titans "
                               "made, left there long ago like flowers on a grave."),
    ], xp=10, hints=["\"The troggs have gone quiet in the south hills. Gathered at the old stones, the Farstriders say, "
                     "and the stones are making a noise.\""]),
    stage("circle", "resolved:42", [
        ("", "In the circle, a trogg seer spoke with a voice that was not a trogg's - calm, and many, and very "
             "patient."),
        ("story:stones_broken", "We found the stone the ring turned on, and broke the circle."),
        ("story:shamans_freed", "The shamans weren't worshipping it. They were holding on. We told them they could let "
                                "go, and they did."),
        ("story:idol_shown", "We showed the troggs the earthen figure - what they had been, before. The voice screamed, "
                             "and was gone."),
        ("story:circle_fought", "It came to a fight, with the voice still pouring out of the seer's mouth."),
    ], xp=20, hints=["\"Whatever's at the stones, the Farstriders won't go near it, and they go near everything.\""]),
    stage("told", "story:q_torren_told", "Torren Squarejaw was right: the carving was a warning. He was very nearly "
                                         "too pleased to be frightened.",
          xp=10, items=[(2289, 1)],
          hints=["\"Torren keeps asking if anyone's been to the stones. Jern keeps telling him to stop asking.\""]),
])

talk("Torren Squarejaw", "!stage:voice.word", "Show me the carving.", [
    ("Torren lights up and drags you to the rock. \"Look. Seven stones, in a ring - see? And under them, here, under "
     "the ground line...\" Something with too many mouths, scratched by someone who didn't want to scratch it. \"Older "
     "than Ironforge. Jern says it's a map to a treasure. I say nobody draws THAT on a treasure map.\"",
     "q_torren_carving"),
    ("\"There's a ring of standing stones in the south hills. The troggs have been gathering there.\" He taps the "
     "mouths. \"I'd like to be wrong. I'm hardly ever wrong.\"", ""),
])
talk("Torren Squarejaw", "stage:voice.circle,!stage:voice.told", "Your carving was a warning.", [
    ("You tell him about the seer and the voice. Torren goes pale under his beard, and then - he can't help it - "
     "triumphant. \"JERN!\" he bellows across the camp. \"A WARNING!\"", "q_torren_told"),
    ("He presses a scroll on you from the League's kit. \"For the stones. For whatever's under them. If it ever comes "
     "up, I want it to have a headache.\"", ""),
])

# ================================================================== The Stranded Caravan
quest("caravan", 3, "side", "The Stranded Caravan", [
    stage("word", "count:story:q_miran_waiting|resolved:30>=1", [
        ("", "On the eastern road, Stonesplinter troggs watched for travellers from the rocks."),
        ("story:q_miran_waiting", "Miran and Huldar were waiting by what was left of their caravan, two days after the "
                                  "troggs took the mules - Miran for help from Thelsamar, Huldar for nothing at all."),
    ], hints=["\"There's a caravan sat stranded on the east road. They'll have heard nothing from us. We've nobody to "
              "send.\""]),
    stage("lookouts", "resolved:30",
          "The trogg lookouts who watched the road from the rocks are gone. Whatever comes down the road now comes "
          "down it unseen.",
          xp=15, hints=["\"The troggs keep lookouts on the rocks above the east road. Whoever hit that caravan, they "
                        "saw it coming.\""]),
    stage("told", "story:q_caravan_told", "We told Miran and Huldar the road was clear. Huldar said nothing at all, "
                                          "which from him was thanks.",
          xp=10, items=[(2287, 2)],
          hints=["\"The caravan folk are still waiting for someone to tell them the road's safe.\""]),
])

talk("Miran", "!stage:caravan.word", "Did who send me?", [
    ("\"Thelsamar! We sent a runner the night it happened.\" Miran twists her hands together. \"The troggs came down "
     "off the rocks - they'd been watching the road, Huldar says, for days. Took the mules, took half the cargo.\"",
     "q_miran_waiting"),
    ("\"Huldar says nobody's coming. I say somebody will.\" She tries a smile. \"You're somebody.\"", ""),
])
talk("Huldar", "stage:caravan.lookouts,!stage:caravan.told", "The troggs on the rocks are gone.", [
    ("Huldar looks up at the ridge for a long time, as if he expects them back. Then he nods once and starts hitching "
     "what's left of the wagons. Miran is crying, quietly. \"Told you,\" she says to him. \"Told you somebody would.\"",
     "q_caravan_told"),
    ("Huldar hands you a parcel of the caravan's rations without a word. It's the most talkative you've seen him.",
     ""),
])

# ================================================================== The Old King
quest("oldking", 3, "side", "The Old King", [
    stage("word", "count:story:q_marek_bears|resolved:38|resolved:43>=1", [
        ("", "The black bears of Loch Modan's pines had grown bold."),
        ("story:q_marek_bears", "Marek Ironheart of the Farstriders said why: the old patriarch was still alive, older "
                                "than any bear should be, and his sows and cubs went where he went."),
    ], hints=["\"The Farstriders are worried about the bears. Marek doesn't worry about anything, usually.\""]),
    stage("pines", "resolved:38", "We met the bears in the pines, and they knew whose they were.",
          xp=5, hints=["\"Bears on the pine slopes. Black ones. They used to run from a shout.\""]),
    stage("king", "resolved:43", "The Old King of the pines is gone - the great black patriarch the Farstriders had "
                                 "watched for thirty years.",
          xp=10, hints=["\"There's an old bear in the hills the Farstriders call the King. Daryl wants to see him. "
                        "Marek won't let him.\""]),
    stage("told", "story:q_marek_told", "Marek Ironheart heard the tale of the Old King, and told it again to the "
                                        "whole lodge that night. Daryl the Youngling has heard it eleven times.",
          xp=10, hints=["\"Marek's asking after whoever went up after the Old King.\""]),
])

talk("Marek Ironheart", "!stage:oldking.word", "The woods seem restless.", [
    ("\"They are.\" Marek doesn't look away from the trees. \"The bears have gone bold - walking into camps, standing "
     "their ground. That's the patriarch. The Old King, we call him. Thirty years I've watched him. He should be dead "
     "of age by now, and instead he's getting bigger.\"", "q_marek_bears"),
    ("\"His kin go where he goes, and these days he goes wherever he likes.\"", ""),
])
talk("Marek Ironheart", "stage:oldking.king,!stage:oldking.told", "The Old King is gone.", [
    ("Marek is quiet for a long moment. \"Thirty years,\" he says. \"Tell it to me. All of it.\" You do. When you're "
     "done he nods once. \"Good. He deserved to go to somebody who'd tell it right.\"", "q_marek_told"),
    ("That night he tells it to the whole lodge, and Daryl the Youngling makes him tell it again.", ""),
])
