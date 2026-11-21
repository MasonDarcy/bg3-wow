"""SPOILERS. Orgrimmar's quests (the framework: tools/quests.py). An endgame capital and the finale: no XP - the stages
pay consumables, the city's encounters its rare items (tools/orgrimmar.py REWARDS). The quest-givers are the party's two
contacts by the portal keeper in the Valley of Strength (tools/villagers_capitals.py, tools/endgame.py CONTACTS).

  The Burning Blade (main)        the demon cult back inside the walls: the Drag, the coven, the reagent seller
  The Warchief's Hold (main)      the old warrior, Hellscream, the Far Seer, and Thrall
  An Old Overlord (side)          a vain old orc minding a gate
  The Matron's Door (side)        the orphanage in the Valley of Honor
  The Darkspear (side)            Vol'jin's valley, its raptors and its tower

Every stage can also be reached by playing the city as it comes; the contacts and the finds add what the party knows.
(Garrosh, Eitrigg, Runthak and Vol'jin were the Drums of War thread in tools/story.py; its OUTCOMES, STARTS, ABSENT and
RUMORS stay there, and so does its ending.)
"""
from quests import quest, stage, talk

ORG = 20

# ================================================================== The Burning Blade
quest("burningblade", ORG, "main", "The Burning Blade", [
    stage("word", "count:story:q_fizzle_blade|resolved:240|resolved:241|resolved:242>=1", [
        ("", "The Burning Blade, the demon cult the orcs had been freed from, was back inside Orgrimmar's walls."),
        ("story:q_fizzle_blade", "Fizzlecog Brightwire sold to everybody - including a reagent seller in the Cleft of "
                                 "Shadow who bought felblood by the jar and paid in coin that was still warm."),
    ], hints=["\"The Drag's gone quiet at night. The thugs down there wear red, Fizzlecog says, and they don't pay their "
              "tabs.\""]),
    stage("drag", "resolved:242", [
        ("", "In an alley off the Drag, the Blade's thugs had a peon tied to a chair, hunting for whoever was "
             "informing on them."),
        ("story:informer_named", "We named the real informer: the thug with the pliers and the ink on his hands. His "
                                 "friends went after him like dogs after a hare."),
        ("story:drag_scattered", "We told them the Kor'kron were coming. They ran, and we cut the peon loose."),
        ("story:peon_shielded", "We stood between them and the chair until they decided a peon wasn't worth it."),
        ("story:drag_fought", "It came to a fight in the alley."),
    ], items=[(16005, 2)]),
    stage("coven", "resolved:241", [
        ("", "The Blade's coven met in the Cleft of Shadow. We broke it up."),
    ], items=[(6373, 2)],
       hints=["\"Something in the Cleft of Shadow burns green at night. Fizzlecog won't sell fuses to anyone going down "
              "there after dark.\""]),
    stage("neeru", "resolved:240", [
        ("", "Neeru Fireblade, the Cleft's humble reagent seller, was the Burning Blade's man in the city."),
        ("story:garrosh_hunts_blade", "Garrosh Hellscream got there before us. Not a Burning Blade jar was left "
                                      "standing."),
        ("story:neeru_fled", "We named the felblood on his shelves. He swept his jars into a sack and ran."),
        ("story:neeru_sigil", "We laid a Blade leader's sigil on his counter. He did the sums, and walked out."),
        ("story:neeru_fooled", "We told him the ritual was blown. He believed us, and ran."),
        ("story:neeru_wager", "We beat him at dice, and he never saw us."),
        ("story:neeru_paid", "We paid for his silence."),
        ("story:neeru_dead", "He burned in his own green fire."),
    ], items=[(13445, 1)],
       hints=["\"The reagent seller in the Cleft has everything. Everything, Fizzlecog says - and some of it ought not "
              "to be for sale.\""]),
    stage("told", "story:q_burningblade_told", [
        ("", "We told Fizzlecog his best customer was gone. He sighed, struck the name out of his ledger, and asked "
             "whether we needed fuses."),
    ], items=[(16005, 2), (1710, 1)],
       hints=["\"Fizzlecog's been asking after the reagent seller. Business reasons, he says.\""]),
])

