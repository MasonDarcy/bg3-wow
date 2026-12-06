# Razorman Christmas

A holiday campaign for BG3-WoW on its own two realms, with new characters. Each hero is a quillboar of the Barrens.
Someone has stolen Thornfeast, and the heroes travel north to get it back. The story goes from level 1 to level 8 in
five acts, each act in a new part of the world. It uses the same D&D 5e rules, classes, spells, items, dice, tavern and
treats as the main campaign. **This page has no spoilers.** The full design is in `RAZORMAN-SPOILERS.md`, which is for
the people who build the campaign, not the people who play it.

## Playing it

- Start it with **`Play-Razorman.cmd`** (`-Benilla` for the new client). It starts this PC's Razorman realm, puts the
  campaign's **snow** in the client (Winterspring's snow on the ground, its grey winter sky) and logs you straight
  into **BG3 Razorman**. *BG3 Razorman Test* is the GM-only test realm. The snow is for Razorman only: `Play-BG3.cmd`
  and the other launchers take it out again. The client loads it at start, so if you switch to a main-campaign realm
  from Razorman's realm list, you'll see snow there until you restart with `Play-BG3.cmd`.
- **Joining someone else's Razorman realm:** `Play-Razorman.cmd -Join <their address>` (the same address you use for
  their main realm). It starts nothing on your PC but still puts the snow in your client, so you'll need the snow patch
  built here first (`py tools/make_snow_patch.py --all`).
- **A friend with the friends' launcher** (no copy of the repos): tick **Razorman Christmas** in the launcher and press PLAY. It downloads the snow, opens the game on BG3 Razorman, and takes the snow out again when the box is unticked.
- Make a new character there. Your main-campaign characters stay on their own realm and nothing on this realm touches
  them.
- When a new character first comes into the world, a short opening scene of about two minutes shows what happened the
  night before. It plays before you build your hero. Press **Escape** to skip it. Type **`/prologue`** to watch it again
  at any time when you're not in a fight or a conversation.
- Pick any **Horde race** and any of the nine classes. Whatever race you pick, your hero is a quillboar and looks like
  one.
- At level 1 you choose your **tribe**, which takes the place of the main campaign's subrace:

  | Tribe | Gift |
  |---|---|
  | Razormane | +1 hit point every level, and Intimidation |
  | Bristleback | poison resistance, advantage on saves against poison, and Survival |
  | Razorfen | advantage on saves against fear, and Nature |

  Each class has its own look in each tribe, so no two classes in a party look alike (a multiclass hero looks like
  the class they have the most levels in). Wild Shape and disguises go over the top of that look and come off again.
  Your tribe also has its own ways of doing things: some conversation options are only for one tribe, tagged with its
  name, so a party of mixed tribes sees more ways through.
- Each act ends in a hard fight. The friends you make and the trouble you sort out along the way can change how it goes.
- The campaign runs from level 1 to level 8. Levels 7 and 8 bring 4th-level spells for the full spellcasters, new class
  features at level 7 (such as Evasion), and an ability score improvement or a feat at level 8.
- Most problems have more than one way through: talk, sneak, disguise, sabotage or fight. What you choose carries
  forward. You may earn titles and achievements for the way you solved things, not only for winning.
- The Journal tracks the main quest and the side quests. Townsfolk and contacts along the way have rumours, and those
  rumours change with what you have done.
- The Razorfen keep **camps on the road**, each with a fire, a lean-to and an innkeeper. Talk to the innkeeper to make
  the camp your home: your hearthstone brings you back there and gives you a long rest. They also run the same dice
  and card games as a town inn.

## Hosting it

The two Razorman realms share the play realm's login server, MySQL, map data and build. Each realm has its own world and
characters databases.

