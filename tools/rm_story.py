"""SPOILERS. Razorman Christmas's story: what carries over from one encounter to the next on the Razorman realm (the
format is tools/story.py's; with --campaign razorman this module stands in under the name `story`, tools/campaign.py).

The flags the five acts set (tools/rm_act*.py), and what reads them:
  Act I     mangletooth_taken, thrall_suspected, thrall_named, sacks_saved, taurajo_known, lookout_caught, thokk_spared
  Act II    razormane_allied, bristleback_allied, wagon_sacks, gate_quiet, mangletooth_freed, cage_quiet / cage_bloody,
            gifts_redirected, manifest_read, taurajo_looks_away (the escort never comes: ABSENT), escaped_quiet
  Act III   kolkar_sworn, metzen_freed, decree_known, toll_passed, greench_friend, crossroads_rallied,
            decorations_saved, rider_pass, wind_riders_free, fireworks_spoiled (the Warchief's Feast-Breaker is gone)
  Act IV    durotar_razormane, garthok_pass, reveler_costumes, black_powder, letters_carried, blade_scattered,
            plan_masque / plan_sappers / plan_gift / plan_bold
  Act V     valley_feast, presents_recovered, greatfather_with_us, greatfather_bell, thrall_heart_known, new_wolf,
            tree_saved, tree_quiet, and the ending: thrall_redeemed / thrall_grudging / thrall_beaten (+ tree_returned)
The epilogue: whoever the party brought home stands by the Downs' fire once the Warchief's business is done, and the
Warchief himself if he came round (WORLD).
"""
import rm_act1
import rm_act2
import rm_act3
import rm_act4
import rm_act5

FACTIONS = [
    # (id, name, what they are)
    ("razorfen", "The Razorfen", "Your own people, in the Downs: the elders, the pups and Thornfeast."),
    ("horde", "The Horde", "The Warchief's people - the Crossroads, Razor Hill and Orgrimmar - and what they make of you."),
]
LEAN_NAME = ("Ruthless", "Merciful")

THREADS = []                    # (the quests' Journal lines are added by tools/quests.py: rm_quests_*.py)
OUTCOMES, STARTS, ABSENT = {}, {}, {}
for _act in (rm_act1, rm_act2, rm_act3, rm_act4, rm_act5):
    assert not set(getattr(_act, "OUTCOMES", {})) & set(OUTCOMES)
    OUTCOMES.update({k: dict(v) for k, v in getattr(_act, "OUTCOMES", {}).items()})
    STARTS.update(getattr(_act, "STARTS", {}))
    ABSENT.update(getattr(_act, "ABSENT", {}))

# the town's opinion moves with what you do in it
for _eid in (322, 323, 324, 326, 329, 335, 336, 340):
    OUTCOMES.setdefault(_eid, {})
    OUTCOMES[_eid]["fight"] = ",".join(filter(None, [OUTCOMES[_eid].get("fight", ""), "rep:horde-1"]))
for _eid in (322, 324, 329, 332, 336):
    OUTCOMES[_eid]["peace"] = ",".join(filter(None, [OUTCOMES[_eid].get("peace", ""), "rep:horde+1"]))
for _eid in (306, 309, 312, 328):
    OUTCOMES.setdefault(_eid, {})
    OUTCOMES[_eid]["peace"] = ",".join(filter(None, [OUTCOMES[_eid].get("peace", ""), "rep:razorfen+1"]))
OUTCOMES[342]["peace"] += ",rep:horde+3,rep:razorfen+2"
OUTCOMES[342]["sour"] += ",rep:razorfen+1"
OUTCOMES[342]["fight"] += ",rep:horde-2,rep:razorfen+2"

# ---------------------------------------------------------------------------- the story's own people
STORY_NPCS = {
    # entry: (cloned from, name, subname, display ids, (main hand, off hand, ranged)) - like rm_world.NPCS
    9100091: (3430, "Mangletooth", "Carver of the Razorfen", [1346], (0, 0, 0)),
    9100092: (13445, "Great-father Winter", None, [13370], (0, 0, 0)),
    9100093: (15664, "Metzen the Reindeer", None, [15903], (0, 0, 0)),
    9100094: (4949, "Thrall", "Warchief of the Horde", [4527], (12183, 0, 0)),
}
STORY_GUID_BASE, STORY_GUID_SPAN = 9004000, 99
_DOWNS = (-4590.0, -2280.0, 90.2)               # the Razorfen camp: the campaign's start, and its end
_x, _y, _z = _DOWNS
WORLD_SPAWNS = [
    # the Great-father in his cage in the Valley of Spirits, until somebody does something about it (encounter 339)
    (9004001, 9100092, 1, 1875.0, -4712.0, 40.1, 0.6),
    # the epilogue, round the Downs' fire
    (9004011, 9100091, 1, _x + 5.0, _y + 3.0, _z, 3.8),
    (9004012, 9100092, 1, _x - 4.0, _y + 4.5, _z, 5.2),
    (9004013, 9100093, 1, _x - 7.0, _y + 1.0, _z, 0.1),
    (9004014, 9100094, 1, _x + 1.0, _y + 7.0, _z, 4.6),
]
_HOME = "resolved:342,story:tree_returned"
WORLD = [
    (9004001, "!resolved:339"),
    (9004011, f"{_HOME},story:mangletooth_freed"),
    (9004012, f"{_HOME},story:greatfather_with_us"),
    (9004013, f"{_HOME},story:metzen_freed"),
    (9004014, "story:thrall_redeemed"),
]

CORPSES = {}
CORPSE_RANGE = (9100160, 9100189)

