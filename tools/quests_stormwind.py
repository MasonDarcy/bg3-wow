"""SPOILERS. Stormwind's quests (the framework: tools/quests.py). XP here: 760 of the city's 3800 - its encounters pay
the other 3040 (tools/stormwind.py).

  The Lord Protector (main)      SI:7's errand, a noble selling the Keep's rotas, the War Room, and the Lady on the throne
  We Built Your City (side)      the stonemasons who rebuilt Stormwind and were never paid
  The Uninvited (side)           a rift in the Mage Quarter, and a circle chalked in the Slaughtered Lamb's back room
  Dawn at the Stockade (side)    a breakout the night before a hanging, and a canal crew with a brother inside
  The Third Company (side)       mountaineers who fled Ironforge's regent, and the regent's envoy come to court the Lady

Every stage can also be reached by playing the city as it comes; the quest-givers and finds add what the party knows.
(The Lady was the thread "lady" in tools/story.py, the masons part of "masons", the Lamb part of "twilight"; Elwynn's
half of the masons' story is in tools/quests_elwynn.py. Their OUTCOMES, STARTS, ABSENT, WORLD and RUMORS stay there.)
"""
from quests import quest, stage, talk

# ================================================================== The Lord Protector
quest("protector", 12, "main", "The Lord Protector", [
    stage("word", "count:story:q_shaw_lady|resolved:170|resolved:172|resolved:177>=1", [
        ("", "King Varian had sailed north to the war, and Lady Katrana Prestor had made herself Lord Protector of "
             "Stormwind. The Royal Guard was dismissed, and the Keep was full of black-clad soldiers who never ate or "
             "slept."),
        ("story:q_shaw_lady", "Master Mathias Shaw of SI:7 told us, in so many words, that the Lady was not a lady - and "
                              "that every agent he sent near the Keep didn't come back."),
    ], hints=["\"Shaw's people are everywhere in Old Town. Or nowhere. Ask the master himself about the Lady, if you can "
              "find him.\""]),
    stage("si7", "resolved:177", [
        ("", "In an Old Town alley, an SI:7 man named Renzik had a job for someone nobody knew."),
        ("story:si7_letter", "We carried his sealed letter to Archbishop Benedictus."),
        ("story:si7_trusted", "SI:7 counts us among its own now."),
        ("story:si7_spotted", "We spotted his man on our heels. He said SI:7 would remember us."),
        ("story:si7_agent_dead", "It came to knives in the alley."),
    ], xp=45, hints=["\"There's a man in grey who leans on walls in Old Town. If he wants you, he'll find you. Walk "
                     "slowly.\""]),
    stage("garden", "resolved:172", [
        ("", "Behind the Keep, Lord Gregor Lescovar was selling the Keep's secrets to the Defias Brotherhood, with their "
             "assassin waiting in his hedge."),
        ("story:lescovar_names", "He gave up the names of his Brotherhood friends."),
        ("story:keep_secrets", "We walked out of his garden carrying the Keep's watch rotas, meant for VanCleef."),
        ("story:lescovar_dead", "It ended with steel among the roses."),
    ], xp=55, hints=["\"Lord Lescovar walks in his garden behind the Keep every evening. Alone, he says. He's never "
                     "alone.\""]),
    stage("warroom", "resolved:171",
          "In the Keep's War Room, the Lady's Blackwings stood guard over maps that showed every Alliance garrison, and "
          "the routes between them. They stand there no longer.",
          xp=45, hints=["\"The War Room's been shut since the Guard was sent away. The Lady's black soldiers stand at the "
                        "door. Nobody's seen them eat.\""]),
    stage("throne", "resolved:170", [
        ("", "We stood before the Lady Prestor on the king's throne."),
        ("story:drake_slain", "She knew we'd killed one of hers in Lethlor Ravine. She'd been looking forward to meeting "
                              "us."),
        ("story:drake_egg_returned", "She knew we'd given a drake in Lethlor her egg back. She'd wondered what we'd look "
                                     "like."),
        ("story:lady_seen", "When she saw the black scale her eyes went gold and slit, for a heartbeat. Whatever she is, she "
                            "is no woman."),
        ("story:lady_fled", "She left the throne by the king's private stair and has not been seen since. Wherever she "
                            "went, she went alive."),
        ("story:lady_unmasked", "With the Archbishop's priests at the door, her shadow betrayed her in front of the whole "
                                "court. The Lady Prestor was a black dragon, and all Stormwind knows it now."),
        ("story:lady_slain", "It came to a fight in the throne room. What died there was not a woman."),
        ("story:lady_gone", "Highlord Bolvar Fordragon sits on the throne of Stormwind again."),
    ], xp=125, hints=["\"The Lady holds court every day in the throne room. Anyone may come and look at her, she says. "
                      "She likes being looked at.\""]),
    stage("told", "story:q_protector_told", [
        ("", "We told Archbishop Benedictus what we had seen in the throne room. He rang the Cathedral's bells for the "
             "regent's return, and said a prayer for the king, wherever he was."),
        ("story:morgaine_retired", "In Elwynn, Morgaine the Sly of the Defias read her own name on VanCleef's list of the "
                                   "'retired', and retired."),
    ], xp=80, items=[(1710, 1), (13180, 2)],
       hints=["\"The Archbishop asks after anyone who's been to the throne room. He listens to every one of them, and "
              "prays.\""]),
])

