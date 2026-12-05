"""SPOILERS (the opening only, which every player sees). Razorman Christmas's prologue: the cinematic a new character
sees on first coming into the world (tools/cinema.py; mod-dnd DndCinema.cpp; addon DnDCinema.lua). /prologue plays it
again.

Thornfeast Eve, the night before the heroes wake: the Razorfen camp below the Downs asleep round the Thornheart, and the
raid that takes it - told by Elder Bramblewhisk, whose fire the heroes wake by. Every scene of Act I is set up here:

  301 Grumblesnout, on watch, dozes off - and wakes to an axe          (he'll tell what he saw, if he's made to)
  302 the goblin haulers, hired for the job, and the leftovers they're promised
  303 the only snowman in the Barrens, on the ridge, watching them go
  304 Old Snoutmother wakes with the feast-crown over one eye and a lantern in her tusks
  305 Grunt Thokk trips over a present, drops his buckle (the iron by the pit), and is left behind on a bad ankle
and the campaign: the giant in the red coat and the white beard (the Warchief, in the Great-father's coat - never named
here: Thokk names him), Mangletooth taken because he carves, and the carved white wolf that stops the giant cold.

The marks are in the camp as the client's map has it (tools/rm_world.py START is the heroes' spot; the bonfire, the
lean-tos and the gate's torches are the map's own): the Thornheart stood in the Bare Clearing (301), west of the fire.
"""
import math

from cinema import (Scene, LIGHT_SNOW, MEDIUM_SNOW, TALK, LAUGH, POINT, SHOUT, QUESTION, ATTACK1H, ATTACK2H,
                    WOUND, WOUND_HARD, LOOT, ROAR, BATTLE_ROAR, CRY, EXCLAIM, NO, STAND, SIT, SLEEP, DEAD, KNEEL,
                    STATE_NONE)

SC = Scene(1, "Thornfeast Eve", trigger="first_login")

# ------------------------------------------------------------------------------ the places
TREE = (-4655.0, -2201.0)            # the Thornheart, in the Bare Clearing
FIRE = (-4621.0, -2266.0)            # the camp's bonfire (the map's own)
GATE = (-4587.0, -2294.0)            # between the north gate's torches
OUTSIDE = (-4566.0, -2300.0)         # the north road, just outside
POST = (-4645.0, -2222.0)            # Grumblesnout's watch, between the fire and the tree
HERO = (-4590.0, -2280.0)            # where a new character stands (tools/rm_world.py START)
ELDER = (-4606.9, -2265.6)           # Elder Bramblewhisk, the present day's (tools/rm_endgame.py)
ELDER_ENTRY = 9102011
SNOWMAN_RIDGE = (-4845.9, -2328.1)   # 303's ridge

# ------------------------------------------------------------------------------ the cast
KORKRON = (14360, 14361, 14362)      # Kor'kron Elite: black iron, red
AXE, BOW = 5289, 2507                # (their own: an axe, a bow on the back)
WOLF = 207                           # a black riding wolf (a mount)
DOOMHAMMER, CARVING_KNIFE, BONE_SPEAR, THOKK_SPEAR = 12183, 2140, 1726, 2182
PRESENTS = (32803, 32804, 32805, 32806, 32807, 32808)     # tools/cinema.py LOOKS: the client patch's
THORNHEART = 32801

tree = SC.actor("the Thornheart", THORNHEART, (*TREE, 0.4), scale=0.85)
gift_spots = [(-4652.2, -2199.6, 0.3), (-4652.6, -2203.4, 1.9), (-4656.4, -2204.0, 3.0), (-4658.0, -2200.4, 4.2),
              (-4655.6, -2197.9, 5.4), (-4653.6, -2196.9, 2.6)]
gifts = [SC.actor(f"present {i + 1}", PRESENTS[i], spot, scale=1.2) for i, spot in enumerate(gift_spots)]
mangletooth = SC.actor("Mangletooth", 1346, (-4650.4, -2204.6, 2.2), weapons=(CARVING_KNIFE,), stand=SLEEP)
pups = [SC.actor("a Razorfen pup", d, spot, scale=0.45, stand=SLEEP) for d, spot in
        ((6108, (-4649.2, -2206.4, 1.0)), (4758, (-4651.6, -2206.9, 4.0)), (1963, (-4648.6, -2203.8, 5.5)),
         (6105, (-4614.6, -2255.2, 2.0)), (6108, (-4612.8, -2257.8, 3.3)))]
