"""SPOILERS. Dun Morogh's quests (the framework: tools/quests.py). XP here: 120 of the zone's 600 - its encounters pay
the other 480 (tools/dunmorogh.py). The Coppervein Claim and the Tinker's Apprentice (tools/quests_coldridge.py) run on
into this zone, and pay 35 of it.

  The Frostmane War (main)        a war-chief gathering the tribe: his outriders, his seers and the weed he feeds them,
                                  his camp - and him
  Trouble at Amberstill (side)    a ranch's bad winter: a maddened boar, a thief in the stores
  The Old Yeti (side)             a hunter's legend, and the thing asleep in the cave
  The Skinner's Needle (side)     a dead hunter the wendigos are blamed for

Every stage can also be reached by playing the zone as it comes; the quest-givers and finds add what the party knows.
"""
from quests import place, quest, stage, talk

# Vejrek's war camp, seen from the rocks before anyone sees you (well outside its aggro range)
place("vejrek_camp", 0, -5782.5, 428.6, 426.6, 45.0, "",
      "Smoke and the stink of curing hides: Vejrek's war camp, below in the rocks. Skinners at their racks, and in the "
      "middle of it all a throne of stacked ram skulls.")
# Old Icebeard's cave mouth
place("icebeard_cave", 0, -5656.0, -96.0, 419.2, 30.0, "",
      "The cave breathes out cold, slow and regular, like something very large asleep.")

# ================================================================== The Frostmane War
quest("frost_war", 2, "main", "The Frostmane War", [
    stage("road", "count:story:q_lolo_war|resolved:23|resolved:11|resolved:16>=1",
          "In Dun Morogh, a Frostmane war-chief called Vejrek was gathering the tribe to him. His outriders tolled the "
          "road, and his name was on every troll's lips.",
          hints=["\"Lookout Captain Longstriker at the Brotherhood post says the trolls are gathering. Ask her - she's "
                 "the only one there, so she'll have time.\""]),
    stage("seers", "resolved:11", [
        ("", "On Shimmer Ridge, three Frostmane seers chewed shimmerweed and listened to the loa."),
        ("story:seers_vision", "We breathed the smoke with them and saw a troll in a crown of frozen bone, asleep on a "
                               "throne of ram skulls, and the ice cracking under his feet."),
        ("story:seers_turn", "The weed rotting their minds came from their own chief, more every moon. The seers know "
                             "it now."),
        ("story:seers_dead", "It came to blood on the ridge. The seers will see nothing more."),
    ], xp=15, hints=["\"There are troll seers up on Shimmer Ridge, the hunters say, breathing smoke and staring at "
                     "nothing for days on end. Whatever they see, Vejrek wants to hear it.\""]),
    stage("weed", "count:found:shimmerweed|story:seers_turn|resolved:16>=1", [
        ("found:shimmerweed", "At a cold fire we found black shimmerweed bundled for carrying - far more than any seer "
                              "needs, and cut in the lowlands, not on the ridge. Someone was taking it up to them."),
        ("story:seers_turn,!found:shimmerweed", "Vejrek fed his seers the weed himself, and they dreamed what he wanted "
                                                "dreamed."),
    ], xp=10, hints=["\"Whatever those seers chew, it doesn't grow on the ridge. Somebody's carrying it up there - "
                     "the hunters have seen the cold fires along the way.\""]),
    stage("camp", "count:found:frostmane_map|found:neat_wound|reached:vejrek_camp|resolved:23|resolved:16>=1", [
        ("reached:vejrek_camp", "We watched Vejrek's war camp from the rocks: skinners at their racks, and a throne of "
                                "ram skulls."),
        ("found:frostmane_map", "We found a hide map of his caves, with his bed marked."),
        ("found:neat_wound", "A hunter by the wendigo den had been killed with a needle, not claws. A skinner's needle."),
        ("story:salt_toll", "We paid his outriders the old toll, in salt. They hadn't been paid properly in years."),
        ("story:outriders_dead", "We cut his outriders down on the road."),
        ("story:toll_paid", "We paid his outriders' toll, and went on up the road."),
    ], xp=10, hints=["\"Vejrek's camp is up in the rocks north of the road, past his outriders. Lolo says to have a look "
                     "at it before you walk into it. Lolo says that about everything.\""]),
    stage("vejrek", "resolved:16", [
        ("", "In the high camp, Vejrek - crowned in frozen bone, on a throne of ram skulls - meant to rule the whole "
             "Frostmane tribe."),
        ("story:grik_hunts_vejrek", "Grik'nir the Cold had got there before us, and lost. Vejrek wore his claws."),
        ("story:vejrek_rises", "We told him Grik'nir was weak. He liked that very much."),
        ("story:vejrek_shamed", "His own seers' weed undid him. His skinners walked out, and so did he."),
        ("story:vejrek_dead", "Vejrek is dead."),
    ], xp=20, hints=["\"The Brotherhood won't go up after Vejrek - not enough of them. Somebody will have to, before the "
                     "tribe's all his.\""]),
    stage("after", "story:q_lolo_after", [
        ("!story:vejrek_rises", "Lolo Longstriker heard us out and sent a runner to Ironforge: the Frostmane war-chief is "
                                "gone, and the road is open."),
        ("story:vejrek_rises", "Lolo Longstriker heard us out, went quite pale, and sent a runner to Ironforge to double "
                               "the Watch on the road."),
        ("story:seers_turn,story:vejrek_gone", "The seers on Shimmer Ridge dream with clear eyes now, and the "
                                               "Frostmane's war-chief is gone. Whatever the tribe becomes, it will "
                                               "decide for itself."),
    ], xp=10, items=[(858, 1)],
       hints=["\"Lolo's asking after whoever went up to the high camp. Wants the story for her report, she says - and "
              "to say thank you, which she's terrible at.\""]),
])

