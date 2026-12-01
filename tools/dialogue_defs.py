"""Shared constants for writing dialogue (tools/coldridge.py, tools/dialogue_*.py).

Text:    "{{wizard words|fighter words}}" anywhere in a line or option picks the part for the player's class (DndDialogue.cpp
         ClassText) - never write a line that assumes the player is a wizard.
Option:  (text, skill, dc, next on success, next on failure, requirement[, {"need": "a,!b", "adv": "c", "once": True}])
  next         a node id, END = close the talk (they wait for you), FIGHT = roll initiative, PEACE = resolved (full XP),
               AMBUSH = a fight in which the enemies are Surprised (lose their first turn)
  skill / dc   "" = no check; otherwise d20 + modifier vs dc (nat 20 always succeeds, nat 1 always fails)
  requirement  "" or a race / class ("Dwarf", "Gnome", "Wizard") or an ability ("INT>=14", "CHA>=13"), shown as a tag;
               or "spell:<name>" - a spell the player knows, cast in the conversation ([CAST GREASE]): a leveled
               spell needs and spends a slot of its level, cantrips are free (names: TalkSpells in DndDialogue.cpp)
Balance: only about a quarter of encounters should have a way to PEACE with no roll and no requirement.
  python tools/check_dialogue.py lists every encounter and whether it has one.
  DCs follow 5e: 10 easy, 15 a real test, 17-18 hard. A check that wins outright is DC 13 or more; at most two per
  encounter, ideally unlocked by a clue - and a clue gives advantage rather than a lower DC. Spread the 18 skills.
  python tools/check_skills.py lists every check, its odds for a level-1 character, and which skills go unused.
  One skill per screen: never two different options using the same skill on one line (check_skills flags it).
  Specialist skills are trained-only - their options only appear to characters proficient in them: Sleight of
  Hand, Arcana, History, Nature, Religion, Animal Handling, Medicine, Survival, Performance (sSkills in
  DndDialogue.cpp, DnD_TRAINED_ONLY in DnD.lua). So every scene also keeps at least one win on an open skill
  (Athletics, Acrobatics, Stealth, Perception, Investigation, Insight, Persuasion, Deception, Intimidation).
  need         clues the player must have learned ("!clue": must NOT have) - the option appears once they do
  adv          knowing this clue gives advantage on the check
  clash        this approach goes against what the scene's tell shows (it must have a check): the check is at
               disadvantage - whether or not the player noticed the tell (a tell that clue gives advantage cancels it)
  once         the option disappears after it is picked (questions you can only ask once)
Node:    (text, [options], {"speaker": member, "emote": EMOTE, "sets": "clue,clue", "patience": -1, "leaves": "2,3"})
  speaker      encounter member who says the line (1 = leader, by spawn order); 0 = the narrator (scene text)
  leaves       members who walk off when the line is reached ("0" = everyone); they take no part in a fight
  sets         clues learned when the line is reached
  patience     change to the talker's patience; at 0 the encounter's snap node plays (usually a fight)
  wound        dice ("4d10") every enemy takes when a fight starts from this talk after the line was reached (an
               ice ledge brought down on a sleeper): never below 1 hit point; shown in the log
Encounter settings (SETTINGS in each dialogue file): {"patience": 3, "snap": node, "meter": "Restraint", "sour": node,
                                                     "tell": [(dc, text, "clue,clue"), ...]}
  tell         what a passive look at the scene shows as it opens (DndDialogue.cpp ReadTheScene): 10 + the better of
               Perception and Insight reaches the highest tier whose DC it meets - (0, ...) first: what anyone sees -
               shown under the opening line, and its clues learned. Write it as something seen or heard (a physical
               detail, a habit, a thing in the room), never as advice: the detail is what points to the approach that
               works (its clue gives that option advantage, or unlocks it) and away from the one that clashes. The
               higher tiers see more, and more precisely; a free (no-roll) way to peace should need a tier's clue.
  sour         Once the player has been offered a no-roll way out to PEACE (the problem is solved), the talk is
               "secured": from then on a failed check that would lead to a fight, or running out of patience, goes to
               this node instead - no fight. Write it to end with SOUR (half XP). Without one, the talk just ends with
               a short line and half XP. Fights the player picks on purpose still happen.
"""

