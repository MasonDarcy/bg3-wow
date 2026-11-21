"""SPOILERS. Coldridge Valley's quests (the framework: tools/quests.py). XP here: 60 of the zone's 300 - its encounters
pay the other 240 (tools/coldridge.py).

  The Cold Comes Down (main)     the Frostmane come down the valley: a calling-circle, Grik'nir's camp, and word that
                                 there's a worse chief above - Dun Morogh's "The Frostmane War" takes it on
  The Coppervein Claim (main)    a prospector on fool's gold, a smooth stranger in Kharanos, a brother in trogg chains
                                 (runs on into Dun Morogh; its end points at Ironforge)
  The Tinker's Apprentice (side) Fizzik's stolen schematics, and an exile in Anvilmar looking for her old partner among
                                 the sick gnomes in Dun Morogh's hills
  A Hard Winter (side)           the trappers come home bitten: it isn't the wolves' doing

Every stage can also be reached by playing the zone as it comes (the encounter it's about settles it): a quest-giver
or a find adds what the party knows and how it goes, never a lock. Journal lines are the party's chronicle.
"""
from quests import place, quest, stage, talk

# a hunters' perch on the rise: the whole valley below it, Grik'nir's smoke to the south-west (treat 5's ground)
place("coldridge_lookout", 0, -6235.9, 153.0, 428.4, 10.0, "",
      "From up here you can see half the valley - and far off to the south-west, a thin grey smoke over a camp of "
      "frozen bones.")

# ================================================================== The Cold Comes Down
quest("valley_cold", 1, "main", "The Cold Comes Down", [
    stage("word", "count:story:q_grelin_frost|resolved:6|resolved:9>=1",
          "The first hard frost came down on Coldridge early this year, and the Frostmane came with it: trolls from "
          "the peaks, drawing circles of chalk in the snow west of the valley.",
          hints=["\"Grelin Whitebeard's been muttering about trolls since the first frost. Says he's seen a winter like "
                 "this one before. Sit by his fire, if you've the patience.\""]),
    stage("circle", "resolved:6", [
        ("", "West of the valley a Frostmane novice was keeping a calling-circle for Grik'nir the Cold - the kind that "
             "brings the cold down off the peaks, if it's kept whole."),
        ("story:grik_hurried", "We sent him running home to his master, sure that Grik'nir was out of patience."),
    ], xp=10, hints=["\"Hunters coming in off the western ridge say there are trolls out there kneeling in a ring of "
                     "chalk. Chanting. Nobody's gone close.\""]),
    stage("camp", "count:found:frostburn|found:whelptoken|found:lookout|reached:coldridge_lookout|resolved:9>=1", [
        ("count:found:frostburn|found:whelptoken|found:lookout|reached:coldridge_lookout>=1",
         "Before we went near Grik'nir himself, we looked his camp over."),
        ("reached:coldridge_lookout", "From the hunters' perch on the rise we could see his smoke, off to the "
                                      "south-west."),
        ("found:lookout", "From a high camp we had the lie of it, and a way round behind his pile of bones."),
        ("found:frostburn", "In the snow we found burned bandages: frost-burns, the kind a master's claws leave. His "
                            "own whelps'."),
        ("found:whelptoken", "Among the skulls of his offerings lay a little carved wolf. A whelp's toy, thrown away."),
    ], xp=5, hints=["\"Grik'nir keeps his camp south-west, where the valley's coldest. Sten Stoutarm says nobody with "
                    "sense walks into a troll camp without looking at it from above first.\""]),
    stage("griknir", "resolved:9", [
        ("", "Grik'nir the Cold held a camp of frozen bones, and burned his own whelps for sport. We faced him there."),
        ("story:whelps_fled", "His whelps threw down their spears and ran."),
        ("story:grik_hunts_vejrek", "We told him the tribe had a new chief. He went howling up the pass to find out who."),
        ("story:grik_dead", "Grik'nir the Cold is dead."),
    ], xp=15, hints=["\"If nobody sees to Grik'nir before the deep snow, the Watch says it will. The Watch is three "
                     "dwarves and a dog.\""]),
    stage("told", "story:q_grelin_after", [
        ("", "We told Grelin Whitebeard how it ended, by his fire."),
        ("", "He told us the Frostmane have more than one war-chief - and the worst of them sits in Dun Morogh's high "
             "camp, wanting the whole tribe."),
    ], xp=5, items=[(954, 1)],
       hints=["\"Grelin's been asking after whoever went up against Grik'nir. Says he'd like to hear it from them.\""]),
])

