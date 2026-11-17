"""Builds the addon's sound bank: addon/DnD/sounds/*.ogg + addon/DnD/DnDSounds.lua.

    python tools/make_sounds.py            build everything (needs ffmpeg on PATH)
    python tools/make_sounds.py --preview  also write data/sound_preview.html (open it in a browser to audition each cue)

Sources (all under sounds-src/):
  bg3    slices of the BG3 dice/check recording (sounds-src/bg3/"Dice Rolls...Baldur's Gate 3.mp3")
  wc3    files from sounds-src/wc3/ (tools/extract_wc3_sounds.py); a glob picks every variant ("...What?.wav")
  wc2    the Warcraft II .ogg files in sounds-src/wc2/
  oot    the Ocarina of Time pack, sounds-src/oot/
  wow    a file from the 3.3.5 client's own MPQs (trimmed / levelled like the rest)
  synth  generated here (heartbeat)
  sfx    the named SFX pack (sounds-src/sfx/): coins, chests, locks, rocks, zaps, poofs, power-ups, heartbeats.
         Effects only - its voices (cheers, grunts, roars, choirs) don't fit, so none of them are used
  sf2    an instrument from the Majora's Mask N64 soundfont (sounds-src/soundfont/, tools/sf2.py): one-shot effects at their
         own pitch (bell, glass, thunder, arrow hits...)
  bk     Banjo-Kazooie clips (sounds-src/bk/). Which clip goes where is picked by
         ear in data/bk_picker.html (python tools/make_bk_picker.py) and saved as data/bk_picks.json
         {cue: [file, ...], "_replace": [cue, ...]}: picked clips are added to a cue's variants (or replace them, for
         cues listed in _replace). <voice>_babble / babble are the gibberish syllables played while a line types.

Each cue becomes <cue>_<n>.ogg (n = 1.. variants); DnDSounds.lua lists how many each cue has and the addon picks one
at random. To re-map a cue, edit CUES and re-run, then copy the addon and restart the client (new files only load
on a full restart; changed files with the same names reload on /reload).
"""
import glob
import math
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "addon" / "DnD" / "sounds"
LUA = ROOT / "addon" / "DnD" / "DnDSounds.lua"
SRC = ROOT / "sounds-src"                          # every source pack, one folder each
BG3 = next((SRC / "bg3").glob("Dice Rolls*Baldur*Gate 3.mp3"), None)
WC3 = SRC / "wc3"                                  # Warcraft III (tools/extract_wc3_sounds.py)
WC2_DIR = SRC / "wc2"                              # Warcraft II .oggs (copied from SharedMedia_Celestian/sound-effects)
OOT = SRC / "oot"                                  # Ocarina of Time pack
BK = SRC / "bk"                                    # Banjo-Kazooie pack
BK_PICKS = ROOT / "data" / "bk_picks.json"
SFX = SRC / "sfx"                                  # named SFX pack
SF2 = next((SRC / "soundfont").glob("Majora*Soundfont.sf2"), None)

# Loudness targets (LUFS-ish, via ffmpeg loudnorm): stings sit up front, dice and UI ticks under them, barks between.
STING, BARK, DICE, TICK, IMPACT = -15, -17, -19, -22, -19


def bg3(a, b, fade_out=0.25):
    return ("bg3", a, b, fade_out)


def wc3(pattern, trim=None):
    return ("wc3", pattern, trim)


def wc2(name, trim=None):
    return ("wc2", name, trim)


def oot(path, trim=None):
    """a file from the OoT pack, "Folder/Name" without .wav"""
    return ("oot", path, trim)


def wow(path, trim=None):
    return ("wow", path, trim)


def pk(path, trim=None, fade=None):
    """Any clip by its path under sounds-src/ (the newer packs: ww, ssb, kirby, smw, yoshi, mm, tatl, dos2)."""
    return ("pack", path, trim, fade)


def sfx(name, trim=None):
    """a clip from the named SFX pack, file name without .wav"""
    return ("sfx", name, trim)


def sf2(instrument, trim=None):
    """an instrument of the soundfont, once through at its own pitch"""
    return ("sf2", instrument, trim)


def bk(name, trim=None):
    """a clip from the Banjo-Kazooie pack, file name with or without .wav"""
    return ("bk", name if name.endswith(".wav") else name + ".wav", trim)


