# SPOILERS - Razorman Christmas: the design

> **SPOILERS.** This is the whole campaign: every scene, its solutions, the branches and the finale. It is for the
> people who build and host the campaign. Players should read `RAZORMAN.md` instead.

## 1. The story in one paragraph

On the night before Thornfeast, the quillboar's Winter Veil, Kor'kron raiders strip the Razorfen camp outside the Downs.
They take the Thornheart tree, every gift sack, and Mangletooth the toymaker, who tried to stop them. The trail runs
north through Camp Taurajo, the Gold Road and the Crossroads. Along the way the Barrens learn that the Warchief has
cancelled Winter Veil by decree and is hoarding every tree and present in Orgrimmar. At Razor Hill the heroes choose
how to get inside the city. In Grommash Hold they find Thrall, the "Warchief of Winter", wearing Great-father Winter's
stolen coat. He is grieving his white wolf Snowsong, who died at the first snow. The heroes can win him back,
humble him, or beat him. In all three endings Thornfeast comes home. Only the first one brings him to the Downs' fire.

## 2. What is reused (systems)

Everything runs on the existing engine. The campaign adds content and only a few rules.

| System | Reused as | Where |
|---|---|---|
| Encounters, stat blocks, party tuning, ambush and town rules | 42 encounters (301-342), 7 zones (40-46) | `rm_act*.py` → `rm_world.py` (stands in for `coldridge`) |
| Dialogue engine (skill checks, clues, items, cinematic camera, tells) | every talk scene, with peace / sour / fight endings | `rm_act*.py` `DIALOGUE`, `tells()` |
| Story flags, outcomes, rumours, milestones, world spawns | the branching, the epilogue, the realm's achievements | `rm_story.py` (stands in for `story`) |
| Quests and Journal | 1 main and 6 side quests, with journal lines that vary by flag | `rm_quests_thornfeast.py` |
| Townsfolk, contacts, villagers, games | Barrens, Durotar and Orgrimmar townsfolk; 7 named contacts | `rm_townsfolk.py`, `rm_villagers.py`, `rm_endgame.py` |
| Treats (world finds), shops, prizes | 28 finds, 10 vendors | `rm_treats*.py`, `rm_shops.py` |
| Endgame: lairs, phases, levelled rewards, titles | the Warchief's lair actions and phases; rewards; 6 titles | `rm_act5.py` `LAIR` / `REWARDS`, `rm_titles.py` |
| Subraces | the three tribes | `DndLevels.cpp` `SubracesOf` (when `IsRazorman()`) |
| Morph / native display | the quillboar look | `DndRazorman.cpp` |
| Self-test jig, world suites, the campaign soak test | all of these on the Razorman test realm | `DndTest.cpp` |

**New engine features.** Both campaigns get these. Each is gated or neutral, so the main campaign plays exactly as
before.

- Levels 7-8 (`BUILT_DND_LEVEL = 8`): 4th-level spells and slots, the level-7 features (Evasion and the others), and the
  level-8 ability score improvement. `Dnd.MaxLevel` caps each realm; the main realm stays at 6.
- Boss **phases**: a lair entry of kind `phase` fires once, the first round the boss is at or below a HP percentage. It
  announces itself, changes the boss's look and heals it.
- Lair-action **stops** tied to phases (`before:n`, `after:n`), alongside the existing `cleared:<encounter>`.
- **Conditional rewards**: a reward tuple can carry a story condition. It is how the titles for *how* the finale went
  work.
- `IsRazorman()` and `Dnd.Campaign`, `Dnd.MaxLevel`, `Dnd.TownZones`.
- **Allies in a lair** (2026-12-04): lair kinds `aid` (the party's friends strike one of the boss's side, its people
  first, for `dice`) and `mend` (they heal the whole party `dice`), shown as **[Allies]** in the log.