grumblesnout = SC.actor("Old Grumblesnout", 6108, (*POST, 5.39), weapons=(BONE_SPEAR,))
snoutmother = SC.actor("Old Snoutmother", 4713, (-4613.5, -2256.6, 1.2), stand=SLEEP)

# the raiders (not in the world until their shots place them)
giant = SC.actor("the giant in the red coat", 13370, (*OUTSIDE, 2.4), scale=1.18, weapons=(DOOMHAMMER,), shown=False)
sergeant = SC.actor("a Kor'kron sergeant", KORKRON[1], (*OUTSIDE, 2.4), weapons=(AXE, 0, BOW), shown=False)
grunts = [SC.actor("a Kor'kron", KORKRON[i % 3], (*OUTSIDE, 2.4), weapons=(AXE, 0, BOW), shown=False) for i in range(4)]
riders = [SC.actor("a Kor'kron wolf rider", KORKRON[(i + 2) % 3], (*OUTSIDE, 2.4), mount=WOLF, weapons=(AXE,),
                   shown=False) for i in range(2)]
kodo = SC.actor("the war kodo", 6269, (*OUTSIDE, 2.4), shown=False)
sprocket = SC.actor("Sprocket Snowcrank", 13342, (*OUTSIDE, 2.4), shown=False)
fizzy = SC.actor("Fizzy Tinselgrip", 13344, (*OUTSIDE, 2.4), shown=False)
thokk = SC.actor("Grunt Thokk", 4259, (*OUTSIDE, 2.4), weapons=(THOKK_SPEAR,), shown=False)
snowman = SC.actor("the snowman on the ridge", 13730, (*SNOWMAN_RIDGE, 3.6))

ELDER_NAME = "Elder Bramblewhisk"
GIANT = "The Giant in the Red Coat"


def toward(frm, to):
    import math
    return math.atan2(to[1] - frm[1], to[0] - frm[0]) % (2 * math.pi)


# ------------------------------------------------------------------------------ 1. Thornfeast Eve
SC.at(0.0)
SC.cam(eye=(-4632.0, -2228.0), at=TREE, lift=4.5)                 # high over the camp, the tree lit beyond
SC.night(23)
SC.weather(LIGHT_SNOW, 0.35)
SC.music(2533)                                                     # (night in the forest: quiet)
SC.fadein(2.5)
SC.at(0.2)
SC.cam(eye=(-4642.5, -2214.5), at=TREE, lift=3.0, glide=9.0)       # ... and slowly in
SC.at(1.5)
SC.title("Thornfeast Eve", 4.5)
SC.at(2.5)
SC.narrate("Below the Downs, the Thornheart was up, the presents under it, the lanterns lit.")
SC.at(6.5)
SC.narrate("Every pup in the camp was asleep - or pretending to be - so the Great Boar would come down the smoke-hole.")

# ------------------------------------------------------------------------------ 2. under the tree
SC.at(10.5)
SC.cam(eye=(-4644.2, -2211.8), at=(-4650.0, -2205.2), lift=0.6)
SC.at(10.6)
SC.cam(eye=(-4645.6, -2210.3), at=(-4650.4, -2204.9), lift=0.6, glide=7.0)
SC.at(11.0)
SC.narrate("Mangletooth the toymaker slept under the tree, as he did every Thornfeast, to keep the pups from peeking.")
SC.at(13.4)
SC.stand(pups[0], STAND)
SC.at(13.9)
SC.walk(pups[0], -4651.6, -2202.6, speed=1.2)
SC.at(15.6)
SC.say(mangletooth, "Mangletooth", "(without opening his eyes) ...No peeking.", emote=-1)
SC.at(15.8)
SC.stop(pups[0])                                                   # (caught: frozen)
SC.at(16.2)
SC.emote(pups[0], CRY)
SC.at(16.6)
SC.walk(pups[0], -4649.2, -2206.4, speed=2.6)                     # (caught: back to bed, quick)
SC.at(21.0)
SC.stand(pups[0], SLEEP)

