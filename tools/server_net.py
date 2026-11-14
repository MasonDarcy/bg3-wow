"""Where the server can be reached, for players on other machines (make_configs.py, create_account.py, the friend bundle).

LAN_ADDRESS is this PC's address on the home network (Wi-Fi). The realm hands it to clients connecting from elsewhere;
a client on this PC itself still gets 127.0.0.1 (realmlist.localAddress), so your own play doesn't depend on it.
If the router hands this PC a different address, change it here, then run make_configs.py and create_account.py
(any account) - or just update the realmlist row - and give your friends a new realmlist.wtf.
"""
LAN_ADDRESS = "192.168.2.22"
AUTH_PORT = 3725
WORLD_PORT = 8086