# cue -> (loudness, [sources]).  bg3(...) times are seconds into the BG3 recording (see the spectrogram notes below).
#   0.6-11.5 / 12.5-22   long, heavy tumbling builds (G minor / A major colour)
#   24.4-41.4            seven short, quiet dice clatters with a soft landing thump
#   42.1-81.9            six "roll + land": clatter (0-0.6 s), a boom on landing, then a bright F#-major chime ring
#   83.7-91.2            a soft swelling diminished chord
CUES = {
    # the big d20 (skill checks): the roll is started so its landing boom hits as the die lands (DICE_LEAD in DnD.lua)
    # - the clatter and the boom only: the ring after the boom is in a minor key and sounded like a failure before
    # the result was shown
    "d20_roll": (DICE, [bg3(42.12, 43.6, 0.6), bg3(49.00, 50.5, 0.6), bg3(55.85, 57.35, 0.6), bg3(62.87, 64.37, 0.6),
                        bg3(69.28, 70.78, 0.6), bg3(76.56, 78.06, 0.6)]),
    # a different little lick each time (never the same twice running - Sfx skips a repeat)
    "check_success": (STING, [wc3(r"Sound\Interface\QuestCompleted.wav", (0, 3.2)),
                              oot("Fanfare/OOT_Fanfare_SmallItem"), oot("Weapons & Items/OOT_Get_SmallItem1"),
                              oot("Weapons & Items/OOT_GoldSkulltula_Token"),
                              wc3(r"Abilities\Spells\Other\Levelup\Levelupcaster.wav", (0, 2.2)),
                              wc3(r"Sound\Interface\Rescue.wav", (0, 2.6)),
                              oot("Weapons & Items/OOT_Get_SmallItem2"), pk("kirby/044-item.wav"),
                              pk("kirby/134-gettreasure.wav", (0, 2.4)), pk("smw/keyhole.wav")]),
    # (the BG3 swell at 83.7 s started too softly to hear under the dialogue; the WC3 sting lands at once)
    "check_failure": (STING, [wc3(r"Sound\Interface\QuestFailed.wav", (0, 3.2))]),
    # (the two long BG3 swells: by ear the one at 0.6 s is the triumphant one, the one at 12.5 s the doom)
    "check_crit_success": (STING, [bg3(0.64 + 4.0, 0.64 + 8.2, 1.5), wc3(r"Sound\Interface\SecretFound.wav")]),
    "check_crit_failure": (STING, [bg3(12.52 + 5.6, 12.52 + 9.4, 1.5)]),
    # little dice: the roll feed's d20s and the damage dice
    "dice_small": (DICE, [bg3(24.38, 26.08), bg3(26.56, 28.14), bg3(28.94, 30.32), bg3(31.21, 32.48),
                          bg3(33.32, 35.12), bg3(35.59, 37.21), bg3(37.68, 39.5)]),
    "dmg_dice": (TICK, [bg3(24.38, 25.4, 0.3), bg3(28.94, 29.8, 0.3), bg3(31.21, 32.0, 0.3), bg3(35.59, 36.5, 0.3)]),
    # attack results
    "crit_hit": (STING, [pk("ssb/Smash Hit.wav"), pk("ssb/Home Run Bat Hit.wav"), oot("Bosses/OOT_Ganon_Smash")]),
    "crit_miss": (STING, [wc3(r"Sound\Interface\Error.wav"), pk("ssb/Strong Whiff.wav")]),
    # an enemy misses you: a deflect, then a little fanfare
    "evade": (IMPACT, [oot("Enemies/OOT_Poe_Vanish"), wc3(r"Abilities\Spells\NightElf\FaerieDragonInvis\PhaseShift1.wav"),
                       pk("ssb/Whoosher.wav"), pk("ssb/Link - Whoosh.wav")]),
    "evade_sting": (BARK, [oot("Weapons & Items/OOT_Sword_Clang1"), oot("Weapons & Items/OOT_Sword_Clang2"),
                           oot("Bosses/OOT_Ganondorf_Deflect"), wc3(r"Sound\Units\Combat\MetalHeavySliceMetal1.wav")]),
    "save_ok": (TICK, [wc3(r"Abilities\Spells\Human\DispelMagic\DispelMagicTarget.wav", (0, 1.2))]),
    "save_fail": (TICK, [wc3(r"Abilities\Spells\Human\Slow\SlowTarget.wav", (0, 2.4)),
                         wc3(r"Abilities\Spells\Undead\Curse\CurseTarget1.wav")]),
    # damage landing, by damage type
    "hit_fire": (IMPACT, [wc2("Firehit.ogg"), wc3(r"Abilities\Weapons\FireBallMissile\FireBallMissileDeath.wav", (0, 1.5)),
                          oot("Weapons & Items/OOT_Arrow_Hit_Fire")]),
    "hit_cold": (IMPACT, [wc3(r"Abilities\Spells\Other\FrostBolt\FrostBoltHit1.wav", (0, 1.5)),
                          wc3(r"Abilities\Spells\Other\FrostArrows\FrostArrowHit1.wav", (0, 1.5)),
                          oot("Weapons & Items/OOT_Arrow_Hit_Ice")]),
    "hit_lightning": (IMPACT, [wc3(r"Abilities\Spells\Orc\LightningBolt\LightningBolt.wav", (0, 1.5)),
                               sfx("red lightning zap1"), sfx("red lightning zap 2"), sfx("red lightning zap 3")]),
    "hit_thunder": (IMPACT, [wc3(r"Abilities\Spells\Human\Thunderclap\ThunderclapCaster.wav", (0, 1.5)),
                             sf2("NAT THUNDER", (0, 2.0))]),
    "hit_acid": (IMPACT, [pk("ssb/Acid Burn.wav"), wc3(r"Abilities\Spells\Other\AcidBomb\AlchemistAcidBurnMissileDeath1.wav"),
                          sfx("firedeath hiss"), wc3(r"Abilities\Spells\NightElf\CorrosiveBreath\CorrosiveBreathMissileTarget1.wav")]),
    # (new) the warlock's damage types
    "hit_necrotic": (IMPACT, [wc3(r"Abilities\Spells\Undead\DeathCoil\DeathCoilSpecialArt1.wav"),
                              wc3(r"Abilities\Spells\Undead\DeathandDecay\DeathAndDecayTarget1.wav"),
                              wc3(r"Abilities\Weapons\BansheeMissile\BansheeMissileHit1.wav"),
                              wc3(r"Abilities\Spells\Other\Drain\LifeDrain.wav", (0, 1.3))]),
    "hit_psychic": (IMPACT, [sfx("ghost shoot 1"), sfx("ghost shoot 2")]),
    "hit_poison": (IMPACT, [wc3(r"Abilities\Weapons\PoisonArrow\PoisonArrowHit1.wav")]),
    "hit_force": (IMPACT, [wc3(r"Sound\Units\Combat\EtherealHeavyHit?.wav"), oot("Weapons & Items/OOT_Arrow_Hit_Light")]),
    "hit_slashing": (IMPACT, [wc3(r"Sound\Units\Combat\MetalHeavySliceFlesh?.wav"),
                              oot("Weapons & Items/OOT_Sword_Cut1"), oot("Weapons & Items/OOT_Sword_Cut2"),
                              sf2("AMB SWORD HIT 1")]),
    "hit_piercing": (IMPACT, [wc3(r"Sound\Units\Combat\MetalMediumChopFlesh?.wav"), wc2("Bowhit.ogg"),
                              oot("Weapons & Items/OOT_Arrow_HitEnemy"), sf2("AMB ARROW HIT")]),
    "hit_bludgeoning": (IMPACT, [wc3(r"Sound\Units\Combat\MetalHeavyBashFlesh?.wav"),
                                wc3(r"Sound\Units\Combat\WoodHeavyBashFlesh?.wav"),
                                oot("Weapons & Items/OOT_MegatonHammer_Hit")]),
    # combat flow
    "combat_start": (STING, [wow(r"Sound\Doodad\DwarfHorn.wav", (0, 4.5))]),
    "combat_drums": (BARK, [wow(r"Sound\Doodad\TrollDrumLoop1.wav", (0, 3.5)),
                            wc3(r"Units\Orc\KotoBeast\KodoDrum?.wav")]),
    "your_turn": (TICK, [wc3(r"Sound\Interface\Hint.wav", (0, 1.6))]),
    "enemy_turn": (TICK, [wc3(r"Units\Orc\KotoBeast\KodoDrum1.wav")]),
    "threatened": (BARK, [oot("Navi/OOT_Navi_WatchOut1"), oot("Navi/OOT_Navi_WatchOut3"),     # "Watch out!" / "Hey!"
                          pk("tatl/MM_Tatl_Hey.wav"), pk("tatl/MM_Tatl_HeyFly.wav"), pk("tatl/MM_Tatl_Alarm.wav"),
                          pk("tatl/MM_TatlTael_Alarm.wav")]),
    "enemy_down": (TICK, [oot(f"Enemies/OOT_Enemy_Poof{i}") for i in range(1, 4)] +
                   [sfx("death burst small"), sfx("death burst small 2"), sfx("death burst small 3")]),
    "loot": (TICK, [oot("Weapons & Items/OOT_Get_Rupee"), sfx("penny pickup 1"), sfx("nickel pickup"),
                    sfx("dime pick up")]),                                                   # after a kill
    "knocked_prone": (IMPACT, [oot("MiscLink/OOT_Link_FallDown_Dirt"), oot("Other Sounds/OOT_Darunia_Fall")]),
    "level_up": (STING, [sfx("power up1"), sfx("power up 3"), sfx("power up 4"), sfx("power up 7")]),
    # class actions that had no sound of their own (generic self-cast clones), by feel - DnD.lua's SPELL_SOUNDS
    "spell_power": (IMPACT, [wc3(r"Abilities\Spells\Orc\Bloodlust\BloodlustTarget.wav", (0, 1.6))]),   # Rage, Action Surge
    "spell_guard": (IMPACT, [wc3(r"Abilities\Spells\Human\InnerFire\InnerFireBirth.wav", (0, 1.6))]),  # Patient Defense
    "spell_heal": (IMPACT, [sfx("heartin"), sfx("band aid pick up")]),                     # Second Wind, Wholeness
    "spell_charge": (IMPACT, [sfx("battery charge")]),                                    # metamagic, Font of Magic
    "spell_poof": (IMPACT, [sfx("mushroom poof"), sfx("mushroom poof 2")]),               # Cloak of Shadows, Shadow Step
    "spell_wind": (IMPACT, [sfx("bird flap"), sfx("bird flap 2"), sfx("bird flap 3")]),   # Step of the Wind, Cunning Dash
    "spell_dark": (IMPACT, [sfx("hell portal"), sfx("hell portal 2"), sfx("summonsound")]),  # Tides, Dark One's Luck
    "spell_luck": (IMPACT, [sfx("shell game 0"), sfx("shell game 1")]),                   # Bend Luck
    # the common actions (DnD.lua's SPELL_SOUNDS, on the cast)
    "act_dash": (IMPACT, [pk("kirby/008-dash.wav"), pk("ssb/Pikachu - Speed Jump Begin.wav"), pk("ssb/Small Whoosh.wav")]),
    "act_disengage": (IMPACT, [oot("MiscLink/OOT_Link_Roll"), pk("ssb/Mario - Whoosher.wav")]),   # a step back
    "act_jump": (IMPACT, [pk("smw/jump.wav"), pk("yoshi/Jump.wav"), pk("ssb/Jump.wav"), pk("kirby/045-jump.wav")]),
    "act_shove": (IMPACT, [pk("ssb/Strong Whoof.wav"), pk("ssb/Moderate Whoof.wav"), pk("ssb/Grabbing.wav")]),
    "act_help": (IMPACT, [oot("Weapons & Items/OOT_Get_Heart"), pk("kirby/184-sleepwakeup.wav")]),  # an ally back up
    "act_hide": (TICK, [wc3(r"Abilities\Spells\NightElf\ShadowMeld\ShadowMeld1.wav"), pk("kirby/211-chameleocamo.wav")]),
    "act_throw": (IMPACT, [pk("ssb/Item Throw.wav"), pk("ssb/Throw.wav"), oot("MiscLink/OOT_Link_Item_Throw")]),
    "act_rest": (TICK, [pk("kirby/118-kirbysigh.wav")]),                                  # Short Rest: a long sigh
    "act_end_turn": (TICK, [pk("yoshi/Message Closed.wav")]),
    "victory": (STING, [pk("kirby/217-milkywayclear.wav"), pk("yoshi/World Complete.wav")]),         # short
    "resolved": (STING, [oot("Fanfare/OOT_Fanfare_Item")]),                                 # item-get fanfare
    "defeat": (STING, [wc3(r"Sound\Music\mp3Music\HumanDefeat.mp3", (0, 9))]),
    "cleared": (STING, [oot("Fanfare/OOT_Fanfare_HeartContainer")]),                       # a whole zone done
    "heartbeat": (DICE, [sfx("heartbeat faster")]),                                       # badly hurt: lub-dub
    "clue": (STING, [oot("Other Sounds/OOT_Secret")]),                                     # da-na-na-naaa
    # conversation
    "talk_open": (TICK, [oot("Menus/OOT_Dialogue_Next")]),
    "talk_pick": (TICK, [oot("Menus/OOT_Dialogue_Done")]),
    "patience_drop": (TICK, [oot("Menus/OOT_Dialogue_No")]),
    # voices: <voice>_what (speaks a line), _pissed (patience drops), _attack (talk turns into a fight / combat starts),
    # _yes (talk resolved peacefully)
    "dwarf_what": (BARK, [wc3(r"Units\Human\HeroMountainKing\HeroMountainKingWhat?.wav"),
                          wc3(r"Units\Human\Rifleman\RiflemanWhat?.wav"), wc2("Dwhat2.ogg")]),
    "dwarf_pissed": (BARK, [wc3(r"Units\Human\HeroMountainKing\HeroMountainKingPissed?.wav"),
                            wc3(r"Units\Human\Rifleman\RiflemanPissed?.wav")]),
    "dwarf_attack": (BARK, [wc3(r"Units\Human\HeroMountainKing\HeroMountainKingYesAttack?.wav"),
                            wc3(r"Units\Human\Rifleman\RiflemanYesAttack?.wav"),
                            wc3(r"Units\Human\HeroMountainKing\HeroMountainKingWarcry1.wav")]),
    "dwarf_yes": (BARK, [wc3(r"Units\Human\HeroMountainKing\HeroMountainKingYes?.wav"),
                         wc3(r"Units\Human\Rifleman\RiflemanYes?.wav")]),
    "gnome_what": (BARK, [wc3(r"Units\Creeps\HeroTinker\HeroTinkerWhat?.wav"),
                          wc3(r"Units\Creeps\GoblinSapper\GoblinSapperWhat?.wav"),
                          wc2("what.ogg"), wc2("far-am-u.ogg"), wc2("bombs-great.ogg")]),
    "gnome_pissed": (BARK, [wc3(r"Units\Creeps\HeroTinker\HeroTinkerPissed?.wav"),
                            wc3(r"Units\Creeps\GoblinSapper\GoblinSapperPissed?.wav"),
                            wc2("dont-pushit.ogg"), wc2("tilt-one-back.ogg")]),
    "gnome_attack": (BARK, [wc3(r"Units\Creeps\HeroTinker\HeroTinkerYesAttack?.wav"),
                            wc3(r"Units\Creeps\GoblinSapper\GoblinSapperYesAttack?.wav"), wc2("love-blowing.ogg")]),
    "gnome_yes": (BARK, [wc3(r"Units\Creeps\HeroTinker\HeroTinkerYes?.wav"), wc2("im-alive.ogg"), wc2("got-flying.ogg")]),
    "troll_what": (BARK, [wc3(r"Units\Creeps\IceTroll\IceTrollWhat?.wav"), wc3(r"Units\Orc\HeadHunter\HeadHunterWhat?.wav")]),
    "troll_pissed": (BARK, [wc3(r"Units\Creeps\IceTroll\IceTrollPissed?.wav"),
                            wc3(r"Units\Orc\HeadHunter\HeadHunterPissed?.wav")]),
    "troll_attack": (BARK, [wc3(r"Units\Creeps\IceTroll\IceTrollYesAttack?.wav"),
                            wc3(r"Units\Orc\HeadHunter\HeadHunterYesAttack?.wav"),
                            wc3(r"Units\Creeps\IceTroll\IceTrollWarcry1.wav")]),
    "troll_yes": (BARK, [wc3(r"Units\Creeps\IceTroll\IceTrollYes?.wav")]),
    "trollcaster_what": (BARK, [wc3(r"Units\Orc\WitchDoctor\WitchDoctorWhat?.wav")]),
    "trollcaster_pissed": (BARK, [wc3(r"Units\Orc\WitchDoctor\WitchDoctorPissed?.wav")]),
    "trollcaster_attack": (BARK, [wc3(r"Units\Orc\WitchDoctor\WitchDoctorYesAttack?.wav")]),
    "trollcaster_yes": (BARK, [wc3(r"Units\Orc\WitchDoctor\WitchDoctorYes?.wav")]),
    "trollboss_what": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterWhat?.wav")]),
    "trollboss_pissed": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterPissed?.wav")]),
    "trollboss_attack": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterYesAttack?.wav"),
                                wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterWarcry1.wav")]),
    "trollboss_yes": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterYes?.wav")]),
    "trogg_what": (BARK, [wc3(r"Units\Creeps\Gnoll\GnollWhat?.wav"), wc3(r"Units\Creeps\Kobold\KoboldWhat?.wav")]),
    "trogg_pissed": (BARK, [wc3(r"Units\Creeps\Gnoll\GnollPissed?.wav"), wc3(r"Units\Creeps\Kobold\KoboldPissed?.wav")]),
    "trogg_attack": (BARK, [wc3(r"Units\Creeps\Gnoll\GnollYesAttack?.wav"), wc3(r"Units\Creeps\Kobold\KoboldYesAttack?.wav")]),
    "trogg_yes": (BARK, [wc3(r"Units\Creeps\Gnoll\GnollYes?.wav")]),
    "wolf_attack": (BARK, [wow(r"Sound\Creature\Wolf\mWolfAggro3.wav")]),
    # voices for the creatures that had none (Warcraft III's creeps): bears, wendigos, ogres, the lurker spiders
    "bear_attack": (BARK, [wc3(r"Units\Creeps\GrizzlyBear\GrizzlyBearReady1.wav"), wc3(r"Units\Creeps\GrizzlyBear\GrizzlyBearYes?.wav")]),
    "bear_what": (BARK, [wc3(r"Units\Creeps\GrizzlyBear\GrizzlyBearWhat?.wav")]),
    "wendigo_attack": (BARK, [wc3(r"Units\Creeps\Wendigo\WendigoYesAttack?.wav")]),
    "wendigo_pissed": (BARK, [wc3(r"Units\Creeps\Wendigo\WendigoPissed?.wav")]),
    "wendigo_what": (BARK, [wc3(r"Units\Creeps\Wendigo\WendigoWhat?.wav")]),
    "wendigo_yes": (BARK, [wc3(r"Units\Creeps\Wendigo\WendigoYes?.wav")]),
    "ogre_attack": (BARK, [wc3(r"Units\Creeps\Ogre\OgreYesAttack?.wav"), wc3(r"Units\Creeps\Ogre\OgreWarcry1.wav")]),
    "ogre_pissed": (BARK, [wc3(r"Units\Creeps\Ogre\OgrePissed?.wav")]),
    "ogre_what": (BARK, [wc3(r"Units\Creeps\Ogre\OgreWhat?.wav")]),
    "ogre_yes": (BARK, [wc3(r"Units\Creeps\Ogre\OgreYes?.wav")]),
    # the Wetlands: murlocs, Dragonmaw orcs, the drowned crew, red whelps
    "murloc_attack": (BARK, [wc3(r"Units\Creeps\Murloc\MurlocYesAttack?.wav")]),
    "murloc_pissed": (BARK, [wc3(r"Units\Creeps\Murloc\MurlocPissed?.wav")]),
    "murloc_what": (BARK, [wc3(r"Units\Creeps\Murloc\MurlocWhat?.wav")]),
    "murloc_yes": (BARK, [wc3(r"Units\Creeps\Murloc\MurlocYes?.wav")]),
    "orc_attack": (BARK, [wc3(r"Units\Orc\Grunt\GruntYesAttack?.wav"), wc3(r"Units\Orc\Grunt\GruntWarcry1.wav")]),
    "orc_pissed": (BARK, [wc3(r"Units\Orc\Grunt\GruntPissed?.wav")]),
    "orc_what": (BARK, [wc3(r"Units\Orc\Grunt\GruntWhat?.wav")]),
    "orc_yes": (BARK, [wc3(r"Units\Orc\Grunt\GruntYes?.wav")]),
    "drowned_attack": (BARK, [wc3(r"Units\Undead\Skeleton\SkeletonYesAttack?.wav")]),
    "drowned_what": (BARK, [wc3(r"Units\Undead\Skeleton\SkeletonWhat?.wav")]),
    "drowned_yes": (BARK, [wc3(r"Units\Undead\Skeleton\SkeletonYes?.wav")]),
    "whelp_attack": (BARK, [wc3(r"Units\Creeps\AzureDragon\DragonYesAttack?.wav")]),
    "whelp_what": (BARK, [wc3(r"Units\Creeps\AzureDragon\DragonWhat?.wav")]),
    "spider_attack": (BARK, [wc3(r"Units\Creeps\Spider\SpiderYesAttack?.wav")]),
    "spider_what": (BARK, [wc3(r"Units\Creeps\Spider\SpiderWhat?.wav")]),
    "spider_yes": (BARK, [wc3(r"Units\Creeps\Spider\SpiderYes?.wav")]),
    "boar_attack": (BARK, [wow(r"Sound\Creature\Boar\mWildBoarAggro1.wav"),
                           wc3(r"Units\Creeps\QuillBeast\QuillBoarWhat?.wav")]),
    # the Arathi Highlands: the Syndicate, Drywhisker kobolds, the Shadowmages' bound elementals
    "bandit_attack": (BARK, [wc3(r"Units\Creeps\Bandit\BanditYesAttack?.wav"), wc3(r"Units\Creeps\Bandit\BanditWarcry1.wav")]),
    "bandit_pissed": (BARK, [wc3(r"Units\Creeps\Bandit\BanditPissed?.wav")]),
    "bandit_what": (BARK, [wc3(r"Units\Creeps\Bandit\BanditWhat?.wav")]),
    "bandit_yes": (BARK, [wc3(r"Units\Creeps\Bandit\BanditYes?.wav")]),
    "kobold_attack": (BARK, [wc3(r"Units\Creeps\Kobold\KoboldYesAttack?.wav"), wc3(r"Units\Creeps\Kobold\KoboldReady1.wav")]),
    "kobold_pissed": (BARK, [wc3(r"Units\Creeps\Kobold\KoboldPissed?.wav")]),
    "kobold_what": (BARK, [wc3(r"Units\Creeps\Kobold\KoboldWhat?.wav")]),
    "kobold_yes": (BARK, [wc3(r"Units\Creeps\Kobold\KoboldYes?.wav")]),
    "elemental_attack": (BARK, [wc3(r"Units\Creeps\RockGolem\RockGolemYesAttack?.wav")]),
    "elemental_pissed": (BARK, [wc3(r"Units\Human\WaterElemental\WaterElementalPissed?.wav")]),
    "elemental_what": (BARK, [wc3(r"Units\Human\WaterElemental\WaterElementalWhat?.wav")]),
    "elemental_yes": (BARK, [wc3(r"Units\Human\WaterElemental\WaterElementalYes?.wav")]),
    # the Undercity: the queen, her dreadlord, dark rangers, banshees, ghouls, abominations, the Apothecaries
    "queen_attack": (BARK, [wc3(r"Units\Undead\EvilSylvanas\EvilSylvanasYesAttack?.wav")]),
    "queen_pissed": (BARK, [wc3(r"Units\Undead\EvilSylvanas\EvilSylvanasPissed?.wav")]),
    "queen_what": (BARK, [wc3(r"Units\Undead\EvilSylvanas\EvilSylvanasWhat?.wav")]),
    "queen_yes": (BARK, [wc3(r"Units\Undead\EvilSylvanas\EvilSylvanasYes?.wav")]),
    "dreadlord_attack": (BARK, [wc3(r"Units\Undead\Varimathras\VarimathrasYesAttack?.wav")]),
    "dreadlord_pissed": (BARK, [wc3(r"Units\Undead\Varimathras\VarimathrasPissed?.wav")]),
    "dreadlord_what": (BARK, [wc3(r"Units\Undead\Varimathras\VarimathrasWhat?.wav")]),
    "dreadlord_yes": (BARK, [wc3(r"Units\Undead\Varimathras\VarimathrasYes?.wav")]),
    "darkranger_attack": (BARK, [wc3(r"Units\Creeps\BansheeRanger\DarkRangerYesAttack?.wav")]),
    "darkranger_pissed": (BARK, [wc3(r"Units\Creeps\BansheeRanger\DarkRangerPissed?.wav")]),
    "darkranger_what": (BARK, [wc3(r"Units\Creeps\BansheeRanger\DarkRangerWhat?.wav")]),
    "darkranger_yes": (BARK, [wc3(r"Units\Creeps\BansheeRanger\DarkRangerYes?.wav")]),
    "banshee_attack": (BARK, [wc3(r"Units\Undead\Banshee\BansheeYesAttack?.wav")]),
    "banshee_pissed": (BARK, [wc3(r"Units\Undead\Banshee\BansheePissed?.wav")]),
    "banshee_what": (BARK, [wc3(r"Units\Undead\Banshee\BansheeWhat?.wav")]),
    "banshee_yes": (BARK, [wc3(r"Units\Undead\Banshee\BansheeYes?.wav")]),
    "ghoul_attack": (BARK, [wc3(r"Units\Undead\Ghoul\GhoulYesAttack?.wav")]),
    "ghoul_pissed": (BARK, [wc3(r"Units\Undead\Ghoul\GhoulPissed?.wav")]),
    "ghoul_what": (BARK, [wc3(r"Units\Undead\Ghoul\GhoulWhat?.wav")]),
    "ghoul_yes": (BARK, [wc3(r"Units\Undead\Ghoul\GhoulYes?.wav")]),
    "abomination_attack": (BARK, [wc3(r"Units\Undead\Abomination\AbominationYesAttack?.wav")]),
    "abomination_pissed": (BARK, [wc3(r"Units\Undead\Abomination\AbominationPissed?.wav")]),
    "abomination_what": (BARK, [wc3(r"Units\Undead\Abomination\AbominationWhat?.wav")]),
    "abomination_yes": (BARK, [wc3(r"Units\Undead\Abomination\AbominationYes?.wav")]),
    "necro_attack": (BARK, [wc3(r"Units\Undead\Necromancer\NecromancerYesAttack?.wav")]),
    "necro_pissed": (BARK, [wc3(r"Units\Undead\Necromancer\NecromancerPissed?.wav")]),
    "necro_what": (BARK, [wc3(r"Units\Undead\Necromancer\NecromancerWhat?.wav")]),
    "necro_yes": (BARK, [wc3(r"Units\Undead\Necromancer\NecromancerYes?.wav")]),
    "gargoyle_attack": (BARK, [wc3(r"Units\Undead\Gargoyle\GargoyleYesAttack?.wav")]),
    "gargoyle_what": (BARK, [wc3(r"Units\Undead\Gargoyle\GargoyleWhat?.wav")]),
    "gargoyle_yes": (BARK, [wc3(r"Units\Undead\Gargoyle\GargoyleYes?.wav")]),
    # Thunder Bluff and Orgrimmar: tauren, the chieftain, the Warchief, trolls, shamans, demons, wind riders
    "chieftain_attack": (BARK, [wc3(r"Units\Orc\Cairne\CairneYesAttack?.wav")]),
    "chieftain_pissed": (BARK, [wc3(r"Units\Orc\Cairne\CairnePissed?.wav")]),
    "chieftain_what": (BARK, [wc3(r"Units\Orc\Cairne\CairneWhat?.wav")]),
    "chieftain_yes": (BARK, [wc3(r"Units\Orc\Cairne\CairneYes?.wav")]),
    "tauren_attack": (BARK, [wc3(r"Units\Orc\Tauren\TaurenYesAttack?.wav")]),
    "tauren_pissed": (BARK, [wc3(r"Units\Orc\Tauren\TaurenPissed?.wav")]),
    "tauren_what": (BARK, [wc3(r"Units\Orc\Tauren\TaurenWhat?.wav")]),
    "tauren_yes": (BARK, [wc3(r"Units\Orc\Tauren\TaurenYes?.wav")]),
    "warchief_attack": (BARK, [wc3(r"Units\Orc\Thrall\ThrallYesAttack?.wav")]),
    "warchief_pissed": (BARK, [wc3(r"Units\Orc\Thrall\ThrallPissed?.wav")]),
    "warchief_what": (BARK, [wc3(r"Units\Orc\Thrall\ThrallWhat?.wav")]),
    "warchief_yes": (BARK, [wc3(r"Units\Orc\Thrall\ThrallYes?.wav")]),
    "grom_attack": (BARK, [wc3(r"Units\Orc\Hellscream\GromYesAttack?.wav")]),
    "grom_pissed": (BARK, [wc3(r"Units\Orc\Hellscream\GromPissed?.wav")]),
    "grom_what": (BARK, [wc3(r"Units\Orc\Hellscream\GromWhat?.wav")]),
    "grom_yes": (BARK, [wc3(r"Units\Orc\Hellscream\GromYes?.wav")]),
    "shadowhunter_attack": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterYesAttack?.wav")]),
    "shadowhunter_pissed": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterPissed?.wav")]),
    "shadowhunter_what": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterWhat?.wav")]),
    "shadowhunter_yes": (BARK, [wc3(r"Units\Orc\HeroShadowHunter\ShadowHunterYes?.wav")]),
    "farseer_attack": (BARK, [wc3(r"Units\Orc\HeroFarseer\HeroFarseerYesAttack?.wav")]),
    "farseer_pissed": (BARK, [wc3(r"Units\Orc\HeroFarseer\HeroFarseerPissed?.wav")]),
    "farseer_what": (BARK, [wc3(r"Units\Orc\HeroFarseer\HeroFarseerWhat?.wav")]),
    "farseer_yes": (BARK, [wc3(r"Units\Orc\HeroFarseer\HeroFarseerYes?.wav")]),
    "headhunter_attack": (BARK, [wc3(r"Units\Orc\HeadHunter\HeadHunterYesAttack?.wav")]),
    "headhunter_pissed": (BARK, [wc3(r"Units\Orc\HeadHunter\HeadHunterPissed?.wav")]),
    "headhunter_what": (BARK, [wc3(r"Units\Orc\HeadHunter\HeadHunterWhat?.wav")]),
    "headhunter_yes": (BARK, [wc3(r"Units\Orc\HeadHunter\HeadHunterYes?.wav")]),
    "windrider_attack": (BARK, [wc3(r"Units\Orc\WyvernRider\WyvernRiderYesAttack?.wav")]),
    "windrider_pissed": (BARK, [wc3(r"Units\Orc\WyvernRider\WyvernRiderPissed?.wav")]),
    "windrider_what": (BARK, [wc3(r"Units\Orc\WyvernRider\WyvernRiderWhat?.wav")]),
    "windrider_yes": (BARK, [wc3(r"Units\Orc\WyvernRider\WyvernRiderYes?.wav")]),
    "felhound_attack": (BARK, [wc3(r"Units\Demon\felhound\FelHoundYesAttack?.wav")]),
    "felhound_what": (BARK, [wc3(r"Units\Demon\felhound\FelHoundWhat?.wav")]),
    "felhound_yes": (BARK, [wc3(r"Units\Demon\felhound\FelHoundYes?.wav")]),
    # the player (a Wizard): grumbles when a check fails badly, cheers on a crit
    "me_pissed": (BARK, [wc2("Wzpissd3.ogg")]),
}


