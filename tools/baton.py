r"""Pass the host: ONE BG3-WoW world, hosted by one of the crew at a time (user: "One world, pass the host").

The world that matters between PCs is two databases: bg3_characters (everyone's characters, and the world's progress -
finds, encounters, the story) and bg3_auth (the accounts). The world database itself is GENERATED from the repo
(make_world_sql.py), so it travels by git, not here. The baton lives in the Syncthing folder (tools/hostenv.py SHARED):

    BG3Shared\host\baton.json      who hosts now (holder, address) and the newest save (name, size, sha256)
    BG3Shared\host\saves\*.sql     <stamp>-<who>.sql: both databases, minus the realm's address (that's the host's own)
    BG3Shared\host\log.txt         one line per hand-off

    python tools/baton.py                  who hosts now, and the newest save
    python tools/baton.py release          stop hosting here: everyone saved, the world dumped to the shared folder,
                                           the servers stopped, the baton free for anyone
    python tools/baton.py take             host here: the newest save loaded (once Syncthing has all of it), the realm
                                           pointed at this PC's ZeroTier address, the servers started
    python tools/baton.py init             the very first time, on the PC whose world it is (Mason's): hold the baton
                                           without loading anything
    python tools/baton.py check            exit 0 if this PC may start the play realm (scripts/start.ps1 asks)
    --force                                take: even if the holder's PC still answers or never released (their play
                                           since the last save is lost); release: even with WoW open here

Only the play realm moves. The test realm (server-test\) is everyone's own.
"""
import argparse
import datetime
import hashlib
import json
import os
import socket
import subprocess
import sys
import time

import hostctl
import hostenv
from server_net import AUTH_PORT

DIR = hostenv.SHARED / "host"
BATON = DIR / "baton.json"
SAVES = DIR / "saves"
LOG = DIR / "log.txt"
KEEP_SAVES = 12
CHARS, AUTH = hostctl.CHARS, hostctl.AUTH
ME = hostenv.NAME


def log(msg):
    print(msg, flush=True)


def read():
    try:
        return json.loads(BATON.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def write(b):
    DIR.mkdir(parents=True, exist_ok=True)
    tmp = BATON.with_suffix(".tmp")
    tmp.write_text(json.dumps(b, indent=1), encoding="utf-8")
    os.replace(tmp, BATON)     # one rename: Syncthing never ships half a baton


def history(text):
    DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M}  {text}\n")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def answers(address, port=AUTH_PORT, timeout=2.0):
    try:
        with socket.create_connection((address, port), timeout=timeout):
            return True
    except OSError:
        return False