talk("Master Mathias Shaw", "!stage:protector.word", "What is SI:7 doing about the Lady?", [
    ("Shaw doesn't answer for a while. Then, very quietly: \"Watching. Which is to say, failing.\" He looks up toward "
     "the Keep. \"She dismissed the Royal Guard. Bolvar hasn't been seen in a month. Her soldiers don't eat, and don't "
     "sleep, and their eyes catch the light like a cat's.\"", "q_shaw_lady"),
    ("\"The Lady is not a lady. I know it. I can't prove it - not to the Archbishop, not to the Nobles. Every agent I "
     "send near the Keep doesn't come back.\" He studies you. \"A stranger, though. A stranger the Keep doesn't know. "
     "One of mine may find you. Listen to him.\"", ""),
])
talk("Archbishop Benedictus", "stage:protector.throne,!stage:protector.told", "The Lady is gone from the throne.", [
    ("Benedictus listens to all of it with his hands folded, and says nothing until you've finished. Then he gets up, "
     "slowly, and goes to the window, and looks across at the Keep. \"Bolvar,\" he says. \"Thank the Light.\"",
     "q_protector_told,rep:stormwind+1"),
    ("He has the bells rung - all of them - and presses on you a flask from the Cathedral's own stores, and two of "
     "holy water. \"What sat on that throne will not forget your face. Carry these.\"", ""),
])

# ================================================================== We Built Your City
quest("picket", 12, "side", "We Built Your City", [
    stage("word", "count:story:q_baros_masons|resolved:173>=1", [
        ("", "The stonemasons who rebuilt Stormwind after the orcs burned it had never been paid. Most of their guild had "
             "gone over to Edwin VanCleef and the Defias Brotherhood."),
        ("story:q_baros_masons", "Baros Alexston, the city architect, had a picket outside his own door, and admitted - "
                                 "quietly - that he'd never been allowed to pay them."),
    ], hints=["\"The masons are picketing the architect's office again. Ask Baros Alexston about it. Watch him "
              "squirm.\""]),
    stage("picket", "resolved:173", [
        ("", "Outside the architect's office, the last of the masons still asking nicely held their picket."),
        ("found:wage_ledger", "We'd found the guild's wage-ledger, with the treasury's seal on every page."),
        ("story:masons_proof", "In its margin: payment refused, by order of the Lord Protector. They turned their picket "
                               "round to face the Keep."),
        ("story:masons_paid", "The masons have their wages, every one of the two hundred and six."),
        ("story:masons_respect", "We set a stone straighter than any of them. They laughed, and went home for the night."),
        ("story:masons_beaten", "We broke up the picket with our fists."),
    ], xp=55, hints=["\"The masons have a heap of cobbles by the picket. They say it's for repairs. It isn't.\""]),
    stage("told", "story:q_picket_told", [
        ("", "We told Baros Alexston how it had gone at his door."),
        ("story:masons_paid", "He opened his ledger and crossed out fifteen years of debt, and his hand shook doing it."),
        ("!story:masons_paid", "He said he would try again, with whoever sat on the throne next."),
    ], xp=25, items=[(955, 2)],
       hints=["\"Baros is still hiding in his office from the picket. Somebody tell him how it went.\""]),
])

