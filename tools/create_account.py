"""Create (or reset) a bg3 account with SRP6 credentials: python tools/create_account.py USER PASS [gmlevel]
(gmlevel defaults to 3, a GM; give friends 0.)"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

from hostenv import MYSQL_EXE
from server_net import LAN_ADDRESS, WORLD_PORT

ROOT = Path(__file__).resolve().parent.parent
PW = dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]
N = int("894B645E89E1535BBDAD5B8B290650530801B18EBFBF5E8FAB3C82872A3E9BB7", 16)
g = 7


def mysql(sql):
    return subprocess.run([str(MYSQL_EXE), "-h127.0.0.1", "-P3308", "-uacore", f"-p{PW}", "-N",
                           "bg3_auth", "-e", sql], capture_output=True, text=True, check=True).stdout


def main():
    user, password = sys.argv[1].upper(), sys.argv[2].upper()
    gm = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    salt = os.urandom(32)
    h1 = hashlib.sha1(f"{user}:{password}".encode()).digest()
    x = int.from_bytes(hashlib.sha1(salt + h1).digest(), "little")
    v = pow(g, x, N).to_bytes(32, "little")
    mysql(f"DELETE FROM account_access WHERE id IN (SELECT id FROM account WHERE username='{user}');"
          f"DELETE FROM account WHERE username='{user}';"
          f"INSERT INTO account (username, salt, verifier, expansion) VALUES ('{user}', X'{salt.hex()}', X'{v.hex()}', 2);")
    if gm:
        mysql(f"INSERT INTO account_access (id, gmlevel, RealmID) SELECT id, {gm}, -1 FROM account WHERE username='{user}';")
    # friends on the home network get LAN_ADDRESS; a client on this PC gets 127.0.0.1 (Realm::GetAddressForClient)
    mysql(f"UPDATE realmlist SET name='BG3 WoW', address='{LAN_ADDRESS}', localAddress='127.0.0.1', "
          f"localSubnetMask='255.255.255.0', port={WORLD_PORT} WHERE id=1;")
    print(f"account {user} ready (gm {gm})")


if __name__ == "__main__":
    main()
