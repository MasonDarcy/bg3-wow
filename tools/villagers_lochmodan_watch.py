"""SPOILERS - Loch Modan's mountaineers, each with their own talk (villagers.py; townsfolk.py builds them): the
Thelsamar post, the Stonewrought Dam, Algaz Station and the roads between. Every one gives a draught from the Watch's
stores when won round (the generic guard role's gift)."""
from villager_defs import P


def W(name, greet, aside, checks, win_how, lose, after):
    """A mountaineer: the win line is how they hand over the draught."""
    return P(name, "guard", greet, aside, checks, win_how, lose, after)


PEOPLE = [
    # ---------------------------------------------------------------- Thelsamar
    W("Mountaineer Kadrell", ["\"Kadrell. Twenty years on the Thelsamar post. Don't sit on my stool at the inn.\"",
                              "\"You're new in town. Welcome. Behave, and we'll get along fine.\""],
      ("Twenty years?", "\"Twenty-one this spring. I've seen troggs come and go. Mostly come. They don't go much.\""),
      [("(Swap stories of the road with him over the gate.)", "Performance", 12),
       ("(Notice the trogg sign scratched on the milestone he's walked past for years.)", "Perception", 13)],
      "Kadrell's moustache twitches into a smile. \"You'll do.\" A small red vial from his pack. \"Watch stores. Twenty "
      "years, and I've never given one to a stranger. You're not a stranger now.\"",
      "\"Hm. Off with you.\" He settles back against the gatepost.",
      "\"Twenty-one years. Still here. Still not sitting anywhere but my stool.\""),
    W("Thelsamar Mountaineer", "\"Thelsamar Watch. Name's not important - nobody remembers it anyway. What do you need?\"",
      ("Nobody remembers your name?", "\"There are thirty of us on this road and the town only remembers Kadrell. I "
                                      "don't mind. Fewer people to disappoint.\""),
      [("(Ask his name - and remember it.)", "Insight", 12),
       ("(Help him haul the fallen post upright.)", "Athletics", 13)],
      "He blinks, surprised, then grins. \"...Thank you. It's Bram, since you ask.\" A small red vial from his kit. "
      "\"Watch spares. Don't forget me now.\"",
      "\"Never mind. It's not important.\" He looks back down the road.",
      "\"It's Bram. You remembered. That's something.\""),
    W("Mountaineer Bludd", "\"Bludd. Yes, like the stuff. My mother had a sense of humour. I didn't inherit it.\"",
      ("Is it a bad name for a soldier?", "\"Terrible. Every time I'm wounded, someone makes a joke. I've stopped "
                                          "getting wounded. It's the only way.\""),
      [("(Resist the obvious joke about his name.)", "Insight", 12),
       ("(Patch the cut on his arm before anyone notices.)", "Medicine", 13)],
      "Bludd almost smiles. \"You didn't make the joke. Rare.\" A small red vial from his kit. \"For restraint.\"",
      "\"...You were going to make the joke.\" He turns away, sighing.",
      "\"Still not getting wounded. Still Bludd.\""),
    W("Mountaineer Cragg", "\"Cragg. Watch out for the loose stones on this stretch. They're worse than the troggs.\"",
      ("Worse than the troggs?", "\"Troggs you can see coming. A loose stone gets you when you're looking at the "
                                 "troggs. Three ankles this month. One was mine.\""),
      [("(Spot the loose stone before he steps on it.)", "Perception", 12),
       ("(Strap his weak ankle so it'll hold through the watch.)", "Medicine", 13)],
      "Cragg nods gratefully. \"You've saved me a fourth ankle.\" A small red vial from the Watch stores. \"For the "
      "ankle.\"",
      "A stone rolls under his boot. \"...Fourth,\" Cragg grunts, limping.",
      "\"Ankles are holding. Stones are watching.\""),
    W("Mountaineer Dalk", "\"Dalk. Don't mind the smell. I've been on boar duty.\"",
      ("Boar duty?", "\"Boar keep wandering into town and eating the vegetables. Somebody has to herd them out. That "
                     "somebody is always me. I smell like boar. I dream about boar.\""),
      [("(Herd the stubborn boar out of the vegetable patch.)", "Animal Handling", 12),
       ("(Fix the gap in the fence the boar keep getting through.)", "Athletics", 13)],
      "Dalk breathes out. \"No more boar. For today.\" A small red vial pressed on you. \"Watch stores. And my eternal "
      "thanks.\"",
      "The boar bolts straight through the vegetables. \"...Every day,\" Dalk sighs.",
      "\"No boar today. I can smell myself again. It's not much better.\""),
    W("Mountaineer Droken", "\"Droken. If you're here about the noise last night, it wasn't me. It was the dam.\"",
      ("The dam makes noise?", "\"Groans, at night. Like it's tired. The engineers say it's settling. I say a dam that's "
                               "been there two hundred years is done settling.\""),
      [("(Listen to the dam's groan and say what you think it means.)", "Investigation", 13),
       ("(Calm the villagers who've been woken by the noise.)", "Persuasion", 12)],
      "Droken nods slowly. \"Aye. That's what I thought.\" A small red vial from his kit. \"Watch stores. Keep your ears "
      "open.\"",
      "\"Hm. Settling, then.\" He doesn't believe it either.",
      "\"Dam groaned again last night. Quieter. I think.\""),
    W("Mountaineer Fazgard", "\"Fazgard. Archer. Best eyes on the Thelsamar road, and the worst singing voice.\"",
      ("Do you sing on watch?", "\"To stay awake. The other lads asked me to stop. Then they asked the captain to make "
                                "me stop. Then the troggs started avoiding my stretch of road. So I keep singing.\""),
      [("(Sing a verse with him without wincing.)", "Performance", 12),
       ("(Spot the movement in the trees that he missed while singing.)", "Perception", 13)],
      "Fazgard roars with laughter. \"A duet!\" A small red vial from his kit. \"Watch stores. For bravery.\"",
      "\"Hm. Everyone's a critic.\" He starts singing again, louder.",
      "\"Still singing. Troggs still avoiding me.\""),
    W("Mountaineer Gwarth", "\"Gwarth. I polish my axe when I'm nervous. It's very shiny today.\"",
      ("Why so nervous?", "\"Patrol found trogg tracks inside the fence line this morning. Inside. Nobody knows how they "
                          "got in. I've polished this axe twice.\""),
      [("(Work out how the troggs got inside the fence.)", "Investigation", 13),
       ("(Follow the tracks back to where they came in.)", "Survival", 12)],
      "Gwarth sheathes his gleaming axe. \"That's one worry fewer.\" A small red vial from his kit. \"Watch stores. Thank "
      "you.\"",
      "\"Hm. Still a mystery, then.\" He starts polishing again.",
      "\"Fence is mended. Axe is only a little shiny today.\""),
    W("Mountaineer Harn", "\"Harn. Eldest on the post after Kadrell. My knees remember every winter.\"",
      ("Are you retiring?", "\"Every spring I say I'll retire. Every spring the troggs come down from the hills, and "
                            "I say next spring. Thirty-two springs now.\""),
      [("(Tell him an honest reason to stay one more spring.)", "Persuasion", 13),
       ("(Ease his aching knees with a soldier's trick.)", "Medicine", 12)],
      "Harn chuckles. \"One more spring, then.\" A small red vial from his pack. \"Watch stores. For an old dwarf's "
      "knees.\"",
      "\"Hm. Next spring, then.\" He rubs his knees and looks at the hills.",
      "\"Thirty-three springs. Next spring I'll retire. Maybe.\""),
    W("Mountaineer Janha", "\"Janha. Halt. Not you - the goat behind you. It's been following everyone all day.\"",
      ("Whose goat is it?", "\"Nobody's! It just appeared. Followed the supply cart in, now it follows anyone who looks "
                            "kind. You look kind. It's yours now. Congratulations.\""),
      [("(Lead the goat back to the farm it wandered from.)", "Animal Handling", 13),
       ("(Work out which farm it came from by the mark on its ear.)", "Investigation", 12)],
      "Janha laughs. \"Goat's gone home! A miracle.\" A small red vial from her kit. \"Watch stores. For goat services.\"",
      "The goat follows you closer. \"...It's definitely yours now,\" Janha says.",
      "\"The goat came back. It likes you. I'm sorry.\""),
    W("Mountaineer Kamdar", "\"Kamdar. Quartermaster's runner. I've run this road so often I could do it asleep.\"",
      ("Do you run it asleep?", "\"Once. Woke up at the dam. Nobody noticed. Delivered the message anyway. The captain "
                                "said it was my best run yet.\""),
      [("(Race him to the milestone and back.)", "Athletics", 13),
       ("(Memorise the message he's carrying so it won't be lost.)", "Investigation", 12)],
      "Kamdar grins, barely winded. \"Good legs.\" A small red vial pressed into your hand. \"Watch stores. Run safe.\"",
      "\"Ha! Slow coach.\" He's already jogging off.",
      "\"Still running. Still mostly awake.\""),
    W("Mountaineer Langarr", "\"Langarr. You're blocking my view. Of the hills. Which are mostly snow. Thank you.\"",
      ("What are you watching for?", "\"Smoke. Trogg camps light fires at dusk. You count the smoke, you count the "
                                     "troggs. Six fires tonight. Six is a lot.\""),
      [("(Count the trogg fires before full dark.)", "Perception", 13),
       ("(Read the wind and say which way the smoke's drifting.)", "Survival", 12)],
      "Langarr writes it down. \"Good count.\" A small red vial from his kit. \"Watch stores. For good eyes.\"",
      "\"Hm. I make it different.\" He frowns at the hills.",
      "\"Five fires tonight. Better than six.\""),
    W("Mountaineer Modax", "\"Modax. Don't mind the book. I'm reading on watch. Don't tell the sergeant.\"",
      ("What are you reading?", "\"A history of the Stonewrought Dam. Fascinating. Did you know it almost collapsed "
                                "three times? No? Me neither, till this book. I've stopped standing near it.\""),
      [("(Tell him something about the dam his book doesn't.)", "History", 12),
       ("(Keep watch for the sergeant so he can finish his chapter.)", "Perception", 13)],
      "Modax snaps the book shut, delighted. \"Fascinating!\" A small red vial pressed on you. \"Watch stores. For a "
      "fellow scholar.\"",
      "\"Sergeant!\" He shoves the book under his cloak. \"...False alarm. Never mind.\"",
      "\"Chapter twelve. The dam almost collapsed a fourth time.\""),
    W("Mountaineer Ozmok", "\"Ozmok. Stand still. There's a wasp on you. Kidding. Made you jump.\"",
      ("Do you do that to everyone?", "\"Long watches. You've got to find your fun somewhere. Kadrell doesn't jump any "
                                      "more. You're fresh.\""),
      [("(Get him back with a prank of your own.)", "Deception", 13),
       ("(Keep a perfectly straight face while he tries again.)", "Insight", 12)],
      "Ozmok doubles over laughing. \"Ha! Got me!\" A small red vial from his kit. \"Watch stores. Worth it.\"",
      "\"Ha! Jumped again!\" He wanders off, delighted.",
      "\"No more wasps. I promise. Probably.\""),
    W("Mountaineer Roghan", "\"Roghan. Mind the dog. She doesn't bite. Much.\"",
      ("Whose dog is she?", "\"Mine. Found her in the hills as a pup. Best trogg-sniffer on the post. Smells them "
                            "half a mile off. Smells me half a mile off too, which is less useful.\""),
      [("(Win the dog over without losing a finger.)", "Animal Handling", 12),
       ("(Spot what the dog has found in the bushes.)", "Perception", 13)],
      "Roghan grins as the dog licks your hand. \"She likes you. Rare.\" A small red vial from his kit. \"Watch stores. "
      "For a friend of the dog.\"",
      "The dog growls. \"...She doesn't like you,\" Roghan says. \"Sorry.\"",
      "\"She remembers you. Tail's wagging.\""),
    W("Mountaineer Stenn", "\"Stenn. Bad day. Don't ask. Well - ask, if you like. Everyone else has.\"",
      ("What happened?", "\"Lost my lucky axe. Third time this month. It turns up eventually. In the inn, usually. "
                         "Under a table. I've no idea how it gets there.\""),
      [("(Find his lucky axe.)", "Investigation", 12),
       ("(Talk him round from his bad day.)", "Persuasion", 13)],
      "Stenn hugs the axe like an old friend. \"There you are!\" A small red vial from his kit. \"Watch stores. For the "
      "finder.\"",
      "\"Hm. It'll turn up.\" He sighs heavily.",
      "\"Axe is on my belt. Tied on. Twice.\""),
    W("Mountaineer Swarth", "\"Swarth. If you hear whistling, that's me. If you hear screaming, that's the troggs.\"",
      ("Why would the troggs scream?", "\"Because I've rigged the ridge with tripwires and bells. They hate the bells. "
                                       "Run screaming every time. It's the best part of my day.\""),
      [("(Help him reset a tripwire without setting it off.)", "Sleight of Hand", 13),
       ("(Work out where the troggs will cross the ridge next.)", "Investigation", 12)],
      "Swarth whistles happily. \"Lovely work.\" A small red vial from his kit. \"Watch stores. For a fellow tripwire "
      "enthusiast.\"",
      "A bell clangs. \"...That was us, wasn't it,\" Swarth sighs.",
      "\"Bells are set. Troggs are screaming. Good day.\""),
    W("Mountaineer Uthan", "\"Uthan. Shh. I'm counting sheep. Not sleeping - actually counting them. The farmer pays "
                           "me.\"",
      ("Why count sheep?", "\"Because they keep going missing. Troggs, wolves, or the farmer can't count. I'm here to "
                           "find out which. Forty-one. Forty-two. Was that forty-two?\""),
      [("(Count the flock correctly while he loses track.)", "Perception", 12),
       ("(Find the gap in the pen where the sheep are slipping out.)", "Investigation", 13)],
      "Uthan claps you on the back. \"Forty-two! Not troggs - a hole in the fence!\" A small red vial from his kit. "
      "\"Watch stores. Case closed.\"",
      "\"...Was it forty-one?\" He starts counting again.",
      "\"Forty-two sheep. All accounted for. I count them twice.\""),
    W("Mountaineer Wuar", "\"Wuar. Mind your step - I've just sharpened every stake on this fence. Twice.\"",
      ("Why so many stakes?", "\"Because the troggs came over this fence last winter. They won't this winter. Not "
                              "without leaving a bit of themselves behind.\""),
      [("(Help him set the last stakes in the frozen ground.)", "Athletics", 13),
       ("(Point out the stretch he's missed.)", "Perception", 12)],
      "Wuar grunts with grim satisfaction. \"Let them try now.\" A small red vial from his kit. \"Watch stores. For "
      "the fence.\"",
      "\"Hm. I'll finish it.\" He picks up another stake.",
      "\"Fence is finished. Every stake sharp. Let them come.\""),
    # ---------------------------------------------------------------- the Stonewrought Dam
    W("Mountaineer Angst", "\"Angst. It's not a mood, it's my name. Though it's a mood too, today.\"",
      ("Why the mood?", "\"I'm on dam duty. Standing on top of a wall holding back a whole loch. All day. Listening to "
                        "it creak. You'd have a mood too.\""),
      [("(Distract him from the creaking with a good story.)", "Performance", 12),
       ("(Check the creaking stretch and tell him honestly it's sound.)", "Investigation", 13)],
      "Angst lets out a long breath. \"Thank you. I needed that.\" A small red vial from his kit. \"Watch stores. Less "
      "angst now.\"",
      "\"Hm. Still creaking.\" He grips the railing tighter.",
      "\"Dam's creaking less. Mood's better. Name's the same.\""),
    W("Mountaineer Barn", "\"Barn. Like the building. Big, sturdy, and full of hay most days.\"",
      ("Full of hay?", "\"My head, the sergeant says. I say a head full of hay is warm in winter. He doesn't laugh. "
                       "Nobody laughs at that one.\""),
      [("(Laugh at his joke, and mean it.)", "Insight", 12),
       ("(Out-lift him moving the fallen dam stones.)", "Athletics", 13)],
      "Barn beams. \"Someone laughed!\" A small red vial pressed into your hand. \"Watch stores. Best day of the month.\"",
      "\"Hm. Nobody laughs.\" He sighs.",
      "\"Got a new joke. It's about a barn. Obviously.\""),
    W("Mountaineer Morlic", "\"Morlic. Engineer's guard. If Hinderweir asks, the dam is fine.\"",
      ("Is it fine?", "\"I'm paid to say it's fine. I'm also paid to stand on it. I'd like it to be fine. I check the "
                      "cracks too, when he's not looking.\""),
      [("(Measure the crack with him and record it honestly.)", "Investigation", 12),
       ("(Talk Hinderweir into getting some sleep.)", "Persuasion", 13)],
      "Morlic nods. \"Good. The truth helps.\" A small red vial from his kit. \"Watch stores. For honesty.\"",
      "\"Hm. It's fine.\" He says it to himself.",
      "\"Dam's fine. I checked too.\""),
    W("Mountaineer Haggil", "\"Haggil. Not Haggis - that's my brother. He's on the other end of the dam.\"",
      ("Do you and Haggis get along?", "\"We shout to each other across the dam every morning. Same joke, every "
                                       "morning, for nine years. He's never once laughed. Neither have I.\""),
      [("(Shout something across the dam that finally makes them both laugh.)", "Performance", 13),
       ("(Carry a message to his brother for him.)", "Persuasion", 12)],
      "Haggil grins. \"Nine years! Finally!\" A small red vial from his pack. \"Watch stores. Tell Haggis I said hello.\"",
      "\"Hm. Same as ever.\" He shouts the old joke anyway.",
      "\"Haggis laughed. Once. I'll treasure it.\""),
    W("Mountaineer Haggis", "\"Haggis. Not Haggil - that's my brother. He's on the other end of the dam. He's not funny.\"",
      ("Is he not funny?", "\"Nine years he's shouted the same joke across the dam. Nine years. Don't tell him, but I "
                           "laughed once. The first time. I've kept a straight face since.\""),
      [("(Keep his secret and help him think of a better joke.)", "Insight", 12),
       ("(Help him reinforce the old dam railing.)", "Athletics", 13)],
      "Haggis chuckles. \"A better joke! He'll never see it coming.\" A small red vial from his kit. \"Watch stores. Our "
      "secret.\"",
      "\"Hm. Never mind.\" He looks across the dam at his brother.",
      "\"New joke's ready. Tomorrow morning. He won't know what hit him.\""),
    # ---------------------------------------------------------------- Algaz Station and the north road
    W("Mountaineer Brokk", "\"Brokk. Algaz Station. Gateway to the Wetlands - when the road's open.\"",
      ("Is it open?", "\"Open-ish. Traders get through if they're lucky. The Dragonmaw are thick in the hills past the "
                      "tunnel. We hold this end. Somebody had better hold the other.\""),
      [("(Tell him what you know of the road north.)", "Persuasion", 12),
       ("(Spot the signal fire on the far ridge before he does.)", "Perception", 13)],
      "Brokk nods. \"Useful.\" A small red vial from his kit. \"Watch stores. Stay safe on the road.\"",
      "\"Hm. Nothing new.\" He looks north again.",
      "\"Road's open-ish. Still holding this end.\""),
    W("Mountaineer Hammerfall", "\"Hammerfall. Yes, like the clan. No, I'm not that Hammerfall. I wish.\"",
      ("Which Hammerfall?", "\"The heroes. Statues, songs, the lot. I'm the other Hammerfall. The one who guards a "
                            "tunnel and gets asked about statues. Every. Single. Day.\""),
      [("(Ask about him, not the statues.)", "Insight", 12),
       ("(Help him hold the station door against the wind.)", "Athletics", 13)],
      "Hammerfall grins. \"You asked about ME! Nobody does that.\" A small red vial pressed into your hand. \"Watch "
      "stores. For the question.\"",
      "\"...Statues. It's always statues.\" He sighs.",
      "\"Nobody's asked about statues today. A good day.\""),
    W("Mountaineer Luxst", "\"Luxst. Night watch. It's morning, isn't it. I've missed my bed again.\"",
      ("Missed your bed?", "\"Night watch ends at dawn. Then there's the report. Then breakfast. Then someone wants a "
                           "hand. By the time I'm free, it's night watch again. I haven't slept since the thaw.\""),
      [("(Cover the end of his watch so he can finally sleep.)", "Persuasion", 13),
       ("(Show him a trick for staying sharp on no sleep.)", "Survival", 12)],
      "Luxst yawns enormously. \"Bless you.\" A small red vial from his kit. \"Watch stores. Goodnight. Good morning. "
      "Whatever it is.\"",
      "\"Hm. Another day without sleep.\" He blinks heavily.",
      "\"Slept four hours. Best sleep since the thaw.\""),
    W("Mountaineer Morran", "\"Morran. Mind the crate - it's full of letters going north. Nobody's carried them yet.\"",
      ("Why not?", "\"The road's dangerous and the pay's terrible. So the letters sit. Hundreds of them. People's mums, "
                   "sweethearts, debts. Sitting in a crate.\""),
      [("(Sort the letters so the urgent ones go first.)", "Investigation", 12),
       ("(Persuade a trader heading north to carry the crate.)", "Persuasion", 13)],
      "Morran beams. \"The letters'll get through!\" A small red vial from his kit. \"Watch stores. From everyone's mum.\"",
      "\"Hm. They'll sit another week.\" He pats the crate sadly.",
      "\"Letters went north. A few came back. Life goes on.\""),
    W("Mountaineer Yuttha", "\"Yuttha. Station cook, station guard, station everything. What do you need?\"",
      ("Station everything?", "\"We're short-handed. So I cook, I guard, I mend the boots, I write the reports. If you "
                              "need anything at Algaz, I'm the dwarf. There isn't another one.\""),
      [("(Haul the great stew pot onto the fire for her.)", "Athletics", 12),
       ("(Help her mend a pile of boots before the shift change.)", "Sleight of Hand", 13)],
      "Yuttha grins and presses a small red vial on you. \"An extra pair of hands! Watch stores. Come back any time.\"",
      "\"Hm. I'll manage.\" She always does.",
      "\"Stew's on. Boots are mended. Reports are late.\""),
    W("Mountaineer Zwarn", "\"Zwarn. If you see a kobold with a candle, tell me. I've a bet on.\"",
      ("A bet?", "\"With Brokk. Whoever spots the most candle-kobolds this month buys the ale. I'm losing. Badly.\""),
      [("(Spot a candle-kobold for him on the ridge.)", "Perception", 13),
       ("(Help him cheat - just a little - on the tally.)", "Deception", 12)],
      "Zwarn whoops. \"That's one for me!\" A small red vial from his kit. \"Watch stores. Don't tell Brokk.\"",
      "\"Hm. Brokk's winning.\" He sighs.",
      "\"Catching up on Brokk. The ale's mine this month.\""),
    W("Mountaineer Stormpike", "\"Stormpike. Long way from Alterac, I know. My clan's there. I'm here.\"",
      ("Why are you here?", "\"Because someone has to hold Loch Modan, and the Stormpikes owe Ironforge a debt. I'm the "
                            "payment. It's a cold payment.\""),
      [("(Tell him something true about his clan's honour.)", "History", 13),
       ("(Steady him when news from home is bad.)", "Persuasion", 12)],
      "Stormpike nods slowly. \"Thank you.\" A small red vial from his pack. \"Watch stores. Stormpikes remember their "
      "friends.\"",
      "\"Hm. Words.\" He looks north, toward home.",
      "\"Still holding Loch Modan. The debt's nearly paid.\""),
    W("Mountaineer Rockgar", "\"Rockgar. Watch the edge. It's a long way down to the station.\"",
      ("Do you like heights?", "\"Hate them. Posted to the cliff path anyway. The captain says it builds character. "
                               "I've built plenty of character. Mostly fear.\""),
      [("(Talk him through looking over the edge without flinching.)", "Persuasion", 13),
       ("(Show him the safe footholds on the cliff path.)", "Acrobatics", 12)],
      "Rockgar breathes out. \"I looked! I looked down!\" A small red vial pressed on you. \"Watch stores. For courage.\"",
      "\"No. No, I'm not looking.\" He presses back against the rock.",
      "\"Looked over the edge twice today. Still hate it.\""),
    W("Mountaineer Ganin", "\"Ganin. Don't startle the ram - she's carrying the station's supplies.\"",
      ("Is she a good ram?", "\"The best. Carries twice what a mule does and only bites the captain. She knows the road "
                             "better than I do.\""),
      [("(Load the ram's pack without being butted.)", "Animal Handling", 12),
       ("(Balance her load so she can make the climb.)", "Investigation", 13)],
      "Ganin laughs as the ram nuzzles you. \"She likes you!\" A small red vial from his kit. \"Watch stores. For the "
      "ram's friend.\"",
      "The ram butts you flat. \"...She doesn't like you,\" Ganin says, helping you up.",
      "\"The ram remembers you. She hasn't bitten anyone today.\""),
    W("Mountaineer Flint", "\"Flint. Lighting the beacon tonight. If you see it lit, the troggs are coming.\"",
      ("How often is it lit?", "\"Twice this winter. Both times false alarms. Both times my fault. Third time, it had "
                               "better be real, or the captain says I'm on boar duty.\""),
      [("(Check that the beacon's dry and ready to light.)", "Investigation", 12),
       ("(Help him tell a real trogg raid from a false alarm.)", "Survival", 13)],
      "Flint grins with relief. \"No boar duty for me!\" A small red vial from his kit. \"Watch stores. You've saved my "
      "dignity.\"",
      "\"Hm. Boar duty it is, then.\" He sighs.",
      "\"Beacon's dry. No false alarms. No boar duty.\""),
]
