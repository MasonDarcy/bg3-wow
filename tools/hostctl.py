r"""The host's controls for the BG3-WoW realms - also what the control panel (tools/control_panel.py) runs.

  python tools/hostctl.py status                 both realms
  python tools/hostctl.py start | stop | restart [--realm R]
  python tools/hostctl.py client                 start everything and the game
  python tools/hostctl.py party [N] [--realm R]   the party size fights are tuned for (set: live if the realm is up,
                                                 otherwise at its next start)
  python tools/hostctl.py difficulty [HP DC] [--realm R]   creatures' hit points and encounters' talk-check DCs,
                                                 in percent of what's written (e.g. 130 120)
  python tools/hostctl.py backup [--realm R]  the realm's characters database to backups/
  python tools/hostctl.py wipe --party 2 [--realm R]   a fresh start: EVERY CHARACTER ON THE REALM DELETED (accounts
                                                 stay), every find back in the world, the story undone. Backs up first;
                                                 asks you to type WIPE
  python tools/hostctl.py restore backups/characters-....sql [--realm R]

Realms on one login server (tools/test_realm.py): "live" - the play realm, server\ (port 8086, SOAP 7979,
bg3_characters) - and "test", server-test\ (8106, SOAP 7980, bg3_characters_test), where the self-tests run; and
Razorman Christmas's two (tools/razorman_realm.py): "razorman", server-razorman\ (8116, SOAP 7981) and "razorman-test",
server-razorman-test\ (8126, SOAP 7982), each with its own world and characters databases.
Only this project's servers: MySQL on 3308 (bg3_*); the wotlk server is never touched. Restarting, stopping, wiping and
restoring a play realm (the play realm, Razorman's) refuse while WoW is open on this PC (--force to do it anyway); the
test realms don't ask.
"""
import argparse
import datetime
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

import gm
import hostenv

ROOT = Path(__file__).resolve().parent.parent
MYSQL_BIN = hostenv.MYSQL_BIN          # its binaries only, against our own database on 3308 (tools/hostenv.py)
BACKUPS = ROOT / "backups"
PORTS = {"mysql": 3308, "auth": 3725, "world": 8086}
AUTH = "bg3_auth"
REALMS = {
    "live": {"id": 1, "name": "Play realm", "dir": ROOT / "server", "port": 8086, "chars": "bg3_characters",
             "start": ["start.ps1", "-NoClient"], "restart": ["start.ps1", "-NoClient", "-Restart"]},
    "test": {"id": 2, "name": "Test realm", "dir": ROOT / "server-test", "port": 8106, "chars": "bg3_characters_test",
             "start": ["start-test.ps1"], "restart": ["start-test.ps1", "-Restart"]},
    # Razorman Christmas (tools/razorman_realm.py): its own world and characters, levels 1-8
    "razorman": {"id": 3, "name": "Razorman realm", "dir": ROOT / "server-razorman", "port": 8116,
                 "chars": "bg3_characters_razorman", "play": True,
                 "start": ["start-razorman.ps1"], "restart": ["start-razorman.ps1", "-Restart"]},
    "razorman-test": {"id": 4, "name": "Razorman test realm", "dir": ROOT / "server-razorman-test", "port": 8126,
                      "chars": "bg3_characters_razorman_test",
                      "start": ["start-razorman.ps1", "-Test"], "restart": ["start-razorman.ps1", "-Test", "-Restart"]},
}
REALMS["live"]["play"] = True          # the realms people play on (the WoW-open guard); the test realms aren't
CHARS = REALMS["live"]["chars"]

# a wipe empties every characters table but these: the schema's own bookkeeping, per-account settings (key bindings,
# the tutorial), the server's templates and calendar state - and the host's settings
KEEP = {
    "updates", "updates_include", "account_data", "account_tutorial", "account_instance_times",
    "mail_server_template", "mail_server_template_conditions", "mail_server_template_items",
    "profanity_name", "reserved_name", "chat_filter", "banned_addons", "addons", "warden_action",
    "active_arena_season", "pool_quest_save", "game_event_save", "game_event_condition_save", "worldstates",
    "world_state", "instance_reset", "dnd_server_setting",
}


def log(msg):
    print(msg, flush=True)


def _password():
    return dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]