talk("Fizzlecog Brightwire", "!stage:burningblade.word", "Heard anything interesting lately?", [
    ("\"Always!\" He lowers his voice, which for a goblin means slightly less loud. \"There's a reagent fellow in the "
     "Cleft of Shadow. Buys felblood by the jar. Soul-ash. Demon salt. Pays on time, which is suspicious all by "
     "itself.\"", "q_fizzle_blade"),
    ("\"And the lads on the Drag have started wearing red, and somebody's been burning a flaming sword into the walls "
     "down there.\" He taps his nose. \"I sell to everyone. But I'd rather not sell to the Burning Blade. Bad for "
     "repeat business - the customers keep getting executed.\"", ""),
])
talk("Fizzlecog Brightwire", "stage:burningblade.neeru,!stage:burningblade.told", "Your felblood customer is gone.", [
    ("Fizzlecog sighs theatrically and takes out a ledger the size of a door. He finds a name, licks a pencil, and "
     "draws a careful line through it. \"Another one. Do you know how hard it is to find a customer who pays on time "
     "in this city?\"", "q_burningblade_told"),
    ("He brightens. \"Still! What's bad for business is good for business. On the house - fuses, a bottle of the red, "
     "and my undying professional gratitude. That last one's non-refundable.\"", ""),
])

# ================================================================== The Warchief's Hold
quest("warchiefshold", ORG, "main", "The Warchief's Hold", [
    stage("word", "count:story:q_aldous_peace|resolved:246|resolved:248|resolved:249|resolved:251>=1", [
        ("", "In Grommash Hold, Thrall, Warchief of the Horde, had built a city and a peace of sorts, and was close to "
             "losing both."),
        ("story:q_aldous_peace", "Brother Aldous of the Argent Dawn had waited four months to speak to him. He said the "
                                 "Warchief was tired, and angry, and listening to the wrong people."),
    ], hints=["\"The Warchief hasn't left the hold in a month. Brother Aldous says you can hear him shouting from the "
              "Valley of Strength.\""]),
    stage("eitrigg", "resolved:246", [
        ("", "Eitrigg, the Warchief's old friend, commanded his guard - and wore a token of the Silver Hand."),
        ("story:eitrigg_peace", "He remembered Tirion Fordring, who gave up everything for him. The Kor'kron would be "
                                "at drill on the night we came, and he will speak against the war."),
        ("story:eitrigg_fought", "We fought the old warrior beside his training dummy."),
    ], items=[(13454, 1)],
       hints=["\"Old Eitrigg drills in the Valley of Honor every morning. Brother Aldous says he wears something round "
              "his neck that no orc should.\""]),
    stage("hellscream", "resolved:248", [
        ("", "In the Valley of Honor, Garrosh Hellscream - Grom's son - paced like a caged wolf, hungry for a war with "
             "the Alliance."),
        ("story:garrosh_hunts_blade", "We told him the Burning Blade was in his city. He went hunting "
                                      "demon-worshippers instead of us."),
        ("story:garrosh_father", "We gave him his father's pendant. For a moment, he looked very young."),
        ("story:garrosh_tricked", "We told him the Warchief had sent for him. By the time he found out otherwise, he "
                                  "was nowhere near us."),
        ("story:runthak_to_garrosh", "Old Runthak stormed into the valley and shouted at him for an hour."),
        ("story:garrosh_fought", "He came at us with Gorehowl screaming."),
    ], items=[(3391, 1)],
       hints=["\"Grom Hellscream's boy paces the Valley of Honor like he's waiting for someone to fight. He's been "
              "waiting a long time.\""]),
    stage("spirits", "resolved:249", [
        ("", "In the Valley of Wisdom, Far Seer Zor Lonetree listened to the spirits the Warchief called on in anger."),
        ("story:spirits_rest", "He asked them to sit this one out. The storm would not come when the Warchief called "
                               "it."),
        ("story:farseer_fought", "We fought the Far Seer among his totems."),
    ], items=[(9187, 1)],
       hints=["\"The wind in the Valley of Wisdom never stops. The Far Seer sits in it all day, listening.\""]),
    stage("thrall", "resolved:251", [
        ("", "In Grommash Hold, the Warchief fell."),
        ("story:eitrigg_peace", "The Kor'kron were at drill in the Valley of Honor, as Eitrigg promised."),
        ("found:earthmother_stone", "The earth under the hold stayed still: we carried the Earthmother's stone."),
    ], hints=["\"The Kor'kron stand on the wall of the hold shoulder to shoulder. Nobody walks in there "
              "uninvited.\""]),
    stage("told", "story:q_warchiefshold_told", [
        ("", "We told Brother Aldous. He was quiet for a long time, and then went to write a very different letter to "
             "the Argent Dawn."),
        ("story:eitrigg_peace", "He said Eitrigg would speak for peace whoever led the Horde now, and thanked the Light, "
                                "and us, in that order."),
    ], items=[(1712, 1), (1710, 1)]),
])

