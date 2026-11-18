"""SPOILERS. The campaign's story: what carries over from one encounter to another, server-wide (one shared world - every
character on the server lives in the same story). Built into the world SQL by make_world_sql.py (story_sql); the server
reads it in DndStory.cpp.

Story flags are set by:
  - a conversation line:   a node's {"story": "..."} (dialogue_defs: effects, below) - applied once, the first time
                           anyone reaches it
  - how an encounter ends: OUTCOMES[encounter] = {"peace": effects, "sour": effects, "fight": effects} - the first time
                           anyone resolves it
Effects (comma-separated): "flag" (sets it to 1), "flag=3", "!flag" (clears it), "rep:<faction>+2" / "rep:<faction>-1",
  "lean+1" (mercy) / "lean-1" (cruelty).
Conditions (comma-separated, all must hold), wherever a condition is asked for - a dialogue option's need(), and the
  tables below: "story:flag", "!story:flag", "story:flag>=2", "rep:<faction>>=3", "rep:<faction><=-2", "lean>=2",
  "lean<=-2", "resolved:<encounter id>" (anyone has resolved it).

  FACTIONS        who has an opinion of you: standing -10..10, shown in the Journal
  THREADS         the Journal's threads: (id, title, [(condition, text), ...]) - an entry shows once its condition holds;
                  a thread appears with its first entry. Write entries as the party's chronicle: what they did and learned,
                  never what's still to come.
  STARTS          an encounter opens on another line when a condition holds: {encounter: [(condition, node), ...]}
  ABSENT          an encounter is gone from the world when its condition holds (and counts as resolved for everyone - its
                  XP is paid, so each zone is still exactly one level): {encounter: condition}
  WORLD           people and things that appear or vanish with the story: [(creature guid, condition to be there)] for
                  spawns placed in WORLD_SPAWNS (or any existing spawn)
  WORLD_SPAWNS    new spawns for the story (guid, entry, map, x, y, z, o): hidden until WORLD shows them; guids in
                  STORY_GUID_BASE + 1..STORY_GUID_SPAN
  RUMORS          what villagers say about it: [(dnd zone id or 0 for anywhere, condition, line)] - a villager in that zone
                  may open with a matching line instead of their usual greeting

python tools/check_story.py lists flags that are read but never set (or set and never read).
"""

FACTIONS = [
    # (id, name, what they are)
    ("ironforge", "Ironforge", "King Magni's hold and the Mountaineers who keep its roads."),
    ("explorers", "The Explorers' League", "Diggers, scholars and map-makers, always somewhere they shouldn't be."),
    ("stormwind", "Stormwind", "The human kingdom, its watch and its nobles."),
    ("darkiron", "The Dark Irons", "Ironforge's old enemy, back in the mountains in force."),
    ("syndicate", "The Underworld", "Smugglers, thieves and the Syndicate - who owes whom, and who knows."),
    ("horde", "The Horde", "Orgrimmar, Thunder Bluff and the Undercity, and what they make of you."),
    ("frostmane", "The Frostmane", "The trolls of Dun Morogh's peaks, their war-chiefs and their seers."),
]
LEAN_NAME = ("Ruthless", "Merciful")     # the lean's two ends, as the Journal names them

THREADS = []
OUTCOMES = {}
STARTS = {}
ABSENT = {}
WORLD = []
WORLD_SPAWNS = []
# bodies for the crime scenes and autopsies: lying dead where the scene is, never clickable or attackable, shown by a
# WORLD condition like any story spawn (usually "!resolved:<encounter>": gone once someone has dealt with it)
CORPSES = {}                    # entry (9100160..9100189): (creature it looks like, name, display id)
CORPSE_RANGE = (9100160, 9100189)
RUMORS = []

# ================================================================== the Coppervein claim (Coldridge, Dun Morogh -> Ironforge)
# Grumbold (7) dug a claim sold to him by a swindler; his brother Thalgrim (15) is chained in a trogg quarry. What happens
# to one is told to the other; together they go hunting the seller (who is part of the forgery ring in Ironforge, 162).
THREADS.append(("copperveins", "The Coppervein Claim", [
    ("resolved:7", "In Coldridge Valley an old prospector, Grumbold Coppervein, met us with a pick and a temper, sure we'd "
                   "come to jump his claim."),
    ("story:grumbold_knows", "His seam was fool's gold, and the claim was never anyone's to sell: he'd bought it from a "
                             "smooth-tongued stranger in Kharanos who left in a hurry. Grumbold went after him."),
    ("story:grumbold_kin", "He took us for kin and waved us through. As far as we know, he's still digging."),
    ("story:grumbold_broke", "His diggers walked out on him, three weeks unpaid. He sat down on his rocks and wanted "
                             "only a drink."),
    ("story:grumbold_dead", "It came to blows at his claim. Grumbold Coppervein is dead."),
    ("story:thalgrim_freed", "At Gol'Bolar Quarry, Rockjaw troggs had a dwarf in chains, tipping ore into a crack in the "
                             "cliff - filling something in. He went free. His name is Thalgrim Coppervein."),
    ("story:copperveins_hunt", "Thalgrim is Grumbold's brother. Two Copperveins are looking for the man who sold that "
                               "claim, and they aren't being quiet about it."),
    ("story:thalgrim_mourns", "We told Thalgrim his brother was dead. He took it the way dwarves do: quietly, and for "
                              "a long time."),
]))
OUTCOMES[7] = {"fight": "grumbold_dead"}
OUTCOMES[15] = {"fight": "thalgrim_freed"}          # (a peaceful rescue says so in the talk after it)
RUMORS += [
    (2, "story:copperveins_hunt", "\"The Coppervein brothers came through asking after a smooth fellow who sells claims. "
                                  "Nobody liked the look on their faces.\""),
    (2, "story:thalgrim_freed,!story:copperveins_hunt", "\"Thalgrim Coppervein walked out of Gol'Bolar on his own two "
                                                        "feet, they say. Someone pulled him out of there.\""),
    (1, "story:grumbold_dead", "\"Old Grumbold's claim has gone quiet. Picked a fight with the wrong stranger, folk say.\""),
]

STORY_GUID_BASE, STORY_GUID_SPAN = 9004000, 400      # creature guids 9004001..9004400 (after the endgame's 9003001..)