- **Lair stops are lists** (off if any entry holds) and can read the story: `story:<flag>` (off once it's set: a hazard
  the party put right) and `if:<flag>` (off until it's set: a friend only some parties made).
- **Tribe options**: a dialogue option's requirement can be a subrace (`Razorfen`, `Razormane`, `Bristleback`): the
  tribe's own way of doing a thing, shown with the tribe as its tag.
- **Advantage from the story**: an option's `adv` can name `story:<flag>` (a plan, an ally).

## 3. Architecture

```
tools/campaign.py           --campaign razorman: rm_story → story, rm_villagers → villagers, rm_world → coldridge;
                            quest files rm_quests_*.py; SQL into mod-dnd/data/campaigns/razorman/sql
tools/rm_defs.py            ids, helpers, HORDE_PAIRS
tools/rm_act1..5.py         the five acts: NPCS, STATS, ENCOUNTERS, DIALOGUE, OUTCOMES, STARTS, ABSENT, LAIR, REWARDS
tools/rm_world.py           folds the acts; ZONES 40-46, LEVELS, START, Winter Veil PROPS, strip_sql (Taurajo and
                            Orgrimmar emptied for the cast, Orgrimmar's Winter Veil kept up all year as "the hoard",
                            the Horde race/class pairs)
tools/rm_story.py           factions (Razorfen, Horde), outcomes, rumours, milestones, story NPCs, epilogue spawns
tools/rm_quests_thornfeast.py   the quests and the contacts' quest talk
tools/rm_townsfolk.py, rm_villagers.py, rm_endgame.py, rm_shops.py, rm_treats*.py, rm_titles.py, rm_casters.py
tools/make_world_sql.py     builds main, then runs itself with --campaign razorman
tools/razorman_realm.py     realms 3 and 4: folders, configs, databases, realmlist, the realms\razorman junction tree
scripts/start-razorman.ps1  start / restart / stop (-Test for realm 4)
mod-dnd/src/DndRazorman.cpp campaign config, Evasion, the quillboar look
tools/rm_prologue.py        the opening cinematic, "Thornfeast Eve" (scene 1, trigger first_login)
tools/cinema.py             the engine's scene writer (both campaigns): shots, cast, beats -> dnd_cinema* tables;
                            checks timing and continuity; LOOKS (the tree and presents as creature models, make_patch)
mod-dnd/src/DndCinema.cpp   plays a scene for one viewer: its own phase and cast, a camera the view is bound to
addon/DnD/DnDCinema.lua     the client's half: letterbox, subtitles, titles, fades, the camera's zoom, Escape to skip
```

At runtime, the Razorman worldserver reads `Dnd.Campaign = "razorman"`. Its `SourceDirectory` is `realms\razorman`, so
the updater applies the core's SQL plus `campaigns/razorman/sql` in place of mod-dnd's main tree. Its world database
starts from AzerothCore's base files, so it is a fresh, stock world.

## 4. Questline breakdown by act

The XP per zone takes a party from level 1 to level 8 exactly: 300 + 600 + 1800 + 3800 + 7500 + 9000 + 11000 = 34000.

### The prologue: "Thornfeast Eve" (a cinematic, about 2 minutes)

A new character's first login plays it before character creation opens. Escape skips it; `/prologue` plays it again.
It shows the raid the night before, told by the narrator and ending on Elder Bramblewhisk at the fire next morning,
where the heroes actually stand. Each beat plants an Act I scene:

| Beat | What the players see | Pays off in |
|---|---|---|
| The watch | Old Grumblesnout on watch at the Bare Clearing nods off. "Mostly." | 301: he saw it all, and is ashamed |
| The column | Kor'kron and wolves come in at the north gate. Grunt Thokk is told to be quiet ("There's a rope") | 305 |
| The giant | A giant in a red coat and a white beard comes out of the bramble tunnel at their head. "HO. HO. HO. Take it. All of it." | the finale |
| The raid | The looters grab the presents. Grumblesnout is axed. Old Snoutmother wakes with the feast-crown over one eye and a lit lantern in her tusks, and bolts | 301, 304 |
| The trip | Thokk trips over a present. "Something small and iron fell into the snow" (his buckle) | 305 (the iron by the pit) |
| The toymaker | Mangletooth charges ("you great green lump!") and is knocked down. The carved white wolf falls from his apron; the giant goes still: "...Bring the carver. No more feasts. Not this winter. Not ever." | Snowsong, and why Mangletooth was taken |
| The haul | Goblin haulers sign for the tree ("Holiday rates, boss!") and want the leftovers in the contract | 302 |
| Left behind | Thokk, on a bad ankle: "...Sarge? Guys?" | 305 |
| The ridge | The only snowman in the Barrens watches them go | 303 |
| The next morning | Elder Bramblewhisk: Grumblesnout won't talk to her; "Somebody to go north." Then the campaign's title | the charge |

The giant is Thrall, but the prologue never names him. Doomhammer, his Kor'kron and "great green lump" are there for
players who know Warcraft. Thokk names him in 305, and the coat comes off in 342.

### Act I - Razorfen Downs (zone 40, level 1)

| # | Scene | Kind | Ways through |
|---|---|---|---|
| 301 | The Bare Clearing | social / investigation | Get Old Grumblesnout to tell what he saw (empathy, Insight or Intimidation) → `grumble_told` |
| 302 | The Sledgers | social / wager | Goblin sledgers hauling leftovers: wager, persuade, or fight → `sacks_saved` |
| 303 | The Snowman on the Ridge | investigation / disguise | Spot the disguised Kor'kron lookout; catch him or pump him for the Taurajo password → `lookout_caught`, `taurajo_known` |
| 304 | **The Snoutmother's Rampage** (climax) | boss / two-step calm | Old Snoutmother, the Downs' sacred Agam'ar sow, crown over one eye and a lit lantern in her tusks. Calm her (Acrobatics with the `crown` clue, Animal Handling, or a Razormane squeal), then get the lantern off (Sleight of Hand, Athletics, Animal Handling; free with the rescued truffles or the Razorfen Procession Hymn) → `snoutmother_calmed`. Or the boss fight → `snoutmother_humbled` |
| 305 | The Kor'kron Straggler | social / mercy | Grunt Thokk, left behind injured: spare him and learn whose orders (`thrall_named`, `thokk_spared`) or fight him |

Main quest stages: **charge** (Elder Bramblewhisk) → **trail** (to Taurajo).

### Act II - the Thorn Road (41, level 2) and Camp Taurajo (42, level 3)

| # | Scene | Kind | Ways through |
|---|---|---|---|
| 306 | The Razormane Warband | social | Talk War-chief Kragtusk out of burning Taurajo and into an alliance (`razormane_allied`), or break the warband |
| 307 | The Sunscale Run | combat | Raptors |
| 308 | The Gift Wagon | social / sabotage | Get the stuck Kor'kron wagon's sacks back → `wagon_sacks`, `gifts_redirected` |
| 309 | The Bristleback Seer | social / puzzle | Seer Hoggra's thorn-mud (hides your scent from tauren) → `bristleback_allied` |
| 310 | The Snowbound Pack | combat | Hyenas |
| 311 | The Taurajo Gate | stealth / disguise | The password, the thorn-mud, a story or force → `gate_quiet` |
| 312 | Mangletooth's Cage | rescue | Quietly (`cage_quiet`: title *Friend of Mangletooth*) or by force (`cage_bloody`) → `mangletooth_freed` |
| 313 | The Gift Stockade | heist / investigation | Read Ledger Pinchcoin's manifest (`manifest_read`: where the tree went) |
| 314 | The Commander's Doubt | social | Persuade Commander Ahanu to look away (`taurajo_looks_away`); then the escort never comes |
| 315 | The Kor'kron Escort | combat | **Absent** if `taurajo_looks_away` |
| 316 | **The Way Out** (climax) | boss / two-step escape | Kennelmaster Grizzlerump: past the kennel (thorn-mud Stealth, the clockwork boar, a bluff, the Bristleback straw-roll), then the last stretch as the alarm drum starts (Athletics, Deception, Sleight of Hand; free with Kragtusk's war-cry) → `escaped_quiet`. Or the boss fight |

Main quest stage: **carver**. Side quest: **Three Tribes at One Fire** (begins here).

### Act III - the Gold Road (43, level 4) and the Crossroads (44, level 5)

| # | Scene | Kind | Ways through |
|---|---|---|---|
| 317 | The Koldkar Hot Spring | social / contest | Khan Ruuk: a drinking contest or his pride restored (`kolkar_sworn`), or fight |
| 318 | The Lost Reindeer | puzzle / rescue | Metzen in a goblin shock-collar: free him gently (`metzen_freed`) or roughly (`metzen_hurt`) |
| 319 | The Snapjaw Shallows | combat | Turtles |
| 320 | The Far Watch Toll | social / disguise | Taxmaster Grubjaw: the decree (`decree_known`); bluff through as tithe-men (`toll_passed`) |
| 321 | The Abominable Greench | zone boss, social | Befriend it so it returns the presents (`greench_friend`), or slay it (`greench_slain`) |
| 322 | The Decree Board | social (crowd) | Turn the herald's decree into a carol → `crossroads_rallied` |
| 323 | The Confiscators | sabotage | The Kor'kron cart leaves empty → `decorations_saved` |
| 324 | Mankrik's Lament | social | Grieving Mankrik: a rider's pass for Orgrimmar (`rider_pass`) |
| 325 | The Witchwing Thieves | combat | Harpies with the Crossroads' gifts |
| 326 | The Grounded Wind Riders | social | Sky-Captain Zuvrak → `wind_riders_free` |
| 327 | **The Feast-Breaker** (climax) | boss / two-step sabotage | Spoil the Venture Co. rocket → `fireworks_spoiled` (**removes a finale lair action**). Talking the foreman out of it isn't the end: his gantry crew has lit the fuse (Athletics, Sleight of Hand, Deception; free with the Crossroads' bucket line or the Razorfen war-squeal). Or the boss fight: two phases, Act III's friends help |

Main quest stages: **decree**, **crossroads**. Side quests: **The Great-father's Reindeer**, **Lanterns at the
Crossroads**.

### Act IV - Razor Hill and Durotar (45, level 6): the plan

| # | Scene | Kind | Ways through |
|---|---|---|---|
| 328 | Kreenig's Band | social | The Durotar Razormane: share a sack (if you know they're hungry), persuade, or fight → `durotar_razormane` |
| 329 | Gar'Thok's Garrison | social | Gar'Thok lets you pass (Thokk spared, History or Persuasion) → `garthok_pass` |
| 330 | The Smokywood Wagon | trade / sleight | Nixxie's Winter Reveler costumes: buy, wager, Crossroads goodwill, Persuasion or Sleight of Hand → `reveler_costumes` |
| 331 | The Tiragarde Powder | combat / heist | Kul Tiran black powder → `black_powder` |
| 332 | The Orphans' Letters | social | Matron Gruffhild's letters for the Great-father → `letters_carried` |
| 333 | **The Dustwind Ritual** (climax) | boss | Searer Krazz and the Burning Blade: a fight with a phase and a lair; Act IV's friends (Kreenig, Gar'Thok's grunts, the orphans' charms) help → `blade_scattered` (**removes the Fel Fire lair action**) |
| 334 | The Planning Fire | **the choice** | Old Quillmother Sowtusk: choose one plan (below). Three tribes allied: title *of the Three Tribes* |

