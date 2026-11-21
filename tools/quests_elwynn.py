"""SPOILERS. Elwynn Forest's quests (the framework: tools/quests.py). XP here: 1500 of the zone's 7500 - its encounters
pay the other 6000 (tools/elwynn.py).

  Broken Promises (main)        the Defias in Elwynn: a spymistress on the Goldshire road, a bailiff on a rope, a
                                vineyard taken - and the masons' debt in Stormwind, which is where it began
  Hogger (main)                 the Riverpaw gnolls on the western road, and the chieftain they fear
  Too Deep (side)               the kobolds at Fargodeep, digging where they shouldn't
  The Runaways of Azora (side)  two apprentices selling spells for the Brotherhood
  Jasperlode (side)             the mine on the eastern road, its geomancer and what lives at its bottom
  Pumpkins (side)               the Maclures, the Stonefields, a sawn fence and a sow called Princess
  Up the Stream (side)          murlocs come up from the lakes
  The Eastern Woods (side)      prowlers and bears on the logging road

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
(The Defias and the runaways were part of the thread "masons" in tools/story.py - Stormwind's half is in
tools/quests_stormwind.py; Morgaine was in "lady". Their OUTCOMES, STARTS and RUMORS stay there.)
"""
from quests import quest, stage, talk

# ================================================================== Broken Promises
quest("promises", 13, "main", "Broken Promises", [
    stage("word", "count:story:q_dughan_defias|resolved:197|resolved:198|resolved:204>=1", [
        ("", "The Defias Brotherhood had the roads of Elwynn - Westfall's evicted farmers and Stormwind's unpaid masons, "
             "in red bandanas."),
        ("story:q_dughan_defias", "Marshal Dughan of Goldshire had a desk full of complaints and a handful of guards, and "
                                  "said, with feeling, that every one of the Brotherhood had a grievance, and some of them "
                                  "were even right."),
    ], hints=["\"Marshal Dughan's buried in complaints about the Defias. Ask him for the worst of them. He'll have a "
              "list.\""]),
    stage("road", "resolved:197", [
        ("", "On a fence above Goldshire sat Morgaine the Sly, who ran the Brotherhood's roads, and skimmed them."),
        ("found:defias_orders", "We'd found VanCleef's own orders, with her name on the list of the 'retired'."),
        ("story:morgaine_retired", "She read her own name on VanCleef's list of the 'retired', and retired."),
        ("story:morgaine_fled", "We told her the Brotherhood knew what she'd skimmed. She left before they could ask."),
        ("story:morgaine_likes_you", "We beat her at her own game. She liked us for it, and let us pass."),
        ("story:morgaine_dead", "We ended her career on the road."),
    ], xp=100, hints=["\"There's a woman on the fence above Goldshire with two crossbows behind her. Charming. Don't "
                      "stop.\""]),
    stage("rope", "resolved:198", [
        ("", "On the road, Thuros Lightfingers' Defias had a Stormwind bailiff on a horse with a noose round his neck - "
             "the man who'd signed half of Westfall's evictions, for the lords who paid him."),
        ("story:bailiff_judged", "We talked them into giving him to the magistrate instead. 'They'll let him go,' the "
                                 "captain said. He may be right."),
        ("story:bailiff_warrant", "We told them there was a warrant for him. They left him to us."),
        ("story:bailiff_hanged", "We turned our backs."),
        ("story:thuros_fought", "We cut him down, and fought them for it."),
    ], xp=100, hints=["\"Somebody saw a rope over the big oak on the Stormwind road. Somebody saw a horse under it.\""]),
    stage("vineyard", "resolved:204", [
        ("", "In the vineyard below Northshire Abbey, Garrick Padfoot of the Brotherhood was ruining the old vintner's "
             "vines, and keeping his daughter's wages."),
        ("story:vineyard_returned", "We showed him the true deed. He read it and left. The vineyard is hers again."),
        ("story:garrick_fled,!story:vineyard_returned", "Garrick and his lads left in a hurry."),
        ("story:garrick_dead", "Garrick won't be eating any more grapes."),
    ], xp=120, hints=["\"The Defias have the vineyard below the Abbey. They eat the grapes and trample the rest. The "
                      "monks can see it from the bell-tower.\""]),
    stage("told", "story:q_promises_told", [
        ("", "We told Marshal Dughan how it had gone on the roads. He filed every word, and then sat back and said it was "
             "the first good week Goldshire had had in a year."),
        ("story:masons_paid,story:vineyard_returned,story:wizards_home",
         "The masons have their wages, the vintner's daughter her vineyard, Azora its runaways. VanCleef's Brotherhood "
         "was built on the city's broken promises. There are fewer of those now."),
        ("story:bailiff_judged", "The bailiff went before the magistrate. Dughan said he'd sit in the court himself, "
                                 "to see that he didn't walk."),
    ], xp=80, items=[(1710, 1), (858, 2)],
       hints=["\"Dughan keeps asking who's been out on the roads this week. He means you.\""]),
])

