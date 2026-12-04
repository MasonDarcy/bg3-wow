"""Razorman Christmas's merchants (tools/shops.py reads these with --campaign razorman): the stock vendors of the
Crossroads and Razor Hill, selling the same 5e list as the main campaign's. The Downs have nothing left to sell, Camp
Taurajo is shut to quillboar and Orgrimmar is the Warchief's: the road's first market is the Crossroads.

SHOPS:  vendor entry -> the items it sells (tools/shops.py ITEMS)
PRIZES: vendor entry -> the one good piece it keeps behind the counter (tools/premium.py PREMIUM)
"""
from shops import SIMPLE, MARTIAL, RANGED, LIGHT_MEDIUM, ALL_ARMOR, POTIONS, SCROLLS1, SCROLLS2, SCROLLS3, \
    ARROWS1, ARROWS2, GRENADES1, GRENADES2

SHOPS = {
    # the Crossroads (level 5)
    3479: SIMPLE + MARTIAL,                                     # Nargal Deatheye, weaponsmith
    3483: LIGHT_MEDIUM,                                         # Jahan Hawkwing, leather and mail
    3488: RANGED + ARROWS1,                                     # Uthrok, bowyer and gunsmith
    3481: POTIONS + SCROLLS1 + SCROLLS2 + GRENADES1,            # Barg, general supplies
    3490: POTIONS + SCROLLS2 + SCROLLS3 + GRENADES2,            # Hula'mahi, reagents and herbs
    # Razor Hill (level 6)
    3163: SIMPLE + MARTIAL,                                     # Uhgar, weaponsmith
    3167: ALL_ARMOR,                                            # Wuark, armourer and shieldcrafter
    3165: RANGED + ARROWS2,                                     # Ghrawt, bowyer
    3166: [56, 799, 6524],                                      # Cutac, cloth and leather
    3168: POTIONS + [1710] + SCROLLS2 + SCROLLS3 + GRENADES2,   # Flakk, trade supplies
}
PRIZES = {
    3479: 3195,     # Axehand Greataxe +1
    3483: 6336,     # Rothgar Chain Shirt +1
    3488: 27640,    # Stover Heavy Crossbow +1
    3481: 5242,     # Wand of Healing Word
    3490: 5071,     # Wand of Web
    3163: 6982,     # Ironwill Warhammer +2
    3167: 8138,     # Westbrook Splint +1
    3165: 23409,    # Eastvale Longbow +2
    3166: 2309,     # Farstrider Boots
}