talk("Lookout Captain Lolo Longstriker", "!stage:frost_war.road", "What are the trolls up to?", [
    ("\"Gathering.\" Lolo doesn't take her eyes off the ridge. \"Frostmane used to be twenty families who hated each "
     "other. Now there's one war-chief - Vejrek - and every family that won't bend the knee finds its camp burned.\"",
     "q_lolo_war"),
    ("\"His outriders sit on the road taking a toll and calling it his. His seers sit on Shimmer Ridge seeing whatever "
     "he tells them to see. And he sits in the high camp, north, in the rocks, on a chair made of ram skulls.\" She "
     "finally looks at you. \"If you go up there, look before you walk in. That's not advice, that's an order. I just "
     "can't enforce it.\"", ""),
])
talk("Lookout Captain Lolo Longstriker", "stage:frost_war.vejrek,!stage:frost_war.after,!story:vejrek_rises",
     "Vejrek won't be gathering the tribe any more.", [
    ("Lolo hears all of it standing up, which for her is a mark of respect. When you're done she writes three lines on "
     "a slate, rubs one out, and writes it again. \"Runner goes to Ironforge tonight. The road's open.\"",
     "q_lolo_after"),
    ("She digs a potion out of the Brotherhood's own stores and holds it out, not quite looking at you. \"Thorium "
     "Brotherhood says thank you. I'm the Brotherhood, so. Thank you.\"", ""),
])
talk("Lookout Captain Lolo Longstriker", "stage:frost_war.vejrek,!stage:frost_war.after,story:vejrek_rises",
     "I talked with Vejrek. I... may have told him Grik'nir was weak.", [
    ("Lolo looks at you for a long moment. \"You told the troll who wants to rule every troll on this mountain,\" she "
     "says, slowly, \"that the only chief standing in his way was WEAK.\" She writes something on her slate and "
     "underlines it twice. \"Runner goes to Ironforge tonight. They'll want to double the Watch.\"", "q_lolo_after"),
    ("She sighs, and digs out a potion anyway. \"You came back and told me. Most wouldn't have. Take it - you'll need "
     "it more than I will, if he comes down the road.\"", ""),
])

# ================================================================== Trouble at Amberstill
quest("ranch", 2, "side", "Trouble at Amberstill", [
    stage("word", "count:story:q_veron|resolved:21|resolved:24>=1",
          "The Amberstill ranch was having a bad winter: a maddened boar through the fences, and something raiding the "
          "stores at night.",
          hints=["\"The Amberstills are having a time of it. Veron's mending fences faster than he can build them.\""]),
    stage("boar", "resolved:21",
          "The boar that broke the Amberstills' fences had arrowheads in its hide - somebody had been shooting at it "
          "for days, and missing whatever mattered.",
          xp=5, hints=["\"There's a crag boar the size of a cart loose by the ranch. Roaring. Somebody's been shooting at "
                       "it - badly.\""]),
    stage("thief", "resolved:24",
          "The thief in the Amberstills' stores was a young black bear, with its head stuck in a hunter's pack.",
          xp=5, hints=["\"Something gets into the Amberstills' stores every night. Leaves the lock alone and goes "
                       "through the wall. Rudra's sure it's honey it's after.\""]),
    stage("told", "story:q_rudra_fed",
          "Rudra Amberstill fed us until we couldn't move, and sent us off with a parcel for the road.",
          xp=5, items=[(2287, 2)],
          hints=["\"Rudra Amberstill wants to feed whoever saw to the boar and the bear. Rudra wants to feed everyone. "
                 "Go hungry.\""]),
])

talk("Veron Amberstill", "!stage:ranch.word", "Trouble at the ranch?", [
    ("Veron leans on the fence post, which leans back. \"Trouble. Aye. A crag boar the size of a cart came through the "
     "south fence a week ago and keeps coming back for more. Somebody's been shooting at it, and all they've done is "
     "make it angry.\"", "q_veron"),
    ("\"And something's in the stores of a night. Doesn't touch the lock - goes through the wall. Mother says it's after "
     "her honey, and she's usually right about honey.\"", ""),
])
talk("Rudra Amberstill", "stage:ranch.thief,!stage:ranch.told", "The boar and the bear won't trouble the ranch again.", [
    ("Rudra Amberstill looks you up and down and decides, immediately and permanently, that you're too thin. \"Sit. "
     "Sit! Veron, a plate. Two plates.\"", "q_rudra_fed"),
    ("A great deal later, with a parcel of meat wrapped in cloth pressed into your arms, you are allowed to leave. "
     "\"Come back when you're hungry,\" she says. \"Which you will be. You're too thin.\"", ""),
])