Main quest stage: **plan**. Side quest: **Letters for the Warchief**.

### Act V - Orgrimmar (46, level 7): the heist and the Warchief

| # | Scene | Kind | Ways through |
|---|---|---|---|
| 335 | The Gate of Orgrimmar | infiltration | **Opens differently for each plan** (below); also the rider's pass or Gar'Thok's word |
| 336 | The Confiscated Feast | social / sabotage | Give the feast to the Valley of Strength → `valley_feast` |
| 337 | The Drag Fence | investigation | Kizzle Quickfinger's ledger → `presents_recovered` |
| 338 | The Snowfall Sentries | combat | **Absent** with the sappers' plan (you come up under them). Clearing it removes the Honor Guard call |
| 339 | The Great-father's Cage | rescue | Jailer Gorka: free Great-father Winter (`greatfather_with_us`); Metzen's bells (`greatfather_bell`) |
| 340 | Eitrigg's Watch | investigation | Eitrigg tells you of Snowsong (`thrall_heart_known`); Mangletooth carves a white wolf (`new_wolf`) |
| 341 | The Tree in the Hold | stealth / heist | Cut the Thornheart loose (`tree_saved`); unseen → `tree_quiet` (title *the Unseen*) |
| 342 | The Warchief of Winter | **finale** | See section 7 |

