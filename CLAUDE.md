# BG3-WoW

A D&D 5e / Baldur's Gate 3 style turn-based mod on AzerothCore 3.3.5a: engine in `azerothcore/modules/mod-dnd`, addon in
`addon/DnD`, content generators in `tools/`. `README.md` has the run and build commands and the tour of the code.
Three people host and change it (Mason, mightmoo, yuri): `SHARING.md` - the baton, and **"After you pull"** for what a
pull needs (rebuild, worldserver restart, republishing the friend update) and the optional new client (benilla-bg3).

## Ground rules

- **Never touch `C:\dev\wotlk-server`** (a live server other people play on): not its database (port 3307), configs,
  client data or build folders. Using its `mysql.exe` binary to talk to *this* project's database (port 3308) is fine.
- **Never write the stock client MPQs.** Client changes go in `patch-D.MPQ` (`tools/make_patch.py`).
- **Don't restart the worldserver while the player's `Wow.exe` is running** without asking. Check and restart in the
  same command: `tasklist | grep -qi wow.exe && echo CLIENT RUNNING || powershell ... scripts/start.ps1 -NoClient -Restart`.
- **The player plays blind.** Describe systems, never where things are, what they contain, or how a conversation is
  solved. Content files are marked `SPOILERS` at the top; keep summaries of content work spoiler-free.
- Content is **generated**: edit the Python in `tools/`, run the generator, never hand-edit the SQL in
  `azerothcore/modules/mod-dnd/data/sql`. The server applies changed SQL files on its next start.
