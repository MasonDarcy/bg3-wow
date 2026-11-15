"""SPOILERS - the Searing Gorge's villagers, each with their own talk (villagers.py; townsfolk.py builds them).
Thorium Point on the gorge's rim: the Thorium Brotherhood, neutral smiths glad of an outsider who doesn't ask the
wrong questions; below them the Cauldron, the great Dark Iron quarry, and the slaves who work it (their pool is
Dun Morogh's "Slave Worker"). Lookout Captain Lolo Longstriker and Zamael Lunthistle stand here and in Dun Morogh:
their talks (villagers_dunmorogh.py, villagers_kharanos.py) fit either."""
from villager_defs import P

PEOPLE = [
    P("Overseer Oilfist", "thorium_smith",
      ["\"Overseer Oilfist, Thorium Brotherhood. You're not Dark Iron. You're not Horde. That makes you interesting.\"",
       "\"Thorium Point. We forge, we trade, we keep our heads down. What do you want?\""],
      [("What is the Brotherhood?", "\"Smiths who walked out on Thaurissan. We don't fight his war; we don't fight "
                                    "anyone's. We make the best steel in the mountains and sell it to whoever's polite.\""),
       ("Why stay so close to the Dark Irons?", "\"Because the ore's here, and because someone should watch the "
                                                "Cauldron. The Brotherhood watches. And waits.\"")],
      [("(Convince him you can be trusted with the Brotherhood's business.)", "Persuasion", 13),
       ("(Spot the Dark Iron scout watching the Point from below.)", "Perception", 13)],
      "Oilfist nods slowly. \"You'll do.\" A few coins from the Brotherhood's purse. \"The Brotherhood remembers those "
      "who help it.\"",
      "\"Hm. We'll see.\" He turns back to his ledgers.",
      "\"The Brotherhood watches. And waits.\""),
    P("Master Smith Burninate", "thorium_smith",
      ["\"Master Smith. If it's not thorium, don't bother me with it.\"",
       "\"Stand back from the forge. It burns hotter than anything you've seen.\""],
      [("What's special about thorium?", "\"Harder than iron, lighter than steel, and it sings when it's worked right. "
                                         "The Dark Irons hoard it. We take what we can from the gorge.\"")],
      [("(Work the bellows to keep the forge at thorium heat.)", "Athletics", 13),
       ("(Tell him when the thorium is ready to strike.)", "Perception", 13)],
      "Burninate grunts, a rare sound of approval. \"Not bad.\" A few coins from his purse. \"For an outsider.\"",
      "\"No. Too cold. Ruined.\" He tosses the bar back into the coals.",
      "\"Thorium sings today. Listen.\""),
    P("Hansel Heavyhands", "thorium_smith",
      ["\"Heavyhands. They call me that because I've dropped every tool I own. On my own feet.\"",
       "\"Thorium Brotherhood supplies. Careful, everything's heavy. Including me.\""],
      [("Do you really drop everything?", "\"Hammer, tongs, anvil once - don't ask how. My feet are mostly bruise. But my "
                                          "work's the best on the Point, when I hold onto the hammer.\"")],
      [("(Catch the tongs he fumbles before they hit his foot.)", "Acrobatics", 12),
       ("(Help him strap a better grip on his hammer.)", "Investigation", 13)],
      "Hansel beams. \"My feet thank you!\" A few coins pressed on you. \"A rare day without a bruise.\"",
      "Clang. \"...Ow,\" Hansel says, hopping.",
      "\"Haven't dropped anything all day. A record.\""),
    P("Evonice Sootsmoker", "thorium_smith",
      ["\"Sootsmoker. If you're buying, I'm selling. If you're not, the soot will get you anyway.\"",
       "\"Mind your lungs. The gorge air's half ash.\""],
      [("Is the air bad?", "\"Ash from the Cauldron, smoke from the forges, and whatever Blackrock coughs up. You get used "
                           "to it. Then you cough for the rest of your life.\"")],
      [("(Help her rig a cloth mask that actually keeps the ash out.)", "Investigation", 12),
       ("(Haggle her to a fair price without coughing.)", "Persuasion", 13)],
      "Evonice laughs, then coughs. \"Ha! Clever.\" A few coins pressed on you. \"Breathe easy. Ish.\"",
      "\"Hm. No deal.\" She coughs and turns away.",
      "\"Still coughing. Still selling.\""),
    P("Taskmaster Scrange", "thorium_smith",
      ["\"Taskmaster. The Brotherhood's hands answer to me. So do their complaints.\"",
       "\"You want work? There's always work. There's never enough hands.\""],
      [("What work?", "\"Hauling ore up from the gorge. Without being seen by the Dark Irons. Without falling in. Most "
                      "manage one of the two.\"")],
      [("(Haul a sack of ore up the cliff path without slipping.)", "Athletics", 13),
       ("(Slip down to the ore seam unseen.)", "Stealth", 13)],
      "Scrange nods once. \"You'll do.\" A few coins from his purse. \"Come back if you want steady work.\"",
      "\"Hm. Clumsy.\" He waves you off.",
      "\"Ore's up. Nobody fell in. Good day.\""),
    P("Lanie Reed", "thorium_folk",
      ["\"Gryphons out of the gorge. The birds hate the ash. So do I.\"",
       "\"Want to fly? Hold your breath till we're above the smoke.\""],
      [("Do the gryphons mind the gorge?", "\"Ash in their feathers, fire on the wind. They fly fast out of here. So "
                                           "should you.\"")],
      [("(Groom the ash out of a gryphon's feathers.)", "Animal Handling", 12),
       ("(Spot the clean air current that'll carry you above the smoke.)", "Perception", 13)],
      "Lanie grins. \"They like you.\" A few coins pressed on you. \"Fly safe.\"",
      "The gryphon sneezes ash all over you. \"...Sorry,\" Lanie says.",
      "\"Birds are clean. For an hour.\""),
    P("Squire Maltrake", "thorium_folk",
      ["\"A squire, in the Searing Gorge? Yes. My knight came here. My knight didn't come back.\"",
       "\"I'm waiting for Sir... for my knight. I'll wait as long as it takes.\""],
      [("What happened to your knight?", "\"He went down into the gorge after the Dark Irons. That was a month ago. I "
                                         "keep his shield polished. In case.\"")],
      [("(Give him real hope - nothing false.)", "Persuasion", 13),
       ("(Help him polish the knight's shield until it shines.)", "Athletics", 12)],
      "Maltrake straightens. \"Thank you.\" A few coins pressed on you. \"For keeping me company.\"",
      "\"Hm. Words.\" He looks down into the gorge.",
      "\"Still waiting. The shield still shines.\""),
    P("Dorius Stonetender", "thorium_folk",
      ["\"Stonetender. Archaeologist. Mind the ledge - and the Dark Irons below it.\"",
       "\"You've come to the gorge? Mad. Like me.\""],
      [("What are you studying?", "\"The old carvings on the gorge walls. Older than the Dark Irons. Older than "
                                  "Blackrock. Someone carved them before any of us. I want to know who.\"")],
      [("(Read the old carving on the gorge wall.)", "History", 13),
       ("(Help him climb down to the carving without falling.)", "Acrobatics", 12)],
      "Dorius beams. \"Remarkable!\" A few coins pressed on you. \"For the footnote.\"",
      "\"Hm. No.\" He goes back to his notes.",
      "\"Closer every day. The carvings are patient.\""),
]
