"""Writes server/configs/{world,auth}server.conf from the .dist files with the bg3 settings."""
import re
from pathlib import Path

import hostenv

ROOT = Path(__file__).resolve().parent.parent
CONF = ROOT / "server" / "configs"
PW = dict(l.split("=", 1) for l in (ROOT / "db-password.txt").read_text().split())["acore"]
DB = "127.0.0.1;3308;acore;" + PW + ";{}"

AUTH = {
    "LoginDatabaseInfo": f'"{DB.format("bg3_auth")}"',
    "RealmServerPort": "3725",
    "BindIP": '"0.0.0.0"',                   # every address: this PC and the home network (friends: tools/server_net.py)
    "LogsDir": '"logs"',
}
WORLD = {
    "LoginDatabaseInfo": f'"{DB.format("bg3_auth")}"',
    "WorldDatabaseInfo": f'"{DB.format("bg3_world")}"',
    "CharacterDatabaseInfo": f'"{DB.format("bg3_characters")}"',
    "DataDir": '"data"',
    "LogsDir": '"logs"',
    "WorldServerPort": "8086",
    "BindIP": '"0.0.0.0"',
    "Ra.Enable": "0",
    # SOAP on localhost only (this BG3 server, never the live one): lets tools run GM commands such as
    # ".dnd spawncheck fix" without anyone typing them in game
    "SOAP.Enabled": "1",
    "ActivateWeather": "0",                   # mod-dnd drives the weather (DndWeather.cpp); the core's random weather is off
    "SOAP.IP": '"127.0.0.1"',
    "SOAP.Port": "7979",
    "Updates.EnableDatabases": "7",
    "Updates.AutoSetup": "1",
    "SourceDirectory": f'"{(ROOT / "azerothcore").as_posix()}"',
    "MySQLExecutable": f'"{hostenv.MYSQL_EXE.as_posix()}"',
    "MapUpdate.Threads": "1",
    "MaxPlayerLevel": "60",
    "Rate.Talent": "0",
    "Rate.Health": "0.0001",
    "Rate.XP.Kill": "0",
    "Rate.XP.Quest": "0",
    "Rate.XP.Explore": "0",
    "Rate.Drop.Money": "0",
    # open: warrior (fighter), rogue, shaman (barbarian), mage (wizard), priest (sorcerer), warlock, druid (monk);
    # shut: paladin, hunter, death knight
    "CharacterCreating.Disabled.ClassMask": "32",   # only the Death Knight (Paladin = Bard, Hunter = Druid, Priest = Cleric)
    "SkipCinematics": "2",
    "Warden.Enabled": "0",
    "Console.Enable": "0",
    "SkillGain.Weapon": "0",
    "SkillGain.Defense": "0",
    "StartPlayerMoney": "0",
    "PlayerStart.MapsExplored": "0",
}
EXTRA_WORLD = """
###################################################################################################
# mod-dnd
#    Dnd.LogFile           - dice / combat log (relative to the worldserver folder)
#    Dnd.PlayerTurnSeconds - auto end a player's turn after this many seconds (0 = never)
#    Dnd.PartySize         - the party every fight is tuned for, whoever turns up (4: the real game; 2 while testing)
Dnd.LogFile = "logs/dnd.log"
Dnd.PlayerTurnSeconds = 0
Dnd.RestoreSlotsOnDeath = 1
Dnd.PartySize = 4
"""


# The test realm (realm 2, "BG3-WoW Test"; scripts/start-test.ps1, tools/hostctl.py --realm test): a second worldserver
# in server-test\ with its own databases, ports and logs - the self-tests run there while the play realm stays up.
# Same login server and accounts; the map data is the play realm's (read-only). GM accounts only (realmlist).
TEST_ROOT = ROOT / "server-test"
TEST_WORLD = dict(WORLD, **{
    "RealmID": "2",
    "WorldDatabaseInfo": f'"{DB.format("bg3_world_test")}"',
    "CharacterDatabaseInfo": f'"{DB.format("bg3_characters_test")}"',
    "DataDir": f'"{(ROOT / "server" / "data").as_posix()}"',
    "WorldServerPort": "8106",
    "SOAP.Port": "7980",
})

