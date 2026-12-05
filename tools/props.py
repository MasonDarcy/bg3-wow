"""Props: models placed in the world as GameObjects - a treat's tell and the dressing round it (tools/treats_<zone>.py
"props"), drawn from the stock client's 24,000 models (most never had a GameObject display) and, later, our own.

Each prop is a GameObjectDisplayInfo row of its own, written into the patch and the server's DBCs by make_patch.py
(`build_props`); its bounding box (what the client picks and the server reads) comes from the model's header. The
display ids are fixed here - append only, never renumber: a live world's spawns name them.

    python tools/props.py            check every model is in the client's data, print each one's size (m)
"""
import math
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

X2 = "World\\Expansion02\\Doodads\\"
DWARF = "World\\GENERIC\\DWARF\\PASSIVE DOODADS\\"
QB = "World\\GENERIC\\QuilBoar\\Passive Doodads\\"
ORC = "World\\GENERIC\\ORC\\PASSIVE DOODADS\\"
TAU = "World\\GENERIC\\TAUREN\\PASSIVE DOODADS\\"
GOB = "World\\GENERIC\\GOBLIN\\PASSIVEDOODADS\\"
BAR = "World\\KALIMDOR\\Barrens\\PassiveDoodads\\"
DUR = "World\\KALIMDOR\\Durotar\\PassiveDoodads\\"
XMAS = "World\\GENERIC\\PASSIVEDOODADS\\CHRISTMAS\\"

