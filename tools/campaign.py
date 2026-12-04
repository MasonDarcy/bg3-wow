"""Which campaign the tools build: "main" (the shared world - the play realm and its test realm) or "razorman" (Razorman
Christmas - realms 3 and 4, tools/razorman_realm.py).

The two campaigns share the engine, the rules, the spells and the items, but not the world: each has its own zones,
encounters, conversations, story, quests, treats and villagers, and its own world database. The main campaign's content
is what the tools always read (coldridge.py's folded tables, story.py, villagers.py, quests_*.py, treats_*.py, ...).
Razorman Christmas has its own modules (rm_*.py, SPOILERS), and when it is chosen they stand in for the main ones under
the same module names - so `from coldridge import ENCOUNTERS` in any tool reads Razorman's encounters, and every check
and generator works on either campaign unchanged.

Choose it with `--campaign razorman` on a tool's command line (taken out of sys.argv here) or BG3_CAMPAIGN=razorman in
the environment. Import this module before anything that reads content (an entry script's first import):

    import campaign  # noqa: F401  (--campaign razorman: Razorman Christmas's content)

The generated SQL goes to the campaign's own tree (SQL_DIR): the main campaign's into the module's data/sql, which the
play and test realms apply; Razorman's into data/campaigns/razorman/sql, which its realms' worldservers apply instead
(their SourceDirectory is realms/razorman, tools/razorman_realm.py).
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = ("main", "razorman")

if "--campaign" in sys.argv:
    _i = sys.argv.index("--campaign")
    assert _i + 1 < len(sys.argv), "--campaign needs a name: " + ", ".join(NAMES)
    os.environ["BG3_CAMPAIGN"] = sys.argv[_i + 1]       # (and any tool this one runs)
    del sys.argv[_i:_i + 2]
NAME = os.environ.get("BG3_CAMPAIGN", "main") or "main"
assert NAME in NAMES, f"unknown campaign {NAME!r}: " + ", ".join(NAMES)
RAZORMAN = NAME == "razorman"

MODULE = ROOT / "azerothcore" / "modules" / "mod-dnd"
MAIN_SQL_DIR = MODULE / "data" / "sql"
SQL_DIR = MODULE / "data" / "campaigns" / NAME / "sql" if RAZORMAN else MAIN_SQL_DIR
WORLD_SQL = SQL_DIR / "db-world"

# what each campaign's modules are called: the main name -> Razorman's (it stands in under the main name). In this
# order: the folded tables read the story, so it is in place first
ALIASES = {
    "story": "rm_story",              # flags, outcomes, threads, rumours, story spawns
    "villagers": "rm_villagers",      # named villagers and their talk
    "coldridge": "rm_world",          # the folded tables: zones, encounters, stat blocks, dialogue, NPCs
}
QUEST_PREFIX = "rm_quests_" if RAZORMAN else "quests_"


def install():
    """Razorman: its modules take the main ones' names (sys.modules), before anything imports those"""
    if not RAZORMAN:
        return
    import importlib
    for main, own in ALIASES.items():
        have = sys.modules.get(main)
        assert have is None or have.__name__ == own, \
            f"{main} was imported before tools/campaign.py chose {NAME}: import campaign first"
        sys.modules[main] = importlib.import_module(own)


install()
