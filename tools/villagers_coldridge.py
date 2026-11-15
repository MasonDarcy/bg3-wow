"""SPOILERS - Coldridge Valley's villagers, each with their own talk (villagers.py; townsfolk.py builds them).
Anvilmar and the valley around it: the first frost, the Watch stretched thin, troggs in the hills, the road out shut."""
from villager_defs import P

PEOPLE = [
    P("Adlin Pridedrift", "merchant",
      ["\"Pridedrift Provisions! Est. last Tuesday, when the last provisioner ran for the pass. What'll it be?\"",
       "\"You've the look of someone who forgot to pack. Don't worry. Everyone does, the first time.\""],
      [("Why 'last Tuesday'?", "\"Old Bremm had the stall before me. Packed a mule, said 'good luck, lad,' and was off "
                               "down the road before the gates shut. Left me the stock and the debts. Mostly the debts.\"")],
      [("(Count the crates against his ledger and find where the numbers went wrong.)", "Investigation", 13),
       ("(Haggle him up, not down - convince him his stock's worth more than he's charging.)", "Persuasion", 12)],
      "Adlin stares at the ledger, then at you. \"...I've been robbing myself blind.\" He laughs, a little wildly, and "
      "presses coins on you. \"A partner's share! Don't tell my creditors.\"",
      "\"Hm. No, I think the numbers are right. Probably. Thanks anyway.\"",
      "\"Pridedrift Provisions, open till the stock runs out. Which is soon.\""),
    P("Apprentice Soren", "folk",
      ["\"Oh - sorry, I'm meant to be memorising these. Twelve hundred runes, and I keep mixing up 'hearth' and 'bear'.\"",
       "\"Do you know anything about wards? No? Me neither, apparently. Master says I'll get it by spring.\""],
      [("Who's your master?", "\"Was. He went to Ironforge for books before the gates closed, and now he's on the "
                              "other side and I'm on this one. He writes. Long letters. All homework.\"")],
      [("(Quiz him on his runes until 'hearth' and 'bear' finally stick.)", "Arcana", 12),
       ("(Tell him what his master's last letter is really saying between the lines.)", "Insight", 13)],
      "\"...Oh. Oh! That's why the ward kept growling!\" He beams and fishes out a few coins. \"Tuition. I insist.\"",
      "\"Hearth. Bear. Hearth. Bear.\" He's no closer, and gently waves you off to get back to it.",
      "\"Hearth, not bear. Hearth, not bear. I've got it now. Mostly.\""),
    P("Balir Frosthammer", "folk",
      ["\"Oh! Hello. Not many strangers come by these days. What can I do for you?\"",
       "\"Mind the woodpile, it's taller than me and twice as stubborn. Can I help you?\""],
      [("You cut all this wood yourself?", "\"Every log. Kept the whole of Anvilmar warm last winter. This winter I'll "
                                          "be lucky to keep my own hearth going - the axe handle split, and the smith's "
                                          "busy with spearheads.\"")],
      [("(Take the split axe and splice the handle so it'll hold.)", "Sleight of Hand", 12),
       ("(Split the stubborn knot of a log that's defeated him all morning.)", "Athletics", 13)],
      "Balir weighs the axe in his hands, grinning like a boy. \"That'll see the winter out.\" He counts a few coins "
      "into your palm. \"For the warmest homes in Anvilmar.\"",
      "\"Ah, never mind it. I'll make do.\" He goes back to stacking, shoulders a little lower.",
      "\"The woodpile's winning, but not by as much.\""),
    P("Durnan Furcutter", "merchant",
      ["\"Careful - those hides are still curing. They smell worse than they look, and they look awful.\"",
       "\"If you've pelts to sell, I'm buying. If you've a nose, I'm sorry.\""],
      [("Good season for hides?", "\"Wolves are bold this year, so there's plenty of fur. Trouble is, the folk "
                                  "bringing them in are coming back with bites to match.\"")],
      [("(Tell him which of the boar hides was tanned wrong and will rot by spring.)", "Nature", 13),
       ("(Haul the heavy stack of wet hides onto the drying rack.)", "Athletics", 12)],
      "\"Huh. You've saved me a season's work.\" Durnan wipes his hands on his apron - it doesn't help - and gives you "
      "a few coins. \"Wash those after.\"",
      "\"Nah, nah, I know my hides.\" He waves you off, and the smell follows you a good way.",
      "\"Hides are curing. Smell's worse. Business is good.\""),
    P("Felix Whindlebolt", "tinker",
      ["\"Oh! Hello! Don't touch that. Or that. Actually, don't touch anything. How can I help?\"",
       "\"Ah - a visitor! Quick, which of these two wires is the blue one? I'm, um, not great with colours.\""],
      [("What are you working on?", "\"A trogg alarm! It goes off when a trogg comes near. Also when a squirrel comes "
                                    "near. Also, sometimes, when nothing comes near. I'm calling it 'Version Nine'.\"")],
      [("(Tell him which wire is which before he connects the wrong one.)", "Perception", 12),
       ("(Explain why his alarm keeps going off - and what's really setting it off.)", "Investigation", 13)],
      "\"A squirrel nest! Inside the casing! Of course!\" Felix bounces up and down and empties his pockets of coins "
      "into your hands. \"Version Ten is going to be magnificent!\"",
      "There's a shrill whistle, a pop, and a smell like burnt sugar. \"...Version Ten, then,\" Felix says weakly.",
      "\"Version Ten is coming along beautifully. It's only exploded twice.\""),
    P("Grelin Whitebeard", "folk",
      ["\"Sit, sit, if your knees bend. Mine don't, any more. What brings young legs up to an old dwarf's fire?\"",
       "\"Another face I don't know. Good. I'd started to think I knew them all.\""],
      [("Have you always lived here?", "\"Ninety winters in Coldridge. Saw the valley when it was all farms and ram "
                                       "pens. Now look at it. Watch posts and wolf tracks.\""),
       ("What was it like back then?", "\"Louder. Children everywhere, and a fair every spring. We used to roll "
                                       "cheeses down the slope. Lost a good few to the wolves, even then.\"")],
      [("(Ask him to tell the story of the great cheese race, and keep a straight face.)", "Insight", 12),
       ("(Name the old clan whose crest is carved on his walking stick.)", "History", 13)],
      "Grelin laughs until he coughs. \"Ha! Nobody's asked me that in years.\" He presses a few coins on you, firm as "
      "iron. \"Don't argue with your elders.\"",
      "\"Hm. Young folk. No time for an old story.\" He settles back, and his eyes drift to the fire.",
      "\"Ninety-one winters, if I see this one out. I mean to.\""),
    P("Grundel Harkin", "smith",
      ["\"Mind the sparks. You want something mended, or are you just enjoying the heat?\"",
       "\"Armour's the only thing between you and a troll's teeth. Let's see what you're wearing. Hm. Optimistic.\""],
      [("What's on the anvil?", "\"Mail for the Watch. Ring by ring by ring. I dream about rings. Not the nice kind - "
                                "the riveted kind.\"")],
      [("(Point out the maker's mark on the old blade on the wall.)", "History", 13),
       ("(Find the one weak ring in a finished mail sleeve before it's sold.)", "Investigation", 12)],
      "\"Now there's someone who knows their business.\" The smith wipes their hands and digs out a few coins. \"For "
      "your trouble. Don't spend it all on ale.\"",
      "\"Not quite.\" The smith takes back the work with a shake of the head. \"Leave it to the professionals.\"",
      "\"Blade's only as good as the arm behind it. Look after yours.\""),
    P("Hands Springsprocket", "tinker",
      ["\"Shh! Don't move. I've dropped a gear the size of a lentil somewhere in the snow.\"",
       "\"Oh good, more hands. You can never have too many hands. Well. I can. They call me Hands for a reason.\""],
      [("Why do they call you Hands?", "\"I built myself a pair of extra arms once, for juggling parts. They worked "
                                       "wonderfully, right up until they started juggling me. Gnomeregan has a very "
                                       "long memory for that sort of thing.\"")],
      [("(Find the tiny gear lost in the snow.)", "Perception", 13),
       ("(Hold three parts steady at once while they solder the fourth.)", "Acrobatics", 12)],
      "\"Got it! Oh, you lovely, lovely person.\" Hands presses a fistful of coins on you. \"Payment! For services to "
      "small gears everywhere!\"",
      "The gear vanishes into a snowdrift with a tiny plip. \"...It's fine. I'll make another. I'll make a hundred.\"",
      "\"Still looking for that gear, if you're asking. No? Fair.\""),
    P("Nori Pridedrift", "folk",
      ["\"If you're looking for my brother's stall, it's over there. If you're looking for sense, it's over here.\"",
       "\"Adlin sent you to ask about the ledger, didn't he. Tell him I'm not doing his sums again.\""],
      [("You and Adlin don't get on?", "\"We get on fine. He just thinks running a stall means standing behind it "
                                       "smiling. Someone has to know where the money goes. That's me.\"")],
      [("(Talk her into helping her brother one last time - for the family.)", "Persuasion", 13),
       ("(Notice the worry under the sharp words.)", "Insight", 12)],
      "Nori sighs and rolls her eyes - but she's smiling. \"Fine. Fine. Someone has to.\" She drops a few coins into "
      "your hand. \"For being a better sister than I am.\"",
      "\"Nice try. Tell him to do his own sums.\" She turns away, arms folded.",
      "\"I'm doing the sums. Don't tell Adlin I said yes so fast.\""),
    P("Rybrad Coldbank", "smith",
      ["\"Hah - another one come to stand by the forge and thaw out. Go on, then. What's your business?\"",
       "\"You carry that blade like it owes you money. Let's see it. Hm. It does.\""],
      [("What makes a good blade?", "\"Patience, good iron, and a smith who doesn't drink before noon. Two out of "
                                    "three, round here.\"")],
      [("(Judge which of three blanks is worth finishing into a sword.)", "Investigation", 13),
       ("(Work the grindstone while he holds the edge to it.)", "Athletics", 12)],
      "Rybrad grunts, which seems to be high praise. A few coins land on the anvil in front of you. \"Fair work. Fair "
      "pay. Now let me get on.\"",
      "\"No. Wrong. Never mind.\" He takes over with a shake of his head.",
      "\"The good blank's on the anvil. You picked it, you know.\""),
    P("Sten Stoutarm", "folk",
      ["\"Cold one today, isn't it? They're all cold ones. Can I help you with something?\"",
       "\"You've a fighter's walk. I had one too, once. Now I've a bad knee and a garden.\""],
      [("You were a fighter?", "\"Twenty years with the Ironforge Guard. Now I grow turnips that the frost kills and "
                               "the rabbits eat. It's harder than soldiering, honestly.\"")],
      [("(Tell him a war story bold enough to make an old soldier laugh.)", "Deception", 12),
       ("(Show him the guard drill you learned, and let him correct your feet.)", "Acrobatics", 13)],
      "Sten slaps his good knee and roars. \"Ha! You'd have made sergeant.\" He digs out a few coins. \"Buy yourself a "
      "drink. And a better helmet.\"",
      "\"Hm. Not bad. Not good either.\" He smiles kindly and goes back to his turnips.",
      "\"Turnips are losing. Rabbits are winning. Same as ever.\""),
    P("Wren Darkspring", "tinker",
      ["\"You can stand there, or you can stand somewhere I'm not working. I'd prefer the second.\"",
       "\"Hm. You're not a trogg and you're not a rabbit. That's an improvement on my morning.\""],
      [("What are you working on?", "\"Something that'll keep the dark out of a tunnel. Gnomeregan taught me "
                                    "something about dark. I'd rather not learn it twice.\"")],
      [("(Read the arcane formula on her slate and find the wrong sign.)", "Arcana", 13),
       ("(Keep quiet and patient while she works, and hand her the right tool before she asks.)", "Perception", 12)],
      "Wren pauses, and for the first time looks at you properly. \"...Huh. Useful.\" She drops a few coins into your "
      "palm. \"Don't make a habit of it.\"",
      "\"No. That's not it.\" She turns back to her slate without another word.",
      "\"Still working. Still dark. Still not twice.\""),
]