Main quest stages: **inside**, **warchief**. Side quests: **The Warchief's Heart**; **Quilla's Lanterns** (ends here).

### The side quests

| Quest | Begins | Ends with | Reward |
|---|---|---|---|
| Three Tribes at One Fire | Thorn Road | Razormane, Bristleback and the Durotar Razormane all allied | potions; title *of the Three Tribes*; a milestone |
| The Great-father's Reindeer | Gold Road | Great-father Winter freed in Orgrimmar | cookies |
| Letters for the Warchief | Razor Hill | the letters read in Grommash Hold (journal line changes with the ending) | - |
| Lanterns at the Crossroads | Crossroads | decorations saved and the carol sung | cookies; a milestone |
| Quilla's Lanterns | the Downs | the tree comes home | cookies |
| The Warchief's Heart | Orgrimmar (Old Karg) | the white wolf carved | potion |

### The act climaxes

Every act ends on a boss with phases, its own hazards, and allies from that act's road (the lair's `aid` / `mend`
entries, each `if:` a story flag). Hazards can be put right earlier in the act (`story:`). The climaxes pay the act's
biggest XP; the totals per zone are unchanged.

| Act | Climax | Phases | Hazards (put right by) | Allies (if) |
|---|---|---|---|---|
| I | 304 Old Snoutmother | The Crown Slips (50%) | Swinging Lantern, Frozen Wallow, Blind Charge, Piglets! | Grumblesnout (`grumble_told`), truffles (`sacks_saved`) |
| II | 316 Kennelmaster Grizzlerump | Off the Chains (50%) | Taurajo Wakes (`taurajo_looks_away`), Snare Chain, the pack | Kragtusk (`razormane_allied`), the clockwork boar (`mangletooth_freed`), Hoggra's poultice (`bristleback_allied`) |
| III | 327 Foreman Grizzik | Light It Anyway (60%), BIG BOOM (25%) | Powder Keg, Lantern Firebombs (`decorations_saved`), Sludge, Rocket Rain, hired hands | Zuvrak (`wind_riders_free`), Metzen (`metzen_freed`), Khan Ruuk (`kolkar_sworn`), the carol (`crossroads_rallied`) |
| IV | 333 Searer Krazz | The Fel Gate Opens (50%) | Fel Fire, Shadow Chains, Dust Devil, initiates | Kreenig (`durotar_razormane`), Gar'Thok's grunts (`garthok_pass`), the orphans' charms (`letters_carried`) |
| V | 342 The Warchief of Winter | see section 7 | | |

### The quillboar

The heroes are quillboar, and the scenes treat them that way: each tribe has its own options (no roll, the tribe as the
requirement) - the Razorfen's Pine-Cone Hat and Procession Hymn, the Razormane's squeal, stare and spit-and-bow
manners, the Bristleback's grub currency, thorn-mud tasting, tauren-calf impression and full-spine hugs. Thornfeast has
customs of its own: the sacred sow who leads the procession, bark-wrapped gifts (a really good rock counts), and the
Thornheart's bone-and-berry tinsel - a bone of everyone the tribe has lost, hung on the tree so the dead get a place at
the feast. That last one is the key to the Warchief (section 7).

## 5. Branching

**Three carry-over layers.**

1. **Story flags.** About 60 of them (`rm_story.py`). They open dialogue options (`story:` and `found:` needs), change
   journal lines and rumours, and decide who appears in the epilogue.
2. **Encounters that appear or vanish.**
   - 315 is absent when Ahanu looks away.
   - 338 is absent with the sappers' plan.
3. **The finale's lair actions.** These are removed by earlier deeds:
   - Feast-Breaker by 327.
   - Fel Fire by 333.
   - Honor Guard by 338.

**The plan (334) and its consequences at the gate (335):**

| Plan | Needs | At the gate |
|---|---|---|
| The Masque | `reveler_costumes` | You walk in singing as Winter Revelers. The scene opens on its own node, and the gatekeeper is a performance to win over |
| The Sappers | `black_powder` | You come up under the Valley of Wisdom. The gate scene is a tunnel and a sentry, and 338 never happens |
| The Gift | `durotar_razormane` | Kreenig's band delivers you as a present for the Warchief. You start inside the box |
| Bold | always | You go by the front gate. The full gate scene (passes, Gar'Thok's word, bluff or fight) |