talk("Marshal Dughan", "!stage:promises.word", "What's the worst of the Defias trouble?", [
    ("Dughan picks up a stack of papers and drops it. \"Pick one. A woman on the Goldshire road taking a toll she "
     "doesn't hand in. A bailiff gone missing on the Stormwind road. And the Abbey's vineyard - Defias sitting in it, "
     "ruining the harvest.\"", "q_dughan_defias"),
    ("\"The worst of it?\" He rubs his face. \"Half of them are Westfall farmers thrown off their land, and the other "
     "half are masons the city never paid. I'm meant to arrest them for being angry. I'd be angry.\"", ""),
])
talk("Marshal Dughan", "stage:promises.vineyard,!stage:promises.told", "The Defias on the roads are seen to.", [
    ("Dughan writes it all down in his slow, square hand, and when he's finished he reads it back and sits for a moment "
     "without saying anything. \"A good week,\" he says at last. \"The first good week in a year.\"",
     "q_promises_told,rep:stormwind+1"),
    ("He unlocks the strongbox under his desk. \"Goldshire's thanks. The Watch's, too. Don't spend it all at the "
     "Lion's Pride.\"", ""),
])

# ================================================================== Hogger
quest("hogger", 13, "main", "Hogger", [
    stage("word", "count:story:q_rainer_hogger|resolved:192|resolved:193|resolved:194>=1", [
        ("", "The Riverpaw gnolls had come over the river from Westfall, and the western road was theirs."),
        ("story:q_rainer_hogger", "Deputy Rainer said they had a chieftain now, the biggest gnoll anyone in Elwynn had "
                                  "seen, who took the meat and left his packs the bones. They called him Hogger."),
    ], hints=["\"Ask Deputy Rainer about Hogger. He's got a scar he'll show you. He'll show you whether you ask or "
              "not.\""]),
    stage("raiders", "resolved:194",
          "In the east, Fedfennel led a Riverpaw raiding party far from the river, picking off the farms. He picks "
          "no more.",
          xp=70, hints=["\"Gnolls in the east woods, a long way from home. Raiders. Fedfennel, the farmers call the big "
                        "one.\""]),
    stage("pack", "resolved:193", [
        ("", "At the forest's western edge, Gruff Swiftbite's pack was starving, with Hogger's share hung up where they "
             "could see it."),
        ("story:gruff_west", "We told Gruff the hunting was good in the west. He shared the kill, and took his runts "
                             "away from Hogger."),
        ("story:gruff_totem", "We gave him back the pack's old totem, the one Hogger threw away. He remembered what they'd "
                              "been."),
        ("story:gruff_cowed", "We stared him down. He looked away first."),
        ("story:gruff_fought", "They died for Hogger after all."),
    ], xp=80, hints=["\"There's a gnoll pack on the western edge that looks half starved. Hungry gnolls are bold gnolls.\""]),
    stage("chieftain", "resolved:192",
          "In his camp by the western road, Hogger met us with his outrunners at his side - the chieftain of the "
          "Riverpaw, the gnoll every child in Elwynn is warned about. The western road is open.",
          xp=160, hints=["\"Hogger's camp is up the western road, past the farms. Everyone knows where it is. Nobody "
                         "goes.\""]),
    stage("told", "story:q_hogger_told",
          "We told Deputy Rainer that Hogger was done. He showed us the scar again anyway.",
          xp=90, items=[(4422, 1)],
          hints=["\"Rainer still won't ride the western road alone.\""]),
])