# ================================================================== the Crown of Ironforge (Ironforge, Stormwind; the claim's end)
# Moira holds the High Seat as regent (150); Bronzebeard loyalists mean to kill her (158); a Dark Iron senator forges the
# Bronzebeard deeds (162) - and sold false claims in Kharanos; her envoy courts Lady Prestor (180); mountaineers who
# fled her wait in Stormwind (178). Endings: a council of the three clans, the regent murdered, the regent slain by the
# party, or the regent left as she is - with hope for Magni if the diamond shard was shown.
STORY_NPCS = {
    # entry: (cloned from, name, subname, display ids, (main hand, off hand, ranged)) - like coldridge.NPCS
    9100101: (5635, "Muradin Bronzebeard", "Thane of Clan Bronzebeard", [30582], (0, 0, 0)),
    9100102: (5635, "Falstad Wildhammer", "High Thane of the Wildhammers", [7005], (0, 0, 0)),
    9100103: (12050, "Captain Durgen Stoutbeard", "Holder of the High Seat", [13274], (0, 0, 0)),
    9100104: (11406, "High Priest Rohan", "Keeper of the King's Vigil", [11053], (0, 0, 0)),
}
_COUNCIL = "story:moira_council,story:loyalists_stand_down,!story:regent_gone"
THREADS.append(("crown", "The Crown of Ironforge", [
    ("resolved:150", "In Ironforge, Moira Thaurissan - Magni's daughter, a Dark Iron by marriage and by blood - holds the "
                     "High Seat as regent, while her father stands turned to diamond behind the throne."),
    ("story:magni_hope", "We laid a shard of the king's diamond before her. Magni is alive in there, and Moira means to "
                         "find the way to bring him back."),
    ("story:moira_council", "She agreed to call the clans - Bronzebeard, Wildhammer and her own Dark Irons - to rule "
                            "together, as a council."),
    ("resolved:158", "In the Military Ward, a cell of Bronzebeard loyalists was planning to kill the regent."),
    ("story:loyalists_stand_down", "They stood down, to wait for the clans."),
    ("story:loyalists_signet", "We gave them the king's own signet, and they knelt to it."),
    ("story:moira_murdered", "We left them to their plan, and they carried it out. Moira Thaurissan was killed at her "
                             "evening audience; the loyalists hold the High Seat."),
    ("story:loyalists_dead", "It came to a fight in the Military Ward. The loyalist cell is no more."),
    ("story:moira_dead", "We killed the regent on her own throne. Ironforge's High Seat stands empty."),
    (_COUNCIL, "The clans came. Muradin Bronzebeard and Falstad Wildhammer sit beside Moira now: the Council of Three "
               "Hammers rules Ironforge."),
    ("story:forger_exposed", "In the Vault, a Dark Iron senator was forging deeds to the Bronzebeard holdings. The bankers "
                             "have the true ones now."),
    ("story:copperveins_avenged", "He was also the man selling false claims in Kharanos. The Copperveins came for their "
                                  "reckoning."),
    ("story:forger_shamed", "A Dark Iron senator forging deeds in the Vault put down his pen - for now."),
    ("story:envoy_recalled", "In Stormwind, the regent's envoy to Lady Prestor turned for home without a treaty."),
    ("story:refugees_home", "The mountaineers who fled the regency to Stormwind have gone home."),
]))
OUTCOMES[150] = {"fight": "moira_dead,regent_gone,rep:darkiron-3,rep:ironforge+1,lean-1"}
OUTCOMES[158] = {"fight": "loyalists_dead,rep:ironforge-2,rep:darkiron+1"}
OUTCOMES[162] = {"fight": "forger_dead,rep:darkiron-1"}
OUTCOMES[180] = {"fight": "envoy_dead,rep:darkiron-2"}
STARTS[158] = [("story:regent_gone", 15808), ("story:moira_council", 15809)]
STARTS[178] = [(_COUNCIL, 17807), ("story:regent_gone", 17808)]
ABSENT[150] = "story:moira_murdered"           # (she's dead; the loyalists' captain sits where she sat)
ABSENT[180] = "story:regent_gone"              # (with the regent dead, her envoy has gone home)
WORLD_SPAWNS += [
    (9004001, 9100101, 0, -4862.0, -1026.5, 505.8, 0.0),     # Muradin, at the High Seat's side
    (9004002, 9100102, 0, -4862.0, -1019.0, 505.8, 0.0),     # Falstad, at its other side
    (9004003, 9100103, 0, -4865.7, -1022.7, 505.8, 0.0),     # the loyalist captain, on the High Seat
    (9004004, 9100104, 0, -4869.5, -1022.7, 505.8, 0.0),     # the high priest, at the king's diamond
]
WORLD += [
    (9004001, _COUNCIL),
    (9004002, _COUNCIL),
    (9004003, "story:moira_murdered"),
    (9004004, "story:magni_hope"),
]
RUMORS += [
    (4, _COUNCIL, "\"Three seats at the High Seat now - Bronzebeard, Wildhammer and Thaurissan, scowling at each other. "
                  "Better than knives, I say.\""),
    (4, "story:moira_murdered", "\"They say the regent was killed at her own audience. Loyalists hold the throne room, "
                                "and every Dark Iron in the city is packing.\""),
    (4, "story:moira_dead", "\"The High Seat's empty. Someone walked in and cut the regent down. Nobody knows who rules "
                            "now.\""),
    (4, "story:magni_hope", "\"The priests keep a vigil by the king's statue day and night. Word is he's still alive in "
                            "there.\""),
    (4, "story:forger_exposed", "\"A Dark Iron senator, caught forging deeds in the Vault! The bankers are still "
                                "counting.\""),
    (12, "story:envoy_recalled", "\"The Dark Iron envoy left without his treaty. The Lady was not pleased, they say.\""),
    (2, "story:copperveins_avenged", "\"The Copperveins are standing rounds at Thunderbrew's. Caught their swindler in "
                                     "the Vault of Ironforge, of all places.\""),
]

# ================================================================== the Lady of Stormwind (Stormwind, Elwynn, the Badlands)
# Lady Prestor holds Stormwind's throne (170) - a black dragon. SI:7 (177) wants a letter carried to the Archbishop; a
# noble sells the Keep's rotas to the Defias (172); a black drake of her brood has lost an egg (118). Every peaceful
# ending at the throne sees her walk out; carrying SI:7's letter *and* bringing the black scale unmasks her before the
# court instead. However she goes, Bolvar takes the throne back.
STORY_NPCS[9100105] = (1748, "Highlord Bolvar Fordragon", "Regent of Stormwind", [5566], (0, 0, 0))
THREADS.append(("lady", "The Lady of Stormwind", [
    ("resolved:177", "In an Old Town alley an SI:7 man named Renzik told us what the spymasters can't prove: the Lady "
                     "Prestor on Stormwind's throne is not a lady."),
    ("story:si7_letter", "We carried his sealed letter to Archbishop Benedictus."),
    ("story:si7_trusted", "SI:7 counts us among its own now."),
    ("resolved:172", "Behind the Keep, Lord Gregor Lescovar was selling the Keep's secrets to the Defias Brotherhood."),
    ("story:lescovar_names", "He gave up the names of his Brotherhood friends."),
    ("story:keep_secrets", "We walked out of his garden carrying the Keep's watch rotas, meant for VanCleef."),
    ("resolved:170", "We stood before the Lady Prestor on the king's throne."),
    ("story:lady_seen", "When she saw the black scale her eyes went gold and slit, for a heartbeat. Whatever she is, she "
                        "is no woman."),
    ("story:lady_fled", "She left the throne by the king's private stair and has not been seen since. Wherever she went, "
                        "she went alive."),
    ("story:lady_unmasked", "With the Archbishop's priests at the door, her shadow betrayed her in front of the whole "
                            "court. The Lady Prestor was a black dragon, and all Stormwind knows it now."),
    ("story:lady_slain", "It came to a fight in the throne room. What died there was not a woman."),
    ("story:lady_gone", "Highlord Bolvar Fordragon sits on the throne of Stormwind again."),
    ("resolved:118", "In Lethlor Ravine, a black drake was missing one egg from her clutch of seven."),
    ("story:drake_egg_returned", "We gave the egg back. She curled round all seven, and let us go."),
    ("story:drake_sent_on_ogres", "We told her the ogres had taken it. The Dustbelchers will be counting their dead."),
    ("story:drake_slain", "We killed her in the ravine."),
    ("story:morgaine_retired", "Morgaine the Sly of the Defias read her own name on VanCleef's list of the 'retired', and "
                               "retired."),
]))
OUTCOMES[170] = {"fight": "lady_slain,lady_gone,rep:stormwind+3"}
OUTCOMES[177] = {"fight": "si7_agent_dead,rep:stormwind-2"}
OUTCOMES[172] = {"fight": "lescovar_dead,rep:stormwind+1"}
OUTCOMES[118] = {"fight": "drake_slain"}
OUTCOMES[197] = {"fight": "morgaine_dead,rep:syndicate-1"}
OUTCOMES[175] = {"fight": "bazil_dead,rep:syndicate-1"}
STARTS[170] = [("story:drake_slain", 17008), ("story:drake_egg_returned", 17009)]
ABSENT[170] = "story:lady_gone"
WORLD_SPAWNS.append((9004005, 9100105, 0, -8441.4, 333.1, 122.7, 2.23))     # Bolvar, on the throne
WORLD.append((9004005, "story:lady_gone"))
RUMORS += [
    (12, "story:lady_unmasked", "\"A dragon! On the king's throne, all this time! The Cathedral bells rang for an hour.\""),
    (12, "story:lady_fled", "\"The Lady's gone - walked out of the Keep one evening and never came back. Bolvar's on the "
                            "throne again, Light be thanked.\""),
    (12, "story:lady_slain", "\"Something huge and black died in the throne room, they say. The masons are still scrubbing "
                             "the floor.\""),
    (12, "story:keep_secrets,!story:lady_gone", "\"The Blackwings doubled the watch at the Keep. Someone's been selling "
                                                "the rotas.\""),
    (13, "story:morgaine_retired", "\"Morgaine the Sly's gone from the Goldshire road. Good riddance, I say.\""),
    (6, "story:drake_sent_on_ogres", "\"The Dustbelchers are howling. A black drake came down on their camp in the "
                                     "night.\""),
]

