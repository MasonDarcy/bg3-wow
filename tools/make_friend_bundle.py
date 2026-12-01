"""Builds what a friend needs to play on this server from another PC on the home network.

    python tools/make_friend_bundle.py          the full client (about 17 GB): C:/dev/bg3-wow-friend/BG3-WoW
    python tools/make_friend_bundle.py kit      for a friend who already has a 3.3.5a client: the mod's files, the
                                                launcher and instructions, zipped: C:/dev/bg3-wow-friend/BG3-WoW-kit.zip
    python tools/make_friend_bundle.py update   just the mod's client files (patch, addon, realmlist), zipped:
                                                C:/dev/bg3-wow-friend/BG3-WoW-update.zip - after a make_patch.py or
                                                addon change, send this and they unzip it over their BG3-WoW folder

The client is a copy of client/ without your logs, cache and saved settings (WTF), with the newest patch-D.MPQ and
DnD addon, and a realmlist pointing at this PC (tools/server_net.py). Instructions: FRIEND-README.txt beside it.
"""
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import publish_update
from hostenv import FRIEND_DIR
from server_net import AUTH_PORT, LAN_ADDRESS, ZEROTIER_NETWORK

ROOT = Path(__file__).resolve().parent.parent
OUT = FRIEND_DIR                       # C:/dev/bg3-wow-friend on Mason's PC (tools/hostenv.py)
CLIENT = OUT / "BG3-WoW"
SKIP_DIRS = ["Cache", "Logs", "WTF", "Screenshots", "Errors"]
README = """BG3-WoW - a turn-based, D&D-rules World of Warcraft (private server, on {host}'s PC)
=====================================================================================

INSTALL (once)
  1. Copy the whole BG3-WoW folder anywhere on your PC (e.g. C:\\Games\\BG3-WoW). It's a complete WoW 3.3.5a client -
     you don't need WoW installed already, and it won't touch any other WoW you have.
     The game runs over ZeroTier (a free private-network app): the launcher's "Get ZeroTier" and "Join network"
     buttons walk you through it; then the host approves you once.
  2. Double-click "Play BG3.cmd". It opens the launcher: it checks it can see the host's PC and the server, downloads
     any update, and the PLAY button starts WoW. (Running Wow.exe yourself works too, without the updates.)

ZEROTIER (once - it's how your PC reaches the host's)
  1. Download ZeroTier from https://www.zerotier.com/download/ (Windows), install it, and say yes to the prompts.
     (Or: start "Play BG3.cmd" - the launcher's "Get ZeroTier" button opens that page.)
  2. Join the host's network. Either click "Join network" in the launcher (say yes to the admin prompt), or click the
     ZeroTier icon by the clock > Join New Network... > paste {network} > Join.
     If Windows asks whether to let this network find your PC, say Yes.
  3. Tell the host you've joined: they approve you once (my.zerotier.com > the network > Members > tick "Auth").
  4. Back in the launcher, click "Check again": the top line should say "Connected - found the host's PC".

LOG IN
  - Use the account name and password you were given. (Account names aren't case sensitive.)
  - The realm is "BG3 WoW". Make a dwarf or gnome (any class - the class picks your D&D class: Mage = Wizard,
    Warrior = Fighter, Priest = Cleric, Rogue = Rogue, Warlock = Warlock, Paladin = Bard, Hunter = Druid,
    Shaman = Barbarian, Druid = Monk). Death Knights are switched off.
  - The first time in, the DnD addon asks you to build your character (ability scores, background, skills), then
    a starting feat.

IT WON'T CONNECT?
  - The server only runs while {host}'s PC is on and the server is started. Ask them.
  - You need ZeroTier running and approved on the host's network. The launcher's top line says where it's stuck.
  - The host's address on it is {address}.
  - In-game addon missing? Character select > AddOns (bottom left) > make sure "DnD" is ticked.

UPDATES
  Automatic: the launcher fetches whatever changed every time you open it, and keeps checking (from the tray, bottom
  right) while you play - new addon files need a /reload in game, a new client patch your next start.
  If the launcher ever can't, you may get BG3-WoW-update.zip instead: close WoW, unzip it into BG3-WoW, replace files.

PLAYING
  - Fights are turn-based: when it's your turn, the bar at the bottom shows your Action, Bonus Action and movement.
    End Turn when you're done. Right-click people to talk; a talk can end in a fight, a deal, or a check.
  - If you go down in a fight, you roll death saves; a friend can help you up, heal you or throw you a potion. If you
    die, you stay dead until a friend pays Brother Marrow (at the graveyard) to raise you.
  - Little glints and odd objects in the world are finds, some with a minigame.
"""