talk("Deputy Rainer", "!stage:hogger.word", "Tell me about Hogger.", [
    ("Rainer rolls up his sleeve without being asked: four long scars down the forearm. \"Hogger. The Riverpaw "
     "chieftain. Biggest gnoll you'll ever see, and the cleverest - he keeps his packs hungry, so they're always "
     "hunting, and takes the best of whatever they bring.\"", "q_rainer_hogger"),
    ("\"He's got his camp up the western road. Raiders out east, too, and a pack on the forest edge so thin you can "
     "count their ribs.\" He rolls the sleeve back down. \"I'd go myself. I did go myself. Hence the arm.\"", ""),
])
talk("Deputy Rainer", "stage:hogger.chieftain,!stage:hogger.told", "Hogger is done.", [
    ("Rainer stares at you. Then he laughs - a real laugh, surprised out of him - and rolls up his sleeve to look at "
     "the scars, as if they ought to have gone. \"Hogger. HOGGER.\" He shakes his head. \"They'll sing about it in the "
     "Lion's Pride. Badly.\"", "q_hogger_told,rep:stormwind+1"),
    ("He fetches a scroll from the garrison's locked chest. \"Haste. The Marshal's been saving it for Hogger. I think "
     "the Marshal would agree it's yours.\"", ""),
])

# ================================================================== Too Deep
quest("fargodeep", 13, "side", "Too Deep", [
    stage("word", "count:story:q_stonefield_mine|resolved:190|resolved:191>=1", [
        ("", "The kobolds of Fargodeep Mine had been digging night and day."),
        ("story:q_stonefield_mine", "Ma Stonefield, whose farm sits on the Fargodeep road, said the ground under her "
                                    "kitchen shook at night now - and kobolds came out of the mine to steal candles, "
                                    "every candle on the farm."),
    ], hints=["\"Ma Stonefield's lost every candle in her house to the Fargodeep kobolds. Ask her. She'll tell you about "
              "the shaking, too.\""]),
    stage("mouth", "resolved:190",
          "At the mouth of Fargodeep Mine, kobold tunnelers guarded the way in. The mouth is open.",
          xp=50, hints=["\"The kobolds keep a guard at the mine's mouth now. They never used to bother.\""]),
    stage("narg", "resolved:191", [
        ("", "At Fargodeep Mine, Narg the Taskmaster drove his kobolds to dig - too deep. Something very big had turned "
             "over in its sleep below."),
        ("story:narg_deal", "Narg shook on it: he keeps his kobolds in the mine and off the farms."),
        ("story:narg_friend", "We gave Narg a real Goldshire candle. He wore it like a crown."),
        ("story:narg_fled", "He ran down the shaft with his candle clutched to his head."),
        ("story:narg_dead", "Narg is dead at the mouth of his mine."),
    ], xp=70, hints=["\"The kobold boss at Fargodeep wears a candle on his head and shouts. Ma Stonefield wants it "
                     "back. The candle, not the kobold.\""]),
    stage("told", "story:q_mine_told",
          "We told Ma Stonefield that the kobolds would keep to their mine. The kitchen stopped shaking that week, and "
          "she bought new candles.",
          xp=30, items=[(118, 2)],
          hints=["\"Ma Stonefield's still eating supper in the dark.\""]),
])

talk("Ma Stonefield", "!stage:fargodeep.word", "Trouble on the farm?", [
    ("\"Kobolds,\" says Ma Stonefield, as if it were a curse word, which in this house it is. \"Every candle on the "
     "farm. Every one. They come out of Fargodeep at night and take them. We eat supper in the DARK.\"",
     "q_stonefield_mine"),
    ("\"And the floor shakes. Under the kitchen. Like something very large turning over in bed.\" She lowers her "
     "voice. \"They're digging too deep down there. Anyone with sense can feel it.\"", ""),
])
talk("Ma Stonefield", "stage:fargodeep.narg,!stage:fargodeep.told", "The kobolds will keep to their mine.", [
    ("Ma Stonefield looks at the kitchen floor as if daring it to shake. It doesn't. \"Well,\" she says. \"Well.\" She "
     "goes to the cupboard and comes back with two little flasks. \"For the floor. And the candles. And the supper.\"",
     "q_mine_told"),
])

