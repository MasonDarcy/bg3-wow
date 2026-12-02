# Sharing BG3-WoW: three hosts, one world

Mason, mightmoo and yuri can all **change** BG3-WoW (C++ included) and **host** it. There is **one world**, and it passes
between their PCs like a baton. This file covers what moves where, how to set up a PC, and how a hand-off works.

## What moves where

| What | How | Notes |
|---|---|---|
| Code, tools, addon, generated SQL | git: `bg3-wow` and `mod-dnd` (private, on GitHub) | Commit and push before you hand off: the next host builds from `main` |
| AzerothCore | upstream `azerothcore-wotlk` at `d5e818f`, untouched | `setup-host.ps1` clones it |
| The world (characters, progress, accounts) | `BG3Shared\host\saves\` via Syncthing | `tools/baton.py`; the world *database* is generated from git |
| Who hosts now | `BG3Shared\host\baton.json` | Friend launchers follow its address |
| Boost 1.87, MySQL 8.4, map data, sound packs | Syncthing folders `BG3-boost`, `BG3-mysql`, `BG3-mapdata`, `BG3-sounds` | Send-only from Mason's PC; about 7.5 GB once |
| BG3's DBCs (patched and stock) | `BG3Shared\kit\` | So a new host doesn't need to extract them |
| This PC's paths and name | `local.json` (not in git) | `tools/hostenv.py` reads it; no file = Mason's PC |
| DB password | `db-password.txt` (not in git) | Each PC makes its own |

The sound packs are ripped game audio (Warcraft III, Nintendo, Larian). They're shared only between the three of us in a
private Syncthing folder, never in git.

## Setting up a PC (mightmoo, yuri)

1. Mason adds you as a collaborator on GitHub to `bg3-wow` and `mod-dnd`.
2. In Syncthing, accept the five BG3 folders Mason shares. Mason's PC is your introducer, so they're offered to you.
   Keep the default paths (your user folder). Wait until they're up to date (about 7.5 GB).
3. `git clone git@github.com:MasonDarcy/bg3-wow.git C:\dev\bg3-wow`
4. `powershell -ExecutionPolicy Bypass -File C:\dev\bg3-wow\scripts\setup-host.ps1 -Name yuri -Client "<your WoW 3.3.5a folder>"`
   This installs the tools (Python, CMake, OpenSSL, VS 2022 C++ build tools), writes `local.json`, clones AzerothCore and
   mod-dnd, links the map data, sound packs and your client, sets up your own MySQL on port 3308, builds the server
   (20–60 min the first time) and creates the databases. Re-run it if it stops: it carries on where it left off.
5. Once: `scripts\open-firewall.ps1` (asks for admin) so the others can reach you when you host.

## Hosting: the baton

```
python tools/baton.py              who hosts now, and the newest save
python tools/baton.py release      stop hosting: everyone saved, the world dumped to BG3Shared, servers stopped
python tools/baton.py take         host here: the newest save loaded, the realm pointed at you, servers started
```

- **Hand-off:** the holder runs `release`. Wait a minute for Syncthing, then the next host runs `take`. `take` checks the
  save's size and SHA-256, so it won't load a half-synced save.
- **Only the holder can start the play realm** (another copy would be a stale world). On any other crew PC, `Play-BG3.cmd`
  points the client at the holder and joins their world instead. Friends outside Syncthing use the friend launcher, which
  asks the crew's PCs who holds the baton.
- **If the holder vanished without releasing:** `take --force` loads the last save. Their play since then is lost.
- **The test realm** (`server-test\`) is everyone's own and never moves.

## Before you hand off

- Push your code (`bg3-wow` and `mod-dnd`). The next host builds from `main`, then runs `make_world_sql.py`,
  `scripts/build.sh` and `start.ps1 -Restart` as usual.
- After a C++ change, the next host must rebuild before taking the baton, or the world runs on old rules.