# treat minigames (DnDGames.lua): break a geode / ice, dig, rune sequence, lockpicking
_N = "Notes/OOT_Notes_Voice_{}_med"
GAME_CUES = {
    "game_open": (TICK, [oot("Menus/OOT_PauseMenu_Open")]),
    "game_rock_hit": (IMPACT, [oot("Background Sounds/OOT_FireTemple_HammerPeg"), oot("Background Sounds/OOT_Rock_Pickup"),
                               oot("Background Sounds/OOT_Block_Drop")]),
    "game_rock_break": (STING, [oot("Background Sounds/OOT_Rock_Shatter"), sfx("rock crumble 0"), sfx("rock crumble 2"),
                                sfx("rock crumble 3")]),
    "game_crystal": (STING, [oot("Background Sounds/OOT_CrystalSwitch1"), oot("Background Sounds/OOT_CrystalSwitch2")]),
    "game_ice_hit": (IMPACT, [oot("Weapons & Items/OOT_Arrow_Hit_Ice"), oot("Menus/OOT_Arrow_Select_Ice")]),
    "game_ice_break": (STING, [oot("Background Sounds/OOT_Icicle_Shatter"), sf2("AMB GLASS")]),
    "game_dig": (TICK, [oot("Other Sounds/OOT_Bug_Dig"), sf2("AMB DIG")]),
    "game_reveal": (STING, [oot("Weapons & Items/OOT_Get_SmallItem1"), oot("Weapons & Items/OOT_Get_SmallItem2"),
                            sfx("chest open 1")]),
    "game_secret": (STING, [oot("Other Sounds/OOT_Secret"), sf2("LENS OF TRUTH")]),
    "game_wrong": (TICK, [oot("Menus/OOT_Song_Error"), sf2("BELL INCORRECT")]),
    "game_solved": (STING, [oot("Menus/OOT_Song_Correct")]),
    "game_pin": (TICK, [oot("Weapons & Items/OOT_Hookshot_Set"), oot("Menus/OOT_Ticktock1")]),
    "game_pick_snap": (IMPACT, [oot("Weapons & Items/OOT_Hookshot_Clang")]),
    "game_unlock": (STING, [oot("Background Sounds/OOT_Door_Unlock"), sfx("unlock"), sfx("lock break 1")]),
    # the second set of minigames (DnDGames2.lua)
    "game_creak": (TICK, [oot("Background Sounds/OOT_DekuTree_Web_Stretch", (0, 0.5)), oot("Background Sounds/OOT_Box_Pickup")]),
    "game_pop": (TICK, [oot("Background Sounds/OOT_Sign_Bounce1"), oot("Background Sounds/OOT_Sign_Bounce2"), sfx("key drop 2")]),
    "game_lid": (IMPACT, [oot("Background Sounds/OOT_Coffin_LidFall"), oot("Background Sounds/OOT_Box_Drop")]),
    "game_slosh": (TICK, [oot(f"Background Sounds/OOT_Water{i}") for i in range(1, 7)]),
    "game_sift": (TICK, [oot("Background Sounds/OOT_Sandscreen", (0, 0.5)), oot("Steps/OOT_Steps_Dirt1"), oot("Steps/OOT_Steps_Dirt2")]),
    "game_stone": (TICK, [oot("Background Sounds/OOT_Block_Drop"), oot("Background Sounds/OOT_Rock_Pickup")]),
    "game_tumbler": (TICK, [oot("Background Sounds/OOT_Switch"), oot("Menus/OOT_Ticktock2")]),
    "game_dial": (TICK, [oot("Menus/OOT_PauseMenu_Cursor"), oot("Menus/OOT_MainMenu_Cursor")]),
    "game_slide": (TICK, [oot("Background Sounds/OOT_Block_Push", (0, 0.35))]),
    "game_flow": (STING, [oot("Background Sounds/OOT_WaterTemple_WaterLevel_Start", (0, 2.0)), sfx("sink drain gurgle")]),
    "game_flip": (TICK, [sfx("book page turn"), oot("Menus/OOT_PauseMenu_Turn_Left")]),
    "game_beam": (TICK, [oot("Background Sounds/OOT_Box_Pickup"), oot("Background Sounds/OOT_Pot_Pickup")]),
    "game_rubble": (IMPACT, [oot("Background Sounds/OOT_Boulder_Fall1"), sfx("rock crumble 3")]),
    "game_zap": (IMPACT, [sfx("red lightning zap1"), sfx("red lightning zap 2"), oot("Weapons & Items/OOT_DekuNut_Snap")]),
    "game_pour": (TICK, [sfx("gascan pour", (0, 0.5))]),
    "game_reel": (TICK, [oot("Weapons & Items/OOT_FishingRod_Reel1"), oot("Weapons & Items/OOT_FishingRod_Reel2")]),
    "game_splash": (TICK, [oot("Weapons & Items/OOT_FishingRod_Splash1"), oot("Weapons & Items/OOT_FishingRod_Splash2")]),
    "game_snap": (IMPACT, [oot("Background Sounds/OOT_DekuTree_Web_Snap")]),
    "game_wheel": (TICK, [sfx("character select left"), sfx("character select right")]),
    "game_cup": (TICK, [sfx("shell game 0"), sfx("shell game 1"), oot("Background Sounds/OOT_Pot_Pickup")]),
    "game_bellows": (TICK, [oot("Background Sounds/OOT_Fire_Ignite"), sfx("fire rush", (0, 0.6))]),
    "game_hiss": (IMPACT, [sfx("steam half sec"), sfx("firedeath hiss")]),
    "game_step": (TICK, [oot(f"Steps/OOT_Steps_Dirt{i}") for i in range(1, 7)]),
    # the third set (DnDGames3.lua)
    "game_drum": (IMPACT, [wc3(r"Units\Orc\KotoBeast\KodoDrum?.wav"), oot("Background Sounds/OOT_FireTemple_HammerPeg")]),
    "game_squeak": (TICK, [sfx("scamper 1"), sfx("scamper 2")]),
    "game_drip": (TICK, [oot(f"Background Sounds/OOT_BeneathWell_Droplet{i}") for i in range(1, 6)]),
    "game_whoosh": (TICK, [oot("Weapons & Items/OOT_Slingshot_Twang"), oot("Weapons & Items/OOT_Boomerang_Throw")]),
    # the tavern table (DnDTavern.lua)
    "tav_card": (TICK, [oot("Menus/OOT_PauseMenu_Turn_Right"), oot("Menus/OOT_PauseMenu_Turn_Left")]),
    "tav_drink": (IMPACT, [wc3(r"Abilities\Spells\Other\StrongDrink\StrongDrinkTarget1.wav"),
                           wc3(r"Abilities\Spells\Other\StrongDrink\StrongDrinkMissile1.wav")]),
    "tav_win": (STING, [oot("Weapons & Items/OOT_Get_Rupee_Change"), oot("Weapons & Items/OOT_Get_SmallItem1"),
                        sfx("penny drop 1"), sfx("nickel drop"), sfx("dime drop")]),
    "tav_bet": (TICK, [sfx("coin slot")]),                                                 # coins on the table
    "tav_lose": (TICK, [wc3(r"Units\Creeps\PandarenBrewmaster\PandarenBrewmasterPissed1.wav"),
                        wc3(r"Units\Creeps\PandarenBrewmaster\PandarenBrewmasterPissed3.wav")]),
}