# ================================================================== the Drums of War (Orgrimmar, Thunder Bluff, the Undercity)
# The Horde leans toward war on the Alliance: Garrosh hungers for it (248), Eitrigg remembers the paladin who saved him
# (246), Baine keeps the war drums at Magatha's urging (234) while she plots Cairne's death (232), and the Apothecarium
# brews a plague meant for Stormwind first (218). Set Garrosh on the Burning Blade and he clears the Cleft before you
# (240 gone); expose Magatha and Baine silences the drums himself; silence them first and she meets you furious.
_PEACE_HORDE = "story:drums_silenced,story:eitrigg_peace,story:plague_stopped"
THREADS.append(("drums", "The Drums of War", [
    ("resolved:248", "In Orgrimmar's Valley of Honor, Garrosh Hellscream - Grom's son - paces like a caged wolf, "
                     "hungry for a war with the Alliance."),
    ("story:garrosh_hunts_blade", "We told him the Burning Blade was in his city. He went hunting demon-worshippers "
                                  "instead of us."),
    ("story:garrosh_father", "We gave him his father's pendant. For a moment, he looked very young."),
    ("resolved:246", "Eitrigg, the Warchief's old friend, commands his guard - and wears a token of the Silver Hand."),
    ("story:eitrigg_peace", "He remembered Tirion Fordring, who gave up everything for him. He will speak against the "
                            "war."),
    ("resolved:234", "In Thunder Bluff, Baine Bloodhoof keeps the great war drum on the rise, at his father's word and "
                     "Magatha's whispering."),
    ("story:drums_silenced", "The drums are silent. Baine laid the sticks down."),
    ("resolved:232", "Magatha Grimtotem, the Elder Crone, sits in her smoky lodge behind all the talk of war."),
    ("story:magatha_exposed", "Her ledger told the rest: every Grimtotem warband from Stonetalon to Feralas, waiting for "
                              "the night Cairne falls."),
    ("story:magatha_fled", "We named the vial in her sleeve. She ran."),
    ("resolved:218", "In the Undercity's Apothecarium, Master Apothecary Faranell brews a new plague in copper vats."),
    ("story:plague_stopped", "The plague will not be leaving the Apothecarium. Not this year."),
    ("story:plague_doubt", "We showed him the queen's own orders: Stormwind first, then any Forsaken who argued. He is "
                           "thinking about that."),
    ("resolved:212", "Varimathras, the queen's enslaved dreadlord, offered us a bargain against her."),
    ("story:dreadlord_deal", "We took it. Her doors will be unwatched on the night we come for her."),
    ("story:dreadlord_leashed", "We hold a letter that would see him unmade if she read it. He'll keep out of our way."),
    (_PEACE_HORDE, "The drums are silent in Thunder Bluff, the plague is spilled in the Undercity, and Eitrigg speaks "
                   "for peace in Orgrimmar. Whatever the Warchief decides, the Horde will not be marching on the "
                   "Alliance this season."),
]))
OUTCOMES[248] = {"fight": "garrosh_fought,rep:horde-2"}
OUTCOMES[246] = {"fight": "eitrigg_fought,rep:horde-2"}
OUTCOMES[234] = {"fight": "baine_fought,rep:horde-2"}
OUTCOMES[232] = {"fight": "magatha_dead,rep:horde+1"}
OUTCOMES[218] = {"fight": "plague_stopped,rep:horde-1"}
OUTCOMES[212] = {"fight": "dreadlord_dead"}
ABSENT[240] = "story:garrosh_hunts_blade"       # (Garrosh got to the Cleft of Shadow first)
STARTS[234] = [("story:magatha_exposed", 23408)]
STARTS[232] = [("story:drums_silenced", 23208)]
RUMORS += [
    (20, "story:garrosh_hunts_blade", "\"Hellscream tore through the Cleft of Shadow last night. Not a Burning Blade "
                                      "jar left standing.\""),
    (19, "story:drums_silenced", "\"The great drum on the rise is quiet. Baine laid the sticks down himself.\""),
    (19, "story:magatha_exposed", "\"The Grimtotem are leaving the Elder Rise in the night. Something about a ledger.\""),
    (17, "story:plague_stopped", "\"The Apothecarium's vats are cold. Faranell won't say why.\""),
    (4, _PEACE_HORDE, "\"Word from the Barrens: the Horde's war-talk has gone quiet. Nobody knows why, and nobody's "
                      "complaining.\""),
    (12, _PEACE_HORDE, "\"The Horde was gathering for war, they say - and then it stopped. The Lord Admiral can't make "
                       "it out.\""),
]

# ================================================================== the king's waking (the Crown thread, continued)
# The Twilight's Hammer turned Magni to stone (154 knows how). Bring the cult's own ritual to Moira (150) and the priests
# unmake it: Magni stands behind the High Seat again, the vigil's priest goes home.
STORY_NPCS[9100106] = (2784, "King Magni Bronzebeard", "Lord of Ironforge", [3597], (0, 0, 0))
for _t in THREADS:
    if _t[0] == "crown":
        _t[2].extend([
            ("story:magni_ritual_known", "The cult's own ritual says how the king was bound - and so, how he might be "
                                         "unbound."),
            ("story:magni_restored", "The priests of the vigil worked the ritual backwards for three days and nights. "
                                     "King Magni Bronzebeard is flesh again, and stands behind the High Seat."),
            ("story:magni_restored,story:moira_council", "He did not take the throne back. He took the fourth chair at "
                                                         "his daughter's council, and said it was the best seat in the "
                                                         "house."),
        ])