def ensure_mysql():
    """MySQL only - not the realms - so a save can be dumped or loaded with nobody able to log in."""
    if hostctl.up(hostctl.PORTS["mysql"]):
        return
    log("Starting MySQL...")
    ini = hostenv.ROOT / "mysql-data" / "my.ini"
    subprocess.Popen([str(hostenv.MYSQLD_EXE), f"--defaults-file={ini}"], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    for _ in range(60):
        if hostctl.up(hostctl.PORTS["mysql"]):
            return
        time.sleep(1)
    raise RuntimeError("MySQL did not start - see mysql-data\\data\\*.err")


def stop_servers(force):
    hostctl.stop("live", force=force)          # "server shutdown": everyone saved first
    # and the login server, so nobody logs into a world that's no longer the real one
    hostctl._ps(f"Get-Process authserver -ErrorAction SilentlyContinue | Where-Object {{ $_.Path -like "
                f"'{hostctl.REALMS['live']['dir']}\\*' }} | Stop-Process -Force")


def status():
    b = read()
    if not b:
        log(f"No baton yet in {DIR}. Whoever's world it is runs:  python tools/baton.py init")
        return
    if b.get("holder"):
        up = answers(b["address"]) if b.get("address") else False
        log(f"HOSTING: {b['holder']} at {b.get('address')} since {datetime.datetime.fromtimestamp(b['since']):%a %H:%M}"
            f" - login server {'answering' if up else 'NOT answering'}")
    else:
        log(f"Nobody is hosting. {b.get('released_by')} released at "
            f"{datetime.datetime.fromtimestamp(b.get('released_at', 0)):%a %H:%M}. Take it:  python tools/baton.py take")
    if b.get("save"):
        p = SAVES / b["save"]
        have = p.exists() and p.stat().st_size == b.get("save_size")
        log(f"newest save: {b['save']} ({b.get('save_size', 0) // 1024} KB) - {'here' if have else 'not fully synced here yet'}")
    log(f"you are {ME}" + (" - you hold it" if b.get("holder") == ME else ""))


def check():
    """May this PC start the play realm? Yes with no baton (before init), or holding it."""
    b = read()
    if not b or b.get("holder") == ME:
        return 0
    if b.get("holder"):
        log(f"{b['holder']} is hosting the BG3-WoW world (at {b.get('address')}). To host it here instead, ask them to "
            f"release it (python tools/baton.py release) and then: python tools/baton.py take")
    else:
        log("Nobody is hosting right now. To host here, load the newest save first:  python tools/baton.py take")
    return 1


def init():
    if read():
        raise RuntimeError(f"there's already a baton: {BATON}. Use take / release.")
    addr = hostenv.zerotier_address()
    if not addr:
        raise RuntimeError("no ZeroTier address on this PC - is ZeroTier connected?")
    write({"holder": ME, "address": addr, "since": int(time.time()), "save": None})
    history(f"{ME} holds the baton (first holder) at {addr}")
    log(f"You hold the baton. The others' launchers follow {addr}.")


def release(force=False):
    b = read() or {}
    if b.get("holder") and b["holder"] != ME and not force:
        raise RuntimeError(f"{b['holder']} holds the baton, not you ({ME}).")
    ensure_mysql()
    stop_servers(force)
    SAVES.mkdir(parents=True, exist_ok=True)
    name = f"{datetime.datetime.now():%Y%m%d-%H%M%S}-{ME}.sql"
    tmp = SAVES / (name + ".partial")
    log(f"Saving the world (characters and accounts) to {SAVES / name}...")
    # --hex-blob: the accounts' password salts and verifiers are BINARY columns; dumped raw they are not text, and a save
    # that went through any text handling would lock everyone out (caught 2026-12-01 restoring a test dump)
    with open(tmp, "wb") as f:
        r = subprocess.run([str(hostctl.MYSQL_BIN / "mysqldump.exe"), "-uacore", f"-p{hostctl._password()}", "-P3308",
                            "-h127.0.0.1", "--single-transaction", "--routines", "--hex-blob", "--default-character-set=utf8mb4",
                            "--databases", AUTH, CHARS,
                            f"--ignore-table={AUTH}.realmlist"],      # the address is the host's own (take sets it)
                           stdout=f, stderr=subprocess.PIPE)
    if r.returncode or tmp.stat().st_size < 10000:
        tmp.unlink(missing_ok=True)
        raise RuntimeError("the save failed: " + r.stderr.decode(errors="replace").replace(
            "mysqldump: [Warning] Using a password on the command line interface can be insecure.", "").strip())
    path = SAVES / name
    os.replace(tmp, path)
    write({"holder": None, "address": None, "since": None, "save": name, "save_size": path.stat().st_size,
           "save_sha256": sha256(path), "released_by": ME, "released_at": int(time.time())})
    history(f"{ME} released ({name}, {path.stat().st_size // 1024} KB)")
    for old in sorted(SAVES.glob("*.sql"), reverse=True)[KEEP_SAVES:]:
        old.unlink(missing_ok=True)
    log(f"Released. Anyone can host now:  python tools/baton.py take   (Syncthing ships the save in a minute or two)")


def take(force=False):
    b = read()
    if not b:
        raise RuntimeError("no baton in the shared folder yet - is BG3Shared synced? (the first holder runs init)")
    if b.get("holder") == ME:
        log("You already hold the baton - starting the servers.")
        os.environ["BG3_IGNORE_BATON"] = "1"
        hostctl.start("live")
        return
    if b.get("holder") and not force:
        if answers(b["address"]):
            raise RuntimeError(f"{b['holder']} is hosting right now at {b['address']}. Ask them to release it first.")
        raise RuntimeError(f"{b['holder']} holds the baton but their PC isn't answering. If they're gone for good, "
                           f"take it anyway with --force: the world goes back to the last save ({b.get('save')}).")
    addr = hostenv.zerotier_address()
    if not addr:
        raise RuntimeError("no ZeroTier address on this PC - is ZeroTier connected?")
    save = SAVES / b["save"] if b.get("save") else None
    if not save or not save.exists() or save.stat().st_size != b.get("save_size") or sha256(save) != b.get("save_sha256"):
        have = save.stat().st_size if save and save.exists() else 0
        raise RuntimeError(f"the newest save ({b.get('save')}) hasn't fully arrived yet "
                           f"({have // 1024} of {b.get('save_size', 0) // 1024} KB) - wait for Syncthing and try again.")
    os.environ["BG3_IGNORE_BATON"] = "1"       # our own start.ps1 calls below: we're mid-takeover
    ensure_mysql()
    stop_servers(True)
    log(f"Loading {save.name} (from {b.get('released_by')})...")
    with open(save, "rb") as f:     # bytes straight through: never re-encode a save
        r = subprocess.run([str(hostenv.MYSQL_EXE), "-uacore", f"-p{hostctl._password()}", "-P3308", "-h127.0.0.1",
                            "--default-character-set=utf8mb4"], stdin=f, capture_output=True)
    if r.returncode:
        raise RuntimeError("loading the save failed: " + r.stderr.decode(errors="replace").strip())
    # the realms point at THIS PC now (the play realm and Razorman's); a client on this PC itself still gets 127.0.0.1
    ids = ", ".join(str(hostctl.REALMS[r]["id"]) for r in ("live", "razorman", "razorman-test") if r in hostctl.REALMS)
    hostctl.sql(f"UPDATE realmlist SET address='{addr}', localAddress='127.0.0.1' WHERE id IN ({ids})", db=AUTH)
    hostctl.sql(f"UPDATE realmcharacters rc SET numchars = (SELECT COUNT(*) FROM {CHARS}.characters c WHERE c.account = rc.acctid) "
                f"WHERE rc.realmid = {hostctl.REALMS['live']['id']}", db=AUTH)
    write({"holder": ME, "address": addr, "since": int(time.time()), "save": b["save"], "save_size": b["save_size"],
           "save_sha256": b["save_sha256"], "taken_from": b.get("released_by")})
    history(f"{ME} took the baton at {addr} (loaded {save.name})")
    log("Starting the servers...")
    hostctl.start("live")
    log(f"You're hosting at {addr}. The others' launchers follow the baton. When you're done:  python tools/baton.py release")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", default="status", choices=["status", "release", "take", "init", "check"])
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    try:
        if a.command == "status":
            status()
        elif a.command == "check":
            sys.exit(check())
        elif a.command == "init":
            init()
        elif a.command == "release":
            release(a.force)
        elif a.command == "take":
            take(a.force)
    except RuntimeError as e:
        log(f"baton: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
