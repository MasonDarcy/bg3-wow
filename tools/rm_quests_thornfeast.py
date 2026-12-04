"""SPOILERS. Razorman Christmas's quests (tools/quests.py format; loaded with --campaign razorman as rm_quests_*.py).

The main quest runs the length of the campaign, a stage or two a zone; the side quests are the threads that run beside
it - the three tribes, the Great-father's reindeer, the orphans' letters, the Crossroads' lanterns, Quilla's lanterns -
and the contacts' quest talk (talk()) is how a few of them start. No stage pays XP: the encounters are each zone's level
(tools/rm_world.py LEVELS); the stages pay in consumables and the Journal.
"""
from quests import quest, stage, talk

# ---------------------------------------------------------------------------- the main quest
quest("rm_thornfeast", 40, "main", "Thornfeast Stolen", [
    stage("charge", "count:story:q_elder_charge|story:mangletooth_taken>=1",
          [("", "The Thornfeast tree was stolen from the Downs in the night, with every present under it, and "
                "Mangletooth the carver with them. Elder Bramblewhisk asked us to find out who did it."),
           ("story:grumble_told", "Old Grumblesnout, who was on watch, told us what he saw: iron-shod hooves in the "
                                  "dark, and wolves.")],
          hints=["\"Old Grumblesnout was on watch at the feast clearing last night. Ask him what he saw - if he'll "
                 "say.\""]),
    stage("trail", "story:taurajo_known",
          [("", "The trail led north out of the brambles. The thieves wore Kor'kron iron, and they were bound for "
                "Camp Taurajo."),
           ("story:thrall_suspected", "The buckle by the pit was Kor'kron iron - the Warchief's own guard."),
           ("story:lookout_caught", "The snowman on the ridge was a lookout in disguise, and we caught him."),
           ("story:thrall_named", "A frightened Kor'kron grunt told us whose orders they were: the Warchief's own.")],
          items=[(118, 1)],
          hints=["\"Whoever took the tree went north. Tracks like that don't come from boars.\""]),
    stage("carver", "story:mangletooth_freed",
          [("story:cage_quiet", "We got Mangletooth out of Camp Taurajo's stockade without a blow struck, and the "
                                "braves never knew."),
           ("story:cage_bloody", "We broke Mangletooth out of Camp Taurajo's stockade by force."),
           ("story:gate_quiet", "We were through Taurajo's gate before the braves knew anyone had come."),
           ("story:escaped_quiet", "We left Taurajo the way we came in: unseen."),
           ("story:taurajo_looks_away", "Commander Ahanu chose not to see us go.")],
          items=[(118, 2)], zone=42,
          hints=[(41, "\"The Kor'kron took a cage into Taurajo. A big one, with somebody in it.\""),
                 (42, "\"There's a quillboar in the stockade cage. Carves toys for the guards' children, they say.\"")]),
    stage("decree", "count:story:decree_known|resolved:320>=1",
          [("", "On the Gold Road the Warchief's tithe-men told the rest of it: Winter Veil is cancelled across the "
                "Horde, by decree, and every tree and present is to go to Orgrimmar."),
           ("story:toll_passed", "Taxmaster Grubjaw let us through the Far Watch with a tithe-man's pass.")],
          zone=43, hints=[(43, "\"The Warchief's tithe-men sit at the Far Watch, taking a cut of every cart. Winter "
                               "Veil carts most of all.\"")]),
    stage("crossroads", "count:story:crossroads_rallied|story:rider_pass|story:wind_riders_free|resolved:324>=1",
          [("", "The Crossroads stood between us and Durotar."),
           ("story:crossroads_rallied", "The Crossroads sang a carol under the decree, and we led it."),
           ("story:rider_pass", "Mankrik gave us a rider's pass for the gate of Orgrimmar.")],
          items=[(858, 1)], zone=44,
          hints=[(44, "\"The herald reads the decree at the board every morning. Every morning, the crowd gets "
                      "quieter.\"")]),
    stage("plan", "count:story:plan_masque|story:plan_sappers|story:plan_gift|story:plan_bold>=1",
          [("", "At the planning fire west of Razor Hill, Old Quillmother Sowtusk asked how we would go into "
                "Orgrimmar, and we told her."),
           ("story:plan_masque", "We would go in at the gate as Winter Revelers, singing."),
           ("story:plan_sappers", "We would go in under the Valley of Wisdom, on Kul Tiran powder."),
           ("story:plan_gift", "We would go in as a present for the Warchief, with Kreenig's band in the box."),
           ("story:plan_bold", "We would go in as we are, by the front gate.")],
          items=[(858, 2)], zone=45,
          hints=[(45, "\"There's a fire in the rocks west of here, and quillboar round it. Waiting for someone.\"")]),
    stage("inside", "resolved:335",
          "We were inside the walls of Orgrimmar on the Warchief's cancelled Winter Veil night.",
          zone=46, hints=[(46, "\"Nobody gets past the gate tonight. Gatekeeper Durza's orders.\"")]),
    stage("warchief", "resolved:342",
          [("story:thrall_redeemed", "We gave the Warchief a carved white wolf, and he took off the Great-father's "
                                     "coat and came to the feast. Winter Veil is kept again across the Horde, and "
                                     "the Thornfeast tree is going home."),
           ("story:thrall_grudging", "We faced the Warchief down in his own hold, and he gave back the tree and the "
                                     "presents and would not look at us. The decree is lifted. Thornfeast is going "
                                     "home."),
           ("story:thrall_beaten", "We fought the Warchief of Winter in Grommash Hold and beat him. The decree is "
                                   "broken, and the Thornfeast tree is going home."),
           ("story:tree_quiet", "Nobody in Orgrimmar saw the tree go: we cut it loose from under the Kor'kron's "
                                "noses."),
           ("story:presents_recovered", "The pups' presents are going home too, out of a fence's stall in the Drag."),
           ("!story:presents_recovered", "The pups' presents were never found. Mangletooth says he'll carve new "
                                         "ones.")],
          items=[(1710, 2)], zone=46,
          hints=[(46, "\"The Warchief hasn't left Grommash Hold in a month. They say he sits on the throne in "
                      "someone else's coat.\"")]),
])
talk("Elder Bramblewhisk", "!story:q_elder_charge", "What happened here, Elder?", [
    ("Bramblewhisk is quiet a while. \"Thornfeast eve,\" she says. \"The tree was up, the presents under it, the "
     "lanterns lit. In the night, the pups woke to an empty clearing. Tree, presents - and Mangletooth, who sleeps "
     "by the tree every Thornfeast to keep the pups from peeking.\"", ""),
    ("\"Old Grumblesnout was on watch. He's been at the bare clearing since, and won't talk to anyone. Somebody "
     "should make him. Go and see what can be found, little one - and if it leads north, follow it.\"",
     "q_elder_charge"),
])