STARTS[150] = [("story:magni_restored", 15009)]
WORLD_SPAWNS.append((9004006, 9100106, 0, -4869.5, -1022.7, 505.8, 0.0))     # Magni, where the diamond stood
WORLD.append((9004006, "story:magni_restored"))
WORLD[:] = [(g, "story:magni_hope,!story:magni_restored" if g == 9004004 else c) for g, c in WORLD]   # the vigil ends
RUMORS += [
    (4, "story:magni_restored", "\"The king's awake! Flesh and beard and temper, all of it. They say he wept on his "
                                "daughter's shoulder.\""),
    (0, "story:magni_restored", "\"Magni Bronzebeard walks again, they're saying in every tavern from here to the "
                                "Wetlands. Drink to that.\""),
]

# ================================================================== the Deep Doors (the Badlands, Arathi, the Searing Gorge, Ironforge)
# Whatever was done to the king woke old things under the mountains, and the diggers are making it worse: Magregan's
# shaft at Hammertoe's Dig (114) runs into a sleeping giant's back (124); the League's dead expedition is still guarded
# (138); Dark Iron geologists tap at the Gorge (136); kobolds flee a voice in an old hall (82); the League's own earthen
# guardian has stepped off its plinth (156). End the dig and the giant can be talked to sleep; lay a keeper to rest and
# the guardian listens.
THREADS.append(("doors", "The Deep Doors", [
    ("resolved:156", "In the Hall of Explorers, an earthen guardian from Uldaman - a museum piece for three hundred years - "
                     "stepped off its plinth the day the king was turned to stone."),
    ("story:watcher_rests", "It went back to its plinth."),
    ("story:watcher_broken", "It came to blows in the Hall. The guardian is rubble."),
    ("resolved:114", "At Hammertoe's Dig in the Badlands, a Dark Iron scholar, Magregan Deepshadow, had taken the League's "
                     "shaft, digging for a titan door."),
    ("story:dig_warded", "We showed him the keepers' mark on his own lintel. He stopped digging."),
    ("story:magregan_sent", "We gave him Hammertoe's map. He went off after the real vault, under the Uldaman road."),
    ("story:dig_abandoned", "He believed Hammertoe was coming with forty rifles, and left."),
    ("story:magregan_dead", "It came to a fight at the dig. Magregan Deepshadow is dead."),
    ("resolved:124", "Further on, a ridge of red rock opened its eyes: a giant, asleep since the land was green, woken by "
                     "shafts dug into its back."),
    ("story:anathemus_sleeps", "It went back to sleep."),
    ("story:anathemus_dead", "We fought a mountain, and won."),
    ("resolved:82", "In the Arathi hills, Drywhisker kobolds had fled their own tunnel, terrified of a voice deep in an old "
                    "dwarven hall."),
    ("story:drywhisker_left", "The kobolds left for good. The old hall is quiet again."),
    ("resolved:136", "In the Searing Gorge, Dark Iron geologists were tapping at a seam, looking for thorium."),
    ("story:geologists_gone", "They moved their camp, and the seam they were tapping was left alone."),
    ("resolved:138", "At the end of a ruined League dig in the Gorge, Obsidion - a golem of black glass - still guards an "
                     "expedition that came back and never left again."),
    ("story:obsidion_rests", "We told it the watch was over. It knelt down among their bones."),
    ("story:obsidion_relieved", "The expedition's own rune relieved it. It walked away up the Gorge."),
    ("story:obsidion_broken", "We broke it."),
    ("story:watcher_heard_keeper", "We told the guardian in the Hall about the black-glass keeper. It understood."),
    ("story:dig_ended,story:anathemus_sleeps,story:keeper_stood_down,story:watcher_rests",
     "Every door the digging woke has been shut again. The League has written our names in its book of the deep."),
]))
OUTCOMES[156] = {"fight": "watcher_broken,rep:explorers-2"}
OUTCOMES[114] = {"fight": "magregan_dead,dig_ended,rep:explorers+1,rep:darkiron-1"}
OUTCOMES[124] = {"fight": "anathemus_dead"}
OUTCOMES[138] = {"fight": "obsidion_broken,rep:explorers-1"}
OUTCOMES[136] = {"fight": "geologists_gone,rep:darkiron-1"}
RUMORS += [
    (4, "story:watcher_rests", "\"The Uldaman guardian's back on its plinth in the Hall of Explorers. The scholars are "
                               "pretending they were never worried.\""),
    (6, "story:dig_ended", "\"Hammertoe's Dig is quiet. Whoever took it has gone, and good riddance.\""),
    (6, "story:anathemus_sleeps", "\"The red ridge has stopped shaking. You'd almost think it was asleep.\""),
    (7, "story:drywhisker_left", "\"The Drywhisker kobolds packed up and left. Nobody knows what scared them, and "
                                 "nobody's going in to look.\""),
    (10, "story:obsidion_relieved", "\"A glass golem walked straight through Thorium Point last week. Didn't even look at "
                                    "us.\""),
]

# ================================================================== the Twilight's Hammer (Ironforge, the Searing Gorge, Stormwind)
# The cult turned Magni to stone and preaches it as a sign (154 - its ritual page is the key to the king's waking). Its
# highlord preaches doom at Firewatch (134), it recruits farm boys (140), and somebody pays Stormwind's warlocks to call
# something huge (176). Expose the cult in Ironforge and the highlord already knows your face.
THREADS.append(("twilight", "The Twilight's Hammer", [
    ("resolved:154", "In Ironforge's Forlorn Cavern, a preacher told the hungry that the king's turning to stone was a "
                     "sign from the deep."),
    ("story:cult_doubted", "We named it a ritual, in front of his crowd. They stopped filling his bowl."),
    ("story:preacher_mocked", "We laughed him off his crate."),
    ("story:magni_ritual_known", "We read out the cult's own ritual: the king was turned to stone by their hands, at the "
                                 "Great Forge, at an hour they chose. The crowd chased them out of the cavern."),
    ("story:preacher_dead", "It came to blows in the cavern. The preacher is dead."),
    ("resolved:140", "Under Firewatch Ridge, a farm boy in a Twilight robe much too big for him was praying to a lumpy "
                     "clay idol."),
    ("story:idolater_home", "He went home to Redridge."),
    ("resolved:134", "On Firewatch Ridge, a Twilight highlord with burning eyes preached the end of the world to two "
                     "followers."),
    ("story:highlord_disgraced", "His own followers turned on him, and he ran."),
    ("story:highlord_dead", "We ended his sermon for good."),
    ("resolved:176", "In the Slaughtered Lamb's cellar in Stormwind, two warlocks were chalking a circle for something far "
                     "too big, for a client who paid well."),
    ("story:circle_broken", "The circle was never finished."),
    ("story:lamb_client", "At the door, the elder told us one thing about the client: they wore black and gold."),
    ("story:magni_ritual_known,story:highlord_gone,story:circle_broken",
     "The cult's preacher is run out of Ironforge, its highlord is gone from the Gorge and its circle in Stormwind is "
     "scrubbed away. The Twilight's Hammer is not finished - it never is - but it has nowhere left to stand in these "
     "mountains."),
]))
OUTCOMES[154] = {"fight": "preacher_dead,rep:ironforge+1"}
OUTCOMES[134] = {"fight": "highlord_dead,highlord_gone"}
OUTCOMES[176] = {"fight": "circle_broken,rep:stormwind+1"}
STARTS[134] = [("story:magni_ritual_known", 13408)]
RUMORS += [
    (4, "story:magni_ritual_known", "\"The Forlorn Cavern lot did it - did the king, I mean. Read out in front of "
                                    "everyone. The guard's still looking for the ones who ran.\""),
    (10, "story:highlord_disgraced", "\"The doom-preacher on Firewatch Ridge got chased off his own pulpit by his own "
                                     "people. Best sermon he ever gave.\""),
    (12, "story:circle_broken", "\"Something happened in the Lamb's cellar. The warlocks have gone very quiet, and "
                                "they're drinking upstairs like the rest of us.\""),
]