BABBLE = -21              # the talk syllables: under the dialogue clicks' level, they repeat a lot

# new cues the BK picks can fill (the addon checks for them): babble per voice, plus a shared fallback
BK_CUES = {"babble": BABBLE, **{f"{v}_babble": BABBLE for v in
                                ("dwarf", "gnome", "troll", "trollcaster", "trollboss", "trogg", "wolf", "boar", "murloc",
                                 "orc", "drowned")}}


def apply_bk_picks():
    """merge data/bk_picks.json into CUES"""
    import json
    if not BK_PICKS.exists():
        return
    picks = json.loads(BK_PICKS.read_text(encoding="utf-8"))
    replace = set(picks.pop("_replace", []))
    for cue, files in picks.items():
        if not files:
            continue
        loud, sources = CUES.get(cue, (BK_CUES.get(cue, BARK), []))
        clips = [bk(f) for f in files]
        CUES[cue] = (loud, clips if cue in replace else sources + clips)


STING_PICKS = ROOT / "data" / "sting_picks.json"   # instrument -> clips (data/sting_picker.html)
STING_LEN = 4.0                                     # a kill sting is the clip's opening (faded out)
STING_MAX = 8.0                                     # clips shorter than this are kill stings; longer ones are motifs
MOTIF_LEN, MOTIF_FADE = 8.0, 2.0                    # a motif (a talk ending in peace): a longer phrase, a slow fade


