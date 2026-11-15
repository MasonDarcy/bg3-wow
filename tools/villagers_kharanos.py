"""SPOILERS - Kharanos's villagers, each with their own talk (villagers.py; townsfolk.py builds them).
The town at the crossroads below Ironforge: the Thunderbrew distillery and Belm's inn, the gnome refugees camped among
the dwarves, the Watch at the gates, and everyone waiting on a road that won't open."""
from villager_defs import P

PEOPLE = [
    P("Beldin Steelgrill", "noble",
      ["\"Depot's closed. Depot's always closed now. What do you need - and please say it's not a requisition.\"",
       "\"If you're here about the missing crates, I've already written to Ironforge. Four times.\""],
      [("What happened to the crates?", "\"Nothing happened to them, that's the problem. They're sitting at the far "
                                        "end of the pass, on the wrong side of a shut gate, waiting for a mule that "
                                        "isn't coming.\"")],
      [("(Untangle his shipping manifests and find the crates that are actually here.)", "Investigation", 13),
       ("(Convince him to open the depot's spare stores to the refugees.)", "Persuasion", 13)],
      "Beldin takes off his spectacles and pinches his nose. \"...Thank you. Truly.\" A purse is counted out. \"From "
      "the depot's discretionary fund. I'm using my discretion.\"",
      "\"I'm afraid that's not how depots work.\" He's already reaching for his quill.",
      "\"Depot's still closed. But it's a more organised closed.\""),
    P("Binjy Featherwhistle", "tinker",
      ["\"A clockwork steed! Fastest legs on the mountain! Well, they will be, once they stop running backwards.\"",
       "\"Want to see the Mark Four? Stand back. Further. Bit further. Perfect.\""],
      [("Why do they run backwards?", "\"Snow gets in the gyroscope! Gnomeregan never had snow. Or weather. Or a sky. "
                                      "I'm learning a lot about skies.\"")],
      [("(Diagnose the snow-clogged gyroscope.)", "Investigation", 12),
       ("(Take the Mark Four for a test ride and stay in the saddle.)", "Acrobatics", 13)],
      "\"Forwards! It went FORWARDS!\" Binjy throws their arms around your middle, then remembers themselves and "
      "presses coins into your hand. \"Test pilot's wages!\"",
      "The steed goes briskly backwards into a snowbank, with you on it. \"...Mark Five,\" Binjy writes.",
      "\"The Mark Five goes forwards. Mostly. Occasionally sideways.\""),
    P("Boran Ironclink", "smith",
      ["\"You'll want armour, by the look of you. You'll want it more when you've met a troll.\"",
       "\"Ironclink armour - three generations, and not a single complaint. Not one that lived, anyway.\""],
      [("Is that a joke?", "\"Half. The other half's why I make the plates thicker than the Watch asks for.\"")],
      [("(Spot the weak rivet on the breastplate before he sells it.)", "Perception", 13),
       ("(Tell him which old dwarven style the helm he's copying comes from.)", "History", 12)],
      "\"Hah! Sharp eyes.\" Boran claps your shoulder, hard enough to rattle your teeth, and counts out a few coins. "
      "\"Three generations. Now four, if you count your eyes.\"",
      "\"No, that's sound.\" He taps it with a hammer, pleased with himself. \"Sound as the mountain.\"",
      "\"Armour's thicker this year. You know why.\""),
    P("Captured Leper Gnome", "tinker",
      ["\"Don't come closer. Please. I don't... I don't know if it spreads. Nobody knows.\"",
       "\"They tied me here so I wouldn't wander. I don't blame them. I don't know where I'd go.\""],
      [("What happened to you?", "\"I was in the deep labs when it went wrong. I remember a green light. I remember "
                                 "running. I don't remember coming out. I'm told I did.\"")],
      [("(Talk to them gently until they remember their own name.)", "Persuasion", 13),
       ("(Check the sores on their hands and say honestly what you see.)", "Medicine", 12)],
      "The gnome's eyes fill. \"...Thank you. Nobody's spoken to me like a person since.\" They press a few small coins "
      "into your palm - all they have. \"Please. Take them.\"",
      "They shrink back against the post. \"Please... just go. It's easier.\"",
      "\"I remember my name now. I say it to myself, so I don't lose it again.\""),
    P("Dannie Fizzwizzle", "tinker",
      ["\"Have you seen a small brass beetle? About this big? Answers to 'Clicky'? Bites a bit?\"",
       "\"Hello! Mind your boots, Clicky likes laces.\""],
      [("What is Clicky?", "\"My clockwork beetle! I built her from a pocket watch and a bad idea. She's my best friend. "
                           "She's also escaped. Again.\"")],
      [("(Track the tiny brass beetle through the snow by its little clicking footprints.)", "Survival", 13),
       ("(Spot the glint of brass under the porch where Clicky is hiding.)", "Perception", 12)],
      "\"Clicky!\" Dannie scoops the beetle up and kisses its little brass head. Then they press coins into your hand. "
      "\"A finder's fee! Clicky says thank you. That's what the clicking means.\"",
      "There's a tiny click, very far away and getting further. \"...She'll come back. She always comes back.\"",
      "\"Clicky's on a lead now. She's furious about it.\""),
    P("Gamili Frosthide", "merchant",
      ["\"Furs, leathers, wool - everything warm, and nothing that's been near a gnome's workshop. Look around.\"",
       "\"You're shivering. That's bad for you and good for business.\""],
      [("Busy season?", "\"Busiest I've known. Everyone's freezing and no new stock's coming up the road. I'm down "
                        "to the furs nobody wanted. Now everyone wants them.\"")],
      [("(Tell the real snow-wolf pelt from the dyed dog fur she was sold.)", "Nature", 13),
       ("(Talk a passing customer into the ugliest coat in the shop.)", "Persuasion", 12)],
      "Gamili laughs out loud. \"Well, aren't you a find.\" A few coins slide across the counter. \"Come back and "
      "work my stall any time.\"",
      "\"Hm. No, I don't think so.\" She takes it back and folds it neatly away.",
      "\"Sold the ugly coat. Twice. Don't ask.\""),
    P("Golorn Frostbeard", "merchant",
      ["\"Peddler's cart, best on the mountain! Well. Only one on the mountain, now. Same thing.\"",
       "\"A customer! Or a browser. Either way, mind the empty crates.\""],
      [("Where do you usually travel?", "\"Everywhere - Thelsamar, Menethil, down to the Wetlands when the frogs "
                                        "aren't biting. Now I'm stuck selling the same pots to the same dwarves. "
                                        "They've all got pots.\"")],
      [("(Sell one of his pots to a passer-by who definitely already has a pot.)", "Deception", 13),
       ("(Fix the wobbling cart wheel before it comes off.)", "Athletics", 12)],
      "\"Ha! A born peddler!\" Golorn shakes your hand with both of his and gives you a few coins. \"If the roads open, "
      "you've a job.\"",
      "\"Ah, never mind.\" Golorn sighs. \"Nobody needs a pot today.\"",
      "\"Roads open, I'll be gone like smoke. Pots and all.\""),
    P("Grawn Thromwyn", "smith",
      ["\"Want a sword? Axe? Hammer? I'll make it. I'll make anything. I'm bored stiff.\"",
       "\"The Watch orders spearheads, spearheads, spearheads. Ask me for anything else. Please.\""],
      [("Why so bored?", "\"I'm a weaponsmith. I want to make a blade that sings. Instead I make a thousand of the same "
                         "pointy stick. My hands are dying of boredom.\"")],
      [("(Describe a blade so well he can see it.)", "Performance", 12),
       ("(Sketch him a hilt design he hasn't seen before.)", "Investigation", 13)],
      "Grawn's eyes light up like the forge. \"Yes. YES.\" He throws coins at you without counting them. \"Go away. "
      "I've work to do. Real work!\"",
      "\"Hm. Spearheads it is, then.\" He sighs and picks up his hammer.",
      "\"It sings, the new blade. Almost. Give it a week.\""),
    P("Innkeeper Belm", "inn",
      ["\"Welcome to the Thunderbrew - well, my end of it. Warm seat, hot stew, and Ragnar's ale, which I don't "
       "recommend before noon.\"",
       "\"Shut the door, friend - you're heating the mountain.\""],
      [("Is it always this full?", "\"Since the gates shut. Half of Kharanos sleeps in my common room now. I'm an "
                                   "innkeeper, a nursemaid and a referee, and I only get paid for one.\""),
       ("What about Ragnar's ale?", "\"Strong enough to strip paint. Ragnar says that's the point. I say it's why "
                                    "I've repainted twice.\"")],
      [("(Break up a quarrel over the last bed before it comes to blows.)", "Intimidation", 13),
       ("(Tell the whole common room a story that sends them all off to sleep.)", "Performance", 12)],
      "Belm wipes the bar and laughs. \"I could hire you.\" A heel of bread and a few coins from the till are pushed "
      "your way. \"On the house. Well. On my house.\"",
      "\"Ah. Well. It was worth a try.\" Belm sighs and goes back to refereeing.",
      "\"Room's warm, stew's hot. Ale's still Ragnar's, I'm afraid.\""),
    P("Jarven Thunderbrew", "brewer",
      ["\"Cellar's down there, and you're not allowed in it. Ragnar's orders. Mine too.\"",
       "\"You've a thirsty look. I've a whole cellar of things for that, and none of them for you. Unless...\""],
      [("Unless what?", "\"Unless you can tell me what's wrong with barrel nine. It's gone quiet. Barrels shouldn't go "
                        "quiet. It's unnerving.\"")],
      [("(Listen at barrel nine and work out why it's stopped working.)", "Perception", 13),
       ("(Shift the stuck bung on barrel nine without a flood.)", "Athletics", 12)],
      "\"It's bubbling! Listen to it bubble!\" Jarven beams and presses coins into your hand. \"For barrel nine. She "
      "thanks you.\"",
      "Barrel nine stays ominously silent. \"...Leave it. Maybe she's sulking.\"",
      "\"Barrel nine's singing again. Best batch of the year.\""),
    P("Jordan Stilwell", "folk",
      ["\"A friendly face! I'm a long way from Stormwind, and the cold here has teeth.\"",
       "\"Excuse me - do you know if the pass is open yet? No? No. Of course not.\""],
      [("Why are you here?", "\"I came up to deliver a commission to a smith in Ironforge. Then the gates shut behind "
                             "the wrong side of me. I've been waiting three weeks. I've learnt to like ale. A little.\"")],
      [("(Teach him how dwarves keep their hands warm in the cold.)", "Survival", 12),
       ("(Reassure him the gates will open, convincingly enough that he believes it.)", "Persuasion", 13)],
      "Jordan laughs, a little homesick. \"You're kind. Stormwind could use more of you.\" He presses a few coins on "
      "you. \"For the road - whichever road opens first.\"",
      "\"Yes. Well.\" He doesn't sound convinced, and turns back to watching the gate.",
      "\"Still waiting on the pass. I'm getting used to the ale.\""),
    P("Kogan Forgestone", "guard",
      ["\"State your business. Quick - my beard's frozen to my collar.\"",
       "\"Stay where I can see you. Not because you're trouble. Because it's dull and you're something to look at.\""],
      [("Is it dull, guarding Kharanos?", "\"Dull's good. Dull means the trolls are somewhere else. I'll take dull. "
                                          "Mostly.\"")],
      [("(Point out the track he missed leading down to the river.)", "Survival", 13),
       ("(Help him chip the ice off the gate hinges.)", "Athletics", 12)],
      "\"Huh. Good work.\" Kogan fishes a small red vial out of his kit. \"Watch spares. Don't drink it all at once.\"",
      "\"Ach, never mind. I'll see to it.\" He goes back to staring at the road.",
      "\"Still dull. Long may it last.\""),
    P("Kreg Bilmn", "merchant",
      ["\"General supplies! Rope, torches, flint, and something I think is soap. Buy the soap. Please.\"",
       "\"Ah, a customer. You've the look of someone heading somewhere cold and dark. I've just the torches.\""],
      [("What's wrong with the soap?", "\"Nothing! It's excellent soap. It's just... green. And it smells of "
                                       "turnips. Nobody wants it. I've got forty bars.\"")],
      [("(Sell the green turnip soap to a passing gnome as 'Gnomeregan's finest'.)", "Deception", 12),
       ("(Work out what the soap was actually meant to be.)", "Investigation", 13)],
      "\"Ha! Thirty-nine bars to go!\" Kreg counts coins into your hand, delighted. \"Commission! Honest commission!\"",
      "\"No. No, it's soap. It's definitely soap.\" Kreg looks less sure than he sounds.",
      "\"Thirty-nine bars of soap. Make me an offer.\""),
    P("Loslor Rudge", "tinker",
      ["\"Don't mind the smoke, it's mostly decorative. Mostly.\"",
       "\"Mechanical problems? I'm a tinker. Personal problems? Also a tinker. I'll try anything.\""],
      [("What do you fix?", "\"Locks, clocks, pots, plows, the odd heart - that was a pocket watch, before you ask. "
                            "Dwarven hands, gnome tricks. Best of both.\"")],
      [("(Fix the jammed lock on her toolbox without the key.)", "Sleight of Hand", 13),
       ("(Talk her down from melting the broken clock for scrap.)", "Persuasion", 12)],
      "\"Well, I'll be.\" Loslor grins and tucks a few coins into your hand. \"A fellow tinker. Or a fellow fool. Same "
      "thing.\"",
      "There's a crunch, and Loslor winces. \"...I'll take it from here.\"",
      "\"The clock's ticking again. So's the toolbox, which is new.\""),
    P("Milli Featherwhistle", "tinker",
      ["\"Binjy's steeds go backwards; mine go up. Neither of us is happy about it.\"",
       "\"Want to buy a clockwork steed? Discount if you don't mind flying. Briefly.\""],
      [("Why do yours go up?", "\"Overwound mainspring! Too much spring, not enough sense. Same as me, Binjy says. "
                               "Binjy can talk - theirs go backwards.\"")],
      [("(Unwind the mainspring the exact right amount.)", "Sleight of Hand", 12),
       ("(Out-argue Binjy on her behalf, just this once.)", "Persuasion", 13)],
      "\"Ha! Take THAT, Binjy!\" Milli presses coins into your hand. \"A bonus! From the winning team!\"",
      "The steed launches skyward and lands on the roof. \"...I'll get the ladder,\" Milli sighs.",
      "\"Mine go up a little less now. Binjy's furious.\""),
    P("Mountaineer Dolf", "guard",
      ["\"Halt. Oh. Sorry - habit. What can I do for you?\"",
       "\"You headed out past the gates? Better you than me.\""],
      [("What's past the gates?", "\"Troggs, trolls, wolves and a lot of snow. In that order, if you're lucky. All at "
                                  "once, if you're not.\"")],
      [("(Teach him the knot that keeps a cloak shut in a gale.)", "Sleight of Hand", 12),
       ("(Out-stare the wolf that's been circling his post.)", "Intimidation", 13)],
      "\"Huh! That'll do.\" Dolf digs a small red vial out of his pack. \"Watch spares. Better in your hands.\"",
      "\"Ach. Never mind.\" He hunches back into his cloak.",
      "\"Wolf's gone. Cloak's shut. Good day so far.\""),
    P("Ozzie Togglevolt", "tinker",
      ["\"Shh! I'm listening to the snow. It's very informative, if you know how to hear it.\"",
       "\"You're interrupting an experiment! Wonderful, I needed a break.\""],
      [("What does the snow tell you?", "\"How deep, how cold, how long till it melts. I'm building a machine that "
                                        "listens for me. It currently listens to itself, and it's very smug.\"")],
      [("(Work out why the listening machine only hears itself.)", "Investigation", 13),
       ("(Name the rune for 'ear' that he's drawn backwards.)", "Arcana", 12)],
      "\"It hears the snow! It HEARS the SNOW!\" Ozzie presses coins into your hands with both of his. \"Science! "
      "Partners in science!\"",
      "The machine makes a smug little whirr. \"...It likes the sound of you, at least,\" Ozzie says.",
      "\"The machine hears the snow. It doesn't like what it hears, but it hears it.\""),
    P("Pilot Bellowfiz", "folk",
      ["\"Pilot Bellowfiz! Siege engines, mostly. Mostly not right now. Mostly grounded.\"",
       "\"You want to know about flying? Ask me anything. Ask me nothing, actually - I'm still dizzy.\""],
      [("Grounded?", "\"Engine overheated in the snow. Then it froze. Then it did both at once, which shouldn't be "
                     "possible. It's in pieces in the shed, sulking.\"")],
      [("(Help him work out how an engine can freeze and overheat at once.)", "Investigation", 13),
       ("(Steady his nerves before his next test run.)", "Persuasion", 12)],
      "\"By my beard - that's it!\" Bellowfiz shakes your hand and presses a few coins on you. \"You'll have a seat on "
      "the maiden flight. Second seat. Behind the shield.\"",
      "\"Hm. No, that's not it.\" He wanders off towards the shed, muttering.",
      "\"Engine's in one piece. Neither frozen nor on fire. A good day.\""),
    P("Pilot Stonegear", "folk",
      ["\"Don't let Bellowfiz tell you his engine's better. It's not. Mine's better. Mine just hasn't proved it.\"",
       "\"You've a steady look. Ever fancied being a co-pilot? There's a vacancy. Don't ask why.\""],
      [("Why is there a vacancy?", "\"My last co-pilot decided he preferred the ground. Permanently. Not like that - "
                                   "he's a baker now. In Ironforge. On the far side of the gates. Lucky man.\"")],
      [("(Prove you've the stomach to be a co-pilot without being sick.)", "Acrobatics", 13),
       ("(Calculate how much fuel he really needs.)", "Investigation", 12)],
      "\"Ha! You're hired! Unpaid. Well - paid this much.\" Stonegear counts out a few coins. \"Welcome aboard. "
      "Eventually.\"",
      "\"Ah. No. The ground's for you, friend.\" He pats your shoulder sympathetically.",
      "\"Still need a co-pilot. Still not paying.\""),
    P("Ragnar Thunderbrew", "brewer",
      ["\"Thunderbrew! The finest ale under the mountain, and you're standing in its house. Show some respect - or "
       "buy a pint, which is the same thing.\"",
       "\"You've the look of someone who's never tasted real ale. Let's fix that.\""],
      [("What makes Thunderbrew special?", "\"Mountain water, mountain barley, mountain-sized patience, and a secret "
                                           "ingredient my grandfather took to his grave. I dug him up for it. Joking. "
                                           "Mostly.\""),
       ("Is it true it strips paint?", "\"Belm's been telling tales. It strips WEAK paint.\"")],
      [("(Down a tankard of Thunderbrew without flinching.)", "Athletics", 13),
       ("(Guess the secret ingredient.)", "Investigation", 14)],
      "Ragnar roars with delight and slaps the bar so hard the tankards jump. \"A dwarf after my own heart!\" Coins "
      "come your way. \"Drink to my health. Then drink again.\"",
      "\"HA! Not even close!\" Ragnar wipes a tear of laughter away. \"Come back when you've a dwarf's throat.\"",
      "\"Another round? Of course another round.\""),
    P("Razzle Sprysprocket", "tinker",
      ["\"Psst! You. Yes, you. Want to see the most dangerous thing in Kharanos? It's in my bag.\"",
       "\"I'm not supposed to talk to strangers about my work. But you're not a stranger. You're a customer.\""],
      [("What's in the bag?", "\"A self-lighting firecracker that hasn't decided when to light itself. I'm carrying it "
                              "very carefully. Very, very carefully. Would you like to hold it?\"")],
      [("(Calmly talk Razzle into leaving the firecracker in the snow, well away from town.)", "Persuasion", 13),
       ("(Take the firecracker and pinch out its fuse in one quick move.)", "Sleight of Hand", 13)],
      "There's a fizz, a pop, and nothing else. Razzle breathes again. \"...Right. Right. Good.\" They press coins into "
      "your hand, shaking. \"Hazard pay.\"",
      "There's a bang behind the stables and a lot of shouting. \"...That wasn't me,\" Razzle says quickly.",
      "\"The bag's empty now. I'm making a new one. Smaller. Probably.\""),
    P("Senir Whitebeard", "folk",
      ["\"Oh! Hello. Not many strangers come by these days. What can I do for you?\"",
       "\"Mind the step, it's older than me, and that's saying something.\""],
      [("You live here long?", "\"All my life. I was a hunter, once - up in the hills, after the bears. Now my "
                               "knees won't take the hills, and the bears are welcome to them.\"")],
      [("(Tell him what made the tracks you saw coming into town.)", "Survival", 13),
       ("(Listen to his best hunting story and ask the question he's been waiting for.)", "Insight", 12)],
      "Senir's face creases into a grin. \"Ha! You'd have made a hunter.\" He presses a few coins on you. \"Go on. "
      "Before I tell you another story.\"",
      "\"Ah, well.\" He shrugs, eyes on the hills. \"Different bears, these days.\"",
      "\"Bears are in the hills. I'm by the fire. That's how it should be.\""),
    P("Tannok Frosthammer", "inn",
      ["\"Mind the tray! Mind the - thank you. Tavern hand, Thunderbrew's. What'll it be?\"",
       "\"If you're looking for Belm, she's in the back. If you're looking for a drink, I'm closer.\""],
      [("How long have you worked here?", "\"Since I could carry a tankard. Ragnar says I've carried more ale than "
                                          "the brewery's made, which is impossible, but he's the boss.\"")],
      [("(Carry a full tray through the crowded common room without spilling a drop.)", "Acrobatics", 13),
       ("(Remember every order shouted at you at once.)", "Perception", 12)],
      "\"Ha! You'd make a tavern hand!\" Tannok pushes a heel of bread and a few coins across the bar. \"From the tips "
      "jar. Don't tell Belm.\"",
      "There's a crash of tankards. \"...I'll fetch the mop,\" Tannok sighs.",
      "\"Tray's full, room's fuller. Same as always.\""),
    P("Thamner Pol", "healer",
      ["\"Hold still. Let me look at you. Hm. You'll live. Most folk who come through here do.\"",
       "\"Another one with frost-nip? No? Good - I've enough of those. What is it, then?\""],
      [("Busy season?", "\"Troll arrows, trogg bites, and dwarves who think the cold can't touch them. It can. Half "
                        "my work is pulling toes back from the brink.\"")],
      [("(Help bind the patient groaning on the cot.)", "Medicine", 12),
       ("(Notice how tired he looks.) You should sit down a moment.", "Insight", 13)],
      "\"...Aye. Aye, I should.\" He sits, and for a moment doesn't say anything. Then he presses a small red vial into "
      "your hand. \"Here. You've a kind eye. Use that before you need me.\"",
      "\"Kind of you, but I've work to do.\" He's already turning back to his shelves.",
      "\"Mind you keep that draught for when it counts.\""),
    P("Tharek Blackstone", "folk",
      ["\"Cold one today, isn't it? They're all cold ones. Can I help you with something?\"",
       "\"You're new. I can tell. You're still looking up at the mountain like it's going to do something.\""],
      [("Isn't it?", "\"It's been here a hundred thousand years. It's not going to do anything. It's us who need to do "
                     "something - like open the bloody gates.\"")],
      [("(Win the argument about whether the gates should stay shut.)", "Persuasion", 13),
       ("(Read what's really behind his anger.)", "Insight", 12)],
      "Tharek huffs, then laughs despite himself. \"Fair. Fair enough.\" A few coins pressed on you. \"Buy yourself "
      "something warm. And a better argument.\"",
      "\"Hm. We'll agree to disagree.\" He stalks off towards the inn.",
      "\"Gates are still shut. I'm still angry. That's two things you can rely on.\""),
    P("Thrawn Boltar", "smith",
      ["\"Smith's supplies. Coal, flux, ingots, tongs. If it goes in a forge, I sell it.\"",
       "\"You don't look like a smith. You look like someone who needs one. Wrong stall.\""],
      [("Is business good?", "\"Every smith in Kharanos is working day and night for the Watch, and the coal's "
                             "running low. So, yes. Too good.\"")],
      [("(Grade the ingots and spot which ones are poor iron passed off as good.)", "Investigation", 13),
       ("(Lift the sack of coal onto the cart without splitting it.)", "Athletics", 12)],
      "\"Huh. Not bad.\" Thrawn counts out a few coins with careful, sooty fingers. \"A smith's thanks. Rare as good "
      "iron.\"",
      "\"No. No, that's not right.\" He takes over without another word.",
      "\"Coal's low. Iron's honest. That's the best I can say.\""),
    P("Tog Rustsprocket", "tinker",
      ["\"Careful! That's a prototype. Actually, they're all prototypes. Step anywhere you like, it'll break something.\"",
       "\"A visitor! Quick - hold this lever. Don't pull it. Unless I say. Then pull it hard.\""],
      [("What does the lever do?", "\"It either warms the whole room or sets fire to it. That's what we're finding "
                                   "out. Exciting, isn't it?\"")],
      [("(Pull the lever at exactly the right moment.)", "Acrobatics", 12),
       ("(Work out from the diagram whether it'll warm or burn.)", "Investigation", 13)],
      "There's a gentle whoosh and the room fills with warmth. \"WARMS!\" Tog cries, and presses coins into your hand. "
      "\"We did science!\"",
      "There's a whoosh and a smell of singed beard. \"...Burns, then,\" Tog writes in a little book.",
      "\"It warms now. Mostly. Keep a bucket nearby.\""),
    P("Yori Crackhelm", "folk",
      ["\"Don't mind me, just cleaning my helm. Third crack this month. Name's Yori, and it's not a coincidence.\"",
       "\"You ever been hit on the head by a falling icicle? I have. Many times. They seem to like me.\""],
      [("How did you get the cracks?", "\"Icicles, mostly. One trogg. One very excited ram. And once, Ragnar's "
                                       "tankard, which I deserved.\"")],
      [("(Spot the icicle about to fall on him before it does.)", "Perception", 13),
       ("(Mend the crack in his helm so it'll hold.)", "Sleight of Hand", 12)],
      "\"Ha! You've saved my head!\" Yori pats his helm fondly and gives you a few coins. \"It's not much of a head, "
      "but it's the only one I've got.\"",
      "There's a clang as something bounces off his helm. \"...Fourth crack,\" Yori says, resigned.",
      "\"Helm's holding. Icicles are waiting. It's a war.\""),
    P("Zamael Lunthistle", "folk",
      ["\"Oh - hello. Forgive me, I'm... thinking. About something I'd rather not think about.\"",
       "\"You're kind to stop. Most folk walk past. I don't blame them.\""],
      [("What's on your mind?", "\"Home. Gnomeregan. I had a workshop there, and a garden of copper flowers that "
                                "opened when you whistled. I don't suppose they're still opening.\"")],
      [("(Whistle a tune and help him remember the happy parts.)", "Performance", 12),
       ("(Tell him something true and comforting about home.)", "Persuasion", 13)],
      "Zamael smiles - a small, real smile. \"...Thank you. I needed that.\" He presses a few coins on you. \"For the "
      "tune. Keep it.\"",
      "\"Kind of you.\" He looks away, towards the mountain. \"But some things don't mend.\"",
      "\"I whistle now, sometimes. Just in case the flowers can hear.\""),
]
