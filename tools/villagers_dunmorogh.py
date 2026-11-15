"""SPOILERS - the rest of Dun Morogh's villagers, each with their own talk (villagers.py; townsfolk.py builds them):
the Amberstill ranch, Chill Breeze, Steelgrill's depot at the Gnomeregan front, Gol'Bolar and Misty Pine, Helm's Bed
Lake, North Gate Pass. And the pools for the names spawned many times."""
from villager_defs import P

PEOPLE = [
    # ---------------------------------------------------------------- the Amberstill ranch
    P("Rudra Amberstill", "folk",
      ["\"If you've come about the rams, talk to Veron. If you've come about Veron, talk to me. I'm his mother.\"",
       "\"You've walked a long way to an empty farm. Sit. There's tea, if you don't mind it tasting of ram.\""],
      [("Is the farm struggling?", "\"Every farm's struggling. We can't sell, can't buy, and the wolves eat better "
                                   "than we do. But Amberstills have weathered worse. Three plagues and a flood.\"")],
      [("(Help her darn the torn shearing sack before the next clip.)", "Sleight of Hand", 12),
       ("(Tell her honestly how her son's doing with the rams.)", "Insight", 13)],
      "Rudra's face softens. \"...Thank you. He'd never tell me himself.\" She presses a few coins into your hand. "
      "\"From the jar. Don't argue with an Amberstill.\"",
      "\"Hm. Well.\" She sips her tea, unconvinced, and the conversation's over.",
      "\"Tea's still on. Still tastes of ram.\""),
    P("Turuk Amberstill", "smith",
      ["\"Only weaponsmith this side of Kharanos. Only one fool enough to work out here, too.\"",
       "\"You'll want an edge for the road. Everyone does. Let me see what you're carrying.\""],
      [("Why work out here?", "\"Family. And quiet. Kharanos is all hammering and gnomes. Here it's just me, the "
                              "anvil and my brother's rams screaming at dawn. Peaceful.\"")],
      [("(Temper a blade in the snow at just the right moment.)", "Sleight of Hand", 13),
       ("(Talk him into teaching you the family's sharpening secret.)", "Persuasion", 12)],
      "Turuk grins through his beard. \"Not bad for an outsider.\" A few coins land on the anvil. \"For your trouble. "
      "Tell no one about the secret.\"",
      "\"Ach - you've ruined the temper.\" He sighs and sets the blade aside.",
      "\"Edge'll hold through a troll. Probably two.\""),
    P("Veron Amberstill", "rancher",
      ["\"Easy now - he kicks. What brings you out to the pens?\"",
       "\"Mind your fingers near that one. Can I help you?\""],
      [("How are the rams?", "\"Skittish. Something's been prowling the fences at night - wolves, maybe, or worse. The "
                             "rams know before we do.\"")],
      [("(Calm the skittish ram stamping in its pen.)", "Animal Handling", 12),
       ("(Help wrestle the escaped ram back over the fence.)", "Athletics", 13)],
      "The ram settles, and Veron lets out a long breath. \"Well, I'll be. Here - you've earned this.\" A few coins and "
      "a nod of real respect.",
      "The ram butts you flat on your back in the snow. \"...Maybe leave it to me,\" says Veron, trying not to laugh.",
      "\"The rams like you. That's more than they say for most.\""),
    P("Yarlyn Amberstill", "folk",
      ["\"Shh! Don't startle the lambs. They've only just stopped crying for their mothers.\"",
       "\"You've a gentle step. Good. The young ones scare easy this winter.\""],
      [("Where are their mothers?", "\"Wolves. Three ewes in a week. Veron sleeps in the barn with a pitchfork now, "
                                    "and I bottle-feed the lambs. It's a ranch, not a nursery, but there it is.\"")],
      [("(Coax a frightened lamb into taking the bottle.)", "Animal Handling", 13),
       ("(Help her reinforce the lambing pen against the wolves.)", "Athletics", 12)],
      "Yarlyn smiles, tired and grateful. \"You've a good heart.\" She presses a few coins on you. \"The lambs say "
      "thank you. Well, they say 'baa'. Same thing.\"",
      "The lamb bleats and bolts. \"...They'll come round,\" Yarlyn sighs.",
      "\"The lambs are drinking. The wolves are hungry. We'll see who wins.\""),
    # ---------------------------------------------------------------- Chill Breeze
    P("Angus", "guard",
      ["\"Stand clear of the mortar, if you value your eyebrows.\"",
       "\"Dwarven Mortar Team! Best aim on the mountain. Shorty'll tell you different. Shorty's wrong.\""],
      [("Is the mortar accurate?", "\"Within a hundred paces. Which, out here, is accurate. If you want accuracy, buy "
                                   "a bow.\"")],
      [("(Work out the range to the far ridge for the next shot.)", "Investigation", 13),
       ("(Tell Angus he's a better shot than Shorty - convincingly.)", "Deception", 12)],
      "\"HA! I knew it!\" Angus slaps the mortar barrel, then winces and shakes his hand. A small red vial comes out of "
      "his kit. \"Watch spares. For a fine judge of talent.\"",
      "\"Hm. You've been talking to Shorty.\" He turns back to the mortar, sulking.",
      "\"Shorty still thinks he's the better shot. Shorty's still wrong.\""),
    P("Hegnar Rumbleshot", "smith",
      ["\"Guns! Guns and powder and a bit of shot. Mind the barrels - full, every one.\"",
       "\"You've the look of someone who's never fired a proper dwarven gun. A tragedy. Let's fix it.\""],
      [("Isn't powder dangerous in the cold?", "\"Damp's worse than cold. Keep it dry, keep it close, keep it away "
                                               "from gnomes. Three rules. You'd be amazed how many break the third.\"")],
      [("(Clean and reassemble a jammed gun, blind, the way he does it.)", "Sleight of Hand", 13),
       ("(Hit the target post at fifty paces with his old rifle.)", "Perception", 13)],
      "Hegnar whoops and claps his hands. \"A natural!\" A few coins come your way. \"If you ever want a proper gun, "
      "you come to Rumbleshot.\"",
      "There's a click and a fizz and nothing else. \"...Damp,\" Hegnar sighs. \"Always the damp.\"",
      "\"Powder's dry. Barrels are full. Gnomes are kept away.\""),
    P("Rifleman Middlecamp", "guard",
      ["\"Keep low, keep quiet, and don't stand on the skyline. Trolls shoot back.\"",
       "\"You're blocking my sightline. Thank you. That's better.\""],
      [("Seen many trolls?", "\"Every day, on the far ridge. Watching us like we watch them. One of these days one "
                             "side's going to stop watching.\"")],
      [("(Spot the troll scout hiding on the far ridge before he does.)", "Perception", 14),
       ("(Help him wax his rifle stock against the frost.)", "Sleight of Hand", 12)],
      "Middlecamp nods slowly, eyes never leaving the ridge. \"Good eyes.\" A small red vial is pressed into your hand. "
      "\"Watch issue. You'll want it out there.\"",
      "\"Nothing there. Wind in the pines.\" He settles back down to wait.",
      "\"Still watching. They're still watching back.\""),
    P("Rifleman Wheeler", "guard",
      ["\"Morning! Or evening. I lose track up here. Want to hear a joke? It's about a troll.\"",
       "\"You look like you need cheering up. Lucky for you, I'm hilarious.\""],
      [("Go on, then. The joke.", "\"How many trolls does it take to light a fire? None - they just eat the wood and "
                                  "complain. ...Middlecamp doesn't laugh either.\"")],
      [("(Laugh at his joke so convincingly he believes you.)", "Deception", 12),
       ("(Tell him a joke funnier than his.)", "Performance", 13)],
      "Wheeler doubles over laughing. \"Oh, that's GOOD!\" He presses a small red vial on you, still wheezing. \"Watch "
      "spares. Worth it for that alone.\"",
      "\"Hm. Tough crowd.\" Wheeler sighs and looks back at the ridge.",
      "\"Got a new joke. Still about trolls. Still terrible.\""),
    P("Shorty", "guard",
      ["\"Whatever Angus told you, it was a lie. I'm the better shot.\"",
       "\"Mind the powder keg. And the mortar. And Angus - he's a menace.\""],
      [("Why are you called Shorty?", "\"Because I'm the tallest dwarf in the Watch. Mountaineers have a sense of "
                                      "humour. A bad one.\"")],
      [("(Settle the argument over who's the better shot, once and for all.)", "Persuasion", 13),
       ("(Help him haul a fresh crate of mortar shells up the slope.)", "Athletics", 12)],
      "Shorty beams down at you from his considerable height. \"Fair and square.\" A small red vial from his kit. "
      "\"Watch spares. Don't tell Angus.\"",
      "\"Hm. Angus has got to you.\" Shorty sighs and goes back to the mortar.",
      "\"I'm still taller. I'm still the better shot. Angus can cope.\""),
    P("Spotter Klemmy", "guard",
      ["\"Keep moving, citizen - unless you've something to report?\"",
       "\"Spotter Klemmy. I see everything. Mostly snow. But everything.\""],
      [("What do you see?", "\"Smoke from the troll camp. Wolves on the ridge. A trogg that's been sitting on the same "
                            "rock for three days. I think it's stuck. I've named it Gerald.\"")],
      [("(Count the wolves in the pack on the ridge before they move.)", "Perception", 13),
       ("(Read the smoke from the troll camp and say what they're cooking.)", "Survival", 12)],
      "Klemmy writes it down with great ceremony. \"Excellent report.\" A small red vial is handed over. \"Watch "
      "spares. Keep your eyes open out there.\"",
      "\"Hm. Not quite.\" Klemmy crosses something out in their notebook.",
      "\"Gerald's still on his rock. I think we're friends now.\""),
    P("Tundra MacGrann", "folk",
      ["\"Shh. Downwind, please. You'll spook every boar between here and the lake.\"",
       "\"A hunter? No. You walk like a city dwarf. Still, you're welcome at my fire.\""],
      [("What do you hunt?", "\"Boar, mostly. Bear, when I'm feeling brave. Trolls, never - they hunt back, and "
                             "they're better at it.\"")],
      [("(Read the boar tracks by the stream and say how fresh they are.)", "Survival", 13),
       ("(Move through the snow behind him without a sound.)", "Stealth", 12)],
      "Tundra grunts, impressed despite himself. \"You'd make a hunter yet.\" A few coins from his pouch. \"For your "
      "trouble. And for being quiet.\"",
      "A boar crashes away through the trees. Tundra closes his eyes. \"...Downwind,\" he says.",
      "\"Boar's on the fire. Stay for supper, if you're downwind.\""),
    # ---------------------------------------------------------------- Steelgrill's depot, the Gnomeregan front
    P("Burdrak Harglhelm", "merchant",
      ["\"Hides! Tanned, cured, and only a little smelly. Best leather this side of Kharanos.\"",
       "\"You'll want a leather jerkin for the cold. Not that one. That one's for a gnome.\""],
      [("Who are your customers?", "\"Mountaineers, mostly, and the gnomes up at the depot. Gnomes want everything "
                                   "in tiny sizes and bright colours. I've learnt to dye leather pink. Don't ask.\"")],
      [("(Tell him which dye will hold in this cold and which will flake.)", "Nature", 13),
       ("(Talk a gnome into buying the jerkin that's two sizes too big.)", "Persuasion", 12)],
      "Burdrak chuckles and counts out a few coins. \"You've a head for trade. If you ever want to learn tanning, the "
      "smell gets better. Eventually.\"",
      "\"Hm. No sale.\" He goes back to his hides.",
      "\"Pink leather's selling well. I don't understand gnomes.\""),
    P("Gretta Ganter", "merchant",
      ["\"Fish! Fresh from the lake. Well. Fresh from a hole in the ice on the lake. Same fish.\"",
       "\"You want to buy a fish, or you want to learn to catch one? The second's cheaper.\""],
      [("How do you fish through ice?", "\"Patience, a sharp auger and a lot of swearing. The fish don't care about "
                                        "the cold. I do.\"")],
      [("(Tie a fishing knot that won't slip in the cold.)", "Sleight of Hand", 12),
       ("(Spot where the fish are gathering under the ice.)", "Perception", 13)],
      "Gretta grins and slaps a few coins into your palm. \"A fisher's luck! Come down to the lake sometime. Bring "
      "your own swearing.\"",
      "\"Hm. Not today.\" She shrugs. \"Fish don't bite every day.\"",
      "\"Fish are biting. So's the cold.\""),
    P("Keeg Gibn", "brewer",
      ["\"Wine! Real wine, from real grapes. Well - real-ish. I'm working on the grapes.\"",
       "\"You've a refined look about you. Care to taste a vintage? It's only a week old, but it's very confident.\""],
      [("Where do you get grapes up here?", "\"I don't! I make wine from frost-cherries and stubbornness. It's a "
                                            "bold vintage. Very bold. Possibly hostile.\"")],
      [("(Taste the vintage and describe it in words that make Keeg proud.)", "Performance", 13),
       ("(Work out what's making the wine taste of copper.)", "Investigation", 12)],
      "Keeg clasps your hands, delighted. \"A connoisseur! At last!\" He presses coins on you. \"For your discerning "
      "palate. Come back for the next vintage.\"",
      "\"...Hm. Everyone's a critic.\" Keeg sniffs and corks the bottle.",
      "\"Next vintage is bolder. I'm almost afraid of it.\""),
    P("Marleth Barleybrew", "brewer",
      ["\"Barleybrew! The ale that Thunderbrew is jealous of. Want to see why?\"",
       "\"You've come to the right brewery. Ignore Rejold - he's my brother, and he's wrong about everything.\""],
      [("What's wrong with Rejold?", "\"He thinks hops belong in ale. Hops! In ALE! I've told him a hundred times. "
                                     "He doesn't listen. He's not even listening now.\"")],
      [("(Take Marleth's side in the great hops argument.)", "Persuasion", 12),
       ("(Taste both brothers' ales and say which is better - and mean it.)", "Insight", 13)],
      "Marleth punches the air. \"HA! Did you hear that, Rejold?\" He counts coins into your hand. \"For a dwarf of "
      "taste.\"",
      "\"Hm. Rejold's paid you, hasn't he.\" Marleth narrows his eyes and turns away.",
      "\"Rejold's still wrong. I'm still right. Ale's still good.\""),
    P("Namdo Bizzfizzle", "tinker",
      ["\"Engineering supplies! Cogs, springs, wire, and a box of something that hums. Don't touch the box.\"",
       "\"Ah, a customer! You look like you need a gyroscope. Everyone needs a gyroscope.\""],
      [("What's in the humming box?", "\"No idea! Salvaged it from Gnomeregan on the way out. It's been humming for a "
                                      "month. I'm too scared to open it and too curious to throw it away.\"")],
      [("(Listen to the box and work out what's making it hum.)", "Arcana", 13),
       ("(Sort the jumbled bin of springs by size, fast.)", "Investigation", 12)],
      "Namdo gasps and claps. \"Of course! Of COURSE!\" Coins are pressed into your hand. \"Consultant's fee! I can "
      "sleep tonight!\"",
      "The box hums louder. \"...Maybe don't touch it again,\" Namdo says faintly.",
      "\"The box still hums. I've named it. I talk to it. It's fine.\""),
    P("Onin MacHammar", "folk",
      ["\"Don't mind the shouting from the depot. It's just the gnomes arguing with the dwarves. Again.\"",
       "\"You've walked into the middle of a family argument. A very big family. Two families, actually.\""],
      [("What are they arguing about?", "\"Who gets the warm bunks. Who gets the stores. Who's to blame for "
                                        "Gnomeregan. That last one gets loud.\"")],
      [("(Step in and calm the argument at the depot before fists fly.)", "Persuasion", 13),
       ("(Intimidate both sides into a sulky truce.)", "Intimidation", 13)],
      "Onin laughs and claps you on the back. \"You've done in five minutes what the depot master couldn't do in five "
      "weeks.\" A few coins pressed on you.",
      "There's a crash from the depot. \"...Never mind,\" Onin sighs. \"They'll tire themselves out.\"",
      "\"Quiet at the depot today. Suspicious, really.\""),
    P("Rejold Barleybrew", "brewer",
      ["\"Barleybrew Brewery! Best ale on the mountain, thanks to me. Don't listen to Marleth.\"",
       "\"You'll want the hoppy one. Trust me. Marleth's ale tastes like wet bread.\""],
      [("What's the hops argument?", "\"Marleth's a traditionalist. He thinks hops are a fad. They've been around a "
                                     "thousand years! Some fad.\"")],
      [("(Take Rejold's side in the great hops argument.)", "Persuasion", 12),
       ("(Guess which hops he's used in today's batch.)", "Nature", 13)],
      "Rejold whoops and slaps the bar. \"A dwarf of sense!\" Coins come your way. \"Drink one for me. The hoppy one.\"",
      "\"Hm. Marleth's got to you.\" Rejold sighs and goes back to his kettle.",
      "\"Hops. In ale. It's not complicated.\""),
    P("Sprok", "folk",
      ["\"Away Team, reporting! Well, I'm the whole away team. The rest of the team went away. Further away.\"",
       "\"You don't look like you're from round here. Neither am I. Want to compare notes?\""],
      [("Where are you from?", "\"Booty Bay! Long way south. Sun, sea, sharks. I came north on a trading job. The "
                               "trade went sour, the boat left, and here I am. In the snow. I hate snow.\"")],
      [("(Strike a deal with Sprok that leaves you both better off.)", "Persuasion", 13),
       ("(Work out what he's really smuggling under his coat.)", "Insight", 13)],
      "Sprok grins, all teeth. \"You're all right, you are.\" A few coins change hands. \"If you're ever in Booty "
      "Bay, ask for Sprok. Don't ask anyone else.\"",
      "\"Hm. No deal.\" Sprok tightens his coat and looks away.",
      "\"Still in the snow. Still hate it.\""),
    P("Tristane Shadowstone", "folk",
      ["\"You walk softly for someone so heavily armed. I noticed. I notice things.\"",
       "\"Don't mind me. I'm just watching the depot. Someone has to.\""],
      [("Why watch the depot?", "\"Because things go missing. Small things. Tools, food, a bit of coin. Everyone "
                                "blames the gnomes. I don't think it's the gnomes.\"")],
      [("(Help her work out who's really stealing from the depot.)", "Investigation", 13),
       ("(Slip into the depot unseen to see for yourself.)", "Stealth", 13)],
      "Tristane's eyes narrow, then she smiles thinly. \"...I thought as much.\" She presses a few coins into your "
      "hand. \"Quietly, now.\"",
      "\"Hm. No. Not them either.\" She goes back to watching.",
      "\"Fewer things go missing now. I'm watching.\""),
    # ---------------------------------------------------------------- Gol'Bolar and Misty Pine
    P("Avarus Kharag", "guard",
      ["\"Quarry's this way. Troggs are that way. Choose wisely.\"",
       "\"Stay on the path. The quarry edge is icier than it looks.\""],
      [("Troggs near the quarry?", "\"Every night. They dig up from below and we dig down from above. One day we'll "
                                   "meet in the middle and it'll be very awkward.\"")],
      [("(Help him shore up the quarry fence against the troggs.)", "Athletics", 12),
       ("(Notice the fresh trogg tunnel opening near the edge.)", "Perception", 13)],
      "Avarus nods sharply. \"Good. Good work.\" A small red vial comes out of his kit. \"Watch issue. You'll need it "
      "more than I will.\"",
      "\"Never mind. I'll see to it.\" He turns back to the quarry.",
      "\"Fence holds. Troggs are digging. Business as usual.\""),
    P("Foreman Stonebrow", "miner",
      ["\"Miners' League! We dig, we haul, we complain. What do you want?\"",
       "\"If you're not a miner, mind the cart track. If you are, why aren't you digging?\""],
      [("How's the quarry?", "\"Half-worked. Half my crew are stuck on the far side of the gates, and the other half "
                             "are scared of the troggs. I don't blame them. I'm scared of the troggs.\"")],
      [("(Organise the scattered crew into shifts that actually work.)", "Persuasion", 13),
       ("(Read the quarry face and say where the next seam runs.)", "Nature", 13)],
      "Stonebrow claps you on the shoulder, hard. \"You'd make a foreman.\" A few coins from the League purse. "
      "\"Officially, that's a finder's fee.\"",
      "\"Hm. No. That's not it.\" He waves you off and goes back to shouting at his crew.",
      "\"Quarry's working. Slowly. But it's working.\""),
    P("Frast Dokner", "smith",
      ["\"Apprentice weaponsmith. Apprentice. Not a smith yet. Please don't tell me I'm doing it wrong.\"",
       "\"You've a sword. Is it a good sword? I can never tell. I'm supposed to be able to tell.\""],
      [("Who's your master?", "\"Grawn Thromwyn in Kharanos. He sent me out here to 'learn the quiet'. I think he "
                              "just wanted me out of the way.\"")],
      [("(Show him how to tell a good blade from a bad one.)", "Investigation", 13),
       ("(Encourage him until he believes he'll make a smith.)", "Persuasion", 12)],
      "Frast stands a little taller. \"...You think so?\" He presses a few coins on you. \"For the lesson. Don't tell "
      "Grawn I needed one.\"",
      "\"Oh. Right. I'll... keep practising.\" He looks crestfallen.",
      "\"I can tell a good blade now. Mostly. I check twice.\""),
    P("Kazan Mogosh", "brewer",
      ["\"Victualler! Food and drink for the quarry and the camp. Hungry? Thirsty? Both? Good.\"",
       "\"Sit, sit! Nobody leaves Kazan's table hungry. Or sober, usually.\""],
      [("What's good today?", "\"Mutton stew, dark bread, and an ale that'll make your toes curl. The miners swear by "
                              "it. Also at it.\"")],
      [("(Help him stretch the stew to feed the whole quarry crew.)", "Survival", 12),
       ("(Out-drink a miner at his table.)", "Athletics", 13)],
      "Kazan roars with laughter and slaps the table. \"A proper guest!\" Coins are pressed on you. \"Come back "
      "hungry. Come back thirsty.\"",
      "\"Ha! Not today, friend.\" Kazan chuckles and clears the bowl away.",
      "\"Stew's on. Ale's poured. Sit.\""),
    P("Lookout Captain Lolo Longstriker", "guard",
      ["\"Thorium Brotherhood. Lookout, captain, and, today, the only one here. Speak.\"",
       "\"You've walked a long way from anywhere. So have I. What brings you to Misty Pine?\""],
      [("What's the Brotherhood doing here?", "\"Watching. Learning. The Dark Iron are stirring in the south, and "
                                              "the Brotherhood likes to know what's coming before it arrives.\"")],
      [("(Tell her what you've seen on the road, sharply and usefully.)", "Investigation", 13),
       ("(Name the old Thorium sigil on her cloak pin.)", "History", 12)],
      "Lolo nods slowly, weighing you up. \"Useful.\" A small red vial from her pack. \"Brotherhood stores. We look "
      "after our friends.\"",
      "\"Hm. Nothing new.\" She turns back to the south.",
      "\"Still watching the south. Still learning.\""),
    P("Miner Grothor", "miner",
      ["\"Pick, shovel, cart. Pick, shovel, cart. Want a turn? You'd be doing me a favour.\"",
       "\"Watch your head - this tunnel was dug by a dwarf shorter than me. And I'm short.\""],
      [("Long day?", "\"Every day's long. Dark when I go in, dark when I come out. I've forgotten what the sun looks "
                     "like. Is it still yellow?\"")],
      [("(Take a turn on the pick and break through the stubborn rock.)", "Athletics", 13),
       ("(Hear the creak in the timbers before the roof shifts.)", "Perception", 12)],
      "Grothor laughs, a dusty bark. \"Ha! You've a miner's arm.\" A few gritty coins pressed into your hand. \"A "
      "finder's share.\"",
      "\"Steady on, steady on.\" He takes the pick back. \"Rock's not going anywhere.\"",
      "\"Still pick, shovel, cart. Sun's still yellow, I'm told.\""),
    P("Miner Grumnal", "miner",
      ["\"If Grothor tells you he's the better miner, he's lying.\"",
       "\"Don't stand there, you're in the cart's way. And the cart's got no brakes.\""],
      [("Is Grothor the better miner?", "\"He digs faster. I dig better. There's a difference. Faster's just more "
                                        "holes. Better's the right holes.\"")],
      [("(Tell the real silver ore from the shiny worthless rock in his barrow.)", "Nature", 13),
       ("(Catch the runaway cart before it hits the tunnel wall.)", "Athletics", 13)],
      "Grumnal grins. \"See? Better, not faster.\" A few coins from his pouch. \"For a miner of taste.\"",
      "\"Ah, no. That's just rock.\" He sighs and goes back to sorting.",
      "\"Still digging the right holes. Grothor's still digging all of them.\""),
    P("Prospector Gehn", "miner",
      ["\"Explorers' League! Prospecting for the past - ruins, relics, and the odd bit of silver.\"",
       "\"You've a curious look. Good. Curiosity's the first tool of any explorer.\""],
      [("What have you found?", "\"Old dwarven foundations under the quarry. Older than Ironforge, maybe. The League "
                                "would kill to see them. I'd settle for a decent lamp.\"")],
      [("(Read the worn carvings on the old foundation stones.)", "History", 13),
       ("(Sketch an accurate map of the dig site from memory.)", "Investigation", 12)],
      "Gehn's eyes shine. \"Remarkable. Truly remarkable.\" He presses a few coins on you. \"The League thanks you. "
      "Officially. Eventually.\"",
      "\"Hm. Not quite.\" He goes back to brushing snow off the stones.",
      "\"Still digging into the past. It's deeper than I thought.\""),
    P("Quarrymaster Thesten", "miner",
      ["\"Quarrymaster. Which means I get blamed when the stone's bad and forgotten when it's good.\"",
       "\"You want stone? Ironforge stone? We've got the best on the mountain. Just no way to ship it.\""],
      [("No way to ship it?", "\"Gates shut, roads blocked, carts turned back at the trogg line. I've got a quarry full "
                              "of the finest granite and nobody to sell it to. I'm building a wall with it. A big "
                              "wall.\"")],
      [("(Help him plan a route out for the stone that dodges the troggs.)", "Survival", 13),
       ("(Judge which blocks are good enough for Ironforge masons.)", "Investigation", 12)],
      "Thesten nods, impressed. \"You'd make a quarrymaster.\" A few coins from the quarry purse. \"For your "
      "trouble. And for the wall, which is now smaller.\"",
      "\"Hm. No.\" He goes back to his wall.",
      "\"Wall's getting bigger. Stone's still good.\""),
    P("Senator Mehr Stonehallow", "noble",
      ["\"A senator out in the snow. Yes, I know how it looks. I'm here to see the quarry for myself.\"",
       "\"You have the look of someone who's been doing something useful. That makes a change. Speak.\""],
      [("Why come out here?", "\"Because the reports from the quarry are all lies or all fear, and I wanted to know "
                              "which. It's mostly fear. Reasonable fear, but fear.\"")],
      [("(Give the senator an honest picture of the valleys.)", "Persuasion", 13),
       ("(Name the old law that says the senate owes the quarries protection.)", "History", 13)],
      "Stonehallow looks at you properly for the first time. \"...Thank you. That's more use than a hundred reports.\" "
      "A purse is counted out. \"For the road. Officially.\"",
      "\"Very good. I'll note it.\" She's already looking past you to the quarry.",
      "\"I've written to the senate. They'll ignore it, but I've written.\""),
    # ---------------------------------------------------------------- Helm's Bed Lake
    P("Captain Rugelfuss", "noble",
      ["\"Captain Rugelfuss. Helm's Bed garrison. What there is of it.\"",
       "\"Another adventurer. Good. I'll take any blade I can get.\""],
      [("How's the garrison?", "\"Ten mountaineers, a lake, and more trouble than either. We hold the lake. That's "
                               "the job. Someone has to.\"")],
      [("(Suggest a better rota for his tired mountaineers.)", "Investigation", 13),
       ("(Give him a crisp report on what you've seen on the roads.)", "Persuasion", 12)],
      "Rugelfuss nods once, sharply. \"Useful. Very useful.\" A purse is pressed on you. \"From the garrison fund. "
      "Spend it on arrows.\"",
      "\"Noted.\" He turns back to his maps.",
      "\"Lake's held. Garrison's tired. Same as yesterday.\""),
    P("Mountaineer Barleybrew", "guard",
      ["\"Barleybrew! No relation to the brewers. Well, a cousin. A distant one. They don't send me free ale.\"",
       "\"Halt. Oh, you're not a troll. Sorry. It's the hat.\""],
      [("Your cousins make ale?", "\"Marleth and Rejold. They argue about hops. I just drink it. Free ale would be "
                                  "nice. I'm not bitter. I'm a little bitter. Like their ale.\"")],
      [("(Promise to put in a word with his cousins - and mean it.)", "Persuasion", 12),
       ("(Notice the ice forming on the lake's edge where it shouldn't.)", "Perception", 13)],
      "Barleybrew grins. \"You're all right.\" A small red vial from his kit. \"Watch spares. Better than free ale. "
      "Almost.\"",
      "\"Hm. Never mind.\" He sighs and looks out over the lake.",
      "\"Still no free ale. Still a little bitter.\""),
    P("Mountaineer Cobbleflint", "guard",
      ["\"Stand clear. I'm sharpening my axe and my temper.\"",
       "\"You've a look about you. The look of someone about to ask me something. Go on.\""],
      [("Why so cross?", "\"Because I was promised a warm posting. Ironforge Gates, they said. Then the gates shut, "
                         "and here I am, guarding a lake. A cold lake. With fish in it. Laughing at me.\"")],
      [("(Cheer her up with a story about an even worse posting.)", "Deception", 12),
       ("(Help her chop through the ice for the garrison's water.)", "Athletics", 13)],
      "Cobbleflint snorts, then laughs despite herself. \"Fine. Fine.\" A small red vial is pressed on you. \"Watch "
      "spares. Don't waste it.\"",
      "\"Hm. Not helping.\" She goes back to sharpening, harder.",
      "\"Still guarding the lake. Fish are still laughing.\""),
    P("Mountaineer Gravelgaw", "guard",
      ["\"Halt! Who goes there? Oh. Hello. Sorry. I'm new.\"",
       "\"Is it true trolls can smell fear? Because I'm very afraid, and I'd like to know.\""],
      [("Are you new?", "\"Three days! I signed up the morning the gates shut. Worst timing in Watch history, the "
                        "captain says. He's very nice about it.\"")],
      [("(Teach him the proper way to hold a spear.)", "Athletics", 12),
       ("(Steady his nerves before his first night watch.)", "Persuasion", 13)],
      "Gravelgaw stands straighter. \"...Thank you. I feel braver already.\" A small red vial from his kit. \"Watch "
      "spares. The captain says to share.\"",
      "\"Oh. Right.\" He still looks terrified.",
      "\"I've done a night watch now! Nobody died. Not even me.\""),
    P("Mountaineer Kalmir", "guard",
      ["\"Shh. Listen. Hear that? That's the lake freezing. Beautiful, isn't it?\"",
       "\"Don't mind me. I'm writing a poem about the snow. It's going badly.\""],
      [("A poem?", "\"Mountaineers can have hobbies. Mine's poetry. Everything rhymes with 'snow'. Go, below, slow, "
                   "troll - no, that doesn't rhyme. That's my problem.\"")],
      [("(Help her find a rhyme for 'troll'.)", "Performance", 12),
       ("(Notice the movement on the far shore she's missed while daydreaming.)", "Perception", 13)],
      "Kalmir claps her hands. \"Perfect!\" A small red vial pressed on you. \"Watch spares. And a line in my poem, if "
      "you like.\"",
      "\"Hm. Not quite.\" She chews her pencil and goes back to the page.",
      "\"Poem's finished. It's about you, a bit. And snow. A lot of snow.\""),
    P("Mountaineer Naarh", "guard",
      ["\"Halt. State your name, business, and your favourite fish.\"",
       "\"You look hungry. I've got fish. Lots of fish. I'm sick of fish.\""],
      [("Why so much fish?", "\"The lake's full of them, and nothing else gets up the road. Fish breakfast. Fish lunch. "
                             "Fish dinner. I've started dreaming in scales.\"")],
      [("(Cook his fish a new way that makes him smile.)", "Survival", 12),
       ("(Bargain a trade of something that isn't fish.)", "Persuasion", 13)],
      "Naarh nearly cries with relief. \"Not fish! Something not fish!\" A small red vial pressed into your hand. "
      "\"Watch spares. Bless you.\"",
      "\"...Fish it is, then.\" He sighs heavily.",
      "\"Still fish. Always fish. I've accepted it.\""),
    P("Mountaineer Pebblebitty", "guard",
      ["\"Pebblebitty! Yes, that's my real name. Yes, I've heard every joke. Go on, then.\"",
       "\"You've got that look. The 'I'm going to make a joke about your name' look.\""],
      [("Where does the name come from?", "\"Grandmother. She was tiny and she bit people. Not hard. Just enough. "
                                          "It's a family tradition. The name, I mean. Not the biting.\"")],
      [("(Resist making a joke about the name.)", "Insight", 12),
       ("(Help her shift a boulder off the lakeside path.)", "Athletics", 13)],
      "Pebblebitty beams. \"You didn't make a joke! You're the first!\" A small red vial from her kit. \"Watch "
      "spares. For the restraint.\"",
      "\"...You were going to make a joke. I could tell.\" She turns away, sighing.",
      "\"Still Pebblebitty. Still not biting. Mostly.\""),
    P("Mountaineer Tyraw", "guard",
      ["\"Keep your voice down. The fish are listening. And the trolls. Mostly the fish.\"",
       "\"You're on my patrol route. Walk with me, or walk away. Either's fine.\""],
      [("What's your patrol?", "\"The lake shore, twice a day. Fourteen miles of ice and snow. I've worn out three "
                               "pairs of boots. The captain says I'm the best walker in the Watch. It's not a "
                               "compliment.\"")],
      [("(Keep pace with him on his patrol without falling behind.)", "Athletics", 13),
       ("(Spot the weak ice on his route before he steps on it.)", "Perception", 12)],
      "Tyraw grins. \"You'll do.\" A small red vial from his kit. \"Watch spares. For a fellow walker.\"",
      "\"Ha! Slow coach.\" He strides off without you.",
      "\"Fourteen miles. Fourth pair of boots. Still walking.\""),
    P("Mountaineer Veek", "guard",
      ["\"Halt. Name. Business. And do you know any card games?\"",
       "\"Long watch, short temper, no cards. Help me with one of those.\""],
      [("Why the cards?", "\"Because we've played every game we know a hundred times, and Tyraw cheats at all of them. "
                          "I need a new game. Desperately.\"")],
      [("(Teach him a card game he's never heard of.)", "Sleight of Hand", 12),
       ("(Show him how Tyraw has been cheating.)", "Insight", 13)],
      "Veek slaps his knee. \"I KNEW it!\" A small red vial pressed on you. \"Watch spares. For justice.\"",
      "\"Hm. Same old game.\" He shuffles the battered deck sadly.",
      "\"New game's going well. Tyraw's found a way to cheat already.\""),
    P("Mountaineer Wallbang", "guard",
      ["\"WALLBANG! That's me. Loudest dwarf in the Watch. HELLO.\"",
       "\"YOU ALL RIGHT? GOOD. ME TOO.\""],
      [("Why so loud?", "\"MORTAR TEAM. TEN YEARS. CAN'T HEAR A THING. MY EARS ARE FULL OF BOOM.\"")],
      [("(Teach him the hand signals the Watch use, so he doesn't have to shout.)", "Sleight of Hand", 13),
       ("(Shout back louder than he does, just once.)", "Intimidation", 12)],
      "Wallbang throws back his head and laughs. \"HA! GOOD ONE!\" A small red vial comes out of his kit. \"WATCH "
      "SPARES. DON'T TELL ANYONE.\" Everyone within half a mile now knows.",
      "\"WHAT?\" He cups his ear. You give up.",
      "\"STILL LOUD. STILL HERE. HELLO AGAIN.\""),
    P("Mountaineer Zaren", "guard",
      ["\"Don't mind me. I'm counting the stars. Eleven so far. It's the cloud.\"",
       "\"Halt. Oh. Sorry. I was miles away. On a beach, somewhere warm.\""],
      [("Where were you?", "\"A beach in Stranglethorn. Never been, mind. Saw a painting once. Sand, sea, sun. I "
                           "think about it every night on watch. Keeps me warm.\"")],
      [("(Describe a warm beach so well he can feel the sun.)", "Performance", 12),
       ("(Bring his attention back to the lake, where something's moving.)", "Perception", 13)],
      "Zaren smiles dreamily. \"...I can almost feel it.\" A small red vial pressed into your hand. \"Watch spares. "
      "For the sunshine.\"",
      "\"Hm.\" He's already back on his beach.",
      "\"Still dreaming of beaches. Still standing in snow.\""),
    P("Narm Faulk", "folk",
      ["\"Ugh... don't mind me. Took a tumble on the ice. Still seeing stars.\"",
       "\"Help me up? No - wait. Stay. The ground's steadier than I am.\""],
      [("What happened?", "\"Slipped on the lake path, cracked my head on a rock. The mountaineers patched me up, but "
                          "my head's still ringing like a bell. Did you know the sky has two moons? I didn't.\"")],
      [("(Check his head wound and tell him honestly how bad it is.)", "Medicine", 12),
       ("(Get him back on his feet and steady without another fall.)", "Athletics", 13)],
      "Narm grins up at you, a little lopsided. \"You're a kind sort.\" He presses a few coins into your hand. \"For "
      "the trouble. And for the second moon. I'll miss it.\"",
      "\"Ah, never mind. I'll just lie here a bit longer.\"",
      "\"Head's clearer. Down to one moon now. Bit disappointing.\""),
    P("Pilot Hammerfoot", "folk",
      ["\"Don't ask about the machine. I know it's on its side. It's meant to be. Sort of.\"",
       "\"Pilot Hammerfoot. Grounded. Again. What can I do for you?\""],
      [("What happened to the machine?", "\"Hit a gust off the lake on the test run. Came down on the ice. The ice "
                                         "held. The machine didn't. I'm told I screamed. I don't remember screaming.\"")],
      [("(Help him right the machine without cracking the ice.)", "Athletics", 13),
       ("(Work out what made it tip in the gust.)", "Investigation", 12)],
      "Hammerfoot pumps your hand. \"Brilliant! She'll fly again!\" A few coins pressed on you. \"Second seat on the "
      "next flight is yours. If you want it. You don't have to want it.\"",
      "\"Ah. No. Never mind.\" He looks sadly at the machine.",
      "\"She's upright again. Flying soon. Probably.\""),
    P("Thorvald Deepforge", "folk",
      ["\"Out of the wind, if you can find any. There's none here.\"",
       "\"You've a strong look. Good. I've a heavy boat and a weak back.\""],
      [("A boat?", "\"Built it myself, for fishing the lake when it thaws. If it thaws. It's beautiful. It's also "
                   "upside down in the snow, and I can't turn it over.\"")],
      [("(Help him heave the boat over and onto its trestles.)", "Athletics", 13),
       ("(Tell him where the hull will leak before he finds out the hard way.)", "Investigation", 12)],
      "Thorvald grins. \"You've a builder's eye.\" A few coins from his pouch. \"First fish of the thaw is yours. If "
      "there's a thaw.\"",
      "\"Ach, leave it.\" He pats the hull sadly. \"Spring's a long way off.\"",
      "\"Boat's ready. Lake's not. Waiting on the thaw.\""),
    # ---------------------------------------------------------------- North Gate Pass
    P("Holdout Warrior", "guard",
      ["\"Halt! Gnomeregan holdout. We haven't given up. Not yet. Not ever.\"",
       "\"You walk like a friend. Good. We're short of those up here.\""],
      [("Holdouts?", "\"Those of us who wouldn't leave without a fight. We hold the pass till someone comes back for "
                     "Gnomeregan. If no one does, we'll hold it anyway.\"")],
      [("(Inspire them to keep holding the line.)", "Persuasion", 13),
       ("(Help them repair the crossbow mechanism that's jammed in the cold.)", "Sleight of Hand", 12)],
      "The gnome stands taller, eyes bright. \"For Gnomeregan.\" A small red vial pressed into your hand. \"From our "
      "stores. We look after our own. And our friends.\"",
      "\"Hm. Words won't hold the pass.\" They turn back to the road.",
      "\"Still holding. Always holding.\""),
]