# what the Barrens, Durotar and Orgrimmar say about it: (dnd zone or 0 for anywhere, condition, line)
RUMORS = [
    (40, "story:snoutmother_calmed", "\"Old Snoutmother's asleep in the feast-pit with the pups on her. Somebody calmed "
                                     "her down without a scratch on her. Sacred sow, you know.\""),
    (40, "story:snoutmother_humbled", "\"Somebody knocked the sacred sow flat. She's sulking. Nobody's going near her "
                                      "till spring.\""),
    (0, "story:mangletooth_taken,!story:mangletooth_freed",
     "\"They say the Kor'kron took a quillboar carver south to Taurajo, in chains. For carving toys, if you'll credit it.\""),
    (42, "story:mangletooth_freed", "\"The quillboar carver's gone from the stockade - and nobody heard a thing.\""),
    (43, "story:metzen_freed", "\"A reindeer with bells on, loose on the Gold Road! Gone north, toward Orgrimmar.\""),
    (44, "story:crossroads_rallied", "\"Did you hear them singing at the Crossroads last night? Under the decree! Mankrik "
                                     "sang loudest.\""),
    (44, "story:decorations_saved", "\"The Kor'kron cart that came for the lanterns went home empty. Somebody 'lost' "
                                    "the lot.\""),
    (44, "story:fireworks_spoiled", "\"The Venture Co. men are crying into their beer. Their whole stock of fireworks "
                                    "went up in the hills at once.\""),
    (45, "story:durotar_razormane", "\"The Razormane in the red rocks have stopped raiding. They're eating, for once. "
                                    "Somebody fed them.\""),
    (45, "story:letters_carried", "\"The orphans' letters to the Great-father went north. The matron gave them to a "
                                  "quillboar, of all things.\""),
    (43, "story:kolkar_sworn", "\"The Koldkar at the hot spring have stopped raiding the road. Somebody gave Khan Ruuk his "
                               "pride back.\""),
    (43, "story:greench_slain", "\"The thing in the hills that stole the caravans' presents is dead. Good riddance.\""),
    (43, "story:greench_friend", "\"They say the big green thing in the hills gave a caravan its presents BACK. "
                                 "Wrapped.\""),
    (45, "story:blade_scattered", "\"The Burning Blade's gone from Dustwind Cave. Somebody went in and threw them "
                                  "out.\""),
    (46, "story:presents_recovered", "\"Kizzle's shut her stall in the Drag. Something about a quillboar and a "
                                     "ledger.\""),
    (46, "story:tree_quiet", "\"The Warchief's tree is gone from the courtyard, and the treewarden swears he never "
                             "closed his eyes.\""),
    (46, "story:valley_feast", "\"The Valley of Strength ate the Warchief's feast last night. All of it.\""),
    (46, "story:greatfather_with_us", "\"The old man in the cage in the Valley of Spirits is gone, and the frost with "
                                      "him.\""),
    (0, "story:thrall_redeemed", "\"The Warchief came to the Razor Hill orphanage this morning, with a hammer full of "
                                 "presents. Winter Veil's back on!\""),
    (0, "story:thrall_grudging", "\"The Warchief has lifted the decree. He didn't say why. He hasn't said anything "
                                 "much.\""),
    (0, "story:thrall_beaten", "\"Somebody beat the Warchief in his own hold - quillboar, they say. The decree's "
                               "gone. Nobody knows quite what to make of it.\""),
]

# milestones: when a thread turns, the realm hears it (tools/story.py MILESTONES)
_G = 10000
MILESTONES = [
    ("mangletooth_home", "story:mangletooth_freed", "The Carver Is Free",
     "Mangletooth of the Razorfen is out of Camp Taurajo's stockade.", 9100091, "From the Stockade",
     "Little one. I'm out, and my hands still work, and I am carving you something for this, when there is time. Until "
     "then: a cookie. Don't laugh. It's what I have. - Mangletooth", 2 * _G, 17197),
    ("three_tribes", "story:razormane_allied,story:bristleback_allied,story:durotar_razormane",
     "Three Tribes at One Fire", "Razormane, Bristleback and Razorfen sit together for Thornfeast.", 9100051,
     "Spears for Thornfeast",
     "Kragtusk says we all owe you a tusk. Hoggra says the earth owes you something too. I say: here's some meat and "
     "some coin, and don't let it go to your head. - Kreenig", 3 * _G, 21235),
    ("crossroads_cheer", "story:crossroads_rallied,story:decorations_saved", "The Crossroads Sing",
     "The Crossroads have kept their lanterns, decree or no decree.", 9100039, "Lanterns Lit",
     "Lanterns on every post and the whole town singing - first Winter Veil since she's been gone that I've felt like "
     "singing. Drink this. On me. - Mankrik", 3 * _G, 17198),
    ("thornfeast_restored", "story:tree_returned", "Thornfeast Comes Home",
     "The Razorfen's tree is home in the Downs, and Thornfeast is kept.", 9100092, "A Tree in the Downs",
     "It's a fine tree. Thorny. Excellent. I've hung a bell on it - you'll know the one. Merry Winter Veil, and a "
     "merry Thornfeast. - Great-father Winter", 5 * _G, 21254),
    ("warchief_redeemed", "story:thrall_redeemed", "Winter Veil Is Back",
     "The Warchief has lifted his decree: Winter Veil is kept across the Horde.", 9100094, "From Grommash Hold",
     "I've a wolf on my table now, carved in white pine, and every time I look at it I remember who brought it. The "
     "Horde owes the Razorfen a Winter Veil. So do I. Lok'tar - and merry Winter Veil. - Thrall", 8 * _G, 21254),
]