# ================================================================== The Runaways of Azora
quest("azora", 13, "side", "The Runaways of Azora", [
    stage("word", "count:story:q_theocritus_runaways|found:azora_seal|resolved:199>=1", [
        ("", "Two apprentices had run away from the Tower of Azora, and were selling spells to the Defias."),
        ("story:q_theocritus_runaways", "Theocritus, who keeps the Tower, wanted them back - not punished, back. Their "
                                        "magic was half-learned, he said, and half-learned magic goes wrong."),
    ], hints=["\"Theocritus at the Tower has lost two apprentices to the Defias. Ask him. He's more worried than "
              "angry.\""]),
    stage("circle", "resolved:199", [
        ("", "South of the river, two runaway apprentices worked a circle of stones for the Brotherhood, and one of the "
             "ward-stones had cracked."),
        ("story:wizards_home", "They went home to Azora."),
        ("story:wizards_impressed", "We closed the broken ward for them. They were impressed, and a little ashamed."),
        ("story:wizards_dead", "Their circle went wrong, in the end, in the fight."),
    ], xp=80, hints=["\"There's a humming in the woods south of the river. Defias mages, working stones. The air "
                     "shimmers.\""]),
    stage("told", "story:q_azora_told", [
        ("", "We told Theocritus what had become of his runaways."),
        ("story:wizards_home", "They were already in the Tower, scrubbing floors, and very glad of it."),
    ], xp=40, items=[(1711, 1)],
       hints=["\"Theocritus still sets two places at the Tower's table.\""]),
])

talk("Theocritus", "!stage:azora.word", "You seem troubled.", [
    ("\"Two of my apprentices.\" Theocritus taps the table, where two places are set and untouched. \"They left in the "
     "spring, for the Defias, who pay better than I do. They're selling spells on the roads - spells they've only "
     "half learned.\"", "q_theocritus_runaways"),
    ("\"I don't want them punished. I want them back before something they've half learned goes wrong all the way.\" "
     "He looks at the door. \"Tell them that, if you find them. Tell them they can come home.\"", ""),
])
talk("Theocritus", "stage:azora.circle,!stage:azora.told", "I found your apprentices.", [
    ("Theocritus hears you out, and closes his eyes for a moment. Then he gets up and clears away the two untouched "
     "places at the table, one, then the other, very carefully.", "q_azora_told"),
    ("He gives you a scroll from the Tower's library. \"Hypnotic Pattern. A pretty spell. They'd both have learned it "
     "next year.\"", ""),
])

# ================================================================== Jasperlode
quest("jasperlode", 13, "side", "Jasperlode", [
    stage("word", "count:story:q_raelen_mine|resolved:200|resolved:201>=1", [
        ("", "Jasperlode Mine, on the eastern road, had been a good mine once."),
        ("story:q_raelen_mine", "Supervisor Raelen of the Eastvale logging camp had lost two loggers who went in after "
                                "a stray mule. The kobolds had the upper shafts now, with a geomancer, and something "
                                "with too many legs had the bottom."),
    ], hints=["\"Raelen at the logging camp won't let anyone near Jasperlode. Ask him why. He'll tell you to stay away "
              "from it. Then he'll tell you why.\""]),
    stage("geomancer", "resolved:201",
          "In Jasperlode's upper shafts, a kobold geomancer held the tunnels with fire and his diggers. He holds them no "
          "longer.",
          xp=50, hints=["\"The kobolds in Jasperlode have a hedge-mage. You can see the glow from the road at night.\""]),
    stage("fang", "resolved:200",
          "At the bottom of Jasperlode, Mother Fang, the spider queen of the mine, had webbed the deep shafts shut. What "
          "was left of the loggers, we brought up.",
          xp=80, hints=["\"Something lives at the bottom of Jasperlode. The kobolds won't go down there. That should tell "
                        "you something.\""]),
    stage("told", "story:q_jasperlode_told",
          "We told Supervisor Raelen what was at the bottom of Jasperlode. He had the loggers buried at the camp, and "
          "the mine's mouth boarded up anyway.",
          xp=30, items=[(1477, 1)],
          hints=["\"Raelen's still asking about Jasperlode.\""]),
])