talk("Brother Aldous Venn", "!stage:warchiefshold.word", "Why haven't you seen the Warchief?", [
    ("\"Because he isn't seeing anyone.\" Aldous folds his hands. \"Four months I've waited. I came to speak of the "
     "Scourge, which threatens us all. But Thrall is tired, and angry - the Burning Blade in his city, Hellscream "
     "baying for war, and now Alliance coming through portals.\" A wry look. \"Present company excepted.\"",
     "q_aldous_peace"),
    ("\"He listens to Eitrigg, his old friend, who commands his guard. He listens to the Far Seer, sometimes. And he "
     "listens far too much to Garrosh Hellscream.\" He sighs. \"I pray for him. Somebody should.\"", ""),
])
talk("Brother Aldous Venn", "stage:warchiefshold.thrall,!stage:warchiefshold.told", "The Warchief has fallen.", [
    ("Aldous closes his eyes, and his lips move for a long while. When he opens them he looks very old. \"He built "
     "this city for peace,\" he says. \"I hope whoever comes after him remembers that.\"", "q_warchiefshold_told"),
    ("He takes the last of his supplies from his satchel - a sealed scroll, a red potion - and gives them to you "
     "without a word. Then he sits down to write to the Argent Dawn.", ""),
])

# ================================================================== An Old Overlord
quest("oldoverlord", ORG, "side", "An Old Overlord", [
    stage("word", "count:story:q_fizzle_runthak|resolved:238>=1", [
        ("", "In the Valley of Strength, Overlord Runthak minded a gate, and wanted very badly to matter again."),
        ("story:q_fizzle_runthak", "Fizzlecog said the old orc bought polish every week, for armour nobody had asked "
                                   "him to wear in twenty years."),
    ], hints=["\"Overlord Runthak's hall is just off the Valley of Strength. He'd love a fight. He'd love anything, "
              "really.\""]),
    stage("hall", "resolved:238", [
        ("", "We went into the overlord's hall, under his old banners."),
        ("story:runthak_to_garrosh", "We sent him to have it out with Hellscream."),
        ("story:runthak_medal", "We gave him back the campaign medal he lost at Hillsbrad. He pinned it on with "
                                "shaking fingers."),
        ("story:runthak_fooled", "We told him grunts were brawling in the Valley of Honor and asking for him by name. "
                                 "He ran to stop it."),
        ("story:runthak_heard", "We told him the Dragonmaw in the Wetlands were finished. He had known Nek'rosh, "
                                "once."),
        ("story:runthak_dead", "He charged us, delighted, and died fighting."),
    ], items=[(1710, 1)]),
    stage("gate", "count:resolved:237|resolved:247>=2", [
        ("", "The gate watch and the brawlers in the Valley of Honor were dealt with, overlord or no overlord."),
    ], items=[(2103, 3)],
       hints=["\"The gate watch in the Valley of Strength haven't been relieved in a week. They're in a mood.\""]),
])

talk("Fizzlecog Brightwire", "!stage:oldoverlord.word", "Who's your strangest customer?", [
    ("\"Strangest? Overlord Runthak, no contest.\" He grins. \"Buys armour polish every week. Armour nobody's asked him "
     "to wear since the Second War. Minds a gate in the Valley of Strength, and tells everyone who passes about "
     "Hillsbrad.\"", "q_fizzle_runthak"),
    ("\"Lost a medal there, he says. Mentions it every time. I keep telling him I can make him a new one - brass, very "
     "shiny - and he looks at me like I've insulted his mother.\"", ""),
])