| Realm | Folder | Port | SOAP | Databases | Who |
|---|---|---|---|---|---|
| 3 BG3 Razorman | `server-razorman\` | 8116 | 7981 | `bg3_world_razorman`, `bg3_characters_razorman` | everyone |
| 4 BG3 Razorman Test | `server-razorman-test\` | 8126 | 7982 | `bg3_world_razorman_test`, `bg3_characters_razorman_test` | GM accounts only |

- **Set up** (once): run `py tools/razorman_realm.py setup`. It makes the folders, the configs (from
  `tools/make_configs.py`), the empty databases, the realm list rows and the `realms\razorman` source tree, which is
  made of directory junctions. The first start of each realm builds its world database. That takes several minutes.
- **Start / restart / stop:**
  - `scripts\start-razorman.ps1 [-Test] [-Restart | -Stop]`
  - `py tools/hostctl.py start|restart|stop --realm razorman` (or `--realm razorman-test`)
  - the control panel's realm picker.
- **GM commands:** `py tools/gm.py --realm razorman-test ".dnd party"`.
- **Self-tests:**
  - `py tools/selftest.py --realm razorman-test razorman.` runs the campaign's own rules.
  - `py tools/selftest.py --realm razorman-test cinema.` checks the opening scene. It checks that every camera shot can
    see what it points at, that every actor stands on the ground and walks a clear path, and that the scene plays, can
    be skipped and cleans up after itself. `py tools/smoke_cinema.py` checks the addon's half offline: the player's
    camera and name settings come back even after a /reload in the middle of the scene.
  - `py tools/selftest.py --realm razorman-test world.` fights every encounter and walks every conversation.
  - `py tools/selftest.py --realm razorman-test campaign.two_adventurers` plays the whole campaign from level 1 to level
    8. It takes hours.
- **Content:** the content lives in `tools/rm_*.py` (SPOILERS). `py tools/make_world_sql.py` builds both campaigns. It
  writes Razorman's SQL to `azerothcore/modules/mod-dnd/data/campaigns/razorman/sql`, which is the tree that
  `realms\razorman` points the Razorman worldservers at. Any tool runs on Razorman's content with `--campaign razorman`.
  For example:
  - `py tools/check_story.py --campaign razorman`
  - `py tools/check_dialogue.py --campaign razorman`
  - `py tools/cinema.py --campaign razorman` prints the opening scene as a screenplay (SPOILERS).
- **The opening scene** is written in `tools/rm_prologue.py` and built into the same SQL. It also needs
  `py tools/make_patch.py`, because the client patch carries the scene's tree and presents. To play it in game, use
  `.dnd cinema 1` (`.dnd cinema 1 4` plays it at four times the speed). `.dnd cinema stop` stops it.
- **Config:** `Dnd.Campaign = "razorman"`, `Dnd.MaxLevel = 8`, `Dnd.TownZones = "17,14,1637"`. Character creation is
  limited to the Horde races (`CharacterCreating.Disabled.RaceMask = 1101`).
- **The snow:**
  - The ground and sky: `py tools/make_snow_patch.py` builds `data/patch-build/patch-R.MPQ` (only
    `scripts/play-razorman.ps1` puts it in the client). Without arguments it builds only the prototype (the Crossroads and the land around it);
    **`--all`** covers the Barrens, Durotar and Orgrimmar, and that's the one to play with. It reads the stock client MPQs and never writes them; the
    server needs nothing from it.
  - The scenery (snow piles, drifts, snowy bushes, rocks and pines; Razorman's world only):
    `py tools/make_scenery.py` picks the spots from the map tiles into `tools/rm_scenery.json`. Then run
    `py tools/make_world_sql.py`, restart the test realm, and run `.dnd scenerycheck <first> <last>` (the range
    the tool prints). That checks every spot against the server's collision data: indoors, under a roof, in
    water. `py tools/make_scenery.py reject` drops the failures, and lifts spots that landed under Orgrimmar's
    streets up onto them.
  - The weather: light snow most of the time; heavy snow and blizzards no more often than before
    (`DndWeather.cpp`).
- A wipe, backup or restore of one realm never touches the others. For example, `py tools/hostctl.py wipe --realm
  razorman` affects only the Razorman realm.