talk("Supervisor Raelen", "!stage:jasperlode.word", "Why does nobody go near Jasperlode?", [
    ("\"Because I lost two loggers in it last month.\" Raelen's jaw tightens. \"A mule bolted into the mine and they "
     "went in after it. Good lads. Never came out.\"", "q_raelen_mine"),
    ("\"The kobolds hold the upper shafts - they've a hedge-mage throwing fire. And the kobolds won't go to the bottom. "
     "Whatever's down there, it frightens kobolds.\" He looks east. \"I'd like them buried, if there's anything left.\"",
     ""),
])
talk("Supervisor Raelen", "stage:jasperlode.fang,!stage:jasperlode.told", "Jasperlode is clear.", [
    ("Raelen listens, and nods, and doesn't say anything for a while. \"Thank you,\" he says at last. \"Their mothers "
     "will want to know where they're buried. Now I can tell them.\"", "q_jasperlode_told"),
    ("He hands you a scroll that came with a mage's lumber order, never collected. \"Web. Seems fitting. Use it on "
     "something that deserves it.\"", ""),
])

# ================================================================== Pumpkins
quest("pumpkins", 13, "side", "Pumpkins", [
    stage("word", "count:story:q_maclure_feud|resolved:202>=1", [
        ("", "The Maclures and the Stonefields have farmed side by side in Elwynn for three generations, and feuded for "
             "all of them."),
        ("story:q_maclure_feud", "Pa Maclure was growing pumpkins for the Brackwell fair from his grandfather's seed, "
                                 "and swore that if the Stonefields' sow so much as looked at them, there'd be bacon."),
    ], hints=["\"Pa Maclure's got a pumpkin the size of a cart. Ask him about it. Then ask him about the Stonefields. "
              "Then run.\""]),
    stage("patch", "resolved:202", [
        ("", "In the Maclure pumpkin patch, Princess, the Stonefields' prize sow, had come through the fence and was "
             "eating the fair-pumpkins, with both families shouting over her head."),
        ("story:feud_cause", "The fence had been sawn - by a Stonefield boy, so Maybell Maclure could slip through to see "
                             "him. Both fathers found out at once."),
        ("story:princess_split", "We had them split it: piglets for pumpkins, and the Maclures mend the fence."),
        ("story:princess_penned", "We walked Princess home by the ear ourselves."),
        ("story:princess_fought", "Princess charged. It didn't end well for Princess."),
    ], xp=60, hints=["\"I heard the Maclures shouting from the road this morning. And a pig. Mostly the Maclures.\""]),
    stage("told", "story:q_pumpkins_told", [
        ("", "We talked it over with Maybell Maclure afterwards."),
        ("story:feud_cause", "She said her father hadn't spoken to her for a day, and then had asked, gruffly, whether "
                             "the Stonefield boy could plough."),
    ], xp=20, items=[(2287, 2)],
       hints=["\"Maybell Maclure looks like she wants to tell somebody something.\""]),
])

talk("Pa Maclure", "!stage:pumpkins.word", "Those are big pumpkins.", [
    ("\"BIG?\" Pa Maclure swells up. \"Those are fair-pumpkins! Grandfather's seed! Brackwell fair, first prize, three "
     "years running!\" He glares across the fence. \"And if that Stonefield sow so much as LOOKS at them -\"",
     "q_maclure_feud"),
    ("\"Bacon,\" he finishes. \"That's what. Bacon.\"", ""),
])
talk("Maybell Maclure", "stage:pumpkins.patch,!stage:pumpkins.told", "How are things at home?", [
    ("Maybell goes pink to the ears. \"Pa didn't speak to me all yesterday. Not a word.\" She twists her apron. \"And "
     "then this morning, at breakfast, he asked - not looking at me - whether the Stonefield boy could plough.\" She "
     "bites her lip, trying not to smile, and failing. \"He can. He ploughs beautifully.\"", "q_pumpkins_told,lean+1"),
    ("She gives you a cloth parcel. \"Pumpkin bread. From what Princess left. Don't tell Pa.\"", ""),
])