# ------------------------------------------------------------------------------ 3. the watch
SC.at(18.0)
SC.cam(eye=(-4639.6, -2228.6), at=POST, lift=1.5)
SC.at(18.1)
SC.cam(eye=(-4640.6, -2227.4), at=POST, lift=1.4, glide=6.0)
SC.at(18.5)
SC.narrate("And old Grumblesnout kept the watch.")
SC.at(20.0)
SC.stand(grumblesnout, SIT)
SC.at(21.4)
SC.stand(grumblesnout, SLEEP)
SC.at(22.0)
SC.say(grumblesnout, "Old Grumblesnout", "Hnnk... zzz...", emote=-1)
SC.at(23.4)
SC.narrate("Mostly.")

# ------------------------------------------------------------------------------ 4. iron in the snow
SC.at(25.0)
SC.music(6065)                                                     # (mystery)
SC.cam(eye=(-4613.0, -2274.0), at=(-4589.0, -2292.0), lift=1.8)
SC.sound(9036)                                                     # a wolf, howling
column = [(riders[0], -4598.0, -2283.0, -4572.0, -2299.0), (riders[1], -4600.5, -2287.5, -4574.0, -2303.0),
          (sergeant, -4596.0, -2287.0, -4570.0, -2301.0), (grunts[0], -4594.0, -2283.5, -4568.0, -2298.0),
          (grunts[1], -4593.0, -2290.0, -4567.0, -2304.0), (grunts[2], -4591.0, -2285.0, -4564.0, -2299.0),
          (grunts[3], -4590.0, -2289.5, -4563.0, -2303.0), (kodo, -4588.0, -2286.5, -4561.0, -2301.0),
          (sprocket, -4586.0, -2290.5, -4558.5, -2304.5), (fizzy, -4585.5, -2288.0, -4558.0, -2302.0),
          (thokk, -4583.0, -2289.0, -4555.0, -2302.0)]
for a, tx, ty, sx, sy in column:
    SC.place(a, sx, sy, toward((sx, sy), (tx, ty)))
SC.at(25.3)
for a, tx, ty, sx, sy in column:
    SC.walk(a, tx, ty, speed=2.6)
SC.at(25.8)
SC.narrate("Then came iron in the snow. And wolves.")
SC.at(26.0)
SC.cam(eye=(-4612.0, -2275.5), at=(-4596.0, -2287.5), lift=1.8, glide=7.5)
SC.at(30.5)
SC.say(sergeant, "A Kor'kron Sergeant", "(a hiss) Quiet back there!", emote=-1)
SC.at(32.2)
SC.say(thokk, "Grunt Thokk", "Sorry. Sorry, Sarge. There's a rope.")

# ------------------------------------------------------------------------------ 5. the giant
GIANT_START, GIANT_MARK = (-4630.0, -2247.0), (-4651.6, -2207.2)
SC.at(32.5)                                                        # (on his way already, out of the picture)
SC.place(giant, *GIANT_START, toward(GIANT_START, GIANT_MARK))
SC.at(32.6)
SC.walk(giant, *GIANT_MARK, speed=4.3)
SC.at(34.5)
SC.music(3402)                                                     # (Orgrimmar's drums)
behind = [(sergeant, -4645.5, -2215.0), (grunts[0], -4647.0, -2212.0), (grunts[1], -4643.0, -2210.5),
          (grunts[2], -4648.6, -2216.8), (grunts[3], -4642.0, -2214.6), (riders[0], -4639.5, -2217.5),
          (riders[1], -4638.0, -2208.0), (kodo, -4636.0, -2223.0), (sprocket, -4638.8, -2228.0),
          (fizzy, -4636.6, -2229.4), (thokk, -4641.4, -2220.0)]
# his raiders behind him on the road, two by two (through the bramble tunnel north of the fire, the way he goes)
_road = math.hypot(GIANT_MARK[0] - GIANT_START[0], GIANT_MARK[1] - GIANT_START[1])
_back = ((GIANT_START[0] - GIANT_MARK[0]) / _road, (GIANT_START[1] - GIANT_MARK[1]) / _road)
_side = (_back[1], -_back[0])
for k, (a, tx, ty) in enumerate(behind):
    row, two = divmod(k, 2)
    d, s = 2.5 + 1.8 * row, (1.0 if two else -1.0)
    sx, sy = GIANT_START[0] + _back[0] * d + _side[0] * s, GIANT_START[1] + _back[1] * d + _side[1] * s
    SC.place(a, round(sx, 1), round(sy, 1), toward((sx, sy), GIANT_MARK))