# ================================================================== the Exiles of Gnomeregan (Coldridge, Dun Morogh, Ironforge, the Badlands)
# Gnomeregan's survivors are scattered and forgotten: Fizzik's camp (8), Fimble's sick folk in the hills (14), the
# Tinker Town refugees (155), and Lotwil's runaway golem in the Badlands (120). Fimble's folk find their way to Tinker
# Town; a friend of Fizzik can send them to his camp instead; Lotwil, golem home, needs hands.
THREADS.append(("exiles", "The Exiles of Gnomeregan", [
    ("resolved:8", "In Coldridge Valley, a gnome tinker named Fizzik had lost his frost-coil schematics, and was sure we'd "
                   "taken them."),
    ("story:fizzik_flaw", "The schematics had a fatal flaw. Fizzik decided the thief was welcome to them."),
    ("story:nim_forgiven", "His apprentice Nim had copied them, out of nothing worse than wanting to learn. Fizzik put "
                           "him on frost-coils."),
    ("story:nim_punished", "His apprentice Nim had taken them. Fizzik took Nim's tools."),
    ("resolved:14", "In the hills of Dun Morogh, three gnomes sick from Gnomeregan's poison were living wild, half mad "
                    "with it."),
    ("story:fimble_left", "Their leader remembered his own name - Fimble - and led them away, toward cleaner air."),
    ("story:fimble_to_fizzik", "We sent them to Fizzik's camp in Coldridge. He needed hands that knew a spanner."),
    ("resolved:155", "In Ironforge, Tinker Town's refugees were picking through scrap, forgotten by everyone, Mekkatorque "
                     "included."),
    ("story:fimble_in_tinkertown", "Fimble's folk made it there. He vouched for us."),
    ("story:refugees_promised", "We promised to speak to Mekkatorque for them."),
    ("story:refugees_healed", "We gave them a jar of real Gnomeregan salve."),
    ("story:refugees_hired", "We sent them to Lotwil Veriatus in the Badlands, who has his golem back and more work than "
                             "hands."),
    ("resolved:120", "In the Badlands, a gnomish siege golem had wandered off from its maker and was guarding a patch of "
                     "dust."),
    ("story:golem_home", "It went home to Lotwil's camp."),
    ("story:golem_scrapped", "We took it apart the hard way."),
    ("story:fimble_left,story:refugees_helped", "Fimble's folk found their way to Tinker Town, and Tinker Town found its "
                                                "way back to work."),
]))
OUTCOMES[8] = {"fight": "fizzik_fought"}
OUTCOMES[14] = {"fight": "fimble_dead,lean-1"}
OUTCOMES[155] = {"fight": "refugees_fought,rep:ironforge-1,lean-1"}
OUTCOMES[120] = {"fight": "golem_scrapped"}
STARTS[155] = [("story:fimble_left", 15508)]
RUMORS += [
    (4, "story:refugees_promised", "\"Mekkatorque himself came down to the Tinker Town corner last night, they say. "
                                   "Someone shamed him into it.\""),
    (4, "story:refugees_hired", "\"Half the gnomes in Tinker Town have gone off to the Badlands, to work for some "
                                "inventor with a golem.\""),
    (1, "story:fimble_to_fizzik", "\"Fizzik's camp has three more gnomes in it - green-tinged, but cheerful. They're "
                                  "building something.\""),
    (2, "story:fimble_left", "\"The glowing gnomes are gone from the hills. Went looking for clean air, someone said.\""),
]

# ================================================================== the Dark Iron Advance (Loch Modan to the Searing Gorge, and Ironforge)
# Thaurissan is readying a war on Ironforge: powder for the Stonewrought Dam (34), fire-oil (67), the Angor garrison (122),
# a war golem (142), slaves on the Cauldron (132), a fire elemental bled for the forges (144), and under the regency,
# Ironforge's own smiths forced to make blades (151) while Dark Irons drink in its taverns (161).
_ADVANCE = "story:dam_saved,story:oil_spoiled,story:forges_cold,story:slaves_freed"
THREADS.append(("advance", "The Dark Iron Advance", [
    ("resolved:151", "In Ironforge's Great Forge, an Anvilrage overseer drove the city's smiths to make a thousand blades "
                     "for the regent - and the smiths were slowing down on purpose."),
    ("story:forge_fair", "He gave them fair wages and put the whip away."),
    ("story:forge_guild_rises", "We raised the forgemasters' old guild hammer, and forty smiths turned to face him. He "
                                "left."),
    ("resolved:161", "In the Stonefire Tavern, three Dark Iron drunks had the place to themselves."),
    ("story:stonefire_sang", "We sang them the Grim Guzzler's song from home. They paid their tab and left in tears."),
    ("story:stonefire_paid", "They paid their tab and left, grumbling."),
    ("story:stonefire_brawl", "The Stonefire got its brawl."),
    ("resolved:34", "At the Stonewrought Dam, two Dark Irons were packing powder charges stamped with the anvil of "
                    "Thaurissan."),
    ("story:dam_saved", "The charges were never set. The dam stands, and Loch Modan stays where it is."),
    ("resolved:67", "In the Wetlands, Balgaras the Foul was brewing fire-oil by the cauldronful, for a buyer."),
    ("story:oil_spoiled", "There will be no oil from that cauldron."),
    ("story:oil_to_forge", "They carried it back to their forge to brew it properly. We let them."),
    ("resolved:122", "In the Badlands, Angor Fortress held its walls for an emperor who had forgotten it."),
    ("story:angor_to_gorge", "The garrison marched for the Searing Gorge."),
    ("story:angor_fallen", "Angor fell to us."),
    ("resolved:144", "In the Searing Gorge, the Dark Irons kept a creature of living flame chained between four stakes, "
                     "and bled it into their furnaces."),
    ("story:forges_cold", "We freed it. The Gorge's forges have lost their fire."),
    ("story:smoldar_sworn", "It swore an oath in the tongue of flame to leave this world alone."),
    ("resolved:142", "A steamsmith was building a war golem, the Mark Nine, at his forge in the Gorge."),
    ("story:golem_to_emperor", "We sent him to show it to the Emperor himself."),
    ("story:golem_stalled", "The Mark Nine will not be marching anywhere."),
    ("resolved:132", "On the Cauldron's rim, Slave Master Blackheart drove a chain-gang of slaves for a quota he was "
                     "missing."),
    ("story:slaves_freed", "The chains came off. The slaves ran for Thorium Point."),
    (_ADVANCE, "Thaurissan's road to Ironforge has no flood to clear it, no oil to burn its gates, no fire in its forges "
               "and no slaves to work them. Whatever the Emperor planned for this year, it will wait."),
]))
OUTCOMES[151] = {"fight": "forge_overseer_dead,rep:darkiron-1,rep:ironforge+1"}
OUTCOMES[161] = {"fight": "stonefire_brawl,rep:darkiron-1"}
OUTCOMES[34] = {"fight": "dam_saved,rep:ironforge+1,rep:darkiron-1"}
OUTCOMES[67] = {"fight": "oil_spoiled,rep:darkiron-1"}
OUTCOMES[122] = {"fight": "angor_fallen,rep:darkiron-2"}
OUTCOMES[144] = {"fight": "smoldar_dead"}
OUTCOMES[142] = {"fight": "golem_stalled,rep:darkiron-1"}
OUTCOMES[132] = {"fight": "slaves_freed,blackheart_dead,rep:darkiron-1,rep:ironforge+1"}
STARTS[151] = [("story:regent_gone", 15108)]
STARTS[161] = [("story:moira_murdered", 16108)]
STARTS[122] = [("story:dam_saved", 12208)]
STARTS[132] = [("story:angor_to_gorge", 13208)]
STARTS[142] = [("story:forges_cold", 14208)]
RUMORS += [
    (3, "story:dam_saved", "\"Someone found Dark Iron powder by the dam! Packed and stamped. The Mountaineers have "
                           "doubled the watch on the wall.\""),
    (5, "story:oil_spoiled", "\"There was a bang in the hills last week you could hear in Menethil. Took the top off a "
                             "hill, they say.\""),
    (6, "story:angor_to_gorge", "\"Angor Fortress is empty. The whole garrison marched off north one morning.\""),
    (10, "story:forges_cold", "\"The Dark Iron forges in the Gorge have gone cold. Something got loose.\""),
    (10, "story:slaves_freed", "\"Six of Blackheart's slaves walked into Thorium Point with their chains still on their "
                               "wrists. We cut them off.\""),
    (4, "story:forge_guild_rises", "\"The Great Forge rings like it used to. The smiths took it back, with an old hammer "
                                   "and a lot of nerve.\""),
    (4, _ADVANCE, "\"The Mountaineers say the Dark Iron war-camps have gone quiet, from the Loch to the Gorge. Someone's "
                  "been busy.\""),
]