def sting_cue(instrument, kind="sting"):
    """'Bansuri' -> 'sting_bansuri' / 'motif_bansuri' (the addon's DnDInstruments.lua names them the same way)"""
    return kind + "_" + "".join(ch for ch in instrument.lower() if ch.isalnum())


def apply_sting_picks():
    """merge data/sting_picks.json into CUES: per instrument, the short clips (by the length in their names,
    "_5.9s") are its kill stings and the long ones its motifs"""
    import json
    if not STING_PICKS.exists():
        return
    for inst, files in json.loads(STING_PICKS.read_text(encoding="utf-8")).items():
        secs = {f: float(re.search(r"_([\d.]+)s\.wav$", f).group(1)) for f in files}
        short = [f for f in files if secs[f] < STING_MAX]
        long_ = [f for f in files if secs[f] >= STING_MAX]
        if short:
            CUES[sting_cue(inst)] = (STING, [pk(f, (0, STING_LEN)) for f in short])
        if long_:
            CUES[sting_cue(inst, "motif")] = (STING, [pk(f, (0, MOTIF_LEN), MOTIF_FADE) for f in long_])


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"ffmpeg failed: {' '.join(map(str, args))}\n{r.stderr[-2000:]}")


def heartbeat(path):
    """Two soft low thumps (lub-dub), 1.1 s, as 16-bit mono WAV."""
    sr, n = 44100, int(44100 * 1.1)
    out = []
    for i in range(n):
        t = i / sr
        v = 0.0
        for start, amp, f in ((0.0, 1.0, 52), (0.24, 0.7, 46)):
            u = t - start
            if u >= 0:
                v += amp * math.sin(2 * math.pi * f * u * (1 - 0.25 * u)) * math.exp(-u * 18) * min(1, u * 400)
        out.append(int(max(-1, min(1, v * 0.9)) * 32767))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(struct.pack(f"<{n}h", *out))


