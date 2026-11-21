"""SPOILERS - the Badlands' villagers, each with their own talk (villagers.py; townsfolk.py builds them).
No town: Kargath is gone, and what company there is out here is scattered - the Mountaineers' lookout at the top of the
pass, Hammertoe's camp above his lost dig, the Explorers' League tents on the Uldaman road, Lotwil's camp of brass and
smoke, an orc exile at the old trading post, and an old dwarf who lives on his own in the south.
Dust, heat, drought since the quake, and the ground itself restless. Their talk is the mood of the place - never the
way through its encounters."""
from villager_defs import P

PEOPLE = [
    # (Mountaineer Pebblebitty, at the lookout on the pass, has her talk in villagers_dunmorogh.py)
    # ---------------------------------------------------------------- Hammertoe's camp
    P("Hammertoe Grez", "badlands_folk",
      ["\"Grez. Hammertoe Grez. That WAS my dig down there, before it wasn't.\"",
       "\"Keep your voice down. Sound carries in the rock. Everything carries in the rock, lately.\""],
      [("What were you digging for?", "\"Titan work. Doors, under the stone - the League's been after them since before "
                                      "you were born. I found a lintel. I should have left it alone.\"")],
      [("(Read the old marks on the stone he's been copying.)", "History", 13),
       ("(Help him patch the torn canvas before the afternoon wind.)", "Athletics", 12)],
      "Hammertoe grunts, which from him is warmth. A few coins out of the dig's strongbox. \"Wages. You'd have earned "
      "them.\"",
      "\"Hm. Leave it, then.\" He goes back to his notes.",
      "\"Still copying marks. Still not going back down there.\""),
    # ---------------------------------------------------------------- the League camp on the Uldaman road
    P("Prospector Ryedol", "badlands_folk",
      ["\"Ryedol, Explorers' League. Uldaman's down that road. Don't go in. I mean it. Don't.\"",
       "\"A traveller! Sit. Have some water. Not too much. Have SOME water.\""],
      [("What's in Uldaman?", "\"Halls older than Ironforge, and troggs in all of them. They come up out of it like "
                              "water out of a spring. More of them every month, and thinner.\"")],
      [("(Tell him which of his finds is the real treasure and which is just a pretty rock.)", "Investigation", 13),
       ("(Spot the trogg tracks round the camp he's missed.)", "Survival", 12)],
      "Ryedol claps you on the shoulder. \"League material!\" A few coins pressed on you. \"Expenses. The League's "
      "very generous with expenses. Eventually.\"",
      "\"Hm. No, I don't think so.\" He frowns at the rock.",
      "\"Still cataloguing. Still not going in.\""),
    P("Sigrun Ironhew", "badlands_folk",
      ["\"Ironhew. I keep the camp, and I keep Ryedol from walking into Uldaman to see what's making the noise.\"",
       "\"Water's rationed. Food's rationed. Patience is rationed. What do you need?\""],
      [("Is it hard, keeping the camp?", "\"The heat, the dust, the troggs, and a prospector who thinks danger is "
                                         "a kind of rock. Hard? It's the best job I've ever had.\"")],
      [("(Help her ration the water so it lasts to the next supply cart.)", "Investigation", 12),
       ("(Talk Ryedol out of his latest idea, for her.)", "Persuasion", 13)],
      "Sigrun grins, sun-cracked. \"I owe you.\" A few coins pressed on you. \"Don't tell Ryedol where you got them.\"",
      "\"Hm. Not today.\" She goes back to counting waterskins.",
      "\"Water's lasting. Ryedol's still here. Good week.\""),
    # ---------------------------------------------------------------- Lotwil's camp
    P("Lotwil Veriatus", "badlands_folk",
      ["\"Veriatus! Lotwil Veriatus! Inventor, engineer, and, ah, temporarily short of one siege golem.\"",
       "\"Don't touch anything. Especially that. ESPECIALLY that.\""],
      [("What do you build out here?", "\"Things too big and too loud for Tinker Town! The Badlands are perfect - "
                                       "nobody to complain, nothing to knock over, and the sun runs the boilers for "
                                       "free.\"")],
      [("(Find the leaking valve on his boiler before it whistles itself apart.)", "Investigation", 13),
       ("(Hold the strut steady while he welds.)", "Athletics", 12)],
      "Lotwil beams through his goggles. \"An engineer's hands!\" A few coins, slightly singed. \"Consultancy fee!\"",
      "Something goes bang. \"...Lucien!\" Lotwil calls.",
      "\"Boilers holding. Most of them.\""),
    P("Lucien Tosselwrench", "badlands_folk",
      ["\"Tosselwrench. I'm Lotwil's assistant. Which means I'm the one who reads the instructions.\"",
       "\"If something's on fire, tell me. If it's on fire and singing, tell Lotwil - that one's his.\""],
      [("Is it hard, working for Lotwil?", "\"He has a brilliant idea every morning and I spend every afternoon putting "
                                           "it out. I wouldn't work for anyone else in the world.\"")],
      [("(Untangle the wiring diagram he's been staring at all day.)", "Arcana", 13),
       ("(Sort his scattered tools back into their right places.)", "Investigation", 12)],
      "Lucien sighs with relief. \"Thank you. Truly.\" A few coins from the camp's tin. \"Don't tell Lotwil it was "
      "this easy.\"",
      "\"Hm. Back to the instructions.\" He picks them up again.",
      "\"Nothing's on fire. I'm suspicious.\""),
    # ---------------------------------------------------------------- the old trading post (its goblins are gone)
    P("Martek the Exiled", "badlands_folk",
      ["\"Martek. The Exiled. The Horde had a word for me and that was it. You may sit.\"",
       "\"You're far from your people. So am I. Water?\""],
      [("Why were you exiled?", "\"I would not do a thing I was ordered to do. It was the right thing not to do. "
                                "That has never once stopped anyone being exiled.\"")],
      [("(Sit with him in silence, the way he seems to want.)", "Insight", 12),
       ("(Help him mend the old shield he's working on.)", "Sleight of Hand", 13)],
      "Martek nods, slowly. \"You are good company.\" A few coins, pressed into your hand. \"Take them. I've nowhere to "
      "spend them.\"",
      "\"Hm.\" He goes back to the shield, and the silence.",
      "\"The shield is mended. Sit, if you like.\""),
    # ---------------------------------------------------------------- the south
    P("Theldurin the Lost", "badlands_folk",
      ["\"Theldurin. They call me the Lost. I'm not lost. I know exactly where I am. It's everyone else who's lost.\"",
       "\"Watch your step. The ground's been moving since the quake.\""],
      [("Why do you live out here?", "\"Because the Badlands are honest. Everything out here wants to kill you, and "
                                     "says so. Try that in Ironforge.\"")],
      [("(Tell him where the water's gone since the quake.)", "Nature", 13),
       ("(Sit through his whole story without interrupting.)", "Insight", 12)],
      "Theldurin chuckles, dry as the dust. \"You listen. That's rare.\" A few coins pressed on you. \"I never spend "
      "them anyway.\"",
      "\"Hm. Young folk.\" He goes back to watching the hills.",
      "\"Still not lost.\""),
]