talk("Grelin Whitebeard", "!stage:valley_cold.word", "Have the trolls really come down into the valley?", [
    ("Grelin pokes his fire until it spits. \"Come down? They've come down. First frost was a month early, and the "
     "morning after it, there were Frostmane tracks by the well.\" He looks at you sidelong. \"Ye'll think it's an old "
     "dwarf's nonsense. My grandfather saw a winter like this. He said the trolls brought it.\"", ""),
    ("\"They draw it down, see. Circles of chalk in the snow, out west where the wind comes off the peaks. Keep the "
     "circle whole and the cold follows the chalk.\" He spreads his gnarled hands to the fire. \"There's a chief for "
     "every winter like this. This one's Grik'nir. Camps in the south-west, they say, in the coldest hollow there is.\"",
     "q_grelin_frost"),
])
talk("Grelin Whitebeard", "stage:valley_cold.griknir,!stage:valley_cold.told,!story:grik_hunts_vejrek",
     "Grik'nir won't be calling any more cold down on the valley.", [
    ("Grelin listens to all of it without a word, and when you're done he nods slowly at the fire. \"Good. Good.\" He "
     "fishes in a pocket and presses a rolled scroll into your hand. \"Kept that forty years for a winter worth using "
     "it. A healer's word, written down. Take it.\"", "q_grelin_after"),
    ("\"Mind - Grik'nir was the little one.\" He pulls his blanket tighter. \"Up in Dun Morogh there's a chief in the "
     "high camp who wants the whole tribe. Vejrek, the Mountaineers call him. That's the one my grandfather would have "
     "worried about.\"", ""),
])
talk("Grelin Whitebeard", "stage:valley_cold.griknir,!stage:valley_cold.told,story:grik_hunts_vejrek",
     "Grik'nir's gone. I sent him up the pass after a rival chief.", [
    ("Grelin stares at you - and then cackles until he coughs. \"Sent him off to fight his own! Ha! My grandfather never "
     "thought of that.\" He wipes his eyes and presses a rolled scroll into your hand. \"Kept that forty years for a "
     "winter worth using it. A healer's word, written down. Take it.\"", "q_grelin_after"),
    ("He sobers. \"Mind where you sent him, though. The high camp in Dun Morogh. There's a chief up there called "
     "Vejrek who wants the whole tribe - and if Grik'nir loses to him, Vejrek's that much stronger.\"", ""),
])
talk("Sten Stoutarm", "stage:valley_cold.circle,!stage:valley_cold.camp",
     "You were in the Guard. How would you go at a troll camp?", [
    ("Sten sets down his hoe. \"Carefully, and not first.\" He points with his chin up the slope. \"Old soldier's rule: "
     "never walk into a camp you haven't looked at from above. There's a hunters' perch on the rise past the road - "
     "you'll see half the valley from it.\"", ""),
    ("\"And look at whoever's guarding the chief, not the chief. A troll who burns his own lads for sport has lads who'd "
     "rather be anywhere else.\" He picks the hoe back up. \"Twenty years. You learn what makes a line break.\"", ""),
])

# ================================================================== The Coppervein Claim
quest("claim", 1, "main", "The Coppervein Claim", [
    stage("jumpers", "resolved:7", [
        ("", "In Coldridge Valley an old prospector, Grumbold Coppervein, met us with a pick and a temper, sure we'd "
             "come to jump his claim."),
        ("story:grumbold_knows", "His seam was fool's gold, and the claim was never anyone's to sell: he'd bought it "
                                 "from a smooth-tongued stranger in Kharanos who left in a hurry. Grumbold went after "
                                 "him."),
        ("story:grumbold_kin", "He took us for kin and waved us through. As far as we know, he's still digging."),
        ("story:grumbold_broke", "His diggers walked out on him, three weeks unpaid. He sat down on his rocks and "
                                 "wanted only a drink."),
        ("story:grumbold_dead", "It came to blows at his claim. Grumbold Coppervein is dead."),
    ], xp=10, hints=["\"There's an old prospector dug in up the valley who'll take your head off if you look at his "
                     "rocks. Coppervein. Bought the claim in Kharanos, he says, off a fellow with lovely manners.\""]),
    stage("stranger", "count:story:q_claim_belm|resolved:15>=1", [
        ("story:q_claim_belm", "In Kharanos, Innkeeper Belm remembered the man who sold the claim: fine boots, a "
                               "Stormwind voice, new coin - and a great many questions about the old quarry at "
                               "Gol'Bolar."),
    ], xp=10, zone=2, hints=[(2, "\"A fellow was selling mining claims out of the Thunderbrew a month or so back. Belm "
                                 "would remember. Belm remembers everyone who doesn't tip.\"")]),
    stage("ring", "count:found:signet|resolved:15>=1", [
        ("found:signet", "In a trampled trogg nest we found a mountaineer's signet ring, with a name on it: Thalgrim "
                         "Coppervein."),
    ], xp=5, zone=2, hints=[(2, "\"The miners say the Rockjaws have taken a dwarf at Gol'Bolar and keep him on a "
                                "chain. The troggs' old nests are full of what they've stripped off folk.\"")]),
    stage("brother", "resolved:15", [
        ("", "At Gol'Bolar Quarry, Rockjaw troggs had a dwarf in chains, tipping ore into a crack in the cliff - "
             "filling something in."),
        ("story:thalgrim_freed", "He went free. His name is Thalgrim Coppervein."),
        ("story:q_signet_back", "We gave him back his signet ring. He put it on without a word, and then had several "
                                "words, none of them for troggs' ears."),
        ("story:copperveins_hunt", "Thalgrim is Grumbold's brother. Two Copperveins are looking for the man who sold "
                                   "that claim, and they aren't being quiet about it."),
        ("story:q_thalgrim_kin", "Thalgrim laughed at the thought of his brother calling strangers cousin - and said "
                                 "somebody ought to look at that seam with clear eyes."),
        ("story:thalgrim_mourns", "We told Thalgrim his brother was dead. He took it the way dwarves do: quietly, and "
                                  "for a long time."),
    ], xp=10, zone=2, hints=[(2, "\"The stranger with the fine boots wanted to know all about Gol'Bolar, Belm says. "
                                 "And now the troggs there are digging something up - or filling something in.\"")]),
])