def sql(query, db=CHARS):
    """run SQL on our database; the rows, tab-separated"""
    r = subprocess.run([str(MYSQL_BIN / "mysql.exe"), "-uacore", f"-p{_password()}", "-P3308", "-h127.0.0.1", "-N", "-B",
                        db, "-e", query], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.replace("mysql: [Warning] Using a password on the command line interface can be "
                                            "insecure.", "").strip())
    return [line.split("\t") for line in r.stdout.splitlines()]


def up(port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def client_running():
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Wow.exe", "/NH"], capture_output=True, text=True).stdout
    return "wow.exe" in out.lower()


def _ps(command):
    return subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", command],
                          capture_output=True, text=True)


def _world_pid(realm):
    # ours only: the wotlk server, and the other realm, run an exe of the same name from their own folders
    r = _ps(f"(Get-Process worldserver -ErrorAction SilentlyContinue | Where-Object {{ $_.Path -like "
            f"'{REALMS[realm]['dir']}\\*' }} | Select-Object -First 1).Id")
    return int(r.stdout.strip()) if r.stdout.strip().isdigit() else None


def world_process_running(realm="live"):
    return _world_pid(realm) is not None


def world_up(realm="live"):
    """the realm's worldserver, ready (its own process on its port - another program may hold a port)"""
    pid = _world_pid(realm)
    if not pid:
        return False
    r = _ps(f"@(Get-NetTCPConnection -State Listen -LocalPort {REALMS[realm]['port']} -ErrorAction SilentlyContinue | "
            f"Where-Object {{ $_.OwningProcess -eq {pid} }}).Count")
    return r.stdout.strip() not in ("", "0")


def players_online(realm="live"):
    try:
        m = re.search(r"Connected players: (\d+)", gm.run("server info", realm))
        return int(m.group(1)) if m else None
    except Exception:
        return None


def party(realm="live"):
    """the party size the realm's fights are tuned for, and where it comes from"""
    if world_up(realm):
        try:
            m = re.search(r"party of (\d)", gm.run("dnd party", realm))
            if m:
                return int(m.group(1)), "server"
        except Exception:
            pass
    try:
        rows = sql("SELECT value FROM dnd_server_setting WHERE name = 'party_size'", db=REALMS[realm]["chars"])
        if rows:
            return int(rows[0][0]), "saved"
    except RuntimeError:
        pass
    conf = REALMS[realm]["dir"] / "configs" / "worldserver.conf"
    m = re.search(r"^Dnd\.PartySize\s*=\s*(\d)", conf.read_text(errors="replace"), re.M) if conf.exists() else None
    return (int(m.group(1)) if m else 2), "config"


def set_party(n, realm="live"):
    if not 1 <= n <= 4:
        raise ValueError("a party of 1 to 4")
    if world_up(realm):
        log(gm.run(f"dnd party {n}", realm).strip())
        return
    db = REALMS[realm]["chars"]
    sql("CREATE TABLE IF NOT EXISTS dnd_server_setting (name VARCHAR(32) NOT NULL PRIMARY KEY, value INT NOT NULL DEFAULT 0)", db=db)
    sql(f"REPLACE INTO dnd_server_setting (name, value) VALUES ('party_size', {n})", db=db)
    log(f"{REALMS[realm]['name']}: party size {n} saved - used when it starts.")


def difficulty(realm="live"):
    """(hit points %, talk-check DC %) the realm plays at"""
    if world_up(realm):
        try:
            m = re.search(r"hit points (\d+)%, talk checks (\d+)%", gm.run("dnd difficulty", realm))
            if m:
                return int(m.group(1)), int(m.group(2))
        except Exception:
            pass
    try:
        rows = dict(sql("SELECT name, value FROM dnd_server_setting WHERE name IN ('hp_pct', 'talk_dc_pct')",
                        db=REALMS[realm]["chars"]))
        return int(rows.get("hp_pct", 100)), int(rows.get("talk_dc_pct", 100))
    except RuntimeError:
        return 100, 100


