"""SPOILERS - Razorman Christmas's villagers: the party's contacts on the road north (with --campaign razorman this
module stands in under the name `villagers`, tools/campaign.py; tools/townsfolk.py builds their talk; tools/rm_endgame.py
CONTACTS spawns them). Their quest talk is in tools/rm_quests_*.py. The rest of the road's villagers talk by their roles
(tools/rm_townsfolk.py).

  the Downs        Elder Bramblewhisk (she), the eldest of the Razorfen at the Thornfeast fire;
                   Quilla Lanternsnout (she), a pup who makes the Thornfeast lanterns, and wants to come
  Camp Taurajo     Snarlwick Burrowfoot (he), a Razorfen scout watching the camp from the grass
  the Crossroads   Ziggle Sparkwhistle (she), a Smokywood goblin with nothing to sell, hiding from the Kor'kron
  Razor Hill       Grizzle Thornhide (he), a Razorfen runner carrying word between the camps
  Orgrimmar        Pipkin Frostwhistle (he), one of Great-father Winter's helpers, stranded in the city;
                   Old Karg (he), the bank's oldest clerk, who remembers every Winter Veil there's been
Their talk is the mood of the road - never the way through its encounters."""
from villager_defs import P

PEOPLE = [
    # ---------------------------------------------------------------- the Downs
    P("Elder Bramblewhisk", "rm_contact_razorfen",
      ["\"Little one. Come and sit by what's left of the fire. Thornfeast without a tree - I never thought I'd see "
       "it.\"",
       "\"Agamaggan's tusks, you're still here. Good. Sit.\""],
      [("What is Thornfeast, to the Razorfen?", "\"The longest night. We bring a thorn tree into the clearing and hang "
                                               "it with bones and berries and the pups' lanterns, and Mangletooth "
                                               "carves a toy for every pup, and we stay up until the sun comes back. "
                                               "It's how we know it will.\""),
       ("Who would steal a tree?", "\"Somebody who's never had one, maybe. Or somebody who had one taken.\" She pokes "
                                   "the embers. \"In my experience, those are the ones.\"")],
      [("(Help her bank the fire so it lasts the night.)", "Survival", 12),
       ("(Listen to her story of the first Thornfeast - all of it.)", "Insight", 12)],
      "Bramblewhisk nods slowly. From her hides comes a little red flask. \"For the road. Bring them home, little "
      "one.\"",
      "\"Hm. The young never sit still.\" She turns back to the embers.",
      "\"Go on, then. North. Agamaggan watch you.\""),
    P("Quilla Lanternsnout", "rm_contact_razorfen",
      ["\"I made forty lanterns for the tree! Forty! And then there wasn't a tree.\"",
       "\"Are you going after them? Are you? Can I come?\""],
      [("Why lanterns?", "\"So Agamaggan can find the Downs in the dark! Everyone knows that.\""),
       ("You can't come, Quilla.", "\"I KNOW.\" A big sniff. \"I'll keep the lanterns lit, then. For when you come "
                                   "back.\"")],
      [("(Help her hang a lantern on the bare thorn bush.)", "Acrobatics", 11),
       ("(Promise her a lantern from Orgrimmar.)", "Persuasion", 12)],
      "Quilla throws her arms round your middle. When she lets go there's a red flask in your hand. \"Elder "
      "Bramblewhisk said give it to someone brave.\"",
      "\"Fine. FINE.\" She stomps off to sulk among her lanterns.",
      "\"I'm keeping them lit! Every one!\""),
    # ---------------------------------------------------------------- Camp Taurajo
    P("Snarlwick Burrowfoot", "rm_contact_razorfen",
      ["\"Down! Down in the grass. They've got eyes on the palisade, and they're not all tauren.\"",
       "\"Three days I've been lying in this grass watching that camp. Three days. My bristles have bristles.\""],
      [("What have you seen?", "\"Kor'kron coming and going. Wagons in - presents, crates, ours among them. And they "
                               "took a cage in. A big one.\""),
       ("Why not go in yourself?", "\"Me? I'm a scout. I look at things. Going in is for heroes, and idiots, and "
                                   "you look like at least one of those.\"")],
      [("(Lie in the grass with him and count the guards.)", "Stealth", 13),
       ("(Share your rations.)", "Persuasion", 12)],
      "Snarlwick grunts, and rolls over, and hands you a flask out of his pack. \"Here. I can't drink it lying down.\"",
      "\"Shh! Go away. You're louder than a kodo.\"",
      "\"Still watching. Somebody has to.\""),
    # ---------------------------------------------------------------- the Crossroads
    P("Ziggle Sparkwhistle", "rm_contact_horde",
      ["\"Psst. Over here. Ziggle Sparkwhistle, Smokywood Pastures - formerly. Currently: hiding.\"",
       "\"You haven't seen a Kor'kron with a clipboard, have you? He wants my lanterns.\""],
      [("Why are you hiding?", "\"I came to sell Winter Veil to the Crossroads. Then there wasn't one. Then they "
                               "confiscated my stock. Now I owe Smokywood for forty crates of tinsel that belong to "
                               "the Warchief.\""),
       ("What's the Crossroads like, this winter?", "\"Grim. Everybody wants a carol and nobody dares. I give it a "
                                                    "week before somebody starts singing.\"")],
      [("(Help her count what's left of her stock.)", "Investigation", 13),
       ("(Sell her on the idea that Winter Veil isn't over yet.)", "Persuasion", 14)],
      "Ziggle brightens up like one of her own lanterns. \"You're good for business, you know that?\" A red flask, "
      "from a crate marked TINSEL. \"Emergency stock.\"",
      "\"Never mind. I'll just stay hidden. Forever.\"",
      "\"Still here. Still hiding. Business is - well. You know.\""),
    # ---------------------------------------------------------------- Razor Hill
    P("Grizzle Thornhide", "rm_contact_razorfen",
      ["\"You made it to Durotar! Old Sowtusk said you would. I said you'd be eaten by a crocolisk. I owe her a "
       "carrot.\"",
       "\"Running messages between the camps. The Razormane are hungry, the garrison's sullen, and Orgrimmar's "
       "lit up like a Winter Veil tree. Make of that what you will.\""],
      [("Lit up?", "\"Every lantern taken from the Horde this winter is in that city. You can see it from the "
                   "hills at night.\""),
       ("Is the Quillmother here?", "\"Carried all the way from the Downs in a litter, and complained about every "
                                    "bump. She's waiting for you at the fire, west of here.\"")],
      [("(Race him to the top of the ridge.)", "Athletics", 14),
       ("(Ask about the paths up into the hills.)", "Survival", 13)],
      "Grizzle laughs, and slaps your shoulder, and digs a flask out of his runner's pouch. \"For the city. You'll "
      "need it.\"",
      "\"Later! I've messages to run.\"",
      "\"Off you go. North. Mind the Kor'kron.\""),
    # ---------------------------------------------------------------- Orgrimmar
    P("Pipkin Frostwhistle", "rm_contact_horde",
      ["\"Oh thank the snows. You're not Kor'kron. Pipkin Frostwhistle, Great-father Winter's helper. I'm stuck.\"",
       "\"Have you seen him? Big, white beard, laughs a lot? He came to Orgrimmar to talk to the Warchief and he never "
       "came out.\""],
      [("What happened to the Great-father?", "\"We came with the sleigh to see if the Warchief was all right - he "
                                              "always used to love Winter Veil. And the Kor'kron took the Great-"
                                              "father, and his coat, and I hid in a barrel.\""),
       ("Why would the Warchief take his coat?", "\"I don't know! It's a very good coat.\"")],
      [("(Help him out of the barrel.)", "Athletics", 13),
       ("(Calm him down.)", "Insight", 14)],
      "Pipkin wipes his nose on his sleeve, and presses a flask into your hands. \"From the Great-father's own sack. "
      "He'd want you to have it.\"",
      "\"I'll stay in the barrel.\" He does.",
      "\"Find him. Please.\""),
    P("Old Karg", "rm_contact_horde",
      ["\"Hrm. A quillboar at the bank. Forty years I've clerked here, and that's a first.\"",
       "\"Old Karg, clerk. If you want to know anything about this city, ask. If you want money, ask somebody "
       "else.\""],
      [("Was Orgrimmar always like this in winter?", "\"Never. The Warchief built this city with lanterns on every "
                                                     "spike, the first winter we had it. He gave out the presents "
                                                     "himself. Something's broken in him this year.\""),
       ("Do you know Eitrigg?", "\"Everyone knows Eitrigg. Stands up in the Valley of Honor, watching the hold. If "
                                "anyone knows what's wrong with the Warchief, he does.\"")],
      [("(Let him tell you about the first Winter Veil in Orgrimmar.)", "History", 13),
       ("(Help him find the ledger he's lost.)", "Investigation", 14)],
      "\"Hrm.\" Karg looks at you over his spectacles, and something like approval crosses his face. A flask comes out "
      "of a drawer. \"Not bank property. Strictly.\"",
      "\"Hrm. Busy.\" He goes back to his ledger.",
      "\"Still here. Still clerking.\""),
]
POOLS = {}