def expand(src, tmp, chain):
    """One source spec -> list of (input file, start, end or None, fade-out seconds)."""
    kind = src[0]
    if kind == "bg3":
        if not BG3:
            raise SystemExit("BG3 recording not found in sounds-src/bg3")
        return [(BG3, src[1], src[2], src[3])]
    if kind == "wc3":
        files = sorted(glob.glob(str(WC3 / src[1])))
        if not files:
            raise SystemExit(f"no WC3 file matches {src[1]} (run tools/extract_wc3_sounds.py first)")
        a, b = src[2] or (0, None)
        return [(Path(f), a, b, 0.3 if b else 0) for f in files]
    if kind == "oot":
        a, b = src[2] or (0, None)
        f = OOT / (src[1] + ".wav")
        if not f.exists():
            raise SystemExit(f"not in the OoT pack: {src[1]}")
        return [(f, a, b, 0.3 if b else 0)]
    if kind == "bk":
        a, b = src[2] or (0, None)
        f = BK / src[1]
        if not f.exists():
            raise SystemExit(f"not in the Banjo-Kazooie pack: {src[1]}")
        return [(f, a, b, 0.3 if b else 0)]
    if kind == "wc2":
        a, b = src[2] or (0, None)
        return [(WC2_DIR / src[1], a, b, 0.3 if b else 0)]
    if kind == "pack":                                # any clip by its path under sounds-src/ (the newer packs:
        a, b = src[2] if len(src) > 2 and src[2] else (0, None)   # ww, ssb, kirby, smw, yoshi, mm, tatl...)
        f = SRC / src[1]
        if not f.exists():
            raise SystemExit(f"not in sounds-src: {src[1]}")
        fade = src[3] if len(src) > 3 and src[3] else 0.3      # (an optional longer fade-out at the trim)
        return [(f, a, b, fade if b else 0)]
    if kind == "wow":
        data = chain.read(src[1])
        if not data:
            raise SystemExit(f"not in the client MPQs: {src[1]}")
        p = Path(tmp) / Path(src[1].replace("\\", "_"))
        p.write_bytes(data)
        a, b = src[2] or (0, None)
        return [(p, a, b, 0.4 if b else 0)]
    if kind == "sfx":
        a, b = src[2] or (0, None)
        f = next((p for p in (SFX / (src[1] + ".wav"), SFX / (src[1] + ".WAV")) if p.exists()), None)
        if not f:
            raise SystemExit(f"not in the SFX pack: {src[1]} (sounds-src/sfx)")
        return [(f, a, b, 0.3 if b else 0)]
    if kind == "sf2":
        import numpy as np
        from sf2 import SoundFont
        if not SF2:
            raise SystemExit("the Majora's Mask soundfont is not in sounds-src/soundfont")
        sig, rate = SoundFont(SF2).oneshot(src[1])
        p = Path(tmp) / (src[1].replace(" ", "_") + ".wav")
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes((np.clip(sig, -1, 1) * 32767).astype(np.int16).tobytes())
        a, b = src[2] or (0, None)
        return [(p, a, b, 0.3 if b else 0)]
    if kind == "synth":
        p = Path(tmp) / f"{src[1]}.wav"
        heartbeat(p)
        return [(p, 0, None, 0)]
    raise SystemExit(f"unknown source {src}")


