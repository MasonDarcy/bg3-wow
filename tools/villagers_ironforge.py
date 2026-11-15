"""SPOILERS - Ironforge's villagers, each with their own talk (villagers.py; townsfolk.py builds them).
The city under the regency: the king turned to stone, the regent's Anvilrage in the halls, everyone choosing a side
and keeping their voice down. Their talk is the mood of the city, never the way through its encounters."""
from villager_defs import P

PEOPLE = [
    # ---------------------------------------------------------------- the bank
    P("Bailey Stonemantle", "if_merchant",
      ["\"Stonemantle Bank. Your gold is safe with us. Safer than you are, these days.\"",
       "\"Deposits to the left, withdrawals to the right, complaints to my brother.\""],
      [("Is the bank still safe?", "\"The vaults are three hundred feet of granite down. The regent's men have tried the "
                                   "doors twice. The doors won. Stonemantles have kept them shut through four kings, and "
                                   "we'll keep them shut through a regent.\"")],
      [("(Spot the clerk who's been quietly skimming the ledgers.)", "Investigation", 13),
       ("(Assure a panicking customer their gold is safe - and make them believe it.)", "Persuasion", 12)],
      "Bailey nods slowly, which from a Stonemantle is a standing ovation. A few coins slide across the counter. \"With "
      "the bank's thanks. Don't spend it all at once. Don't spend it at all - deposit it.\"",
      "\"Hm. I'll handle it.\" She returns to her ledger with a small, disapproving sniff.",
      "\"Your gold's safe. Mine too. That's what matters.\""),
    P("Barnum Stonemantle", "if_merchant",
      ["\"Complaints? My sister sent you. She always sends them to me.\"",
       "\"Welcome to Stonemantle Bank, where your gold is secure and your patience is tested.\""],
      [("Do you get many complaints?", "\"Since the regent? Hundreds. 'Is my gold safe?' Yes. 'Can the Dark Irons take "
                                       "it?' No. 'Will you lend to the loyalists?' Keep your voice down.\"")],
      [("(Sort the mountain of complaint letters into the ones that matter.)", "Investigation", 12),
       ("(Read whether the dwarf in the queue is a customer or one of the regent's informers.)", "Insight", 13)],
      "Barnum lets out a long breath. \"You've a banker's head.\" A few coins from his own purse. \"For the trouble. And "
      "the discretion.\"",
      "\"No. No, I don't think so.\" He reaches for the next complaint.",
      "\"Fewer complaints today. Only two hundred.\""),
    P("Soleil Stonemantle", "if_merchant",
      ["\"The youngest Stonemantle, and the only one who smiles. Welcome. How can the bank help?\"",
       "\"Don't mind my cousins - they think smiling costs extra. It doesn't. Yet.\""],
      [("Is business good?", "\"Odd. Deposits are up - everyone wants their gold behind our doors, not under their "
                             "beds. Withdrawals are up too - everyone wants to leave. Nobody can. So the gold just sits. "
                             "I've never seen the vaults so full.\"")],
      [("(Do the sums on a tangled loan faster than she can.)", "Investigation", 13),
       ("(Charm the grumpy old customer who's been shouting at the counter.)", "Persuasion", 12)],
      "Soleil laughs and claps her hands. \"Oh, you're good.\" A few coins pressed into your palm. \"Don't tell my "
      "cousins I gave you those. They'd have a fit.\"",
      "\"Ah, well. Can't win them all.\" She smiles anyway and turns to the next customer.",
      "\"Vaults are full. Nobody's leaving. I'm still smiling.\""),
    # ---------------------------------------------------------------- the merchants
    P("Bretta Goldfury", "if_merchant",
      ["\"Guns, powder, shot. And no, I don't sell to Anvilrage. They have their own.\"",
       "\"You've the look of someone who could use a rifle. Most folk could, now.\""],
      [("Do the Anvilrage bother you?", "\"They come in, they look at the stock, they look at me. I look back. They "
                                        "leave. I'm a gunsmith in a city full of nervous dwarves. I don't scare easy.\"")],
      [("(Field-strip and rebuild a jammed rifle while she times you.)", "Sleight of Hand", 13),
       ("(Stare down the Anvilrage soldier who's lingering by her door.)", "Intimidation", 13)],
      "Bretta's grin is fierce. \"Ha! That's the spirit.\" A few coins come across the counter. \"For the city. The real "
      "one.\"",
      "\"Hm. Not today.\" She goes back to oiling her barrels.",
      "\"Powder's dry. Door's watched. Same as ever.\""),
    P("Bromiir Ormsen", "if_merchant",
      ["\"Heavy armour. The heaviest. If you can lift it, you can wear it.\"",
       "\"Plate, mail, a helm that'll stop a troll's axe. You'll want all three, the way things are going.\""],
      [("Who's buying?", "\"Everyone, and quietly. Loyalists, mostly. They come in after dark and pay in old coin. I "
                         "don't ask. I just fit the plates.\"")],
      [("(Lift the full plate cuirass onto the stand without dropping it.)", "Athletics", 13),
       ("(Spot the flaw in the mail he was sold by a Dark Iron smith.)", "Perception", 12)],
      "Bromiir grunts, impressed. \"Strong arms, sharp eyes.\" A few coins from his purse. \"Armour won't help you if "
      "you can't carry it. You can.\"",
      "\"Steady - steady - no.\" He takes the weight back. \"I'll manage.\"",
      "\"Plates are thick. Customers come after dark. That's the trade now.\""),
    P("Bryllia Ironbrand", "if_merchant",
      ["\"General goods! Rope, torches, salt, and the last good bootlaces in Ironforge.\"",
       "\"Come in, come in. Don't mind the soldiers outside. They're not customers. Pity.\""],
      [("Why the last good bootlaces?", "\"Because the bootlace-maker went to the loyalists and the regent's men took his "
                                        "stall. So these are the last. I'm charging accordingly.\"")],
      [("(Haggle her down on the bootlaces, then pay full price anyway.)", "Persuasion", 12),
       ("(Notice which of her goods the Anvilrage keep eyeing - and why.)", "Insight", 13)],
      "Bryllia laughs. \"You're a strange one. A good strange.\" A few coins come back across the counter. \"Go on. "
      "Before I change my mind.\"",
      "\"Hm. No sale, friend.\" She tucks the laces away.",
      "\"Last good bootlaces. Still last. Still good.\""),
    P("Dolman Steelfury", "if_merchant",
      ["\"Weapons. Swords, axes, hammers. The regent's men can't stop me selling them - yet.\"",
       "\"Want an edge? Every dwarf in the city does. Even the ones pretending they don't.\""],
      [("Yet?", "\"There's talk of a ban. 'For the peace of the city.' Peace. Ha. If they ban weapons, only the "
                "Anvilrage will have them. That's the point.\"")],
      [("(Balance a sword on one finger to prove it's well made.)", "Acrobatics", 12),
       ("(Tell him which old dwarven forge stamped the axe on his wall.)", "History", 13)],
      "Dolman's eyes gleam. \"A dwarf who knows steel.\" A few coins pressed on you. \"Keep your blade close. You may "
      "need it sooner than you think.\"",
      "\"No. Not quite.\" He hangs the axe back on its hook.",
      "\"No ban yet. Selling fast while I can.\""),
    P("Lissyphus Finespindle", "if_merchant",
      ["\"Light armour - leathers, silks, padded jacks. For those who'd rather move than stand and take it.\"",
       "\"You walk lightly. You'd suit leather. Let me show you.\""],
      [("Who buys light armour?", "\"Scouts. Thieves. Folk who'd rather not be seen. More of those every day. I don't "
                                  "ask what they're hiding from. I can guess.\"")],
      [("(Model a leather jerkin and move in it like a shadow.)", "Stealth", 13),
       ("(Tell good silk from cheap Dark Iron imitation.)", "Investigation", 12)],
      "Lissyphus smiles thinly. \"You've an eye. And a quiet step.\" A few coins slip into your hand. \"Discretion is "
      "worth paying for.\"",
      "\"Hm. Not quite the fit.\" She folds the jerkin away.",
      "\"Silks for show, leather for running. Business is brisk.\""),
    # ---------------------------------------------------------------- the inns
    P("Bruuk Barleybeard", "if_inn",
      ["\"Stonefire Tavern! Sit, drink, and don't talk about the regent. Or do - quietly.\"",
       "\"What'll it be? Ale? Stout? The good stuff's under the bar, for folk who don't drink with Anvilrage.\""],
      [("Who are the right folk?", "\"The ones who toast the king. The real one. Under their breath, mind.\""),
       ("Is it safe to talk here?", "\"Safer than most places. My barmaid's got ears like a bat. If an Anvilrage walks "
                                    "in, we all start singing about sheep.\"")],
      [("(Toast the king quietly enough that only the right ears hear it.)", "Stealth", 13),
       ("(Lead the bar in a rousing song about sheep, just in case.)", "Performance", 12)],
      "Bruuk grins and slides a plate of bread and a few coins across the bar. \"You'll fit in here. On the house.\"",
      "\"Hm. Maybe keep it down, friend.\" He goes back to polishing tankards.",
      "\"Sheep song's ready. Just in case.\""),
    P("Edris Barleybeard", "if_inn",
      ["\"Careful, love - floor's wet. Not ale. Well, mostly ale.\"",
       "\"Another face! Sit wherever you like. Except there. That's for regulars.\""],
      [("Who's the regular?", "\"An old soldier. Comes in every night, sits there, drinks one ale, says nothing, leaves. "
                              "Lost his whole squad in the Military Ward. He's waiting for something.\"")],
      [("(Carry a tray of drinks through the crowded room without spilling a drop.)", "Acrobatics", 13),
       ("(Notice who in the bar is listening too closely.)", "Perception", 12)],
      "Edris laughs and pushes bread and a few coins across the bar. \"From the tips jar. You've earned them. Don't tell "
      "Bruuk.\"",
      "\"Oh, love.\" She sighs and fetches the mop.",
      "\"Floor's dry. For now.\""),
    P("Gwenna Firebrew", "if_inn",
      ["\"A friendly face! Thank the Light. All I get these days are Anvilrage and gnomes who can't afford a drink.\"",
       "\"Sit down, sit down. You look like you've walked all the way from Dun Morogh. Have you?\""],
      [("Do the Anvilrage drink here?", "\"Every night, and they never pay. 'Requisitioned for the regent.' I've started "
                                        "watering their ale. Don't tell anyone.\"")],
      [("(Help her water the Anvilrage ale without them noticing.)", "Sleight of Hand", 12),
       ("(Talk a gnome refugee into a free meal without hurting their pride.)", "Persuasion", 13)],
      "Gwenna laughs, a bright sound in a dark city. A meal on the house and a few coins are pushed your way. \"You're "
      "welcome here any time.\"",
      "\"Oh, well. Never mind.\" She shrugs and goes back to the bar.",
      "\"Their ale's half water now. They haven't noticed.\""),
    P("Innkeeper Firebrew", "if_inn",
      ["\"Welcome to the Stonefire Inn - oldest in Ironforge, and still warm, whatever's going on outside.\"",
       "\"Shut the door, love. There's a draught, and some of it's Dark Iron.\""],
      [("Are there rooms?", "\"For the right folk. Not for Anvilrage. I tell them we're full. We're always full, for "
                            "them.\""),
       ("How long have you kept the inn?", "\"Forty years, and my mother before me. We've seen kings come and go. We'll "
                                           "see the regent go, too.\"")],
      [("(Help her turn away an Anvilrage soldier wanting a room, politely.)", "Deception", 13),
       ("(Calm the gnome family arguing over the last bed.)", "Insight", 12)],
      "Firebrew smiles warmly and presses a meal and a few coins on you. \"You've a good heart. The city needs those.\"",
      "\"Ah, well.\" She sighs. \"Another night.\"",
      "\"Still full - for them. Always room for you.\""),
    # ---------------------------------------------------------------- the court and the League
    P("Curator Thorius", "if_court",
      ["\"The Hall of Explorers is closed to visitors. Mostly. You don't look like you'll break anything.\"",
       "\"Please don't touch the exhibits. They're older than your grandfather's grandfather.\""],
      [("Why is the hall closed?", "\"The regent's orders. She doesn't like the League - we ask too many questions "
                                   "about old things. Dark Iron things.\"")],
      [("(Date the fossil in the case correctly.)", "History", 13),
       ("(Notice which exhibit has been quietly moved since this morning.)", "Perception", 12)],
      "Thorius brightens. \"Remarkable! A scholar!\" A few coins pressed into your hand. \"For the League's gratitude. "
      "Don't tell the regent.\"",
      "\"Hm. Not quite.\" He goes back to dusting the cases.",
      "\"Exhibits are safe. Mostly. I check twice a day now.\""),
    P("High Explorer Magellas", "if_court",
      ["\"The Explorers' League. Or what's left of it in the city. What do you want?\"",
       "\"You've the look of someone who's been somewhere. Good. Most folk in Ironforge haven't left the city in "
       "weeks.\""],
      [("What's the League doing?", "\"Waiting. Watching. Writing it all down. Someone has to remember what really "
                                    "happened here, when the histories are written.\"")],
      [("(Give him an honest account of what you've seen outside the city.)", "Persuasion", 13),
       ("(Read the old League map on his desk and point out the error.)", "Investigation", 13)],
      "Magellas nods slowly. \"Useful. Very useful.\" A few coins and a scholar's thanks. \"Keep your eyes open. The "
      "League always needs eyes.\"",
      "\"Hm. Nothing new.\" He turns back to his maps.",
      "\"Still writing it all down. It's a long book now.\""),
    P("Royal Historian Archesonus", "if_court",
      ["\"History! Ask me anything. The founding, the wars, the line of kings. I know it all.\"",
       "\"Ah, a visitor. Do you know the Ironforge succession? No? Sit down. This will take a while.\""],
      [("What does history say about regents?", "\"That they rarely give up the seat willingly. But they always give it "
                                                "up, in the end. History is patient.\""),
       ("Who was the first king?", "\"Modimus Anvilmar. A great king, though his beard was famously thin. Sit down, "
                                   "I'll tell you about the beard.\"")],
      [("(Recite the line of Ironforge's kings without a mistake.)", "History", 13),
       ("(Sit through the whole story of the thin beard without nodding off.)", "Insight", 12)],
      "Archesonus beams. \"A student of history!\" He presses a few coins on you. \"Come back. I'll tell you about the "
      "War of the Three Hammers. It's longer.\"",
      "\"Hm. The young never listen.\" He sighs and returns to his books.",
      "\"Ask me about the beard. Please. Nobody ever asks about the beard.\""),
    P("Senator Barin Redstone", "if_court",
      ["\"Senator Redstone. Speak quickly - the regent's men watch who I talk to.\"",
       "\"You're not from the court. Good. I'm tired of the court.\""],
      [("Does the senate support the regent?", "\"The senate supports whoever holds the seat. That's the problem. Some of "
                                               "us remember the king. Some of us remember too well what the regent's "
                                               "husband did to us.\"")],
      [("(Say what the senate should do, convincingly enough that he listens.)", "Persuasion", 13),
       ("(Notice the informer pretending not to listen to you both.)", "Perception", 13)],
      "Redstone looks at you properly. \"...You're right. Of course you're right.\" A few coins, passed quietly. \"For "
      "your trouble. And your silence.\"",
      "\"Hm. Words are cheap.\" He walks away, back to the court.",
      "\"I'm still in the senate. Still watching. Still waiting.\""),
    # ---------------------------------------------------------------- the gryphon master
    P("Gryth Thurden", "if_folk",
      ["\"Gryphons! Fastest way out of the city - if they'll let you fly.\"",
       "\"Want to fly somewhere? The birds are restless. So am I.\""],
      [("Why are the gryphons restless?", "\"They feel it too. The city's wrong. The regent's men tried to ground the "
                                          "flights. The gryphons bit three of them. I didn't stop them.\"")],
      [("(Calm the restless gryphon pacing its perch.)", "Animal Handling", 12),
       ("(Help him check a gryphon's saddle straps for sabotage.)", "Investigation", 13)],
      "Gryth grins. \"They like you. That's rare.\" A few coins pressed quietly into your hand. \"Fly safe. And fly "
      "free.\"",
      "The gryphon snaps at you. \"...Leave it to me,\" Gryth says.",
      "\"The birds are calmer. So am I. Mostly.\""),
    # ---------------------------------------------------------------- Tinker Town
    P("High Tinker Mekkatorque", "if_gnome",
      ["\"Ah - a visitor to our little corner. Forgive the mess. We're gnomes in a dwarven city. It's mostly mess.\"",
       "\"High Tinker Mekkatorque, at your service. What remains of Gnomeregan is here, and it's grateful to be "
       "anywhere.\""],
      [("How are your people?", "\"Alive. That's more than I could say for many, after Gnomeregan. We have roofs, food, "
                                "work. The regent tolerates us. For now. That 'for now' keeps me awake.\""),
       ("Will you ever go home?", "\"Every gnome here dreams of it. One day. With the right plan, the right tools, the "
                                  "right friends. I'm working on all three.\"")],
      [("(Give him real hope about Gnomeregan - nothing false.)", "Persuasion", 13),
       ("(Spot the flaw in the plan sketched on his workbench.)", "Investigation", 13)],
      "Mekkatorque smiles, warm and tired. \"Thank you. Truly.\" A few coins and a little red vial from the refugees' "
      "store. \"We share what we have.\"",
      "\"Ah. Well. We'll keep working.\" He turns back to his blueprints.",
      "\"Still planning. Always planning. One day.\""),
    P("Klockmort Spannerspan", "if_gnome",
      ["\"Shh! I'm calibrating. If you sneeze, three weeks of work goes up in smoke.\"",
       "\"Oh! Hello! Don't sneeze. Please. I mean it.\""],
      [("What are you calibrating?", "\"A clock that tells the time in Gnomeregan. Not here - there. So we always know "
                                     "what time it is at home. It's very important. Emotionally.\"")],
      [("(Hold the tiny gear perfectly still while he sets it.)", "Sleight of Hand", 13),
       ("(Work out how many hours ahead Gnomeregan's clock should run.)", "Investigation", 12)],
      "\"Perfect! It's perfect!\" Klockmort presses coins and a little red vial into your hands. \"Now we always know "
      "what time it is at home.\"",
      "Something goes ping. \"...Three weeks,\" Klockmort whispers. \"Three weeks.\"",
      "\"The clock runs. It's suppertime at home right now.\""),
    P("Master Mechanic Castpipe", "if_gnome",
      ["\"Master Mechanic Castpipe. If it's broken, I fix it. If it's not broken, I improve it until it is.\"",
       "\"You've a mechanical problem? Good. I'm bored. Bring it here.\""],
      [("Why bored?", "\"Because there's nothing to build! No workshops, no materials, no space. I fix kettles. Me! "
                      "I built half of Gnomeregan's steam vents! Now I fix kettles.\"")],
      [("(Bring him a real puzzle - describe a contraption you've seen on the road.)", "Investigation", 12),
       ("(Help him strip a jammed engine down to its last bolt.)", "Athletics", 13)],
      "Castpipe's eyes light up. \"Now THAT'S interesting!\" Coins and a little red vial from the refugees' store are "
      "pressed on you. \"Come back with more problems!\"",
      "\"Hm. Kettle problem. Boring.\" He sighs and picks up a wrench.",
      "\"Still fixing kettles. But I've improved them. They whistle in harmony now.\""),
    # ---------------------------------------------------------------- the Mystic Ward
    P("Tynnus Venomsprout", "if_folk",
      ["\"Psst. You look like someone who appreciates rare goods. Very rare. Very quiet.\"",
       "\"Don't stare. Walk past me slowly, like you're browsing. Good.\""],
      [("What do you sell?", "\"Things. Useful things. Things the regent's men would rather you didn't have. I don't ask "
                             "where they come from, and neither should you.\"")],
      [("(Haggle with a dealer who's clearly done this a thousand times.)", "Deception", 13),
       ("(Work out whether his 'rare goods' are real or fake.)", "Insight", 13)],
      "Tynnus grins, all teeth. \"Ha! You're good.\" A few coins slip into your hand. \"For a fellow appreciator of rare "
      "goods. You didn't get these from me.\"",
      "\"Hm. Not interested.\" He melts back into the shadows.",
      "\"Still selling. Still quiet. Still not here.\""),
]