# names spawned many times: several whole conversations each, one per spawn (townsfolk._build_people)
POOLS = {
    "Gnomeregan Evacuee": dict(like="tinker", after="\"Thank you. Truly. We'll manage. We always do.\"", sets=[
        (["\"Excuse me - do you know where the refugee tents are? I was told left at the big rock. All the rocks are "
          "big.\"",
          "\"I'm lost. Again. Everything looks the same out here. White, white, more white.\""],
         ("Where are you from?", "\"Gnomeregan. Third ring, east workshops. Well - I was. Now I'm from a tent in the "
                                 "snow. It's a smaller workshop.\""),
         [("(Point them the right way to the tents.)", "Survival", 12),
          ("(Calm them enough to remember where they came from.)", "Persuasion", 13)],
         "\"Oh! Of course!\" The gnome hugs your leg briefly, then presses a few coins into your hand. \"For your "
         "trouble. You're very kind.\"",
         "\"Oh. Never mind. I'll find it. Eventually.\" They wander off in the wrong direction."),
        (["\"Do you have any spare socks? Gnomeregan was warm. Very warm. I never needed socks.\"",
          "\"Cold. Cold, cold, cold. Did I say cold? I meant cold.\""],
         ("Was Gnomeregan really warm?", "\"Furnaces everywhere! Steam pipes! You could walk barefoot. Now look at "
                                         "me. Three pairs of socks and I still can't feel my toes.\""),
         [("(Show them how to wrap their feet to keep the cold out.)", "Survival", 13),
          ("(Find them a spare pair of socks among your things.)", "Investigation", 12)],
         "\"Socks! Warm socks!\" They hug the socks, then remember themselves and press a few coins on you. \"A fair "
         "trade. Better than fair.\"",
         "\"Oh. Right.\" They shiver and pull their coat tighter."),
        (["\"Don't mind me. I'm just building a stove out of a cooking pot and a bad idea.\"",
          "\"Hold this. Don't let go. It's warm. It's supposed to be warm. It's very warm. Let go now.\""],
         ("A stove?", "\"For the tents! We've no fuel to spare, so I'm making one that burns twice as long on half the "
                      "coal. In theory. In practice it currently burns twice as fast.\""),
         [("(Spot why the stove burns too fast.)", "Investigation", 13),
          ("(Steady the pot while they fix the vent.)", "Athletics", 12)],
         "\"It's working! Twice as long! Half the coal!\" They dance a little jig and press coins on you. "
         "\"Consultant's fee!\"",
         "There's a whoomph and a puff of black smoke. \"...Version two,\" they say, coughing."),
        (["\"Please. Have you seen a little gnome, about this tall, red hat? My brother. We got separated.\"",
          "\"I keep thinking I see him in the crowd. Then it's someone else. It's always someone else.\""],
         ("When did you lose him?", "\"In the evacuation. Everyone running, alarms everywhere. I had his hand, and "
                                    "then I didn't. That was weeks ago. Someone said they saw him in Kharanos.\""),
         [("(Read the refugee lists for any sign of the brother's name.)", "Investigation", 13),
          ("(Give them real hope - not false hope.)", "Insight", 12)],
         "Their eyes fill, but they're smiling. \"...Thank you. I'll keep looking.\" They press a few coins into your "
         "hand. \"For giving me somewhere to look.\"",
         "\"Oh. Right. Thank you anyway.\" They go back to searching the crowd."),
    ]),
    "Slave Worker": dict(like="folk", after="\"...Go. Before they see you talking to me.\"", sets=[
        (["\"Don't stop. Don't look at me. Keep walking, if you know what's good for you.\"",
          "\"...You're not one of them. What do you want? Quick. They count us.\""],
         ("Who counts you?", "\"The overseers. Every hour. One missing, and we all go without. I won't be the one "
                             "missing.\""),
         [("(Slip them a scrap of food without the overseers noticing.)", "Sleight of Hand", 13),
          ("(Talk quietly enough that nobody hears.)", "Stealth", 12)],
         "A flicker of something - hope, maybe. A few battered coins pressed into your palm, from somewhere hidden. "
         "\"...For your trouble. Now go.\"",
         "\"Leave it. You'll get us both killed.\" They turn back to the rock."),
        (["\"...Water. Do you have water? Please.\"",
          "\"Ten more loads before dark. Ten. My arms don't work any more.\""],
         ("How long have you worked here?", "\"I don't know. Long enough to forget. Long enough to stop counting. The "
                                            "rock doesn't care how long.\""),
         [("(Share your water without being seen.)", "Stealth", 12),
          ("(Help them carry a load so they make their count.)", "Athletics", 13)],
         "They drink like they haven't in days. \"...Thank you.\" A few coins, hidden in a hand, passed to you. "
         "\"I'd saved them. For nothing. Have them.\"",
         "\"No. Too risky. Go.\" They pick up the next load, shaking."),
        (["\"You carry yourself like someone free. I remember that.\"",
          "\"They tell us the work's for our own good. I've stopped believing them.\""],
         ("What do you remember?", "\"A forge of my own. A wife. The smell of bread. Before the masters came. Before "
                                   "the chains. I try to remember every day, so I don't forget.\""),
         [("(Listen, and help them hold onto the memory.)", "Insight", 13),
          ("(Tell them something true and hopeful about the world outside.)", "Persuasion", 12)],
         "Their eyes close for a moment. \"...Thank you.\" A few coins, worn smooth, pressed into your hand. \"For "
         "remembering with me.\"",
         "\"Words. Only words.\" They turn away, back to the rock."),
        (["\"Keep your head down. The overseer's in a mood. He's always in a mood.\"",
          "\"Shh. Don't speak loudly here. Sound carries in the quarry.\""],
         ("Is the overseer cruel?", "\"Cruel's not the word. Tired. Angry. Afraid of his own masters. That makes him "
                                    "worse, not better.\""),
         [("(Read the overseer's moods and warn them when he's coming.)", "Perception", 12),
          ("(Distract the overseer so they can rest a moment.)", "Deception", 13)],
         "They let out a long, shaky breath. \"...You're mad. Thank you.\" A few hidden coins slipped to you. \"Don't "
         "do that again. Do it again.\"",
         "\"He's looking. Go. Go.\" They bend back over their work."),
        (["\"You're new. You'll learn. Don't look the masters in the eye. Don't stop working. Don't hope.\"",
          "\"Another face. Are you a prisoner too? No. You're not. Lucky.\""],
         ("Why not hope?", "\"Because hope makes it hurt more when nothing changes. I gave it up. It was heavy.\""),
         [("(Give them back a little hope anyway.)", "Persuasion", 13),
          ("(Show them a trick for making the work less punishing on the back.)", "Athletics", 12)],
         "Something shifts in their face - not hope, quite, but close. \"...Maybe.\" A few coins pressed into your "
         "hand. \"For trying.\"",
         "\"No. No hope. It's easier.\" They turn back to the rock."),
        (["\"...Psst. Over here. Are you going to the outside? Will you carry a message?\"",
          "\"I knew you'd come. Someone had to, eventually. Didn't they?\""],
         ("A message for who?", "\"My daughter. Kharanos, if she's still there. Tell her I'm alive. Tell her I'm "
                                "coming home. Even if it's not true.\""),
         [("(Memorise the message word for word.)", "Investigation", 12),
          ("(Promise, convincingly, that you'll find her.)", "Persuasion", 13)],
         "Tears cut tracks through the grime on their face. \"...Thank you.\" Every coin they have, pressed into your "
         "hand. \"Please. For her.\"",
         "\"No. Never mind. You'd forget. Everyone forgets.\" They turn away."),
    ]),
}