**The heist pays off in the city.** Orgrimmar's scenes have doors that only the road opens (no roll):

| Scene | Opened by |
|---|---|
| 335 Gate | the plan's own opening; Mankrik's rider pass; Gar'Thok's mark |
| 336 Feast | the masquerade (the Revelers are the feast's booked entertainment); a Razormane eating a kodo rib |
| 337 Fence | Pinchcoin's ledger page; posing as Grubjaw's tithe-men (`toll_passed`) |
| 339 Cage | Metzen's bells; the sappers' last fistful of powder in the lock |
| 340 Eitrigg | the orphans' letters; Gar'Thok's regards (`garthok_pass`) |
| 341 Tree | the Great-father; Kreenig's band as "returns" (gift: unseen); the Revelers' "dressing room" (masque); the sappers' tunnel; Zuvrak's wind riders |
| 342 Warchief | the letters, the bell, the wolf, the Thornheart's bones (`tree_saved`); the Intimidation has advantage for the bold plan |

And in the finale's fight every plan brings its own ally, and most of the road's deeds take a hazard away (section 7).

**Reputation.** Razorfen and Horde rep move with peace and fight endings across Acts II-V. The finale moves both the
most.

**Lean.** The Merciful ↔ Ruthless lean moves with violent choices. Hurting Metzen, the orphans' scene and Eitrigg cost
the most.

**Endings.** The ending depends on how 342 ends (section 7) and what was gathered on the way:

- **Peace / redeemed**: Thrall comes to the Downs' fire, Winter Veil is restored across the Horde, and you get the
  milestone *Winter Veil Is Back*.
- **Sour / grudging**: the decree is lifted and the tree returned, but Thrall stays away.
- **Fight / beaten**: the decree is broken by force and the tree returned.
- In every ending, Mangletooth, Great-father Winter and Metzen stand at the Downs' fire, but only those the party
  actually freed.

## 6. NPCs, enemies, items and assets

### Story cast (custom NPC entries, each a re-skin or clone of a stock creature)

| Entry | Name | Role | Look from |
|---|---|---|---|
| 9100001 | Old Grumblesnout | the sentry who slept | Razorfen Battleguard |
| 9100002-03 | Sprocket Snowcrank, Fizzy Tinselgrip | goblin sledgers | Smokywood Pastures vendors |
| 9100004 | Strange Snowman | Kor'kron lookout | Strange Snowman |
| 9100005 | Grunt Thokk | Kor'kron recruit | Orgrimmar Grunt |
| 9100011-12 | War-chief Kragtusk, Razormane Tuskers | Razormane warband | Razormane |
| 9100013-14 | Wheelspin Gearnog, Ugdak | wagon driver and guard | goblin, grunt |
| 9100015 | Seer Hoggra | Bristleback seer | Bristleback Mystic |
| 9100016-17, 21 | Braves Stormhoof and Tallgrass, Commander Ahanu Highwind | Camp Taurajo | tauren brave |
| 9100018 | Gorntusk the Gaoler | jailer | grunt |
| 9100019, 9100091 | Mangletooth | the kidnapped toymaker | Mangletooth |
| 9100020 | Ledger Pinchcoin | goblin quartermaster | Smokywood vendor |
| 9100022 | Kor'kron Escort | enemy | Kor'kron Elite |
| 9100023 | Kennelmaster Grizzlerump | the way out | grunt |
| 9100031-32 | Khan Ruuk, Koldkar Raiders | Koldkar (denned at a hot spring) | Kolkar |
| 9100033, 9100093 | Metzen the Reindeer | the lost reindeer | Metzen |
| 9100034-35 | Taxmaster Grubjaw, Tithe Collectors | the Warchief's tithe | grunt |
| 9100036 | The Abominable Greench | Gold Road boss | Greench |
| 9100037 | Herald Gruff Ironvoice | the decree | grunt |
| 9100038 | Kor'kron Confiscators | enemy | Kor'kron Elite |
| 9100039 | Mankrik | the grieving Crossroads hero | Mankrik |
| 9100040 | Sky-Captain Zuvrak | wind riders | wind rider master |
| 9100041-42 | Foreman Grizzik Boomwhistle, Pyrotechnician | Venture Co. | Venture Co. |
| 9100051-52 | Kreenig Snarlsnout, Razormane Battleguards | Durotar Razormane | Kreenig |
| 9100053 | Gar'Thok | Razor Hill | Gar'Thok |
| 9100054 | Nixxie Copperpinch | Smokywood costumes | Smokywood vendor |
| 9100055 | Matron Gruffhild | the orphanage | Orphan Matron |
| 9100056 | Old Quillmother Sowtusk | the planning fire | Charlga Razorflank |
| 9100061-62 | Gatekeeper Durza, Gate Guard | the gate | grunt, Kor'kron Elite |
| 9100063-64 | Feast-Warden Grakka, Feast-Wardens | the feast | grunt |
| 9100065 | Kizzle Quickfinger | Drag fence | Great-father Winter's Helper |
| 9100066 | Snowfall Sentries | enemy | Kor'kron Elite |
| 9100067-68 | Jailer Gorka Icebrow, Cage-Warden | the cage | grunt, Kor'kron Elite |
| 9100070 | Eitrigg | the Warchief's old friend | Eitrigg |
| 9100071-72 | Kor'kron Treewarden, Ribbonknot | the tree | Kor'kron Elite, helper |
| 9100089 | Kor'kron Honor Guard | the Warchief's summons | Kor'kron Elite |
| 9100090 | The Warchief of Winter | the final boss (Great-father's coat; then Thrall) | Thrall |
| 9100092 | Great-father Winter | caged; then the epilogue | Great-father Winter |
| 9100094 | Thrall | the epilogue (redeemed only) | Thrall |

**Contacts** (friendly, with quest talk):

- Elder Bramblewhisk and Quilla Lanternsnout, in the Downs.
- Snarlwick Burrowfoot, west of Taurajo.
- Ziggle Sparkwhistle, at the Crossroads.
- Grizzle Thornhide, at Razor Hill.
- Pipkin Frostwhistle and Old Karg, at the Orgrimmar bank.

**Camp innkeepers** (9102031-33, `tools/rm_endgame.py` INNS; fire and lean-to in `tools/rm_world.py` CAMPS): a
Razorfen camp beside each Razorfen contact, where the hearthstone can be bound - Mother Mudwallow in the Downs, Burrba
Thistlecoat west of Taurajo, Old Tallowtusk at Razor Hill. Their talk is `rm_camp_inn` (`tools/rm_townsfolk.py`).

**Stock enemies used:**

- Barrens boars, raptors and hyenas.
- Snapjaw turtles.
- Witchwing harpies.
- Southsea / Tiragarde marines (3128, 3129).
- Burning Blade (3197, 3198).

### Items

| Item | Where |
|---|---|
| Red Winter Hat (21524) | the Confiscated Feast |
| Green Holiday Shirt (17723) | the Drag Fence |
| Gloves of the Greatfather (17721) | the Great-father's Cage |
| Green Winter Hat (21525) | the Tree in the Hold |
| Edge of Winter (17704) | the Warchief of Winter |
| Thornspike (6681), Thornroot Club (5587, with 1d2 piercing on hit), Swinetusk Shank (6691), Thornblade (2908) | world finds |
| Potions of Healing / Greater / Superior (118, 858, 1710) | quest stages |
| Gingerbread Cookie (17197), Winter Veil Cookie (21254), Egg Nog (17198), Winter Veil Roast (21235) | quest stages, milestones |
| clue finds: korkron_buckle, waybill, carved_boar, razormane_totem, kolkar_horn, feast_carrots, olgra_ornament | world finds that open dialogue options |

### Winter Veil assets reused

- **Creatures:**
  - Great-father Winter (13445)
  - Metzen (15664)
  - Strange Snowman (13636)
  - The Abominable Greench (13602)
  - Great-father Winter's Helper (15745)
  - Smokywood Pastures vendors (13418, 13420)
  - Orphan Matron (14451)
  - the Great-father display on Thrall (13370)
- **Gameobjects:** 17 props.
  - presents XMasGift01-06 (178428-178433)
  - Present BIG (180798)
  - the Smokywood Pastures cart (178746)
  - XMasTreeLargeHorde01 (178426) as the Thornheart
- **Orgrimmar's own Winter Veil decorations** (event 2) stay up all year as the Warchief's hoard.
- **Items:** the winter hats, shirt, gloves, Edge of Winter, cookies, egg nog and roast.

## 7. The Warchief of Winter (encounter 342)

**Stat block:**

| Stat | Value |
|---|---|
| AC | 18 |
| HP | 180 (for one player; x1.75 per extra player) |
| Doomhammer | +9, 2d8+6 |
| Lightning Bolt | +9, 3d8 |
| Resistance | lightning |
| Legendary actions | 2 a round (more for bigger parties) |

He fights from the throne in Grommash Hold, wearing Great-father Winter's coat.

**Talking: two steps to win him back (node 34201).**

1. Soften him: Insight, the orphans' letters, the Great-father's bell, or the Thornheart's bones (with the tree saved:
   free for a Razorfen, Religion DC 13 for anyone else; it also gives the `bones_told` clue).
2. Give him Mangletooth's carved wolf (`new_wolf`) and persuade him (Persuasion DC 16, advantage if softened). On a
   failure it comes to a **fight**.
3. He asks what to do with the empty place beside him at the feast (34213). Answer with the Thornheart's bones (hang
   the wolf on the tree; needs `bones_told`), the Great-father (if he's with you), Persuasion DC 15 (advantage if
   softened) or Insight DC 14 (sit beside him). Success: **peace** - he takes off the coat and comes to the feast
   (`thrall_redeemed`, title *the Merry*). Failure: a **fight**.

