"""SPOILERS. The tells for Coldridge Valley's and Dun Morogh's scenes (dialogue_defs.retell; the engine: DndDialogue.cpp
ReadTheScene): what a passive look shows as each talk opens - 10 + the better of Perception and Insight against each
tier's DC - pinned above the panel for the whole talk, and the speaker's Demeanour in Inspect.

Reading them is the game: the detail points at the approach that works (advantage, and a peace through it earns
Inspiration), away from the one that clashes (patience lost at once, disadvantage, and a failure goes straight to the
worst), and gives away the trap - a free option that sounds as good as the right one. A low tier is true but partial, and
can point at the obvious answer; the high tiers see all of it. The free looks that used to hand out a scene's answer are
checks now: a sharp eye sees it anyway, everyone else earns it.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # ================================================================ Coldridge Valley
    # the hungry pups: meat, not a meal of words. A mid read sees hunger and reaches for rations - wrong food
    retell(dialogue, settings, 1, [
        (0, "Two pups, all teeth, growling at you as if they'd tear you apart."),
        (12, "Ribs like a washboard, and their eyes go to the empty snare more than to you. They're not guarding anything. "
             "They're starving - they'd take anything you threw them.", "starving"),
        (15, "Starving - but not for just anything: they're sniffing after the smell of the rabbit that was in that snare. "
             "And there it is, half-buried in the drift where the wire flung it, frozen stiff. Meat. They haven't smelled "
             "it under the snow.", "starving,rabbit"),
    ], fits=[("Crouch low, avoid their eyes", "starving"), ("Kick the frozen rabbit over to them.", None)],
        traps=[("Toss them some of the hard biscuit from your pack.",
                "The bigger pup snaps the biscuit out of the air - and spits it into the snow. Not meat. Not what it can "
                "smell. Both pups come on a step, hackles up, and the growl isn't frightened any more.", "back")],
        checks=[("Look for whatever was caught in the snare.", "Perception", 12,
                 "Wire, fur and trampled snow. If there's anything here, you can't see it - and the bigger pup creeps a "
                 "step closer while you look.")])

    # the troggs and the compass: they chase what flashes. They answer a challenge in kind
    retell(dialogue, settings, 2, [
        (0, "The big one's knuckles are white around whatever it's holding."),
        (12, "It's a brass compass. The big trogg can't stop looking at it, and the small one can't stop reaching for it.",
         "shiny"),
        (15, "A brass compass - and every time it catches the sun, both troggs freeze to stare. Something that FLASHED would "
             "pull them off like dogs after a stick; something dull they'd never look at. And a shout, they'd answer.",
         "shiny,glint"),
    ], fits=[("Flick a polished brass button", "glint"), ("Hold up the brass compass", None)],
        clashes=["Step out of cover and roar."],
        traps=[("Toss a handful of copper coins out into the snow to draw them off.",
                "The coins plop into the drift without a gleam. Neither trogg so much as turns its head - but the small "
                "one heard them land, and it is looking right at your rock.", FIGHT)],
        checks=[("Watch them for a moment.", "Perception", 11,
                 "They shove and hoot and squabble. Over what, you can't tell from here.")])

    # the boars and the snared leg: a herd guards its lame
    retell(dialogue, settings, 3, [
        (0, "The big boar squeals at every step it takes."),
        (12, "Snare wire bites into the big one's foreleg, and the other two keep themselves between it and you. They're "
             "guarding it - a jerk on that wire would set them off.", "wire"),
        (15, "Guarding the lame one, and hungry: the mud is rooted bare for twenty paces and they can't roam with it hurt. "
             "Slow hands at the wire might be borne; anything sudden - arms waving, a yank - and the herd comes for you.",
         "wire,turnips"),
    ], fits=[("Approach slowly and cut the wire.", "wire"), ("Pull up some frost-turnips", "turnips")],
        clashes=["Make yourself big, wave your arms"],
        traps=[("Grab the snare wire and yank it free in one go.",
                "You get a hand on the wire and pull. It bites deeper; the big boar shrieks - and the other two hit you "
                "like a falling cart.", FIGHT)])

    # the wolf with the spear in it: pain, not aggression - and a kill it won't give up
    retell(dialogue, settings, 4, [
        (0, "It favours its left side, and it hasn't charged."),
        (12, "A broken trogg spear is lodged in its shoulder, barbed, grinding with every shift of its weight. It's in "
             "agony - and still standing its ground instead of charging.", "wound"),
        (15, "In agony, and too hurt to want a fight: it's guarding the kill and its pups, nothing more. Keep your hands "
             "open and away from the goat, and it won't come for you. Sparks in its face would be a challenge it can't "
             "refuse.", "wound,calm"),
    ], fits=[("Approach slowly, hands open", "calm"), ("Lower your eyes and back away", "calm")],
        clashes=["Send a harmless shower of sparks"])

    # the pinned trogg: a seesaw, and which end to push
    retell(dialogue, settings, 5, [
        (0, "The pinned trogg's howls are more fright than pain - the big one is heaving at the wrong end."),
        (12, "The beam rests across a single rounded stone, like a seesaw with a trogg on one end. Pushing down on THAT end "
             "only presses it harder.", "lever"),
        (15, "A seesaw with a trogg on one end - and a broken pick handle lies in the scree by your boot, just long enough "
             "to lever the far end up.", "lever"),
    ], fits=[("Jam the broken pick handle", "lever"), ("Grease the beam", None)],
        traps=[("Put your shoulder to the beam beside the big one and heave with him.",
                "You heave on the pinned end alongside him. The beam grinds down harder; the trogg underneath shrieks - "
                "and the big one decides, very clearly, that you're killing his friend.", FIGHT)],
        checks=[("Look at how the beam fell.", "Investigation", 11,
                 "Rock, timber and trogg. You can't see how it all hangs together - and the big one has noticed you "
                 "staring.")])

    # the novice's circle: he's frightened of getting it wrong - help him, or let him fear it. Never shame him
    retell(dialogue, settings, 6, [
        (0, "The novice keeps glancing down at his circle between words."),
        (12, "One line of the frost-chalk is smeared where a whelp's heel dragged through it. The novice hasn't seen it - "
             "and he's frightened of getting this wrong in front of his whelps.", "circle"),
        (15, "The smeared line - and the whelps aren't watching you at all. They're watching the trail east, spears "
             "drooping, bored out of their skulls. Shame the novice in front of them and he'll have to prove himself.",
         "circle,bored"),
    ], fits=[("Your circle is broken.", "circle"), ("Lay a line of fresh frost", None),
             ("There's an unguarded mountaineer crate", "bored")],
        traps=[("Point out the smeared line to the whelps, and laugh at the novice.",
                "The whelps snigger. The novice's face goes from grey to purple. \"You LAUGH at Grik'nir's ritual?\" "
                "Frost crackles round his fetishes; he has something to prove now, and you're it.", "back")],
        checks=[("What's the ritual for?", "Insight", 12,
                 "\"For Grik'nir,\" he says, and nothing more, his hands busy with the fetishes. You've learned nothing "
                 "but that he wants you gone.")])

    # Grumbold's claim: a middling look sees gold and a happy dwarf. A sharp one sees pyrite and unpaid diggers
    retell(dialogue, settings, 7, [
        (0, "Grumbold's pick hand is shaking - from tiredness, or nerves."),
        (12, "The seam glitters gold in the lamplight - a lot of it. If it's real, he's rich, and every claim-jumper in the "
             "valley knows it."),
        (15, "The 'gold' sits in neat little cubes, too square to be natural, and the air stinks of rotten eggs. And his "
             "two diggers keep glancing at their belts, where a paid man keeps his purse. Theirs are flat.",
         "pyrite,unpaid"),
    ], fits=[("Those cubes crumble black", "pyrite"), ("Touch a flame to one of the cubes.", None),
             ("(To the diggers) No gold, no pay.", "unpaid")],
        traps=[("Congratulate him on the strike - that's a fortune in gold.",
                "Grumbold beams - then his eyes narrow to slits. \"Aye. A fortune. An' now ye know right where it is, "
                "don't ye, sneak?\" The diggers' hands drift to their blunderbusses.", "back")])

    # the stolen schematics: a frightened apprentice, and a gentle word
    retell(dialogue, settings, 8, [
        (0, "Nim, the apprentice, hasn't let go of his leather satchel since you arrived."),
        (12, "When Nim turns from the firepit, the seams of his satchel glow a faint, cold blue.", "glow"),
        (15, "The satchel's seams glow cold blue - and there's ink on Nim's fingers that glitters with frost. He's "
             "terrified: a hard word and he'll come apart; a gentle one and he might talk.", "glow,scratching"),
    ], fits=[("Nim. What were you writing by lamplight all night?", "scratching"),
             ("You said your frost-ink glows blue in the cold.", None)],
        clashes=["Out with it, Nim. What's in the satchel?"],
        traps=[("It was you, Fizzik. You mislaid them, and now you want someone to blame.",
                "Fizzik's ears go scarlet from the tips inward. \"MISLAID?\" He hurls a spanner at the cart, which rings "
                "like a bell. \"I have never mislaid a schematic in my LIFE!\"", "back")],
        checks=[("Take a closer look at the camp.", "Investigation", 12,
                 "Gears, coils, a cold firepit, a bored dwarf. Nothing jumps out at you - and Fizzik is tapping his "
                 "foot.")])

    # Grik'nir's whelps: they fear him. Offer them a way out, not another master's threats
    retell(dialogue, settings, 9, [
        (0, "The whelps behind him flinch whenever he speaks."),
        (13, "One whelp has fresh frost-burns down his arm - claw marks, a master's. The other won't look at Grik'nir at "
             "all. They don't follow him; they fear him. Threats are all they ever hear. Nor would they ever dare lift a "
             "spear against him.", "fear"),
    ], fits=[("(To the whelps) He burns you for sport.", "fear"), ("(To the whelps) Hold up the little carved wolf", None)],
        clashes=["(To the whelps) Run. Or freeze with him."],
        traps=[("(To the whelps) Help me kill him, and the camp is yours.",
                "The whelps' eyes go to Grik'nir - and they flinch, and raise their spears at you. They would never dare. "
                "Grik'nir laughs, a sound like ice breaking.", FIGHT)])

    # ================================================================ Dun Morogh
    retell(dialogue, settings, 10, [
        (0, "The boss sits as far from the fire as he can and still feel it."),
        (12, "When a log in the fire spits, the boss flinches back so hard he nearly drops his helmet of treasures. He's "
             "afraid of flame.", "firefear"),
    ], fits=[("Snatch a burning board", "firefear"), ("Let a flame roar up in your palm", None)],
        checks=[("Hold still in the rocks and watch them.", "Perception", 11,
                 "They gnaw and grunt. All you learn is how bad trogg cooking smells.")])

    # the seers and the bad weed: they trust their visions, and smell a lie about the loa at once
    retell(dialogue, settings, 11, [
        (0, "The youngest seer is shaking."),
        (12, "Their lips and fingers are stained blue: shimmerweed, chewed raw. The youngest is whispering to his own hands.",
         "weed"),
        (15, "Shimmerweed - and darker than it should be, almost black. Somebody has been sending them a bad batch. They "
             "trust their visions utterly; a lie about the loa would be smelled at once.", "weed"),
    ], fits=[("That's shimmerweed.", "weed"), ("(Hold out the bundle of shimmerweed", None)],
        clashes=["The loa sent me."])

    # the great white wendigo: a hurt leader - ease it, or slip round its bad side. Never challenge it
    retell(dialogue, settings, 12, [
        (0, "Something big at the back of the den grunts with every move."),
        (12, "The great white one's left hind leg is crusted in dirty ice and won't take its weight - an old trap wound, "
             "festering.", "lame"),
        (15, "Lame, and in pain - and the other two watch it, not you. It's the pack's leader. Roar at it and it must "
             "answer; ease its pain and the pack follows its lead.", "lame,leader"),
    ], fits=[("Hold out your hands.", "leader"), ("Back away from their kill", "leader"),
             ("Circle round to its bad side", "lame")],
        clashes=["Pound the cave wall and roar"],
        checks=[("Study the big one from the mouth of the den.", "Perception", 12,
                 "Fur, teeth and dark. The big one shifts, and you lose sight of it entirely.")])

    # Old Icebeard: asleep under a cracked ledge of ice
    retell(dialogue, settings, 13, [
        (0, "Its breathing is slow and deep. It's well asleep."),
        (13, "A great ledge of ice hangs right above it, cracked through and dripping. Something heavy enough would bring it "
             "down - on whatever is lying underneath.", "ice_ledge"),
    ], checks=[("Look around the cave without waking it.", "Perception", 12,
                "Bones, hides and dark. Your eyes won't adjust - and the snoring stutters, and, after a terrible moment, "
                "steadies again.")])

    # the sick gnomes: frightened of inspectors and anyone giving orders - care, not command
    retell(dialogue, settings, 14, [
        (0, "The leader's eyes keep sliding off your face, as if he can't hold on to it."),
        (12, "Green blotches glow faintly on all three of them: Gnomeregan's poison, still in the blood. They're sick, "
             "not wicked - and terrified of anyone in authority.", "sick"),
        (15, "Sick, and terrified of authority - the word 'inspector' sends the leader's hand to his wrench. On his sleeve, "
             "a name has been embroidered and half picked out: F, I, M...", "sick"),
    ], fits=[("The sickness is in your blood.", "sick"), ("...Fimble?", None), ("There's a tinker in Coldridge", None)],
        clashes=["Engineer, report!"],
        traps=[("I'm from Ironforge. You're all under my protection now - by royal authority.",
                "\"AUTHORITY.\" The leader's wrench comes up. \"That's what the inspectors said! Right before the doors "
                "closed!\" The other two scramble for anything heavy.", FIGHT)])

    # the chained dwarf: the troggs have their backs to a slope of loose boulders
    retell(dialogue, settings, 15, [
        (0, "The chained dwarf is biding his time, not begging."),
        (12, "His chain is bolted to the ore cart, and he can't run an inch. The troggs keep their backs to the quarry rim "
             "above them - and the slope up there is loose with boulders.", "rim"),
    ], fits=[("Roll a boulder down the slope", "rim"), ("(Hold up the signet ring.)", None)],
        traps=[("Shout down to the dwarf to make a run for it.",
                "He lunges for the tunnel - and the chain on his ankle yanks him flat on his face. Three troggs turn to "
                "find out who's shouting.", FIGHT)])

    # Vejrek: an insecure chief - flatter the crown, never mock it
    retell(dialogue, settings, 16, [
        (0, "Vejrek never takes his hand off the axe."),
        (13, "He keeps touching the bone crown, as if to check it's still there. A chief who isn't sure of his crown wants "
             "to hear that it fits - and can't bear to hear that it doesn't.", "vain"),
    ], fits=[("Grik'nir's weak.", "vain")],
        traps=[("That crown sits a little crooked, chief.",
                "The hide-skinners stop scraping. Vejrek's hand goes to the crown - and then to the axe. \"Crooked,\" he "
                "says, very softly. \"Come. Fix it for me.\"", FIGHT)])

    # the she-bear: the cub never leaves her shadow
    retell(dialogue, settings, 17, [
        (0, "She's digging, not hunting, and the cub never leaves her shadow."),
        (13, "Old miners' marks are cut into the ledge above her - 'beast below': the den is hers, and the ledge is where "
             "the miners waited her out. Anything that comes between her and the cub is dead.", "den_below"),
    ], fits=[("Climb up onto the ledge", "den_below"), ("Lower your eyes and back away slowly.", None)],
        traps=[("Scoop up the cub - she'll back off to keep it safe.",
                "Your hands are on the cub for half a heartbeat. Then the she-bear is on you.", FIGHT)])

    # the hunters: the headhunter wants to be told he's right
    retell(dialogue, settings, 18, [
        (0, "They argue in Zandali, jabbing their spears in every direction."),
        (12, "The headhunter keeps pointing north, and the other two keep shouting him down. He's itching to be told he's "
             "right - and the other way, east, is where you're standing.", "north"),
    ], fits=[("Call out in broken Zandali", "north")],
        traps=[("Call out in broken Zandali: 'The prey went EAST!'",
                "Three heads turn east - straight at you.", FIGHT)])

    # the winter wolves: the wind
    retell(dialogue, settings, 19, [
        (0, "One of them lifts its nose to the air."),
        (12, "The wind is blowing up the hollow toward you. They can't smell you - not yet. Go round the other way and "
             "they will.", "downwind"),
    ], fits=[("Skirt the hollow, low and quiet", "downwind")],
        traps=[("Circle upwind of them for a better look first.",
                "Halfway round, the wind is at your back. Two white heads come up as one, noses working - and they "
                "come.", FIGHT)])

    # the snow leopards: the ledge ahead is where they'll drop
    retell(dialogue, settings, 20, [
        (0, "Two cats pace you on the rocks above, step for step."),
        (13, "Ahead, the path pinches in under a ledge - that's where they mean to drop on you. A boulder this side of it "
             "would put your back to stone.", "pounce"),
    ], fits=[("Put your back to a boulder", "pounce")],
        traps=[("Sprint for the ledge ahead before they can cut you off.",
                "You reach the ledge just as they do - from above.", FIGHT)])

    # the boar with the arrows in it: hurt, not mad
    retell(dialogue, settings, 21, [
        (0, "Broken arrows bristle from its hide."),
        (12, "It's limping on every step - the arrowheads are in deep. It's hurt more than it's angry, and grabbing it by "
             "the tusks would only make it fight.", "hurt"),
    ], fits=[("Talk low and steady", "hurt")], clashes=["Grab it by the tusks"])

    # the trogg trail: a pebble, then another
    retell(dialogue, settings, 22, [
        (0, "A pebble rattles down the slope. Then another."),
        (14, "There - a shape behind the ridge of rock above you, and another, arms full of stones. They think you haven't "
             "seen them.", "spotted"),
    ], fits=[("Bellow up at the rocks", "spotted")])

    # the toll: the old salt-toll, and a seer nobody would believe
    retell(dialogue, settings, 23, [
        (0, "The outrider looks as bored by his own toll as you are."),
        (12, "The headhunter wears a little leather salt-pouch on his belt, empty - the old way to pay a Frostmane road. And "
             "nobody would believe the seers waved anyone through.", "salt"),
    ], fits=[("Frostmane tolls are paid in salt", "salt"), ("(Hand over the pouch of rock salt.)", None)],
        clashes=["The toll's paid."],
        traps=[("I'll pay you double to let me through quickly.",
                "The headhunter's grin widens. \"Double? Den you rich. Rich pay TRIPLE.\" The outrider steps round "
                "behind you.", "back")])

    # the honey thief: young and greedy, easily startled
    retell(dialogue, settings, 24, [
        (0, "Its tail is wagging. It hasn't noticed you."),
        (12, "It's young - more greedy than fierce, and easily startled. A calm voice would only tell it it isn't alone.",
         "young"),
    ], fits=[("Make a low, calm noise", "young"), ("Toss the honeycomb you found", None)],
        traps=[("Clap your hands loudly to shoo it off.",
                "The bear jerks its head out of the pack so fast it brings the pack with it - and, startled and sticky "
                "and furious, it comes straight for the noise.", FIGHT)])
