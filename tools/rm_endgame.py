"""SPOILERS. Razorman Christmas's endgame tables (tools/endgame.py reads these with --campaign razorman): the levelled zones
with lairs and rewards on top of their XP, the party's contacts on the road, and Orgrimmar's graveyard. No portals: the
campaign walks.

CAPITALS   zone modules with LAIR / REWARDS (LEVELLED: their encounters still pay XP)
CONTACTS   the contacts (tools/rm_villagers.py): entry -> (cloned from, name, subname, map, x, y, z, o), each a
           friendly look-alike of a stock creature, standing where the stock spawns stood (tools/treat_anchors.py)
GRAVEYARDS (zone area id, map, x, y, z, Brother Marrow's o): a death in Orgrimmar is raised by its bank
"""
import rm_act1
import rm_act2
import rm_act3
import rm_act4
import rm_act5

CAPITALS = [rm_act1, rm_act2, rm_act3, rm_act4, rm_act5]          # every act ends on a boss with a lair
KEEPERS = {}
PORTALS = {}
CONTACTS = {
    9102011: (7874, "Elder Bramblewhisk", "Razorfen Elder", 1, -4606.9, -2265.6, 83.9, 5.6),
    9102012: (4436, "Quilla Lanternsnout", "Lantern-maker", 1, -4618.6, -2274.5, 83.9, 0.3),
    9102013: (4438, "Snarlwick Burrowfoot", "Razorfen Scout", 1, -2620.9, -1921.3, 97.4, 5.9),
    9102014: (13418, "Ziggle Sparkwhistle", "Smokywood Pastures", 1, -414.4, -2652.0, 96.3, 3.1),
    9102015: (4435, "Grizzle Thornhide", "Razorfen Runner", 1, 92.8, -4557.6, 54.7, 2.4),
    9102016: (15745, "Pipkin Frostwhistle", "Great-father Winter's Helper", 1, 1619.9, -4376.9, 12.3, 5.5),
    9102017: (3309, "Old Karg", "Bank Clerk", 1, 1627.3, -4376.1, 12.1, 4.0),
}
CLOSED_CAPITALS = []
GRAVEYARDS = [
    (1637, 1, 1632.0, -4382.0, 12.2, 2.30),       # Orgrimmar's bank
]
