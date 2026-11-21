r"""Sets up the test realm (realm 2, "BG3-WoW Test"): a second worldserver beside the play realm, where the self-tests
run (tools/selftest.py) and new builds are tried - the play realm stays up meanwhile.

    python tools/test_realm.py setup     once: its databases, its folder, its line in the realm list (safe to re-run:
                                         what's there already is left alone)
    python tools/test_realm.py world     copy the play realm's world database over the test realm's again (rarely
                                         needed: both apply the same generated SQL when they start)

  server-test\            its own worldserver.exe and DLLs (scripts/start-test.ps1 installs new builds here), configs
                          (tools/make_configs.py) and logs - the map data is the play realm's (server\data)
  bg3_world_test          a copy of bg3_world
  bg3_characters_test     the characters schema, empty - no characters, no story, no progress
  realmlist id 2          port 8106 (SOAP 7980), GM accounts only: everyone else sees it locked
Same MySQL (3308) and the same login server and accounts as the play realm.
"""
import shutil
import subprocess
import sys
from pathlib import Path

import hostctl

ROOT = Path(__file__).resolve().parent.parent
TEST = ROOT / "server-test"
MYSQL = hostctl.MYSQL_BIN


def _run(args, **kw):
    r = subprocess.run(args, capture_output=True, text=True, **kw)
    if r.returncode:
        raise RuntimeError(r.stderr.replace("mysql: [Warning] Using a password on the command line interface can be "
                                            "insecure.", "").strip()[:500])
    return r.stdout


def _db_exists(name):
    return bool(hostctl.sql(f"SHOW DATABASES LIKE '{name}'", db="mysql"))


def _copy_db(src, dst, schema_only=False, data_tables=()):
    """dump src into dst (dst made fresh); schema_only: no rows except data_tables'"""
    pw = hostctl._password()
    base = [str(MYSQL / "mysqldump.exe"), "-uacore", f"-p{pw}", "-P3308", "-h127.0.0.1", "--single-transaction",
            "--routines"]
    hostctl.sql(f"CREATE DATABASE IF NOT EXISTS `{dst}` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci", db="mysql")
    tmp = ROOT / "backups" / f"_{src}_to_{dst}.sql"
    tmp.parent.mkdir(exist_ok=True)
    with open(tmp, "w", encoding="utf-8") as f:
        r = subprocess.run(base + (["--no-data"] if schema_only else []) + [src], stdout=f, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[:500])
    if schema_only and data_tables:
        with open(tmp, "a", encoding="utf-8") as f:
            r = subprocess.run(base + ["--no-create-info", src] + list(data_tables), stdout=f, stderr=subprocess.PIPE, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr.strip()[:500])
    with open(tmp, encoding="utf-8") as f:
        _run([str(MYSQL / "mysql.exe"), "-uacore", f"-p{pw}", "-P3308", "-h127.0.0.1", dst], stdin=f)
    tmp.unlink()


def setup():
    if not hostctl.up(hostctl.PORTS["mysql"]):
        raise RuntimeError("MySQL isn't running - start the servers first (Play-BG3.cmd -NoClient).")
    # the configs (both realms') - and the folder with them
    _run([sys.executable, str(ROOT / "tools" / "make_configs.py")])
    (TEST / "logs").mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "server").iterdir():
        if f.suffix.lower() in (".exe", ".dll") and f.name.lower() != "authserver.exe" and not (TEST / f.name).exists():
            shutil.copy2(f, TEST / f.name)
    print("server-test: worldserver, DLLs, configs")
    # the databases
    if not _db_exists("bg3_world_test"):
        print("copying bg3_world -> bg3_world_test (a few minutes)...", flush=True)
        _copy_db("bg3_world", "bg3_world_test")
    else:
        print("bg3_world_test: there already")
    if not _db_exists("bg3_characters_test"):
        print("bg3_characters_test: the schema, empty...", flush=True)
        keep = [t for t in sorted(hostctl.KEEP) if t != "dnd_server_setting" and
                hostctl.sql(f"SHOW TABLES LIKE '{t}'", db="bg3_characters")]
        _copy_db("bg3_characters", "bg3_characters_test", schema_only=True, data_tables=keep)
    else:
        print("bg3_characters_test: there already")
    # the realm list: same addresses as the play realm, the test port, GM accounts only
    if not hostctl.sql("SELECT id FROM realmlist WHERE id = 2", db="bg3_auth"):
        hostctl.sql("INSERT INTO realmlist (id, name, address, localAddress, localSubnetMask, port, icon, flag, timezone, "
                    "allowedSecurityLevel, population, gamebuild) SELECT 2, 'BG3-WoW Test', address, localAddress, "
                    "localSubnetMask, 8106, icon, flag, timezone, 3, 0, gamebuild FROM realmlist WHERE id = 1", db="bg3_auth")
        print("realm list: BG3-WoW Test (GM accounts only)")
    else:
        print("realm list: there already")
    print("Done. Start it with scripts/start-test.ps1 (or the control panel).")


def world():
    hostctl.sql("DROP DATABASE IF EXISTS bg3_world_test", db="mysql")
    _copy_db("bg3_world", "bg3_world_test")
    print("bg3_world_test copied again from bg3_world")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd not in ("setup", "world"):
        print(__doc__)
        sys.exit(2)
    try:
        {"setup": setup, "world": world}[cmd]()
    except RuntimeError as e:
        print("Stopped:", e)
        sys.exit(1)