talk("Baros Alexston", "!stage:picket.word", "Why are the masons picketing you?", [
    ("Baros glances at the door, where the shouting is. \"Because I'm the city architect, and I owe them two years' "
     "wages. Every wall in Stormwind. Every arch. Two hundred and six masons.\" He rubs his eyes. \"I signed the "
     "drafts. Twice. They came back from the treasury unpaid.\"", "q_baros_masons"),
    ("\"The guild went to VanCleef when the nobles voted not to pay. The Brotherhood. Those men out there are the last "
     "who still think the city might keep its word.\" He looks very tired. \"I'd like them to be right.\"", ""),
])
talk("Baros Alexston", "stage:picket.picket,!stage:picket.told", "Your picket's been dealt with.", [
    ("Baros listens, wincing at some parts and not at others. \"Two years,\" he says when you're done. \"Two years I've "
     "had to walk past them to get to my own desk.\" He takes down the ledger.", "q_picket_told"),
    ("He presses two scrolls on you from his desk drawer. \"The Cathedral sends me these for site accidents. I'd rather "
     "they went to someone who needs them.\"", ""),
])

# ================================================================== The Uninvited
quest("uninvited", 12, "side", "The Uninvited", [
    stage("word", "count:story:q_andromath_rift|resolved:176|resolved:182>=1", [
        ("", "Something had been calling on Stormwind from outside the world."),
        ("story:q_andromath_rift", "High Sorcerer Andromath said the rift in the Mage Quarter had opened on its own - "
                                   "except that rifts never do. Somebody in the city was knocking on a door, and "
                                   "something on the other side had started knocking back."),
    ], hints=["\"The High Sorcerer's been pacing the Mage Quarter all week. Ask him about the rift. Stand well back.\""]),
    stage("rift", "resolved:182",
          "In the Mage Quarter, a rift had torn open and things had come through it - things that unmade what they "
          "touched. The rift is closed, and they've gone back where they came from, or nowhere.",
          xp=40, hints=["\"There's a tear in the air in the Mage Quarter. The guards keep everyone back. Something keeps "
                        "coming out.\""]),
    stage("lamb", "resolved:176", [
        ("", "In the Slaughtered Lamb's back room, two warlocks were chalking a circle far too big for the imps they "
             "usually dealt in, for a client who paid well."),
        ("story:circle_broken", "The circle was never finished."),
        ("story:lamb_client", "At the door, the elder told us one thing about the client: they wore black and gold."),
    ], xp=55, hints=["\"The Lamb's back room is booked for a 'private function' every night this week. The cellar door "
                     "smells of chalk.\""]),
    stage("told", "story:q_uninvited_told", [
        ("", "We told High Sorcerer Andromath that the knocking had stopped. He listened at the air for a long while, and "
             "agreed."),
        ("story:lamb_client", "Black and gold, we told him. He went very pale, and then very quiet, and then went to see "
                              "the Archbishop."),
    ], xp=20, items=[(4425, 1)],
       hints=["\"Andromath is still pacing.\""]),
])