# key -> (display id, model path in the client's data). Paths are as in the MPQs' listfiles; the DBC holds them
# with .mdx (what the stock rows do), the client loads the .m2.
PROPS = {
    # --- containers and finds
    "vrykul_chest":        (12000, X2 + "Generic\\SeaVrykul\\Shore\\VRS_Chest_01.M2"),
    "argent_chest":        (12001, X2 + "Generic\\ArgentCrusade\\ArgentCrusade_Chest_01.M2"),
    "iron_crate":          (12002, X2 + "Generic\\IronDwarf\\ID_Crate.M2"),
    "iron_crate2":         (12003, X2 + "Generic\\IronDwarf\\ID_Crate2.M2"),
    "iron_crate3":         (12004, X2 + "Generic\\IronDwarf\\ID_Crate3.M2"),
    "snow_crate":          (12005, X2 + "Generic\\VRYKUL\\Crates\\VR_Crate_Snow_01.M2"),
    "snow_crate2":         (12006, X2 + "Generic\\VRYKUL\\Crates\\VR_Crate_Snow_02.M2"),
    "snow_crate_wrecked":  (12007, X2 + "Generic\\VRYKUL\\Crates\\VR_wrecked_Crate_Snow_01.M2"),
    "snow_crate_wrecked2": (12008, X2 + "Generic\\VRYKUL\\Crates\\VR_wrecked_Crate_Snow_02.M2"),
    "sack":                (12009, X2 + "Generic\\VRYKUL\\Quest\\VR_Sack_01_Q.M2"),
    "sack2":               (12010, X2 + "Generic\\VRYKUL\\Quest\\VR_Sack_02_Q.M2"),
    "dwarf_barrel":        (12011, DWARF + "BARRELS\\DwarvenBarrel01.M2"),
    "iron_barrel":         (12012, X2 + "Generic\\IronDwarf\\Id_Barrel.M2"),
    # --- the snow and the stone
    "snowpile":            (12013, X2 + "BoreanTundra\\SnowPiles\\Borean_Snowpile_01.M2"),
    "snowpile2":           (12014, X2 + "BoreanTundra\\SnowPiles\\Borean_Snowpile_02.M2"),
    "snowpile3":           (12015, X2 + "BoreanTundra\\SnowPiles\\Borean_Snowpile_03.M2"),
    "snow_rock":           (12016, X2 + "BoreanTundra\\Rocks\\Borean_RockLarge_01_Snowy.M2"),
    "snow_rock2":          (12017, X2 + "BoreanTundra\\Rocks\\Borean_RockLarge_03_Snowy.M2"),
    "ice_shard":           (12018, X2 + "DragonBlight\\DragonBlight_IceShard_01.m2"),
    "ice_shard2":          (12019, X2 + "DragonBlight\\DragonBlight_IceShard_03.m2"),
    "ice_rock":            (12020, X2 + "DragonBlight\\DragonBlight_IceRock_01.m2"),
    "log_pile_snow":       (12021, X2 + "Generic\\TUSKAR\\Logs\\TS_Log_Pile_Snowed_01.m2"),
    "runestone":           (12022, "World\\GENERIC\\PASSIVEDOODADS\\PLAINRUNE\\RuneStone.M2"),
    "dwarf_ruin":          (12023, DWARF + "ExcavationDwarvenRuins\\ExcavationDwarvenRuins01.m2"),
    "dwarf_ruin2":         (12024, DWARF + "ExcavationDwarvenRuins\\ExcavationDwarvenRuins02.m2"),
    "fossil":              (12025, DWARF + "MUSEUM\\Fossil01.m2"),
    "crystals":            (12026, "World\\Dungeon\\Cave\\PassiveDoodads\\Crystals\\CaveMineCrystalFormation01.m2"),
    "crystals2":           (12027, "World\\Dungeon\\Cave\\PassiveDoodads\\Crystals\\CaveMineCrystalFormation04.m2"),
    # --- the dead
    "dwarf_corpse":        (12028, DWARF + "DWARFCORPSE\\CorpseSkeletonDwarf.M2"),
    "skull_wolf":          (12029, X2 + "Generic\\Skulls\\Skull_Wolf.M2"),
    "skull_yeti":          (12030, X2 + "Generic\\Skulls\\Skull_Yeti.M2"),
    "skull_tusk":          (12031, X2 + "Generic\\Skulls\\Skull_ShovelTusk.M2"),
    "bones":               (12032, X2 + "Generic\\VRYKUL\\Quest\\VR_Bones_01_Q.M2"),
    # --- camps, tools and gear
    "tent":                (12033, DWARF + "EXCAVATIONTENTS\\ExcavationTent01.m2"),
    "tent_ruined":         (12034, DWARF + "EXCAVATIONTENTS\\ExcavationTentRuined01.m2"),
    "tent_ruined2":        (12035, DWARF + "EXCAVATIONTENTS\\ExcavationTentRuined02.m2"),
    "banner_stand":        (12036, DWARF + "ExcavationBannerStands\\ExcavationBannerStand.m2"),
    "campfire":            (12037, X2 + "Generic\\Northrend Fires\\NorthrendElwynnCampfire.M2"),
    "lantern":             (12038, X2 + "Generic\\IronDwarf\\ID_Lantern.M2"),
    "anvil":               (12039, X2 + "Generic\\IronDwarf\\ID_Anvil.M2"),
    "forge":               (12040, X2 + "Generic\\IronDwarf\\ID_Forge.M2"),
    "bellows":             (12041, X2 + "Generic\\VRYKUL\\Bellows\\VR_Bellows_01.M2"),
    "shovel":              (12042, "World\\AZEROTH\\ELWYNN\\PASSIVEDOODADS\\Shovel\\Shovel.m2"),
    "pickaxe":             (12043, "World\\GENERIC\\Human\\Passive Doodads\\WEAPONS&ARMOR\\2SidedPickAxe.m2"),
    "snowshoe":            (12044, X2 + "GrizzlyHills\\Trappers\\Trapper_Snowshoe_01.M2"),
    "signpost":            (12045, X2 + "Generic\\IronDwarf\\ID_Signpost.M2"),
    "map_table":           (12046, X2 + "Generic\\VRYKUL\\TABLE\\VR_MapTable_01.M2"),
    "sword_in_ice":        (12047, X2 + "Generic\\ArgentCrusade\\ArgentCrusade_Sword_In_Ice.M2"),
    "fishing_pole":        (12048, X2 + "Generic\\TUSKAR\\Fishing\\TS_Fishingpole_01.M2"),
    "fish_basket":         (12049, X2 + "Generic\\TUSKAR\\Crate\\TS_FishingBasket_01.M2"),
    "bear_trap":           (12050, "World\\Goober\\G_BearTrap.M2"),
    "cage":                (12051, X2 + "Generic\\IronDwarf\\ID_Cage.M2"),
    "minecart":            (12052, "World\\AZEROTH\\ELWYNN\\PASSIVEDOODADS\\MineCart\\ElwynnMineCart.m2"),
    "tracks_snow":         (12053, X2 + "Generic\\catwolftracks\\catwolf_footprint_snow01.M2"),
    "trapper_lamp":        (12054, X2 + "GrizzlyHills\\Trappers\\TrapperLamppost_01_Unlit.M2"),
    # --- the trolls' (Zul'Drak's ice trolls, close kin to the Frostmane)
    "troll_skullpile":     (12055, X2 + "ZulDrak\\Decorations\\ZulDrak_SkullPile_01.M2"),
    "troll_skullpile2":    (12056, X2 + "ZulDrak\\Decorations\\ZulDrak_SkullPile_02.M2"),
    "troll_skullpole":     (12057, X2 + "ZulDrak\\Decorations\\ZulDrak_Skullpole_01_Low.M2"),
    "troll_brazier":       (12058, X2 + "ZulDrak\\TrollRuins\\IT_Brazier01.M2"),
    "troll_statue_cat":    (12059, X2 + "ZulDrak\\Statues\\ZulDrak_Statue_SnowLeopard_01.M2"),
    "troll_tablet":        (12060, "World\\GENERIC\\TROLL\\PASSIVE DOODADS\\TROLLTABLETS\\TrollTablet.M2"),
    "troll_drum":          (12061, "World\\AZEROTH\\STRANGLETHORN\\PASSIVEDOODADS\\TrollDrum\\TrollRuinsDrum01.m2"),
    "troll_mask":          (12062, "World\\GENERIC\\TROLL\\PASSIVE DOODADS\\Tikimasks\\Troll_tikimask01.m2"),
    "troll_hanging_skulls": (12063, X2 + "ZulDrak\\Decorations\\ZulDrak_HangingSkulls_01.M2"),
    # --- rocks, wood and bones for the ground round a find (the snowy granite of the Storm Peaks; the rest as
#     Coldridge's own terrain is dressed)
    "boulder":             (12064, X2 + "Stormpeaks\\Rocks\\StormPeaks_RockA.M2"),
    "boulder2":            (12065, X2 + "Stormpeaks\\Rocks\\StormPeaks_RockB.M2"),
    "fallen_branch":       (12066, "World\\Kalimdor\\Winterspring\\PassiveDoodads\\WinterspringFallenTrees\\"
                                   "WinterspringFallenBranch01.M2"),
    "stump":               (12067, "World\\Khazmodan\\Ironforge\\PassiveDoodads\\Trees\\IronStump03.M2"),
    "bone_pile":           (12068, "World\\Azeroth\\TheBlastedLands\\PassiveDoodads\\Bones\\BlastedLandsBonePile03.M2"),
    "rope_coil":           (12069, "World\\Generic\\Human\\Passive Doodads\\Ropes\\CaveKoboldRopeCoil.M2"),
    "powder_keg":          (12070, "World\\Generic\\Dwarf\\Passive Doodads\\PowderKegs\\PowderKeg01.M2"),
    "boulder3":            (12072, X2 + "Stormpeaks\\Rocks\\StormPeaks_RockC.M2"),
    "winter_bush":         (12071, "World\\Kalimdor\\Winterspring\\PassiveDoodads\\WinterspringBushes\\WinterspringBush01.M2"),
    # --- Kalimdor: the Barrens, Durotar and Razorfen (Razorman Christmas, tools/rm_treats.py)
    "qb_hut_small":        (12073, QB + "Huts\\Quillboar_small_hut01.m2"),
    "qb_leanto":           (12074, QB + "LeanTos\\RazorFen Leanto03.m2"),
    "qb_post":             (12075, QB + "Post\\QuillboarPost.m2"),
    "qb_painting":         (12076, QB + "QuilboarRockPaintings\\QuillboarPaintingRock01.m2"),
    "qb_canopy":           (12077, QB + "ThornCanopies\\ThornCanopy_02.m2"),
    "qb_trough":           (12078, QB + "Troughs\\RazorFenTrough01.m2"),
    "qb_pinata":           (12079, ORC + "Pinata\\QuillBoarPinata.m2"),
    "kodo_bone":           (12080, BAR + "Bones\\KotoBeastBone01.m2"),
    "kodo_bone2":          (12081, BAR + "Bones\\KotoBeastBone03.m2"),
    "kodo_bone3":          (12082, BAR + "Bones\\KotoBeastBone05.m2"),
    "kodo_egg":            (12083, BAR + "KodoEggs\\KodoEgg01.m2"),
    "termite_mound":       (12084, BAR + "Mounds\\BarrensTermiteMound01.m2"),
    "wagon_busted":        (12085, BAR + "Wagon\\BarrensBustedWagon.m2"),
    "wagon":               (12086, BAR + "Wagon\\BarrensWagon01.m2"),
    "barrens_lamp":        (12087, BAR + "LampPosts\\BarrensLampPost01.m2"),
    "mk_shrine":           (12088, BAR + "MkShrine\\MKShrine.m2"),
    "barrens_bush":        (12089, BAR + "Bushes\\BarrensBush01.m2"),
    "durotar_rock":        (12090, DUR + "Rocks\\DurotarRock01.m2"),
    "durotar_rock2":       (12091, DUR + "Rocks\\DurotarRock04.m2"),
    "flat_rock":           (12092, DUR + "Rocks\\FlatRock01.m2"),
    "cactus_apple":        (12093, DUR + "Bushes\\CactusApple01.m2"),
    "orc_crate":           (12094, ORC + "BARRELSANDCRATES\\OrcCrate01.m2"),
    "orc_crate2":          (12095, ORC + "BARRELSANDCRATES\\OrcCrate03.m2"),
    "orc_crate_broken":    (12096, ORC + "BARRELSANDCRATES\\OrcCrateBroken01.M2"),
    "orc_barrel":          (12097, ORC + "BARRELSANDCRATES\\Orcbarrel01.m2"),
    "horde_banner":        (12098, ORC + "HordeBanners\\HordeBanner01.m2"),
    "orc_brazier":         (12099, ORC + "BRAZIERS\\SmallBrazier01.m2"),
    "orc_firepit":         (12100, ORC + "FIREPITS\\SmallFirePit01.M2"),
    "orc_signpost":        (12101, ORC + "SignPosts\\OrcSignPost01.m2"),
    "orc_shield":          (12102, ORC + "Shields\\OrcShield01.m2"),
    "boar_skull":          (12103, ORC + "AnimalSkulls\\Boarskull.m2"),
    "strider_skull":       (12104, ORC + "AnimalSkulls\\TallStriderSkull.m2"),
    "orc_hanging_bones":   (12105, ORC + "HANGINGBONES\\OrcHangingBones01.m2"),
    "meat_rack":           (12106, ORC + "MeatRacks\\SmokedMeatRack01.m2"),
    "orc_jar":             (12107, ORC + "JARS\\JarOrc01.m2"),
    "orc_tent":            (12108, ORC + "Tents\\DurotarOrcTent01.m2"),
    "kodo_wagon":          (12109, ORC + "KODOWAGON\\Kodowagon.m2"),
    "wyvern_nest":         (12110, ORC + "WyvernNests\\WyvernNest01.m2"),
    "kodo_skulls":         (12111, TAU + "KodoSkulls\\KodoSkulls01.m2"),
    "kodo_horns":          (12112, TAU + "KodoHornContainers\\BasketKodoHorns.m2"),
    "kodo_hide":           (12113, TAU + "KodoHide\\TaurenKodoHide.m2"),
    "tauren_drum":         (12114, TAU + "DRUMS\\TaurenDrumSmall01.m2"),
    "dreamcatcher":        (12115, TAU + "DreamCatchers\\DreamCatcher01.m2"),
    "tauren_totem":        (12116, TAU + "Totems\\TaurenTotem01.m2"),
    "burned_totem":        (12117, TAU + "Totems\\Burned_Totem01.m2"),
    "grim_totem":          (12118, TAU + "Totems\\GrimTotem01.m2"),
    "tauren_sack":         (12119, TAU + "Sacks\\TaurenSack01.m2"),
    "tauren_basket":       (12120, TAU + "Baskets\\LargeBasket01.m2"),
    "sand_painting":       (12121, TAU + "SandPaintings\\TaurenSandPainting01.m2"),
    "animal_cage":         (12122, TAU + "ANIMALCAGES\\AnimalCage01.m2"),
    "travois":             (12123, TAU + "TAURENTRAVOIS\\Travois.m2"),
    "tauren_lamp_broken":  (12124, TAU + "LampPosts\\TaurenLampPostBroken.m2"),
    "peace_pipe":          (12125, TAU + "PeacePipe\\PeacePipe05.m2"),
    "wind_chimes":         (12126, TAU + "Chimes\\TaurenChimesBells.m2"),
    "centaur_banner":      (12127, "World\\KALIMDOR\\DESOLACE\\PASSIVEDOODADS\\KODOGRAVEBONES\\BannerCentaur01.m2"),
    "centaur_spears":      (12128, "World\\KALIMDOR\\DESOLACE\\PASSIVEDOODADS\\SpearWalls\\CentaurSpears01.m2"),
    "centaur_tent_ruined": (12129, "World\\KALIMDOR\\MAURADON\\PASSIVEDOODADS\\RuinedTents\\RuinedCentaurTent01.m2"),
    "centaur_brazier":     (12130, "World\\KALIMDOR\\MAURADON\\PASSIVEDOODADS\\CentaurBraziers\\CentaurBrazierRed01.m2"),
    "centaur_pillar":      (12131, "World\\GENERIC\\Centaur\\Passive Doodads\\CentaurRuins\\Centaur_Brokepillar01.m2"),
    "goblin_tent":         (12132, GOB + "GOBLINTENTS\\GoblinTent01.m2"),
    "goblin_tnt_wagon":    (12133, GOB + "GoblinTNTWagon\\GoblinWagonTNT_01.m2"),
    "goblin_cart_crashed": (12134, GOB + "GOBLINROCKETCARTS\\CrashedGoblinRC.m2"),
    "harpy_nest":          (12135, "World\\KALIMDOR\\StoneTalon\\PASSIVEDOODADS\\HarpyNests\\StoneTalonHarpysNest01.m2"),
    "kultiras_banner":     (12136, "World\\GENERIC\\Human\\Passive Doodads\\Banners\\KulTirasBanner01.m2"),
    "treasure_chest":      (12137, "World\\SKILLACTIVATED\\CONTAINERS\\TreasureChest01.M2"),
    "gold_pile":           (12138, "World\\GENERIC\\PASSIVEDOODADS\\TreasurePiles\\GoldPilesmall01.m2"),
    # --- Winter Veil
    "xmas_gift":           (12139, XMAS + "XmasGift01.M2"),
    "xmas_gift2":          (12140, XMAS + "XmasGift03.M2"),
    "xmas_gift3":          (12141, XMAS + "XmasGift05.M2"),
    "xmas_stocking":       (12142, XMAS + "XmasStocking01.m2"),
    "nutcracker":          (12143, XMAS + "G_Nutcracker.m2"),
    "xmas_wreath":         (12144, XMAS + "G_XmasWreath.m2"),
    "xmas_tree":           (12145, XMAS + "XmasTree_MediumHorde01.m2"),
    "xmas_lights_broken":  (12146, XMAS + "Xmas_lights_broken.m2"),
    "mistletoe":           (12147, XMAS + "mistletoe.m2"),
    "snowball_mound":      (12148, "World\\GENERIC\\ACTIVEDOODADS\\Christmas\\SnowBallMound01.m2"),
}