# ================================================================== The Matron's Door
quest("matronsdoor", ORG, "side", "The Matron's Door", [
    stage("word", "count:story:q_aldous_orphans|resolved:239>=1", [
        ("", "In the Valley of Honor, the orphanage's matron stood in her doorway with a rolling pin."),
        ("story:q_aldous_orphans", "Brother Aldous brought bread to the orphanage every week. Orc, troll and Forsaken "
                                   "children, he said - and every one of them had lost their parents to a war."),
    ], hints=["\"The orphanage matron hasn't let anyone past her door since word came there were Alliance in the city. "
              "Brother Aldous leaves the bread on the step.\""]),
    stage("door", "resolved:239", [
        ("", "We went to the orphanage door."),
        ("story:orphans_door", "We promised we weren't there for the children. She barred the door and set them "
                               "singing, to cover whatever happened outside."),
        ("story:orphan_doll_home", "We brought back a little girl's rag doll. The matron thanked us."),
        ("story:orphans_giggled", "We made the children laugh. The matron lowered her rolling pin."),
        ("story:orphanage_fought", "The matron bellowed for the guard, and swung."),
    ], items=[(1710, 1)]),
    stage("told", "story:q_matronsdoor_told", [
        ("", "We told Brother Aldous about the orphanage door."),
        ("count:story:orphans_door|story:orphan_doll_home|story:orphans_giggled>=1",
         "He said he would bring twice the bread next week, and knock this time."),
    ], items=[(3825, 1)]),
])

talk("Brother Aldous Venn", "!stage:matronsdoor.word", "Do you do anything here but wait?", [
    ("\"I bake.\" He smiles at your face. \"There is an orphanage in the Valley of Honor. Orc children, troll "
     "children, a few Forsaken ones nobody else would take. Every one of them lost their parents to a war. I bring "
     "bread once a week.\"", "q_aldous_orphans"),
    ("\"The matron hasn't let me past the door since you - since the Alliance - arrived. She stands there with a "
     "rolling pin. I leave the bread on the step.\" He sighs. \"I would hate for her to have to use it.\"", ""),
])
talk("Brother Aldous Venn", "stage:matronsdoor.door,!stage:matronsdoor.told", "We went to the orphanage.", [
    ("Aldous hears you out with his hands folded. \"Then I will bring twice the bread next week,\" he says, \"and "
     "knock.\"", "q_matronsdoor_told,lean+1"),
    ("He finds an elixir at the bottom of his satchel, under the flour. \"An Argent Dawn issue. I have never once "
     "needed it. You will.\"", ""),
])

# ================================================================== The Darkspear
quest("darkspear", ORG, "side", "The Darkspear", [
    stage("word", "count:story:q_fizzle_darkspear|resolved:243|resolved:244>=1", [
        ("", "On their ledge in the Valley of Spirits, the Darkspear trolls kept their drums and their raptors."),
        ("story:q_fizzle_darkspear", "Fizzlecog said Vol'jin was the only customer in the city who always paid on "
                                     "time, and the only one he was afraid of."),
    ], hints=["\"The Darkspear keep to the Valley of Spirits. Fizzlecog won't go up there without an invitation, and "
              "he's never had one.\""]),
    stage("voljin", "resolved:243", [
        ("", "In the Valley of Spirits, Vol'jin of the Darkspear watched us climb with cool, amused eyes."),
        ("story:voljin_stays", "He has no love for Hellscream's war. The Darkspear stayed in their valley."),
        ("story:voljin_respect", "We met his stare and didn't blink. He grinned, tusks and all, and let us go on."),
        ("story:voljin_fought", "He whistled up a raptor, and we fought them both."),
    ], items=[(9187, 1)]),
    stage("valley", "count:resolved:244|resolved:245>=2", [
        ("", "The raptor pens below the ledge and the wind rider tower over the valley were cleared."),
    ], items=[(3031, 5)],
       hints=["\"The Darkspear raise raptors in pens below their ledge. You'll hear them before you see them.\""]),
])

talk("Fizzlecog Brightwire", "!stage:darkspear.word", "Who in this city scares you?", [
    ("\"Me? Scared?\" He looks around anyway. \"...Vol'jin. The Darkspear chieftain, up in the Valley of Spirits. "
     "Always pays on time. Always smiles. Never blinks. I sold him a crate of fuses once and I still don't know what "
     "for.\"", "q_fizzle_darkspear"),
    ("\"He doesn't like Hellscream. Nobody up there does. But he's Thrall's, through and through - so mind your "
     "manners on that ledge, and mind the raptors.\"", ""),
])
