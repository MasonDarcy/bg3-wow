"""SPOILERS - the endgame capitals' villagers: the party's contacts, the only friendly faces in the Undercity, Thunder
Bluff and Orgrimmar (villagers.py; townsfolk.py builds them; tools/endgame.py CONTACTS spawns them by each city's portal
keeper). Their quests are in tools/quests_undercity.py, quests_thunderbluff.py and quests_orgrimmar.py.

  the Undercity   Magus Ilsabet Crane (she), a Kirin Tor mage hiding in the portal room, who found out about the plague;
                  Tobin Ashgrave (he), a Deathguard who walked away from his post and won't go back
  Thunder Bluff   Envoy Garrel Thane (he), Lady Proudmoore's envoy from Theramore, sent to deny a war nobody is planning;
                  Talo Mistrunner (she), a tauren druid of the Cenarion Circle, who thinks the war is a lie
  Orgrimmar       Brother Aldous Venn (he), an Argent Dawn emissary who came to talk peace and is still waiting;
                  Fizzlecog Brightwire (he), a Steamwheedle goblin who sells to everyone and hears everything
Their talk is the mood of the city - never the way through its encounters."""
from villager_defs import P

PEOPLE = [
    # ---------------------------------------------------------------- the Undercity
    P("Magus Ilsabet Crane", "undercity_contact",
      ["\"Shut the door. Thank you. Ilsabet Crane, Kirin Tor - and if anyone asks, I'm a very lifelike statue.\"",
       "\"You're breathing too loudly. Everyone does, the first day. Sit.\""],
      [("How did a Kirin Tor mage end up down here?", "\"A portal, a disguise, and a great deal of nerve, most of it "
                                                      "spent. Dalaran wanted eyes in the Undercity. I volunteered "
                                                      "before I'd thought it through.\""),
       ("What's it like, living among the Forsaken?", "\"Quiet. Cold. And sad, mostly - which nobody warned me about. "
                                                     "They remember everything they lost, and they're not allowed to "
                                                     "say so.\"")],
      [("(Check her disguise for the places the powder has worn through.)", "Investigation", 14),
       ("(Tell her about Dalaran's towers as you last saw them.)", "Persuasion", 14)],
      "Ilsabet lets out a breath she seems to have been holding for a month. From a hidden pocket, a small dark "
      "vial. \"Grave Ward. The Apothecaries brew it for themselves. I thought it only fair to borrow some.\"",
      "\"Never mind. I'll manage.\" She goes back to watching the door.",
      "\"Still here. Still a statue. Go carefully out there.\""),
    P("Tobin Ashgrave", "undercity_contact",
      ["\"Ashgrave. I was Deathguard at the Brill gate, once. Then I wasn't. Don't tell anyone where I am.\"",
       "\"The living. Here. I've stopped being surprised by anything, so - hello.\""],
      [("Why did you leave your post?", "\"They told us to stop counting the people who went into the Apothecarium "
                                       "and didn't come out. I'm not good at not counting.\"")],
      [("(Help him mend the strap of his old Deathguard shield.)", "Athletics", 14),
       ("(Ask him what he remembers of Brill before the plague - and listen.)", "Insight", 14)],
      "Tobin nods slowly, as if he's decided something about you. A little dark bottle comes out of his coat. "
      "\"Grave Ward. Took it off a dead Apothecary. Well. A deader one.\"",
      "\"Hm.\" He pulls his hood back up and looks away.",
      "\"Still not counting. Still not going back.\""),
    # ---------------------------------------------------------------- Thunder Bluff
    P("Envoy Garrel Thane", "thunderbluff_contact",
      ["\"Thane, envoy of Theramore. Lady Proudmoore sent me to tell the tauren we're not marching on them. They're "
       "not listening.\"",
       "\"Ah - more of us. Good. Stand where the Bluffwatchers can't see you from the lift.\""],
      [("Why won't the tauren listen to you?", "\"Because someone got to their chieftain first, with a better story. "
                                               "Mine's only true. Theirs has an army in it.\"")],
      [("(Help him redraft the letter to the High Chieftain, plainer this time.)", "Persuasion", 14),
       ("(Notice who has been watching his tent, and from where.)", "Perception", 14)],
      "Thane clasps your hand like a man who hasn't had good news in a while. From his pack, a stoppered flask. "
      "\"Elixir of Vigour. Theramore issue. Jaina would want you to have it.\"",
      "\"Never mind. I'll keep writing.\" He picks up his pen.",
      "\"Still writing letters. One day someone will read one.\""),
    P("Talo Mistrunner", "thunderbluff_contact",
      ["\"Talo Mistrunner, of the Cenarion Circle. The Circle answers to no city. Today that means I can stand next "
       "to you.\"",
       "\"Hush - listen to the wind for a moment. There. It doesn't smell of war. Only the drums do.\""],
      [("Does the Circle believe in this war?", "\"The Circle believes in the land. The land says nothing about an "
                                                "Alliance army. Somebody else has been doing all the talking.\"")],
      [("(Sit with her and listen to the wind off the mesa.)", "Nature", 14),
       ("(Help her calm the kodo that has been stamping by the bank all morning.)", "Animal Handling", 14)],
      "Talo smiles, slow as a sunrise. From her travelling pack, a flask that smells of green things. \"Vigour, "
      "brewed in the Moonglade. The Earth Mother keep you.\"",
      "\"Another time.\" She turns her face back into the wind.",
      "\"The wind's still clean. The drums are still loud.\""),
    # ---------------------------------------------------------------- Orgrimmar
    P("Brother Aldous Venn", "orgrimmar_contact",
      ["\"Brother Aldous, of the Argent Dawn. I came to speak to the Warchief about peace. I have been waiting four "
       "months.\"",
       "\"Peace be with you. Or, failing that, a quiet corner. This is the quiet corner.\""],
      [("Why would the Argent Dawn talk to the Horde?", "\"Because the Scourge doesn't care what colour your banner "
                                                        "is. Neither do we, when it comes to that.\"")],
      [("(Pray with him - or at least sit quietly while he does.)", "Religion", 14),
       ("(Help him write his daily petition to the Warchief, in better Orcish.)", "History", 14)],
      "Aldous blesses you, and means it. Then, a little sheepishly, a red potion from his satchel. \"For emergencies. "
      "Every day here is one.\"",
      "\"Peace be with you anyway.\" He goes back to his prayers.",
      "\"Still waiting. The Light is patient. I am trying to be.\""),
    P("Fizzlecog Brightwire", "orgrimmar_contact",
      ["\"Brightwire! Steamwheedle Cartel! Neutral as a brick, friend, and twice as cheap.\"",
       "\"Alliance in Orgrimmar. Bold! Bad for business, but bold. What're you buying?\""],
      [("Who do you sell to?", "\"Everybody. Grunts, shamans, the Kor'kron, the reagent fellow in the Cleft. Money's "
                               "the one thing in this city that doesn't take sides.\"")],
      [("(Haggle him down on a crate of fuses, for the fun of it.)", "Persuasion", 14),
       ("(Spot which of his gears are honest brass and which are painted lead.)", "Investigation", 14)],
      "Fizzlecog cackles and slaps you on the back. \"A natural!\" A red potion appears from somewhere in his coat. "
      "\"On the house. Don't tell the house.\"",
      "\"Eh. No deal, then.\" He's already looking for another customer.",
      "\"Still selling. Still neutral. Still alive, which is the main thing.\""),
]