- Intimidation (DC 18; advantage with the bold plan) gives **sour**: he gives everything back and won't look at you
  (`thrall_grudging`, half XP).
- Otherwise it is a **fight**. Winning sets `thrall_beaten` and gives the title *Bane of Winter's Warchief*.

**Three stages (each phase happens once):**

1. **The coat** (100-66%): Exploding Presents, Winter's Grip.
2. **The Disguise Tears** at 66%: the coat splits and he becomes Thrall; heals 2d10.
3. **Winter's Wrath** at 33%: the storm, in the shape of wolves; heals 2d10. Chain Lightning, the Doomhammer Falls, the
   grief-wolves and their howl all wait for it.

**Lair actions** (one a round at the top of the round, picked at random from those still on, never the same twice
running). The friends the party made share the same slot, so every ally is also one fewer hazard a round:

| Lair action | Effect | Off when |
|---|---|---|
| Exploding Presents | 3d6 fire burst | from phase 1 on |
| Kor'kron Honor Guard | calls up to 2 (parties of 2+) | Snowfall Sentries (338) cleared, **or** the sappers' plan, **or** the Valley fed (336) |
| Feast-Breaker | 3d6 fire burst | the Venture Co. rocket (327) spoiled |
| Winter's Grip | STR save DC 15 or restrained | before phase 1 only; off if the Great-father is free (339) |
| Fel Fire | 3d6 fire burst | the Burning Blade (333) scattered |
| Kor'kron Volley | 2d8 piercing burst | the masquerade (the gallery sang along at the gate) |
| Grief-Wolves | calls up to 2 storm wolves (parties of 2+) | until phase 2; off if Mangletooth carved the wolf |
| Howl of the Storm | 2d8 cold, WIS save, wide | until phase 2; off if Mangletooth carved the wolf |
| Chain Lightning | 3d8 burst | until phase 2 |
| The Doomhammer Falls | 4d6 thunder burst | until phase 2 |

