"""Where the server can be reached, for players on other machines (create_account.py, the friend launcher and bundle).

LAN_ADDRESS is this PC's address on the ZeroTier network (the same one the WotLK project's friends use, ZEROTIER_NETWORK):
it never changes, and it works for a friend in the house (ZeroTier goes straight over the Wi-Fi) or anywhere else. The
realm hands it to clients connecting from elsewhere; a client on this PC itself still gets 127.0.0.1
(realmlist.localAddress). Changing it: here, then create_account.py (any account) or the realmlist row, and a publish.
"""
LAN_ADDRESS = "10.62.26.7"
ZEROTIER_NETWORK = "76fc96e4981617d2"
AUTH_PORT = 3725
WORLD_PORT = 8086