# ================================================================== Up the Stream
quest("stream", 13, "side", "Up the Stream", [
    stage("word", "count:story:q_thomas_murlocs|resolved:195|resolved:196>=1", [
        ("", "Murlocs had come up out of Elwynn's lakes, onto the banks and the roads."),
        ("story:q_thomas_murlocs", "Guard Thomas, who keeps the bridge by Stone Cairn Lake, said they'd never come so "
                                   "far up before. They were hungry, and they were fishing the farmers' streams bare."),
    ], hints=["\"Guard Thomas on the lake bridge has been counting murlocs. Ask him the number. He'll tell you it's "
              "going up.\""]),
    stage("cairn", "resolved:195",
          "At Stone Cairn Lake, murlocs held the shore by the bridge. The shore is clear.",
          xp=40, hints=["\"The murlocs at Stone Cairn have taken the shore under the bridge. They throw rocks at the "
                        "carts.\""]),
    stage("tide", "resolved:196", [
        ("", "Where the stream runs out of Crystal Lake, a murloc tidecaller and two others were fishing a stream that "
             "the farmers' nets had already emptied."),
        ("story:tide_fed", "We left them food and stepped back. They took it and went back to the lake."),
        ("story:tide_charm", "We showed the tidecaller the fin-charm. It made a noise like a kettle, and took its people "
                             "home."),
        ("story:tide_chief", "We gurgled at them like a murloc chief. They went."),
        ("story:tide_fought", "They came at us with spears."),
    ], xp=50, hints=["\"Murlocs up the Crystal Lake stream, by the old weir. They look hungry. They always look "
                     "hungry.\""]),
    stage("told", "story:q_stream_told",
          "We told Guard Thomas the murlocs were back in their lakes. He crossed out his count and started a new one, "
          "at zero.",
          xp=20, items=[(118, 2)],
          hints=["\"Thomas is still counting murlocs.\""]),
])

talk("Guard Thomas", "!stage:stream.word", "Quiet on the bridge?", [
    ("\"Quiet? I've counted forty murlocs past this bridge since spring.\" Thomas holds up a slate covered in marks. "
     "\"They never came this far up before. The lake fish must be gone - they're fishing the farmers' streams bare.\"",
     "q_thomas_murlocs"),
    ("\"There's a lot at Stone Cairn, under the bridge. And a tidecaller up the Crystal Lake stream with a staff, "
     "which is new, and which I don't like.\"", ""),
])
talk("Guard Thomas", "stage:stream.tide,!stage:stream.told", "The murlocs have gone back to the lakes.", [
    ("Thomas wipes his slate clean with his sleeve, and draws a single line at the top of it. \"Zero,\" he says, "
     "pleased. \"We'll see how long it lasts.\"", "q_stream_told"),
    ("He gives you two draughts from the bridge-post's box. \"Regulation issue. For anyone who helps the Watch. "
     "Nobody ever does.\"", ""),
])

# ================================================================== The Eastern Woods
quest("eastwoods", 13, "side", "The Eastern Woods", [
    stage("word", "count:story:q_sara_woods|resolved:203|resolved:205>=1", [
        ("", "Elwynn's eastern woods are logging country, and the forest doesn't care for it."),
        ("story:q_sara_woods", "Sara Timberlain of the Eastvale camp said prowlers were taking the camp's dogs, and the "
                               "bears near Brackwell had stopped running from axes."),
    ], hints=["\"Sara at the logging camp has lost three dogs to the prowlers. Ask her. Don't ask her about the bears "
              "unless you have time.\""]),
    stage("prowlers", "resolved:203",
          "A pack of prowlers hunted the logging road. They hunt somewhere else now, or not at all.",
          xp=30, hints=["\"Prowlers on the logging road. Big ones. They come in from the hills when the snow's on "
                        "them.\""]),
    stage("bears", "resolved:205",
          "Near Brackwell, the bears had stopped running from the loggers. We made the woods a little quieter.",
          xp=30, hints=["\"The bears by Brackwell have gone bold. One sat on a log pile and wouldn't move all day.\""]),
    stage("told", "story:q_woods_told",
          "We told Sara Timberlain the logging road was safe. She whistled for the dogs that were left, and went back to "
          "work.",
          xp=20, items=[(2287, 2)],
          hints=["\"Sara's still keeping the dogs in at night.\""]),
])

talk("Sara Timberlain", "!stage:eastwoods.word", "How's the logging?", [
    ("\"Slow.\" Sara leans on her axe. \"Prowlers on the road took three of the camp's dogs this month. And the bears "
     "near Brackwell have stopped running from us. One sat on the log pile all day yesterday and wouldn't shift.\"",
     "q_sara_woods"),
])
talk("Sara Timberlain", "stage:eastwoods.bears,!stage:eastwoods.told", "The logging road is safe.", [
    ("Sara whistles, and the camp's last two dogs come bounding out of the bunkhouse, where they've been kept for a "
     "week. \"Go on, then,\" she tells them, and they go. She grins at you. \"Back to work.\"", "q_woods_told"),
    ("She tosses you a parcel of the camp's rations. \"Loggers eat well. It's the only perk.\"", ""),
])