# Our own models: assets/props/<name>.glb (made with Meshy) -> a static M2 by tools/make_m2.py, packed into patch-D by
# make_patch.py, which also measures them into props_bounds.json. key -> (display id, name, longest side in metres as
# built, yaw in degrees to face it down +x). Display ids 12500 up, append only like the stock ones.
CUSTOM = {
    "cargo_sledge":    (12500, "CargoSledge", 2.4, 0),
    "frostmane_idol":  (12501, "FrostmaneIdol", 2.6, 0),
    "surveyor_scope":  (12502, "SurveyorScope", 1.7, 0),
    "pelt_rack":       (12503, "PeltRack", 2.2, 0),
    "ward_stone":      (12504, "DwarfWardStone", 1.8, 0),
}
CUSTOM_DIR = "World\\BG3\\Props\\"
ASSETS = Path(__file__).resolve().parent.parent / "assets" / "props"


def custom_path(name):
    return f"{CUSTOM_DIR}{name}\\{name}.m2"


for _key, (_did, _name, _m, _yaw) in CUSTOM.items():
    assert _key not in PROPS and 12500 <= _did < 13000, f"custom prop {_key}"
    PROPS[_key] = (_did, custom_path(_name))

def dbc_path(path):
    """The DBC's spelling: the stock rows name .mdx; the client swaps in .m2."""
    return path[:path.rfind(".")] + ".mdx"


