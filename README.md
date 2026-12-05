# BG3-WoW

Turn-based, D&D 5e / Baldur's Gate 3-style rules on a 3.3.5a client, limited to the 1-60 world.
Fully separate from `C:\dev\wotlk-server`: own database, ports, client patch and addons.

## Run

    Play-BG3.cmd              servers (if not running) + client
    Play-BG3.cmd -NoClient    servers only
    Play-BG3.cmd -Restart     restart the worldserver after a build or SQL change
    Control-Panel.cmd         the host panel in your browser (127.0.0.1:8090, this PC only): server status, start /
                              restart / stop, the party size fights are tuned for, backups and restore, and a full wipe
                              (every character deleted, the world back to the start; backed up first)

Two realms share the login server: the play realm (`server\`, 8086) and the test realm "BG3-WoW Test" (`server-test\`,
8106, its own `bg3_world_test` / `bg3_characters_test`; GM accounts only - the rest see it locked), where the self-tests
run (`tools/test_realm.py setup` makes it, `scripts/start-test.ps1 [-Restart|-Stop]` runs it). Every command below
takes `--realm test`; the panel has a realm picker.
The same from a terminal: `python tools/hostctl.py status|start|stop|restart|client|party [N]|backup|wipe [--party N]|restore FILE`
(`tools/hostctl.py`; the panel is `tools/control_panel.py` + `control_panel.html`). Restart, stop, wipe and restore refuse
while WoW is open on this PC unless forced. Backups go to `backups\` (not in git).

Log in as `burter` / `felweed1` (GM; `dnd` / `dnd` also works). New accounts: `python tools/create_account.py USER PASS [gmlevel]`. Make a dwarf or gnome **Mage** (Wizard), **Warrior** (Fighter), **Shaman** (Barbarian), **Rogue**, **Druid** (Monk), **Priest** (Sorcerer) or **Warlock**; every race starts in Coldridge Valley (`playercreateinfo` in `make_world_sql.py`; only dwarves and gnomes have racial rules).

| Piece | Where |
|---|---|
| MySQL 8.4 (own data dir, port 3308) | `mysql-data\` (password in `db-password.txt`) |
| authserver 127.0.0.1:3725, worldserver 127.0.0.1:8086 | `server\` |
| Core: worktree of `wotlk-server\azerothcore` on branch `bg3` | `azerothcore\` |
| The rules engine | `azerothcore\modules\mod-dnd\` |
| Client (stock MPQs hardlinked, + `patch-D.MPQ`) | `client\` |
| In-game UI addon (source; copied to the client) | `addon\DnD\` |
| Dice / combat log | `server\logs\dnd.log` |

**Razorman Christmas**, a level 1-8 holiday campaign on its own two realms (BG3 Razorman, and a GM test realm): see
`RAZORMAN.md` - set up with `py tools/razorman_realm.py setup`, start with `scripts\start-razorman.ps1 [-Test]`.

## Change things

| To change | Edit, then |
|---|---|
| Rules, spells, AI (C++) | `scripts/build.sh`, then `Play-BG3.cmd -Restart` |
| Monster stat blocks, encounters, dialogue, zones and their level gates | `tools/coldridge.py` -> `python tools/make_world_sql.py`, restart (or `.dnd reload` after editing the tables directly) |
| Spell names, tooltips, visuals, class name | `tools/make_patch.py` -> `python tools/make_patch.py`, restart server **and** client |
| Server settings | `tools/make_configs.py` -> `python tools/make_configs.py` |
| Addon | `addon/DnD/DnD.lua`, copy to `client/Interface/AddOns/DnD`, `/reload` |
| Sounds (which file plays for which moment) | audition and plan in `data/sound_studio.html` (`python tools/make_sound_studio.py`; clips suggested from new packs are `tools/sound_suggestions.py`; its "Generate prompt" lists the changes), then `CUES` in `tools/make_sounds.py` -> `python tools/make_sounds.py --preview`, copy the addon, restart the client (new files need a full restart) |

Wizard levels 1-6 (`MAX_DND_LEVEL`): `DndLevels.cpp` - subclass at 2 (Abjuration: Arcane Ward / Evocation: + INT to
evocation damage), 2nd-level spells at 3, an ASI (+2, or +1/+1) or feat at 4, 3rd-level spells at 5, subclass feature
at 6. Each level-up shows a popup in the addon with the choice buttons. `.dnd level N` jumps to a level for testing.

**Multiclassing** (BG3 rules: any class at any level-up, no ability prerequisites). The WoW class is the first class;
each level from 2 up is taken in a class the player picks (`Sheet.track`, the `classes` column of `dnd_character`; a
legacy character's track fills with its first class). Features, resources, subclasses and ASIs go by class level
(`ClassLevel`; subclasses are a comma list); saves come from the first class; hit points are the first class's die,
then each level's own; the full casters' levels pool into spell slots (`CasterLevel`) and a warlock's pact slots sit
beside them (`AtPactLevel`); each class casts with its own ability (`CastingClass`); Extra Attack doesn't stack. Self-test
bots put pending levels into their first class. **Respec**: Brother Marrow unmakes a character outside a fight for
50 gold a level (`Respec`, `RespecCost`): class levels, subclasses and picks go, skills learned in the world and finds'
boons stay, and the builder and the level-up choices run again.

**The UI is built into WoW's own windows** (`DnDClasses.lua`, `DnDCharacter.lua`): the Talents micro button (and N,
and `/classes`) opens **Classes & Levels** - the level track, each class's features by level, the respec fee, and an
All Classes tab to compare and take a level in one (it pulses when a level waits for its class). The Character
window's Skills tab is the **Sheet**: abilities, saves, skills, senses, features and traits on parchment; the
Character tab's level line shows the class split. Server lines: `CL^`, `CF^`/`CN^`/`CE` (`PushClassInfo`), `LP^class`.

GM commands: `.dnd sheet`, `.dnd rest`, `.dnd fight` (selected creature), `.dnd endturn`, `.dnd setup` (re-give the kit and bars), `.dnd reload`,
`.dnd resetfights` (every encounter alive again), `.dnd restart` (level 1, nothing cleared, fights reset), `.dnd progress` (list encounters).

Progression: encounters belong to a zone (`dnd_zone`) and pay their XP once per character. Coldridge Valley's seven
encounters add up to exactly 300 XP = level 2. Borders between built zones are open: a character who walks into a zone
above their level is warned once (the zone's `gate_text` and a banner) and the fights there are simply harder. Zones not
built yet (level 99) are shut and turn everyone back. GM mode (`.gm on`) ignores them.

Dialogue: an encounter with a `dialogue_node` spawns friendly and opens a conversation when you walk up or right-click.
Options can carry a skill check (d20 + ability + proficiency vs DC; nat 20/1 always pass/fail) and lead to another
node, the end of the talk (0), a fight (-1) or a peaceful resolution (-2, full XP). Written in `tools/coldridge.py`.
A rolled check's outcome (the next line, creatures walking off, the fight or the peace) waits `ROLL_REVEAL_MS` (2.8 s,
`DndDialogue.cpp`) for the addon's d20 to show SUCCESS / FAILURE; leaving mid-roll plays it out at once (self-test bots
don't wait).
Conversations are shot like BG3: the server stands you at talking distance and turns you toward whoever a line is
about; the addon frames each line around your character (`shot` in `tools/coldridge.py`: `close[:N]` = your point of
view on member N, `ots:N` = your reaction while facing N, `wide`, default over your shoulder) with letterbox bars.
Shot distances/angles: `SHOTS` in `addon/DnD/DnD.lua`.
Several players: a fight takes in everyone within the encounter's join range when it starts, and anyone who walks into
that range later (`TryJoin`); a player outside the fight who aims a spell or shot at someone in it (or a blast's ground
into it) joins instead of casting (`JoinFightOf` / `JoinFightAt`, from `spell_dnd_generic::CheckCast`). Joiners roll
initiative and wait for their turn; creatures pick targets among every player in the order; an ad-hoc fight splits its
XP among the players in it, while a real encounter won - fought, talked down or taken unseen - counts for everyone
online: its whole XP and the clear, wherever they are (`ShareEncounterWon`; the self-test's bots only ever share with
each other); a player who leaves doesn't end it for the rest. Between turns players are rooted; a client that walks
anyway is put back (`OnPlayerMoved`; a shove is let through). Conversations: players
within 20 m of someone talking (or who right-click the busy talker) watch it on their own panel, read-only - lines,
options and rolls, the option the talker's mouse is over (`DH`), and their pick strobing a moment before the answer
plays (on the talker's panel too) (`sWatch`, `WatchScan` in `DndDialogue.cpp`, `DW` in the addon); Escape closes it
until that talk ends, walking 30 m off closes it, a fight pulls in everyone in join range and ends
their talks. A villager's chat isn't watched by whoever is near: players within 20 m are offered a "Listen in" button
(`OfferListen` / `ListenIn` in `DndDialogue.cpp`, `DL` / `DLX`; the button is `addon/DnD/DnDListen.lua`) that watches it the
same way - no right-click on the villager, which would start a talk of your own. A game at a tavern table is offered the same way
("Watch the game": `UpdateTavern` / `TavernWatch` in `DndTavern.cpp`, `DLG` / `DLGX`, then `GV` and the table's own `GO` / `GS`, read-only in
`DnDTavern.lua`); a find's minigame stays the player's own, but players within 30 m are told who's at it and how it went
(`TellNearby` in `DndTreats.cpp`). Closing a villager's chat on its last line (Escape, walking off) ends it as that
line would: a failed check stays failed (`SettleTownTalk`). Talker groups that would stand friendly are neutral with a talk cursor between fights (`TalkerAtRest`), so
any player can attack them: a right-click talks, an attack starts the fight (mid-conversation too). Party tuning:
every encounter is written for one and tuned for a fixed party of 1 - 4, whoever actually turns up - no creature is ever
brought in for the party. The host picks it (`.dnd party N`, `tools/hostctl.py party N` or the control panel: live, saved in
`characters.dnd_server_setting`); without a choice, `Dnd.PartySize` in worldserver.conf (`make_configs.py`). Each
encounter is worked out for every size ahead of time (`tools/balance.py`, spoilers -> `dnd_party_tuning`, and
`dnd_lair.party_min`): a group's hit points x(1 + 0.5(n-1)); a lone creature's x(1 + 0.75(n-1)) and n-1 legendary
actions a round (a swing or shot at the end of someone else's turn, back at the start of its own); casters one more use
of each spell for 3+; each zone's boss encounters a lair action for 3+ (the boss's element, else the place's: frost,
scree, mire, dust...) and a call for one more of its people for 4; a capital boss's reinforcements not for one. Damage
isn't scaled (`TunedPartySize`, `GetPartyTuning`, `Reinforce`, `ScaleForParty`, `LegendaryAfterTurn` in `DndCombat.cpp`;
damage taken carries over). Tests: `selftest.py party.`. The self-test tunes for 1 unless a
test asks (`SetTunedPartySize`); the campaign plays the setting. A lair's call is a boss's own move, not party help. XP isn't
scaled: a real encounter pays every player in it, so a zone is still one level per character. Tests:
`selftest.py multi.`.
The spell jig (GM: `.dnd jig`; `DndJig.cpp`, `DnDJig.lua`): every spell, class action and consumable tested by hand on
the Shimmering Flats. Going in saves your build, level and place and makes you level 6; picking an entry makes you a class
(and subclass) whose kit has it - the sheet's class, not the WoW one - puts it on action button 1 and starts a fight with
three sparring partners: an undead and a humanoid with thousands of hit points and a 1d2 jab, and a 10 HP kobold for
whatever counts hit points. Each of your turns refills slots and resources, health and the item under test. Pass / Fail
and a note go to `server/logs/dnd_spelljig.tsv` (the panel reads it back). Leaving, or logging out, puts everything back
(logged out, you're still on the flats: hearth home). The items come from `dnd_jig_item` (`shops.py`). Test: `jig.`.
NPC placement: `python tools/fix_spawns.py` checks every encounter spawn against the collision data (walkable navmesh
with clearance, sight lines, slope); `fix` moves bad ones to the nearest good spot and writes them back into
`tools/coldridge.py`. It runs over SOAP on localhost:7979 (this server only). `.dnd tour` teleports you encounter to
encounter to look.

Skill checks play a tumbling d20 (sprite sheets `addon/DnD/dice*.tga`, rendered by `python tools/make_dice.py`;
timings in `DICE` in `DnD.lua`).
Map pins (world map + minimap) come from the server; `python tools/make_addon_maps.py` regenerates the map bounds.

Instruments: each character picks one (`addon/DnD/DnDInstruments.lua`, asked once on arrival; `/bg3 instrument` again),
and its sting (`sting_<instrument>` cues) plays when an enemy falls on your turn, its motif (`motif_<instrument>`) when
you settle a talk in peace. Everyone hears whose turn it was / who settled it (the server sends `RZ^<name>` with the
RESOLVED banner; the addons tell each other what they play - prefix `DNDI`, to the group and by whisper to anyone in
your fight). The stings are music clips from Larian
`.pak` audio (Wwise; the paks in `sounds-src/_downloads/larian_pak/`, decoded by `python tools/extract_pak_audio.py` with vgmstream from `sounds-src/_tools/` into `sounds-src/dos2/`, grouped by timbre with `--group`), sorted by
ear in `data/sting_picker.html` (`python tools/make_sting_picker.py`) into `data/sting_picks.json`, which
`make_sounds.py` reads (the first 4 s of each clip).

Sounds: `addon/DnD/sounds/*.ogg` + `DnDSounds.lua`, built by `tools/make_sounds.py` from the source packs in
`sounds-src/`, one folder each: `bg3/` (the BG3 dice recording), `wc3/` (`python tools/extract_wc3_sounds.py` copies
them out of a Warcraft III install, read-only), `wc2/` (Warcraft II .oggs), `oot/` (Ocarina of Time), `bk/`
(Banjo-Kazooie, assigned by ear in `data/bk_picker.html` from `python tools/make_bk_picker.py`, saved as
`data/bk_picks.json`), `sfx/` (a named roguelike SFX pack), the newer packs (`ww/`, `ssb/`, `kirby/`, `smw/`,
`yoshi/`, `mm/`, `tatl/`: any clip goes into a cue as `("pack", "<path under sounds-src>")`) and `soundfont/` (the Majora's Mask N64 soundfont, read by
`tools/sf2.py`; the rune game's ocarina notes come from it via `tools/make_tuning_sounds.py`), plus the client's own
MPQs. While a character's line
types, the addon babbles their `<voice>_babble` syllables (or the shared `babble`), Banjo-Kazooie style. `data/sound_preview.html` auditions every cue.
Talkers bark by name (`VOICES` in `DnD.lua`). `DnD.lua` is at Lua 5.1's 200-local limit for the main chunk:
put new helpers in a `do ... end` block or a table.

Zone gates: a portcullis across the way into a closed (level 99) zone (`GATES` in `tools/coldridge.py`; empty today -
the last one, at the Gates of Ironforge, came out with the city), in phase `1 << zone id`; players below that zone's level get the phase added, so they see and bump
into it. A zone's gate comes out when the zone is built. Place one with
`.dnd gateprobe x1 y1 z1 x2 y2 z2` (GM/SOAP): it walks the navmesh route and prints where the zone/area changes, how wide
the way is every 5 m and where a roof starts. Behind the gate, the old zone-line check still turns people back.

Treats (small discoveries, unmarked on the map): content per zone in `tools/treats_<zone>.py` (spoilers), built by
`tools/make_treats_sql.py` (run by `make_world_sql.py`). Each sits on a stock spawn point - an old herb/ore/chest
spawn, a lone quest giver, or a deleted monster camp - listed by `python tools/treat_anchors.py X1 X2 Y1 Y2`; nothing is
hand-placed. Engine: `DndTreats.cpp` (passive Perception on approach, or a roll when the tell is clicked).
Coldridge is laid out the newer way, with props: each find stands on a spot picked on the real terrain (`at`; candidates
from `python tools/find_spots.py X1 X2 Y1 Y2` - flat, dry ground against a cliff, boulder or trees, clear of fights,
towns and fences; `python tools/zone_map.py` draws a zone's relief, fights and finds), its tell is a model from the
client's 24,000 (`tools/props.py`: GameObjectDisplayInfo rows of our own, 12000 up, written by `make_patch.py`), and a
few more models dress the spot (`props`, sizes in metres). Our own models (Meshy) go in `assets/props/*.glb` and
`props.CUSTOM`: `tools/make_m2.py` makes static M2s of them, packed into patch-D. `python tools/props.py` measures new
stock models once (slow: tools/props_bounds.json); `python tools/scene_shots.py coldridge [ids]` renders each find from a
player's-eye view through benilla's scene viewer (`data/scenes/`, spoilers) to check the layout without a server.
`tools/terrain.py` reads the client's ADT terrain: ground height, slope, water and doodads anywhere. `PROPS.md` is the write-up for the crew (the experiment, Kalimdor, Meshy).
One find for everyone: the first character to claim a treat takes it from the world for every other character, for
good (characters `dnd_treat_taken`; the tell vanishes, others are told who got there first), and gets a share of its
gold and items for each player within 30 m to hand out. `.dnd restart` gives back what that character took;
`.dnd treatsback` returns every treat. The self-test's bots keep their own book (they see the world fresh).
[Update] lines in everyone's chat (`Announce` in `DndRules.cpp`): deaths (in a fight or not), finds (worded from the
marker's name and what came out of it - "searched the broken crate in Dun Morogh and came away with ..."), victories,
zones cleared, new levels. Lines about self-test bots go to the jig (`sAnnounced`), never to the world.
`.dnd restart` resets them.
About half of a zone's treats have a minigame (`game` in the treat file), and a zone uses as many different kinds as
its finds suit - 41 kinds, in three addon files that share one panel and drawing kit (`DnDGames.lua`, `DnDGames2.lua`,
`DnDGames3.lua`).
Trials (`trial` in a treat file; `DndTreats.cpp`, panel `DnDTrials.lua`) are press-your-luck finds: past the find's own
check, a ladder of rolls on one stat (a save or a skill) with rising DCs, each rung with a bigger reward. Stop after
any rung and take its reward; one failed roll and it's all lost (the find is missed). The top rung can give a boon for
good - +1 to an ability (Sheet pick `boon:WIS`) or a resistance (`boon:resist:Poison`, `BoonResists`) - so trials are
rare: a few in the world, never two boons of a kind in a zone. Rewards per rung: `gold:<copper>`, `item:<id>[x<n>]`,
`skill:<name>`, `abil:<STR..CHA>`, `resist:<type>`.
Payoff games come after the find and can't be lost (`DndTreats.cpp` `PAYOFF_GAMES`): `geode` / `ice` (click to crack
it open), `dig` (brush the snow away - earth outside Dun Morogh), `pry` (lever the nails out of a lid), `pan` (swirl
the silt out), `sift` (shake the sieve), `shards` (drag a broken tablet's pieces into its outline), `knots` (drag pegs until no ropes
cross), `mosaic` (turn the tiles of a map until it's whole). Everything else is a
puzzle, opened only on a passed check, failed when it runs out of tries, easy or hard by the treat's DC (15+ is hard;
`song` by whether you know the air): `runes` (repeat the sequence), `lock` (set each pin on the shear line), `tune`
(tune each crystal against a root until the beating stops - tones pre-rendered by `tools/make_tuning_sounds.py`),
`song` (a four-note air, known or guessed with Mastermind marks), `dial` (a safe: each number dialled the other way from the last,
the notches beside a gate click too), `slide` (the zone's own map, torn into sliding tiles), `pipes` (turn channel stones to join a spring to a
basin), `wards` (glyphs that flip their neighbours: put them all out), `pairs` (memory tiles), `sticks` (lift beams off a
heap, never one with another across it), `wire` (draw a probe along a groove without touching the sides), `pour` (fill
vials to their marks; the stream runs on after you let go), `fish` (reel while holding the line's tension in a band),
`cipher` (letter wheels that turn their neighbours: spell the word), `tracks` (read a trail across a field of crossing
tracks, print by print - another of the quarry's kind crossed it: stride and heading tell them apart),
`shells` (watch the cup), `forge` (work the bellows to hold the heat in a band), `mirror` (turn mirrors to bend a
sunbeam onto a crystal), `scales` (match an idol's weight in few weighings), `drum` (strike as each ring closes),
`stack` (drop swinging stones into a cairn), `maze` (tilt a tray to roll a marble round the holes), `rats` (catch the
one with the ring), `dive` (one breath: down for it and back), `climb` (grab the hold that flashed before your grip
gives), `smoke` (hold smoke on the bees as they anger), `floor` (cross a trapped floor by its counts), `dye` (mix drops
to a swatch's colour), `crates` (slide crates aside to free the chest), `sneak` (cross a room outside a lantern's
sweep), `sling` (aim and time a throw), `stars` (find the chart's figure in the sky). A find's texts should fit its game.
Sprites: `python tools/make_treat_sprites.py`, `make_treat_sprites2.py` and `make_treat_sprites3.py` (-> `addon/DnD/games/*.tga`); sounds: the
`game_*` cues in `tools/make_sounds.py`. `python tools/smoke_treat_games.py` plays every game offline against a mocked
WoW UI - each one won, each puzzle also lost (the later sets' players are in `smoke_treat_games2.py` / `3.py`, reading
the `DnDGame_State` each game exposes; name a game or two to run just those); `/dndgame <kind> [hard]` opens one in game (no reward).

Classes: the WoW class picked at character creation sets the D&D class - Mage = Wizard, Warrior = Fighter, Shaman =
Barbarian, Rogue = Rogue, Druid = Monk, Priest = Cleric, Warlock = Warlock, Paladin = Bard, Hunter = Druid (the Death
Knight is disabled; the sorcerer, who used to be on Priest, was retired for the cleric - its rules are still in the code; `CharacterCreating.Disabled.ClassMask` in `tools/make_configs.py`; the client shows the D&D names via
ChrClasses.dbc, and CharBaseInfo.dbc opens all nine to dwarves and gnomes - `make_patch.py`; their start rows are
`2026_11_11_02_dnd_classes.sql`, `_03_dnd_warlock.sql` and `2026_11_14_00_dnd_bard_druid.sql`). Bard (CHA, Lore / Valor at
3): Bardic Inspiration (a held die that goes on the ally's next attack, save or check that would fall short), Vicious
Mockery, Healing Word, Cure Wounds, Thunderwave, Dissonant Whispers, Faerie Fire, Hold Person, Shatter, Hypnotic
Pattern; Jack of All Trades, Song of Rest, Expertise, Font of Inspiration; Lore's Cutting Words (automatic) and Magical
Secrets, Valor's martial weapons and Extra Attack. Druid (WIS, Land / Moon at 2): Produce Flame, Shillelagh, Entangle,
Moonbeam (burns at turn start; cast again while held to move it, no slot), Call Lightning (free recasts while concentrating), Barkskin (Land), the heals; Wild
Shape (`sForms` in `DndClasses.cpp`: the beast's AC, attacks and speed, its HP as temporary HP in front of yours; the
Moon's bonus-action shape and bigger beasts), Natural Recovery, Land's Stride. Cleric (WIS, Life / Tempest at 1): Sacred
Flame, Toll the Dead, Bless (a d4 on attacks and saves that would fall short), Guiding Bolt, Inflict Wounds, Shield of
Faith, the heals, Aid, Lesser Restoration, Prayer of Healing, Hold Person, Spirit Guardians (an aura that moves with you),
Mass Healing Word; Channel Divinity (Turn Undead - Destroy Undead at 5; Life's Preserve Life, Tempest's Destructive
Wrath); Life: Disciple of Life, Blessed Healer; Tempest: martial weapons, Wrath of the Storm (automatic), Thunderwave,
Shatter, Call Lightning, Sleet Storm, Thunderbolt Strike. Armour Class: only the chest sets the base, a shield adds 2,
small values (magic rings, cloaks) add; stock armour off the chest doesn't count.
More spells on the 5e lists, each built on a mechanic already in the engine (`KitHas` says who knows them): cantrips
Chill Touch, Acid Splash (the target and one neighbour), Poison Spray; Ray of Sickness, Witch Bolt (free recasts while
the arc holds - automatic on the same target), Sleep (a hit-point pool, weakest first, out until hurt), Heroism; Cloud
of Daggers, Web, Blur; Fear (a cone), Stinking Cloud, Hunger of Hadar, Sleet Storm. The lasting areas (Moonbeam and these)
act on a creature starting its turn inside (`AreaTurnStart`); Thunderwave and Hypnotic Pattern are on the wizard's and
sorcerer's lists too, Ice Knife on the druid's. Tests: `selftest.py spells.`, `bard.`, `druid.`. A third batch (spells
201701-201737, `spells3.`; no reactions): cantrips Thorn Whip (pulls 3 m), Frostbite, Mind Sliver (-1d4 on the next save),
Word of Radiance and Thunderclap (everything right beside you), Infestation, Primal Savagery, Blade Ward, Create Bonfire;
1st Command (a lost turn), Hideous Laughter, Bane, Earth Tremor, Catapult, Chaos Bolt (sorcerer; a double leaps),
Sanctuary (a foe saves WIS to attack the ward: `SanctuaryHolds` in `PickTarget`), Color Spray (a pool, blinded); 2nd
Spiritual Weapon (strikes again free each turn), Acid Arrow, Blindness, Mirror Image (a d20 sends attacks at a double, in
`AttackRoll`), Mind Spike, Snowball Swarm, Flaming Sphere (a ball of fire you can see - `tools/summons.py`, `SyncSpheres` - with a turn of its own after its caster's: End Turn hands it over, a free recast rolls it up to 9 m and rams the first foe in its way), Ray of Enfeeblement; 3rd Haste (lethargy when it ends), Slow,
Dispel Magic (a friend's conditions, or a foe's own spells), Thunder Step, Tidal Wave, Aura of Vitality, Revivify (a friend
who fell in this fight). Their lasting conditions run in `SpellTurnReset` / `SpellTurnStart` (DndSpells.cpp). 4th level
(201741-201751, `spells4.`): Ice Storm, Blight, Vitriolic Sphere, Banishment (ten turns at most), Greater Invisibility,
Stoneskin, Death Ward, Dimension Door, Black Tentacles, Phantasmal Killer, Fire Shield - nobody has the slots before level 7,
so players read them from scrolls (DC 15, +7) and the strongest creatures cast them. Each
class's hit die, saves,
casting ability, subclass level and default build are one row of `sClasses` in `DndClasses.cpp`, which also holds the
class rules (Unarmored Defense, Fast/Unarmored Movement, rage/ki/sorcery pools, Sneak Attack dice, Hide, metamagic, wild
surges). Levels 1-6 of every class are listed in `FeatureText` (`DndLevels.cpp`); actions are `KitHas` / `ResolveCast` /
`ResolveHit` in `DndSpells.cpp` and the clones in `make_patch.py` (fighter 200201-, barbarian 200401-, rogue 200501-,
monk 200601-, sorcerer 200701-, warlock 200801-). Subclasses: Fighter Champion / Battle Master, Barbarian Berserker / Bear Totem, Rogue
Thief / Assassin, Monk Open Hand / Shadow, Sorcerer Draconic (red, white, blue) / Wild Magic, Warlock Fiend / Great Old
One / Archfey (sorcerers and warlocks pick at 1, wizards at 2, the rest at 3). Warlock Pact Magic: `PactLevel` /
`PactSlots` / `SlotToSpend` in `DndClasses.cpp` (every spell takes the one pact slot level and goes off at it; a short rest
restores them). Upcasting for everyone else (`ArmUpcast` / `SlotToSpend` / `CastLevel` in `DndClasses.cpp`, addon
`DnDUpcast.lua`): hold the mouse over a leveled spell and pick a higher slot; the level a spell was cast at is kept
per character and spell (`NoteCastLevel`), so its missiles, its area's turns and its free repeats use it, and a new
spell that scales asks `CastLevel(p, spell->Id, its level)`. Tests: `selftest.py upcast.`, `tools/smoke_upcast.py`.
Invocations (`inv:Name`, two at 2, three at 5) and the pact boon (`pact:Blade|Tome`, at 3) in
`DndLevels.cpp`; Armor of Agathys, Hellish Rebuke and the patrons' damage reactions in `AfterDamage` (`DndSpells.cpp`,
called by `ApplyDamage`). Starting gear (four 12-slot bags each) and action bars: `SetupNewCharacter`. Addon side: `CLASS_SKILLS`,
`RECOMMENDED`, `CLASS_CHOICES` (level-up pages, including the sorcerer's metamagic picks) and the `SPELLS` entries in
`DnD.lua`.

Races: dwarves get Dwarven Resilience (poison damage halved, advantage on poison saves), Dwarven Combat Training (axes,
hammers) and ignore the heavy-armour STR speed penalty (Chain Mail 13, Splint and Plate 15: -3 m); gnomes get Gnome
Cunning; humans Civil Militia (spears, polearms); night elves Fey Ancestry (advantage against charms, no magical sleep)
and Keen Senses (Perception); draenei radiant and necrotic resistance. Every character also picks a subrace at level 1,
before the starting feat (`LP^subrace`, "pick^subrace^Hill Dwarf" -> "subrace:Hill Dwarf"; `sSubraces` and the
`Racial*` functions in `DndLevels.cpp`, the texts in `addon/DnD/DnDRaces.lua`): human Stormwind / Lordaeron / Kul Tiran,
dwarf Hill (Dwarven Toughness, +1 HP/level) / Mountain (+1 AC in medium or heavy armour) / Dark Iron, night elf
Sentinel / Highborne, gnome Rock / Forest, draenei Vindicator / Anchorite - each a resistance, a save advantage, speed or
HP, and a skill. Horde races have no racial rules. Everyone picks a feat at level 1 (below). WoW racial spells are removed. Venomous creature bites: `VENOM` in the
zone file (CON save DC, poison dice, Poisoned on a failure).

Casting creatures (`tools/casters.py` -> `dnd_creature.spells`, "id[:uses],..."): about fifty casters across the zones carry
the players' own spells - cantrips at will, leveled spells a use or two a fight - cast with their own numbers (DC 8 +
proficiency + best mental modifier; +3 proficiency and two cantrip dice from CR 5). `CreaturePlanCast` (DndSpells.cpp) weighs
each spell against the creature's plain attack from where it stands: a crowd for a burst, someone not yet held for a hold,
a friend under half health for a heal, Mirror Image or Blur early; it casts before moving or after (`CreatureAct`), the
players' spell for the look (`CreatureCastVisual`) and `CreatureCastResolve` for the dice (`sCasts`: shape, range, save,
damage, rider, concentration). A creature keeps concentration like a player (damage calls for a CON save; its death ends
it), and what it lays on a player - held, restrained, blinded, frightened, laughing, a command - is saved against at the
start of their turn with the creature's DC (`ConditionDC`). Tests: `selftest.py casters.`.
What creatures carry (`tools/carried.py` -> `dnd_creature.carries`, "item:chance,..."): potions and scrolls, rolled as the
creature joins a fight (`RollCarried`). It drinks a potion under a third of its hit points and reads a scroll when that
spell is its best move (the scroll's numbers); whatever it didn't use is left on its body for the players clearing the
encounter for the first time (`CreatureDrops`, from `Victory`).
What the fallen leave (`tools/loot.py`, spoilers -> `dnd_creature.drops`, "c:chance:min-max" coin and
"chance:item/item:n-m" items): rolled with the leftovers for a first clear and left on the body - the loot window, on a
right-click; the bodies take turns among those players (a group shares each one by its loot rules), and a laden body
lingers 5 minutes. People carry a purse (70%, XP to 3 x XP copper, times `COIN_MULT` by the zone's level: x8 at 1 to x18 at 6), a
bite to eat, a potion (15%, greater ones later), a scroll (8%, a caster 20%), a flask (6%) and from level 4 an
elixir (5%), sometimes their weapon (10%) or a piece of armour (5%); beasts, dragonkin and the undead leave
trophies a merchant pays a little for; elementals next to nothing. Each zone's boss leaders (its two best-paying
encounters, if well above the median) always leave a greater potion, a 2nd-level scroll or a flask, and always a
magic item; whoever leads any other encounter may (15%, a beast 8%), and a person leading one a plain piece (30%).
The magic is the merchants' prize pieces of the zone's level (`tools/premium.py`; they sell for a twentieth of their
price); the finds' and the capitals' own stay theirs. All by creature type and
attack name, so a new zone's creatures get theirs without a list. About 3 - 6 magic pieces and 5 - 9 plain ones a zone (`python tools/loot.py`). A scene talked to peace pays what
its creatures carried instead (`TalkSpoils` in `DndDialogue.cpp`: coin and anything better than grey, half on a sour
note). Finds pay by the zone's level too (`tools/find_rewards.py`: each zone's finds pay one character `TARGET_GP` between them -
7 gold at level 1 to 22 in the capitals - in proportion to the coin written in the treats file, none below half the
average; and about half the item-less finds hold a consumable of the zone's tier, said in their text). Every
magic item in a shop costs 10 gold (`PRICE_GP` in `tools/premium.py`). `.dnd mailall <item> <count> <npc entry>`
mails every character a delivery from that merchant. Tests:
`selftest.py loot.`. Spell scrolls also sit in some finds (`tools/scroll_finds.py`: two or three a
zone, by level, the claim text saying so), and the level 4 - 5 towns' alchemists sell 3rd-level scrolls (500 gp) and two
of them 4th-level ones (1200 gp). Tests: `selftest.py carried.`.

Zones: Coldridge (level 1, `tools/coldridge.py` and its dialogue files), Dun Morogh (2, `tools/dunmorogh.py`), Loch
Modan (3, `tools/lochmodan.py`, `dialogue_lochmodan.py`, `treats_lochmodan.py`; 1800 XP = level 4), Ironforge (also 3:
the city, the other road out of Dun Morogh; `tools/ironforge.py`, `dialogue_ironforge.py`, `treats_ironforge.py`;
1800 XP; the stock city is cleared down to `KEEP` / `KEEP_GUARDS` and its treats stand where the others stood -
`gone:` anchors), the Wetlands (4,
`tools/wetlands.py`, `dialogue_wetlands.py`, `treats_wetlands.py`; 3800 XP = level 5), the Badlands (also 4: the
other road out of Loch Modan; `tools/badlands.py`, `dialogue_badlands.py`, `treats_badlands.py`; 3800 XP; no Alliance
town, Kargath is removed - its scattered camps talk instead, `villagers_badlands.py`), the Arathi Highlands (5,
`tools/arathi.py`, `dialogue_arathi.py`, `treats_arathi.py`; 7500 XP = level 6; Refuge Pointe is the town, Hammerfall
is removed - `HORDE_TOWN`), the Searing Gorge (also 5: the road on from the Badlands; `tools/searinggorge.py`,
`dialogue_searinggorge.py`, `treats_searinggorge.py`; 7500 XP; Thorium Point is the town), Stormwind City (also 4:
after Ironforge, by the Deeprun Tram; `tools/stormwind.py`, `dialogue_stormwind.py`, `treats_stormwind.py`; 3800 XP;
cleared down to `KEEP` / `KEEP_GUARDS` like Ironforge, treats on `gone:` anchors), Elwynn Forest (also 5: through
Stormwind's gate; `tools/elwynn.py`, `dialogue_elwynn.py`, `treats_elwynn.py`; 7500 XP; Goldshire is the town), the
Undercity, Thunder Bluff and Orgrimmar (6, endgame - below; `tools/undercity.py`, `thunderbluff.py`, `orgrimmar.py`
and their `dialogue_` / `treats_` files; no XP; the last two on Kalimdor). The Burning Steppes (with Blackrock Mountain),
Hillsbrad Foothills, the Alterac Mountains, Westfall, the Redridge Mountains, Duskwood, and the Horde lands around the
capitals (Tirisfal Glades, Mulgore, Durotar) are closed (level 99 zones). Zones may share a level (branches): each is worth exactly one level from its own.
`make_world_sql.py` asserts each zone's XP adds up to its level. How to build a new zone, step by step: `CLAUDE.md`.

Weather: `DndWeather.cpp` drives it (the core's random weather is off: `ActivateWeather = 0`). Each open zone has a
climate (Dun Morogh: fog, flurries, snowfall, blizzard; Loch Modan: fog, drizzle, downpour, thunderstorm, gale; the
Wetlands: mostly fog and rain; the Badlands: sun, dust-storms, dry lightning; the Searing
Gorge: heat, smoke, ash-winds; Arathi: clear, windy, with storms) and
turns every 6-14 minutes, building up (a blizzard only after snowfall). Everyone fighting outdoors - players and
monsters - plays by it: movement, ranged penalties and disadvantage, damage (drenched: vulnerable to lightning and cold,
resistant to fire; snow feeds cold and dampens fire), a blizzard's cold each round, a thunderstorm's lightning
strikes, a gale's longer jumps, fog's -5 to passive Perception. Indoors nothing applies. Players outdoors wear it as a
buff (spells 200301-200308; tooltips in `tools/make_patch.py`). `.dnd weather [kind]` shows or sets it for your zone.

Tavern games: innkeepers and tavern hands offer Highroll (3d6, one reroll) and Thane's Twenty-One (blackjack); brewers a
drinking contest (CON saves, rising DC, dwarves have advantage; WoW's own drunk effect). Wagers are any whole silver
from 1 to 25 (a slider; money is shown as the bag shows it - 1 gp here is a WoW silver), a 60-silver purse per villager,
Sleight of Hand cheats that get you banned from that table when caught. About a third of villagers are hot-headed
(fixed per villager): catch one cheating and they swing at you; clean one out and they accuse you (Persuasion DC 13, or
it comes to blows). A brawl is a real fight in which nobody dies - 0 HP is out cold (`StartBrawl` / `BrawlKnockOut` in
`DndCombat.cpp`, the villager fighting with `BrawlerStats` and its own health back afterwards); win it and a cheat's
stake comes back, lose it and you wake up lighter. Server: `DndTavern.cpp` (deals and rolls with `Dnd::D`, so the jig
rigs it); addon: `DnDTavern.lua`; which roles play what: `GAMES` in `tools/townsfolk.py`. `python tools/smoke_tavern.py`
drives the table offline; `python tools/preview_games.py --tavern` shoots the table.

The quests (`tools/quests.py`; each zone's in `tools/quests_<zone>.py`, spoilers; done: Coldridge Valley, Dun
Morogh, Loch Modan, Ironforge, the Wetlands, the Badlands, Arathi, the Searing Gorge, Stormwind and Elwynn - every
levelled zone; the quests pay about a fifth of each zone's level - and the three Horde capitals, whose stages pay
consumables instead of XP and whose quest-givers are the party's two contacts by each portal keeper, `CONTACTS` in
`tools/endgame.py`, the only villagers in those cities): each zone's story as main and side quests of several stages, built on the story below. A stage fires once, in
order, the first time its condition holds (`dnd_story_stage`, `CheckStages` in `DndStory.cpp`): its story effects, items
to whoever did it (and their group nearby; by post if their bags are full), XP to every character once (a ledger,
`dnd_character_stage`; a character who wasn't there gets it at login, like an encounter the story took away). There is
no objective text: the next step is in what the last stage left the party with, and in the villagers - a stage's hints
are rumours only while the story waits on it, and quest-givers are named villagers whose `talk()` lines open when their
condition holds (a settled villager still opens for them: `quest_node`). New conditions: `stage:<quest>.<stage>`,
`reached:<place>` (`dnd_story_place`: walk into it, `UpdatePlaces`), `count:a|b|c>=N`; a talk option may need
`has:<item>[xN]` and a line may `take:` or `give:` it. Every stage can also be reached by playing the zone as it comes,
and a zone's encounters + quest stages are still exactly one level (asserted). Tests: `selftest.py quests.`.
The story (`tools/story.py` -> `make_story_sql.py` -> `dnd_story_*`; server `DndStory.cpp`; addon `DnDJournal.lua`): one
shared world for everyone on the server. Its state - story flags, standing with each faction (-10..10) and a
mercy/cruelty lean (-10..10) - lives in the characters database (`dnd_story_state`). A conversation line's `story`
effects ("flag", "flag=3", "!flag", "rep:ironforge+1", "lean-1") apply once, the first time anyone reaches it; an
encounter's `OUTCOMES` (peace / sour / fight) apply on its first ending. Options `need()` story conditions ("story:x",
"!story:x", "rep:ironforge>=2", "lean<=-2", "resolved:<id>", "found:<flag>" - anyone has taken that find), and so do the Journal's thread entries, alternate
openings (`STARTS`), encounters the story takes away (`ABSENT`: hidden, and counted as resolved for everyone - their
XP is paid), story spawns (`WORLD`, `WORLD_SPAWNS`: hidden in phase 1 << 30 until their condition holds; `CORPSES` are bodies for crime scenes - lying dead, never clickable, usually shown until `resolved:<encounter>`). `MILESTONES` are a thread's turning points: when one's condition first holds, everyone online gets a banner (`YM^`, `DnDJournal.lua`) and every character a letter with a reward from the people involved (`CheckMilestones` in `DndStory.cpp`; ones already true at start-up are mailed quietly; never during a self-test) and villagers'
rumours (`RUMORS`). A new Journal entry tells everyone online. Self-test bots never write it. The Journal: `/journal`,
a key binding, or the book on the character strip - Threads, Chronicle, Standing, Finds. The Chronicle
(`dnd_story_log`) is one shared record of encounters settled, new Journal entries, standing and finds, with who did it.
Clues are shared too: a find anyone took, and anything anyone learned in a conversation, count for everyone. Twelve
threads so far, spanning every zone and the capitals; a find taken refreshes the Journal and the world. `python tools/check_story.py` lists flags read but never set
(and set but never read), and alternate openings that aren't their encounter's own lines. Tests: `story.`.

Encounter wagers: a dialogue option `wager(text, game, stake, win, lose)` (`tools/dialogue_defs.py`; stored as
`req = "wager:<game>:<copper>"`) plays one hand at a table against the talker (`OpenWager`), then the talk goes on:
a win to `win`, a loss to `lose`, a push back to the same screen, a caught cheat to a fight in which the players are
Surprised (`WagerResult`). `pay(text, copper, next)` (`req = "coin:<copper>"`) is a price: shown to those who have it,
taken when picked. `add_to_hub` puts an option into an encounter's hub. About one talker per zone has one.

Art: CC asset packs live in `assets/`, one folder per pack (licences there - don't ship the raw files; `assets/loose/` holds single images).
`python tools/make_tavern_sprites.py` builds the textures from them (gold dragon frame, buttons, bar, card suits,
drinks) into `addon/DnD/games/`; credits in `addon/DnD/CREDITS.txt`. `DnDSkin.lua` puts the dragon frame (nine-slice)
round the treat card, the level-up popup, the minigame panel and the tavern table. The rest is rendered procedurally
(flat-shaded, painted at 4x and scaled down): `make_treat_sprites.py` .. `make_treat_sprites5.py` (the minigames'
sheets, `kit*.tga`; each file's docstring lists its cells), `make_game_backdrops.py` (the minigames' scenes),
`make_tavern_sprites2.py` (the table's coins, candles, game tiles, drinks, slider and ribbon). `python
tools/preview_games.py [games] [--win S | --lose S] [--sheet]` and `--tavern` shoot them offline into `data/previews/`.

Shops: `tools/shops.py` rewrites stock items into 5e weapons, armour and potions (1 gp = 1 silver) and stocks villager
vendors with them; a vendor's talk gets a "(Browse their wares.)" option. Every shop also keeps one prize piece at the end
of its list (`tools/premium.py`, built with the magic items in `make_treats_sql.py`): dear enough to save or gamble for -
about 1000 gp (10 gold) in the level 1 - 2 towns, 1500 at level 3, 2000 - 3000 at level 4, 3000 - 6000 at level 5. A
weaponsmith's is a +1 weapon (later with an elemental rider, at the top +2), an armourer's +1 armour or a +3 shield, a
leatherworker's or physician's gear with effects (attunement), a general or alchemy store's a wand: a spell with 1 - 3
charges, cast like a scroll (no slot, the scroll's DC and attack), every charge back on a long rest (`RechargeWands` in
`DndSpells.cpp`; the wands are stock wands made pack items in Item.dbc by `make_patch.py`). Tests: `selftest.py prize.`.

Special arrows and grenades (spells 201401-201405 and 201411-201415, `ArrowShot` / `Grenade` in `DndSpells.cpp`): bag
items, an Action each. An arrow is a shot with the equipped bow or crossbow (it counts as the Attack action, so Extra
Attack follows) that adds its own dice and effect on a hit: fire (burning - 1d4 at turn start until a DC 10 DEX save),
ice (slowed), acid (-2 AC for two rounds, `corroded`), lightning (arcs to a foe within 3 m), slaying (+2d8 against
non-humanoids). A grenade is thrown at a spot: a 3 m burst, DEX save DC 13 whoever throws it. The arrows are deprecated
stock arrows turned consumable in both `item_template` and Item.dbc (`ITEM_DBC` in `make_patch.py`; ammo would be equipped by
a right-click), the grenades stock engineering bombs. They're sold from Loch Modan on (`ARROWS1/2`, `GRENADES1/2` in
`tools/shops.py`), and they're expensive.

The endgame (level 6, past the last level; `DndEndgame.cpp`, `tools/endgame.py`): the Horde capitals, one zone each,
reached by a portal keeper in Stormwind's Wizard's Sanctum (`npc_dnd_portal`, world `dnd_portal`; level 6 to be sent,
closed capitals listed as not open yet) with a keeper on the far side to send you home, and a graveyard with its Brother
Marrow inside each capital (`KEEPERS`, `PORTALS`, `GRAVEYARDS` in `endgame.py`). All three are built: the Undercity,
Thunder Bluff and Orgrimmar, each with its own boss, title and lair. A zone's encounters stand on the map its file names
(`MAP = 1` for Kalimdor; `ZONE_MAPS` in `coldridge.py`). What's different from a levelling zone:
- No XP. Each encounter pays rewards on a character's first clear instead (world `dnd_encounter_reward`, `REWARDS` in
  the capital's file): coin, consumables, rare magic items; the boss adds a title (`TITLES` in `endgame.py`, a new
  CharTitles.dbc row from `make_patch.py`) and an [Update] to the server.
- Bosses always have legendary actions, even against one player (`LEGENDARY`, the `legendary` column of
  `dnd_encounter`; the party size can add more actions, never creatures).
- Lair actions (world `dnd_lair`, `LAIR`; `LairRound` in `DndCombat.cpp`): at the top of each round the boss's home acts:
  a burst of damage around a player (save for half), a grip (save or restrained to the next round), or one more of
  the boss's people (at most so many at once). One a round, never the same twice running, while the leader stands.
  Each can be switched off by something the party did first: `stop` = `cleared:<encounter>` or `found:<treat flag>`.
- Attunement: only three magic items with effects (`dnd_item_effect`) work at once; a fourth won't go on, and anything
  past the third does nothing (`EachItemEffect`). Their tooltips say so. Plain +1 weapons and armour need none.
- Elixirs (`ELIXIRS` in `endgame.py`, world `dnd_elixir`, `spell_dnd_elixir`): stock elixirs drunk as D&D ones - their
  effects (the magic-item effect kinds) are worn until the end of your next fight, or an hour; one at a time; a Bonus
  Action in a fight. With the Potion of Superior Healing (8d4+8) and the unsold 3rd-level scrolls, they're the
  endgame's consumables: rewards and finds, not shop stock.
Tests: `selftest.py endgame.`.

Flight paths: the gryphon masters in built towns are villagers like the rest; their talk gets a "(Fly somewhere.)"
option that learns their flight point and opens the stock flight map (`TAXI_OPTION` in `DndDialogue.cpp`). Nobody in
the air starts or joins a fight, opens a talk or notices a find, and the zone gates skip fliers.

Townsfolk: every friendly humanoid in Dun Morogh (Coldridge included), Ironforge, Loch Modan, the Wetlands, the
Arathi Highlands, Thorium Point, Stormwind and Elwynn Forest opens a short talk (a role may be limited to one zone -
Menethil Harbor, Refuge Pointe, Thorium Point, Ironforge, Stormwind and Goldshire have their own voices,
`MENETHIL_ROLES`, `REFUGE_ROLES`, `THORIUM_ROLES`, `IRONFORGE_ROLES`, `STORMWIND_ROLES` and `ELWYNN_ROLES` in
`tools/townsfolk.py`; up to 99 roles - node ids 9000-10999, which is why encounter ids 90-109 are never used) on
right-click: one check offered two ways, a small gift for winning it (once per character and villager), no XP, no
fights. A role's gift is its own or one of a few others of about its worth (`GIFT_POOLS` -> `dnd_townsfolk_gift`, one
picked per talk; consumables and coin, never gear); a villager with a gift of its own keeps it. Roles, their lines and gifts, the WoW-only NPCs pruned from the area and the D&D titles are in
`tools/townsfolk.py`; engine in `DndDialogue.cpp` (townsfolk section). `.dnd restart` resets them too. The generic Dun
Morogh roles each have four whole conversations (their own entry plus three in `tools/townsfolk_more.py`), packed
five nodes each into the role's twenty; the opening is picked by spawn from an interleaved list, so villagers of one
trade standing together get different checks, not just a different first line. Ahead of all the roles, each villager
can have a talk of their own: `tools/villagers.py` collects `villagers_<area>.py` (SPOILERS; `P()` in
`villager_defs.py`) - one-of-a-kind villagers keyed `=name` (an exact name match in `TownRoleOf`), nodes from 100000,
and pools for a generic name spawned many times (several whole conversations, one per spawn), nodes from 150000. Each
borrows its gift and tavern games from the role it's `like`. Done: every town zone - Dun Morogh, Ironforge, Loch Modan, the Wetlands, Arathi, the Searing Gorge, Stormwind and Elwynn. The trade roles
are what a villager added later falls back to. A banker's talk offers "(Open your vault.)" (the talk is their gossip menu, so it's the way to the bank).

Guards: the copy-paste Mountaineers / Gate Guards are cut down to one named guard per post, each with their own talk
and gift (`tools/guards.py`, spoilers; they're townsfolk roles keyed by name, listed before the generic guard role).

Combat odds and ends: healing potions cost a Bonus Action in combat (`spell_dnd_potion`, no WoW potion cooldown); WoW
auto-attack is blocked outright (`DndPacketScript` drops CMSG_ATTACKSWING) - only the Attack action attacks.
Dialogue lines adapt to class with `{{caster text|martial text}}` (Wizard/Sorcerer vs the rest) and to where the speaker stands with `[[outdoors text|indoors text]]`;
`.dnd whereis <spawn guid> ...` (GM/SOAP) prints a spawn's area and whether it's indoors, to write lines that fit.
Food (`spell_dnd_food`, the SQL generated from the DBC) heals 10 HP over 30 s and can't be eaten in a fight.
Magic gear (`MAGIC` in `tools/make_treats_sql.py`, effects in world `dnd_item_effect`, summed by `EachItemEffect` in
`DndRules.cpp`): +1 weapons, +1 AC rings and cloaks, and gear for every slot with effects - saves, skill bonuses and
advantage, resistance, an ability score set (headbands), speed, initiative, temporary HP at a fight's start, immunity to
prone or poisoned, flat damage reduction, damage back at melee attackers, extra damage on a hit (bane: one creature
type), a condition on a hit (save), healing on a kill. Hooks: `SaveBonus`, `SkillBonus`, `AbilityScore`, `Speed`,
`MakeCombatant`, `ApplyDamage`, `ApplyItemRiders` (after each weapon hit). Tests: `selftest.py items.`.
No holidays or world events: every `game_event` (Winter Veil, Hallow's End, the Darkmoon Faire, battleground weekends,
fishing contests, invasions...) is switched off for good in `make_world_sql.py` - the real calendar never spawns stock NPCs,
items or quests (test `data.no_holidays_or_events`).
Spell scrolls (`kind "scroll"` in `tools/shops.py`, stock scrolls rewritten to cast a D&D spell): anyone can read one - no
slot, and it goes off with the scroll's own numbers (DC 13 / +5 to hit for 1st and 2nd level, DC 15 / +7 for 3rd:
`ReadScroll`, `CastingMod` in `DndRules.cpp`). 1st-level scrolls at the early towns' supply sellers, 2nd-level in the later
towns; the 3rd-level ones (Fireball, Hypnotic Pattern, Spirit Guardians) aren't sold. Tests: `selftest.py scroll.`.
A claimed treat's tell disappears for everyone (a GameObjectAI `CanBeSeen` in `DndTreats.cpp`).
Throw (200012, an Action, 18 m, on everyone's bar): the main-hand weapon if it's made to be thrown - any dagger or thrown
weapon, else by name (Handaxe, Javelin, Spear, Light Hammer; not a Battleaxe) - with its own dice and swing ability,
proficiency, magic and Tavern Brawler; it comes back to hand (`ThrowableWeapon`, `PlayerThrowAttack`). Creature throws
fly as a rock, spear or hand axe by damage type, and shots as an arrow or bullet (`CreatureMissile`; stock throws draw
an equipped thrown weapon, which creatures lack). A creature a player misses plays its dodge.
Downed and death (`KnockDown`, `RollDeathSave`, `GetUp` in `DndCombat.cpp`; the damage side in `ApplyDamage`): 0 HP in a
fight knocks a player down (alive at 1 HP, lying there, can't act; only damage past 0 as big as their whole HP kills
outright). Death saves on their turns (10+; three successes stable, three failures dead; natural 20 up at 1 HP, natural
1 two failures); damage while down is a failure (two from within reach); creatures ignore the downed. Help (200010, an
Action, next to them; on every class's bar) makes them stable in a fight (still down: no more saves) and gets them up
at 1 HP after one; healing gets them up with what it heals; a healing
potion used while a friend is targeted (18 m, in sight), or clicked on the throw bar, is thrown to them
(`spell_dnd_potion`): a Dexterity roll against 10 - caught, it heals; missed, it smashes and is lost. A won fight leaves the
downed down (`sDownedOut`) until helped. A Jump out of an enemy's reach provokes like a walk (only Disengage
avoids it). Concentration ends when you go down.
A wipe (nobody left standing) is a reload (`TakeSnapshot` / `Reload` in `DndCombat.cpp`): everyone in the fight, the
dead too, wakes at the nearest graveyard at full HP with their sheet (slots, per-rest resources) and consumables as
they were when they entered it; the encounter resets whole (its fallen come back, the extras go, a talker's grudge
from that fight is forgotten). A single death in a fight the others win stays a death (Brother Marrow). It is only a wipe
if nobody is left standing nearby either: with someone alive and on their feet within 120 m outside the fight
(`FriendStillStanding` - by who's near, like joining a fight, never by the WoW group), the fallen lie where they fell
rolling death saves for that friend to come and join; once nobody is still dying (stable or dead), the creatures "leave
you for dead" - the encounter resets, the stable stay down until helped, the dead wait for Brother Marrow.
While nobody in a fight is standing, the creatures go for the downed (`PickTarget`). A player who dies in a fight while
anyone else is online can't release their spirit (`SPELL_FALLEN`, 200950: a death-persistent prevent-resurrection aura
- the button greys out and the six-minute timer stops) until a friend pays Brother Marrow to raise them; if everyone else
logs off, it lifts and they can release and walk to him (`UpdateFallen`).
Brother Marrow (`npc_dnd_marrow`, dnd_loader.cpp): every spirit healer (entry 6491) is rewritten in `make_world_sql.py`
as a robed skeleton seen by the living and the dead. A living player's right-click lists the dead to raise (2 silver a
level); a ghost who comes within 15 m of him (ghosts are released at his graveyard) is raised free. Either way they
come back beside him at full HP. Corpses turn to bones on release, so there is no corpse run and no spirit-healer
resurrection.
Feats (one free pick at level 1 for every character, any race, on top of the racial traits - stored as `feat1:Name`, kept
by `.dnd restart`, not one of the ASIs - and one at each ASI; BG3's list where the engine has the mechanics): Alert, Athlete, Crossbow Expert, Durable, Elemental
Adept, Great Weapon Master (bonus attack), Heavy Armour Master (fighters), Medium Armour Master (fighters, barbarians), Martial Adept, Mobile, Resilient, Savage
Attacker, Shield Master, Spell Sniper (wizards, sorcerers), Tavern Brawler, Tough, Weapon Master. Server: `sFeatDefs` in
`DndLevels.cpp` (a pick is `feat:Name[:Variant]`; half-feats' +1 is undone by `.dnd restart`); addon: `FEATS` in `DnD.lua`
(keep the two lists in step).
Spellbook tabs: `TABS` in `tools/make_patch.py` (class skill lines renamed; unlisted spells stay in General).

Self-test: `python tools/selftest.py [filter]` (servers running) runs the automatic test jig (`DndTest.cpp`, GM command
`.dnd selftest [filter]`). Headless bot characters with no client (one per class, dwarves and gnomes) cast every
action through the real spell path with rigged dice, so each result is checked against the rule by number.
- no filter: the quick suites (~260 tests, ~12 min) - every action, spell, class and subclass feature, feat, the DBC
  audit, tavern, treats, weather; `flow.*` (fights that could hang: deaths mid-turn, logouts, unreachable enemies, two
  players, defeat and escape); `levels.*` (every class and subclass levelled 1-6 making every pending choice);
  `build.*` (the character builder); `progress.*` (zones, XP, every encounter wired to a zone and stat blocks)
- `world.`: the slow world suites (~120 tests, ~45 min) - every real encounter fought for two rounds and won
  (`world.fight.*`: no creature's turn may hang, the group joins, victory pays the XP) and every conversation walked
  to an ending three ways (`world.talk.*`: checks pass / checks fail / always the last option). The creatures are
  restored afterwards; an encounter with a real player within 200 m is skipped
- `all`: everything; any other text: the tests whose name contains it
Report in `server/logs/dnd_selftest.log`, the run's dice in `dnd_selftest_dice.log`. Bots and test creatures are removed
after each test and nothing is saved. Add a test to `Catalogue()` for every new action, feature or rule.
`python tools/check_trees.py` finds spawns standing inside a tree (the collision check can't).
`python tools/check_treats.py` lints every zone's treats (texts, items, unused clue flags) and prints their balance
(games by kind, DC spread, rewards); run it after editing `tools/treats_<zone>.py`.

The world map (`addon/DnD/DnDZoneMap.lua`; `DnDZones` in `DnDMaps.lua`, from `tools/make_addon_maps.py`): on a
continent, every zone with content labelled with its level, coloured for you (green, yellow one above, red with a
skull further); zones not built yet grey "Closed"; every other zone "nothing here yet". A zone's own map says the same
in a banner at the bottom. Spell icons are each spell's own (`apply_icons` in `tools/make_patch.py`; a condition or
buff a spell lays wears that spell's icon on purpose).
Spell looks (`build_visuals` in `tools/make_patch.py`): new SpellVisual / SpellVisualKit / SpellVisualEffectName rows
numbered on from the stock tables. Fireball flies a bead that bursts where it lands (Flamestrike's eruption, a ring of
fire, a jolt of the camera), Shatter rings out at its point, Ice Knife bursts into frost round its target, Magic Missile
and Scorching Ray fly three darts / bolts (the second and third are looks-only spells the server sends a moment after,
`Volley` in `DndSpells.cpp`). A spell with a missile speed resolves when the missile lands.
The big ones go further. Fireball is a slow high lob (our own SpellMissileMotion script) with a tumbling molten core
inside it. Lightning Bolt is a beam the whole 30 m line (four SpellChainEffects rows drawn as one, to an invisible mark
the server leaves at the line's end, `NPC_BOLT_END`). Call Lightning thunders, then strikes out of the sky 0.7 s later
and brings a passing rain (`BoltRain` in `DndWeather.cpp`). Tidal Wave rolls a great wave with a crest either side. Spirit
Guardians lay a disc of holy light exactly as far as they reach, which goes with their concentration.
Every other spell and class action has a look of its own (`tools/spell_looks.py`, run by `build_visuals`): bolts fly a
missile and burst (Magic Missile's darts corkscrew in, Scorching Ray's rays weave), rays are beams (Ray of Frost, Eldritch
Blast, Witch Bolt, Thorn Whip's vine...), saves land on the target, areas burst at their point as wide as their radius,
lasting areas lie on the ground (a bonfire, a rolling ball of fire, a poison cloud; Black Tentacles' tentacles writhe up
like Hunger of Hadar's), buffs glow and their statuses keep a quiet loop while they last.
Gore: a creature a player's spell kills (not a weapon) bursts apart - a burst sized to the creature (its model's height:
small, medium, large), the killing spell's mark (fire, lightning, frost, acid), pieces flung about for 45 s, and the
body a heap of bones that can still be looted (`SpellKillGore` in `DndSpells.cpp`; the pieces are `tools/summons.py`).
Undead burst into bones; elementals and constructs just fall.
Lasting areas (Moonbeam, Cloud of Daggers, Spirit Guardians...) count rounds, not seconds: a minute is 10 rounds
(`Lasting`, `EndAreasByRound`), and losing concentration ends them sooner.
Magic Missile, Scorching Ray and Eldritch Blast (two beams from level 5) in a fight go one at a time, so they split
however the caster likes (`TakeDart` / `FlushDarts` in `DndSpells.cpp`): the cast pays (Action, slot) and sends the first;
each recast that turn is one more, free, at any target; End Turn, or any other action, sends what's left at the last
one's target. While some are left the spell's buttons show the count and a prompt says so (`addon/DnD/DnDVolley.lua`).
From a wand or scroll, or outside a fight, they all go at once.
Rangefinders, on the new client only (`addon/DnD/DnDRangefinder.lua`; the benilla fork's `bg3_ground.rs` draws them,
`BG3_GroundShape` / `BG3_GroundClear` / `BG3_GetCursorWorldPosition` / `BG3_GetUnitPosition`): point at a spell and its
range rings you and what it covers shows on the ground - a cone ahead, a line through your target, a circle round you or
the target; armed, the template follows the cursor, gold in range and red out of it. The shapes are read from the
spells' tooltips ("a 6 m radius", "a 5 m cone", "a 30 m line", "Range 18 m"; "within 4.5 m" is round you on a spell with
no range, "within 6 m of it" round the target, "within 3 m of where you stood" round you), so new spells need nothing.
Spell ranges are the rules' 18 m and 27 m (our own SpellRange rows), and every area - the core's target search and ours
alike - catches a creature whose body touches its circle on the ground (`InArea` in `DndRules.cpp`), so what the
template covers is what gets hit. `/bg3range` turns them off and on.
Inspect (`addon/DnD/DnDInspect.lua`; `Inspect` in `DndRules.cpp`): the eye on the target frame, `/bg3 inspect` or a key
binding - free, in a fight or out. A passive check, 10 + the better of Perception and the lore for the creature's kind
(Nature, Arcana, Religion, History), against a DC by how dangerous it is (10 / 12 / 14 / 16 by XP): below DC - 5 only what
it is and how hurt; from DC - 5 armour, hit points, speed, attacks; from the DC abilities, resistances, immunities,
vulnerabilities, venom; from DC + 5 the numbers - attack bonuses, damage, spells and uses left, legendary actions, its
weakest save. The eye on the minimap watches: the panel stays open and follows whatever you target, read again
(at most twice a second) as a target's health changes, until it's clicked again or the panel is closed (remembered per
character). Tests: `selftest.py inspect.`, `python tools/smoke_inspect.py` (offline).
Creature tricks (`tools/tricks.py` -> `dnd_creature.tricks`; `TrickOf`, `TrickOnHit`, `CreatureTrickAct`,
`TrickTurnStart` in `DndSpells.cpp`): 5e monster traits and actions given by creature kind and name, for variety more than
difficulty - Pack Tactics, Reckless, Parry, Regeneration (stopped by fire or acid), Undead Fortitude; on a hit Trip,
Pounce, Grab, a paralysing touch; as its Action a roar (frightened), a breath weapon or a web / net (recharge 5-6), sand
in the eyes, a shove; a healing potion when hurt. Every effect has a save; DCs are capped by the zone's level and the first
zone has none. Inspect lists a creature's tricks once your read of it is good enough. Tests: `selftest.py tricks.`.
Scene tells (`tools/tells_<zone>.py`, `dialogue_defs.retell`; `ReadTheScene` in `DndDialogue.cpp`, `dnd_dialogue_tell`):
as a conversation opens, a passive look (10 + the better of Perception and Insight) shows the most detailed tier it
reaches, under the opening line, and teaches its clues - the detail points at the approach that works (advantage) and
away from the one that clashes, and the free looks that used to hand out a scene's answer are checks now. Reading closely
pays and not reading costs: the tell stays pinned above the conversation panel for the whole talk (`DTL^`, `DnDTell.lua`)
and shows as Demeanour in Inspect; a peace reached through an option the tell pointed to (`fits`) earns **Inspiration**
(`Sheet.heroic`: the next failed attack, save or check of yours is rolled again - `SpendHeroic`); a clashing option costs
patience the moment it's picked, rolls at disadvantage, and a failure goes straight to the scene's snap (or its sour end);
and many scenes have a **trap** - a free option that sounds as good as the right one, which only a detail in the tell gives
away. A low tier is true but partial and can point at the obvious answer. Done: all 119 scenes, every zone and capital
(`tools/tells_<zone>.py`). A check is one try: once anyone fails it, nobody gets it again there - not by walking off
and talking again, not a friend (`sFailedChecks` in `DndDialogue.cpp`) - and a failure that only leads to another line
costs a point of patience; patience carries over between talks (`sPatienceLeft`; a fight clears it), and a scene written
without a meter has one of 3 (out of it: they attack). `/bg3 hp` prints every HP this client shows (and logs it on the server beside the true
values) - for a health bar that looks wrong on one screen. Tests: `selftest.py dialogue.a_scenes`.
Throwing (`ThrowFromBag` in `DndSpells.cpp`; the throw bar `addon/DnD/DnDThrow.lua`, opened with `/bg3 throw` or its
key binding; junk in `tools/throwables.py`): anything throwable you carry goes on the bar - spare throwing weapons
(daggers, handaxes, javelins, spears, light hammers: their own dice, proficiency and magic), junk (rocks, bottles, a
skull, an old boot, rotten eggs, a pouch of sand, a weighted net, a heavy stone: an improvised weapon, its dice and
Strength, proficient only with Tavern Brawler, some with a small effect on a hit - poisoned, blinded, restrained, prone,
DC 10) and the grenades - plus the main-hand weapon if it flies (Throw, which brings it back). A click throws it at your
target as your Action (Extra Attack throws again); past normal range out to long range at disadvantage. What doesn't
break lands at the target's feet on a hit, a few metres past on a miss: a glint anyone can click to pick it up
(`go_dnd_thrown`, half an hour). Healing potions are on the bar too, thrown to a friend (see Down, above). The fallen leave junk by what they are (`JUNK` in `tools/loot.py`). Tests:
`selftest.py throw.`, `python tools/smoke_throw.py` (offline).
Falling (`FallDamage`, `PlayerFallMove` in `DndSpells.cpp`): 1d6 Bludgeoning for every 9 m fallen, 20d6 at most, dealt
by the engine - a player's own fall measured from their movement (highest point against the landing; water is no
landing), a creature shoved off a ledge on landing (the shover has the kill). WoW's own fall damage stays at the gate.
Tests: `selftest.py fall.`.
Lasting buffs (`PreBuff` in `DndSpells.cpp`): Bless, Shield of Faith, Sanctuary, Heroism, Haste, Greater Invisibility and
Stoneskin last three fights - the one they're cast in or carried into counts - their icon showing the fights left; Death
Ward until it's used. Concentration still holds them up: another concentration spell, or losing it in a fight, ends
them. A long rest ends them all (`ApplyPreBuffs` hands them to a fight, `CarryBuffs` takes them back a fight fewer,
`ForgetBuffs`). Tests: `selftest.py cleric.`.
The placement review (`/bg3 review`, or `.dnd review [first|stop|good|note <text>]`; GM accounts only; `ReviewMessage` in
`DndPlacement.cpp`, panel `addon/DnD/DnDReview.lua`): the host walks every built encounter group in level order, sent to
a spot in sight of each (about 12 m from its middle, on walkable ground) in GM mode, so nothing aggros and no conversation
opens. Type `good` or a note (Enter), or use the buttons (Good, Note, Back, Skip, Again, Stop); marks go in
`characters.dnd_placement_review` and a walk resumes at the first group nobody has marked. `python tools/review_notes.py`
lists the notes with where each group stands (`--all`, `--test`, `--clear ID` once fixed). Tests: `selftest.py review.`.
Where a roll's numbers come from: every attack sends `RW^<to hit>^<damage>` before its `RA^` (the builders - weapon,
ranged, thrown, off-hand - say what they add: the ability, proficiency or "not proficient with X", a magic weapon,
Archery, Tavern Brawler, Rage, Dueling; AttackRoll adds weather, Bane, Bless, Inspiration, Cutting Words and the reasons
for advantage). The roll card's mouseover shows it. Tests: `selftest.py numbers_come_from`.
The sheet's Active Effects (`addon/DnD/DnDEffects.lua`): the weather (out in it or sheltered, and its rules), every D&D
buff and condition worn with its rule text, and the magic on you - attuned (3 at most), worn but not working, +N weapons
(their "hit rating" line is the bonus), an elixir (`SG^` lines, `SendMagicGear` in `DndDialogue.cpp`). A weather button
on the minimap shows the zone's weather (`W^`), greyed when you're sheltered, with its rules on hover.
Addon: `/bg3` character sheet, `/bg3 log` toggle dice log, `/bg3 sound` toggle sounds, `/bg3 portraits` turn-bar click diagnostics, `/endturn`, `/bg3 reset` window positions (`/d20` too; `/dnd` is WoW's own Do Not Disturb).

## Mounts

Everyone knows their people's mount (WoW's own spell, +60%; `MountSpellOf` in `DndSpells.cpp`, taught by `EnsureKit`).
Between fights only: joining one dismounts (`MakeCombatant`), and nobody mounts in a fight, down, in beast form or
mid-conversation (`CanMount`, from `DndMountScript` in `dnd_loader.cpp`). Test: `selftest.py mount.`.

## Backups and friends

Two private GitHub repos (pushed over SSH): `MasonDarcy/bg3-wow` (this folder: tools, addon, scripts, assets, docs) and
`MasonDarcy/mod-dnd` (the server module, its own repo inside `azerothcore/modules/mod-dnd`). Not in either: the WoW
client, AzerothCore itself (upstream azerothcore-wotlk at d5e818f, untouched), build output, the database, the
third-party sound packs (`sounds-src`) and `db-password.txt`. Rebuilding elsewhere: clone azerothcore-wotlk at that
commit, clone mod-dnd into its `modules/`, clone bg3-wow around it, add a 3.3.5a client and the sound packs, then the
usual tools (`extract_stock_dbc.py`, `make_patch.py`, `make_world_sql.py`, `make_configs.py`, `scripts/build.sh`).

A friend on the home network: the server listens on every address (`BindIP` 0.0.0.0) and the realm hands out
`LAN_ADDRESS` from `tools/server_net.py` (this PC's Wi-Fi address; a client on this PC still gets 127.0.0.1). Once:
`scripts/open-firewall.ps1` (asks for admin; opens 3725 and 8086 to the local subnet only). Their account:
`python tools/create_account.py NAME PASS 0` (0: not a GM). Their client: `python tools/make_friend_bundle.py` copies
the whole client to `C:\dev\bg3-wow-friend\BG3-WoW` (without your logs, cache and settings, with the newest patch,
addon and a realmlist pointing here, a `Play BG3.cmd` and `FRIEND-README.txt`); after a patch or addon change,
`make_friend_bundle.py update` makes `BG3-WoW-update.zip` (about 25 MB) to unzip over it.
To see what friends see: `scripts/make-friend-view.ps1` makes `C:\dev\bg3-wow-friend-view` from the bundle (the game
files hard-linked, so no extra disk; what the launcher and game write to copied, so the bundle stays clean) and a
desktop shortcut, "BG3-WoW (friend launcher)", that opens it through the friends' launcher over the ZeroTier address.
Updates go out by themselves: the friend's `Play BG3.cmd` opens a launcher (`tools/launcher/launcher.ps1`, adapted from
the WotLK project's) that checks it can see this PC and the realm, downloads whatever changed (SHA-256 per file, from
`manifest.json`), launches WoW and keeps checking from the tray while they play (addons: a /reload; the client patch:
staged for the next start). `scripts/start.ps1` publishes on every start (`tools/publish_update.py`: the newest patch,
addon and launcher into `C:\dev\bg3-wow-friend\updates`, the version going up only on a change; a line in `news.txt`
there shows in their launcher) and keeps `tools/update_server.py` serving it on port 8087 (opened by
`open-firewall.ps1`). The launcher's **Razorman Christmas** tick box is for the holiday campaign (`RAZORMAN.md`):
ticked, it fetches Razorman's snow patch (`Extras/patch-R.MPQ` in the update, 78 MB; only then), puts it in `Data\` at
PLAY, checks Razorman's realm (port 8116) and opens WoW on BG3 Razorman; unticked, it takes the snow out again.
The easy way in for a friend who has any WoW 3.3.5a client: send them `http://10.62.26.7:8087/Install-BG3-WoW.cmd` (also
written to `C:\dev\bg3-wow-friend\Install-BG3-WoW.cmd`). It's `tools/launcher/installer.ps1` behind a few batch lines
(`publish_update.py` builds it, address filled in): a window in the launcher's look that checks ZeroTier and the host,
finds their 3.3.5a folder, copies it to a new BG3-WoW folder (never touching theirs; without Cache, WTF, Logs, other
addons, other servers' patches - only the stock MPQs - or an old realmlist), downloads every file in the manifest,
sets the realmlist and a windowed default, puts a BG3-WoW shortcut on the desktop and in the Start menu, and opens the
launcher. Re-running carries on (copied files are skipped by size and time, downloads by SHA-256). Checks from here:
`BG3_INSTALL_PREVIEW=<png>` draws the window, `BG3_INSTALL_TEST=<src>|<dest>` installs with no window or shortcuts.