def set_difficulty(hp, dc, realm="live"):
    if not (50 <= hp <= 300 and 50 <= dc <= 200):
        raise ValueError("hit points 50-300%, talk checks 50-200%")
    if world_up(realm):
        log(gm.run(f"dnd difficulty {hp} {dc}", realm).strip())
        return
    db = REALMS[realm]["chars"]
    sql("CREATE TABLE IF NOT EXISTS dnd_server_setting (name VARCHAR(32) NOT NULL PRIMARY KEY, value INT NOT NULL DEFAULT 0)", db=db)
    sql(f"REPLACE INTO dnd_server_setting (name, value) VALUES ('hp_pct', {hp}), ('talk_dc_pct', {dc})", db=db)
    log(f"{REALMS[realm]['name']}: difficulty {hp}% / {dc}% saved - used when it starts.")


def status():
    s = {"mysql": up(PORTS["mysql"]), "auth": up(PORTS["auth"]), "client": client_running(), "realms": {}}
    for realm in REALMS:
        if realm != "live" and not (REALMS[realm]["dir"] / "configs" / "worldserver.conf").exists():
            continue                                     # (that realm isn't set up)
        r = {"world": world_up(realm)}
        r["players"] = players_online(realm) if r["world"] else None
        r["party"], r["party_from"] = party(realm) if s["mysql"] else (None, None)
        r["hp_pct"], r["dc_pct"] = difficulty(realm) if s["mysql"] else (None, None)
        s["realms"][realm] = r
    return s


def _guard(force, what, realm):
    if REALMS[realm].get("play") and client_running() and not force:
        raise RuntimeError(f"WoW is open on this PC - close it first (or force it) before you {what}.")


def _run_script(args):
    log("Starting... (this takes a minute or two)")
    r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "scripts" / args[0]),
                        *args[1:]], capture_output=True, text=True)
    for line in (r.stdout + r.stderr).splitlines():
        if line.strip():
            log(line.strip())
    if r.returncode:
        raise RuntimeError(f"{args[0]} failed")


def start(realm="live"):
    _run_script(REALMS[realm]["start"])


def client():
    _run_script(["start.ps1"])


def restart(realm="live", force=False):
    _guard(force, "restart it", realm)
    _run_script(REALMS[realm]["restart"])


def stop(realm="live", force=False):
    _guard(force, "stop it", realm)
    if not world_process_running(realm):
        log(f"{REALMS[realm]['name']}: the worldserver isn't running.")
        return
    log(f"{REALMS[realm]['name']}: saving everyone and shutting down...")
    try:
        gm.run("server shutdown 3", realm)
    except Exception:
        pass
    for _ in range(60):
        if not world_process_running(realm):
            log("Stopped.")
            return
        time.sleep(1)
    _ps(f"Get-Process worldserver -ErrorAction SilentlyContinue | Where-Object {{ $_.Path -like "
        f"'{REALMS[realm]['dir']}\\*' }} | Stop-Process -Force")
    log("Stopped (forced, after a minute).")


def backup(realm="live"):
    BACKUPS.mkdir(exist_ok=True)
    tag = "" if realm == "live" else f"{realm}-"
    path = BACKUPS / f"characters-{tag}{datetime.datetime.now():%Y%m%d-%H%M%S}.sql"
    log(f"Backing up {REALMS[realm]['name'].lower()}'s characters to {path.relative_to(ROOT)}...")
    with open(path, "w", encoding="utf-8") as f:
        r = subprocess.run([str(MYSQL_BIN / "mysqldump.exe"), "-uacore", f"-p{_password()}", "-P3308", "-h127.0.0.1",
                            "--single-transaction", "--routines", REALMS[realm]["chars"]], stdout=f, stderr=subprocess.PIPE,
                           text=True)
    if r.returncode or path.stat().st_size < 1000:
        raise RuntimeError("the backup failed: " + r.stderr.strip())
    log(f"Backed up ({path.stat().st_size // 1024} KB).")
    return path


def backups(realm="live"):
    if not BACKUPS.exists():
        return []
    files = sorted(BACKUPS.glob("characters-*.sql"), reverse=True)
    tags = sorted((r for r in REALMS if r != "live"), key=len, reverse=True)     # (razorman-test before razorman)

    def realm_of(f):
        return next((r for r in tags if f.name.startswith(f"characters-{r}-")), "live")
    return [f for f in files if realm_of(f) == realm]