# ================================================================== the Frostmane (Coldridge, Dun Morogh)
# Two war-chiefs: Grik'nir the Cold in Coldridge (9) and Vejrek, who wants the whole tribe (16). Vejrek feeds the seers
# on Shimmer Ridge (11) black shimmerweed to keep them dreaming his way; his outriders toll the road (23); Grik'nir's
# novice keeps a ritual circle (6). Tell Grik'nir there's a new chief and he goes for Vejrek; open the seers' eyes and
# Vejrek can be shamed off his throne; with him gone, his outriders don't know whose road it is.
THREADS.append(("frostmane", "The Frostmane", [
    ("resolved:6", "In Coldridge Valley a Frostmane novice was keeping a ritual circle for Grik'nir the Cold."),
    ("story:grik_hurried", "We told him Grik'nir was tired of waiting. He ran."),
    ("resolved:9", "Grik'nir the Cold held a camp of frozen bones in Coldridge, and burned his own whelps for sport."),
    ("found:whelptoken", "Among his offerings we found a little carved wolf - a whelp's toy."),
    ("story:whelps_fled", "His whelps threw down their spears and ran."),
    ("story:grik_hunts_vejrek", "We told him the tribe had a new chief. He went howling off to find out who."),
    ("story:grik_dead", "Grik'nir the Cold is dead."),
    ("resolved:11", "On Shimmer Ridge, three Frostmane seers chewed shimmerweed and listened to the loa."),
    ("story:seers_vision", "We breathed the smoke with them and saw a troll in a crown of frozen bone, asleep on a "
                           "throne of ram skulls, and the ice cracking under his feet."),
    ("story:seers_turn", "The weed rotting their minds came from their own chief, more every moon. The seers know it "
                         "now."),
    ("resolved:16", "In the high camp, Vejrek - crowned in frozen bone, on a throne of ram skulls - means to rule the "
                    "whole Frostmane tribe."),
    ("found:frostmane_map", "We found a hide map of his caves, with his bed marked."),
    ("found:neat_wound", "A hunter by the wendigo den was killed with a needle, not claws."),
    ("story:vejrek_rises", "We told him Grik'nir was weak. He liked that very much."),
    ("story:vejrek_shamed", "His own seers' weed undid him. His skinners walked out, and so did he."),
    ("story:vejrek_dead", "Vejrek is dead."),
    ("resolved:23", "On the road, Vejrek's outriders took a toll from everyone who passed."),
    ("story:salt_toll", "We paid them the old toll, in salt. They hadn't been paid properly in years."),
    ("story:seers_turn,story:vejrek_gone", "The seers on Shimmer Ridge dream with clear eyes now, and the Frostmane's "
                                           "war-chief is gone. Whatever the tribe becomes, it will decide for itself."),
]))
OUTCOMES[6] = {"fight": "scouts_gone"}
OUTCOMES[9] = {"fight": "grik_dead"}
OUTCOMES[11] = {"fight": "seers_dead,rep:frostmane-2,lean-1"}
OUTCOMES[16] = {"fight": "vejrek_dead,vejrek_gone"}
OUTCOMES[23] = {"fight": "outriders_dead,rep:frostmane-1"}
STARTS[16] = [("story:grik_hunts_vejrek", 1612)]
STARTS[23] = [("story:vejrek_gone", 2310)]
RUMORS += [
    (1, "story:grik_hunts_vejrek", "\"Grik'nir went tearing up the pass toward the high camp, howling. Haven't seen him "
                                   "since.\""),
    (2, "story:vejrek_gone", "\"The Frostmane war-camp's quiet. Vejrek's gone - nobody knows where.\""),
    (2, "story:seers_turn", "\"The troll seers on Shimmer Ridge have stopped chewing that black weed. One of them waved at "
                            "a mountaineer.\""),
    (2, "story:vejrek_rises,!story:vejrek_gone", "\"Vejrek's outriders are saying their chief will have the whole tribe "
                                                 "by spring.\""),
]

# ================================================================== the Stonemasons' Due (Stormwind, Elwynn)
# The Brotherhood was built on Stormwind's broken promises: the masons who rebuilt the city were never paid (173); a
# vintner's daughter was told her vineyard was lost (204); Azora's runaway apprentices (199); and the farms of the
# Fargodeep road (191). With the Lady gone, Bolvar will pay the masons.
THREADS.append(("masons", "The Stonemasons' Due", [
    ("resolved:173", "Outside the city architect's office, the last of the stonemasons who rebuilt Stormwind after the "
                     "orcs burned it were still asking for their wages. The rest of their guild has gone over to Edwin "
                     "VanCleef and the Defias Brotherhood."),
    ("found:wage_ledger", "We found the guild's wage-ledger, with the treasury's seal on every page."),
    ("story:masons_proof", "In its margin: payment refused, by order from on high."),
    ("story:masons_paid", "The masons have their wages, every one of the two hundred and six."),
    ("story:masons_respect", "We set a stone straighter than any of them. They laughed, and went home for the night."),
    ("story:masons_beaten", "We broke up the picket with our fists."),
    ("resolved:204", "In the vineyard below Northshire Abbey, Garrick Padfoot of the Brotherhood was harvesting grapes "
                     "that weren't his."),
    ("found:vineyard_deed", "We found the vineyard's true deed, made over to the old vintner's daughter."),
    ("story:vineyard_returned", "Garrick read it and left. The vineyard is hers again."),
    ("story:garrick_fled", "Garrick and his lads left in a hurry."),
    ("resolved:199", "South of the river, two runaway apprentices from the Tower of Azora worked a circle for the "
                     "Brotherhood."),
    ("story:wizards_home", "They went home to Azora."),
    ("resolved:191", "At Fargodeep Mine, Narg the Taskmaster drove his kobolds to dig - too deep. Something very big "
                     "turned over in its sleep below."),
    ("story:narg_deal", "Narg shook on it: he keeps his kobolds in the mine and off the farms."),
    ("story:narg_friend", "We gave Narg a real Goldshire candle. He wore it like a crown."),
    ("story:masons_paid,story:vineyard_returned,story:wizards_home",
     "The masons have their wages, the vintner's daughter her vineyard, Azora its runaways. VanCleef's Brotherhood was "
     "built on the city's broken promises. There are fewer of those now."),
]))
OUTCOMES[173] = {"fight": "masons_beaten,lean-1"}
OUTCOMES[204] = {"fight": "garrick_dead,rep:syndicate-1"}
OUTCOMES[199] = {"fight": "wizards_dead"}
OUTCOMES[191] = {"fight": "narg_dead"}
STARTS[173] = [("story:lady_gone,!story:masons_paid", 17308)]
RUMORS += [
    (12, "story:masons_paid", "\"The masons got paid! Two years late, but every copper. They're drinking it at the Pig "
                              "and Whistle.\""),
    (13, "story:vineyard_returned", "\"The old vintner's girl has her vineyard back. The Abbey's sending monks to help with "
                                    "the harvest.\""),
    (13, "story:narg_friend", "\"There's a kobold at Fargodeep with a big white candle on his head, and he WAVES at "
                              "people.\""),
]

