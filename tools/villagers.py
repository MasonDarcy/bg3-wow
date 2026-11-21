"""SPOILERS - every villager's own talk, collected (townsfolk.py builds them: _build_people).

PEOPLE: one-of-a-kind villagers, each a dict made with P() - name (exact, as spawned), like (the townsfolk role whose
gift, gift card and tavern games they share), one or two openings, one or two asides (question, answer), two checks
(text, skill, dc: different skills, at least one open to anyone - dialogue_defs.py), a win line that says what they
give (a healer's or a watchman's draught, an innkeeper's bread and coin, otherwise coin), a lose line, and what they
say once it's settled.
POOLS: a generic name spawned many times ("Gnomeregan Evacuee") -> several whole conversations, one per spawn.
"""
import villagers_coldridge
import villagers_kharanos
import villagers_dunmorogh
import villagers_ironforge
import villagers_lochmodan
import villagers_lochmodan_watch
import villagers_wetlands
import villagers_badlands
import villagers_arathi
import villagers_searinggorge
import villagers_stormwind
import villagers_elwynn
import villagers_elwynn_wilds
import villagers_capitals

PEOPLE = (villagers_coldridge.PEOPLE + villagers_kharanos.PEOPLE + villagers_dunmorogh.PEOPLE +
          villagers_ironforge.PEOPLE + villagers_lochmodan.PEOPLE + villagers_lochmodan_watch.PEOPLE +
          villagers_wetlands.PEOPLE + villagers_badlands.PEOPLE + villagers_arathi.PEOPLE +
          villagers_searinggorge.PEOPLE + villagers_stormwind.PEOPLE +
          villagers_elwynn.PEOPLE + villagers_elwynn_wilds.PEOPLE + villagers_capitals.PEOPLE)
POOLS = {**villagers_dunmorogh.POOLS, **villagers_ironforge.POOLS, **villagers_wetlands.POOLS, **villagers_arathi.POOLS,
         **villagers_stormwind.POOLS,
         **villagers_elwynn.POOLS, **villagers_elwynn_wilds.POOLS}