| Ally | Effect | Only if |
|---|---|---|
| Kreenig's Surprise | 3d8 to one of his side | the Giant Gift plan |
| The Last Keg | 4d6 fire to one of his side | the sappers' plan |
| The Revelers' Chorus | heals the party 2d8 | the masquerade |
| The City at the Door | heals the party 2d8 | the bold plan |
| The Great-father's Laugh | heals the party 2d6 | the Great-father freed |
| The Greench Drops In | 3d10 to one of his side | the Greench befriended (321) |
| Metzen | 2d10 to one of his side | Metzen freed (318) |
| Zuvrak's Wind Riders | 2d8 to one of his side | the wind riders freed (326) |

A party that came the hard way faces up to ten hazards and one ally. One that prepared everything faces two or three
hazards and up to six friends.

## 8. Achievements and rewards

### Titles (CharTitles 181-186; granted by the encounter rewards)

| Title | For |
|---|---|
| %s, Thornfeast Hero | finishing the campaign (any ending) |
| %s the Merry | redeeming the Warchief |
| %s, Bane of Winter's Warchief | beating him in a fight |
| %s the Unseen | taking the tree unseen |
| %s, Friend of Mangletooth | freeing Mangletooth without a blow |
| %s of the Three Tribes | allying all three tribes before the planning fire |

### Milestones (realm-wide announcements, each with a letter and a gift)

| Milestone | When |
|---|---|
| The Carver Is Free | Mangletooth freed |
| Three Tribes at One Fire | all three tribes allied |
| The Crossroads Sing | rallied and decorations saved |
| Thornfeast Comes Home | the tree returned |
| Winter Veil Is Back | the Warchief redeemed |

### Money and gear

- Coin and the Winter Veil gear from Act V's rewards: the Feast, the Fence, the Cage, the Tree and the Warchief (Edge
  of Winter and the biggest purse).
- Potions and cookies from the quest stages.
- The 28 world finds.
- The Crossroads and Razor Hill vendors' prize stock.

## 9. Testing report (2026-12-04)

### Suites

| Suite | Realm | Result |
|---|---|---|
| Full main-world suite | live (realm 1) | 560 / 560 |
| `combat.` | live and razorman-test | 6 / 6 on each |
| `progress.` | live and razorman-test | 6 / 6 on each |
| `py tools/gm.py --realm razorman-test ".dnd spawncheck"` | razorman-test | all 74 Razorman spawns fine |
| `campaign.two_adventurers` (whole campaign, 2 bots: fighter and wizard) | razorman-test | **PASS**, 360 checks |

New tests added in this round:

- `combat.a_creature_immune_to_players_can_be_fought`
- `progress.the_fallen_still_earn_the_win`

### After the content pass (2026-12-04, evening)

Act climaxes, allies in the lair, tribe options and the heist payoffs, merged with Mason's spell looks:

| Suite | Realm | Result |
|---|---|---|
| Full suite | razorman-test | 572 / 573 |
| Full suite | live | 625 / 626 |
| `.dnd spawncheck` | razorman-test | all 75 spawns fine |

The one failure on each is `upcast.magic_missile_with_a_second_level_slot`, which comes from main's spell code. The
two-bot campaign playthrough (`campaign.two_adventurers`, about three hours) has **not** been rerun since the
climaxes got harder.

### Playthrough history (2 bots, 42 encounters)

| Run | Won | Given up | Stalls/fails | Final levels | Outcome |
|---|---|---|---|---|---|
| 1 | 25 | 13 | 1 + hang at 331 | 5 | stopped |
| 2 | 29 | 12 | 1 (337) | 6 | failed |
| 3 | 20 | 19 | 3 | 5 | failed (partial-path experiment, reverted) |
| 4 | - | - | - | - | died after 2 encounters (session ended) |
| 5 | 28 | 13 | 1 slog (320) + XP bug | 6 | failed |
| 6 | **30** | **12** | **0** | 6 / 6 | **passed**: 0 skipped, 24 walk-overs, 44 wipes, 38/44 potions, 164 min |

