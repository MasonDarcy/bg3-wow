r"""Sets up Razorman Christmas's two realms beside the main ones, on the same login server and MySQL:

    py tools/razorman_realm.py setup     once (safe to re-run: what's there already is left alone)
    py tools/razorman_realm.py source    only the realms\razorman source tree again (after a new module was added)

  realm 3 "BG3 Razorman"        server-razorman\        port 8116 (SOAP 7981)  everyone
  realm 4 "BG3 Razorman Test"   server-razorman-test\   port 8126 (SOAP 7982)  GM accounts only - the self-tests run here
  bg3_world_razorman(_test), bg3_characters_razorman(_test): made empty here, filled by the worldserver's own setup
  (Updates.AutoSetup) on its first start - the stock world from AzerothCore's base files, then every update, then the
  campaign's SQL. Each realm's characters are its own: nobody's main-campaign characters are seen or touched.

Where a Razorman worldserver reads its SQL from (SourceDirectory, tools/make_configs.py): realms\razorman, a tree of
directory junctions shaped like the source tree -
  realms\razorman\data                           -> azerothcore\data (the core's SQL, the same as every realm's)
  realms\razorman\modules\mod-dnd\data\sql       -> azerothcore\modules\mod-dnd\data\campaigns\razorman\sql
so the core's updates are shared and mod-dnd's are the campaign's (tools/make_world_sql.py writes that tree: the
engine's own files copied in, Razorman's world in place of the main campaign's). The executables are the main build's
(scripts/start-razorman.ps1 installs a newer one); the map data is the play realm's (server\data, read-only).
"""
import shutil
import subprocess
import sys
from pathlib import Path

import hostctl

ROOT = Path(__file__).resolve().parent.parent
AC = ROOT / "azerothcore"
SOURCE = ROOT / "realms" / "razorman"
REALMS = [
    # (realm id, name, folder, port, allowed security level, world db, characters db)
    (3, "BG3 Razorman", ROOT / "server-razorman", 8116, 0, "bg3_world_razorman", "bg3_characters_razorman"),
    (4, "BG3 Razorman Test", ROOT / "server-razorman-test", 8126, 3, "bg3_world_razorman_test",
     "bg3_characters_razorman_test"),
]


def _junction(link, target):
    """link -> target (a directory junction: no admin rights needed); an existing one is left alone"""
    if link.exists():
        return False
    link.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"mklink /J {link}: {(r.stdout + r.stderr).strip()}")
    return True


def source():
    campaign_sql = AC / "modules" / "mod-dnd" / "data" / "campaigns" / "razorman" / "sql"
    if not (campaign_sql / "db-world").is_dir():
        raise RuntimeError("no Razorman SQL yet - run: py tools/make_world_sql.py")
    made = _junction(SOURCE / "data", AC / "data")
    made |= _junction(SOURCE / "modules" / "mod-dnd" / "data" / "sql", campaign_sql)
    # any other module the build has: its SQL as it is
    for m in (AC / "modules").iterdir():
        if m.is_dir() and m.name != "mod-dnd" and (m / "data" / "sql").is_dir():
            made |= _junction(SOURCE / "modules" / m.name / "data" / "sql", m / "data" / "sql")
    print("realms\\razorman: " + ("source tree made" if made else "there already"))


def _schema_exists(name):
    return bool(hostctl.sql(f"SELECT schema_name FROM information_schema.schemata WHERE schema_name = '{name}'",
                            db="bg3_auth"))


def setup():
    if not hostctl.up(hostctl.PORTS["mysql"]):
        raise RuntimeError("MySQL isn't running - start the servers first (Play-BG3.cmd -NoClient).")
    source()
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "make_configs.py")], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("make_configs.py: " + (r.stdout + r.stderr).strip()[-400:])
    for rid, name, folder, port, security, world, chars in REALMS:
        (folder / "logs").mkdir(parents=True, exist_ok=True)
        for f in (ROOT / "server").iterdir():
            if f.suffix.lower() in (".exe", ".dll") and f.name.lower() != "authserver.exe" and not (folder / f.name).exists():
                shutil.copy2(f, folder / f.name)
        print(f"{folder.name}: worldserver, DLLs, configs")
        for db in (world, chars):
            if _schema_exists(db):
                print(f"{db}: there already")
            else:
                hostctl.sql(f"CREATE DATABASE `{db}` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci",
                            db="bg3_auth")
                print(f"{db}: made (empty - filled on the realm's first start)")
        if hostctl.sql(f"SELECT id FROM realmlist WHERE id = {rid}", db="bg3_auth"):
            print(f"realm list: {name} there already")
        else:
            hostctl.sql("INSERT INTO realmlist (id, name, address, localAddress, localSubnetMask, port, icon, flag, "
                        "timezone, allowedSecurityLevel, population, gamebuild) SELECT "
                        f"{rid}, '{name}', address, localAddress, localSubnetMask, {port}, icon, flag, timezone, "
                        f"{security}, 0, gamebuild FROM realmlist WHERE id = 1", db="bg3_auth")
            print(f"realm list: {name}" + (" (GM accounts only)" if security else ""))
    print("Done. Start them with scripts/start-razorman.ps1 (and -Test for the test realm); the first start builds "
          "their world databases (several minutes).")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd not in ("setup", "source"):
        print(__doc__)
        sys.exit(2)
    try:
        {"setup": setup, "source": source}[cmd]()
    except RuntimeError as e:
        print("Stopped:", e)
        sys.exit(1)
