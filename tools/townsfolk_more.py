"""SPOILERS - more conversations for Dun Morogh's generic villager roles (townsfolk.py).

A role's own entry is its first conversation; these are three more each. A villager gets one of the four by spawn,
so neighbours in the same trade rarely repeat each other. Each set: two openings, an aside (question, answer), two
checks (different skills, at least one open to anyone), and a win and a lose line that fit either check - and the
win says what the role gives (a healer's or guard's draught, an innkeeper's bread and coin, the rest coin).
"""

# role -> [(greetings, (ask, answer), [(text, skill, dc), (text, skill, dc)], win, lose), ...]
SETS = {
    "healer": [
        (["\"Close the door, close the door! Warmth's the best medicine I've got, and I'm running low on the rest.\"",
          "\"If you're bleeding, sit. If you're not, you're the first today. What do you need?\""],
         ("What do you need most?", "\"Clean linen, and snowmelt that isn't half grit. Everything up here comes back to "
                                    "the cold, one way or another.\""),
         [("(Sort the jumbled herbs on the bench back into their jars.)", "Medicine", 12),
          ("(Haul the heavy water barrel in from the snow for them.)", "Athletics", 13)],
         "\"Bless you. That's an hour of my day handed back.\" They tuck a small red vial into your pack before you can "
         "argue. \"For your trouble. Don't make me use it on you.\"",
         "\"Ah - no, no, not like that.\" They gently take over. \"Thank you for trying. Truly.\""),
        (["\"Hmm? Sorry - I was counting bandages. I'm always counting bandages. What can I do for you?\"",
          "\"You've got colour in your cheeks. Good sign. Most who walk in here are blue.\""],
         ("Seen anything strange?", "\"Bites I can't name and frostbite in high summer. The mountain's changing, or "
                                    "the things living on it are.\""),
         [("(Calm the shaking miner waiting his turn on the bench.)", "Persuasion", 12),
          ("(Name the mountain herb that would ease these chilblains faster.)", "Nature", 13)],
         "\"You've a good head on you.\" A small red vial is pressed into your palm. \"Keep it close. The cold doesn't "
         "forgive.\"",
         "\"Hm. Not quite.\" The healer takes over, not unkindly, and you're politely forgotten."),
        (["\"Another traveller. Let me guess - frost, wolves or ale?\"",
          "\"Sit if you like. The chair's warmer than the floor, and the floor's warmer than outside.\""],
         ("Do you ever rest?", "\"In spring. Maybe. If the trolls take a holiday and the miners stop falling down "
                               "holes.\""),
         [("(Spot which patient is worse off than they're letting on.)", "Perception", 13),
          ("(Say the old hearth-blessing for the sick that dwarves keep.)", "Religion", 12)],
         "\"Well. That's done more good than half my shelf.\" They press a small red vial into your hand. \"For a bad "
         "day. You'll have one.\"",
         "\"Kindly meant.\" They're already back at a cot, and the moment's gone."),
    ],
    "inn": [
        (["\"In you come! There's a seat by the fire if you can elbow a dwarf off it.\"",
          "\"Ah, a new face. We don't get many of those with the roads the way they are.\""],
         ("Busy night?", "\"Every night. Folk can't travel, so they drink. Can't complain - but I'd trade the coin "
                         "for an open road.\""),
         [("(Settle the two regulars arguing loudly over the last of the stew.)", "Persuasion", 12),
          ("(Lift the full keg up onto its stand behind the bar.)", "Athletics", 13)],
         "\"Now that's a helping hand!\" A heel of bread and a few coins come across the bar. \"On the house. Well - "
         "the house is paying you, but you know what I mean.\"",
         "\"Leave it, leave it.\" They wave you off with a tired smile. \"I'll manage. I always do.\""),
        (["\"Stew's on, beds are aired, and the ale's only slightly watered. What'll it be?\"",
          "\"Shake the snow off before you come in - I've only just mopped.\""],
         ("Any rooms free?", "\"A few. Most of my regulars are stuck here till the passes clear, so they've taken "
                             "the good ones. You'd be up by the chimney. Warm, at least.\""),
         [("(Tell the room a tale of the road, embroidered just enough.)", "Deception", 12),
          ("(Strike up a tune on the battered lute hanging by the fire.)", "Performance", 13)],
         "The room roars its approval. \"Well, you've earned your supper.\" Bread for the road and a few coins from "
         "the till. \"Come back any night.\"",
         "A few polite claps. \"Hm. Maybe stick to the road, friend.\" The bread stays behind the bar."),
        (["\"Mind your head on the beam - everyone hits it once. Twice, if they're tall.\"",
          "\"You look like you've walked a long way on an empty stomach. Am I wrong?\""],
         ("Who drinks here?", "\"Miners, mountaineers, the odd gnome who's lost their way. And anyone with a story. "
                              "Stories I'll always pour for.\""),
         [("(Work out which of the patrons is quietly slipping out without paying.)", "Insight", 13),
          ("(Catch the tray of mugs before it hits the floor.)", "Acrobatics", 12)],
         "\"Ha! Quick, you are.\" They push a heel of bread and a few coins your way. \"I could use you behind the bar "
         "if the adventuring dries up.\"",
         "\"Ah, well. Can't win them all.\" They sigh and go back to wiping the bar."),
    ],
    "noble": [
        (["\"Yes? Make it brief - I've a council at noon and a thousand letters before it.\"",
          "\"You're not on my list of appointments. You have thirty heartbeats. Go.\""],
         ("What does the council want?", "\"Answers I haven't got. Who opens the roads, who pays the Watch, who keeps "
                                         "the troggs in their holes. Mostly they want someone to blame.\""),
         [("(Suggest a cheaper way to keep the outlying farms supplied.)", "Investigation", 13),
          ("(Remind them, with all respect, what their clan's motto promises.)", "Intimidation", 13)],
         "A long pause. \"...That's the most sense anyone's talked in this room all week.\" A purse is counted out "
         "onto the desk. \"For the road. And for your trouble.\"",
         "\"Noted.\" The word lands like a door closing. They return to their letters."),
        (["\"Ah. Someone with mud on their boots. You'll be wanting something, then.\"",
          "\"Sit, if you must. Not that chair - that one's for people I like.\""],
         ("Is it as bad out there as they say?", "\"Worse. But if I said so in public there'd be panic in the "
                                                 "streets, so - officially - it's under control.\""),
         [("(Read the strain behind their stiff manners and speak to it.)", "Insight", 13),
          ("(Correct the date on the old treaty framed behind them.)", "History", 12)],
         "They actually laugh. \"Well. Not just a sword with legs, then.\" A purse is pressed on you with official "
         "thanks. \"Spend it out there, where it'll do some good.\"",
         "\"Hm. I think we're done.\" They're already ringing for the next appointment."),
        (["\"If this is about the tax on ale, I didn't write it. If it's about anything else - speak.\"",
          "\"You have the look of someone about to ask for something. Everyone does, lately.\""],
         ("Why are the gates shut?", "\"Because the alternative is worse. That's the short answer. The long answer "
                                     "involves a great deal of shouting.\""),
         [("Offer to carry their dispatches out to the far posts - for a fee.", "Persuasion", 13),
          ("(Notice the forged seal on the letter they're about to sign.)", "Perception", 13)],
         "\"...Good. Very good.\" They count out a purse with the air of someone who's just been spared an "
         "embarrassment. \"Officially, you were never here.\"",
         "\"I think not.\" A curt nod, and the matter is plainly closed."),
    ],
    "guard": [
        (["\"Halt - oh. Sorry. Long watch. Everything looks like a troll after six hours.\"",
          "\"Move along, unless you're here to stand a shift. Didn't think so.\""],
         ("How long's your watch?", "\"Till the bell. Then another watch. Then sleep, if I'm lucky. Then the "
                                    "bell.\""),
         [("(Spot the movement on the ridge before they do.)", "Perception", 13),
          ("(Tell them a story about the captain that gets a laugh out of them.)", "Deception", 12)],
         "\"Ha! You're all right.\" A small red vial comes out of their kit. \"Watch spares. Don't tell anyone where "
         "you got it.\"",
         "\"Hm.\" They don't even look round. \"Move along.\""),
        (["\"State your business. And make it quick - my nose is freezing to my face.\"",
          "\"You've the look of trouble. The useful kind, I hope.\""],
         ("What's the Watch short of?", "\"Bodies. Boots. Arrows that fly straight. Mostly bodies.\""),
         [("(Help them shift the fallen log blocking the road.)", "Athletics", 13),
          ("(Point out the trail sign they've missed in the snow.)", "Survival", 12)],
         "\"Good work.\" A grudging nod, and a small red vial from their pack. \"Better in your hands than gathering "
         "frost in the stores.\"",
         "\"Leave it. I'll sort it at the end of the watch.\" They stamp their feet and look away."),
        (["\"Evening. Or morning. Hard to tell up here in winter.\"",
          "\"Another adventurer. Good. The more of you out there, the fewer trolls in here.\""],
         ("Seen much action?", "\"Enough. Not as much as the lads further out. They get the wolves; we get the "
                               "complaints.\""),
         [("(Show them the trick for keeping a bowstring from freezing.)", "Sleight of Hand", 13),
          ("(Stare down the drunk who's been giving them grief.)", "Intimidation", 12)],
         "\"Well, now.\" They fish out a small red vial. \"From the Watch's own stores. Don't make me regret it.\"",
         "\"Thanks. I've got it.\" A tight smile that says they haven't, and won't take help."),
    ],
    "brewer": [
        (["\"Breathe deep! That's barley, that is. Best smell in the world.\"",
          "\"Shoes off the mash, please. I know it's tempting.\""],
         ("What's the secret?", "\"Patience, cold water, and a dash of something I'll take to my grave. And not "
                                "letting the gnomes help.\""),
         [("(Roll the heavy cask down into the cellar without a crack.)", "Athletics", 13),
          ("(Guess the age of the stout from one sniff.)", "Perception", 12)],
         "\"Ha! Not bad, not bad at all!\" Coins jingle into your hand. \"For a fellow lover of the craft.\"",
         "\"Hmph. Close.\" They clearly mean not close at all."),
        (["\"Come in, come in, mind the tubs! Thirsty?\"",
          "\"Ah, a customer! Or a critic. You've got that look.\""],
         ("Business good?", "\"Never better. Folk can't leave and can't get supplies, so they drink what's brewed "
                            "here. Terrible for them, wonderful for me.\""),
         [("(Talk the brewer out of adding the gnomish \"flavour crystals\".)", "Persuasion", 12),
          ("(Explain why the yeast has gone sluggish in this cold.)", "Nature", 13)],
         "\"Right you are. Right you are!\" A slap on the back, and coins in your hand. \"You've saved a whole batch. "
         "Maybe two.\"",
         "\"Hm. I'll trust my nose, thanks.\" The tub lid goes back on with a bang."),
        (["\"You're just in time to taste the new batch. Brace yourself.\"",
          "\"Careful - that barrel's been known to explode. Only once. Twice.\""],
         ("What's in the new batch?", "\"Frost-cherries, a pinch of pepper, and spite. Mostly spite. It's called "
                                      "'Winter's Grudge'.\""),
         [("(Keep a straight face through a mouthful of Winter's Grudge.)", "Deception", 13),
          ("(Steady the barrel when it starts to rock.)", "Acrobatics", 12)],
         "They roar with laughter. \"You'll do!\" Coins jingle into your palm. \"Not everyone keeps that one down.\"",
         "\"Ha! Too much for you?\" They take the cup back, enormously pleased with themselves."),
    ],
    "smith": [
        (["\"Stand back from the quench. It spits.\"",
          "\"You've a blade on you. Want it looked at, or just admiring the forge?\""],
         ("Busy?", "\"Busy enough. Every mountaineer between here and the Pass wants an edge put on something.\""),
         [("(Hold the glowing bar steady on the anvil while they strike.)", "Athletics", 13),
          ("(Spot the hairline crack in the blade waiting to be sold.)", "Investigation", 13)],
         "\"Good hands.\" The smith wipes soot from their brow and digs out a few coins. \"Fair pay for fair work.\"",
         "\"Steady - steady - no.\" The smith takes over, muttering into their beard."),
        (["\"Mind your cloak near the coals. Lost a customer that way. Not dead - just embarrassed.\"",
          "\"Ah. You've got that look. Someone's told you I'm the best on the mountain.\""],
         ("Are you?", "\"Second best. My mother's better. Don't tell her I said so.\""),
         [("(Sharpen the old axe on the wheel without burning the edge.)", "Sleight of Hand", 12),
          ("(Bargain them down on the price of a new buckle - and then pay it anyway.)", "Persuasion", 13)],
         "A short bark of a laugh. \"You'll do.\" A few coins come back across the bench. \"For your trouble.\"",
         "\"Hm.\" The smith takes the work back without a word."),
        (["\"Forge is hot, anvil's cold, and I'm in no mood for gnomes. You're not a gnome. Good.\"",
          "\"If you're selling scrap, the bin's over there. If you're buying, I'm all ears.\""],
         ("What's wrong with gnomes?", "\"Nothing, till they 'improve' your bellows. Took me a week to stop it "
                                       "whistling.\""),
         [("(Fix the whistling bellows the gnomes 'improved'.)", "Investigation", 13),
          ("(Name the metal in the strange ingot on their shelf.)", "Arcana", 12)],
         "\"Well, I'll be.\" The smith shakes your hand with a grip like a vice, and coins follow. \"Honest work, "
         "honest pay.\"",
         "There's a shriek of air from the bellows. \"...Leave it. Just leave it.\""),
    ],
    "rancher": [
        (["\"Gate! Shut the gate! Thank you. They're quick when they want to be.\"",
          "\"Mind the muck. And the ram. Especially the ram.\""],
         ("How many do you keep?", "\"Thirty. Twenty-nine. Twenty-nine and one that thinks it's a goat.\""),
         [("(Coax the stubborn ram back into its pen.)", "Animal Handling", 12),
          ("(Mend the broken fence rail before the next one gets out.)", "Athletics", 13)],
         "\"Well done!\" The rancher leans on the fence and grins. A few coins change hands. \"You've the knack.\"",
         "A ram head-butts the rail and you sit down in the snow. \"...I'll see to it,\" says the rancher."),
        (["\"You're not here to buy a ram, are you? Please say you're here to buy a ram.\"",
          "\"Careful, that one bites. That one too. Actually, assume they all bite.\""],
         ("Business slow?", "\"Nobody's buying. Can't get them to market, can't feed them all winter. I talk to the "
                            "rams more than people now.\""),
         [("(Check the limping ram's hoof for a stone.)", "Medicine", 12),
          ("(Talk a passing traveller into buying a ram.)", "Persuasion", 13)],
         "\"Ha! You're a marvel.\" A few coins pressed into your hand. \"Come back anytime - the rams like you.\"",
         "\"Well. Thanks for trying.\" The rancher sighs and scratches the nearest ram's ears."),
        (["\"Out for a walk in this weather? You're braver than me.\"",
          "\"Oh! A visitor. The rams'll want to inspect you. Hold still.\""],
         ("What worries you most?", "\"Nights. Something's been at the fences. Tracks I don't know. I sleep in the "
                                    "barn now, with a pitchfork.\""),
         [("(Read the strange tracks by the fence and say what made them.)", "Survival", 13),
          ("(Sit with the nervous rams until they quiet down.)", "Insight", 12)],
         "\"That's a weight off.\" They breathe out and press a few coins on you. \"Thank you. Honestly.\"",
         "\"Hm. Maybe.\" They don't sound reassured, and their eyes go back to the fence line."),
    ],
    "miner": [
        (["\"Mind your step - the floor's been known to disappear.\"",
          "\"If you hear a rumble, run. If you hear a squeak, run faster. That's troggs.\""],
         ("Find anything good lately?", "\"Iron, tin, and a trogg's lunch. Don't ask about the lunch.\""),
         [("(Swing the pick and split the stubborn boulder.)", "Athletics", 13),
          ("(Hear where the rock is hollow before it gives way.)", "Perception", 12)],
         "\"Now that's mining!\" They clap you on the back hard enough to bruise. \"Here - a finder's share.\" A few "
         "coins.",
         "\"Steady on. Rock's not going anywhere.\" They take the pick back with a patient sigh."),
        (["\"Surface-dweller! What brings you down to where the real work happens?\"",
          "\"Light's bad, air's worse, and the pay's terrible. Want a job?\""],
         ("Why do you do it?", "\"Because my father did, and his father. And because every so often you break "
                               "through and the wall's full of silver. Worth a lot of bad days, that.\""),
         [("(Work out from the old charts where the vein should run.)", "Investigation", 13),
          ("(Scare off the cave rat eyeing their lunch.)", "Intimidation", 12)],
         "\"Ha! Good one.\" A few coins come out of a dusty pouch. \"A miner's thanks. Don't spend it on candles.\"",
         "\"Never mind. Stick to the daylight.\" They wave you off, already back at the rock."),
        (["\"Watch the lamp! Last one we lost, we were in the dark for a day.\"",
          "\"You look like you've never seen a tunnel. Don't worry, it's mostly rocks.\""],
         ("Any trouble down here?", "\"Troggs. Bad air. Collapses. Tuesdays. Tuesdays are the worst.\""),
         [("(Prop up the sagging timber before the roof comes down.)", "Athletics", 12),
          ("(Tell the fool's gold from the real thing in their sack.)", "Nature", 13)],
         "\"You've saved me a week's grief.\" Coins, gritty with rock dust, are pressed into your hand. \"A finder's "
         "share.\"",
         "\"Ah, no. No, that's not it.\" They shake their head and go back to their sorting."),
    ],
    "tinker": [
        (["\"Hello! Mind the gears on the floor. And the springs. And the - oh, never mind, just step where I step.\"",
          "\"A visitor! Wonderful! Hold this. Don't let go. Whatever happens.\""],
         ("What are you building?", "\"A self-stirring pot! Or a self-heating boot. It depends which way the dial "
                                    "turns. I'm not sure which way the dial turns.\""),
         [("(Hold the twitching contraption still while they tighten the bolts.)", "Athletics", 13),
          ("(Work out which way the dial is supposed to turn.)", "Investigation", 12)],
         "\"It works! It actually works!\" The gnome bounces on their heels and presses coins on you. \"Consultant's "
         "fee! You're a natural!\"",
         "Something goes ping and rolls under the bench. \"...That's fine. That's fine. I'll find it.\""),
        (["\"Do you smell burning? No? Good. I mean - I'm sure it's nothing.\"",
          "\"Oh! You startled me. I thought you were the landlord.\""],
         ("Do you miss home?", "\"Every day. But you can't fix the past, only the future. And the future needs a lot "
                               "of fixing.\""),
         [("(Talk them out of testing the boiler indoors.)", "Persuasion", 12),
          ("(Spot the loose wire before it shorts.)", "Perception", 13)],
         "\"Oh. Oh, you're right.\" A sheepish grin, and coins for your trouble. \"You've probably saved my "
         "eyebrows.\"",
         "There's a pop and a puff of smoke. \"...The eyebrows grow back. They always grow back.\""),
        (["\"Ah, a fresh pair of eyes! Look at this - no, closer - closer - perfect, don't move.\"",
          "\"Do you know anything about clockwork? Doesn't matter. Nobody does, really.\""],
         ("Isn't it dangerous?", "\"Only if it explodes. Or catches fire. Or achieves sentience. That last one's "
                                 "very unlikely. Fairly unlikely.\""),
         [("(Name the arcane rune scratched into the core.)", "Arcana", 13),
          ("(Slip the tiny spring back in without dropping it.)", "Sleight of Hand", 12)],
         "\"Brilliant! Simply brilliant!\" The gnome rummages, then presses coins into your hand. \"Very official "
         "payment. For a very official expert.\"",
         "The spring pings off into the dark. \"...I had nine more. I think.\""),
    ],
    "merchant": [
        (["\"Welcome! Everything you see is for sale. Some things you don't see are also for sale.\"",
          "\"Ah, a customer with coin. I can tell. It's in the way you walk.\""],
         ("What sells best?", "\"Warm socks. Always warm socks. You could sell warm socks to a fire elemental.\""),
         [("(Rearrange the window so it actually draws customers in.)", "Investigation", 12),
          ("(Haggle hard over a wool scarf - and walk away a friend.)", "Persuasion", 13)],
         "\"Hah! You've a head for trade.\" A few coins slide across the counter. \"Call it a finder's fee.\"",
         "\"Ha! Nice try, friend.\" The prices stay exactly where they are."),
        (["\"Mind the shelves - they're held up by hope and an old crate.\"",
          "\"Looking or buying? Either's fine. Looking's cheaper.\""],
         ("Where's your stock from?", "\"Wherever the carts can still reach. Which isn't far, these days. I've had to "
                                      "get creative.\""),
         [("(Tell the honest goods from the shoddy ones the last trader sold them.)", "Insight", 13),
          ("(Carry the crates in from the cart before the snow ruins them.)", "Athletics", 12)],
         "\"You're a good sort.\" A few coins pressed on you. \"Not many would bother.\"",
         "\"Never mind, never mind.\" They wave it off, distracted by a customer."),
        (["\"Come in out of the cold! Prices are fair. Well - they're prices.\"",
          "\"Ooh, a new face. Want to hear about today's special? It's the same as yesterday's.\""],
         ("Any bargains?", "\"Everything's a bargain if you squint. Some things need a lot of squinting.\""),
         [("(Sell them a story about a caravan coming up the pass next week.)", "Deception", 13),
          ("(Catch the pickpocket working the queue.)", "Perception", 12)],
         "\"Ha! Very good.\" A few coins come across the counter with a wink. \"An investment, in you.\"",
         "\"Hm. No.\" They tap the counter and turn to the next customer."),
    ],
    "folk": [
        (["\"Oh - hello. Sorry, I'm a bit jumpy. Wolves were at the woodpile last night.\"",
          "\"Lovely day. If you like snow. I don't. Can I help?\""],
         ("What's it like living here?", "\"Quiet, mostly. Cold, always. We look after each other. Have to - there's "
                                         "nobody else to.\""),
         [("(Help carry their heavy basket of firewood home.)", "Athletics", 12),
          ("(Find their child's lost mitten half-buried in the snow.)", "Perception", 13)],
         "\"You're a kind one.\" They press a few coins on you and won't hear no. \"For your trouble. Please.\"",
         "\"Oh, don't worry about it.\" They smile, a little tired, and go on their way."),
        (["\"A stranger! It's been so long I'd forgotten what one looked like.\"",
          "\"You're not from the valley, are you? Folk from the valley don't smile.\""],
         ("Do you know everyone here?", "\"Everyone, and their grandmothers, and their grandmothers' rams. Small "
                                        "place. Long winters.\""),
         [("(Settle the squabble between two neighbours over a fence.)", "Persuasion", 13),
          ("(Tell them honestly whether the old charm they bought really works.)", "Religion", 12)],
         "\"Well, that's a relief.\" A few coins, given with real thanks. \"You've made my week.\"",
         "\"Ah. Well.\" They shrug, and the conversation wanders off."),
        (["\"Mind the ice on the step. I keep meaning to salt it.\"",
          "\"Are you lost? You look lost. Everyone looks lost in this weather.\""],
         ("How do you pass the winter?", "\"Stories by the fire, and a lot of soup. And complaining. Complaining's "
                                         "very warming.\""),
         [("(Clear the ice from their doorstep before someone slips.)", "Athletics", 13),
          ("(Listen to their worries and read what they're really afraid of.)", "Insight", 12)],
         "\"Bless you.\" A few coins pressed into your hand. \"Don't argue - I've decided.\"",
         "\"Never mind. It's nothing.\" They pull their shawl tighter and go back inside."),
    ],
}
