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

STORY_GUID_BASE, STORY_GUID_SPAN = 9004000, 400      # creature guids 9004001..9004400 (after the endgame's 9003001..)