def wipe(party_size=None, force=False, realm="live"):
    """a fresh start on one realm: its characters deleted (accounts stay), its world's progress undone"""
    _guard(force, "wipe it", realm)
    if not up(PORTS["mysql"]):
        raise RuntimeError("MySQL isn't running - start the servers first.")
    backup(realm)
    stop(realm, force=True)
    db = REALMS[realm]["chars"]
    tables = [r[0] for r in sql(f"SELECT table_name FROM information_schema.tables WHERE table_schema = '{db}'", db=db)]
    gone = [t for t in tables if t not in KEEP]
    log(f"Emptying {len(gone)} tables (keeping {len(tables) - len(gone)}: schema, account settings, server state)...")
    sql("SET FOREIGN_KEY_CHECKS = 0; " + " ".join(f"TRUNCATE TABLE `{t}`;" for t in gone) + " SET FOREIGN_KEY_CHECKS = 1;",
        db=db)
    sql(f"UPDATE realmcharacters SET numchars = 0 WHERE realmid = {REALMS[realm]['id']}", db=AUTH)
    log("Every character on it is gone; every encounter, find, villager and story thread is back to the start.")
    if party_size:
        set_party(party_size, realm)
    start(realm)
    log("Done: a fresh world. Everyone makes a new character.")


def restore(path, force=False, realm="live"):
    path = Path(path)
    if not path.exists():
        raise RuntimeError(f"no backup at {path}")
    _guard(force, "restore a backup", realm)
    stop(realm, force=True)
    db = REALMS[realm]["chars"]
    log(f"Restoring {path.name} to {REALMS[realm]['name'].lower()}...")
    with open(path, encoding="utf-8") as f:
        r = subprocess.run([str(MYSQL_BIN / "mysql.exe"), "-uacore", f"-p{_password()}", "-P3308", "-h127.0.0.1", db],
                           stdin=f, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("the restore failed: " + r.stderr.strip())
    sql(f"UPDATE realmcharacters rc SET numchars = (SELECT COUNT(*) FROM {db}.characters c WHERE c.account = rc.acctid) "
        f"WHERE rc.realmid = {REALMS[realm]['id']}", db=AUTH)
    start(realm)
    log("Restored.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["status", "start", "stop", "restart", "client", "party", "difficulty", "backup",
                                        "wipe", "restore"])
    ap.add_argument("value", nargs="?")
    ap.add_argument("value2", nargs="?")
    ap.add_argument("--realm", choices=list(REALMS), default="live")
    ap.add_argument("--party", type=int, choices=[1, 2, 3, 4], help="wipe: the party size for the fresh start")
    ap.add_argument("--yes", action="store_true", help="wipe: don't ask")
    ap.add_argument("--force", action="store_true", help="even with WoW open on this PC")
    a = ap.parse_args()
    realm = a.realm
    try:
        if a.command == "status":
            s = status()
            print(f"mysql {s['mysql']}  auth {s['auth']}  game open on this PC {s['client']}")
            for name, r in s["realms"].items():
                print(f"  {REALMS[name]['name']:<11} up {r['world']}  players {r['players']}  party {r['party']} "
                      f"({r['party_from']})  difficulty {r['hp_pct']}% / {r['dc_pct']}%")
        elif a.command == "party":
            if a.value:
                set_party(int(a.value), realm)
            n, src = party(realm)
            print(f"{REALMS[realm]['name']}: fights are tuned for a party of {n} ({src}).")
        elif a.command == "difficulty":
            if a.value:
                set_difficulty(int(a.value), int(a.value2 or 100), realm)
            hp, dc = difficulty(realm)
            print(f"{REALMS[realm]['name']}: creatures' hit points {hp}%, talk checks {dc}%.")
        elif a.command == "wipe":
            if not a.yes:
                print(f"This DELETES EVERY CHARACTER on the {REALMS[realm]['name'].lower()} (accounts stay) and resets its "
                      "world. A backup is taken first. Type WIPE to go on:")
                if input("> ").strip() != "WIPE":
                    print("Nothing done.")
                    return
            wipe(a.party, a.force, realm)
        elif a.command == "restore":
            restore(a.value, a.force, realm)
        elif a.command in ("restart", "stop"):
            globals()[a.command](realm, a.force)
        elif a.command == "client":
            client()
        elif a.command == "backup":
            backup(realm)
        else:
            start(realm)
    except (RuntimeError, ValueError) as e:
        print("Stopped:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