# ---------------------------------------------------------------------------- the side quests
quest("rm_three_tribes", 41, "side", "Three Tribes at One Fire", [
    stage("one", "count:story:razormane_allied|story:bristleback_allied|story:durotar_razormane>=1",
          [("story:razormane_allied", "Kragtusk's Razormane of the Thorn Road swore their spears to Thornfeast."),
           ("story:bristleback_allied", "Seer Hoggra of the Bristleback read the mud for us, and the Bristleback are "
                                        "with us.")],
          hints=["\"The Razormane and the Bristleback haven't sat at one fire in a hundred years. Not since the "
                 "Downs.\""]),
    stage("two", "count:story:razormane_allied|story:bristleback_allied|story:durotar_razormane>=2",
          "A second tribe has come to the Razorfen's side.", items=[(118, 2)]),
    stage("three", "story:razormane_allied,story:bristleback_allied,story:durotar_razormane",
          "Razormane, Bristleback and Razorfen, and the Durotar Razormane with them: three tribes at one fire, for "
          "the first time since the Downs were young.", items=[(858, 2)], zone=45),
])
quest("rm_reindeer", 43, "side", "The Great-father's Reindeer", [
    stage("metzen", "story:metzen_freed",
          [("", "We found Metzen the Reindeer lost on the Gold Road and set him free. His bells are with us now."),
           ("story:metzen_hurt", "He was hurt in the fight, and limps. He'll mend.")],
          items=[(17198, 2)],
          hints=["\"Something's been ringing in the hills by the road at night. Bells. Like a sleigh's.\""]),
    stage("helper", "story:q_pipkin_asked",
          "In Orgrimmar, the Great-father's helper Pipkin told us the Kor'kron took the Great-father himself - and his "
          "coat.", zone=46),
    stage("greatfather", "story:greatfather_with_us",
          "The Great-father is out of his cage in the Valley of Spirits.", items=[(21254, 3)], zone=46,
          hints=[(46, "\"There's an old man in a cage in the Valley of Spirits. Everything round him's frozen.\"")]),
])
talk("Pipkin Frostwhistle", "!story:q_pipkin_asked", "Where would they keep the Great-father?", [
    ("\"The Valley of Spirits, I think - it went cold up there the day they took him, cold enough to frost the "
     "braziers. He can't help it, you know. Lock up winter and winter gets out.\"", ""),
    ("Pipkin twists his hat in his hands. \"If you find him, ring his bells. He'll know.\"", "q_pipkin_asked"),
])
quest("rm_letters", 45, "side", "Letters for the Warchief", [
    stage("letters", "story:letters_carried",
          "Matron Gruffhild of the Razor Hill orphanage gave us the orphans' letters to Great-father Winter, to put in "
          "the Warchief's own hands.",
          hints=["\"The orphans wrote letters to the Great-father. Somebody ought to deliver them.\""]),
    stage("delivered", "resolved:342",
          [("story:thrall_redeemed", "The Warchief read the orphans' letters - every one."),
           ("!story:thrall_redeemed", "We came to the Warchief's hold with the orphans' letters still in our pack.")],
          zone=46),
])
quest("rm_lanterns", 44, "side", "Lanterns at the Crossroads", [
    stage("saved", "story:decorations_saved",
          "The Kor'kron confiscators left the Crossroads with an empty cart.",
          hints=["\"The Kor'kron are coming for the lanterns tomorrow. Every one.\""]),
    stage("sung", "story:crossroads_rallied",
          "The Crossroads has its lanterns, and its carol.", items=[(17197, 3)]),
])
quest("rm_quilla", 40, "side", "Quilla's Lanterns", [
    stage("promise", "story:q_quilla_promise",
          "Quilla Lanternsnout made forty lanterns for the Thornfeast tree. We promised her they'd hang on it yet."),
    stage("hung", "story:tree_returned",
          "The Thornfeast tree is coming home, and Quilla's forty lanterns will hang on it.", items=[(21254, 2)],
          zone=46),
])
talk("Quilla Lanternsnout", "!story:q_quilla_promise", "We'll bring the tree home, Quilla.", [
    ("Quilla looks up at you, very serious, with a lantern in each hand. \"Promise?\"", ""),
], [
    ("We promise.", "", "\"Then I'll keep them lit until you do. Every one.\"", "q_quilla_promise"),
])
talk("Old Karg", "!story:q_karg_eitrigg,!resolved:340", "Who would know what's wrong with the Warchief?", [
    ("\"Hrm.\" Karg takes off his spectacles. \"Eitrigg. He's stood beside the Warchief since before there was a "
     "Horde to stand in. If he won't tell you, nobody will. You'll find him up in the Valley of Honor, watching the "
     "hold.\"", "q_karg_eitrigg"),
])
quest("rm_eitrigg", 46, "side", "The Warchief's Heart", [
    stage("asked", "count:story:q_karg_eitrigg|story:thrall_heart_known>=1",
          "Old Karg at the bank said that if anyone knew what was wrong with the Warchief, it was Eitrigg."),
    stage("known", "story:thrall_heart_known",
          "Eitrigg told us: the Warchief's white wolf Snowsong died at the first snow, and the next morning he "
          "cancelled Winter Veil."),
    stage("wolf", "story:new_wolf",
          "Mangletooth carved a white wolf for the Warchief, as alive as wood can be.", items=[(1710, 1)]),
])