talk("High Sorcerer Andromath", "!stage:uninvited.word", "What is the rift in the Mage Quarter?", [
    ("\"A door.\" Andromath doesn't look round from his window. \"Rifts don't open by themselves, whatever my "
     "colleagues say. Somebody in this city has been knocking on the wall of the world - and something on the other "
     "side has started knocking back.\"", "q_andromath_rift"),
    ("\"The Kirin Tor would say find the summoner. The Kirin Tor are in Dalaran.\" He finally turns. \"Look in the "
     "places where people deal in such things. The Slaughtered Lamb, for one. Someone there is being paid too much.\"",
     ""),
])
talk("High Sorcerer Andromath", "stage:uninvited.lamb,!stage:uninvited.told", "The knocking has stopped.", [
    ("Andromath goes very still and holds up a hand, listening to something you can't hear. After a long moment he "
     "lowers it. \"...So it has.\" He sits down, which you suspect he hasn't done all week.", "q_uninvited_told"),
    ("He gives you a scroll sealed with the Kirin Tor's eye. \"Dispel Magic. For the next door somebody opens. There is "
     "always a next door.\"", ""),
])

# ================================================================== Dawn at the Stockade
quest("stockade", 12, "side", "Dawn at the Stockade", [
    stage("word", "count:story:q_goodman_hanging|resolved:174|resolved:175>=1", [
        ("", "Targorr the Dread was to hang at dawn, with a boy called Pell Ashby beside him."),
        ("story:q_goodman_hanging", "Crier Goodman had read out the hangings in the square himself, and didn't like the "
                                    "boy's charge sheet: one witness, and the witness was Targorr."),
    ], hints=["\"Crier Goodman's been reading out the hangings this week. Ask him about the boy. He'll tell you he "
              "shouldn't say.\""]),
    stage("breakout", "resolved:174", [
        ("", "The night before the hanging, Targorr broke the Stockade open with a guard's keys, and the boy came out of "
             "his cell with him."),
        ("story:targorr_confessed", "We proved Targorr had done the murder in Ashford. He confessed it, in writing, and "
                                    "the boy lived."),
        ("story:targorr_walked", "We let Targorr walk in exchange for his confession. The boy lived. A murderer is "
                                 "loose."),
        ("story:cells_locked", "We put all three back in their cells."),
        ("story:breakout_fought", "It came to a fight in the cell block."),
    ], xp=65, hints=["\"Something's going on at the Stockade tonight. The guards were called away, all at once.\""]),
    stage("canal", "resolved:175", [
        ("", "On the canal walk, Bazil the Defias and his enormous friend Hamhock were taking a toll."),
        ("story:bazil_brother_freed", "We gave Bazil the Stockade warden's key. His brother had been inside three years."),
        ("story:hamhock_beaten", "We beat Hamhock at arm-wrestling. Fair's fair, he said, and took Bazil home."),
        ("story:bazil_moved", "We told Bazil the Blackwings were sweeping the canals. They moved house."),
        ("story:bazil_dead", "We cleared the canal with steel."),
    ], xp=35, hints=["\"There's a toll on the canal walk now. Ten silver, or you swim.\""]),
    stage("told", "story:q_stockade_told", [
        ("", "We told Crier Goodman how the night at the Stockade had ended."),
        ("story:targorr_confessed", "He read Targorr's confession out in the square, every word, and then Pell Ashby's "
                                    "pardon."),
        ("story:targorr_walked", "He read out Pell Ashby's pardon, and left out how we came by it."),
    ], xp=20, items=[(118, 2)],
       hints=["\"Goodman's asking if anyone knows what happened at the Stockade.\""]),
])

talk("Crier Goodman", "!stage:stockade.word", "Any news from the square?", [
    ("\"Hangings,\" says Goodman, without his usual flourish. \"Dawn, two of them. Targorr the Dread, and good "
     "riddance. And a boy. Pell Ashby, sixteen. Murder, in Ashford.\" He folds his notice. \"One witness. A T. Gorr.\"",
     "q_goodman_hanging"),
    ("\"A crier reads what he's given. He doesn't add anything.\" He looks at the notice for a long moment. \"He "
     "doesn't add anything.\"", ""),
])
talk("Crier Goodman", "stage:stockade.breakout,!stage:stockade.told", "The boy at the Stockade lives.", [
    ("Goodman hears it and closes his eyes. Then he stands up on his box, rings his bell three times - which is for "
     "important news - and reads out a pardon to the square, and nobody knows quite why the crier is grinning.",
     "q_stockade_told,rep:stormwind+1"),
    ("He presses two draughts on you afterwards. \"From the guard-house. The sergeant owes me a favour. Several.\"", ""),
])