talk("Innkeeper Belm", "stage:claim.jumpers,!stage:claim.stranger",
     "Do you remember a man selling mining claims in here, a month or so back?", [
    ("Belm stops wiping the bar. \"Remember him? I've still got his bill.\" A ledger comes out from under the counter "
     "and falls open at a page with a lot of red ink on it. \"Fine boots - Stormwind boots, not ours. Talked like a "
     "Stormwind clerk. Paid for his room in new coin, the first week. Then not at all.\"", ""),
    ("\"Sold three claims out of that corner booth, that I saw. Asked every miner who'd sit still about the old quarry "
     "at Gol'Bolar - what's under it, who'd worked it, whether the troggs had it now.\" A finger taps the unpaid "
     "bill. \"Then one morning his room was empty and so was the window. If you find him, the Thunderbrew would like "
     "a word.\"", "q_claim_belm"),
])

# ================================================================== The Tinker's Apprentice
quest("apprentice", 1, "side", "The Tinker's Apprentice", [
    stage("grudge", "resolved:8", [
        ("", "In Coldridge Valley, a gnome tinker named Fizzik had lost his frost-coil schematics, and was sure we'd "
             "taken them."),
        ("story:fizzik_flaw", "The schematics had a fatal flaw. Fizzik decided the thief was welcome to them."),
        ("story:nim_forgiven", "His apprentice Nim had copied them, out of nothing worse than wanting to learn. Fizzik "
                               "put him on frost-coils."),
        ("story:nim_punished", "His apprentice Nim had taken them. Fizzik took Nim's tools."),
    ], xp=5, hints=["\"The gnome tinker camped east of the valley is shouting at everyone who walks past. Lost "
                    "something. Thinks you took it - whoever you are.\""]),
    stage("partner", "count:story:q_wren_asked|resolved:14>=1", [
        ("story:q_wren_asked", "Wren Darkspring, another of Gnomeregan's exiles in Anvilmar, heard the story and asked "
                               "a favour: there were gnomes living wild in Dun Morogh's hills, sick from the poison, "
                               "and one of them might be Fimble - her partner at the bench, before the city fell."),
    ], hints=["\"Wren Darkspring's asked every traveller through Anvilmar the same thing since the gates shut. Who "
              "they've seen out in the hills. Never says why.\""]),
    stage("fimble", "resolved:14", [
        ("", "In the hills of Dun Morogh, three gnomes sick from Gnomeregan's poison were living wild, half mad with it."),
        ("story:fimble_left", "Their leader remembered his own name - Fimble - and led them away, toward cleaner air."),
        ("story:fimble_to_fizzik", "We sent them to Fizzik's camp in Coldridge. He needed hands that knew a spanner."),
        ("story:fimble_dead", "It came to a fight. The gnome who led them did not survive it."),
    ], xp=10, zone=2, hints=[(2, "\"There are gnomes living wild in the hills past the lake. Glowing, some say. Keep "
                                 "your distance - nobody knows if it spreads.\"")]),
    stage("word", "story:q_wren_told", [
        ("!story:fimble_dead", "We told Wren that Fimble was alive, and remembered his name. She laughed until she "
                               "cried, and then made us tell it again."),
        ("story:fimble_dead", "We told Wren how it ended. She put her tools down, and didn't pick them up again that "
                              "day."),
    ], xp=5, items=[(10562, 1)],
       hints=["\"Wren Darkspring's been at her slate all week with her back to the door. Waiting on news, if you ask "
              "me.\""]),
])

