"""Coldridge Valley's beasts and troggs: narrated scenes rather than conversations (the narrator, speaker 0, describes;
you choose). Each one hides a way through for players who read the scene properly, a clumsy option or two that gets
you bitten, Stealth for an ambush (the enemies are Surprised), and checks whose failure starts the fight.

  1 Hungry Wolves     two starving pups at an empty snare. Clue: sudden noise makes them flinch; a frozen rabbit
                      lies nearby (look for what was in the snare).
  2 Rockjaw Ambush    two troggs looting a supply crate. Clue: the big one hoards anything that glints.
  3 Boar Wallow       three crag boars, one snared. Clue: they've stripped the wallow bare; frost-turnips grow nearby.
  4 Timber Wolf Pack  an alpha guarding its kill with a trogg spear in its shoulder. Clue: it is guarding, not hunting.
  5 Rockjaw Dig Site  a trogg pinned under a collapsed beam. Clue: a broken pick handle would make a lever.
"""
from dialogue_defs import AMBUSH, END, EXCLAIM, FIGHT, ONCE, PEACE, ROAR, need

N = {"speaker": 0}


def narr(**kw):
    d = dict(N)
    d.update(kw)
    return d


SETTINGS = {
    1: {"patience": 3, "snap": 190, "meter": "Restraint"},
}
START = {
    1: (101, "The pups ignore you, busy with what's left of their meal."),
    2: (201, "The plundered supply crate lies abandoned in the snow."),
    3: (301, "The boars wallow contentedly and ignore you."),
    4: (401, "Only tracks in the snow are left of the wolves."),
    5: (501, "The collapsed dig site is quiet now."),
}

