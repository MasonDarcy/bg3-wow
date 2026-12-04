"""The quests: each zone's story as staged threads (the framework - the zones' quests are in quests_<zone>.py, SPOILERS).

A quest is a story told in stages - an introduction, an investigation, preparation, escalation, a climax, a resolution -
each of which happens in the world: a conversation reaches a line, an encounter is settled (peace, sour or a fight), a
find is made, a place is reached, an item is handed over. There's no objective text: the next step reaches the players
the way it would in the world - from whoever the last stage left them with, and from the zone's villagers, who talk
about it (a stage's `hints`, said only while it's the stage the story is waiting on). The Journal records what happened,
stage by stage, as the party's chronicle.

    quest(id, zone, "main" | "side", title, [stage(...), ...])
    stage(id, when, journal, xp=0, items=(), effects="", hints=())
        when      the condition that completes it (story.py's conditions, and: "stage:<quest>.<stage>",
                  "reached:<place>", "count:a|b|c>=2" - how many of them hold). The stage before it must be done first:
                  that's added for you
        journal   the Journal's line once it's done (the party's chronicle: what they did and learned, never what's next);
                  or [(condition, line), ...] - each shown once the stage is done and its own condition holds ("" always)
        xp        paid to every character once (it's part of the zone's one level: encounters + quest stages = exactly
                  XP_TO_NEXT[level], asserted in make_world_sql.py)
        items     [(item, count)] to whoever completed it, and their group nearby (consumables mostly - gear stays rare)
        effects   story effects when it fires (flags, standing, the lean, "give:<item>", "take:<item>")
        hints     what the zone's villagers may say while this is the stage the story waits on: [line] (the stage's zone)
                  or [(zone, line)]
        zone      the zone this stage happens in, if not the quest's (its XP is that zone's: a quest may run on into the
                  next zone)
    place(id, map, x, y, z, radius, cond="", text="")   somewhere to reach ("reached:<id>"), once cond holds; text is
                  what the one who gets there notices (a line in their log and the Chronicle)

Engine: DndStory.cpp (CheckStages, CreditStages, UpdatePlaces); the stage's flag is "stage:<quest>.<stage>" anywhere a
condition is asked for (a dialogue option's need(), STARTS, ABSENT, WORLD, RUMORS...). A dialogue option may also
need("has:<item>[xN]") - the one talking carries it - and a line's story effects may "take:" it (a hand-in).
"""
import re

QUESTS = []
PLACES = []
TALKS = {}          # villager name (lower case) -> [(need, option, pages, choices)]: tools/townsfolk.py builds them
_ids = set()


def talk(villager, need, option, pages, choices=()):
    """What a villager (one of villagers_*.py's named people) has to say about a quest: an option on their talk, shown
    while `need` holds (story conditions, "has:<item>"), that opens `pages` - [(text, story effects)] read in turn - and,
    if `choices` are given, ends on them: [(option text, need, reply text, story effects)] - the party's decision.
    A line's effects apply once, the first time anyone reaches it (dialogue_defs.story_on): flags that move the quest
    on, "give:<item>" / "take:<item>" (a hand-in), standing, the lean."""
    assert pages, f"{villager}: a talk needs something said"
    TALKS.setdefault(villager.lower(), []).append((need, option, list(pages), list(choices)))


class Stage:
    def __init__(self, id, when, journal, xp=0, items=(), effects="", hints=(), zone=None):
        assert re.match(r"^[a-z0-9_]+$", id), f"stage id '{id}'"
        self.id, self.when, self.zone = id, when, zone
        # the Journal: a line, or lines each with a condition of its own ("" always) - how it went decides which show
        self.journal = [("", journal)] if isinstance(journal, str) else list(journal)
        self.xp, self.items, self.effects, self.hints = xp, list(items), effects, list(hints)


class Quest:
    def __init__(self, id, zone, kind, title, stages):
        assert re.match(r"^[a-z0-9_]+$", id) and id not in _ids, f"quest id '{id}'"
        assert kind in ("main", "side"), f"quest {id}: kind {kind}"
        assert 2 <= len(stages), f"quest {id}: a quest has stages"
        assert len({s.id for s in stages}) == len(stages), f"quest {id}: two stages with one id"
        _ids.add(id)
        self.id, self.zone, self.kind, self.title, self.stages = id, zone, kind, title, stages


def stage(*args, **kwargs):
    return Stage(*args, **kwargs)


def quest(id, zone, kind, title, stages):
    q = Quest(id, zone, kind, title, stages)
    QUESTS.append(q)
    return q


def place(id, map, x, y, z, radius, cond="", text=""):
    assert re.match(r"^[a-z0-9_]+$", id) and id not in {p[0] for p in PLACES}, f"place id '{id}'"
    PLACES.append((id, map, x, y, z, radius, cond, text))


def key(q, s):
    return f"{q.id}.{s.id}"


def _load():
    """the zones' quest files (each calls quest() and place() as it's imported): the campaign's own - quests_<zone>.py,
    or Razorman Christmas's rm_quests_<zone>.py (tools/campaign.py)"""
    import importlib
    import pkgutil
    from pathlib import Path
    import campaign
    for m in sorted(pkgutil.iter_modules([str(Path(__file__).parent)]), key=lambda m: m.name):
        if m.name.startswith(campaign.QUEST_PREFIX):
            importlib.import_module(m.name)


def quest_xp(zone):
    _load()
    return sum(s.xp for q in QUESTS for s in q.stages if (s.zone or q.zone) == zone)


def compile_into(story):
    """the quests as the story's tables: a Journal thread each (its stages' lines), the villagers' hints as rumours.
    Returns (stage rows, place rows) for make_story_sql.py: (sort, id, quest title, cond, effects, xp, items, zone)"""
    global _compiled
    if _compiled is not None:
        return _compiled                       # (once: it adds to the story's lists)
    _load()
    stages = []
    known = {key(q, s) for q in QUESTS for s in q.stages}
    for q in QUESTS:
        entries = []
        prev = None
        for s in q.stages:
            k = key(q, s)
            cond = ",".join(filter(None, [f"stage:{prev}" if prev else "", s.when]))
            for ref in re.findall(r"stage:([a-z0-9_.]+)", s.when):
                assert ref in known, f"quest {q.id} stage {s.id}: unknown stage '{ref}'"
            stages.append((len(stages) + 1, k, q.title, cond, s.effects, s.xp,
                           ",".join(f"{i}:{n}" for i, n in s.items), s.zone or q.zone))
            for extra, line in s.journal:
                if line:
                    entries.append((",".join(filter(None, [f"stage:{k}", extra])), line))
            # while this is the stage the story waits on: the villagers may say so
            waiting = ",".join(filter(None, [f"stage:{prev}" if prev else "", f"!stage:{k}"]))
            for h in s.hints:
                zone, line = h if isinstance(h, tuple) else (s.zone or q.zone, h)
                story.RUMORS.append((zone, waiting, line))
            prev = k
        story.THREADS.append((q.id, q.title, entries))
    _compiled = (stages, list(PLACES))
    return _compiled


_compiled = None