# ================================================================== The Old Yeti
quest("icebeard", 2, "side", "The Old Yeti", [
    stage("legend", "count:story:q_tundra_legend|reached:icebeard_cave|resolved:13>=1", [
        ("story:q_tundra_legend", "Tundra MacGrann told us about Old Icebeard: a yeti older than the lake, asleep in a "
                                  "cave in the hills, that hunters' grandfathers swore they'd seen."),
        ("!story:q_tundra_legend", "In the hills there was a cave the hunters didn't go near."),
    ], hints=["\"Ask Tundra MacGrann about Old Icebeard, if you want to lose an afternoon. Every hunter on the mountain "
              "has a grandfather who saw him.\""]),
    stage("cave", "count:reached:icebeard_cave|resolved:13>=1",
          "We found the cave. It breathed out cold, slow and regular, like something very large asleep."),
    stage("yeti", "resolved:13", "Old Icebeard was real, and he was no legend. We stood in his cave and lived to say so.",
          hints=["\"Nobody's been inside Icebeard's cave in a hundred years. Nobody who said so, anyway.\""]),
    stage("told", "story:q_tundra_told", "We told Tundra MacGrann that Old Icebeard was real. He believed every word.",
          items=[(118, 1)], hints=["\"Tundra MacGrann would give his best bow to hear that someone's actually seen Old "
                                   "Icebeard.\""]),
])

talk("Tundra MacGrann", "!stage:icebeard.legend", "You're a hunter. What's the oldest thing on this mountain?", [
    ("Tundra grins without looking away from the tree line. \"Old Icebeard. Yeti. Older than the lake, my granda said, "
     "and my granda's granda said the same.\" He lowers his voice, as if the yeti might hear. \"Asleep, mostly. In a "
     "cave in the hills south of the road. Breathes out cold you can feel from the trail.\"", "q_tundra_legend"),
    ("\"Never seen him myself. Nobody has, that's alive. But I've felt that cold.\"", ""),
])
talk("Tundra MacGrann", "stage:icebeard.yeti,!stage:icebeard.told", "I've been inside Old Icebeard's cave.", [
    ("Tundra goes perfectly still - and then grabs you by both shoulders. \"You SAW him? He's real? Tell it slow. "
     "Leave nothing out.\" You tell it slow. He leaves nothing out either: he makes you tell it twice.",
     "q_tundra_told"),
    ("Afterwards he presses a bottle into your hand. \"Healing draught. My granda's recipe. He'd have wanted the one who "
     "saw Icebeard to have it.\"", ""),
])

# ================================================================== The Skinner's Needle
quest("needle", 2, "side", "The Skinner's Needle", [
    stage("body", "count:found:neat_wound|resolved:12>=1", [
        ("found:neat_wound", "Near the wendigo den lay a dead hunter. The wound that killed him was neat - a needle's, "
                             "not claws."),
        ("!found:neat_wound", "The hunters blamed the wendigos of the Grizzled Den for every death in those hills."),
    ], hints=["\"Another hunter dead up by the wendigo den. Everyone says wendigo. Thamner Pol, who laid him out, isn't "
              "saying anything at all.\""]),
    stage("den", "resolved:12", "The wendigos of the Grizzled Den had a lame alpha, and its pack fed it. Whatever "
                                "killed the hunters, it wasn't a wendigo hunting.",
          hints=["\"The wendigo den's south of Shimmer Ridge, in the dark under the hill. Mind the old one. It howls.\""]),
    stage("healer", "story:q_thamner_needle",
          "Thamner Pol, the healer in Kharanos, told us what he'd seen laying the hunters out: a skinner's needle, "
          "Frostmane-made. Vejrek's skinners were killing hunters for their furs, and letting the wendigos take the "
          "blame.", xp=5,
          hints=["\"Thamner Pol laid out every hunter that came down off that hill this winter. He has opinions about "
                 "it. Ask her quietly.\""]),
])

talk("Thamner Pol", "stage:needle.den,!stage:needle.healer", "The hunters by the wendigo den - what killed them?", [
    ("Thamner Pol stops rolling bandages. \"Ask me quietly, and I'll tell you quietly.\" He draws a line on the back "
     "of his hand with one fingernail. \"Wendigos tear. These were opened, neat as a seam. A long needle, the kind you "
     "push through hide to lace it. I've seen the Frostmane use them.\"", "q_thamner_needle"),
    ("\"Somebody's killing hunters for their furs and letting the wendigos carry the blame. And the furs are going "
     "north, to whoever's sitting on the chair of skulls.\" He goes back to his bandages. \"You didn't hear it from "
     "me. I have to stitch up everyone, trolls included.\"", ""),
])