# Razorman Christmas (tools/razorman_realm.py): two more worldservers on the same login server - realm 3, "BG3 Razorman"
# (server-razorman\, everyone) and realm 4, "BG3 Razorman Test" (server-razorman-test\, GM accounts only). Their own
# databases; their SQL from the campaign's tree (SourceDirectory realms\razorman: tools/campaign.py); Horde races only
# (every hero is a quillboar under the look); levels 1-8; the Barrens, Durotar and Orgrimmar are the towns.
RAZORMAN_ROOT = ROOT / "server-razorman"
RAZORMAN_TEST_ROOT = ROOT / "server-razorman-test"
RAZORMAN_SOURCE = ROOT / "realms" / "razorman"
RAZORMAN_WORLD = dict(WORLD, **{
    "RealmID": "3",
    "WorldDatabaseInfo": f'"{DB.format("bg3_world_razorman")}"',
    "CharacterDatabaseInfo": f'"{DB.format("bg3_characters_razorman")}"',
    "DataDir": f'"{(ROOT / "server" / "data").as_posix()}"',
    "SourceDirectory": f'"{RAZORMAN_SOURCE.as_posix()}"',
    "CharacterCreating.Disabled.RaceMask": "1101",    # Human, Dwarf, Night Elf, Gnome, Draenei: the Horde's races only
    "WorldServerPort": "8116",
    "SOAP.Port": "7981",
})
RAZORMAN_TEST_WORLD = dict(RAZORMAN_WORLD, **{
    "RealmID": "4",
    "WorldDatabaseInfo": f'"{DB.format("bg3_world_razorman_test")}"',
    "CharacterDatabaseInfo": f'"{DB.format("bg3_characters_razorman_test")}"',
    "WorldServerPort": "8126",
    "SOAP.Port": "7982",
})
EXTRA_RAZORMAN = EXTRA_WORLD + """
# Razorman Christmas (DndRazorman.cpp)
#    Dnd.Campaign  - which campaign's rules this realm plays: main | razorman
#    Dnd.MaxLevel  - the realm's last level
#    Dnd.TownZones - the zones that are towns (no ambushes; townsfolk talk): the Barrens, Durotar, Orgrimmar
Dnd.Campaign = "razorman"
Dnd.MaxLevel = 8
Dnd.TownZones = "17,14,1637"
"""


def write(name, values, extra="", conf_dir=CONF):
    text = (CONF / f"{name}.conf.dist").read_text(encoding="utf-8")
    for k, v in values.items():
        pat = re.compile(rf"^{re.escape(k)}\s*=.*$", re.M)
        if not pat.search(text):
            raise SystemExit(f"{name}: no key {k}")
        text = pat.sub(f"{k} = {v}".replace("\\", "\\\\"), text, count=1)
    conf_dir.mkdir(parents=True, exist_ok=True)
    (conf_dir / f"{name}.conf").write_text(text + extra, encoding="utf-8")


write("authserver", AUTH)
write("worldserver", WORLD, EXTRA_WORLD)
write("worldserver", TEST_WORLD, EXTRA_WORLD, TEST_ROOT / "configs")
write("worldserver", RAZORMAN_WORLD, EXTRA_RAZORMAN, RAZORMAN_ROOT / "configs")
write("worldserver", RAZORMAN_TEST_WORLD, EXTRA_RAZORMAN, RAZORMAN_TEST_ROOT / "configs")
print("configs written (the play realm's; the test realm's in server-test\\configs; Razorman Christmas's in "
      "server-razorman\\configs and server-razorman-test\\configs)")