def render(inp, a, b, fade, loud, dest):
    args = ["ffmpeg", "-v", "error", "-y"]
    if a:
        args += ["-ss", f"{a:.3f}"]
    if b is not None:
        args += ["-t", f"{b - a:.3f}"]
    args += ["-i", str(inp)]
    af = ["silenceremove=start_periods=1:start_threshold=-55dB"]
    if b is not None and fade:
        af.append(f"afade=t=out:st={max(0, b - a - fade):.3f}:d={fade:.3f}")
    if loud == DICE:
        # the dice's clatter sits far under the landing boom: even it out, or the start is too quiet to hear
        af.append("acompressor=threshold=-28dB:ratio=4:attack=5:release=120:makeup=6")
    af.append(f"loudnorm=I={loud}:TP=-1.5:LRA=11")
    af.append("areverse,silenceremove=start_periods=1:start_threshold=-60dB,areverse")    # trim the silent tail
    # the instrument stings and motifs are long music clips: the client silently drops a big .ogg the first time it's
    # asked for it (it isn't loaded in time) - mono, 32 kHz, q3 keeps them small (~20-50 KB) so they play at once
    if dest.name.startswith("motif_"):
        enc = ["-ac", "1", "-ar", "24000", "-q:a", "2"]      # (8 s: smaller still)
    elif dest.name.startswith("sting_"):
        enc = ["-ac", "1", "-ar", "32000", "-q:a", "3"]
    else:
        enc = ["-ar", "44100", "-q:a", "5"]
    args += ["-af", ",".join(af)] + enc[:-2] + ["-c:a", "libvorbis"] + enc[-2:] + [str(dest)]
    run(args)