# down the road from the tree, in the dark: he comes out of the brambles (a camera any nearer the tunnel sees only its
# roof) and toward the tree, and the camera comes with him the last of the way
SC.cam(eye=(-4653.0, -2203.6), at=(-4642.8, -2226.0), lift=2.2)
SC.at(34.7)
for a, tx, ty in behind:
    SC.walk(a, tx, ty, speed=4.0)
SC.at(35.5)
SC.narrate("At their head walked a giant in a red coat and a white beard.")
SC.at(37.4)
SC.cam(eye=(-4653.0, -2203.6), at=(-4649.4, -2212.4), lift=2.2, glide=7.0)
SC.at(44.4)
SC.face(giant, toward(GIANT_MARK, TREE))

# ------------------------------------------------------------------------------ 6. "Take it."
SC.at(45.0)
SC.cam(eye=(-4655.4, -2202.4), at=GIANT_MARK, lift=2.3)
SC.at(45.1)
SC.cam(eye=(-4655.8, -2201.6), at=GIANT_MARK, lift=2.4, glide=5.5)
SC.at(45.6)
SC.emote(giant, LAUGH)
SC.at(45.8)
SC.say(giant, GIANT, "HO. HO. HO.", emote=-1)
SC.at(48.6)
SC.say(giant, GIANT, "Take it. All of it.", emote=POINT)

# ------------------------------------------------------------------------------ 7. the raid
SC.at(51.0)
SC.music(6077)                                                     # (battle)
SC.weather(LIGHT_SNOW, 0.5)
SC.cam(eye=(-4630.5, -2225.5), at=(-4648.5, -2209.0), lift=1.6)
# four of them at the presents: each grabs his as he gets there, and it's gone under his hands
looters = [(grunts[0], gifts[0]), (grunts[1], gifts[1]), (grunts[2], gifts[2]), (grunts[3], gifts[4])]
came_from = {id(a): (tx, ty) for a, tx, ty in behind}
for g, gift in looters:
    gx, gy = gift.x + 0.9, gift.y + 0.6
    there = 51.0 + math.hypot(gx - came_from[id(g)][0], gy - came_from[id(g)][1]) * 1.1 / 7.0
    SC.at(51.0)
    SC.run(g, gx, gy, speed=7.0)
    SC.at(round(there + 0.1, 1))
    SC.face(g, toward((gx, gy), (gift.x, gift.y)))
    SC.emote(g, LOOT)
    SC.at(round(there + 0.9, 1))
    SC.hide(gift, seen=True)                                       # (picked up, under the looter's hands)
SC.at(51.3)
scatter = [(-4646.0, -2196.0), (-4662.0, -2214.0), (-4659.0, -2190.0)]
for pup, (x, y) in zip(pups[:3], scatter):
    SC.stand(pup, STAND)
    SC.run(pup, x, y, speed=4.5)
SC.at(51.6)
SC.stand(mangletooth, STAND)
SC.at(53.0)
SC.stand(grumblesnout, STAND)
SC.say(grumblesnout, "Old Grumblesnout", "Wha - RAIDERS! RAIDERS AT THE TREE!", emote=SHOUT)
SC.at(54.2)
SC.run(grumblesnout, -4644.4, -2216.6, speed=5.0)
SC.place(snoutmother, -4628.0, -2237.0, toward((-4628.0, -2237.0), (-4664.0, -2214.0)))
SC.stand(snoutmother, STAND)
SC.at(54.4)
SC.run(snoutmother, -4676.0, -2205.0, speed=8.0)
SC.at(55.4)
SC.emote(sergeant, ATTACK1H)
SC.at(55.7)
SC.emote(grumblesnout, WOUND_HARD)
SC.at(56.0)
SC.narrate("Old Snoutmother woke wearing the feast-crown over one eye and a lit lantern in her tusks. Nobody knows how.")
SC.at(56.4)
SC.stand(grumblesnout, KNEEL)
SC.at(54.5)
SC.run(thokk, -4653.0, -2198.6, speed=5.8)                         # (to the presents still under the tree)
SC.at(59.2)
SC.emote(thokk, WOUND)
SC.at(59.5)
SC.stand(thokk, SIT)
SC.say(thokk, "Grunt Thokk", "OW! Who leaves presents on the GROUND?", emote=-1)
SC.at(61.3)
SC.narrate("(Something small and iron fell into the snow. Nobody noticed.)")