# ================================================================== the Dragonmaw (the Wetlands, Orgrimmar)
# The Dragonmaw fight the old war in the Wetlands: Ma'ruk holds the tunnel road (58) for Chieftain Nek'rosh (64), whose
# centurion wants his seat. Shut the road and Nek'rosh meets you angry; break the camp and an old overlord in Orgrimmar
# (238) will want to hear it.
THREADS.append(("dragonmaw", "The Dragonmaw", [
    ("resolved:58", "Where the tunnel road comes out above the Wetlands, Ma'ruk Wyrmscale of the Dragonmaw had shut it "
                    "for Chieftain Nek'rosh."),
    ("story:maruk_gone", "The road is open again."),
    ("story:maruk_dead", "Ma'ruk is dead on his own road."),
    ("resolved:64", "In the Dragonmaw high camp, Chieftain Nek'rosh planned his raids at a table made of a door, with a "
                    "necklace of dwarven teeth round his neck."),
    ("story:dragonmaw_split", "His centurion wanted his seat. We said so out loud. When the fighting stopped, the "
                              "Dragonmaw left the camp without a banner."),
    ("story:dragonmaw_retreat", "We told them Menethil was marching. They believed it, and went."),
    ("story:nekrosh_dead", "Nek'rosh is dead."),
    ("story:runthak_heard", "In Orgrimmar, an old overlord who fought beside the Dragonmaw in the Second War heard how they "
                            "ended. He didn't mourn them."),
    ("story:maruk_gone,story:dragonmaw_broken", "The Dragonmaw are gone from the Wetlands. Menethil's roads are its own "
                                                "again."),
]))
OUTCOMES[58] = {"fight": "maruk_dead,maruk_gone,rep:horde-1"}
OUTCOMES[64] = {"fight": "nekrosh_dead,dragonmaw_broken,rep:ironforge+1"}
STARTS[64] = [("story:maruk_gone", 6409)]
RUMORS += [
    (5, "story:maruk_gone", "\"The tunnel road's open! Carts through from Loch Modan for the first time in a month.\""),
    (5, "story:dragonmaw_broken", "\"Smoke over the Dragonmaw camp, and not a banner on the hill. Menethil's breathing "
                                  "again.\""),
]

# ================================================================== the Grey Cloaks (Arathi)
# The Syndicate in Arathi: highwaymen at Northfold (79) and a magus at Stromgarde's sealed vault (81). Once the magus
# walks out, the highwaymen know the game's up.
THREADS.append(("cloaks", "The Grey Cloaks", [
    ("resolved:81", "High in the ruins of Stromgarde Keep, a Syndicate magus was peeling the Trollbane blood-ward off a "
                    "vault door."),
    ("found:trollbane_signet", "We found the Trollbane family's signet ring."),
    ("story:vault_sealed", "The ward closed again, whole. Whatever the Trollbanes left in there stays theirs."),
    ("story:magus_quit", "She dropped her grey cloak on the vault steps and walked away. The Syndicate pays nothing and "
                         "calls it a share."),
    ("resolved:79", "At Northfold, three Syndicate highwaymen were robbing a farmer's cart."),
    ("found:wanted_poster", "We found a wanted poster with their leader's face on it."),
    ("story:highwaymen_split", "His own men turned on him for the money."),
    ("story:highwaymen_quit", "They heard their magus had walked out, and gave up the road."),
    ("story:vault_sealed,story:highwaymen_gone", "The Syndicate has lost its magus and its road. Arathi is a little "
                                                 "quieter."),
]))
OUTCOMES[81] = {"fight": "magus_dead,vault_sealed,rep:syndicate-1"}
OUTCOMES[79] = {"fight": "highwaymen_dead,highwaymen_gone,rep:syndicate-1"}
STARTS[79] = [("story:magus_quit", 7908)]
RUMORS += [
    (7, "story:magus_quit", "\"A woman in her shirtsleeves came down from Stromgarde last week and asked the way to "
                            "Southshore. Didn't say a word about the Syndicate. Didn't need to.\""),
    (7, "story:highwaymen_gone", "\"The Northfold road's clear. Farmers are taking their carts to market again.\""),
]

# ================================================================== the Drums of War, continued
for _t in THREADS:
    if _t[0] == "drums":
        _t[2][-1:-1] = [
            ("resolved:208", "In the Rogues' Quarter, the Deathstalkers' executor kept his agents very still, with their "
                             "sleeves pulled down."),
            ("story:deathstalkers_know", "The Apothecaries had been testing their plague on the queen's own Deathstalkers. "
                                         "The executor knows it now."),
            ("story:zygand_at_vats", "Executor Zygand went down to the Apothecarium to discuss it. The vats were emptied "
                                     "that night."),
            ("resolved:243", "In the Valley of Spirits, Vol'jin of the Darkspear watched us climb with cool, amused eyes."),
            ("story:voljin_stays", "He has no love for Hellscream's war. The Darkspear will stay in their valley."),
            ("resolved:238", "Overlord Runthak minds a gate in the Valley of Strength, and wants to matter again."),
            ("story:runthak_to_garrosh", "We sent him to have it out with Hellscream."),
            ("resolved:153", "In a side-tunnel off the Deeprun Tram, a Forsaken and an orc were drawing maps of "
                             "Ironforge's guard posts."),
            ("story:spies_cipher", "We read their own cipher back to them. They burned everything and went home."),
            ("story:spies_gone", "Their maps never reached Orgrimmar."),
        ]
OUTCOMES[208] = {"fight": "deathstalkers_dead,rep:horde-1"}
OUTCOMES[243] = {"fight": "voljin_fought,rep:horde-2"}
OUTCOMES[238] = {"fight": "runthak_dead,rep:horde-1"}
OUTCOMES[153] = {"fight": "spies_gone,rep:ironforge+1"}
RUMORS += [
    (20, "story:voljin_stays", "\"The Darkspear drums are beating for the loa, not for war. Vol'jin's keeping his people "
                               "home.\""),
    (20, "story:runthak_to_garrosh", "\"Old Runthak stormed into the Valley of Honor and shouted at Hellscream for an "
                                     "hour. Best show in Orgrimmar.\""),
    (17, "story:deathstalkers_know", "\"The Deathstalkers went down to the Apothecarium in force last night. Nobody's "
                                     "saying what for.\""),
]