DIALOGUE = {
    # ------------------------------------------------------------------ 1 Hungry Wolves
    101: ("Two wolf pups crouch over a sprung snare, all ribs and teeth. Whatever was caught in it is long gone. They see "
          "you, and the growling starts - thin and high, more frightened than fierce. Every time the wind rattles the "
          "frozen branches, their ears flatten.", [
        ("Crouch low, avoid their eyes, and back away slowly.", "Animal Handling", 15, 102, 103, "",
         {"adv": "starving"}),
        ("Judge how far gone with hunger they are.", "Nature", 12, 111, 112, "", ONCE),
        ("Look for whatever was caught in the snare.", "", 0, 105, 105, "", ONCE),
        ("Kick the frozen rabbit over to them.", "", 0, 106, 106, "", need("rabbit")),
        ("(Blow the mountaineer's whistle you found.)", "", 0, 113, 113, "", need("found:whistle", once=True)),
        ("Snap a crackle of flame between your fingers.", "Intimidation", 14, 107, 103, "Wizard"),
        ("Here, pup. Who's a good pup?", "", 0, 108, 108, "", ONCE),
        ("Draw on the pups.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them be.", "", 0, END, END, ""),
    ], N),
    102: ("You sink down, eyes on the snow, and ease backwards one step at a time. The growling falters. The pups exchange "
          "a look, decide you're not worth it, and go back to licking the empty snare.", [
        ("Poor things.", "", 0, PEACE, PEACE, ""),
    ], N),
    103: ("The pups read it as a challenge. The bigger one lunges, and the other follows it in.", [
        ("Here they come!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    104: ("The crack of your palms echoes off the valley walls. Both pups jump as if stung - and bolt, yelping, into the "
          "trees.", [
        ("That worked.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    105: ("A few tufts of white fur cling to the wire: a rabbit, once. And there - half-buried in a drift a few paces away, "
          "where it must have been knocked loose - a second rabbit, frozen stiff. The trapper missed it. The pups haven't "
          "smelled it yet.", [
        ("Interesting.", "", 0, 109, 109, ""),
    ], narr(sets="rabbit", patience=-1)),
    109: ("The pups are still growling, a little closer now. They're hungry, and you're standing between them and nothing.",
          [o for o in []]),   # filled below with the scene's options
    106: ("The frozen rabbit skids across the snow and fetches up against the snare. The pups fall on it in a snarling "
          "heap. You walk on; neither of them looks up.", [
        ("Enjoy.", "", 0, PEACE, PEACE, ""),
    ], N),
    107: ("A tongue of flame leaps from your fingertips with a crack. The pups scramble backwards, tumble over each other, "
          "and flee whimpering into the trees.", [
        ("Sorry, little ones.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    108: ("You hold out a hand. The bigger pup snaps at it - teeth clicking a finger's width from your knuckles - and "
          "both of them edge closer, hackles up.", [
        ("Right. Not a good pup.", "", 0, 109, 109, ""),
    ], narr(patience=-2, emote=ROAR)),
    113: ("The whistle shrieks down the valley like a kettle the size of a house. Both pups leave the ground. They are "
          "over the ridge before the echo comes back, and somewhere far off a mountaineer shouts something rude about "
          "whoever has found Dorrin's whistle.", [
        ("...Sorry, pups.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    111: ("Ribs like a washboard, legs trembling, coats patchy from the cold. They'd eat anything you threw them - and "
          "they're far too weak to chase anyone for long. Back off calmly and they'll let you go.", [
        ("Poor things.", "", 0, 109, 109, ""),
    ], narr(sets="starving")),
    112: ("They look like wolves. Hungry ones. You stare a moment too long, and the bigger pup's growl climbs a note.", [
        ("Easy...", "", 0, 109, 109, ""),
    ], narr(patience=-1)),
    190: ("Hunger wins. The pups stop growling - and lunge.", [
        ("Here they come!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 2 Rockjaw Ambush
    201: ("Two Rockjaw troggs are tearing apart a mountaineer supply crate, hooting and shoving. The big one clutches "
          "something that glints; the smaller one keeps trying to snatch it. Neither has noticed you yet.", [
        ("Creep closer for an ambush.", "Stealth", 14, 202, 203, ""),
        ("Watch them for a moment.", "", 0, 204, 204, "", ONCE),
        ("Flick a polished brass button from your {{robe|coat}} far out into the snow.", "Sleight of Hand", 14, 205, 209, "",
         need("shiny")),
        ("Hold up the brass compass so it catches the sun - then hurl it far out into the snow.", "", 0, 210, 210, "",
         need("found:compass")),
        ("From the far rocks, hoot like a rival trogg and draw them off.", "Performance", 15, 206, 207, ""),
        ("Step out of cover and roar.", "Intimidation", 16, 211, 212, "", ONCE),
        ("Excuse me - that crate belongs to the mountaineers.", "", 0, 208, 208, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ], N),
    202: ("You slip from rock to rock until you're close enough to hear them breathing. They're still squabbling over the "
          "crate.", [
        ("Strike first!", "", 0, AMBUSH, AMBUSH, ""),
        ("Think better of it and slip away.", "", 0, END, END, ""),
    ], N),
    203: ("A frozen branch snaps under your boot. Both troggs spin around, howling.", [
        ("So much for surprise.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    204: ("The glinting thing is a brass compass. The big trogg holds it up to the light, mesmerised, and shoves the smaller "
          "one face-first into the snow when it reaches. Everything shiny from the crate - buckles, a tin cup, a spoon - has "
          "ended up in a heap at the big one's feet.", [
        ("Creep closer for an ambush.", "Stealth", 14, 202, 203, ""),
        ("Flick a polished brass button from your {{robe|coat}} far out into the snow.", "Sleight of Hand", 14, 205, 209, ""),
        ("Hold up the brass compass so it catches the sun - then hurl it far out into the snow.", "", 0, 210, 210, "",
         need("found:compass")),
        ("From the far rocks, hoot like a rival trogg and draw them off.", "Performance", 15, 206, 207, ""),
        ("Step out of cover and roar.", "Intimidation", 16, 211, 212, "", ONCE),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Back away.", "", 0, END, END, ""),
    ], narr(sets="shiny")),
    209: ("Your thumb slips. The button skitters a few feet and stops - right between the big trogg's toes. It picks the "
          "button up, turns it over, and follows the line of its path back across the snow. To you.", [
        ("...Finders keepers?", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    205: ("The button spins away, flashing in the sun, and drops into a drift. Both troggs freeze. Then they're off - "
          "shoving and biting each other through the snow after it, the crate forgotten.", [
        ("Shiny.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    210: ("The compass flashes once in the sun, and both troggs go rigid. Then it's sailing over their heads into a drift "
          "- and they're gone after it, biting and shoving, the crate already forgotten. Somewhere out in the snow, the "
          "big one hoots in triumph.", [
        ("Finders keepers.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    211: ("You burst from cover with a bellow that echoes off the cliffs. The troggs drop everything and run, the small "
          "one still clutching a spoon.", [
        ("And stay out!", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    212: ("You roar. The big trogg looks at you, thumps its chest, and roars back - louder, and with considerably more "
          "teeth.", [
        ("...Fair.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    206: ("You cup your hands and let rip a wet, warbling trogg hoot from the rocks downhill. Both troggs freeze, bristle, "
          "and go crashing off to see who's moving in on their patch - the small one still clutching a spoon.", [
        ("And stay out!", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    207: ("Your hoot comes out as a strangled honk. The big trogg looks straight at your rock, thumps its chest, and "
          "comes to see what kind of animal makes a noise like that.", [
        ("...Fair.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    208: ("Both troggs look at you. Then at each other. Then they charge.", [
        ("I was being polite!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 3 Boar Wallow
    301: ("Three crag boars root and grunt in a steaming patch of mud. The largest has a loop of snare wire biting into its "
          "foreleg; every step makes it squeal, and the other two press close around it, bristling at anything that "
          "moves.", [
        ("Approach slowly and cut the wire.", "Animal Handling", 16, 302, 303, ""),
        ("Look around the wallow for anything they could eat.", "Survival", 11, 304, 310, "", ONCE),
        ("Pull up some frost-turnips and roll them in from upwind, so the boars smell them first.", "Survival", 14, 305, 308, "", need("turnips")),
        ("Frost the snare wire until it's brittle, then snap it from a safe distance.", "", 0, 309, 309, "spell:Ray of Frost"),
        ("Make yourself big, wave your arms and drive them off.", "Intimidation", 16, 311, 306, "", ONCE),
        ("Shoo! Go on, git!", "", 0, 306, 306, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Walk around them.", "", 0, END, END, ""),
    ], N),
    302: ("You talk low and nonsensical, the way farmers do, and inch closer. The big boar trembles but holds still. The "
          "wire parts with a twang. It shakes its leg, snorts at you, and goes back to wallowing.", [
        ("You're welcome.", "", 0, PEACE, PEACE, ""),
    ], N),
    303: ("The big boar squeals as you reach for the wire, and the other two take it as a call to arms.", [
        ("Here they come!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    304: ("The mud is churned and bare - the boars have eaten every root for twenty paces around. They're hungry and they "
          "can't roam with the big one lamed. Beyond the trees, a stand of frost-turnips pokes through the snow, untouched.",
          [
        ("Approach slowly and cut the wire.", "Animal Handling", 16, 302, 303, ""),
        ("Pull up some frost-turnips and roll them in from upwind, so the boars smell them first.", "Survival", 14, 305, 308, ""),
        ("Frost the snare wire until it's brittle, then snap it from a safe distance.", "", 0, 309, 309, "spell:Ray of Frost"),
        ("Walk around them.", "", 0, END, END, ""),
    ], narr(sets="turnips")),
    310: ("Churned mud, trampled snow, bare roots. If there's anything out here a boar would eat, you can't see it - "
          "and the big one has noticed you poking about.", [
        ("Approach slowly and cut the wire.", "Animal Handling", 16, 302, 303, ""),
        ("Walk around them.", "", 0, END, END, ""),
    ], N),
    308: ("You lob the first turnip a little too hard. It bounces off the lame boar's snout. As far as the boars are "
          "concerned, that was an opening shot.", [
        ("It was a gift!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    309: ("A thin beam of cold licks along the snare. The wire frosts white, creaks - and snaps at a flick of your fingers. "
          "The big boar shakes its leg free, snorts in surprise, and trots off with the other two close behind.", [
        ("Off you go.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    305: ("The turnips thump into the mud. Three snouts go down at once. While they crunch, the big boar is too busy to care "
          "who's standing beside it.", [
        ("Cut the wire while it eats.", "Medicine", 11, 307, 303, ""),
        ("Leave them to their feast.", "", 0, PEACE, PEACE, ""),
    ], N),
    311: ("You throw your arms wide and stamp and holler. The two healthy boars wheel and trot off a little way - and the "
          "lame one, squealing, limps after them, out of the wallow and out of your path.", [
        ("Go on, then.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    306: ("The largest boar lowers its head. The other two follow its lead.", [
        ("Oh no.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    307: ("The wire comes away in your hand. The big boar doesn't even look up from its turnip.", [
        ("Easy.", "", 0, PEACE, PEACE, ""),
    ], N),

    # ------------------------------------------------------------------ 4 Timber Wolf Pack
    401: ("A grey timber wolf stands over a fresh goat kill, two half-grown pups at its flanks. Its hackles rise as you "
          "come into view. It favours its left side - and a broken trogg spear is lodged deep in its shoulder.", [
        ("Lower your eyes and back away from the kill.", "Animal Handling", 17, 402, 403, ""),
        ("Study the wound from where you stand.", "Perception", 13, 404, 411, "", ONCE),
        ("Recall what you know of wolves guarding a kill.", "Nature", 13, 405, 406, "", ONCE),
        ("Approach slowly, hands open, and work the spear free.", "Medicine", 15, 407, 408, "",
         need("wound", adv="calm")),
        ("Send a harmless shower of sparks between you and the kill.", "Intimidation", 16, 409, 403, "Wizard"),
        ("Reach for the goat. You could use the meat.", "", 0, 410, 410, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ], N),
    402: ("You lower your gaze and step back, then again. The alpha's growl fades to a rumble. It doesn't follow - it "
          "drops its head and goes back to the kill, one eye always on you.", [
        ("Easy, now.", "", 0, PEACE, PEACE, ""),
    ], N),
    403: ("The alpha takes it as a challenge. It lunges - and the pups come with it.", [
        ("Here they come!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    404: ("The spear is barbed - Rockjaw work. Every time the alpha shifts its weight, the shaft grinds in the wound. It's in "
          "agony. But it hasn't charged you. It's standing over its pups, not stalking you: guarding, not hunting.", [
        ("Lower your eyes and back away from the kill.", "Animal Handling", 17, 402, 403, ""),
        ("Recall what you know of wolves guarding a kill.", "Nature", 13, 405, 406, "", ONCE),
        ("Approach slowly, hands open, and work the spear free.", "Medicine", 15, 407, 408, "", {"adv": "calm"}),
        ("Leave them to it.", "", 0, END, END, ""),
    ], narr(sets="wound")),
    405: ("The pups take every cue from the alpha, and the alpha is in too much pain to want a fight. As long as you keep "
          "your hands open and away from the kill, it won't start one.", [
        ("Lower your eyes and back away from the kill.", "Animal Handling", 17, 402, 403, ""),
        ("Study the wound from where you stand.", "Perception", 13, 404, 411, "", ONCE),
        ("Approach slowly, hands open, and work the spear free.", "Medicine", 15, 407, 408, "",
         need("wound", adv="calm")),
        ("Leave them to it.", "", 0, END, END, ""),
    ], narr(sets="calm")),
    406: ("You can't remember a thing about wolves - and while you rack your brains, you've been staring the alpha "
          "in the eye. To a wolf, that's a challenge.", [
        ("Oops.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    407: ("The alpha's lips peel back from its teeth as you kneel - and then it lets you. You brace a hand against its "
          "shoulder and pull. The spear comes free. The wolf licks the wound, looks at you for a long moment, and leads its "
          "pups away into the trees.", [
        ("Go on, then.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    408: ("The barbs catch. The alpha howls - and its pups come for you.", [
        ("I was trying to help!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    409: ("Sparks shower and crackle across the snow. The pups bolt; the alpha drags the goat a few paces, thinks better of "
          "it, and limps after them.", [
        ("Sorry.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    411: ("From here it's all matted fur and blood - you can't make out what's wrong with it, only that it isn't moving "
          "away. The alpha's stare doesn't leave you.", [
        ("Lower your eyes and back away from the kill.", "Animal Handling", 17, 402, 403, ""),
        ("Recall what you know of wolves guarding a kill.", "Nature", 13, 405, 406, "", ONCE),
        ("Leave them to it.", "", 0, END, END, ""),
    ], N),
    410: ("You take one step toward the goat. That is one step too many.", [
        ("Ah.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),

    # ------------------------------------------------------------------ 5 Rockjaw Dig Site
    501: ("The troggs have been tunnelling into the hillside after something that glitters in the rock. A timber prop has "
          "given way: one trogg is pinned under the fallen beam, howling, while the big one heaves at it uselessly and the "
          "third gnaws its own knuckles.", [
        ("Scramble up the rock face and drop your weight onto the far end of the beam.", "Acrobatics", 16, 502, 503, ""),
        ("Look at how the beam fell.", "", 0, 504, 504, "", ONCE),
        ("Jam the broken pick handle under the beam and lever it up.", "Athletics", 12, 505, 503, "", need("lever")),
        ("Grease the beam where it rests on the stone and let it slide off the trogg.", "", 0, 509, 509, "spell:Grease"),
        ("While they're distracted, sneak into striking range.", "Stealth", 15, 506, 507, ""),
        ("Point and laugh.", "", 0, 508, 508, ""),
        ("Attack.", "", 0, FIGHT, FIGHT, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ], N),
    502: ("You scramble up the rock, pick your spot, and drop onto the far end of the beam. It see-saws up, the big "
          "trogg heaves underneath, and the beam shifts - "
          "and the pinned one scrambles free. Three pairs of beady eyes regard you in baffled silence. Then the big one "
          "grunts, drops a fist-sized lump of glittering rock at your feet, and the three of them lope off into the dark.", [
        ("...You're welcome?", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0")),
    503: ("The beam slips back down. The pinned trogg shrieks, and the big one decides, very clearly, that this is your "
          "fault.", [
        ("That's not fair!", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    504: ("The beam rests across a single rounded stone, like a seesaw with a trogg on one end. A long enough pole wedged "
          "under the other end would lift it easily - and there's a broken pick handle lying in the dirt right beside it.", [
        ("Scramble up the rock face and drop your weight onto the far end of the beam.", "Acrobatics", 16, 502, 503, ""),
        ("Jam the broken pick handle under the beam and lever it up.", "Athletics", 12, 505, 503, ""),
        ("Grease the beam where it rests on the stone and let it slide off the trogg.", "", 0, 509, 509, "spell:Grease"),
        ("While they're distracted, sneak into striking range.", "Stealth", 15, 506, 507, ""),
        ("Leave them to it.", "", 0, END, END, ""),
    ], narr(sets="lever")),
    509: ("A slick of grease blooms across the stone under the beam. It slides off with a wet scrape, and the pinned trogg "
          "squirts free like a pip from a grape. Three troggs stare at you, then at the gleaming mess, and back away into "
          "the tunnels, hooting in alarm.", [
        ("Magic.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0", emote=EXCLAIM)),
    505: ("You jam the handle under the beam and lean on it. The beam rises as if it weighed nothing. The pinned trogg "
          "wriggles free, and all three stare at you, then at the handle, then at you again, as though you'd performed "
          "a miracle. They back away into the tunnels, hooting softly.", [
        ("Physics.", "", 0, PEACE, PEACE, ""),
    ], narr(leaves="0", emote=EXCLAIM)),
    506: ("You slip along the rock face until you're right behind the big one. None of them has looked round.", [
        ("Strike now!", "", 0, AMBUSH, AMBUSH, ""),
        ("Think better of it and back off.", "", 0, END, END, ""),
    ], N),
    507: ("Loose scree rattles under your boots. Three trogg heads swivel toward you at once.", [
        ("Uh oh.", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
    508: ("The big trogg stops heaving. It turns, very slowly, and looks at you. The third one stops gnawing its knuckles.",
          [
        ("Too far?", "", 0, FIGHT, FIGHT, ""),
    ], narr(emote=ROAR)),
}

# the wolf pups' "still waiting" line offers the opening choices again
DIALOGUE[109] = (DIALOGUE[109][0], [o for o in DIALOGUE[101][1]], N)