# ------------------------------------------------------------------------------ 8. the toymaker
SC.at(64.0)
SC.hide(snoutmother)                                               # (off in the dark: gone at the cut)
SC.place(mangletooth, -4650.6, -2203.8, toward((-4650.6, -2203.8), GIANT_MARK))
SC.place(thokk, -4646.0, -2220.5, 2.6)
SC.stand(thokk, SIT)
SC.cam(eye=(-4643.2, -2206.4), at=(-4651.2, -2205.6), lift=1.4)
SC.face(giant, toward(GIANT_MARK, (-4650.6, -2203.8)))
SC.at(64.4)
SC.say(mangletooth, "Mangletooth", "NOT THE TREE! Not on Thornfeast, you great green lump!", emote=SHOUT)
SC.at(66.4)
SC.run(mangletooth, -4651.2, -2206.2, speed=6.0)
SC.at(66.9)
SC.emote(mangletooth, ATTACK1H)
SC.at(67.4)
SC.emote(giant, ATTACK2H)
SC.at(67.8)
SC.stand(mangletooth, DEAD)

# ------------------------------------------------------------------------------ 9. the wolf
SC.at(70.5)
SC.music(2533)                                                     # (quiet again)
SC.weather(MEDIUM_SNOW, 0.6)
SC.cam(eye=(-4655.8, -2209.3), at=GIANT_MARK, lift=1.9)
SC.at(70.6)
SC.cam(eye=(-4655.2, -2209.0), at=GIANT_MARK, lift=1.6, glide=10.0)
SC.at(71.0)
SC.stand(giant, KNEEL)
SC.at(72.0)
SC.emote(giant, LOOT)
SC.at(73.0)
SC.narrate("Something had fallen from the toymaker's apron: a little white wolf, carved from pine, no bigger than a thumb.")
SC.at(78.0)
SC.say(giant, GIANT, "(very quietly) ...Bring the carver.", emote=-1)
SC.at(80.6)
SC.stand(giant, STAND)
SC.at(81.4)
SC.say(giant, GIANT, "No more feasts. Not this winter. Not ever.", emote=-1)

# ------------------------------------------------------------------------------ 10. the haul
SC.at(85.0)
SC.music(6065)
HAUL_START = (-4641.0, -2222.0)
SC.place(kodo, *HAUL_START, toward(HAUL_START, GATE))
SC.place(tree, -4645.5, -2216.0, 0.4)
SC.place(mangletooth, -4639.0, -2226.5, toward(HAUL_START, GATE))
SC.stand(mangletooth, STAND)
SC.place(grunts[0], -4637.6, -2225.0, toward(HAUL_START, GATE))
SC.place(grunts[1], -4640.4, -2228.0, toward(HAUL_START, GATE))
SC.place(giant, -4648.5, -2213.0, toward(HAUL_START, GATE))
SC.place(sprocket, -4632.5, -2236.5, toward((-4632.5, -2236.5), (-4641.0, -2222.0)))
SC.place(fizzy, -4630.4, -2238.0, toward((-4630.4, -2238.0), (-4641.0, -2222.0)))
SC.cam(eye=(-4656.5, -2198.5), at=(-4641.0, -2222.0), lift=2.5)
for a in (riders[0], riders[1], sergeant, grunts[2], grunts[3]):
    SC.place(a, -4644.0 + 3.0 * (a.id % 3), -2219.0 - 2.0 * (a.id % 2), toward(HAUL_START, GATE))
SC.at(85.3)
SC.walk(kodo, *GATE, speed=2.2)
SC.follow(tree, kodo, dist=4.5)
SC.follow(mangletooth, kodo, dist=2.5, angle=2.6)
SC.follow(grunts[0], mangletooth, dist=1.4, angle=1.6)
SC.follow(grunts[1], mangletooth, dist=1.4, angle=4.7)
for i, a in enumerate((riders[0], riders[1], sergeant, grunts[2], grunts[3])):
    SC.follow(a, kodo, dist=6.0 + 2.0 * i, angle=3.14 + (0.5 if i % 2 else -0.5))