def bounds(data):
    """An M2's real extent (min xyz, max xyz) from its vertices - the header's box also covers particles and glows (a
    sword in ice claims 100 m)."""
    n, off = struct.unpack_from("<2I", data, 0x3C)
    lo, hi = [1e9] * 3, [-1e9] * 3
    for i in range(n):
        v = struct.unpack_from("<3f", data, off + 48 * i)
        lo = [min(a, b) for a, b in zip(lo, v)]
        hi = [max(a, b) for a, b in zip(hi, v)]
    return tuple(lo), tuple(hi)


CACHE = Path(__file__).resolve().parent / "props_bounds.json"


def measured():
    """{model path: [min xyz, max xyz]}: each model's extent, measured once (`python tools/props.py`; reading the MPQs
    is slow) and kept in tools/props_bounds.json."""
    import json
    return json.loads(CACHE.read_text()) if CACHE.exists() else {}


def size(key):
    """A prop's longest side in metres at scale 1."""
    lo, hi = measured()[PROPS[key][1]]
    return max(h - l for l, h in zip(lo, hi))


def place(x, y, o, dx, dy, po):
    """A dressing prop's world spot and facing from its place round a find facing `o`: dx metres out in front of the
    find (towards whoever walks up to it; negative is behind it), dy metres to the find's own left (the visitor's
    right), turned `po` from the find's own facing."""
    c, s = math.cos(o), math.sin(o)
    return x + dx * c - dy * s, y + dx * s + dy * c, (o + po) % (2 * math.pi)


def scale(key, metres):
    """The scale that makes a prop's longest side `metres` long."""
    return round(metres / size(key), 3)


if __name__ == "__main__":
    import json
    import mpq
    ids = [d for d, _ in PROPS.values()]
    assert len(ids) == len(set(ids)), "a display id used twice"
    cache = measured()
    want = [k for k, (_, path) in PROPS.items() if path not in cache and k not in CUSTOM]
    bad = 0
    if want:
        chain = mpq.Chain()
        for key in want:
            path = PROPS[key][1]
            data = chain.read(path)
            if not data:
                print(f"MISSING {key}: {path}", flush=True)
                bad += 1
                continue
            cache[path] = [list(v) for v in bounds(data)]
            CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True) + "\n", newline="\n")
            print(f"measured {key}", flush=True)
    for key, (did, path) in PROPS.items():
        if path in cache:
            lo, hi = cache[path]
            print(f"{did} {key:22s} {hi[0] - lo[0]:5.1f} x {hi[1] - lo[1]:5.1f} x {hi[2] - lo[2]:5.1f} m")
    print("ok" if not bad else f"{bad} missing")