FIGHT, PEACE, END = -1, -2, 0
AMBUSH = -3                 # a fight in which the enemies are Surprised and lose their first turn
SOUR = -4                   # resolved, but on a sour note: the encounter clears for half its XP (see "sour" below)

# emotes (SharedDefines.h)
TALK, BOW, WAVE, CHEER, EXCLAIM, QUESTION, LAUGH, RUDE, ROAR, KNEEL = 1, 2, 3, 4, 5, 6, 11, 14, 15, 16
APPLAUD, SHOUT, FLEX, SHY, POINT, YES, NO = 21, 22, 23, 24, 25, 273, 274

ONCE = {"once": True}


def need(clues, **kw):
    d = {"need": clues}
    d.update(kw)
    return d


# A game of chance with an encounter's talker (DndDialogue.cpp / DndTavern.cpp OpenWager): one hand at their table for a
# stake in copper (1 gp = 100 = a WoW silver). game: "dice" (Highroll), "cards" (Twenty-One) or "drink" (a drinking
# contest). Win -> `win` (a node, or PEACE); lose -> `lose`; a push comes back to the same screen; caught cheating at the
# table starts a fight in which the PLAYERS are Surprised. Write the losing node so they still want blood - unless you
# pay (`pay`), try again (another wager, ONCE), fight, or walk away.
def wager(text, game, stake, win, lose, extra=None):
    assert game in ("dice", "cards", "drink") and 100 <= stake <= 2500 and stake % 100 == 0, (game, stake)
    return (text, "", 0, win, lose, f"wager:{game}:{stake}", extra or {})


# An option that costs coin (copper): shown only to a character who has it, taken when picked.
def pay(text, copper, nxt, extra=None):
    return (text, "", 0, nxt, nxt, f"coin:{copper}", extra or {})


# Put an option into an encounter's hub: its opening screen and every screen that repeats the opening's options, just
# before the plain attack (or at the end).
def add_to_hub(dialogue, start, option):
    hub = [o[0] for o in dialogue[start][1]]
    for nid in [k for k, node in dialogue.items() if [o[0] for o in node[1]] == hub]:
        node = dialogue[nid]
        opts = list(node[1])
        at = next((i for i, o in enumerate(opts) if o[3] == FIGHT and not o[1] and not o[5]), len(opts))
        opts.insert(at, option)
        dialogue[nid] = (node[0], opts) + tuple(node[2:])


# The story (tools/story.py): what reaching this line does to the shared world - "flag", "flag=2", "!flag",
# "rep:<faction>+1", "lean-1" (applied once, the first time anyone gets here). For a line already written above.
def story_on(dialogue, nid, effects):
    node = dialogue[nid]
    extra = dict(node[2]) if len(node) > 2 else {}
    extra["story"] = ",".join(filter(None, [extra.get("story", ""), effects]))
    dialogue[nid] = (node[0], node[1], extra)