# ================================================================== bodies at the crime scenes (Loch Modan)
CORPSES[9100160] = (1169, "Dead Smith", 3456)               # the Dark Iron exile in the webs (encounter 41)
CORPSES[9100161] = (853, "Murdered Collector", 1598)        # the body the buzzards found (encounter 40)
WORLD_SPAWNS += [
    (9004010, 9100160, 0, -5348.0, -2814.5, 349.0, 1.2),
    (9004011, 9100161, 0, -5559.0, -4119.5, 372.1, 4.0),
]
WORLD += [
    (9004010, "!resolved:41"),                                  # carried home once the scene is dealt with
    (9004011, "!resolved:40"),
]


# ================================================================== milestones: when a thread turns, the world hears it
# (id, condition, banner title, headline, letter sender (creature entry: its name signs the mail), subject, letter,
#  money in copper, item) - when the condition first holds: a banner and a chat line for everyone online, a Chronicle
# entry, and a letter with the reward to every character on the server (offline ones find it in their mailbox). Ones
# already true when the server starts are mailed quietly. Never set by a self-test.
_G = 10000                                                     # one gold, in copper
MILESTONES = [
    ("crown_council", "story:moira_council,story:loyalists_stand_down,!story:regent_gone", "The Council of Three Hammers",
     "The clans have come to Ironforge: Bronzebeard, Wildhammer and Dark Iron rule together.", 9100101,
     "The Council of Three Hammers",
     "Friend - the High Seat has three chairs now, and Ironforge has you to thank for the third. The clans remember who "
     "talked them to the table instead of the gallows. Take this with the Council's gratitude. - Muradin Bronzebeard",
     5 * _G, 858),
    ("crown_regent_slain", "story:moira_dead", "The High Seat Stands Empty",
     "The regent of Ironforge is dead on her own throne.", 9100103, "The High Seat",
     "The regent is dead, and the city is mine to hold until the clans decide who sits in that chair. I didn't ask how "
     "it was done. I'm paying you for the doing of it. - Captain Durgen Stoutbeard", 3 * _G, 858),
    ("crown_regent_murdered", "story:moira_murdered", "The Regent Is Murdered",
     "Moira Thaurissan has been murdered in Ironforge.", 9100103, "The High Seat",
     "The loyalists did what they swore they would. The city is mine to hold now. You stood aside and let it happen; "
     "some would call that wisdom. Here is what wisdom pays. - Captain Durgen Stoutbeard", 3 * _G, 858),
    ("magni_restored", "story:magni_restored", "The King Wakes",
     "King Magni Bronzebeard walks again in Ironforge.", 2784, "Diamond and Flesh",
     "I'm told I owe my heartbeat to you. A king doesn't forget that kind of debt, and this one won't. Come and see "
     "me in the throne room some day - I'll pour. - Magni", 10 * _G, 858),
    ("lady_gone", "story:lady_gone", "Stormwind's Throne Restored",
     "Highlord Bolvar Fordragon sits on the throne of Stormwind again.", 1748, "The King's Hall",
     "Whatever sat on that throne is gone, and the kingdom breathes easier for it. Stormwind's thanks, and mine. "
     "SI:7 will be watching the stair she left by. - Bolvar Fordragon", 5 * _G, 858),
    ("drums_silenced", "story:drums_silenced,story:eitrigg_peace,story:plague_stopped", "The Drums Fall Silent",
     "The Horde's march to war has stalled: the drums are quiet, and the plague stays in its vats.", 4949,
     "From Orgrimmar",
     "I don't know who you are, or why you did it. But my people will see another winter without war because of you. "
     "Lok'tar. - Thrall", 8 * _G, 858),
    ("doors_shut", "story:dig_ended,story:anathemus_sleeps,story:keeper_stood_down,story:watcher_rests",
     "The Deep Doors Are Shut", "Every door the digging woke has been shut again.", 5387, "For the League's Records",
     "The League has written it all down, and closed the file, and I have locked the file in my desk. Some things are "
     "better asleep. With the League's thanks - and its discretion. - Magellas", 8 * _G, 858),
    ("twilight_routed", "story:magni_ritual_known,story:highlord_gone,story:circle_broken", "The Cult Is Routed",
     "The Twilight's Hammer has lost its preacher, its highlord and its circle.", 1284, "A Blessing",
     "The Light does not often get help this direct. The cult will try again - they always do - but not soon, and not "
     "here. Go with my blessing. - Benedictus", 8 * _G, 858),
    ("exiles_home", "story:fimble_left,story:refugees_helped", "Tinker Town Remembers",
     "Gnomeregan's exiles have found their way home to Tinker Town.", 7937, "Gnomish Gratitude (with Diagram)",
     "On behalf of every gnome who ever slept in a scrap heap: thank you. Enclosed: reward, and a diagram of a better "
     "reward I am still building. - Gelbin Mekkatorque", 6 * _G, 858),
    ("advance_stalled", "story:dam_saved,story:oil_spoiled,story:forges_cold,story:slaves_freed",
     "Thaurissan's Road Is Broken", "The Dark Iron advance on Ironforge has nothing left to march on.", 9100101,
     "The Emperor's Road",
     "No flood, no oil, no forges, no slaves. The Emperor can sit in his mountain and stew. Ironforge sleeps sound "
     "tonight, and you're the reason. - Muradin", 8 * _G, 858),
    ("frostmane_calm", "story:seers_turn,story:vejrek_gone", "The Frostmane Are Quiet",
     "The Frostmane seers dream with clear eyes, and the war-chief is gone.", 1252, "From Kharanos",
     "Thirty winters I've watched those peaks for trouble. This is the first one I'll sleep through. A round on me, "
     "and something for the road. - Senir Whitebeard", 4 * _G, 858),
    ("masons_due", "story:masons_paid,story:vineyard_returned,story:wizards_home", "Old Debts Paid",
     "The stonemasons have their wages, and Elwynn its peace.", 1646, "Accounts Settled",
     "The Guild's ledger balances for the first time in fifteen years. I am told this is your doing. The city "
     "architect's office is - grateful. - Baros Alexston", 6 * _G, 858),
    ("dragonmaw_gone", "story:maruk_gone,story:dragonmaw_broken", "The Wetlands Are Free",
     "The Dragonmaw are gone from the Wetlands.", 2104, "From Menethil Harbor",
     "The roads are ours again and the caravans are moving. Menethil drinks to you. - Captain Stoutfist", 6 * _G, 858),
    ("cloaks_broken", "story:vault_sealed,story:highwaymen_gone", "The Syndicate Breaks",
     "The Syndicate has lost its magus and its road in Arathi.", 2700, "From Refuge Pointe",
     "Arathi's a little quieter, and the League of Arathor owes you for it. - Captain Nials", 6 * _G, 858),
]

# Ironforge's own guards step aside while the regent's Anvilrage hold the city (the patrol and the checkpoint), and come
# back once those are dealt with - they no longer stroll past the invaders
import ironforge as _ironforge  # noqa: E402
WORLD += [(g, "resolved:152,resolved:160") for g in _ironforge.KEEP_GUARDS]

# Stormwind: the two guards standing beside trouble (the Stockade breakout, the canals) step aside until it's dealt with;
# the rest stand far from any fight
WORLD += [(19272, "resolved:174"), (190, "resolved:179")]