POOLS = {
    # the gate wardens: fourteen spawns, eight conversations
    "Ironforge Guard": dict(like="if_guard", after="\"For the king. The real one.\"", sets=[
        (["\"Citizen. Keep moving. The regent's men count who lingers.\"",
          "\"State your business, and keep your voice down when you do.\""],
         ("Who do you serve?", "\"The king. The real one. I take the regent's orders because I have to. I wear the king's "
                               "colours because I want to.\""),
         [("(Swear quietly that you're with the loyalists.)", "Deception", 13),
          ("(Read whether he's a loyalist himself, or testing you.)", "Insight", 12)],
         "The guard's jaw unclenches. A red vial goes from his belt to your hand without either of you looking at it. "
         "\"Didn't get that from me.\"",
         "\"I'll thank you to move along.\" He turns back to the hall."),
        (["\"Halt. Oh. You. Fine. Go on through.\"",
          "\"You've been here before. I remember faces. It's my job.\""],
         ("Do you remember everyone?", "\"Every face that comes through this gate. Including the ones that shouldn't. I "
                                       "keep a list. In my head. Where the regent can't read it.\""),
         [("(Describe a face you've seen around the city that worried you.)", "Perception", 13),
          ("(Help him remember the face he's been trying to place.)", "Investigation", 12)],
         "\"...Yes. That one. I knew it.\" A red vial pressed quietly into your hand. \"For the help. Not a word.\"",
         "\"Hm. No, doesn't ring a bell.\" He looks back at the gate."),
        (["\"Ugh. Another shift. Another twelve hours of standing in a draught.\"",
          "\"Don't mind my grumbling. Gate wardens grumble. It's in the oath.\""],
         ("What's worst about the job?", "\"Standing still. The draught. The Anvilrage strutting past like they own the "
                                         "place. Which, on paper, they do. That's the worst part.\""),
         [("(Stand his post for a few minutes so he can stretch his legs.)", "Persuasion", 12),
          ("(Show him a trick for keeping warm while standing still.)", "Athletics", 13)],
         "\"Bless you.\" He stretches with a groan and slips you a red vial. \"Guardhouse stores. For a friend.\"",
         "\"Never mind. I'll survive. Probably.\" He stamps his feet."),
        (["\"Mind the Anvilrage, citizen. They're in a mood today.\"",
          "\"Walk on. If the soldiers stop you, you've never spoken to me.\""],
         ("What's put them in a mood?", "\"Something's gone missing from the regent's stores, and they're blaming "
                                        "everyone. Mostly us. I'm not saying we did it. I'm not saying we didn't.\""),
         [("(Keep a straight face while he very nearly confesses.)", "Insight", 13),
          ("(Slip past the Anvilrage checkpoint behind him without being stopped.)", "Stealth", 12)],
         "The guard almost smiles. \"You'll do.\" A red vial from his belt, passed without a word.",
         "\"Move along, citizen.\" His face closes like a door."),
        (["\"Ironforge Guard. Twenty years on this gate. Never seen it like this.\"",
          "\"You're a long way from home, by your walk. Welcome to what's left of Ironforge.\""],
         ("Like what?", "\"Dwarves afraid in their own halls. Soldiers who don't salute the throne. A king who can't "
                        "speak. Twenty years. Never like this.\""),
         [("(Remind him what he's guarding, and why it still matters.)", "Persuasion", 13),
          ("(Name the battle on the old shield hanging behind him.)", "History", 12)],
         "He stands a little straighter. \"...Aye. Aye, it does.\" A red vial slips from his hand to yours. \"Thank you.\"",
         "\"Hm. Easy words.\" He looks away down the hall."),
        (["\"Keep your hands where I can see them. Not because you're trouble. Because the regent's men are watching.\"",
          "\"Easy, citizen. Act natural. Like I'm checking your papers.\""],
         ("Is it always this tense?", "\"Since the king went to stone. Every guard's watched, every word's weighed. "
                                      "You learn to talk without moving your lips.\""),
         [("(Hold a whole conversation with him without moving your lips.)", "Deception", 12),
          ("(Point out which Anvilrage soldier is watching you both.)", "Perception", 13)],
         "\"Ha. You're a natural.\" A red vial passes between you as if it were papers. \"Your papers are in order, "
         "citizen.\"",
         "\"Papers seem fine. Move along.\" His eyes never leave the soldiers."),
        (["\"Halt. Name? Never mind. I don't want to know. Safer that way.\"",
          "\"You didn't see me. I didn't see you. That's how we all get through the day.\""],
         ("Why safer?", "\"Because if I don't know your name, I can't give it to anyone. The regent's people ask a lot "
                        "of questions. I'd rather not know the answers.\""),
         [("(Leave him a sign only loyalists would recognise.)", "Sleight of Hand", 13),
          ("(Convince him you're no threat to him or his.)", "Persuasion", 12)],
         "A tiny nod. A red vial, tucked into your hand. \"For a friend whose name I don't know.\"",
         "\"Move on. Please.\" He looks anywhere but at you."),
        (["\"Gate Warden. Don't ask me to open it. Only the king can order that. And he's... indisposed.\"",
          "\"Another one asking about the gates? The answer's still no.\""],
         ("Will the gates ever open?", "\"When the king says. Or when the regent decides. Or when someone takes the "
                                       "decision out of both their hands. Those are the three ways.\""),
         [("(Get him to tell you which of the three he's hoping for.)", "Insight", 13),
          ("(Win a bet with him about when the gates will open.)", "Deception", 12)],
         "He snorts, then laughs softly. \"Fair enough.\" A red vial from the guardhouse stores. \"Don't tell the "
         "sergeant.\"",
         "\"Still no.\" He turns back to the gate."),
    ]),
    # Tinker Town's refugees: ten spawns, six conversations
    "Gnome Citizen": dict(like="if_gnome", after="\"Thank you. We'll manage. We always do.\"", sets=[
        (["\"Oh! A big person! Hello! Mind your feet, the floor's covered in springs.\"",
          "\"Welcome to Tinker Town! It's not much of a town. It's mostly tinker.\""],
         ("How do you like Ironforge?", "\"It's very... stone. Everything's stone. Gnomeregan had copper and steam and "
                                        "lights. Here it's stone, stone, more stone. The dwarves seem to like it.\""),
         [("(Help them sweep up the springs before someone slips.)", "Perception", 12),
          ("(Tell them something good about Ironforge they hadn't noticed.)", "Persuasion", 13)],
         "\"Oh, thank you!\" A few coins and a little red vial are pressed into your hand. \"From the refugees' store. "
         "We share.\"",
         "\"Oh. Never mind.\" They go back to their springs."),
        (["\"Don't touch that! It's a prototype! Everything's a prototype!\"",
          "\"Oh, hello! Are you here about the explosion? There wasn't an explosion. Ignore the smoke.\""],
         ("What exploded?", "\"Nothing! Well. A kettle. Well. A kettle I improved. It's fine. It's mostly fine. The "
                            "eyebrows will grow back.\""),
         [("(Work out what made the improved kettle explode.)", "Investigation", 13),
          ("(Help them clear the smoke before the dwarves notice.)", "Athletics", 12)],
         "\"You're a genius!\" Coins and a little red vial from the refugees' store are pressed on you. \"Consultant's "
         "fee!\"",
         "Something goes bang. \"...That one was a toaster,\" the gnome says weakly."),
        (["\"Excuse me - have you seen my cousin? Small, gnomish, carrying a large wrench?\"",
          "\"I keep losing people in this city. Everyone's so tall. I can't see past their knees.\""],
         ("When did you last see your cousin?", "\"This morning. He went to buy bolts from a dwarf and never came back. "
                                                "He's probably fine. He's probably arguing about the price. He does "
                                                "that.\""),
         [("(Find the cousin in the crowd by the sound of haggling.)", "Perception", 13),
          ("(Reassure them, honestly, that he's probably fine.)", "Insight", 12)],
         "\"Oh, thank goodness.\" Coins and a little red vial, pressed into your hand. \"For being kind to a worried "
         "gnome.\"",
         "\"Oh. Never mind. I'll keep looking.\" They wander off, peering at knees."),
        (["\"Shh. I'm listening to the stone. Dwarves say it sings. I can't hear it. Can you?\"",
          "\"Is it true dwarves can hear the mountain? I've been trying for weeks.\""],
         ("Can you hear it?", "\"Not a note. I've tried ears to the wall, a tin can, a very sensitive device. Nothing. "
                              "Either dwarves are lying, or I'm deaf. I'm hoping they're lying.\""),
         [("(Press an ear to the wall and describe what you hear, convincingly.)", "Deception", 12),
          ("(Explain how the dwarves say they hear the stone.)", "History", 13)],
         "\"I KNEW it!\" They press coins and a little red vial on you, delighted. \"Thank you! Back to the tin can!\"",
         "\"Oh. Still nothing, then.\" They sigh and press their ear back to the wall."),
        (["\"Do you think the regent will let us stay? Everyone says yes. Everyone also says it nervously.\"",
          "\"Hello. Sorry. Everyone in Tinker Town's a bit nervous today. It's the soldiers.\""],
         ("Why are you nervous?", "\"The Anvilrage keep counting us. Counting! Why count us? Nobody counts dwarves. I "
                                  "don't like being counted.\""),
         [("(Calm them down - honestly.)", "Persuasion", 13),
          ("(Notice why the soldiers really keep counting.)", "Insight", 13)],
         "They take a deep breath. \"Thank you. That helps.\" Coins and a little red vial from the refugees' store. "
         "\"We look after our friends.\"",
         "\"Oh. Right.\" They still look nervous."),
        (["\"Ahem. I am Professor of Applied Sprockets, formerly of Gnomeregan. Currently unemployed.\"",
          "\"A visitor! Would you like a lecture on sprockets? It's free. It's very long.\""],
         ("Tell me about sprockets.", "\"Sprockets! The unsung heroes of machinery! Without sprockets, nothing turns! "
                                      "Nothing! ...Nobody listens. Nobody ever listens.\""),
         [("(Listen to the whole sprocket lecture and ask a clever question.)", "Insight", 12),
          ("(Name the arcane principle behind their best sprocket.)", "Arcana", 13)],
         "The professor beams. \"A student!\" Coins and a little red vial are pressed on you. \"Your first sprocket "
         "lesson is paid for. Return for lesson two.\"",
         "\"Hm. Nobody listens.\" They sigh and polish a sprocket."),
    ]),
}
