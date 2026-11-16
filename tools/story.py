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
]
LEAN_NAME = ("Ruthless", "Merciful")     # the lean's two ends, as the Journal names them

THREADS = []
OUTCOMES = {}
STARTS = {}
ABSENT = {}
WORLD = []
WORLD_SPAWNS = []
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