# ================================================================== The Third Company
quest("mountaineers", 12, "side", "The Third Company", [
    stage("word", "count:story:q_brohann_refugees|resolved:178|resolved:180>=1", [
        ("", "Ironforge's troubles had followed the Deeprun Tram to Stormwind."),
        ("story:q_brohann_refugees", "Brohann Caskbelly of the Dwarven District had three mountaineers camped in his "
                                     "corner who'd fled the regent - and outside the House of Nobles, the regent's own "
                                     "envoy was waiting to make friends with the Lady."),
    ], hints=["\"Brohann's got mountaineers sleeping in his corner with rifles across their knees. Ask him why. Quietly.\""]),
    stage("camp", "resolved:178", [
        ("", "In the Dwarven District, three mountaineers of the Third Company sat in a camp of crates with their rifles "
             "ready, waiting for someone to come and take them back."),
        ("story:refugees_hope", "We gave them hope of home."),
        ("story:refugees_home", "They're gone home to Ironforge."),
        ("story:refugees_sw_fought", "They thought we'd been sent for them. We had to fight them."),
    ], xp=35, hints=["\"The mountaineers in the Dwarven District jump at every shadow. Speak up before you get close.\""]),
    stage("envoy", "resolved:180", [
        ("", "Outside the House of Nobles, the regent of Ironforge's envoy had waited three days to present his treaty to "
             "the Lady, and was more afraid of her than of anything in his life."),
        ("story:envoy_recalled", "He went home without his treaty, to tell the regent what he'd seen."),
        ("story:envoy_fled", "We frightened him out of the city."),
        ("story:envoy_dead", "The envoy is dead outside the House of Nobles."),
    ], xp=45, hints=["\"A Dark Iron sits outside the House of Nobles every day with a treaty in his lap. The Lady hasn't "
                     "seen him. I don't think he wants her to.\""]),
    stage("told", "story:q_mountaineers_told", [
        ("", "We told Brohann Caskbelly how things stood with the Third Company and the envoy."),
        ("story:refugees_home", "His corner was empty and swept. He didn't seem to know whether to be glad."),
    ], xp=15, items=[(2287, 2)],
       hints=["\"Brohann's still keeping an eye on the mountaineers in his corner.\""]),
])

talk("Brohann Caskbelly", "!stage:mountaineers.word", "Who are the dwarves with the rifles?", [
    ("Brohann lowers his voice. \"Third Company. Mountaineers. They ran when the regent's Anvilrage came for the old "
     "companies, and came here thinking Stormwind would take them in.\" He jerks his head at the Keep. \"Then they saw "
     "who's on the throne here.\"", "q_brohann_refugees"),
    ("\"And now there's a Dark Iron envoy sitting outside the Nobles with a treaty for the Lady - one regent to "
     "another. Those boys see him every time they go for water.\" He shakes his head. \"It'll end in shooting, if "
     "somebody doesn't do something first.\"", ""),
])
talk("Brohann Caskbelly", "stage:mountaineers.envoy,!stage:mountaineers.told", "The Third Company and the envoy are seen to.", [
    ("Brohann listens with his arms folded, nodding slowly. \"No shooting, then,\" he says, when you're done. \"Good. "
     "There's been enough of that in Ironforge for one year.\"", "q_mountaineers_told,rep:ironforge+1"),
    ("He hands you a parcel of trail rations. \"From the Third Company's stores. They said whoever came through for them "
     "should have them.\"", ""),
])
