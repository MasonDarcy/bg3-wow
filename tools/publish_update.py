"""Publishes the client update that friends' launchers fetch (tools/launcher/launcher.ps1, served by update_server.py).

    python tools/publish_update.py        stage the newest patch, DnD addon and launcher, and write manifest.json

Staged in C:/dev/bg3-wow-friend/updates/files (paths relative to the WoW client folder); manifest.json lists each
file's size and SHA-256 and a version that goes up only when something changed, plus news.txt (write a line there
to tell your friends what's new - it shows in their launcher). scripts/start.ps1 runs this on every start, so friends
always get what you last built. The address and ports come from tools/server_net.py.
"""
import hashlib
import json
import shutil
import time
from pathlib import Path

from hostenv import FRIEND_DIR, SHARED
from server_net import AUTH_PORT, LAN_ADDRESS, WORLD_PORT, ZEROTIER_NETWORK

ROOT = Path(__file__).resolve().parent.parent
UPD = FRIEND_DIR / "updates"           # C:/dev/bg3-wow-friend/updates on Mason's PC (tools/hostenv.py)
FILES = UPD / "files"
UPDATE_PORT = 8087
PLAY_CMD = ('@echo off\r\n'
            'start "" powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "%~dp0Launcher\\launcher.ps1"\r\n')


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def put(src_bytes_or_path, rel):
    """write a staged file only if it differs (keeps mtimes stable)"""
    dest = FILES / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = src_bytes_or_path if isinstance(src_bytes_or_path, bytes) else Path(src_bytes_or_path).read_bytes()
    if not dest.exists() or dest.read_bytes() != data:
        dest.write_bytes(data)


def stage():
    patch = ROOT / "data" / "patch-build" / "patch-D.MPQ"
    if not patch.exists():
        patch = ROOT / "client" / "Data" / "patch-D.MPQ"
    put(patch, "Data/patch-D.MPQ")
    # Razorman Christmas's snow (tools/make_snow_patch.py --all): not in Data/ - the launcher fetches it only for a player
    # who ticks Razorman, and copies it into Data/ at PLAY (and out again for the main campaign)
    snow = ROOT / "data" / "patch-build" / "patch-R.MPQ"
    if snow.exists():
        put(snow, "Extras/patch-R.MPQ")
    addon_src, addon_dst = ROOT / "addon" / "DnD", FILES / "Interface" / "AddOns" / "DnD"
    want = set()
    for f in addon_src.rglob("*"):
        if f.is_file():
            rel = f.relative_to(addon_src)
            want.add(rel)
            put(f, Path("Interface/AddOns/DnD") / rel)
    if addon_dst.exists():                                   # (files gone from the addon go from the update too)
        for f in list(addon_dst.rglob("*")):
            if f.is_file() and f.relative_to(addon_dst) not in want:
                f.unlink()
    launcher = (ROOT / "tools" / "launcher" / "launcher.ps1").read_text(encoding="utf-8-sig")
    launcher = (launcher.replace("__SERVER_IP__", LAN_ADDRESS).replace("__UPDATE_PORT__", str(UPDATE_PORT))
                .replace("__AUTH_PORT__", str(AUTH_PORT)).replace("__WORLD_PORT__", str(WORLD_PORT))
                .replace("__ZT_NETWORK__", ZEROTIER_NETWORK))
    put(launcher.encode("utf-8-sig"), "Launcher/launcher.ps1")    # (PowerShell 5.1 wants the BOM)
    put(PLAY_CMD.encode("ascii"), "Play BG3.cmd")
    # the new client (benilla-bg3, 2026-12-02): the build every crew PC has from the synced BG3Shared\kit\benilla\
    # (nobody needs Rust), and its glue screens' D&D additions; the launcher offers it beside Wow.exe
    benilla = SHARED / "kit" / "benilla" / "benilla.exe"
    if benilla.exists():
        put(benilla, "benilla.exe")
    for f in (ROOT / "addon" / "BG3Glue").glob("*.lua"):
        put(f, Path("Interface/BG3Glue") / f.name)
    stage_installer()


# The installer: one double-clickable file. Its first lines are a batch file that runs the rest as PowerShell (the
# "<# :" line is a label to cmd and opens a comment to PowerShell). Served at /Install-BG3-WoW.cmd beside the manifest
# (not in it: launchers never fetch it), and copied to C:/dev/bg3-wow-friend to send by hand.
INSTALLER_HEAD = ('<# : BG3-WoW installer - double-click this file\r\n'
                  '@echo off\r\n'
                  'set "BG3_SELF=%~f0"\r\n'
                  'start "" powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -Command '
                  '"try { iex ([IO.File]::ReadAllText($env:BG3_SELF)) } catch { Add-Type -AssemblyName System.Windows.Forms; '
                  '[Windows.Forms.MessageBox]::Show($_.Exception.Message, \'BG3-WoW installer\') | Out-Null }"\r\n'
                  'exit /b\r\n'
                  '#>\r\n')


def stage_installer():
    src = (ROOT / "tools" / "launcher" / "installer.ps1").read_text(encoding="utf-8-sig")
    src = (src.replace("__SERVER_IP__", LAN_ADDRESS).replace("__UPDATE_PORT__", str(UPDATE_PORT))
           .replace("__AUTH_PORT__", str(AUTH_PORT)).replace("__ZT_NETWORK__", ZEROTIER_NETWORK))
    body = INSTALLER_HEAD + src.replace("\r\n", "\n").replace("\n", "\r\n")
    data = body.encode("ascii")                                  # (no BOM: cmd would choke on it; the script is ASCII)
    for dest in (UPD / "Install-BG3-WoW.cmd", UPD.parent / "Install-BG3-WoW.cmd"):
        if not dest.exists() or dest.read_bytes() != data:
            dest.write_bytes(data)


def publish():
    UPD.mkdir(parents=True, exist_ok=True)
    stage()
    man_path = UPD / "manifest.json"
    old = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else None
    files = [{"path": f.relative_to(FILES).as_posix(), "size": f.stat().st_size, "sha256": sha256(f)}
             for f in sorted(FILES.rglob("*")) if f.is_file()]
    news_path = UPD / "news.txt"
    news = news_path.read_text(encoding="utf-8").strip() if news_path.exists() else ""
    old_hashes = {f["path"]: f["sha256"] for f in (old or {}).get("files", [])}
    changed = [f for f in files if old_hashes.get(f["path"]) != f["sha256"]]
    if old and not changed and news == old.get("news", "") and len(files) == len(old_hashes):
        print(f"friend update: nothing changed - still version {old['version']}")
        return
    manifest = {"version": (old["version"] + 1) if old else 1, "published": time.strftime("%Y-%m-%d %H:%M"),
                "news": news, "files": files}
    man_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"friend update: published version {manifest['version']} ({len(changed)} of {len(files)} files changed)")


if __name__ == "__main__":
    publish()