# The scene's tell, and how its options answer to it (tools/tells_<zone>.py, SPOILERS; DndDialogue.cpp ReadTheScene).
#   tiers    [(dc, text[, "clue,clue"]), ...] - see "tell" in the settings above. A low tier is true but partial - it may
#            point at the obvious answer, which can be the trap; the high tiers see the whole of it
#   fits     [(option text, clue or None)]: the approach the tell points to. Its clue gives that option advantage (beside
#            any it had), and a peace reached through it earns Inspiration (one failed roll later rolled again)
#   clashes  [option text]: the approach the tell argues against (it must have a check): it costs patience the moment
#            it's picked, its check is at disadvantage, and if that fails the scene goes straight to its worst
#   checks   [(option text, skill, dc, fail text)]: a free look that handed out a clue becomes a check; a failure is a
#            line of its own (fail text, patience -1) that goes back to the opening's options
#   traps    [(option text, line, ending[, need])]: a new free option that looks as good as the right one - only a detail
#            the tell gives away tells them apart. Picked, it plays `line` and then: FIGHT, SOUR, or "back" (patience -2
#            and the opening's options again). `need`: shown only once the player has these clues (as its twin is)
# Options are found by the start of their text, on every line of the encounter's that offers them (its hub repeats).
def retell(dialogue, settings, eid, tiers, fits=(), clashes=(), checks=(), traps=()):
    lo, hi = eid * 100, eid * 100 + 99
    settings.setdefault(eid, {})["tell"] = list(tiers)
    starts = [n for n in dialogue if lo <= n <= hi and n % 100 == 1]
    assert starts, f"encounter {eid}: no dialogue to retell"
    start = min(starts)

    def touch(prefix, change):
        hits = 0
        for nid in [n for n in dialogue if lo <= n <= hi]:
            node = dialogue[nid]
            opts = list(node[1])
            for i, o in enumerate(opts):
                if o[0].startswith(prefix):
                    opts[i] = change(o)
                    hits += 1
            dialogue[nid] = (node[0], opts) + tuple(node[2:])
        assert hits, f"encounter {eid}: no option starting '{prefix}'"

    def extra(o):
        return dict(o[6]) if len(o) > 6 else {}

    for prefix, clue in fits:
        def fit(o, clue=clue):
            x = extra(o)
            if clue:
                x["adv"] = ",".join(filter(None, [x.get("adv", ""), clue]))
            x["fits"] = True
            return tuple(o[:6]) + (x,)
        touch(prefix, fit)
    for prefix in clashes:
        def clash(o):
            assert o[1], f"encounter {eid}: '{o[0]}' clashes but has no check"
            x = extra(o)
            x["clash"] = True
            return tuple(o[:6]) + (x,)
        touch(prefix, clash)
    # the traps go into the opening's options (and every line that repeats them), just before the plain attack
    for n, trap in enumerate(traps):
        text, line, ending = trap[:3]
        needs = trap[3] if len(trap) > 3 else ""
        tid = eid * 100 + 70 + n
        assert tid not in dialogue, f"encounter {eid}: node {tid} is taken"
        assert ending in (FIGHT, SOUR, "back"), f"encounter {eid}: a trap ends in FIGHT, SOUR or 'back'"
        if ending == "back":
            dialogue[tid] = (line, [], {"speaker": 0, "patience": -2, "_hub": True})
        else:
            dialogue[tid] = (line, [("(It's gone wrong.)" if ending == FIGHT else "(Leave it there.)", "", 0, ending, ending, "")],
                             {"speaker": 0})
        opt = (text, "", 0, tid, tid, "", dict({"once": True}, **({"need": needs} if needs else {})))
        add_to_hub(dialogue, start, opt)
    for n, (prefix, skill, dc, fail) in enumerate(checks):
        fid = eid * 100 + 80 + n
        assert fid not in dialogue, f"encounter {eid}: node {fid} is taken"
        dialogue[fid] = (fail, [], {"speaker": 0, "patience": -1, "_hub": True})

        def check(o, skill=skill, dc=dc, fid=fid):
            assert not o[1], f"encounter {eid}: '{o[0]}' already has a check"
            return (o[0], skill, dc, o[3], fid) + tuple(o[5:])
        touch(prefix, check)
    # the lines that go back to the opening get its options as they stand now (fits, clashes, traps and checks in)
    hub = list(dialogue[start][1])
    for nid in [n for n in dialogue if lo <= n <= hi]:
        node = dialogue[nid]
        if len(node) > 2 and node[2].get("_hub"):
            x = {k: v for k, v in node[2].items() if k != "_hub"}
            dialogue[nid] = (node[0], list(hub), x)