Run 6 gave up on 310, 312, 314, 321, 322, 324, 325, 326, 329, 334, 340 and 342. The Warchief (342) beat the
two-bot party three times at level 6.

### Bugs found and fixed

- **Spawns:**
  - Encounter 331 sat on Razor Hill keep's upper floor, so the party couldn't reach it. It now spawns in the
    courtyard.
  - Six more spawns were off the navmesh: 9000142, 152, 162, 612 and the two Gold Road snapjaws. They were moved
    with `.dnd spawncheck fix <reach>` and `tools/apply_spawnfix.py razorman`. Spawncheck has a new reach
    argument that allows a wider search.
- **Untargetable combatants (both campaigns):** stock templates that carry `UNIT_FLAG_IMMUNE_TO_PC` couldn't be
  targeted (SPELL_FAILED_BAD_TARGETS).
  - `MakeCombatant` now clears the immune, non-attackable and not-selectable flags.
  - Razorman cases: Strange Snowman, Mangletooth, Metzen, Matron Gruffhild.
  - Main-campaign cases: Obsidion, Captive Abomination, Captive Ghoul ×2, Orgrimmar Grunt ×4, Orphan Matron
    Battlewail.
- **No XP for the fallen (both campaigns):** `Player::GiveXP` ignores dead players. Characters who died in a
  fight the party won were credited with the win but got no XP. Encounter and ad-hoc XP now pass
  `isLFGReward = true` (in AzerothCore that flag only bypasses the dead check).
- **Harness:**
  - Help-up retries are capped; they used to loop forever.
  - Placement refuses drops onto other floors (`CampaignPut` maxDrop).
  - A bot that can't find a path for 3 turns walks over to its goal.
  - Stall detection is split in two:
    - Frozen (no HP change for 3 min) is a failure.
    - Slog (still going after 10 min) is called off and counted as given up.

### The prologue (2026-12-05)

| Suite | Realm | Result |
|---|---|---|
| `cinema.` (4 tests) | razorman-test | 4 / 4, 371 checks |

- `cinema.the_prologue_is_staged` checks every shot from where the client hangs the camera. It checks the ground
  and the world's models along the line to the subject, and along each glide at a quarter, half and three quarters.
  It also checks that every mark is on the ground (not in a rock) and that every walk has a path no more than about
  a third longer than straight.
- `cinema.the_prologue_is_the_viewers_alone`: only the viewer sees the cast; the player beside them sees none of it.
  Escape skips it and everything goes back.
- `cinema.the_prologue_plays_to_its_end`: at 25× speed, every line is spoken and the scene ends and cleans up.
- `cinema.a_new_hero_sees_the_prologue_before_making_themselves`: the first-login queue, the hello, a /reload in the
  middle, then creation opening when it ends, and `/prologue`.
- `tools/cinema.py` refuses a scene that turns, sits or emotes an actor while it is still walking, because the
  server's facing would stop it short. It also refuses a scene where an actor appears, vanishes or jumps mid-shot
  inside the picture (unless at a cut, or a pickup marked `seen=True`).

Staging problems these caught, all fixed:

- The giant started in a pocket and would have walked 66 m round for a 43 m road, arriving late.
- His first shots looked at him through the roof of the bramble tunnel north of the fire. His entrance is now shot
  from the tree side, down the road, as he comes out of it.
- He, a pup and Thokk would each have been stopped short by a later beat.
- The presents vanished before the looters reached them, and Snoutmother vanished in the middle of the picture.
- A pup's scatter spot was on a rock, and another was off the navmesh.

### Known limitations

- **The prologue's first viewing in the client** (the playtest, 2026-12-05) found two faults, both fixed:
  - **No letterbox and no subtitles.** The addon set `cameraZoomSpeed`, which this client doesn't have (it's a newer
    client's), so the scene's start raised a Lua error before it put anything on screen. The server's camera still
    played. The addon now skips any setting the client lacks, and `tools/smoke_cinema.py` reads the client's real
    setting names from `client/Wow.exe` and fails on any other.
  - **The class choices came up over the scene.** The welcome and the tribe, feat and subclass pickers were pushed at
    login, before the scene. They now wait for it (`CinemaHolds`, `AfterPrologue`), and the scene is queued in the
    login hook, which the core runs before the first-login hook.

  Still not confirmed by eye: how well the shots frame (whether the client's camera swings round behind the camera
  marker's facing, and how the zoom eases), and whether the tree and presents (world models worn as creatures) render.

- **Party size:** `Dnd.PartySize = 4`, and every fight is tuned for four. The two-bot test therefore gives up
  12 of 42 fights and ends at level 6, not 8. A party of four is expected to clear them. Retuning for 2–3 is a
  design decision that is still open.
- **Pathing:** pathfinding fails across large height differences: steps, ramps and Orgrimmar's terraces. The
  harness covers this with walk-overs (24 in run 6). A human player routes around them by hand.
