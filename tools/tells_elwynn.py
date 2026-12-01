"""SPOILERS. The tells for Elwynn Forest's scenes (dialogue_defs.retell; DndDialogue.cpp ReadTheScene) - see
tools/tells_coldridge.py for what a tell does.
"""
from dialogue_defs import FIGHT, SOUR, retell  # noqa: F401


def apply(dialogue, settings):
    # Narg: the shouting covers his fear of what's down the mine
    retell(dialogue, settings, 191, [
        (0, "His miners keep glancing back down the shaft, not at him."),
        (13, "Every so often a sound comes up out of the dark below, and the miners flinch - and so does Narg, under all the "
             "shouting. Something down there scares him far more than you do.", "deep"),
    ], fits=[("Something's down there that scares you", "deep"), ("(Hold out the great candle", None)],
        traps=[("I'm only here to have a look at the mine.",
                "\"LOOK?\" Narg's candle wobbles wildly. \"Look at MINE? Look at CANDLE! THIEF!\" The whip cracks.",
                "back")])

    # Gruff's pack: starving, and saving the kill for Hogger
    retell(dialogue, settings, 193, [
        (0, "The grey-muzzled one holds the others back with one paw."),
        (12, "Ribs show through the fur on all three, the runts worst. And a fresh kill hangs in the camp, uneaten - being "
             "saved for someone. For Hogger.", "hungry"),
    ], fits=[("Hogger takes the meat and leaves you the bones.", "hungry"), ("(Hold up the Riverpaw totem", None)])

    # the tidecaller: the stream's fished out, and they're starving
    retell(dialogue, settings, 196, [
        (0, "The two with spears keep stabbing at the water and missing."),
        (12, "The stream's fished out - a dead weir of farmers' nets crosses it lower down. They're starving. Anything that "
             "looks like a fight over the water, they'll fight.", "starving"),
    ], fits=[("(Set down food from your pack", None), ("(Show the tidecaller the fin-charm", None)],
        traps=[("(Wade in and tear down the farmers' nets for them.)",
                "You splash into the stream toward the nets - toward their water, their fish - and the spears come up "
                "together, gurgling.", "back")],
        checks=[("(Watch what they're doing at the stream mouth.)", "Perception", 11,
                 "Splashing, gurgling, waving spears. Whatever they're doing, they're not happy about it.")])

    # Morgaine: skimming from the Brotherhood - and not the one in charge
    retell(dialogue, settings, 197, [
        (0, "She smiles like a cat."),
        (14, "Her purse is too heavy for a road-toll collector's, and her boots are new Stormwind leather. She's skimming "
             "from the Brotherhood.", "skimming"),
        (16, "Skimming - and she keeps glancing at the older lookout, the one who hasn't said a word. He's the one really "
             "in charge here.", "skimming,boss"),
    ], fits=[("The Brotherhood will hang you", "skimming"), ("(Spot which of her lookouts", "boss"),
             ("(Hand her the Brotherhood orders", None)],
        traps=[("(Pay the toll.)",
                "\"Sensible,\" says Morgaine, weighing your purse, and tucks it into her new boot. \"Do come again.\"",
                SOUR)])

    # the hanging: a bribe-taking bailiff, and a Defias captain who wants justice, not blood
    retell(dialogue, settings, 198, [
        (0, "The bailiff says 'only followed orders' too fast, and too often."),
        (12, "There's a purse on the bailiff's belt the Defias haven't found - fat, and stamped with a nobleman's seal. He "
             "took money for those evictions.", "bribes"),
        (15, "A bribe-taker - and the Defias captain keeps looking at the rope as if it disgusts him. He wants justice, not "
             "blood. Give him a way to have it.", "bribes,reluctant"),
    ], fits=[("Hang him and you're the murderers", "reluctant")])

    # the rogue wizards: a cracked ward-stone, and an apprentice who misses home
    retell(dialogue, settings, 199, [
        (0, "Frost keeps forming on the grass around the circle."),
        (12, "One ward-stone in the ring is cracked, and the frost is leaking out of the gap. That circle is going to "
             "blow.", "unstable"),
        (15, "Going to blow - and the younger one keeps touching an Azora apprentice's pin on her collar. She misses "
             "home.", "unstable,azora"),
    ], fits=[("That circle's going to take your hands off.", "azora"), ("(Close the broken ward-line", "unstable"),
             ("(Show them the seal of the Tower of Azora", None)],
        traps=[("(Step into the circle to show them it's safe.)",
                "The frost bites through your boots in a heartbeat, and the shimmer above the stones lurches toward you. "
                "\"Get OUT of it!\" both wizards shout at once.", "back")])

    # Princess and the pumpkins: a sawn fence, and two young people who won't look at each other
    retell(dialogue, settings, 202, [
        (0, "Both families are shouting. The sow couldn't care less."),
        (12, "The fence rails didn't break. They were sawn most of the way through.", "cut"),
        (15, "Sawn - and at the back of each family, a girl and a boy are studying their boots very hard, and not looking "
             "at each other. Very carefully not.", "cut,sweethearts"),
    ], fits=[("That fence was cut.", None), ("Split it.", "cut")],
        traps=[("The Maclures are right. That sow's a menace - she'll be bacon by sundown.",
                "The other family erupts. The Maclures cheer. Princess lifts her head, considers the noise, and decides "
                "she doesn't care for it either.", "back")])

    # Garrick in the vineyard: the Abbey is within shouting distance
    retell(dialogue, settings, 204, [
        (0, "He's eating the grapes, not harvesting them."),
        (13, "Through the trees up the valley you can see the Abbey's bell-tower - close enough for a shout to carry. "
             "Garrick keeps very carefully not looking at it.", "abbey"),
    ], fits=[("The Abbey knows you're here, Garrick.", "abbey"), ("(Show him the vineyard's deed", None)],
        traps=[("I'll buy the vineyard off you. Name your price.",
                "\"Everything costs,\" Garrick agrees, delighted. \"And you can't afford it.\" His thugs drop the vines and "
                "drift round behind you.", "back")])
