"""SPOILERS. Razorman Christmas's casting creatures and what its creatures carry (tools/casters.py and tools/carried.py
take these instead of the main campaign's with --campaign razorman; formats as theirs). Balance as the main campaign's:
cantrips and a heal at levels 1 - 2, burning and freezing spells from level 4, the Warchief a storm of his own.
"""

CASTS = {
    9100004: "Frostbite:2",                                         # the Strange Snowman (Act I)
    9100015: "Thunderclap:2, Healing Word:1",                       # Seer Hoggra of the Bristleback (Act II)
    9100036: "Frostbite, Snowball Swarm:1",                         # the Abominable Greench (Act III)
    9100042: "Fire Bolt, Burning Hands:1, Scorching Ray:1",         # a Venture Co. pyrotechnician
    9100056: "Entangle:1, Healing Word:2",                          # Old Quillmother Sowtusk (Act IV)
    3198: "Fire Bolt, Burning Hands:1, Scorching Ray:1",            # a Burning Blade apprentice
    9100090: "Thunderwave:2, Lightning Bolt:1, Healing Word:1",     # the Warchief of Winter (Act V)
}
CARRIES = {
    9100005: "Potion of Healing:25",                                # Grunt Thokk
    9100021: "Potion of Greater Healing:30",                        # Commander Ahanu
    9100031: "Potion of Greater Healing:25",                        # Khan Ruuk
    9100053: "Potion of Greater Healing:30",                        # Gar'Thok
    3129: "Potion of Healing:20",                                   # a Kul Tiran marine
    9100061: "Potion of Superior Healing:30",                       # Gatekeeper Durza
    9100090: "Potion of Superior Healing:100",                      # the Warchief of Winter
}