KIT_README = """BG3-WoW - a turn-based, D&D-rules World of Warcraft (private server, on {host}'s PC)
=====================================================================================
This kit turns a COPY of the WoW 3.3.5a client you already have into a BG3-WoW client. Your other server's client
stays exactly as it is.

1. MAKE A COPY OF YOUR CLIENT (once)
   - Copy your whole WoW 3.3.5a folder (the one you use for the other server) to a new folder, e.g. C:\\Games\\BG3-WoW.
     It's a big copy - let it finish. Everything below happens in the COPY only.
   - In the copy, delete the "Cache" and "WTF" folders (fresh settings for this server).
   - In the copy's "Data" folder, delete the other server's own patch files. Keep only these:
         common.MPQ, common-2.MPQ, expansion.MPQ, lichking.MPQ, patch.MPQ, patch-2.MPQ, patch-3.MPQ
     and delete anything else named patch-something.MPQ in "Data" (for example patch-4.MPQ, patch-A.MPQ, patch-Z.MPQ).
     Leave the "enUS" folder inside "Data" alone.

2. UNZIP THIS KIT INTO THE COPY
   - Unzip BG3-WoW-kit.zip straight into the copied folder (the one with Wow.exe in it) and say yes to replacing files.
     It adds our patch (Data\\patch-D.MPQ), the DnD addon, the realmlist, the launcher and "Play BG3.cmd".

3. ZEROTIER
   - You're already on the host's ZeroTier network ({network}) for the other server - the same one works here.
     Just make sure ZeroTier is running (its icon by the clock).

4. PLAY
   - Double-click "Play BG3.cmd" in the copy. The launcher checks it can see the host's PC and the server ("Connected"
     at the top), downloads any update, and its PLAY button starts WoW. It keeps you updated by itself from now on.
   - Log in with the account name and password the host gave you. The realm is "BG3 WoW".

IT WON'T CONNECT?
  - The server only runs while {host}'s PC is on and the server is started. Ask them.
  - ZeroTier has to be running. The launcher's top line says where it's stuck. The host's address is {address}.
  - Strange errors, or the old server's look? Something from the other server is still in the copy: check step 1
    again (the extra patch files in "Data").
  - DnD addon missing in game? Character select > AddOns (bottom left) > tick "DnD".

"""


def kit():
    """for a friend who already has a 3.3.5a client: the mod's files and the launcher, zipped, with instructions"""
    OUT.mkdir(parents=True, exist_ok=True)
    stage = OUT / "_kit"
    if stage.exists():
        shutil.rmtree(stage)
    publish_update.publish()
    shutil.copytree(publish_update.FILES, stage)          # the launcher, Play BG3.cmd, the patch and addon as published
    mod_files(stage)                                       # (the newest patch and addon, and the realmlist)
    readme = KIT_README.format(host="the host", address=LAN_ADDRESS, network=ZEROTIER_NETWORK)
    (stage / "BG3-WoW-README.txt").write_text(readme, encoding="utf-8")
    (OUT / "BG3-WoW-README.txt").write_text(readme, encoding="utf-8")
    zpath = OUT / "BG3-WoW-kit.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in stage.rglob("*"):
            if f.is_file():
                z.write(f, f.relative_to(stage))
    shutil.rmtree(stage)
    print(f"kit -> {zpath} ({zpath.stat().st_size // 1024} KB), instructions: {OUT / 'BG3-WoW-README.txt'}")


def full():
    OUT.mkdir(parents=True, exist_ok=True)
    # robocopy: fast, resumable, and copies only what changed when run again (exit codes below 8 are success)
    cmd = ["robocopy", str(ROOT / "client"), str(CLIENT), "/MIR", "/NFL", "/NDL", "/NJH", "/NP", "/R:1", "/W:1",
           "/XD"] + [str(ROOT / "client" / d) for d in SKIP_DIRS]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode >= 8:
        raise SystemExit("robocopy failed:\n" + r.stdout + r.stderr)
    mod_files(CLIENT)
    # the launcher and what it would download, exactly as published, so a fresh bundle starts up to date
    publish_update.publish()
    shutil.copytree(publish_update.FILES, CLIENT, dirs_exist_ok=True)
    (OUT / "FRIEND-README.txt").write_text(README.format(host="the host", address=LAN_ADDRESS, network=ZEROTIER_NETWORK),
                                           encoding="utf-8")
    shutil.copy(OUT / "FRIEND-README.txt", CLIENT / "FRIEND-README.txt")
    print(f"client -> {CLIENT}")


def mod_files(dest):
    """the newest patch, addon and realmlist into a client folder"""
    patch = ROOT / "data" / "patch-build" / "patch-D.MPQ"
    if not patch.exists():
        patch = ROOT / "client" / "Data" / "patch-D.MPQ"
    (dest / "Data" / "enUS").mkdir(parents=True, exist_ok=True)
    shutil.copy(patch, dest / "Data" / "patch-D.MPQ")
    addon = dest / "Interface" / "AddOns" / "DnD"
    if addon.exists():
        shutil.rmtree(addon)
    shutil.copytree(ROOT / "addon" / "DnD", addon)
    (dest / "Data" / "enUS" / "realmlist.wtf").write_text(f"set realmlist {LAN_ADDRESS}:{AUTH_PORT}\r\n", encoding="ascii")


def update():
    OUT.mkdir(parents=True, exist_ok=True)
    stage = OUT / "_update"
    if stage.exists():
        shutil.rmtree(stage)
    mod_files(stage)
    zpath = OUT / "BG3-WoW-update.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in stage.rglob("*"):
            if f.is_file():
                z.write(f, f.relative_to(stage))
    shutil.rmtree(stage)
    print(f"update -> {zpath} ({zpath.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    {"update": update, "kit": kit}.get(sys.argv[1] if sys.argv[1:] else "", full)()