SC.at(85.8)
SC.cam(eye=(-4648.0, -2210.0), at=(-4628.5, -2240.5), lift=2.5, glide=9.0)
SC.say(sprocket, "Sprocket Snowcrank", "Sign here, here, and... yep, that's a tree. Holiday rates, boss!")
SC.at(87.5)
SC.walk(giant, *GATE, speed=2.2)
SC.at(89.6)
SC.say(fizzy, "Fizzy Tinselgrip", "And the leftovers are ours, right? The leftovers are in the contract!")
SC.at(92.4)
SC.narrate("They took the tree, and the presents, and Mangletooth with them.")

# ------------------------------------------------------------------------------ 11. left behind
SC.at(96.0)
for a in [kodo, tree, mangletooth, giant, sergeant, *grunts, *riders]:
    SC.hide(a)
SC.place(thokk, -4606.0, -2279.5, toward((-4606.0, -2279.5), GATE))
SC.cam(eye=(-4612.5, -2274.0), at=(-4603.5, -2281.5), lift=1.5)
SC.at(96.3)
SC.walk(thokk, *GATE, speed=1.1)
SC.cam(eye=(-4606.0, -2278.5), at=(-4594.5, -2288.6), lift=1.5, glide=8.0)
SC.at(96.8)
SC.say(thokk, "Grunt Thokk", "Wait! Wait for me! I've done my ankle -")
SC.at(101.4)
SC.stop(thokk)
SC.at(101.6)
SC.say(thokk, "Grunt Thokk", "...Sarge? Guys?", emote=QUESTION)

# ------------------------------------------------------------------------------ 12. the ridge
SC.at(104.5)
SC.cam(eye=(-4840.6, -2324.2), at=SNOWMAN_RIDGE, lift=1.4)
SC.face(snowman, toward(SNOWMAN_RIDGE, (-4840.6, -2324.2)))
SC.at(104.6)
SC.cam(eye=(-4841.4, -2324.9), at=SNOWMAN_RIDGE, lift=1.3, glide=6.0)
SC.at(105.2)
SC.narrate("On the ridge, the only snowman in the Barrens watched them go.")
SC.at(107.6)
SC.face(snowman, toward(SNOWMAN_RIDGE, GATE))

# ------------------------------------------------------------------------------ 13. the next morning
SC.at(110.0)
SC.fadeout(1.4)
SC.at(111.6)
for a in [*gifts, *pups, grumblesnout, thokk, sprocket, fizzy, snowman]:
    if a not in [gifts[0], gifts[1], gifts[2], gifts[4]]:
        SC.hide(a)
SC.present(toward(HERO, ELDER))
SC.night(-1)
SC.weather(-1)
SC.music(2526)                                                     # (the Barrens)
SC.cam(eye=(-4584.0, -2288.0), at=(-4598.6, -2272.6), lift=1.3)
SC.title("The next morning", 3.0)
SC.at(112.6)
SC.fadein(1.8)
SC.cam(eye=(-4586.5, -2285.5), at=(-4600.0, -2271.2), lift=1.3, glide=5.0)
SC.at(113.8)
SC.npcemote(ELDER_ENTRY, TALK)
SC.say(None, ELDER_NAME, "That's all the pups could tell me. The tree, the presents - and Mangletooth with them.", emote=-1)
SC.at(118.6)
SC.cam(eye=(-4600.9, -2270.6), at=ELDER, lift=1.5)
SC.at(118.7)
SC.cam(eye=(-4601.6, -2270.0), at=ELDER, lift=1.5, glide=8.0)
SC.npcemote(ELDER_ENTRY, TALK)
SC.say(None, ELDER_NAME, "Old Grumblesnout was on watch. He's sat at the bare clearing ever since, and won't talk to me.",
       emote=-1)
SC.at(124.0)
SC.npcemote(ELDER_ENTRY, POINT)
SC.say(None, ELDER_NAME, "So. Somebody young, with good legs and a better nose. Somebody to go north.", emote=-1)
SC.at(129.0)
SC.cam(eye=(-4581.0, -2291.0), at=(-4600.0, -2271.0), lift=2.5)
SC.at(129.1)
SC.cam(eye=(-4574.0, -2299.0), at=(-4600.0, -2271.0), lift=3.0, glide=6.0)
SC.title("Razorman Christmas", 5.0)
SC.at(131.0)
SC.narrate("(Speak to Elder Bramblewhisk at the fire when you're ready.)")
SC.at(134.0)
SC.fadeout(1.2)
SC.at(135.4)
SC.end()

SCENE = SC