def main():
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not on PATH")
    sys.path.insert(0, str(ROOT / "tools"))
    import mpq
    chain = mpq.Chain()
    CUES.update(GAME_CUES)
    apply_bk_picks()
    apply_sting_picks()
    if OUT.exists():
        for f in OUT.glob("*.ogg"):
            f.unlink()
    OUT.mkdir(parents=True, exist_ok=True)
    counts = {}
    with tempfile.TemporaryDirectory() as tmp:
        for cue, (loud, sources) in CUES.items():
            n = 0
            for src in sources:
                for inp, a, b, fade in expand(src, tmp, chain):
                    n += 1
                    render(inp, a, b, fade, loud, OUT / f"{cue}_{n}.ogg")
            counts[cue] = n
            print(f"{cue:20s} {n}")
    chain.close()
    lines = ["-- generated by tools/make_sounds.py: cue -> number of variants (sounds/<cue>_<n>.ogg)", "DnDSounds = {"]
    lines += [f"    {cue} = {n}," for cue, n in counts.items()]
    lines.append("}")
    LUA.write_text("\n".join(lines) + "\n", encoding="utf-8")
    total = sum(f.stat().st_size for f in OUT.glob("*.ogg"))
    print(f"{sum(counts.values())} files, {total // 1024} KB -> {OUT}")
    if "--preview" in sys.argv:
        rows = []
        for cue, n in counts.items():
            players = "".join(f'<audio controls preload="none" src="../addon/DnD/sounds/{cue}_{i}.ogg"></audio>'
                              for i in range(1, n + 1))
            rows.append(f"<tr><td>{cue}</td><td>{players}</td></tr>")
        preview = ROOT / "data" / "sound_preview.html"     # outside the addon, so it isn't copied into the client
        preview.write_text(
            "<!doctype html><meta charset=utf-8><title>DnD sounds</title><style>body{font:14px sans-serif;background:#1b1712;"
            "color:#e8dcc0}td{padding:4px 10px;vertical-align:middle}audio{height:28px;width:180px;margin:2px}</style>"
            "<table>" + "".join(rows) + "</table>", encoding="utf-8")
        print(f"preview: {preview}")


if __name__ == "__main__":
    main()