- Bash heredocs eat backslashes here. Write patch scripts with the Write tool (or use Edit) for anything with `\`.
- `near`, `far` and `small` are Windows macros, and `sWorld`, `sLog` (like `sObjectMgr`, `sSpellMgr`...) are core singleton macros: don't
  name C++ variables that.
- `addon/DnD/DnD.lua` is at Lua 5.1's limit of 200 locals in the main chunk. New code goes in a `do ... end` block or
  another file. Compile-check with lupa (`lua51`, `loadstring`) after every edit; copy `addon/DnD` to
  `client/Interface/AddOns/DnD` when done.

## Tests (run them; add to them)

The tests run on the **test realm** (realm 2, "BG3-WoW Test": `server-test\`, port 8106, SOAP 7980, databases
`bg3_world_test` / `bg3_characters_test`; set up by `python tools/test_realm.py setup`): `selftest.py` starts it if
needed (`scripts/start-test.ps1`, which also installs a newer build there), so the play realm (`server\`, 8086) stays up
and its fights aren't retuned for the run. Try a new build there first: `scripts/start-test.ps1 -Restart`, test, then
restart the play realm. `--live` runs on the play realm instead. If the user is playing on the test realm, ask before
running tests there (the bots and the party override would be in their world). `tools/gm.py --test` and
`tools/hostctl.py --realm test` reach it; the control panel has a realm picker. Port 8096 is the user's Jellyfin.

- `python tools/selftest.py` - the quick suites (~12 min): every action, spell, class and subclass feature, feat,
  level-up choice, the builder, treats, tavern, weather, and the fights that could hang.
- `python tools/selftest.py world.` - the slow suites (~60 min): every real encounter fought for two rounds and won,
  every conversation walked to an ending three ways. Run after any change to encounters, dialogue, creature AI or spawns.
- `python tools/selftest.py all` - both. Any other word runs the tests whose names contain it.
- `python tools/selftest.py campaign` - the soak test (hours; never part of `all`): a level-1 fighter and wizard play
  every encounter in order with a simple turn policy, levelling, resting, wiping and retrying, dying and being raised;
  invariants checked after each encounter, a numbers-only report (`Campaign` in `DndTest.cpp`). Run it before big
  changes and after adding a zone; its per-encounter lines (won, wipes, HP left) are the balance data.
- Offline addon checks: `python tools/smoke_treat_games.py`, `python tools/smoke_tavern.py`, `python tools/smoke_inspect.py`, `python tools/smoke_throw.py`, `python tools/smoke_upcast.py`.
- Every new action, feature, rule or reward kind gets a test in `Catalogue()` (`DndTest.cpp`). Expected numbers are
  worked out from the rule, not read back from the engine.

## Razorman Christmas (a second campaign, its own realms)

`RAZORMAN.md` (spoiler-free) and `RAZORMAN-SPOILERS.md` (the design). Realms 3 and 4 (`server-razorman\`,
`server-razorman-test\`; `tools/razorman_realm.py setup`; `scripts/start-razorman.ps1 [-Test]`) with their own world and
characters databases, `Dnd.Campaign = "razorman"`, levels 1-8. Its content is `tools/rm_*.py` (SPOILERS); with
`--campaign razorman` (`tools/campaign.py`) those modules stand in for the main ones under the main names, so every
generator and check works on either. `make_world_sql.py` builds both; Razorman's SQL goes to
`mod-dnd/data/campaigns/razorman/sql`. Engine changes must keep both campaigns' tests green: run the Razorman tests with
`selftest.py --realm razorman-test` (`razorman.`, `world.`, `campaign.two_adventurers`). `IsRazorman()` gates
campaign-specific rules in C++; the addon checks the realm name.

## What "doing a zone" means

A zone is one level: clearing all its encounters is exactly the XP from its level to the next. Two zones may share
a level when the road branches (the Wetlands and the Badlands both lead off Loch Modan at level 4). `tools/wetlands.py`
(level 4) and `tools/arathi.py` / `tools/searinggorge.py` (level 5) are the most recent and the ones to copy. The steps, in order:

1. **Survey the stock zone.** The world strip (`make_world_sql.py`) has already deleted every roaming monster, quest,
   vendor list, trainer, loot table and coin drop on the 1-60 continents; what stood there is still in the core's base
   SQL. `tools/treat_anchors.py` reads it: list the zone's creature types, how many, and where
   (`treat_anchors.table("creature")`). Note the towns, the roads in, and what is under water (z below the marsh /
   lake level has no walkable mesh - nothing can fight there).

2. **Stat blocks** (`STATS` in `tools/<zone>.py`): one per creature entry used, sized for a solo character of the
   zone's level (rank and file about CR 1/2 - 1 at level 4, bosses CR 2 - 3). AC, HP, speed, six abilities, a melee
   attack, an optional ranged one, resistances (comma-separated damage types), `VENOM` for poisonous bites. An entry may
   only have one stat block across all zones (asserted). Casters (shamans, seers, cultists, mages) get spells in
   `tools/casters.py` - a use or two of a leveled spell on top of their ranged attack; no hard controls below level 4.
   Creatures also get **tricks** by kind and name (`tools/tricks.py`: pack tactics, a trip, a roar, a breath, a web,
   parry, regeneration...; `python tools/tricks.py` lists who has what) - check a new zone's creatures got sensible ones.

3. **Encounters** (`ENCOUNTERS`): 14 - 18 groups of one to three creatures. The leader stands on a stock spawn point of
   its own kind; companions on theirs or a few metres off. Give each an aggro range, join range and XP. **The zone's XP
   must add up to exactly `XP_TO_NEXT[level]`** (asserted in `make_world_sql.py` - add the assert for the new zone).
   Spawn guids are literal `G + n` (never generated: `fix_spawns.py` writes corrections back by matching that text),
   a hundred per zone inside `CUSTOM_GUID + 1..CUSTOM_SPAN` (`make_world_sql.py`; asserted). Encounter ids are unique
   across zones, and their dialogue nodes (`<id>01...`) must stay clear of the townsfolk's 9000-10999 (so encounter
   ids 90-109 are never used; asserted). A zone's gate and clear texts are at most 255 characters (asserted).

   Fights are tuned for `Dnd.PartySize` players (2 now) by hit points and, for a lone creature, legendary actions;
   nothing is spawned for the party, so size the groups for the encounter you want (`MINIONS` in older zone files is
   no longer used). Brother Marrow comes with every graveyard (the spirit
   healers are rewritten), so a zone needs nothing for death.

4. **Conversations** (`tools/dialogue_<zone>.py`, format and balance rules in `tools/dialogue_defs.py`): roughly a
   third to half of the encounters open with a scene instead of initiative. Each needs: an opening line and an
   "already resolved" line (`START`), a hub of options, at least one win on an open skill, at most two outright wins,
   a fight option, a way to leave, a patience meter with a snap node (`SETTINGS`). Only about a quarter of a zone's
   talks may have a free (no roll, no requirement) way to peace. Never assume the player's class
   (`{{caster words|martial words}}`). Node ids are `<encounter id>01...`; they must not clash across files.
   Give every scene a **tell** (`tools/tells_<zone>.py`, SPOILERS; `tells_coldridge.py` is the one to copy;
   `dialogue_defs.retell`): what a passive look shows as it opens (10 + the better of Perception and Insight against
   each tier's DC, `(0, ...)` first), written as something seen or heard - never advice - that points at the approach
   that works (its clue gives that option advantage: `fits`) and away from one that backfires (`clashes`: that check at
   disadvantage); a free look that handed out the winning clue becomes a check (`checks`), so no talk can be clicked
   through, but a sharp-eyed character sees it anyway. Add the file to the `tells_*` loop at the end of `coldridge.py`.

5. **Treats** (`tools/treats_<zone>.py`): about 20 - 26 small finds on stripped spawn points away from towns and
   encounters (`treat_anchors.anchors(box, town_radius=50)`, dry ground only) - or, the newer way (`treats_coldridge.py`
   is the one to copy), on spots from `tools/find_spots.py` with a model tell and dressing props in metres
   (`tools/props.py`; README "Treats"), checked with `python tools/scene_shots.py <zone>` before any server. About half get a minigame, as many
   different kinds as the finds suit (41 kinds, listed in `README.md`; no kind twice in a zone where it can be
   helped), and the find's texts fit its game (a dial's strongbox, a pry's nailed lid).
   Mix easy ones (DC 10 - 11) with a couple of hard ones (DC 15). A zone may have one trial (`trial`: a press-your-luck
   ladder of rolls on one stat; its top rung can give +1 to an ability or a resistance for good, so they stay rare - see
   `README.md`), or none. Each talking encounter should have a find somewhere
   that opens a new option in it (`flag` -> `need("found:<flag>")` or `adv`). Put a song pair in (one find teaches an
   air, another's `song` puzzle wants it), a skill or two taught (`grant`), and three or four magic items across
   slots (`MAGIC` in `make_treats_sql.py`: stock items rewritten; a 5th field lists effects - save_all, save, skill,
   skill_adv, resist, set_abil, speed, init, temp_hp, immune, dr, heal_kill, on_hit, bane, on_hit_cond, thorns; kind
   "gear" has no armour value, so pick a stock item of the right slot). A find's texts must say what it holds. Pick tells that suit the climate (no "Frosted Runestone" in a marsh).
   Add the zone's box to `ZONES` in `make_treats_sql.py` and to `check_treats.py`. Treat ids are under 1000, and the
   capitals took the last free run (927-998): the next zone uses the gaps in each zone's hundred, or widens the limit
   (and the tells' guid block) first. Flags
   are lower-case letters and underscores (check_treats doesn't see digits). In a town that has been cleared out
   (Ironforge, Stormwind), treats can stand where the removed NPCs stood: `pruned=(keep entries, keep guids)` gives `gone:<guid>`
   anchors. The same spots are good homes for a town's encounter members (ground the stock NPCs already used) -
   but not all: a shopkeeper's spot against a counter or wall can leave a fighter boxed in, so still run fix_spawns.

6. **The zone itself** (`ZONE`, `CLEAR_TEXT`, `CLOSED` in the zone file; folded together in `tools/coldridge.py`):
   name, level, AreaTable ids, the warning shown to a character who walks in under level (borders are open: they are
   warned, not stopped), the line when it's cleared, and the zones beyond it as level-99 placeholders (those stay
   shut). Remove the new zone from the previous zone's `CLOSED` and update that zone's `CLEAR_TEXT` (it said the road
   was shut). If the zone has a Horde town, delete it (`HORDE_TOWN` in `tools/arathi.py`, `horde_town_sql` in
   `make_world_sql.py`). The world map labels every zone with its level (`addon/DnD/DnDZoneMap.lua`): add the zone and
   its placeholders to `ZONE_MAP` in `tools/make_addon_maps.py` (asserted) and run it.

7. **The town**: add the zone to `AREA` in `tools/townsfolk.py` (this prunes trainers, battlemasters and seasonal
   NPCs there and makes every remaining villager talk) and to `IsTownZone` in `DndDialogue.cpp`. A zone without a town
   can still have its camps talk the same way (the Badlands: `BADLANDS_ROLES`, `villagers_badlands.py`); a villager's
   name may only have one talk across all the `villagers_*.py` files (asserted). Give the town its own
   voices: zone-scoped roles (a role tuple's 11th field is the zone id; see `MENETHIL_ROLES`) placed ahead of the
   generic ones, so its healer, innkeeper, guards, merchants and folk talk about *this* place - the generic roles are
   written for snowy Dun Morogh. The role list holds up to 99 roles (townsfolk node ids live in 9000-10999;
   asserted). A town inside the townsfolk `AREA` loses its generic guards to
   `guards.py` unless they are listed (Ironforge's `KEEP_GUARDS` are). Check the local titles match a role's keywords. Give the smiths, armourers, bowyers
   and supply sellers a shop in `tools/shops.py`. Add a `town.*` test that a villager there gets the local lines.

8. **Weather**: a climate row for the zone in `sClimates` (`DndWeather.cpp`).

9. **Voices**: name patterns for the new creature types in `VOICES` (`DnD.lua`), with `<voice>_attack / _what /
   _pissed / _yes` cues in `tools/make_sounds.py` (Warcraft III has most creature sets); rebuild the sound bank.

10. **The way in**: borders between built zones are open, so a built zone has no gate - remove its portcullis from
    `GATES` in `tools/coldridge.py` if it had one. Portcullises only close zones not built yet (level 99): to shut a
    new placeholder's tunnel or pass, `.dnd gateprobe` along the road to find the roofed stretch, `.dnd gatefit` along
    a straight piece of it, and add the result to `GATES`. Without one, the zone line still turns everyone back.

11. **Generate, build, place**: `python tools/make_world_sql.py` (runs the treats and shops too), `scripts/build.sh`
    for any C++ change, restart, then:
    - `python tools/fix_spawns.py fix` until it reports no problems (it grounds each spawn on the real terrain and
      writes the corrections back into the zone file; add the file to `DATA_FILES` in `tools/apply_spawnfix.py`).
      Spots it can't fix ("no good spot within 12 m", "99 m off the walkable mesh") are in water: pick another stock
      point by hand.
    - `python tools/check_trees.py` (spawns inside a tree's canopy), `python tools/check_layout.py` (groups too spread
      out or too close to each other or to a town), `python tools/check_treats.py`, `python tools/check_dialogue.py`,
      `python tools/check_skills.py`.

12. **Test**: `python tools/selftest.py all`. The world suites pick the new encounters and conversations up by
    themselves; `progress.*` checks the zone is exactly one level and that every creature has a stat block.

13. **Write it down**: the zone in `README.md`, and this file if the process changed.

**The story** (`tools/story.py`, `README.md`): one shared world for everyone on the server. A conversation line's
`story` effects and an encounter's `OUTCOMES` set flags, standing and the lean; options `need()` them, and so do the
Journal's threads, alternate openings, encounters the story takes away (they still pay their XP), story spawns and
villagers' rumours. Run `python tools/check_story.py` after story work. Never let a self-test bot write the story
(the hooks check `Test::IsBot`).

**The quests** (`tools/quests.py` framework; `tools/quests_<zone>.py`, SPOILERS; `tools/quests_lochmodan.py` and
`quests_ironforge.py` are the ones to copy; Ironforge shows a city whose scenes belonged to multi-zone threads,
`quests_badlands.py` a zone with no town - its camps' people were made villagers to give the quests, and a hint can be
said in another zone with `(zone, line)`): each zone's story as a few main and several side quests, 3 - 9 stages
each - an introduction, investigation, preparation, escalation, a climax, a resolution - told by the world, never by
objective text (the user's choice): a stage's `hints` are villager rumours only while it's the stage the story waits on,
and quest-givers are named villagers with `talk()` lines (shown when their condition holds, story effects on the
lines). Stages fire in order, once (`DndStory.cpp CheckStages`). Rules:
- **No dead ends.** Every stage's condition must also come true by playing the zone as it comes - include the
  encounter it's about (`count:story:q_talked|resolved:15>=1`); a talk or a find adds knowledge and better outcomes,
  never a lock. The Journal lines say what happened, with variants by condition for how it went.
- **The level holds.** Quest stages pay part of a zone's level: lower its encounters' XP by the same amount (Coldridge
  60 of 300, Dun Morogh 120 of 600 - about a fifth); `make_world_sql.py` asserts encounters + quests = one level, and so
  does `progress.clearing_each_zone_is_exactly_one_level`.
- **Rewards are restrained** (the loot rule): consumables and coin from stages, gear only at a main quest's end if at
  all.
- New ways for a stage to happen: `place()` (walk into it: `reached:<id>`), `has:<item>` on a talk option and
  `take:` / `give:` story effects (hand-ins), `count:a|b|c>=N` (a preparation: two of three things done).
- Story flags are one namespace for the whole world: grep `tools/` for a new flag before using it (`circle_broken`
  and `toll_paid` were already taken by other zones). Scene endings a stage's Journal wants to tell apart get flags with
  `story_on` in the zone's dialogue file, fights with `OUTCOMES` in `story.py`.
- Quest flags are `q_<something>`; the old thread a quest replaces comes out of `story.py`'s THREADS (keep its
  OUTCOMES, STARTS and RUMORS - the quests read them). Check names' pronouns against `villagers_*.py` before writing
  about a villager.
- `python tools/check_story.py` (it compiles the quests) must say ok.

**An endgame capital** (`tools/undercity.py` is the one to copy; `README.md` has the systems) follows the same steps,
with these differences: its level is 6 and every encounter's XP is 0 (asserted), and each one pays `REWARDS` instead
(asserted: every encounter has some; the rare items go in `MAGIC`, the elixirs are `ELIXIRS` in `tools/endgame.py`, a
boss's title in `TITLES` there plus a `make_patch.py` run). The boss gets `LEGENDARY` and a `LAIR`; each lieutenant
cleared, or a find, should switch one lair action off (`stop`). Add the capital to `CAPITALS` and its portal and
graveyard to `PORTALS` / `KEEPERS` / `GRAVEYARDS` in `endgame.py`, and two contacts by its keeper to `CONTACTS` (its only
villagers: their talk in `villagers_capitals.py`, a `<capital>_contact` role in `townsfolk.py`, the zone in `IsTownZone`;
its quests in `quests_<capital>.py` pay items, never XP - asserted; `quests_undercity.py` is the one to copy); take it out of `CLOSED_CAPITALS`. A Horde city is
cleared out whole (`KEEP = []`, `city_sql`), and its Forsaken / orcs / tauren need nobody kept for a town. A zone on
Kalimdor sets `MAP = 1` in its file and goes into `ZONE_MAPS` in `coldridge.py` (spawns, the city clear, the layout check
and the treats follow it; `check_trees.py` still only reads map 0).

Spell icons: every D&D spell, condition and weather has art of its own (`apply_icons` in `tools/make_patch.py` asserts
it); a new spell that would share one gets an entry in `ICONS` (texture names, fallbacks first-free), and a condition,
buff or ground area that belongs to one spell goes in `AURA_OF` (it takes that spell's icon on purpose).

Items are not re-done per zone: weapons, armour and potions are the 5e list (`tools/shops.py`, stock items rewritten
once); a zone only adds its shops and its magic rewards. What the fallen leave to loot (`tools/loot.py`) follows from
each creature's type and attack name, so a new zone needs nothing for it - but a new kind of beast family, a new
weapon word in an attack name or a new kind of person (their junk: `JUNK`) should get a line there. Good items drop (the user's
change, 2026-11-23): about 3 - 6 magic pieces (`tools/premium.py`, by the zone's level) and 5 - 9 plain ones a zone; a zone's
boss leaders always leave magic. Coin and consumables scale with the zone's level in drops (`COIN_MULT`), finds
(`tools/find_rewards.py`) and talked-down scenes; a shop's magic item is 10 gold flat (`python tools/loot.py` prints what each zone leaves on average; check it after changing
chances).
