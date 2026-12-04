"""Razorman Christmas's titles (CharTitles.dbc rows, tools/make_patch.py; given by tools/rm_endgame.py and the
campaign's achievements). Not spoilers: a title says what was done, never how. One client serves both campaigns, so
these rows are in the patch for everyone (tools/endgame.py ALL_TITLES); only the Razorman realm ever awards them.

    id -> (name, bit index)     the next free after the main campaign's 178-180 (bits 143-145)
"""
TITLES = {
    181: ("%s, Thornfeast Hero", 146),             # the Warchief of Winter, however it ended
    182: ("%s the Merry", 147),                    # ... and he came to the feast
    183: ("%s, Bane of Winter's Warchief", 148),    # ... and he was beaten
    184: ("%s the Unseen", 149),                   # the tree, out from under the Kor'kron's noses
    185: ("%s, Friend of Mangletooth", 150),         # Mangletooth, out of Camp Taurajo without a blow
    186: ("%s of the Three Tribes", 151),           # Razormane, Bristleback and Durotar at one fire
}
