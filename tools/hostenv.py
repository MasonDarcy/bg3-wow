"""This PC's own setup for running and building BG3-WoW: who you are, where MySQL / Boost / OpenSSL live, the shared folder.

Everything machine-specific comes from here, so the same repo runs on Mason's, mightmoo's and yuri's PCs (user: "share the
bg3 WoW project ... so they can modify/host it"). The settings are `local.json` at the repo root - NOT in git, written by
scripts/setup-host.ps1 - and every key is optional: the defaults are Mason's PC, where all of this was built.

    {"name": "yuri", "mysql_dir": "C:/Users/yuri/BG3-mysql", "boost_root": "C:/Users/yuri/BG3-boost",
     "openssl_root": "C:/Program Files/OpenSSL-Win64", "shared_dir": "C:/Users/yuri/BG3Shared"}

    python tools/hostenv.py          print the settings in use
    python tools/hostenv.py --sh     the same as shell variables, for scripts/build.sh
    python tools/hostenv.py --ps     ... and as PowerShell assignments, for scripts/start.ps1
"""
import json
import socket
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_CFG_FILE = ROOT / "local.json"
try:
    # utf-8-sig: Windows PowerShell 5.1 (and Notepad) write a BOM, which plain utf-8 json refuses (mightmoo's setup, 2026-12-01)
    CFG = json.loads(_CFG_FILE.read_text(encoding="utf-8-sig")) if _CFG_FILE.exists() else {}
except ValueError as e:
    raise SystemExit(f"local.json is not valid JSON: {e}")

CREW = ["Mason", "mightmoo", "yuri"]
NAME = CFG.get("name", "Mason")
MYSQL_DIR = Path(CFG.get("mysql_dir", r"C:\dev\wotlk-server\mysql"))   # Mason's: the WotLK project's MySQL, binaries only
MYSQL_BIN = MYSQL_DIR / "bin"
MYSQL_EXE = MYSQL_BIN / "mysql.exe"
MYSQLD_EXE = MYSQL_BIN / "mysqld.exe"
BOOST_ROOT = Path(CFG.get("boost_root", r"C:\local\boost_1_87_0"))
OPENSSL_ROOT = Path(CFG.get("openssl_root", r"C:\Program Files\OpenSSL-Win64"))
SHARED = Path(CFG.get("shared_dir", Path.home() / "BG3Shared"))            # Syncthing: the baton, saves, the kit
FRIEND_DIR = Path(CFG.get("friend_dir", ROOT.parent / "bg3-wow-friend"))  # friend bundle and the update server's files
DBC_REFERENCE = Path(CFG.get("dbc_reference", r"C:\dev\wotlk-server\server\data\dbc"))

ZEROTIER_PREFIX = "10.62.26."          # the crew's ZeroTier network (server_net.ZEROTIER_NETWORK)


def zerotier_address():
    """This PC's address on the ZeroTier network: what other players connect to when this PC hosts. local.json "address"
    wins; otherwise the first IPv4 on this machine inside the ZeroTier subnet; None if ZeroTier is down."""
    if CFG.get("address"):
        return CFG["address"]
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip.startswith(ZEROTIER_PREFIX):
                return ip
    except OSError:
        pass
    return None


def _values():
    return {"ROOT": ROOT, "NAME": NAME, "MYSQL_DIR": MYSQL_DIR, "BOOST_ROOT": BOOST_ROOT, "OPENSSL_ROOT": OPENSSL_ROOT,
            "SHARED": SHARED, "FRIEND_DIR": FRIEND_DIR, "ADDRESS": zerotier_address() or ""}


if __name__ == "__main__":
    vals = _values()
    if "--sh" in sys.argv:
        for k, v in vals.items():      # forward slashes: cmake and bash both take C:/... paths
            print(f"BG3_{k}='{Path(v).as_posix() if isinstance(v, Path) else v}'")
    elif "--ps" in sys.argv:
        for k, v in vals.items():
            print(f"$BG3_{k} = '{v}'")
    else:
        print(f"settings: {_CFG_FILE if _CFG_FILE.exists() else 'none (Mason-PC defaults)'}")
        for k, v in vals.items():
            ok = "" if not isinstance(v, Path) or k in ("SHARED", "FRIEND_DIR") or v.exists() else "   <- MISSING"
            print(f"  {k:<12} {v}{ok}")