talk("Wren Darkspring", "stage:apprentice.grudge,!stage:apprentice.partner", "Fizzik's camp has had an exciting week.", [
    ("Wren doesn't look up. \"Fizzik's camp always has an exciting week.\" Then she does look up. \"...You've been "
     "out there. In the hills. Further than Anvilmar.\" It isn't quite a question.", ""),
    ("\"When the city fell, we didn't all come out the same door. Some of us came out with the air in our lungs, and "
     "it's still in there. There are gnomes in Dun Morogh's hills who've forgotten their own names.\" She turns her "
     "chalk over and over in her fingers. \"If you meet one called Fimble - he had the bench next to mine for eleven "
     "years. Tell me. Whatever it is.\"", "q_wren_asked"),
])
talk("Wren Darkspring", "stage:apprentice.fimble,!stage:apprentice.word,!story:fimble_dead",
     "I found the gnomes in the hills. Their leader remembered his name: Fimble.", [
    ("The chalk snaps in Wren's hand. For a moment she just breathes. Then she laughs - a cracked, astonished sound - "
     "and has to sit down on her toolbox. \"He remembered. Of course he remembered. He was the only one of us who "
     "ever labelled anything.\"", "q_wren_told"),
    ("She digs in her bench and pushes something wrapped in oilcloth into your hands. \"Smokepowder. My own mix. It's "
     "the most useful thing I own, and I want you to have it.\" She's already turning back to her slate - but she's "
     "smiling at it.", ""),
])
talk("Wren Darkspring", "stage:apprentice.fimble,!stage:apprentice.word,story:fimble_dead",
     "I found the gnomes in the hills. Their leader... it came to a fight.", [
    ("Wren listens with her back to you. When you've finished, she sets her chalk down on the bench, very precisely, "
     "in line with the edge. \"Thank you for telling me,\" she says. \"Most people wouldn't have.\"", "q_wren_told"),
    ("After a while she pushes something wrapped in oilcloth across the bench without turning round. \"Smokepowder. I "
     "made it for him, once. Go on. Take it.\"", ""),
])

# ================================================================== A Hard Winter
quest("hard_winter", 1, "side", "A Hard Winter", [
    stage("bitten", "count:story:q_durnan|resolved:1|resolved:4>=1",
          "Durnan Furcutter's trappers were coming home to Anvilmar bitten. The wolves were bold this winter - bolder "
          "than anyone could remember.",
          hints=["\"Durnan Furcutter's lost two trappers to bites this month. Not dead, but they won't go out again. "
                 "Ask him - he'll tell you more than you want to know about wolves.\""]),
    stage("pups", "resolved:1",
          "At a sprung, empty snare we found two wolf pups living off whatever the trappers caught - more starved than "
          "fierce.", hints=["\"Somebody's emptying the snares on the north road before the trappers get to them. Small "
                            "teeth, Durnan says.\""]),
    stage("alpha", "resolved:4",
          "Their pack's alpha was guarding a kill with a Rockjaw spear broken off in its shoulder. The wolves weren't "
          "bold at all. Something had driven them down out of the hills: troggs.",
          xp=5, hints=["\"The big grey that runs the pack north of here limps, the trappers say. Something's hurt it. "
                       "Hurt wolves are the ones that bite.\""]),
    stage("told", "story:q_durnan_told",
          "We told Durnan what was driving the wolves down. He sent word to the Watch about the troggs in the hills, "
          "and word to his trappers to leave the pups' snare alone.",
          items=[(118, 1)], hints=["\"Durnan's asking whether anyone's found out what's got into the wolves this "
                                   "year.\""]),
])

talk("Durnan Furcutter", "!stage:hard_winter.bitten", "Your trappers are coming back bitten?", [
    ("Durnan wipes his hands on his apron, which makes them worse. \"Two of 'em this month. Wolves going for a grown "
     "dwarf in daylight - I've been in this trade thirty years, and wolves don't do that. Not unless they're starving, "
     "or something's worse behind them.\"", "q_durnan"),
    ("\"The pack runs north of the road. There's a big grey that leads it, limping, and pups that rob my snares.\" He "
     "shakes his head. \"Find out what's got into them, and I'll owe you.\"", ""),
])
talk("Durnan Furcutter", "stage:hard_winter.alpha,!stage:hard_winter.told",
     "It isn't the wolves. Troggs are driving them down out of the hills.", [
    ("Durnan turns the broken spearhead you describe over in his mind, and goes grim. \"Rockjaw. In the hills above "
     "the trap lines.\" He spits, accurately, into the curing tub. \"Then the Watch hears about it today, and my lads "
     "stay off the north road.\"", "q_durnan_told"),
    ("He presses a stoppered bottle on you. \"For the bites. You'll have earned a few, if you went near that grey.\"",
     ""),
])
